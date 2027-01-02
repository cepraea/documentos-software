---
id: "GHER-001"
title: "Entenda o Cucumber"
type: guia
status: em-revisao
version: "1.0.0"
system: ambiente-desenvolvimento
owner: "[DEFINIR: responsável pela manutenção técnica]"
created: 2026-12-27
updated: 2026-12-29
tags:
  - docs/tecnica
aliases: []
arquivo: "Gherkin Cucumber"
caminho: "obsidian-plan/"
titulo: "Entenda o Cucumber" 
escopo_valido: "Instalação e configuração do Cucumber/Behave com Python no VS Code"
escopo_invalido: "Outras linguagens de programação e ambientes fora do VS Code/Python"
tema_principal: "Testes automatizados BDD com Cucumber e Python (Behave)"
objetivo: "Guiar a configuração e execução de testes em BDD utilizando Cucumber/Behave no VS Code com Python"
versao: "1.0.0" 
criado_em: "27/12/2026 às 11:15" 
atualizado_em: "29/12/2026"
relacoes: []
impacto_gerado: []
instrucoes: "Siga o passo a passo para instalar o Behave e configurar o VS Code."
---

# Entenda o Cucumber

## Escopo

Este documento orienta a instalação e execução de cenários Gherkin com Behave em projetos Python no VS Code. O documento não define BDD para outras linguagens.

## Objetivo

Este documento especifica como configurar Behave e executar cenários Gherkin no ambiente descrito.

## Resumo Executivo

Projetos Python DEVEM usar Behave para cenários BDD. `pytest` PODE executar testes unitários, mas `pytest-bdd` não substitui Behave. A execução local do exemplo continua pendente de validação.

Este documento detalha o processo completo de configuração e instalação do framework Cucumber no ambiente de desenvolvimento Visual Studio Code (VS Code), com foco específico na integração e suporte à linguagem de programação Python. O [Cucumber](https://cucumber.io/) é uma renomada ferramenta de software (framework) voltada para a escrita e execução de testes automatizados estruturados em linguagem natural. Vale ressaltar que ele não funciona como um aplicativo standalone de desktop tradicional (que você inicializa com um simples clique em um ícone executável), mas sim como uma biblioteca integrada diretamente ao fluxo de desenvolvimento e à estrutura de código-fonte dos projetos de programação. Criadores desenvolveram originalmente o Cucumber para o ecossistema Ruby, mas expandiram seu suporte para diversas outras linguagens, como Java e JavaScript, sendo a principal referência na implementação da metodologia de *Desenvolvimento Orientado a Comportamento (BDD - Behavior-Driven Development)*, que alinha a comunicação entre equipes técnicas e de negócios.

Compreenda o funcionamento prático:

- **Linguagem Gherkin:** escreva os cenários em arquivos `.feature` utilizando uma sintaxe legível por humanos com palavras-chave simples como *Funcionalidade*, *Cenário*, *Dado*, *Quando* e *Então*.  
- **Conexão com código:** conecte cada passo descritivo diretamente a funções de teste (*step definitions*) implementadas na linguagem de programação do projeto para executar as validações automatizadas.  
- **Linha de comando e IDEs:** dispare a execução das suítes de testes via linha de comando no terminal ou integre-as a ambientes de desenvolvimento (IDEs) através de extensões dedicadas.

**AMBIENTE E DIRETRIZES DE USO DOS AGENTES DE IA**:

- **Interface de Uso e Integração Visual:** Utilizo as ferramentas de assistência em desenvolvimento Claude Code e OpenAI Codex exclusivamente através de suas extensões gráficas oficiais no ambiente do Visual Studio Code (VS Code), operando via painel lateral de Chat em um ecossistema Linux configurado no WSL (Ubuntu no Windows 11).

- **Modelo de Autenticação e Licenciamento:** O acesso aos modelos é realizado via autenticação por navegação Web (fluxo OAuth seguro) com base em assinaturas ativas de usuário (planos Claude e ChatGPT). Não utilizo chaves de API pagas, variáveis de ambiente dedicadas (como `ANTHROPIC_API_KEY` ou `OPENAI_API_KEY`) ou modalidades de tarifação com faturamento por uso direto de tokens.

- **Restrição Estrita de Interação (Diretriz Zero CLI/TUI):** Não utilizo e não aceito fluxos baseados na versão de linha de comando (CLI) ou interface de texto de terminal (TUI) para gerenciamento dos assistentes, seja em terminais externos ao VS Code ou no terminal integrado.

- **Regras Mandatórias para Respostas e Orientações Técnica:**

1. **Gerenciamento de Credenciais:** Nunca sugira a geração ou configuração de chaves de API, definição de variáveis de ambiente no terminal (ex.: `export ..._API_KEY`), navegação em consoles de desenvolvedor, ajustes de billing ou estimativas e cálculos de custos por consumo de tokens.
2. **Comandos de Execução:** Abstenha-se de fornecer comandos de terminal voltados à inicialização, autenticação ou controle dos agentes (tais como `claude -p`, `codex exec`, `claude login`, uso de argumentos de permissão como `--dangerously-skip-permissions`, encadeamento de comandos via pipes `|` ou atalhos de navegação via TUI como `!` ou duplo `Esc`).
3. **Fluxo de Trabalho 100% Gráfico:** Estruture todas as orientações guiando os passos através da interface visual da extensão no VS Code. Isso inclui a utilização da caixa de prompt do painel lateral, menções diretas de contexto via `@-mentions`, comandos por barra da UI (slash commands), seletores de modo de operação, revisão e aprovação visual de alterações de código (diffs) e autenticação conduzida por janelas de navegador acionadas pela interface.
4. Separação de Escopos de Execução:

   *Nota de esclarecimento:* Os agentes autônomos possuem permissão interna para disparar execuções pontuais de scripts de testes e comandos de controle de versão (Git) no terminal do sistema; contudo, toda a minha interação humana, acompanhamento de progresso e configuração de ambiente permanecem estritamente restritos à camada gráfica e ao modelo de assinatura de conta.

## Instale o Cucumber

Para instalar o [Cucumber](https://cucumber.io/) como uma dependência no projeto por meio do gerenciador de pacotes da sua linguagem, configure estes requisitos fundamentais:

- **Editor de código**: VS Code  
- **Ambiente de desenvolvimento**: Linux (WSL: Ubuntu no Windows 11)  
- **O ambiente da linguagem:** instale o interpretador ou runtime da linguagem no sistema (por exemplo, `python3` e o ambiente virtual `.venv`).  
- **A dependência no projeto:** execute o comando de instalação via terminal ou declare o [Cucumber](https://cucumber.io/docs/installation/ruby/) (ou a ferramenta BDD correspondente) no arquivo de manifesto de dependências do projeto, como `package.json`, `pom.xml`, `Gemfile` ou `requirements.txt`.  
- **Framework BDD para Python (behave):** como o Cucumber não possui uma implementação oficial direta em Python, utilize a biblioteca equivalente `behave` para integrar a especificação Gherkin ao ecossistema Python.  
- **Extensão do editor:** instale a extensão do [Cucumber](https://cucumber.io/docs/installation/) ou Gherkin no VS Code para obter suporte a realce de sintaxe, navegação entre arquivos de funcionalidade e definições de passos, além de atalhos de execução.

## Utilize a linguagem de programação Python

Para executar cenários Gherkin em projetos **Python** no [VS Code](https://code.visualstudio.com/), use [**Behave**](https://behave.readthedocs.io/). Behave é obrigatório para os cenários BDD deste projeto. `pytest` pode continuar executando testes unitários, mas `pytest-bdd` não substitui Behave.

*Nota sobre o ambiente:* Embora o sistema operacional hospedeiro seja o Windows 11, execute as rotinas e ferramentas no ecossistema Linux via WSL: Ubuntu, pois essa escolha impacta diretamente a sintaxe dos comandos no terminal e o gerenciamento de pacotes.

##### 1. Instale a biblioteca no terminal do VS Code

Abra a pasta do seu projeto no VS Code, abra o terminal (`Ctrl + '`) e execute os comandos abaixo para criar um ambiente virtual e instalar o Behave:

```sh
# Cria e ativa o ambiente virtual (Linux / WSL)
python3 -m venv .venv
source .venv/bin/activate

# Instala o Behave
pip install behave
```

##### **2. Instale a extensão no VS Code**

Na aba de Extensões do VS Code (`Ctrl + Shift + X`), procure e instale:

- **Python** (da Microsoft) — para reconhecer o ambiente virtual e o código.  
- [**Gherkin Behave**](https://marketplace.visualstudio.com/items?itemName=wirklich.gherkin-behave) (ou **Cucumber (Gherkin) Full Support**) — para colorir os arquivos `.feature`, autocompletar passos e rodar os testes clicando em um botão.

##### **3. Crie a estrutura básica de pastas**

O Behave exige exatamente esta organização dentro do projeto:

```
meu_projeto/
├── .venv/
└── features/
    ├── soma.feature
    └── steps/
        └── soma_steps.py
```

##### **4. Exemplo rápido para testar**

1. Em **`features/soma.feature`**, escreva:

```
# language: pt
Funcionalidade: Soma simples

  Cenário: Somar dois números
    Dado que tenho o número 2
    Quando somo com 3
    Então o resultado deve ser 5
```

1. Em **`features/steps/soma_steps.py`**, escreva:

```py
from behave import given, when, then

@given('que tenho o número {num:d}')
def step_impl(context, num):
    context.numero = num

@when('somo com {num:d}')
def step_impl(context, num):
    context.resultado = context.numero + num

@then('o resultado deve ser {esperado:d}')
def step_impl(context, esperado):
    assert context.resultado == esperado
```

   No terminal do VS Code, digite `behave` e aperte Enter para ver o teste passar.

## Status de Validação Prática

Os comandos de terminal e o cenário de exemplo descritos nesta documentação ainda não foram executados diretamente no ambiente Linux (WSL: Ubuntu no Windows 11). Permanecem pendentes de validação local os seguintes itens:

- Criação e ativação do ambiente virtual (`.venv`);  
- Instalação do pacote `behave` via pip;  
- Execução do comando `behave` no terminal e verificação da aprovação do cenário de soma de exemplo.

**Fontes:**

1. [VS Code](https://code.visualstudio.com/) (code.visualstudio.com)  
2. [Behave](https://behave.readthedocs.io/) (behave.readthedocs.io)  
3. [QASkills.sh](https://qaskills.sh/blog/cucumber-vs-behave-python-bdd-comparison) (qaskills.sh)  
4. [pytest-bdd](https://pytest-bdd.readthedocs.io/) (pytest-bdd.readthedocs.io)  
5. [QASkills.sh](https://qaskills.sh/compare/behave-vs-pytest-bdd) (qaskills.sh)  
6. [Microsoft Community Hub](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/getting-started-with-behave-writing-cucumber-tests-in-vs-code/4496865) (techcommunity.microsoft.com)  
7. [YouTube · RCV Academy](https://www.youtube.com/watch?v=8ofueOBRbHI) (youtube.com)  
8. [Gherkin Behave](https://marketplace.visualstudio.com/items?itemName=wirklich.gherkin-behave) (marketplace.visualstudio.com)  
9. [GitHub](https://github.com/jimasp/behave-vsc/blob/main/README.md) (github.com)  
10. [TestMu AI](https://www.testmuai.com/learning-hub/python-behave/) (testmuai.com)
