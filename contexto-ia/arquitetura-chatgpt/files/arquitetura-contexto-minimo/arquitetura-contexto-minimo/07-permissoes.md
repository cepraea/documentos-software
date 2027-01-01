---
id: ARQ-CMS-007
title: "Limites de acesso e aprovação"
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

# Limites de acesso e aprovação

Uma janela com duas pastas facilita a navegação humana. Para limitar o que o agente pode ler ou alterar, o perfil proposto usa uma pasta descartável em um contêiner de desenvolvimento local. A eficácia dessa separação deve ser testada nas duas extensões.

## Perfil de execução proposto

| Recurso | Como fica exposto | Controle responsável |
| --- | --- | --- |
| `/work` | Raiz preparada para a tarefa, inicialmente somente leitura. | Montagem explícita do diretório preparado. Evitar a montagem automática da raiz Git original. |
| Instruções e `contexto/` | Somente leitura em todas as fases. | Conteúdo gerado fora do ambiente do agente. Sem atalhos para o cofre. |
| Código e testes de apoio | Cópias dos arquivos selecionados. Escrita na fase E3 somente em cópias de alvos autorizados. | Área de edição descartável, com lista de caminhos conferida novamente na saída. |
| Temporários | Escrita em pasta isolada, sem incorporação automática. | Descarte por execução. Acesso aos comandos de teste definidos pelo projeto. |
| Cofre, controles e testes protegidos | Ausentes da janela de execução. | Verificador externo lê os dados necessários e envia apenas o resultado relevante. |

## Passagem para escrita

O agente informa os IDs consultados, o alvo e a verificação prevista. O controle confere essa lista com o manifesto e sinaliza referências faltantes. O responsável autoriza a etapa de edição. Esse recibo registra a declaração de consulta. A correção será julgada por evidências independentes.

Se for necessário recriar o contêiner para habilitar escrita, a nova sessão recebe o manifesto vigente e retoma a consulta dirigida. Para arquivos que exigem substituição por renomeação, usar diretório de trabalho descartável com o mínimo de arquivos e rejeitar saídas extras. Nunca montar o original para resolver uma falha do editor.

## Limites da proteção

- Preparar o ambiente sem credenciais do repositório, arquivos de segredos, histórico Git, diretório pessoal do host ou acesso ao serviço Docker. Conferir também encaminhamento de credenciais, extensões, canais de rede e ferramentas conectadas.
- Verificar onde cada extensão executa os comandos. Se uma delas operar fora do ambiente previsto, suspender a alegação de isolamento. Ensaiar apenas com conteúdo fictício até corrigir.
- Manter revisão humana nas duas extensões. O modo de aprovação e as regras de terminal complementam as permissões do sistema. Ignorar um arquivo no Git não impede sua leitura.

> **Alternativa para o primeiro ensaio.** Sem contêiner compatível, usar a pasta de demonstração no WSL apenas com dados fictícios. Esse ensaio avalia a seleção. A contenção de acesso fica pendente. Ver F4, F8, F9 e F10.

## Para revisão

Uma ferramenta de terminal e uma de arquivo respeitam os mesmos limites?

- [Decisões relacionadas](14-decisoes.md) · D05 e D06
- [Verificação](11-testes.md) · T07 e T11

## Navegação

- [Visão geral](01-visao-geral.md)
- [02 · Onde cada informação fica](02-ambiente-wsl.md)
- [09 · Da alteração à decisão humana](09-verificacao.md)
