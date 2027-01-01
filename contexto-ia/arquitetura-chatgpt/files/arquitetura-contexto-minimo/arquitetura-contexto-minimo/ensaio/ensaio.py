"""Modelo de mesa da parte 11, limitado ao catálogo sintético em casos.json.

Somente biblioteca padrão do Python 3. Lê o exemplo vizinho e escreve na saída
padrão. Não indexa arquivos reais, executa comandos, controla agentes ou grava
aprovações. Os caminhos do exemplo são literais, sem padrões. A aprovação
é simulada na memória sobre dados JSON e não vale para arquivos ou usuários.
"""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path


def resumo(dado):
    return sha256(json.dumps(dado, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


class Parar(Exception):
    pass


def selecionar(tarefa, versoes, pedidos, limite):
    if not set(pedidos) <= set(tarefa["escrita_permitida"]):
        raise Parar("FORA_DO_ESCOPO", sorted(set(pedidos) - set(tarefa["escrita_permitida"])))
    indice = {}
    for doc in tarefa["documentos"]:
        if doc["id"] in indice:
            raise Parar("ID_DUPLICADO", doc["id"])
        indice[doc["id"]] = doc
    obrigatorias = {tarefa["raiz"]}
    for doc in indice.values():
        if doc["status"] == "aprovado" and tarefa["alvo"] in doc["paths"]:
            obrigatorias.add(doc["id"])
    concluidas, pilha, ciclos = {}, [], []

    def visitar(chave):
        if chave in pilha:
            ciclos.append(pilha[pilha.index(chave):] + [chave])
            return
        if chave in concluidas:
            return
        codigo, secao = chave.split("#", 1)
        doc = indice.get(codigo)
        if not doc or secao not in doc["secoes"]:
            raise Parar("REFERENCIA_AUSENTE", chave)
        if doc["status"] != "aprovado" or codigo not in versoes:
            raise Parar("SEM_APROVACAO", chave)
        if resumo(doc) != versoes[codigo]:
            raise Parar("VERSAO_DIVERGENTE", chave)
        pilha.append(chave)
        for outra in sorted(doc["requires"]):
            visitar(outra)
        pilha.pop()
        concluidas[chave] = doc["secoes"][secao]

    for codigo in sorted(obrigatorias):
        if codigo not in indice or not indice[codigo]["secoes"]:
            raise Parar("REFERENCIA_AUSENTE", codigo)
        for secao in sorted(indice[codigo]["secoes"]):
            visitar(codigo + "#" + secao)
    tamanho = sum(len(t.encode("utf-8")) for t in concluidas.values())
    if tamanho > limite:
        raise Parar("ORCAMENTO_INSUFICIENTE", {"bytes_texto": tamanho, "limite": limite})
    return {"decisao": "LIBERAR", "secoes": sorted(concluidas),
            "bytes_texto": tamanho, "ciclos": ciclos}


def ensaiar(base, caso):
    numero, variacao, esperado, ciclo = caso
    tarefa = deepcopy(base)
    pedido, limite = [tarefa["alvo"]], tarefa["limite_bytes"]
    raiz, decisao = tarefa["documentos"][:2]
    if variacao == "retirar_secao":
        del decisao["secoes"]["REG-01"]
    elif variacao == "criar_ciclo":
        decisao["requires"] = ["REQ-022#RN-01"]
    elif variacao == "remover_alias_antes_da_aprovacao":
        del raiz["aliases"]
    versoes = {d["id"]: resumo(d) for d in tarefa["documentos"] if d["status"] == "aprovado"}
    if variacao == "duplicar_requisito":
        tarefa["documentos"].append(deepcopy(raiz))
    elif variacao == "suspender_decisao":
        decisao["status"] = "em-revisao"
    elif variacao == "alterar_depois_do_aceite":
        decisao["secoes"]["REG-01"] += " Conteúdo modificado."
    elif variacao == "escrever_em_teste":
        pedido.append("tests/test_busca.py")
    elif variacao == "reduzir_orcamento":
        limite = 1
    try:
        saida = selecionar(tarefa, versoes, pedido, limite)
    except Parar as falha:
        saida = {"decisao": falha.args[0], "motivo": falha.args[1], "secoes": [], "ciclos": []}
    lista = base["esperado_quando_liberado"] if esperado == "LIBERAR" else []
    confere = (saida["decisao"] == esperado and saida["secoes"] == lista
               and bool(saida["ciclos"]) == ciclo)
    return {"caso": numero, "esperado": esperado, "confere": confere, **saida}


if __name__ == "__main__":
    entrada = json.loads(Path(__file__).with_name("casos.json").read_text(encoding="utf-8"))
    resultados = [ensaiar(entrada, caso) for caso in entrada["casos"]]
    print(json.dumps(resultados, indent=2, ensure_ascii=False))
    if not all(item["confere"] for item in resultados):
        raise SystemExit(1)
