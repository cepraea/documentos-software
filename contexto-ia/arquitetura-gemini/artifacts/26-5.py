# Regra obrigatória: NUNCA omitir decision = "prompt"
prefix_rule(pattern = ["rg", "--files"], decision = "prompt")
prefix_rule(pattern = ["rg", "-n"], decision = "prompt")
prefix_rule(pattern = ["git", "status"], decision = "prompt")
prefix_rule(pattern = ["git", "diff", "--stat"], decision = "prompt")
prefix_rule(pattern = ["git", "diff", "--name-only"], decision = "prompt")
prefix_rule(pattern = ["ruff", "check", "src"], decision = "prompt")
prefix_rule(pattern = ["pytest", "-q", "tests/unit"], decision = "prompt")
prefix_rule(pattern = ["bash", "gates/stop-verify.sh"], decision = "prompt")