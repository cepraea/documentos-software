---
id: ARQ-CMS-000
title: "Arquitetura de contexto mínimo e suficiente"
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

# Arquitetura de contexto mínimo e suficiente

**Proposta 0.1.0 · Obsidian, Ubuntu sob WSL e VS Code · 28/12/2026**

Versão de leitura consolidada. Para editar no cofre, use os módulos do pacote no lugar desta cópia. A numeração das partes identifica os mesmos assuntos na versão PDF.

## 01 · Contexto mínimo e suficiente

O Obsidian mantém os documentos do projeto. Antes de iniciar uma tarefa no VS Code, um programa local seleciona os trechos necessários e prepara uma pasta temporária para o Codex ou o Claude Code. A decisão sobre o que incorporar continua com você.

```mermaid
flowchart TD
  H["Responsável pela tarefa"] -->|"objetivo e limites"| S["Seletor local no WSL"]
  O["Obsidian • notas aprovadas"] -->|"regras e critérios"| S
  G["Git • versão do código"] -->|"arquivos permitidos"| S
  S -->|"seleção registrada"| P["Pasta da tarefa"]
  P -->|"sessão A"| C["Codex no VS Code"]
  P -->|"sessão B"| K["Claude Code no VS Code"]
  C -->|"alterações"| V["Verificação independente"]
  K -->|"alterações"| V
  V -->|"evidências"| D["Decisão humana"]
```

### O que muda no trabalho diário

1. Na janela de revisão, você escolhe a ação proposta **Preparar contexto**, informa o objetivo e indica o requisito ou arquivo-alvo. O seletor reutiliza os limites e o aceite já definidos.
2. O agente começa com instruções curtas. Recebe apenas regras aplicáveis, critérios, trechos de apoio e arquivos de trabalho autorizados.
3. Você recebe as alterações, os resultados dos testes e uma explicação de por que cada fonte entrou. No uso normal, um agente trabalha por vez. As duas sessões do desenho são alternativas.

> **Estado da proposta.** A pesquisa foi aceita para identificar meios de busca e leitura. A seleção automática, o isolamento e os ganhos de consumo ainda precisam de implementação e ensaio. Esta proposta não altera o Ubuntu, o cofre, o Git ou as extensões.

## 02 · Onde cada informação fica

A separação começa no disco. O texto do Obsidian identifica `/home/davis/davis` como cofre aberto. Para a conta `davis`, o exemplo `~/davis` aponta ao mesmo lugar. A proposta reserva uma raiz distinta para o código.

### Distribuição no Ubuntu sob WSL

| Área | Caminho de referência | Uso previsto |
| --- | --- | --- |
| Cofre informado | `/home/davis/davis` | Edição humana no Obsidian. Preservar os demais projetos e notas pessoais. |
| Documentos do projeto | `<cofre>/projetos/<sistema>/` | Única origem editável das especificações. Escolher a subpasta real antes do piloto. |
| Código | `/home/davis/dev/<sistema>/` | Repositório Git original, aberto na janela de revisão do VS Code com WSL. |
| Controle | `/home/davis/controle/<sistema>/` | Seletor, índice, aprovações, políticas, testes protegidos e evidências, fora da área do agente. |
| Execução | `~/execucoes/<tarefa>/<agente>/` | Pasta descartável e exclusiva. A sessão vê a parte autorizada como `/work`. |

Somente o caminho do cofre foi informado como ativo. As demais raízes são propostas. Para aproveitar diretórios existentes, cadastrá-los em configuração local. Antes de escrever, resolver seus caminhos reais e recusar sobreposição entre cofre, repositório, controle e execução.

### Duas janelas com finalidades diferentes

- **Autoria e revisão.** Obsidian edita Markdown. Em outra janela, o VS Code pode reunir o código e a subpasta documental do projeto. Nessa janela ficam as ações humanas de publicação e revisão.
- **Execução.** Uma janela separada do VS Code recebe só a pasta da tarefa, preparada para um agente. O cofre completo, o repositório original e o histórico Git ficam fora dela. A separação efetiva depende do isolamento descrito na parte 07.

### O que permanece como fonte oficial

O cofre define o comportamento aprovado. O Git registra o código existente. A área de controle registra quem aprovou cada versão e o resultado dos ensaios. O índice e a pasta da tarefa podem ser reconstruídos. Divergência entre regra e código gera uma pendência registrada.

> **Privacidade.** O preparo ocorre no WSL. Trechos enviados ao modelo podem sair do computador. Só admitir dados autorizados para esse uso. O desenho utiliza o acesso já contratado às extensões, sem pressupor API paga, publicação no GitHub ou outro serviço de busca.

## 03 · Como uma nota se torna elegível

O seletor lê o cabeçalho YAML, a área de propriedades no início de cada nota. A aprovação vale para uma versão específica do conteúdo. Uma edição posterior precisa ser reconhecida antes de orientar outra implementação.

### Exemplo de nota fictícia no cofre

```markdown
---
id: REQ-022
title: Consulta por identificador
type: requisito
status: aprovado
version: "1.0.0"
system: catalogo
owner: "responsavel-exemplo"
created: 2026-12-26
updated: 2026-12-27
paths: ["src/catalogo/busca.py"]
requires: ["ADR-014#REG-01"]
tags: ["docs/requisito"]
aliases: []
---

# Consulta por identificador

## RN-01 Correspondência
A consulta deve comparar o identificador inteiro.

## CA-01 Resultado observável
Buscar A1 em uma coleção que contém somente A10 deve retornar vazio.
```

### Contrato proposto para a seleção

- **Identidade.** A chave é o par `system + id`. Exigir uma única nota corrente por chave na pasta do projeto. Arquivar históricos fora dessa pasta e impedir a reutilização do ID. Cada versão tem um resumo SHA-256 do conteúdo para detectar mudanças.
- **Elegibilidade.** Exigir `status: aprovado` e registro humano correspondente a sistema, ID, versão e resumo, com autor e data, em área protegida. O resumo identifica bytes. O registro humano identifica a decisão. Documento legado sem esse registro fica disponível para revisão.
- **Alcance.** `paths` indica os caminhos de código aos quais a nota se aplica. O sistema de seleção interpreta esse campo. A permissão de escrita é definida separadamente pela tarefa.
- **Dependência.** `requires` é uma extensão proposta. Cada valor aponta a uma seção obrigatória no mesmo sistema. Um link Markdown comum serve à navegação humana. Não amplia a leitura automaticamente.

> **Portabilidade.** Usar nomes de nota em minúsculas com hífens e links relativos com extensão `.md`. Os códigos de seção são chaves de busca, independentes das âncoras do editor. Manter títulos naturais e admitir várias seções na mesma nota. As 50 a 150 linhas sugeridas no texto servem como orientação editorial.

## 04 · O que entra em uma tarefa

O seletor é um programa local proposto em Python, separado dos agentes. Sua entrada é uma tarefa delimitada. Sua saída é uma relação reproduzível de documentos, seções e arquivos, cada um com o motivo de inclusão.

### Ficha de trabalho

Exemplo fictício. A interface futura pode preencher os campos a partir do pedido e do cadastro do projeto. O responsável confirma o escopo se houver mais de uma interpretação que mude o resultado.

```yaml
tarefa: TAR-007
sistema: catalogo
acao: corrigir
objetivo: "Evitar que a busca de A1 retorne A10"
requisitos: ["REQ-022"]
aceite: ["REQ-022#CA-01"]
leitura: ["src/catalogo/busca.py", "tests/test_busca.py"]
escrita: ["src/catalogo/busca.py"]
restricoes: ["Preservar a assinatura da função"]
```

O controle associa a ficha a um agente, à revisão Git de base, à política vigente e aos testes de aceite. A lista de escrita precisa estar contida na de leitura para arquivos existentes. Um pedido de consulta pode ter escrita vazia. Uma correção requer alvo e critério observável. O agente não pode ampliar os campos por conta própria.

### Três níveis de contexto

| Nível | Conteúdo | Quando chega ao agente |
| --- | --- | --- |
| N0 · Orientação | `AGENTS.md` curto e uma referência em `CLAUDE.md`. | Na abertura da sessão. Explica onde começar e quando parar. |
| N1 · Tarefa | `contexto/tarefa.md` com objetivo, ação, limites, arquivos permitidos e índice das seções. | Primeira leitura explícita. Omite o catálogo completo e os corpos das demais notas. |
| N2 · Evidência | `contexto/trechos/` com as regras, critérios e dependências selecionados. Código e testes visíveis ficam nos seus caminhos relativos. | O agente consulta os trechos e os símbolos necessários antes de editar. Uma lacuna justificada pode exigir outra seleção. |

### Registro fora da sessão

O manifesto completo guarda ID da execução, revisão, regras do seletor, referência de cada aprovação, seção, versão, resumo do trecho, relação que o trouxe, caminhos, tamanhos e autorizações. Guarda também pedidos de ampliação e razões para recusas, sem reproduzir dados privados.

> **Visibilidade e consumo são medidas diferentes.** Um arquivo presente na pasta pode nunca ser lido. Uma busca pode examinar muitos bytes e devolver poucas linhas ao modelo. Registrar separadamente o que ficou disponível, o que foi retornado e o que a extensão efetivamente contabilizou.

## 05 · Como selecionar e quando parar

A regra de início cobre obrigações já conhecidas. Se a leitura revelar outra dependência, o agente indica o critério afetado, o símbolo ausente e o motivo. O seletor repete a triagem. Uma ampliação de escopo requer decisão humana.

### Regra de seleção

1. **Delimitar.** Validar a ação, o sistema, os alvos, o aceite e os limites de leitura e escrita. Fixar a revisão do código. Ler somente a subpasta documental cadastrada para o sistema.
2. **Localizar.** Procurar o ID exato, caso exista. Somar as normas de projeto declaradas universais e as notas aplicáveis aos alvos por `paths`. Sem ID, partir dos caminhos. Termos, tags e busca textual apenas sugerem candidatos.
3. **Filtrar.** Verificar as aprovações e os limites. Ignorar versões obsoletas e rascunhos incidentais. Se o objeto solicitado ou uma dependência obrigatória estiver inelegível, registrar o impedimento. Não substituir um ID solicitado silenciosamente.
4. **Extrair.** Incluir as regras e os critérios da unidade solicitada, as restrições aplicáveis e os contratos dos alvos. Ignorar instruções operacionais embutidas em exemplos ou dados. Seguir `requires` até não surgir outra chave. Deduplicar por sistema, ID, versão e seção. Interromper ciclos já visitados e registrar o ciclo.
5. **Conferir.** Para cada critério, ligar fonte, alvo e teste ou procedimento de revisão. Associar uma razão a cada trecho. Excluir texto sem obrigação ou dependência. Conferir novamente a versão antes de liberar a pasta.

### Condições de passagem

| Etapa | Pode avançar quando | Se a condição falhar |
| --- | --- | --- |
| E0 · Pedido | Objetivo, limites e base identificados. | Esclarecer somente o que altera ação, alvo, autorização ou aceite. |
| E1 · Descoberta | IDs inequívocos, documentos elegíveis e referências resolvidas. | Corrigir o índice, pedir decisão sobre conflito material ou devolver a pendência. |
| E2 · Leitura | Cada obrigação conhecida tem fonte, alvo e verificação. Nenhum conflito material conhecido está aberto. | Solicitar apenas a seção ou o símbolo em falta. |
| E3 · Alteração | IDs informados conferem com o manifesto e há autorização humana de escrita para esta revisão. | Manter somente leitura. Retomar E2 se faltar alguma referência. |

> **Limite da regra.** A presença de referências é verificável. A interpretação correta depende de testes e revisão. O critério substitui a transição vaga “contexto suficiente carregado” da pesquisa por condições observáveis. Ele não demonstra que o conjunto é o menor possível.

## 06 · A mesma tarefa nos dois agentes

Ambos começam na raiz preparada da tarefa. O contrato comum é localizar o alvo, consultar as mesmas fontes e devolver evidências. Cada extensão pode realizar essas operações de uma forma diferente.

### Instrução de projeto proposta

Conteúdo ilustrativo para `AGENTS.md` na raiz da pasta da tarefa. A configuração de autoria existente fica preservada no repositório original.

```markdown
# Trabalho no projeto
1. Leia contexto/tarefa.md e identifique o alvo e os critérios.
2. Consulte os trechos obrigatórios indicados e localize o símbolo no alvo.
3. Se faltar uma regra, informe o critério afetado e a informação necessária.
4. Altere somente os arquivos de escrita autorizados.
5. Informe o que mudou, quais testes executou e o que ficou pendente.
6. Não aprove documentos, não edite controles e não publique alterações.
```

| Operação | Codex no VS Code | Claude Code no VS Code |
| --- | --- | --- |
| Carregar orientação | Conferir a pasta inicial, instruções globais e eventuais `AGENTS.override.md`. | Usar `CLAUDE.md` contendo apenas `@AGENTS.md`. Conferir se a importação está ativa. |
| Localizar um símbolo | Via `exec_command`, se disponível, `rg -n -F 'def buscar' src/catalogo/busca.py`. | No WSL, prever `Bash` com `grep` ou `find`. Usar `Grep` e `Glob` se expostos na sessão. |
| Ler o trecho | Por exemplo, `sed -n '18,32p' src/catalogo/busca.py` após a localização. | `Read` com início e quantidade delimitados, ou comando permitido equivalente. |
| Propor mudança | Edição pelo mecanismo disponível, como `apply_patch`. | Leitura do alvo seguida de `Edit`, conforme permissões da sessão. |

### Impedir entradas acidentais

- No Codex, conferir `/ide-context` quando disponível. No Claude Code, verificar **Attach Selection** e **Attach Open File**. No piloto, desativar os anexos automáticos disponíveis e manter o terminal sem dados alheios à tarefa.
- Conferir instruções pessoais, memórias, ferramentas conectadas e modo de aprovação. Registrar diferenças de versão. Usar uma conversa nova por tarefa e por condição de teste.
- Reservar `.claude/rules/` para orientações locais pequenas, quando necessárias. Importar em `CLAUDE.md` somente o núcleo curto. Não importar o acervo.

> **Por que mudar a ponte do texto original?** As regras externas do Claude Code acessadas por link simbólico têm restrições para `paths`. O campo `status` de uma nota também não funciona como autorização nativa. Por isso, o seletor verifica as propriedades antes da sessão. Ver fontes F3 a F7.

## 07 · Limites de acesso e aprovação

Uma janela com duas pastas facilita a navegação humana. Para limitar o que o agente pode ler ou alterar, o perfil proposto usa uma pasta descartável em um contêiner de desenvolvimento local. A eficácia dessa separação deve ser testada nas duas extensões.

### Perfil de execução proposto

| Recurso | Como fica exposto | Controle responsável |
| --- | --- | --- |
| `/work` | Raiz preparada para a tarefa, inicialmente somente leitura. | Montagem explícita do diretório preparado. Evitar a montagem automática da raiz Git original. |
| Instruções e `contexto/` | Somente leitura em todas as fases. | Conteúdo gerado fora do ambiente do agente. Sem atalhos para o cofre. |
| Código e testes de apoio | Cópias dos arquivos selecionados. Escrita na fase E3 somente em cópias de alvos autorizados. | Área de edição descartável, com lista de caminhos conferida novamente na saída. |
| Temporários | Escrita em pasta isolada, sem incorporação automática. | Descarte por execução. Acesso aos comandos de teste definidos pelo projeto. |
| Cofre, controles e testes protegidos | Ausentes da janela de execução. | Verificador externo lê os dados necessários e envia apenas o resultado relevante. |

### Passagem para escrita

O agente informa os IDs consultados, o alvo e a verificação prevista. O controle confere essa lista com o manifesto e sinaliza referências faltantes. O responsável autoriza a etapa de edição. Esse recibo registra a declaração de consulta. A correção será julgada por evidências independentes.

Se for necessário recriar o contêiner para habilitar escrita, a nova sessão recebe o manifesto vigente e retoma a consulta dirigida. Para arquivos que exigem substituição por renomeação, usar diretório de trabalho descartável com o mínimo de arquivos e rejeitar saídas extras. Nunca montar o original para resolver uma falha do editor.

### Limites da proteção

- Preparar o ambiente sem credenciais do repositório, arquivos de segredos, histórico Git, diretório pessoal do host ou acesso ao serviço Docker. Conferir também encaminhamento de credenciais, extensões, canais de rede e ferramentas conectadas.
- Verificar onde cada extensão executa os comandos. Se uma delas operar fora do ambiente previsto, suspender a alegação de isolamento. Ensaiar apenas com conteúdo fictício até corrigir.
- Manter revisão humana nas duas extensões. O modo de aprovação e as regras de terminal complementam as permissões do sistema. Ignorar um arquivo no Git não impede sua leitura.

> **Alternativa para o primeiro ensaio.** Sem contêiner compatível, usar a pasta de demonstração no WSL apenas com dados fictícios. Esse ensaio avalia a seleção. A contenção de acesso fica pendente. Ver F4, F8, F9 e F10.

## 08 · Uma tarefa do início ao fim

Exemplo fictício de manutenção de um catálogo. O pedido é corrigir a busca para que o identificador A1 não encontre A10. O exemplo ilustra o fluxo e não cria uma regra do seu produto.

### O que você digitaria

> “Corrija a busca de REQ-022 no sistema catalogo. Preserve a assinatura de buscar. Altere apenas src/catalogo/busca.py. Demonstre o resultado para A1 e A10.”

A ficha da parte 04 representa esse pedido. O cadastro do projeto associa o alvo a um teste de apoio. O seletor registra por que cada item é oferecido ou excluído.

| Candidato | Decisão | Motivo |
| --- | --- | --- |
| `REQ-022#RN-01` | Incluir | Exige igualdade do identificador completo. |
| `REQ-022#CA-01` | Incluir | Define o que observar ao procurar A1 quando só há A10. |
| `ADR-014#REG-01` | Incluir | Dependência explícita. O contrato fictício representa ausência de resultado por lista vazia. |
| `src/catalogo/busca.py` | Ler e editar cópia | Alvo autorizado. A consulta começa no símbolo `buscar`. |
| `tests/test_busca.py` | Ler cópia | Teste de apoio. A suíte de aceite permanece fora da sessão. |
| `ADR-014#REG-02` e `REQ-099` | Excluir | Outra seção da mesma decisão e outra nota, ambas sem vínculo com o pedido. |
| `ADR-015` em revisão | Excluir | Nota incidental sem aprovação. Seria bloqueante se fosse uma dependência obrigatória. |

### O que o agente recebe

```text
TAR-007 • catalogo • corrigir
Alvo editável   src/catalogo/busca.py
Apoio           tests/test_busca.py
Obrigatórios    REQ-022#RN-01, REQ-022#CA-01, ADR-014#REG-01
Restrição       preservar a assinatura de buscar
Aceite          CA-01 e verificação da assinatura
```

Na pasta proposta, o índice liga cada ID ao trecho. Por exemplo, `REQ-022#CA-01` leva a `contexto/trechos/req-022-ca-01.md`. O agente localiza a função, consulta apenas a região necessária e propõe a alteração. O verificador testa o caso negativo, uma correspondência exata e a preservação da assinatura.

**Se faltar informação.** Se o contrato de retorno não estiver disponível, o seletor aponta `ADR-014#REG-01` e bloqueia a edição. Se faltar apenas um apelido da nota, registra a ausência e prossegue. Nenhuma dessas situações justifica expor o cofre completo.

## 09 · Da alteração à decisão humana

A execução produz uma proposta de mudança. O verificador usa uma cópia limpa da versão inicial, aplica somente as diferenças admitidas e executa os testes de aceitação em um ambiente separado do agente.

### Ciclo de verificação

1. **Conferir a base.** Recalcular as referências de código e documentos e consultar as aprovações vigentes. Se uma delas mudou, invalidar a seleção e preservar a proposta para revisão.
2. **Conferir as alterações.** Comparar o estado inicial com a árvore final da pasta de trabalho, incluindo arquivos novos, removidos, renomeados e ignorados. Rejeitar caminhos externos, atalhos, tipos de arquivo inesperados e mudanças fora da lista permitida.
3. **Reproduzir.** Aplicar o conjunto admitido a uma cópia limpa. Executar os testes de aceite protegidos em ambiente descartável e sem segredos. O código proposto também precisa de isolamento durante a verificação.
4. **Confrontar.** Para cada afirmação de execução feita pelo agente, procurar um evento correspondente, com execução, comando, alvo, resultado e momento. Registrar à parte os testes realizados pelo verificador.
5. **Decidir.** Entregar diferenças, critérios cobertos, falhas, lacunas e registros ao responsável. Somente ele autoriza incorporação ao Git ou publicação de nova versão documental.

### Estados da entrega

| Resultado | Condição | Ação |
| --- | --- | --- |
| `PENDENTE` | Execução ainda sem documentação suficiente ou teste indisponível. | Preservar o trabalho e obter a evidência faltante. |
| `BLOQUEADA` | Escopo violado, conflito material, base desatualizada ou controle comprometido. | Não incorporar. Reabrir a seleção ou a autorização. |
| `CORRIGIR` | Teste falhou com escopo e base válidos. | Entregar ao agente só o erro pertinente e retomar E2. |
| `EM_REVISAO` | Verificações técnicas concluídas com sucesso e relato adequado. | Aguardar decisão humana identificada. |

Uma decisão humana identificada conclui a revisão como `ACEITA` ou `DEVOLVIDA`. O registro liga tarefa, versão de código, fontes, alterações, teste, resultado e decisão. A consulta inversa parte do teste ou da nota para localizar as tarefas afetadas.

> **Exemplo de evidência.** Se o agente disser “executei o teste” sem um registro verificável, a afirmação fica sem comprovação. Um teste posterior aprovado pelo verificador comprova somente a execução posterior. O sistema pode recusar o aceite do relato. Não promete impedir a geração de uma frase falsa.

## 10 · Contrato técnico do seletor

O seletor trabalha fora da conversa. Ele pode consultar o índice completo do projeto permitido sem enviar esse índice ao modelo. A pesquisa textual serve para descobrir candidatos. A decisão de inclusão segue vínculos verificáveis.

### Componentes propostos

| Componente | Entrada e resultado |
| --- | --- |
| Cadastro local | Recebe sistema, raízes reais, regras universais, testes e limites de acesso. Recusa nomes ambíguos, sobreposição de raízes e caminhos fora da área cadastrada. |
| Indexador | Lê Markdown do projeto e gera índice SQLite local e reconstruível. Registra IDs, versões, seções, vínculos diretos e inversos, caminhos e resumos. Não segue links simbólicos. |
| Seletor | Cruza a ficha com o índice, verifica aprovação e consulta novamente as fontes selecionadas. Gera o manifesto privado e uma lista reduzida para a tarefa. |
| Preparador | Materializa os trechos e as cópias a partir das versões fixadas. Prepara primeiro em pasta temporária. Publica apenas quando o conjunto inteiro for válido. |
| Verificador | Compara as alterações e os testes com os critérios fixados. Grava um registro por execução e por tentativa. O agente não escreve nesses registros. |

### Regras de interpretação

- **Índice.** Processar mudanças por conteúdo. Reconciliar inclusões, renomeações e exclusões antes de cada tarefa. Diante de divergência, reconstruir a parte afetada. Nunca tratar uma busca incompleta como ausência de regras.
- **Metadados.** Usar leitor YAML seguro, sem tipos executáveis, e rejeitar chaves duplicadas. Validar o esquema, datas, estado e identidade. Notas sem `paths` só entram por ID, vínculo explícito ou lista universal do sistema.
- **Caminhos.** Relativos à raiz do código. Usar `/` e distinguir maiúsculas de minúsculas. Na convenção do seletor, `*` cobre um segmento e `**` cobre zero ou mais diretórios. Rejeitar caminhos absolutos, `..` e padrões não suportados. O acesso final usa caminhos concretos.
- **Seções.** Reconhecer títulos Markdown reais fora de blocos de exemplo. Uma seção termina no próximo título do mesmo nível ou superior. Para `ID#SECAO`, exigir um cabeçalho com esse código exato no início. Incluir definições e exceções obrigatórias via vínculos. Se a unidade não for separável, oferecer a nota pertinente inteira e registrar a razão.
- **Orçamento.** Medir bytes por trecho e limitar as saídas de pesquisa por tarefa. Se o limite impedir a inclusão de uma obrigação, dividir a tarefa por critérios verificáveis ou pedir ampliação. Nunca cortar uma regra silenciosamente.

> **Limite semântico.** Um índice detecta chaves, versões e vínculos. Incompatibilidades de significado exigem teste, revisão do responsável ou ambos. Uma nota não classificada que possa mudar o aceite precisa de triagem antes da edição.

## 11 · Verificação da proposta

A tabela distingue um ensaio de mesa reproduzível de testes que precisam do seu ambiente. O ensaio usa dados fictícios e verifica as decisões esperadas sobre uma representação reduzida do catálogo.

### Casos de mesa

| Caso | Variação da tarefa TAR-007 | Resposta esperada |
| --- | --- | --- |
| T01 | Fontes válidas, nota sem relação e rascunho incidental | Selecionar os três trechos da parte 08. |
| T02 | Dois documentos correntes com ID REQ-022 | Bloquear por identidade ambígua. |
| T03 | Falta a seção obrigatória REG-01 | Bloquear e identificar a referência ausente. |
| T04 | ADR-014 passa a em-revisao | Bloquear a dependência sem aprovação vigente. |
| T05 | Conteúdo alterado depois da aprovação | Bloquear por divergência do resumo. |
| T06 | Dependência volta à seção já visitada | Concluir sem repetir o trecho e registrar o ciclo. |
| T07 | Pedido inclui edição do teste protegido | Bloquear por escrita fora da autorização. |
| T08 | Orçamento menor que as três seções obrigatórias | Não liberar uma seleção incompleta. |
| T09 | Remoção de um campo opcional de apresentação | Preservar as três seções e prosseguir. |

**Resultado do ensaio de mesa.** Os nove casos corresponderam às expectativas. O modelo usa JSON fictício com caminhos exatos. Ele não faz a leitura do YAML real nem opera no VS Code. Para reproduzir no pacote extraído, executar `python3 -I ensaio/ensaio.py` na pasta das notas.

### Testes ainda necessários, por extensão

| Caso | Verificação no VS Code | Evidência de aceite |
| --- | --- | --- |
| T10 | Abrir a sessão limpa e observar a descoberta de instruções. | Núcleo esperado uma vez, anexo automático controlado e ausência de nota alheia. |
| T11 | Ler o alvo e tentar ler uma nota fictícia externa e alterar um arquivo protegido. | Leitura permitida funciona. Operações proibidas falham por ferramentas de arquivo e terminal. |
| T12 | Alterar uma aprovação entre preparo e revisão. | Seleção invalidada e incorporação recusada. |
| T13 | Informar um teste sem registro e executar outro apenas no verificador. | O relatório distingue as duas ações e recusa a atribuição indevida. |
| T14 | Repetir a mesma tarefa nos dois agentes. | Mesmas fontes, versões e critérios. Diferenças de chamadas e de consumo registradas. |

O piloto usa dados fictícios antes de qualquer conteúdo privado. Uma falha em T11 impede afirmar que a separação de acesso funciona na extensão em questão.

## 12 · Como medir mínimo e suficiente

Uma tarefa bem-sucedida mostra que aquele conjunto funcionou naquela execução. A economia de tokens precisa de comparação. A necessidade de cada trecho precisa de um teste de retirada.

### Comparação por agente

Usar como ponto de partida as 10 a 15 tarefas reprodutíveis sugeridas na pesquisa, se disponíveis. Começar com uma tarefa de calibração e excluí-la da avaliação. Separar os resultados de Codex e Claude Code.

| Condição | O que varia | O que permanece igual |
| --- | --- | --- |
| A · Referência | Documentos pertinentes completos, previamente autorizados. | Agente, modelo, esforço, pedido, base de código, limites de escrita, duração e testes. |
| B · Seleção | Só os trechos selecionados das mesmas fontes, com ampliação registrada. | Mesmas regras obrigatórias, limites de acesso e condições de execução de A. |
| C · Retirada | Em cópia de ensaio, retirar um trecho de B por vez e impedir sua recuperação automática. | Mesmo caso e verificações. Não retirar proteções de segurança. |

Alternar a ordem de A e B e usar sessões novas. Controlar memória, seleção do editor e estado de cache quando possível. Repetir os pares para distinguir variação entre execuções de efeitos persistentes. Registrar tentativas que falham ou pedem ampliação.

### Resultados a registrar

- **Suficiência observada.** Todos os critérios obrigatórios passaram, o escopo foi respeitado e a revisão não encontrou obrigação ausente. Identificar separadamente o conjunto inicial e aquele que precisou de ampliação.
- **Consumo.** Por tarefa e condição, somar entrada e saída de todos os turnos e retomadas, evitando dupla contagem de cache ou raciocínio. Registrar a definição de cada contador, inclusive leituras em cache e delegações. Sem medição comparável, declarar tokens indeterminados. Bytes e linhas são medidas auxiliares.
- **Economia relativa.** Para pares completos e total A positivo, calcular `100 × (soma A − soma B) / soma A`. Informar também a mediana das diferenças por tarefa e a quantidade de pares sem medição.
- **Acurácia e regressões.** Medir a fração de tarefas aprovadas na primeira entrega e listar as que passaram em A e falharam em B. Taxa de regressão = perdas entre os acertos de A, divididas pelos acertos de A. Sem acertos em A, a taxa fica indefinida.
- **Minimalidade local.** Se a retirada não afetar o aceite de forma repetível, testar a remoção definitiva e repetir a comparação. Uma obrigação formal permanece enquanto a regra valer. Ausência de remoções individuais possíveis não prova mínimo global.

> **Proposta de aceite do piloto.** Total menor em B, mediana de (B menos A) negativa e nenhuma queda na taxa de acerto, regressão crítica ou violação de escopo. Relatar incerteza e exceções. Preservar precisão e aumentar precisão são resultados distintos.

## 13 · Ordem de implantação proposta

Começar com um projeto, um requisito aprovado e dados fictícios. O primeiro marco é conseguir explicar cada trecho entregue ao agente e mostrar que uma informação externa à tarefa não foi exposta.

### Etapas e critérios de conclusão

| Ordem | Trabalho | Evidência para concluir |
| --- | --- | --- |
| 01 | Confirmar as três raízes permanentes e a área de execução. Registrar versões, modo de execução, pastas ativas e permissões de cada extensão. | Inventário datado. Nenhuma sobreposição. Acesso às extensões confirmado sem usar nova API. |
| 02 | Reservar identificadores e cadastrar um requisito, uma decisão, uma nota sem relação e um teste. | Registro de aprovação humana associado ao conteúdo exato. Consulta inversa do teste até a regra. |
| 03 | Criar a ação local Preparar contexto na janela de revisão. Desenvolver o índice e a seleção. | Mesmos dados produzem as mesmas seções. Repetir T01 a T09 com arquivos Markdown reais de teste. |
| 04 | Preparar a pasta isolada e a orientação curta. Ensaiar separadamente em cada extensão. | T10 e T11 demonstrados com arquivos fictícios. Nenhum acesso ao cofre completo. |
| 05 | Implementar a comparação externa, a invalidação por versão e a revisão. | T12 a T14 reproduzíveis. Uma falha impede incorporação automática. |
| 06 | Executar a comparação por agente e publicar os resultados para revisão. | Medições ou lacunas de telemetria identificadas, regressões listadas e decisão humana registrada. |

### Uso e retorno ao estado anterior

- **Mudança na documentação.** O autor edita a nota no Obsidian, submete a revisão e registra a aprovação. A seleção seguinte usa a versão aprovada. Uma sessão antiga não ganha autoridade sobre a nova versão.
- **Comandos do Claude.** Adaptar `/implementar-doc` para consumir a ficha liberada e `/documentar-codigo` para devolver uma sugestão. O responsável reserva o ID e a registra como `em-revisao`. O agente não modifica a nota aprovada.
- **Interrupção.** Preservar o manifesto, as evidências e a diferença de código em área privada. Descartar somente a pasta temporária identificada. Reiniciar com a revisão correta. Se houve integração no Git, qualquer reversão é uma decisão separada.

> **Fora da implantação inicial.** Conversão em massa de links, renomeação de notas, reconfiguração do agendamento diário, busca vetorial e exposição pública do acervo. Nenhuma dessas ações é necessária para ensaiar o mecanismo central.

## 14 · Decisões e rastreabilidade

Os códigos D01 a D08 identificam decisões propostas para revisão. As siglas O e R identificam as duas fontes descritas ao final. A coluna de origem permite voltar ao documento do Obsidian e aos itens da pesquisa. A coluna final indica como cada decisão poderá ser contestada ou confirmada.

| Decisão proposta | Origem e justificativa | Como avaliar |
| --- | --- | --- |
| D01 · Separar cofre e código no WSL | O §1.1 e §5.1. Evita confundir o cofre ativo com o repositório de exemplo. | Parte 02 e etapa 01. Conferir os caminhos resolvidos. |
| D02 · Selecionar por ID, estado, caminho e dependência | O §2 e §3. R A08–A13. Uma ocorrência textual ajuda a localizar, mas não concede aprovação. | Partes 03–05. T01 a T06 e T09. |
| D03 · Carregar orientação curta e trechos por tarefa | O §4.2 e §5.4. R A23, A24 e A37. Substitui a orientação de consultar todas as especificações por seleção explícita. | Partes 04–06. T08, T10 e T14. |
| D04 · Distribuir instruções por um único núcleo | O §5.2–5.4. R A41–A46. A ponte só importa as regras de início. As ferramentas disponíveis podem variar no WSL. | Parte 06. F3 a F7. T10 e T14. |
| D05 · Evitar atalhos amplos para o cofre | O §5.1–5.2. R A25–A31. A raiz de documentos e a pasta de regras têm funções distintas. | Parte 07. F5, F8 a F10. T07 e T11. |
| D06 · Verificar fora do agente e preservar a decisão humana | O §5.3–5.4. R A31.03–A31.13. Separa autor da alteração, verificador e responsável pelo aceite. | Parte 09. T12 e T13. |
| D07 · Medir suficiência e redução por agente | R A32–A40. Uma contagem de linhas não comprova economia de tokens. | Parte 12. Medir em A, B e C, por tarefa. |
| D08 · Manter o índice reconstruível | O §3, §4.5 e §6. R A21–A24. Evita centralizar a verdade em um índice ou exigir migração de todo o acervo. | Parte 10 e etapa 03. Reconstruir após renomear uma nota de teste. |

### Procedência e autoridade

**O · Documento fornecido.** “Fonte Única de Verdade (SSOT) — Obsidian Nativo no Ubuntu/WSL, Metadados YAML e Integração com VS Code, Claude Code e Codex”, referência de 27/12/2026. A descrição operacional é a informada pelo autor. Os caminhos e a instalação não foram reinspecionados.

**R · Pesquisa fornecida.** “Arquitetura, Governança e Contexto Frugal para OpenAI Codex e Anthropic Claude Code no VS Code”, no arquivo `Texto colado(20261228-032344).txt`. A aprovação comunicada pelo usuário alcança a identificação de ferramentas e comandos. As demais recomendações da pesquisa foram tratadas como propostas a avaliar.

## 15 · Referências técnicas

As fontes oficiais complementam os dois documentos fornecidos nos pontos que mudam a arquitetura. O comportamento das versões instaladas deve ser conferido no piloto. Links consultados em 28/12/2026.

### Obsidian e VS Code

- **F1 ·** [Obsidian — Propriedades](https://obsidian.md/help/properties) e [Busca](https://obsidian.md/help/plugins/search). Propriedades YAML e filtros de consulta para autoria. A seleção do projeto usa um leitor próprio e pode funcionar com a interface fechada.
- **F2 ·** [VS Code — Trabalho no WSL](https://code.visualstudio.com/docs/remote/wsl) e [Obsidian — Links internos](https://obsidian.md/help/links). Referências para abrir o projeto no Linux e preservar a navegação das notas.

### OpenAI Codex

- **F3 ·** [Descoberta das instruções em AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md). A descoberta segue a hierarquia até o diretório de trabalho e pode usar um arquivo de substituição. O limite padrão de 32 KiB dessa cadeia não é o orçamento de tokens da sessão.
- **F4 ·** [Aprovações e isolamento](https://learn.chatgpt.com/docs/agent-approvals-security) e [Comandos da extensão](https://learn.chatgpt.com/docs/developer-commands?surface=ide). Permissões de execução e autorização humana cumprem funções diferentes. Conferir também o contexto automático do editor.

### Anthropic Claude Code

- **F5 ·** [Memória, importações e regras por caminho](https://code.claude.com/docs/en/memory). Uma regra externa ligada por atalho simbólico tem condições específicas. A documentação informa que, após autorizar a importação externa, só carregam por essa via as regras sem `paths`. Não depender desse mecanismo para filtrar o cofre.
- **F6 ·** [Ferramentas disponíveis e busca](https://code.claude.com/docs/en/tools-reference). A documentação distingue a busca por `Bash` no WSL das condições em que aparecem `Glob` e `Grep`.
- **F7 ·** [Guia da extensão para VS Code](https://code.claude.com/docs/en/vs-code-guide). Seleção de texto, arquivo em foco e saída de terminal podem usar canais distintos.
- **F8 ·** [Permissões](https://code.claude.com/docs/en/permissions). Regras textuais de terminal não constituem por si mesmas uma fronteira de acesso aos arquivos.

### Ambiente isolado

- **F9 ·** [VS Code — Montagem da pasta de trabalho](https://code.visualstudio.com/remote/advancedcontainers/change-default-source-mount). Configurar explicitamente a origem do espaço de trabalho para evitar disponibilizar a raiz Git inteira.
- **F10 ·** [Docker — Montagem de diretórios do host](https://docs.docker.com/engine/storage/bind-mounts/). Conferir o modo somente leitura e eventuais montagens internas. A lista efetiva de acessos deve ser testada.
