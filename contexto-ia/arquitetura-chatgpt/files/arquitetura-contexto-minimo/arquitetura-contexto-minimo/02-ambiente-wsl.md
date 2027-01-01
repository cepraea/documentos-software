---
id: ARQ-CMS-002
title: "Onde cada informação fica"
type: arquitetura
status: rascunho
version: "0.1.0"
system: ambiente-desenvolvimento
owner: "a-definir"
created: 2026-12-28
updated: 2026-12-28
tags:
  - docs/arquitetura
  - contexto-minimo
aliases: []
---

# Onde cada informação fica

A separação começa no disco. O texto do Obsidian identifica `/home/davis/davis` como cofre aberto. Para a conta `davis`, o exemplo `~/davis` aponta ao mesmo lugar. A proposta reserva uma raiz distinta para o código.

## Distribuição no Ubuntu sob WSL

| Área | Caminho de referência | Uso previsto |
| --- | --- | --- |
| Cofre informado | `/home/davis/davis` | Edição humana no Obsidian. Preservar os demais projetos e notas pessoais. |
| Documentos do projeto | `<cofre>/projetos/<sistema>/` | Única origem editável das especificações. Escolher a subpasta real antes do piloto. |
| Código | `/home/davis/dev/<sistema>/` | Repositório Git original, aberto na janela de revisão do VS Code com WSL. |
| Controle | `/home/davis/controle/<sistema>/` | Seletor, índice, aprovações, políticas, testes protegidos e evidências, fora da área do agente. |
| Execução | `~/execucoes/<tarefa>/<agente>/` | Pasta descartável e exclusiva. A sessão vê a parte autorizada como `/work`. |

Somente o caminho do cofre foi informado como ativo. As demais raízes são propostas. Para aproveitar diretórios existentes, cadastrá-los em configuração local. Antes de escrever, resolver seus caminhos reais e recusar sobreposição entre cofre, repositório, controle e execução.

## Duas janelas com finalidades diferentes

- **Autoria e revisão.** Obsidian edita Markdown. Em outra janela, o VS Code pode reunir o código e a subpasta documental do projeto. Nessa janela ficam as ações humanas de publicação e revisão.
- **Execução.** Uma janela separada do VS Code recebe só a pasta da tarefa, preparada para um agente. O cofre completo, o repositório original e o histórico Git ficam fora dela. A separação efetiva depende do isolamento descrito na parte 07.

## O que permanece como fonte oficial

O cofre define o comportamento aprovado. O Git registra o código existente. A área de controle registra quem aprovou cada versão e o resultado dos ensaios. O índice e a pasta da tarefa podem ser reconstruídos. Divergência entre regra e código gera uma pendência registrada.

> **Privacidade.** O preparo ocorre no WSL. Trechos enviados ao modelo podem sair do computador. Só admitir dados autorizados para esse uso. O desenho utiliza o acesso já contratado às extensões, sem pressupor API paga, publicação no GitHub ou outro serviço de busca.

## Para revisão

Quais pastas podem ser abertas pelo responsável e quais podem chegar ao agente?

- [Decisões relacionadas](14-decisoes.md) · D01 e D05
- [Verificação](11-testes.md) · T11

## Navegação

- [Visão geral](01-visao-geral.md)
- [07 · Limites de acesso e aprovação](07-permissoes.md)
- [14 · Decisões e rastreabilidade](14-decisoes.md)
