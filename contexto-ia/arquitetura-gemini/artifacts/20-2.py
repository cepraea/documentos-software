#!/usr/bin/env python3
"""Emissor confiável do Check Run eud-gate/verified (App ID 5476799)."""

import base64
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.request

API_HEADERS_BASE = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}

def b64_url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("utf-8").rstrip("=")

def create_jwt(app_id: str, pem_content: str) -> str:
    now = int(time.time())
    header_b64 = b64_url_encode(json.dumps({"alg": "RS256", "typ": "JWT"}).encode("utf-8"))
    payload_b64 = b64_url_encode(
        json.dumps({"iat": now - 60, "exp": now + 540, "iss": int(app_id)}).encode("utf-8")
    )
    signing_input = f"{header_b64}.{payload_b64}".encode("utf-8")

    pem_path = None
    try:
        with tempfile.NamedTemporaryFile("w", delete=False, encoding="utf-8") as tmp:
            tmp.write(pem_content)
            pem_path = tmp.name
        os.chmod(pem_path, 0o600)

        proc = subprocess.run(
            ["openssl", "dgst", "-sha256", "-sign", pem_path],
            input=signing_input,
            capture_output=True,
            check=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"Erro ao assinar JWT com openssl: {proc.stderr.decode('utf-8')}")
        return f"{header_b64}.{payload_b64}.{b64_url_encode(proc.stdout)}"
    finally:
        if pem_path and os.path.exists(pem_path):
            os.remove(pem_path)

def github_request(url: str, token: str, method: str = "GET", body: dict | None = None, bearer: bool = False):
    headers = dict(API_HEADERS_BASE)
    headers["Authorization"] = f"{'Bearer' if bearer else 'token'} {token}"
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req) as resp:
        return resp.status, json.loads(resp.read().decode("utf-8"))

def main() -> None:
    required = ["GATE_APP_ID", "GATE_PRIVATE_KEY_PEM", "OWNER", "REPO_A", "PR_NUMBER", "EXPECTED_SHA", "RUN_URL"]
    missing = [k for k in required if not os.environ.get(k)]
    if missing:
        print(f"[FAIL] Variáveis obrigatórias ausentes: {', '.join(missing)}", file=sys.stderr)
        sys.exit(1)

    app_id = os.environ["GATE_APP_ID"]
    pem_content = os.environ["GATE_PRIVATE_KEY_PEM"]
    owner = os.environ["OWNER"]
    repo_a = os.environ["REPO_A"]
    pr_number = os.environ["PR_NUMBER"]
    expected_sha = os.environ["EXPECTED_SHA"]
    run_url = os.environ["RUN_URL"]

    jwt_token = create_jwt(app_id, pem_content)

    # 1. Obter Installation ID no Repositório A
    _, inst_data = github_request(
        f"https://api.github.com/repos/{owner}/{repo_a}/installation",
        jwt_token,
        bearer=True,
    )
    installation_id = inst_data["id"]

    # 2. Gerar Installation Access Token efêmero
    _, token_data = github_request(
        f"https://api.github.com/app/installations/{installation_id}/access_tokens",
        jwt_token,
        method="POST",
        body={},
        bearer=True,
    )
    install_token = token_data["token"]

    # 3. Reconferência byte a byte do HEAD SHA do PR antes da emissão
    _, pr_data = github_request(
        f"https://api.github.com/repos/{owner}/{repo_a}/pulls/{pr_number}",
        install_token,
    )
    actual_sha = pr_data["head"]["sha"]
    if pr_data.get("state") != "open" or actual_sha != expected_sha:
        print(
            f"[FAIL] Abortado (fail-closed): PR #{pr_number} state={pr_data.get('state')}, "
            f"HEAD atual={actual_sha}, esperado={expected_sha}.",
            file=sys.stderr,
        )
        sys.exit(1)

    # 4. Emitir Check Run oficial vinculado ao HEAD SHA exato
    status, _ = github_request(
        f"https://api.github.com/repos/{owner}/{repo_a}/check-runs",
        install_token,
        method="POST",
        body={
            "name": "eud-gate/verified",
            "head_sha": expected_sha,
            "status": "completed",
            "conclusion": "success",
            "details_url": run_url,
            "output": {
                "title": "Oráculos BDD aprovados (Cofre B)",
                "summary": (
                    f"Validação oficial executada em {owner}/cepraea-governance para o PR #{pr_number} "
                    f"no commit `{expected_sha}` pelo App ID `{app_id}`.\n\n"
                    f"Documentação Viva disponível como Artifact privado na execução: {run_url}"
                ),
            },
        },
    )

    if status != 201:
        print(f"[FAIL] Resposta inesperada da Checks API: HTTP {status}", file=sys.stderr)
        sys.exit(1)

    print(f"[PASS] Check Run eud-gate/verified (success) emitido para {expected_sha} pelo App ID {app_id}.")

if __name__ == "__main__":
    main()