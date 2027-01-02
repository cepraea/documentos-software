# Recursos include

No Obsidian, a sintaxe include:: não é um recurso nativo do programa, mas sim um campo em linha (inline field) usado principalmente pelo plugin da comunidade Dataview (ou por templates personalizados de usuários).

A sintaxe com dois pontos duplos (chave:: valor) funciona da seguinte maneira:

## 1. Como funciona o chave:: valor (Dataview)

No plugin Dataview, usar :: no meio do texto transforma aquela palavra em um metadado consultável, funcionando da mesma forma que as propriedades YAML no topo da nota.

A chave (include): É apenas o nome que o autor da nota ou do template escolheu dar para aquela propriedade.

O valor: É o que vem depois dos dois pontos (por exemplo: include:: [Nome da Nota](Nome%20da%20Nota) ou include:: true).

## 2. Para que o include:: costuma ser usado?

Como não é um comando oficial, o comportamento dele depende de quem criou o cofre (vault) ou template onde você o viu:
Em consultas do Dataview: Alguém pode usar include:: true para marcar quais notas devem aparecer em uma tabela ou lista automática (WHERE include = true), ou include:: [Nota X](Nota%20X) para agrupar referências.
Em plugins de exportação/compilação: Alguns plugins ou scripts externos (como geradores de livros, documentação ou sites estáticos) usam campos personalizados como include:: para saber quais arquivos ou seções devem ser mesclados na hora de exportar um documento final.

Como realmente incluir o conteúdo de uma nota em outra (Nativo)
Se o seu objetivo for puxar e exibir o texto de uma nota dentro de outra no Obsidian, o recurso nativo se chama Incorporar (Embed) e usa ponto de exclamação antes do link:

![Nome da Nota](Nome%20da%20Nota) — exibe a nota inteira dentro da atual.
![](Nome%20da%20Nota#Subtítulo) — exibe apenas uma seção específica.

No obsidian como funciona a Busca global e metadados?
No Obsidian, os metadados (chamados nativamente de Properties / Propriedades) funcionam como dados estruturados no topo da nota, e a Busca Global usa colchetes [ ] e operadores específicos para filtrar esses dados e o texto.

1. Como funcionam os Metadados (Properties)
Os metadados são armazenados em um bloco YAML frontmatter delimitado por três traços (---) nas primeiras linhas do arquivo, exibidos visualmente como um formulário editável.

Como criar. Digite --- na primeira linha da nota ou pressione Ctrl + ; (Cmd + ; no Mac).
Tipos de dados. O Obsidian reconhece formatos específicos: Texto, Lista (array), Número, Caixa de seleção (booleano), Data, Data e hora e Tags.
Propriedades padrão. O sistema já traz suporte nativo para tags (etiquetas), aliases (nomes alternativos para links) e cssclasses (estilos visuais personalizados).
Gerenciamento global. O painel lateral All properties (Todas as propriedades) lista todos os metadados do cofre, permite ver a frequência de uso e renomear uma chave em todas as notas de uma vez.

2. Como funciona a Busca Global
Acessada pelo ícone de lupa na barra lateral ou pelo atalho Ctrl + Shift + F, a Busca do Obsidian indexa arquivos inteiros em tempo real usando operadores lógicos e de escopo. 
Operadores lógicos. Use espaços para E (ambos os termos), OR (em maiúsculo) para OU, o sinal - antes de um termo para excluir resultados e parênteses ( ) para agrupar condições.
Busca exata e Regex. Coloque termos entre aspas duplas "termo exato" para evitar correspondências parciais ou envolva padrões entre barras /regex/ para expressões regulares.
Filtros de contexto. Você pode restringir onde o texto é procurado usando prefixos como file: (nome do arquivo), path: (pasta), tag: (etiquetas), line: (na mesma linha), section: (sob o mesmo subtítulo) e task-todo: (tarefas pendentes). 
3. Como cruzar Busca Global e Metadados
Para filtrar notas com base nas suas Propriedades na barra de busca, envolva o nome e o valor da propriedade entre colchetes: 
Sintaxe na Busca	O que encontra
[status]	Notas que possuem a propriedade status (com qualquer valor).
[status:rascunho]	Notas onde status contém a palavra rascunho.
[status:"em andamento"]	Notas onde status tem exatamente o texto "em andamento".
[status:null]	Notas onde a propriedade status existe, mas está vazia.
-[status:concluido]	Exclui notas que tenham status definido como concluido.
[status:rascunho OR revisao]	Notas onde status é rascunho ou revisao.
4. Como cruzar Busca Global e Metadados
Exportar para as Planilhas
(Dica prática: qualquer busca complexa com metadados pode ser salva nos Favoritos / Bookmarks do Obsidian para acesso rápido, ou transformada em tabelas dinâmicas nativas usando o recurso Bases.) 
Você quer estruturar um padrão de metadados para um tipo específico de nota (como projetos, reuniões ou documentação técnica) ou montar uma consulta específica no seu cofre? Me diga qual é o seu caso de uso que eu te ajudo a definir os campos e filtros ideais.
Testar sem personalização








+10

Reddit
·
r/ObsidianMD
Como exatamente funciona a busca do Obsidian? - Reddit
3 de nov. de 2024 — Como exatamente funciona a busca do Obsidian? Estou me perguntando como o Obsidian mostra os resultados da busca tão rapidamente. ...

Obsidian
Search
You can use data stored in Properties in your search terms. Use null as a value to find properties that have no value: Both proper...


Note Companion
Obsidian Frontmatter: YAML Properties Guide
5 de dez. de 2026 — This guide covers what frontmatter is, how to add it, every property type, the YAML rules that trip people up, and how to keep it ...

estruturar um padrão de metadados para documentação técnica
Para documentação técnica no Obsidian, eu escolheria um esquema híbrido enxuto que equilibra rigor de engenharia (controle de versão e rastreabilidade) com facilidade de busca no dia a dia.
Documentos técnicos costumam falhar quando têm campos demais para preencher ou quando não indicam se a informação ainda é válida. O modelo abaixo resolve isso usando apenas os campos que realmente geram valor na manutenção e na busca.
1. Template YAML Pronto para Uso
Salve este bloco na sua pasta de templates para aplicar em novas especificações, ADRs (Architecture Decision Records), runbooks ou guias de API:
yaml
---
id: DOC-001
title: Título Técnico do Documento
type: adr # opcoes: adr | arquitetura | api | runbook | requisito | guia
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-sistema
owner: "@seu-usuario"
created: 2026-12-26
updated: 2026-12-26
tags:
  - docs/tecnica
aliases: []
---
Use o código com cuidado.
2. O que cada campo resolve na prática
Propriedade	Tipo no Obsidian	Por que usar na documentação técnica
id	Texto	Cria um identificador imutável (ex: ADR-014, REQ-022), permitindo referenciar o documento mesmo que o título ou o nome do arquivo mude.
type	Texto	Separa a natureza do documento (decisão arquitetural vs. manual operacional) sem precisar depender de pastas rígidas.
status	Texto	Evita que alguém implemente algo baseado em uma ideia não validada (rascunho) ou em um sistema desativado (obsoleto).
version	Texto	Permite rastrear revisões importantes (Semantic Versioning) diretamente no arquivo Markdown, alinhado com práticas de Docs as Code.
system	Texto	Agrupa todos os artefatos pertencentes ao mesmo serviço, módulo ou produto.
owner	Texto	Define quem responde tecnicamente por aquele documento quando surgir uma dúvida ou necessidade de atualização.
created / updated	Data	Ajuda a auditar documentos antigos que precisam de revisão periódica.
tags	Lista	Útil para tópicos transversais (ex: seguranca, banco-de-dados, deploy) que cruzam vários sistemas diferentes.
3. O que cada campo resolve na prática
Exportar para as Planilhas
4. Exemplos de Busca Global com esse padrão
Com esse frontmatter padronizado, você consegue fazer auditorias instantâneas na barra de busca do Obsidian (Ctrl + Shift + F):
Encontrar todos os documentos válidos de um sistema:
[system:pagamentos] [status:aprovado]
Listar o que está pendente de revisão sob sua responsabilidade:
[owner:"@seu-usuario"] [status:rascunho OR em-revisao]
Buscar todas as decisões de arquitetura (ADRs) do cofre, ignorando as antigas:
[type:adr] -[status:obsoleto]
Boas práticas para manter o padrão vivo
Padronize os valores (vocabulário controlado): Use sempre minúsculas e hifens nos valores de type, status e system (ex: em-revisao em vez de alternar entre Revisão, em revisao e review). Isso evita que notas sumam das buscas.
Evite duplicar informação: Se o sistema já está no campo system: auth-service, não crie uma tag #auth-service. Deixe tags apenas para conceitos transversais.
Você pretende integrar esses arquivos com algum fluxo externo (como Git, MkDocs, StrictDoc ou geradores estáticos) ou quer adaptar esses campos para um tipo específico de documento (como requisitos de sistema ou manuais de operação)? Se me disser qual é o seu foco, ajusto as propriedades exatamente para essa necessidade.
Testar sem personalização





Se no obsidian os metadados (chamados nativamente de Properties / Propriedades) funcionam como dados estruturados no topo da nota, e se a Busca Global usa colchetes [ ], e operadores específicos para filtrar esses dados e o texto, então como estruturar um padrão de metadados para documentação técnica e integrar esses arquivos no Vs Code para serem usados pelo Codex e Claude Code no desenvolvimento assistido por IA?
Para fazer a mesma documentação técnica em Markdown alimentar tanto a Busca Global do Obsidian quanto o contexto do Claude Code e do Codex no VS Code, eu estruturaria o projeto como um repositório único (docs/ dentro do código) usando um frontmatter híbrido com a chave paths.
Isso evita duplicação de texto: você edita e audita as notas no Obsidian usando Properties e colchetes [ ], enquanto os agentes no VS Code leem esses mesmos arquivos sob demanda, sem estourar o limite de tokens.
1. Arquitetura de Pastas (Fonte Única da Verdade)
Abra a pasta raiz do seu projeto como um Vault no Obsidian (ele ignora arquivos de código e foca nos .md) e crie os arquivos de instrução na raiz:


daglo
ASCII
meu-projeto/
├── .obsidian/                 # Configurações do Obsidian (adicione ao .gitignore)
├── .claude/
│   └── rules/                 # Symlink ou cópia das regras/docs com escopo de caminho [1.2.2, 1.2.9]
├── AGENTS.md                  # Instruções globais lidas pelo Codex [1.3.2]
├── CLAUDE.md                  # Ponteiro único (@AGENTS.md) para o Claude Code [1.3.2]
├── docs/                      # Suas notas técnicas editadas no Obsidian
│   ├── adr/
│   ├── arquitetura/
│   └── api/
└── src/
Use o código com cuidado.
Por que usar AGENTS.md + @AGENTS.md no CLAUDE.md?
O Codex lê nativamente o AGENTS.md da raiz e das subpastas.
O Claude Code lê o CLAUDE.md. Se você colocar apenas a linha @AGENTS.md dentro do CLAUDE.md, ambos os agentes passam a obedecer exatamente às mesmas regras base sem você precisar manter dois arquivos sincronizados.


Verdent AI
 
+1
2. Padrão de Metadados Híbrido (Obsidian + Agentes IA)
O Claude Code suporta a chave YAML paths em arquivos de regras para carregar documentação apenas quando você edita arquivos que batem com aquele padrão. O Obsidian, por sua vez, lê paths como uma propriedade comum do tipo Lista e ignora o que não usa.


code.claude.com
 
+1
Use este cabeçalho nas suas especificações técnicas em docs/:
yaml
---
id: API-001
title: Padrão de Autenticação e Endpoints
type: api
status: aprovado
system: auth-service
paths:
  - "src/api/**/*.ts"
  - "src/middleware/auth*.ts"
tags:
  - seguranca
  - backend
updated: 2026-12-26
---
Use o código com cuidado.
No Obsidian: Você filtra e audita via Busca Global com [type:api] [status:aprovado] ou procura quais documentos governam uma pasta específica usando [paths:src/api].
No Claude Code: Se você vincular ou espelhar essa pasta em .claude/rules/, o agente injeta essa especificação automaticamente no contexto somente quando ler ou editar arquivos em src/api/**/*.ts. (Atenção: sempre coloque aspas nos padrões glob com * ou {} para não quebrar o YAML).
No Codex: O Codex prioriza os arquivos AGENTS.md mais próximos do diretório onde você está trabalhando.


codyssey.dev
 
+4
3. Como Ensinar os Agentes a Ler seus Metadados
Como o Codex (e o Claude Code quando busca documentos gerais em docs/) não filtra o YAML do Obsidian sozinho, adicione uma regra explícita no seu AGENTS.md raiz dizendo como eles devem interpretar seus metadados antes de codar:
markdown
# Diretrizes de Documentação Técnica (`docs/`)

Antes de planejar ou alterar código em qualquer módulo, consulte a documentação técnica na pasta `docs/`.

1. **Verifique o `status` no frontmatter YAML:**
   - `status: aprovado`: Siga esta especificação como verdade absoluta.
   - `status: rascunho` ou `em-revisao`: Avise o desenvolvedor antes de implementar.
   - `status: obsoleto`: Ignore completamente este arquivo.
2. **Roteamento por escopo:**
   - Procure documentos em `docs/` cuja propriedade `paths` ou `system` corresponda aos arquivos que você vai editar.
3. **Atualização contínua:**
   - Se uma alteração de código mudar uma regra de negócio ou contrato de API, atualize o documento correspondente em `docs/` e altere a data `updated` no YAML.
Use o código com cuidado.
4. Fluxo Prático no Dia a Dia (VS Code + Obsidian)
Escrita e Revisão (Obsidian): Você escreve o requisito ou ADR no Obsidian, preenche status: aprovado e define os paths do código afetado.
Indexação Rápida (AGENTS.md): Mantenha uma tabela curta no AGENTS.md (abaixo de 200 linhas para economizar tokens) listando os principais documentos aprovados e seus caminhos, ou deixe que os agentes usem ferramentas de busca (grep/ripgrep) filtrando por status: aprovado dentro de docs/.
Execução (VS Code): Ao pedir no terminal do VS Code para o Claude Code ou Codex implementar uma rota em src/api/login.ts, o agente lê o arquivo em docs/, valida se o status é aprovado e gera o código seguindo exatamente o contrato documentado.


claude.com
Você já tem um repositório com código e documentação juntos ou a sua base do Obsidian fica em uma pasta separada do projeto no computador? Se me disser como está sua estrutura de pastas hoje, eu te passo os comandos exatos (como symlinks ou configurações de workspace) para conectar os dois sem bagunçar o Git.
Testar sem personalização








+5

Reddit
·
r/ClaudeAI
Claude Code + Obsidian - Como eu uso e Guia Rápido - Reddit
30 de jan. de 2026 — Parte 1 - A Filosofia. Antes de entrarmos na configuração, quero explicar o pensamento por trás disso. Porque as ferramentas só im...


code.claude.com
How Claude remembers your project
21 de dez. de 2026 — All .md files are discovered recursively, so you can organize rules into subdirectories like frontend/ or backend/


daglo
How to Use Codex CLI | AGENTS.md & config.toml Setup
12 de out. de 2026 — Writing AGENTS.md … model, approvals, and sandbox. Project rules, build and test commands, things to avoid. AGENTS.md is a Markdow...

base do Obsidian fica em uma pasta separada do projeto no computador
Para integrar a sua base do Obsidian (que fica em outra pasta) ao projeto sem precisar duplicar arquivos ou misturar o histórico do Git, eu escolheria conectar apenas a subpasta de documentação técnica do seu cofre ao projeto usando um Link Simbólico (Symlink) combinado com um Workspace Multi-root no VS Code.
Assim, você continua escrevendo no Obsidian normalmente, e o Claude Code e o Codex enxergam os arquivos como se estivessem dentro do repositório.
Passo 1: Criar o Link Simbólico (Symlink)
Aponte uma pasta virtual docs/ dentro do projeto diretamente para a subpasta específica do seu cofre onde ficam os documentos desse projeto (evitando expor suas notas pessoais inteiras aos agentes).
No Linux / WSL / macOS (Terminal):
bash
cd /caminho/do/seu-projeto
ln -s /caminho/do/cofre-obsidian/projetos/meu-projeto docs
Use o código com cuidado.
No Windows (PowerShell como Administrador ou com Modo de Desenvolvedor ativo):
powershell
cd C:\caminho\do\seu-projeto
New-Item -ItemType SymbolicLink -Path "docs" -Target "C:\caminho\do\cofre-obsidian\projetos\meu-projeto"
Use o código com cuidado.
(Opcional para Claude Code): Se quiser que o Claude Code carregue regras automaticamente por extensão/pasta usando o campo paths: do YAML, crie também um symlink dentro de .claude/rules/:
bash
mkdir -p .claude/rules
ln -s /caminho/do/cofre-obsidian/projetos/meu-projeto .claude/rules/obsidian-docs
Use o código com cuidado.
Passo 2: Proteger o Git (.gitignore)
Como a pasta docs agora é um atalho local para outra pasta da sua máquina, você deve evitar que o Git tente versionar o link simbólico quebrado para outros ambientes:
Abra o .gitignore na raiz do seu projeto de código.
Adicione as linhas abaixo:
gitignore
# Links locais para documentação externa do Obsidian
docs
.claude/rules/obsidian-docs
Use o código com cuidado.
Passo 3: Configurar um Multi-root Workspace no VS Code
Para que tanto a busca do VS Code quanto o Codex e o Claude Code tenham permissão total de leitura e escrita na pasta externa sem pedir confirmação a cada arquivo, crie um arquivo meu-projeto.code-workspace na raiz do código:
json
{
  "folders": [
    {
      "name": "Código",
      "path": "."
    },
    {
      "name": "Docs (Obsidian)",
      "path": "/caminho/absoluto/do/cofre-obsidian/projetos/meu-projeto"
    }
  ],
  "settings": {
    "search.followSymlinks": true
  }
}
Use o código com cuidado.
Abra o projeto no VS Code dando um duplo clique nesse arquivo .code-workspace. Agora ambas as pastas fazem parte oficial da sessão dos agentes.
Passo 4: Ajustar o AGENTS.md e CLAUDE.md na raiz do código
Na raiz do repositório de código, configure os arquivos de instrução para que os agentes saibam ler seus metadados YAML através da pasta docs/:
Crie o AGENTS.md (lido pelo Codex):
markdown
# Contexto e Documentação Técnica
A documentação técnica deste projeto está acessível na pasta `docs/`.

## Regras de Leitura de Metadados (Frontmatter YAML)
Antes de alterar código, busque especificações relevantes em `docs/` e verifique o cabeçalho YAML:
- `status: aprovado`: Siga rigorosamente as especificações do documento.
- `status: rascunho` ou `em-revisao`: Alerte o usuário antes de implementar qualquer código baseado nele.
- `status: obsoleto`: Ignore este documento.
- `paths`: Verifique se os arquivos que você vai editar correspondem aos caminhos listados nesta propriedade.
Use o código com cuidado.
Crie o CLAUDE.md (lido pelo Claude Code):
markdown
@AGENTS.md
Use o código com cuidado.
Como fica o fluxo na prática
No Obsidian: Você cria e edita as notas na pasta do projeto dentro do seu cofre normalmente, usando Properties e filtrando com [] na Busca Global.
No VS Code: Como o symlink espelha as alterações em tempo real sem atraso de sincronização, basta pedir ao Claude Code ou ao Codex para implementar uma funcionalidade citando o id da nota (ex: "Implemente os endpoints descritos em docs/ com id: API-001").
Você está usando Windows nativo, WSL (Ubuntu) ou macOS/Linux, e gostaria que eu gerasse um script pronto para configurar esses symlinks e arquivos base no seu ambiente?
Testar sem personalização





WSL (Ubuntu)
No ambiente WSL (Ubuntu), a conexão entre o projeto Linux e o cofre do Obsidian (que geralmente fica no sistema de arquivos do Windows, montado em /mnt/c/...) funciona diretamente com symlinks nativos do Linux, sem precisar de permissões de administrador do Windows.
Aqui está o script completo para automatizar toda a configuração no seu terminal Ubuntu.
1. Script de Configuração (setup-obsidian-bridge.sh)
Salve ou execute este bloco no terminal dentro da pasta raiz do seu projeto no WSL, ajustando apenas a variável OBSIDIAN_DOCS_PATH na primeira linha:
bash
# 1. Defina o caminho da subpasta do projeto dentro do seu cofre do Obsidian
# Dica: No WSL, o disco C:\ do Windows fica em /mnt/c/Users/SeuUsuario/...
OBSIDIAN_DOCS_PATH="/mnt/c/Users/SEU_USUARIO/Documents/Obsidian/projetos/meu-projeto"

# Valida se a pasta do Obsidian existe antes de continuar
if [ ! -d "$OBSIDIAN_DOCS_PATH" ]; then
  echo "Erro: Pasta não encontrada em $OBSIDIAN_DOCS_PATH"
  exit 1
fi

# 2. Cria os links simbólicos (para o Codex e Claude Code)
ln -sfn "$OBSIDIAN_DOCS_PATH" docs
mkdir -p .claude/rules
ln -sfn "$OBSIDIAN_DOCS_PATH" .claude/rules/obsidian-docs

# 3. Protege o Git adicionando os links ao .gitignore (sem duplicar entradas)
touch .gitignore
grep -qxF "docs" .gitignore || echo "docs" >> .gitignore
grep -qxF ".claude/rules/obsidian-docs" .gitignore || echo ".claude/rules/obsidian-docs" >> .gitignore
grep -qxF "*.code-workspace" .gitignore || echo "*.code-workspace" >> .gitignore

# 4. Cria o AGENTS.md (Codex) e CLAUDE.md (Claude Code) se não existirem
if [ ! -f "AGENTS.md" ]; then
cat << 'EOF' > AGENTS.md
# Contexto e Documentação Técnica
A documentação técnica deste projeto está vinculada na pasta `docs/`.

## Regras de Leitura de Metadados (Frontmatter YAML)
Antes de planejar ou alterar código, consulte os documentos relevantes em `docs/` e valide o cabeçalho YAML:
- `status: aprovado`: Siga rigorosamente as especificações do documento.
- `status: rascunho` ou `em-revisao`: Avise o desenvolvedor antes de implementar código baseado nele.
- `status: obsoleto`: Ignore completamente o arquivo.
- `paths`: Verifique se os arquivos que você vai editar correspondem aos globs listados nesta propriedade.
EOF
fi

if [ ! -f "CLAUDE.md" ]; then
  echo "@AGENTS.md" > CLAUDE.md
fi

# 5. Gera o Multi-root Workspace para o VS Code no WSL
PROJECT_NAME=$(basename "$PWD")
cat << EOF > "${PROJECT_NAME}.code-workspace"
{
  "folders": [
    {
      "name": "Código (WSL)",
      "path": "."
    },
    {
      "name": "Docs (Obsidian)",
      "path": "$OBSIDIAN_DOCS_PATH"
    }
  ],
  "settings": {
    "search.followSymlinks": true
  }
}
EOF

echo "✅ Integração concluída! Abra no VS Code com: code ${PROJECT_NAME}.code-workspace"
Use o código com cuidado.
2. Cuidados importantes no WSL (Windows <-> Ubuntu)
Como descobrir o caminho exato do cofre: No Windows Explorer, segure Shift, clique com o botão direito na pasta do projeto dentro do seu cofre Obsidian e selecione "Copiar como caminho". Se o caminho for "C:\Users\Nome\Cofre\Docs", no WSL ele será "/mnt/c/Users/Nome/Cofre/Docs".
Desempenho de I/O (Cross-OS): Mantenha o código-fonte dentro do sistema de arquivos nativo do Ubuntu (ex: ~/projetos/meu-projeto), e deixe apenas os arquivos Markdown leves do Obsidian atravessando a ponte /mnt/c/. O Claude Code e o Codex leem arquivos .md via symlink em /mnt/c/ instantaneamente, sem impactar a velocidade de compilação ou do Git.
Como abrir no VS Code: Após rodar o script, execute code *.code-workspace no terminal do WSL. Isso abre o VS Code conectado ao Ubuntu já com as permissões de acesso configuradas para ambos os diretórios.
Quer que eu adapte um template de nota completo (por exemplo, para ADR, Especificação de API ou Requisitos) já com esse frontmatter YAML pronto para salvar na pasta de templates do seu Obsidian?
Testar sem personalização





template de nota completo para ADR, Especificação de API e Requisitos, já com esse frontmatter YAML pronto para salvar na pasta de templates
Aqui estão os três templates completos (ADR, Especificação de API e Requisitos) prontos para salvar na sua pasta de templates do Obsidian, já estruturados para a Busca Global e otimizados para o Claude Code e o Codex no WSL.
(Dica: Se você usa o plugin nativo Templates ou o Templater, a sintaxe {{date}} preenche a data atual automaticamente ao inserir o modelo).
1. Template de ADR (template-adr.md)
Ideal para registrar decisões de arquitetura e impedir que a IA sugira bibliotecas ou padrões já descartados.
markdown
---
id: ADR-001
title: Título da Decisão Arquitetural
type: adr
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-sistema
owner: "@seu-usuario"
paths:
  - "src/**/*.ts"
created: {{date}}
updated: {{date}}
tags:
  - docs/adr
  - arquitetura
aliases: []
---

# {{title}}

## Contexto e Problema
Descreva o cenário técnico atual, restrições e o problema que precisa ser resolvido.

## Opções Consideradas
1. **Opção A (Escolhida):** Breve descrição.
2. **Opção B:** Breve descrição.

## Decisão
O que foi decidido e por que essa abordagem resolve o problema melhor que as alternativas.

## Diretrizes de Implementação (Para Desenvolvedores e IA)
* **O que fazer:** Regras obrigatórias ao escrever código nos `paths` listados.
* **O que evitar:** Anti-padrões ou bibliotecas proibidas por esta decisão.

## Consequências
* **Positivas:** Ganhos de desempenho, manutenção ou segurança.
* **Negativas / Trade-offs:** Complexidade adicional ou limitações aceitas.
Use o código com cuidado.
2. Template de Especificação de API (template-api.md)
Projetado para que os agentes gerem rotas, validações (Zod/Pydantic) e testes exatamente dentro do contrato esperado.
markdown
---
id: API-001
title: Nome do Recurso ou Endpoint
type: api
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-servico
owner: "@seu-usuario"
paths:
  - "src/api/**/*.ts"
  - "src/routes/**/*.ts"
created: {{date}}
updated: {{date}}
tags:
  - docs/api
  - contrato
aliases: []
---

# {{title}}

## Visão Geral
Objetivo deste endpoint e regras de negócio principais.

## Contrato do Endpoint
* **Método e Rota:** `POST /api/v1/recurso`
* **Autenticação:** Bearer Token (JWT) / Escopo necessário: `recurso:write`
* **Rate Limit:** 60 requisições/minuto

### Parâmetros e Payload (Request)
```json
{
  "campo_obrigatorio": "string",
  "quantidade": 10
}
```
* `campo_obrigatorio` (string, obrigatório): Regra de validação (ex: mínimo 3 caracteres).
* `quantidade` (integer, opcional, padrão `1`): Deve ser maior que zero.

### Respostas (Response)
* **`201 Created` (Sucesso):**
```json
{
  "id": "uuid-v4",
  "status": "criado"
}
```
* **`400 Bad Request`:** Payload inválido ou falha de validação.
* **`401 Unauthorized`:** Token ausente ou expirado.

## Critérios de Aceite / Testes
- [ ] Deve retornar `400` se `quantidade` for negativa.
- [ ] Deve persistir o registro e disparar evento de auditoria.
Use o código com cuidado.
3. Template de Requisitos (template-requisito.md)
Focado em regras de negócio e critérios verificáveis para orientar a implementação de novas funcionalidades.
markdown
---
id: REQ-001
title: Nome Funcional do Requisito
type: requisito
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-modulo
owner: "@seu-usuario"
paths:
  - "src/modules/modulo/**/*.ts"
created: {{date}}
updated: {{date}}
tags:
  - docs/requisito
aliases: []
---

# {{title}}

## Descrição Funcional
Como [perfil de usuário], quero [ação desejada] para que [benefício/valor de negócio].

## Regras de Negócio
1. **RN01:** Detalhe a condição ou cálculo exato.
2. **RN02:** Especifique exceções ou bloqueios.

## Requisitos Não-Funcionais
* **Desempenho:** Tempo máximo de resposta esperado (ex: `< 200ms`).
* **Segurança / Privacidade:** Restrições de acesso ou mascaramento de dados (LGPD).

## Critérios de Aceite (Dado / Quando / Então)
* **Cenário 1: Fluxo Principal**
  * **Dado** que o usuário possui permissão válida,
  * **Quando** executar a ação X com dados válidos,
  * **Então** o sistema deve registrar Y e retornar confirmação.
* **Cenário 2: Tratamento de Erro**
  * **Dado** um dado inválido ou fora do prazo,
  * **Quando** tentar submeter,
  * **Então** o sistema deve bloquear e exibir a mensagem Z.

## Rastreabilidade
* **ADRs relacionados:** [ADR-001](ADR-001)
* **APIs impactadas:** [API-001](API-001)
Use o código com cuidado.
Como usar no fluxo Obsidian + VS Code
Salve os três arquivos na sua pasta de templates do Obsidian (ex: _templates/).
Ao criar uma nova nota na pasta do projeto dentro do Obsidian, insira o template (Ctrl + P -> Templates: Insert template).
Ajuste o id, os paths reais do código e mude status: rascunho para status: aprovado quando estiver pronto para o Claude Code ou Codex implementar.
Você gostaria de adicionar alguma regra de automação (como um comando customizado no Claude Code /implementar-doc ou validação via pre-commit) para garantir que a IA atualize o campo updated e cheque os critérios de aceite automaticamente?
Testar sem personalização





regra de automação
Para automatizar a leitura, validação e atualização desses metadados sem depender de você lembrar de pedir toda vez, eu combinaria um Comando Personalizado (Slash Command) no Claude Code com uma diretriz rígida no AGENTS.md.
Isso resolve dois problemas de uma vez: padroniza a execução quando você quiser implementar uma nota (ex: /implementar-doc API-001) e obriga os agentes (Claude Code e Codex) a manterem o YAML do seu Obsidian atualizado.
1. Comando /implementar-doc (Para o Claude Code)
O Claude Code lê arquivos Markdown dentro de .claude/commands/ e os transforma em comandos acionáveis pelo chat com /.
Crie o arquivo .claude/commands/implementar-doc.md na raiz do seu projeto no WSL:
markdown
---
description: Lê uma especificação técnica do Obsidian pelo ID, valida o status e implementa o código correspondente.
---

Você recebeu a tarefa de implementar a especificação identificada por: **$ARGUMENTS**

Siga rigorosamente este fluxo antes e depois de escrever código:

1. **Localização e Validação:**
   - Procure na pasta `docs/` pelo arquivo Markdown que contenha `id: $ARGUMENTS` no frontmatter YAML.
   - Se o arquivo não existir, pare e informe o usuário.
   - Verifique o campo `status`:
     - Se for `rascunho` ou `em-revisao`: **Pare imediatamente**, avise o usuário que o documento ainda não foi aprovado e pergunte se ele deseja prosseguir mesmo assim.
     - Se for `obsoleto`: **Recuse a implementação** e sugira buscar a versão atualizada.

2. **Execução:**
   - Restrinja ou priorize suas alterações nos arquivos que correspondem aos globs definidos na chave `paths` do YAML.
   - Implemente o código atendendo a todas as regras de negócio, contratos e diretrizes descritas no documento.

3. **Verificação e Encerramento:**
   - Revise cada item da seção `Critérios de Aceite` da nota e escreva/execute testes para validá-los.
   - Atualize a propriedade `updated` no frontmatter YAML da nota do Obsidian com a data de hoje (`YYYY-MM-DD`).
   - Se houver checkboxes (`- [ ]`) nos critérios de aceite que foram validados pelos testes, marque-os como concluídos (`- [x]`).
Use o código com cuidado.
Como usar no VS Code:
No painel do Claude Code, basta digitar /implementar-doc API-001 ou /implementar-doc REQ-001. Ele busca o arquivo no seu cofre via symlink, valida o status, cria o código e marca os checkboxes no Obsidian automaticamente.
2. Regra de Sincronização Bidirecional no AGENTS.md (Codex + Claude Code)
Para garantir que alterações feitas diretamente no código (sem usar o comando acima) não deixem a documentação do Obsidian desatualizada, adicione este bloco ao seu AGENTS.md:
markdown
## Automação de Governança Documental (`docs/`)

Sempre que você modificar arquivos dentro de `src/`:

1. **Checagem Reversa de `paths`:**
   - Verifique se algum arquivo modificado bate com os padrões listados na propriedade `paths` dos documentos em `docs/` com `status: aprovado`.
2. **Alerta de Quebra de Contrato:**
   - Se a sua alteração de código contradizer uma regra de negócio, contrato de API ou ADR aprovado, **avise o usuário antes de finalizar** e pergunte se deve atualizar a nota em `docs/` e incrementar a chave `version` (SemVer) e `updated`.
3. **Formatação YAML Segura:**
   - Ao editar o frontmatter de qualquer arquivo em `docs/`, preserve todas as chaves existentes (`id`, `type`, `status`, `system`, `owner`, `tags`) para não quebrar a Busca Global do Obsidian.
Use o código com cuidado.
3. Script de Auditoria Rápida no Terminal WSL (Opcional)
Como a pasta docs/ é um symlink no seu WSL, você pode rodar um comando rápido no terminal antes de encerrar o dia para listar quais documentos aprovados ainda possuem critérios de aceite pendentes (- [ ]):
bash
grep -rn "\- \[ \]" docs/ --include="*.md"
Use o código com cuidado.
(Dica: Como o CLAUDE.md já contém @AGENTS.md, lembre-se de adicionar .claude/commands/ ao .gitignore caso não queira versionar seus comandos pessoais no repositório da equipe).
Quer que eu adapte esse comando para criar novas notas técnicas automaticamente a partir do código existente (ex: um comando /documentar-codigo que lê um módulo pronto e gera a nota no padrão do seu Obsidian)?
Testar sem personalização





criar novas notas técnicas automaticamente a partir do código existente
Para gerar notas técnicas estruturadas direto na pasta do seu Obsidian a partir de códigos que já estão prontos, eu criaria o comando /documentar-codigo no Claude Code combinado com uma regra de extração no AGENTS.md.
Assim, você aponta um arquivo ou pasta de código (ex: /documentar-codigo src/api/pagamentos.ts), o agente lê a implementação, descobre o próximo id disponível no seu cofre e salva o arquivo .md já formatado para a Busca Global do Obsidian.
1. Comando /documentar-codigo (Claude Code)
Crie o arquivo .claude/commands/documentar-codigo.md na raiz do seu projeto no WSL:
markdown
---
description: Analisa um arquivo ou diretório de código existente e gera uma nota técnica padronizada no Obsidian (docs/).
---

Analise o código-fonte em: **$ARGUMENTS**

Siga exatamente estas etapas para gerar a documentação técnica na pasta `docs/`:

1. **Classificação e Sequenciamento de ID:**
   - Identifique a natureza do código analisado:
     - Se forem rotas/endpoints -> `type: api` (prefixo `API-`)
     - Se for regra de negócio/domínio -> `type: requisito` (prefixo `REQ-`)
     - Se for configuração estrutural/infra/padrão -> `type: adr` (prefixo `ADR-`)
   - Faça uma busca rápida em `docs/` para descobrir qual é o maior número de `id` existente para aquele prefixo e gere o próximo sequencial (ex: se existe `API-003`, use `API-004`).

2. **Preenchimento Rigoroso do Frontmatter YAML:**
   - Crie o arquivo em `docs/<tipo>/<ID>-<slug-do-titulo>.md` com o seguinte cabeçalho:
     ```yaml
     ---
     id: <PREFIXO-NNN>
     title: <Título Claro e Técnico>
     type: <api | requisito | adr>
     status: em-revisao
     version: 1.0.0
     system: <nome-do-modulo-ou-sistema>
     owner: "@ia-gerado"
     paths:
       - "<caminho-exato-do-arquivo-analisado>"
     created: 2026-12-26
     updated: 2026-12-26
     tags:
       - docs/<tipo>
       - engenharia-reversa
     aliases: []
     ---
     ```
   - **Importante:** Defina sempre `status: em-revisao` para indicar que a documentação foi extraída do código e aguarda sua validação humana no Obsidian.

3. **Extração do Conteúdo Técnico:**
   - **Se `type: api`:** Extraia métodos HTTP, rotas, headers de autenticação, esquemas de Request/Response (baseados nos tipos/validações do código) e códigos de erro retornados.
   - **Se `type: requisito`:** Extraia as regras de negócio implementadas (condicionais, cálculos, validações) e gere cenários de Critérios de Aceite (Dado/Quando/Então) refletindo o comportamento atual.
   - **Se `type: adr`:** Descreva o padrão arquitetural adotado no código, bibliotecas utilizadas e diretrizes de implementação observadas.

4. **Finalização:**
   - Salve o arquivo via symlink `docs/` (que gravará direto no seu Obsidian).
   - Retorne no chat o caminho do arquivo criado e um resumo do que precisa ser revisado por você.
Use o código com cuidado.
2. Como usar no dia a dia (Claude Code e Codex)
No Claude Code (via Slash Command):
Digite no chat do VS Code:
/documentar-codigo src/routes/checkout.ts
O arquivo aparecerá instantaneamente no seu Obsidian com a tag #engenharia-reversa e status: em-revisao.
No Codex (via prompt direto):
Como o Codex não usa .claude/commands/, adicione um atalho simples no seu AGENTS.md:
markdown
## Geração de Documentação Reversa
Se o usuário pedir para "documentar código" ou "gerar doc de <arquivo>", siga o mesmo padrão YAML de `docs/` (`id`, `type`, `status: em-revisao`, `system`, `paths`, `created`, `updated`, `tags: [engenharia-reversa]`), calculando o próximo `id` sequencial existente em `docs/` e preenchendo `paths` com o caminho do código analisado.
Use o código com cuidado.
Depois, basta pedir ao Codex: "Gere a doc técnica de src/services/auth.ts".
3. Fluxo de Revisão no Obsidian
Com essa automação ativa, você pode criar uma busca salva (Bookmark) na barra lateral do Obsidian:
[status:em-revisao] tag:#engenharia-reversa
Sempre que abrir o Obsidian, essa busca mostrará exatamente os documentos que a IA gerou a partir do código. Basta revisar o texto, trocar owner para o seu usuário e mudar status: em-revisao para status: aprovado.
Você gostaria de configurar um script de validação (linter/pre-commit) para impedir que notas sem os campos obrigatórios (id, status, paths) sejam salvas ou aprovadas, ou prefere testar esse fluxo primeiro?
As respostas da IA podem conter erros. Para orientação financeira, consulte um profissional. Saiba mais
Testar sem personalização





No obsidian os links entre `crases` não são reconhecidos?
Não, no Obsidian os links colocados entre crases (código em linha, como `[Nota](Nota)`) não são reconhecidos como links clicáveis nem indexados no grafo.
Isso acontece porque as crases (`) instruem o interpretador Markdown a tratar tudo o que está dentro delas como texto literal / código-fonte, desativando a renderização de links ([...](...) ou [...](...)), tags (#tag) e formatações.
Como isso afeta suas notas técnicas:
Links internos ([ADR-001](ADR-001)): Se você escrever `[ADR-001](ADR-001)`, o Obsidian exibe o texto com os colchetes literalmente, não cria conexão no Graph View (Gráfico) e não atualiza o nome automaticamente se você renomear o arquivo original.
Tags (#engenharia-reversa): Se estiver entre crases (`#engenharia-reversa`), a tag não aparece no painel de Tags nem nos filtros de busca por etiqueta.
Busca Global: A busca de texto simples ainda encontra a palavra ADR-001 dentro das crases, mas o painel de Backlinks (Links de retorno) ignora a referência.
Como resolver dependendo do seu objetivo:
Se quiser que o link funcione e seja rastreável: Remova as crases e escreva apenas [ADR-001](ADR-001) ou [Texto](caminho/arquivo.md).
Se quiser citar um caminho de código sem criar link: Mantenha as crases normalmente (ex: `src/api/login.ts`), pois nesse caso você quer que o Obsidian ignore os caracteres especiais e exiba como código.
Nos templates e comandos de IA (Claude Code / Codex): Se você gerou algum template ou instrução onde a IA colocou crases ao redor de [...](...) na seção de Rastreabilidade, basta remover as crases para que o Obsidian passe a conectar as notas no grafo.

## Como fazer com que todos os links sejam `[Texto](caminho/arquivo.md)`?

Para fazer com que todos os seus links no Obsidian usem o padrão Markdown puro `[Texto](caminho/arquivo.md)` (em vez do padrão Wikilink [Nota](Nota)), basta desativar a opção "Use [Wikilinks](Wikilinks)" nas configurações do Obsidian.

Isso é especialmente útil para o seu fluxo com VS Code, Claude Code e Codex, porque tanto o VS Code quanto os agentes de IA entendem caminhos relativos padrão do Markdown nativamente, enquanto [Wikilinks](Wikilinks) costumam gerar avisos de validação ou exigir interpretação extra fora do Obsidian.

### 1. Como ativar no Obsidian (Nativo)

Abra as Configurações (ícone de engrenagem no canto inferior esquerdo ou Ctrl + ,).
No menu lateral, vá em Arquivos e links (Files and links).
Desative a chave Usar [Wikilinks](Wikilinks) (Use [Wikilinks](Wikilinks)).
Logo acima, em Formato do novo link (New link format), escolha Caminho relativo ao arquivo (Relative path to file).

O que muda na prática:

Sempre que você digitar [[ para buscar e autocompletar uma nota no Obsidian, ele preencherá automaticamente no formato [Nome da Nota](../pasta/arquivo.md).
Se você renomear ou mover um arquivo de pasta no Obsidian, ele atualizará todos os caminhos relativos automaticamente.

Se você já tem notas antigas usando [Wikilinks](Wikilinks), pode usar o plugin da comunidade Obsidian Link Converter para converter todo o cofre para links Markdown em um clique.

### 2. Como obrigar o Claude Code e o Codex a usarem esse padrão

Para garantir que os agentes de IA no VS Code nunca gerem [Wikilinks](Wikilinks) nem coloquem crases nos links ao criar ou editar notas em docs/, adicione esta regra ao seu AGENTS.md:

```markdown
## Padrão de Formatação de Links (`docs/`)

- **Use exclusivamente links Markdown padrão:** `[Título ou ID](caminho/relativo/arquivo.md)`.
- **Nunca use Wikilinks (`[...](...)`)** nem envolva links internos em crases (`` ` ``).
- Calcule sempre o caminho relativo correto a partir do arquivo onde o link está sendo inserido (ex: `[ADR-001](../adr/ADR-001-banco-de-dados.md)`).
```

### 3. Ajuste na seção de Rastreabilidade dos Templates

Nos seus templates (template-adr.md, template-api.md, template-requisito.md), atualize o final do arquivo para refletir esse padrão:

```markdown
## Rastreabilidade

* **ADRs relacionados:** [ADR-001](../adr/ADR-001-exemplo.md)
* **APIs impactadas:** [API-001](../api/API-001-exemplo.md)
```
## Obsidian Link Converter

Para converter todos os links existentes no seu cofre para o formato Markdown [Texto](caminho/arquivo.md) com o plugin Obsidian Link Converter, basta instalá-lo, definir o formato de destino como relativo e rodar o comando global pela paleta de comandos.

### Passo 1: Instalar o Plugin

1. Abra as Configurações do Obsidian (Ctrl + ,) e acesse Plugins da comunidade (Community plugins).
2. Clique em Procurar (Browse) e pesquise por Link Converter (autor: ozntel).
3. Clique em Instalar e depois em Ativar.

### Passo 2: Configurar o Formato de Caminho

1. Antes de converter, garanta que o plugin gere caminhos relativos compatíveis com o VS Code, Claude Code e Codex:
	1. Ainda nas configurações, role o menu lateral até a seção de plugins e clique em Link Converter.
	2. Na opção Final Link Format (Formato final do link), selecione Relative (Relativo).


### Passo 3: Converter o Cofre Inteiro (ou apenas uma pasta)

(Recomendação de segurança: faça um backup rápido da pasta do cofre antes de rodar alterações em massa).
Para converter todo o cofre de uma vez:
Pressione Ctrl + P (Cmd + P no Mac) para abrir a Paleta de Comandos.
Digite e selecione: Link Converter: Convert all links in Vault to Markdown. 
Para converter apenas a pasta de documentação técnica do projeto:
Na barra lateral de arquivos do Obsidian, clique com o botão direito sobre a subpasta do projeto (ex: projetos/meu-projeto).

No menu de contexto, escolha a opção de converter todos os links da pasta para Markdown. 

Cuidados após a conversão

Links entre crases: O plugin ignora o que está dentro de blocos de código ou crases (`[Nota](Nota)`). Se você tiver exemplos antigos entre crases, eles permanecerão intactos.

Nomes de arquivos com espaços: O plugin codifica espaços automaticamente como %20 (ex: [Minha Nota](Minha%20Nota.md)), o que garante que o VS Code, GitHub e agentes de IA consigam resolver o caminho sem quebrar o link.
