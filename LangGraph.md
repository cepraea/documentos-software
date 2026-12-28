# LangGraph: O que é, como usar e suas funcionalidades

Você já imaginou coordenar vários agentes de IA trabalhando juntos, cada um responsável por uma parte específica da automação? Essa é exatamente a proposta do LangGraph.

Ao longo deste artigo, vamos explorar o que é o LangGraph, suas principais funcionalidades, casos de uso e como criar seu primeiro projeto com LangGraph.

Meu recado de costume: pega o café, conserta a postura na cadeira e vamos mergulhar fundo no universo dessa ferramenta de IA.

---
## O que é o LangGraph?

O LangGraph é um framework do ecossistema LangChain concebido para facilitar a criação e orquestração de agentes de IA baseados em modelos de linguagem de grande porte, também conhecidos como LLMs (Large Language Models).

Ele permite definir, coordenar e executar fluxos de trabalho complexos utilizando uma estrutura orientada a grafos, onde cada nó representa uma etapa computacional e suas conexões determinam o fluxo de dados e de controle entre as etapas.

Isso torna possível construir sistemas multiagentes robustos e escaláveis, com gerenciamento de estado ao longo do tempo e lógica condicional, indo além dos encadeamentos lineares comuns em soluções tradicionais.

---

## A importância do LangGraph no contexto de automações multiagentes

O LangGraph é fundamental no contexto de automação multiagente porque oferece uma estrutura clara e flexível para orquestrar múltiplos agentes de IA de forma coordenada e eficiente, possibilitando que cada agente execute tarefas específicas dentro de um fluxo controlado por grafos.

Essa abordagem facilita a gestão de estados complexos, favorece a interação dinâmica entre agentes e viabiliza a tomada de decisões baseadas em contexto.

O que é essencial para construir sistemas automatizados avançados, capazes de realizar processos colaborativos e adaptativos em ambientes diversos.

Assim, o LangGraph contribui diretamente para o desenvolvimento de soluções mais robustas e inteligentes no campo das automações multiagentes, superando as limitações dos métodos tradicionais baseados em sequenciamento linear.

---

## Como o LangGraph funciona? 

O funcionamento do LangGraph baseia-se em grafos direcionados, nos quais o estado da aplicação é mantido e atualizado conforme os nós são executados.

Assim, permite que o fluxo de execução dependa do histórico, de variáveis internas e de dados contextuais acumulados ao longo do processo.

Esse modelo o torna adequado para cenários que demandam processos de raciocínio em múltiplas etapas, orquestração de agentes inteligentes e fluxos de trabalho condicionais, como chatbots avançados e sistemas colaborativos distribuídos.

---

## Principais funcionalidades do LangGraph

Existem características e funcionalidades que tornam o LangGraph uma ferramenta poderosa e versátil para o desenvolvimento de soluções avançadas em Inteligência Artificial. 

Algumas delas são:

### Definição de fluxos de trabalho:

Permite criar fluxos estruturados em grafos, onde cada nó representa uma tarefa e as conexões definem a sequência e condições para execução, facilitando processos complexos e dinâmicos.

### Gerenciamento automático de estado:

Mantém a persistência das informações ao longo da execução, permitindo que os agentes continuem tarefas com contexto e histórico, inclusive após pausas ou interrupções.

### Coordenação de agentes autônomos

Suporta agentes independentes que executam tarefas baseadas em dados e lógica, interagindo entre si e se adaptando a novas condições, promovendo automação avançada e colaborativa.

### Integração com APIs

Facilita a conexão com outras APIs e ferramentas de IA para ampliar funcionalidades e dados disponíveis nos fluxos. 

### Personalização e escalabilidade

Permite ajustar o comportamento dos agentes às necessidades específicas do projeto, suportando grande volume de interações e múltiplos agentes simultâneos. 

### Execução otimizada e orquestração inteligente

Compila o grafo em um objeto eficiente que gerencia chamadas, mantém estados globais e controla o fluxo incluindo loops condicionais, execução paralela e inserção humana quando necessário. 

Não podemos esquecer que, como toda boa tecnologia disponível, o LangGraph também possui uma documentação oficial. 
**Acesse aqui:** [Documentação LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)

---

## Benefícios de usar o LangGraph

O LangGraph traz benefícios significativos para o desenvolvimento de sistemas de IA ao simplificar a criação e coordenação de fluxos multiagentes. Podemos citar:

### Simplificação do desenvolvimento

O LangGraph abstrai as complexidades do gerenciamento de estado e da coordenação de agentes, acelerando a criação de fluxos complexos e minimizando erros.

## Persistência de contexto

Agentes mantêm informações entre sessões, o que evita a necessidade de criar soluções próprias para armazenamento e melhora a experiência e confiabilidade das aplicações. 

### Visualização e depuração

Possui gestão visual dos fluxos, o que torna mais fácil monitorar os estados e decisões dos agentes em cada etapa do processo. 

### Extensibilidade

Trabalha integrado ao ecossistema LangChain e oferece componentes para personalização total, suportando sistemas complexos e escaláveis. 

### Controle e moderação

Inclui suporte para supervisão humana em tempo real, com aprovações e moderação para garantir decisões seguras e alinhadas com requisitos do negócio. 

---

## Como começar com o LangGraph? 

Uma das maneiras de começar a explorar o LangGraph é usá-lo direto no seu navegador com o Google Colab, sem precisar instalar nada localmente.

### Etapa 1: Instalação do LangGraph no Google Colab 

1. Acesse um novo notebook no Google Colab.
2. Em uma célula de código digite o seguinte comando: 
```python
# Instalar bibliotecas necessárias
!pip install -q -U langgraph langchain-openai
```
4. Execute a célula (use o botão “Play” ou o atalho “Ctrl + Enter”). 
5. Aguarde a instalação e pronto, já temos o LangGraph no Google Colab. 
6. Por fim, clique no botão “+ Código” para criar uma nova célula e verifique a instalação executando o comando: 
```python
   !pip show langgraph
```

Se a instalação foi concluída com sucesso, será possível visualizar algumas informações do LangGraph. 

Captura de tela do Google Colab com notebook em português instalando o pacote LangGraph para Python, exibindo versão 1.0.3 e dependências para desenvolvimento de aplicações com LLMs. 

### Etapa 2: Criando uma API Key 

Antes de começar a criar um projeto com o LangGraph, será necessário ter em mãos uma API Key da OpenAI (empresa criadora do ChatGPT).

Uma API Key funciona como uma chave que permite a conexão com serviços da OpenAI e use seus modelos de linguagem (como o GPT-4) em seus projetos.

Passo a passo 
1. Acesse a página de API Keys da OpenAI: platform.openai.com/api-keys. 
2. Clique em “Login” ou em “Sign Up” (caso você não tenha uma conta ainda). 
3. Após o login, clique no botão “Create new secret key” no canto superior direito da tela. No campo “Name”, digite um nome para a chave. Por exemplo: “LangGraph Key”. 
4. Por fim, clique em “Create secret key” e uma janela com a chave será exibida. 
5. Clique em “Copy” para copiar a chave e depois em “Done” para fechar a janela. 
6. Cole essa chave (imediatamente) em algum editor de texto no seu computador para não perder. 

Observação: Nunca compartilhe a sua chave publicamente (no GitHub ou em fóruns), é de extrema importância que só você tenha a visualização completa dela!

### Etapa 3: Configurando um secret no Google Colab 

E agora precisamos configurar a chave de API como um “secret” no Google Colab. Para isso:

Na barra lateral esquerda do Google Colab, clique no botão de chave, chamado de “Secrets”. 
Clique em “+ Adicionar novo secret”. 
No campo “Nome”, digite: “OPENAI_API_KEY”. No campo “Valor”, cole aquela chave de API criada no site da OpenAI. 
Habilite o acesso ao notebook clicando na opção ao lado do nome da chave. 

### Etapa 4: Configurando o ambiente do LangGraph 

Agora estamos prontos para executar algumas instruções iniciais para o funcionamento do LangGraph. 

Para isso, crie uma nova célula de código e insira os comandos abaixo:
```python
import os
# Permite usar os secrets
from google.colab import userdata
# Pegando a chave da OpenAI de forma segura
os.environ['OPENAI_API_KEY']=userdata.get('OPENAI_API_KEY')
```
Por fim, execute o bloco de código!

Notebook Colab em português configurando LangGraph para Python, com instalação via pip, verificação da versão 1.0.3 e uso seguro da chave da API da OpenAI com userdata. 

### Etapa 5: Criando um projeto LangGraph

Segue abaixo o código de um projeto completo no LangGraph. Digite o código em uma nova célula do Colab e leia os comentários que explicam cada etapa do processo:

```python
# Projeto LangGraph
# Importações principais
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from typing import TypedDict
# Definição do estado global
class Estado(TypedDict):
    pergunta: str
    resposta: str
# Iniciando o modelo LLM
modelo = ChatOpenAI(model="gpt-4o-mini")
# Nó 1: Recebe e exibe a pergunta
def no_receber_pergunta(state: Estado):
    print("🔹 Pergunta recebida:", state["pergunta"])
    return state
# Nó 2: Gera a resposta via LLM e salva no estado
def no_gerar_resposta(state: Estado):
    pergunta = state["pergunta"]
    resposta = modelo.invoke(pergunta)  # Chamada ao LLM
    state["resposta"] = resposta.content
    print("🔹 Resposta gerada com sucesso.")
    return state
# Construindo o grafo
grafo = StateGraph(Estado)
grafo.add_node("receber_pergunta", no_receber_pergunta)
grafo.add_node("gerar_resposta", no_gerar_resposta)
grafo.add_edge("receber_pergunta", "gerar_resposta")
grafo.add_edge("gerar_resposta", END)
# Definindo início do fluxo
grafo.set_entry_point("receber_pergunta")
# Compila o grafo
app = grafo.compile()
```
Só após a leitura dos comentários e entendimento de cada passo do projeto, execute o código. E calma… nada acontece após a execução. Essa parte vem agora:

Em uma nova célula, digite o seguinte código:

```python
# Executando o grafo
estado_inicial = {
    "pergunta": "Explique o que é o LangGraph de forma simples.",
    "resposta": ""
}
resultado = app.invoke(estado_inicial)
print("\n===== Resposta do agente =====")
print(resultado["resposta"])
```

Agora basta executá-lo, aguardar a resposta e pronto! Você já conseguiu dar os seus primeiros passos com o LangGraph.

Aproveite para personalizar o código como você quiser, use sua criatividade.

Execução de agente LangGraph em notebook Colab com pergunta em português sobre o que é LangGraph, gerando resposta automática que explica sua função como ferramenta que une linguagem natural e gráficos de conhecimento. Casos de uso do LangGraph O LangGraph é uma ferramenta versátil que pode ser aplicada em diversos contextos.

Seja no desenvolvimento de chatbots mais avançados ou de assistentes virtuais, ele permite criar soluções capazes de automatizar processos complexos e melhorar a experiência do usuário, atendendo a diferentes setores e demandas de forma eficiente. Alguns casos de uso:

Chatbots avançados 

O LangGraph permite criar chatbots avançados que conseguem entender contextos complexos e manter o histórico completo das conversas, o que resulta em respostas coerentes e personalizadas mesmo em interações longas e multifacetadas. Com a capacidade de coordenar múltiplos agentes que executam funções específicas, esses chatbots podem alternar entre diferentes tópicos de maneira fluida, melhorando significativamente a experiência do usuário ao oferecer suporte proativo e soluções eficazes.

Assistentes virtuais inteligentes Com o LangGraph, é possível desenvolver assistentes virtuais capazes de realizar tarefas complexas, como agendar compromissos levando em conta múltiplos fatores e preferências do usuário.

Esses assistentes automatizam processos que normalmente demandam intervenção humana, integrando-se a sistemas externos para coletar informações e tomar decisões dinâmicas, o que aumenta a produtividade e reduz o tempo gasto em tarefas repetitivas.

Monitoramento de saúde LangGraph viabiliza a orquestração de agentes para monitoramento contínuo de pacientes, análise detalhada de dados clínicos e resposta automatizada a emergências.

Isso contribui para melhorar a precisão e agilidade no atendimento médico, permitindo que intervenções sejam feitas rapidamente com base em dados atualizados, além de facilitar o acompanhamento personalizado da saúde dos pacientes em tempo real.

Detecção de fraudes e análise de dados Em setores como o financeiro, o LangGraph pode ser usado para construir fluxos de decisão complexos que identificam fraudes ao avaliar múltiplos critérios e manter o contexto das transações ao longo do processo.

Essa orquestração permite analisar dados em várias etapas, envolver especialistas quando necessário e tomar decisões rápidas e precisas, aumentando a segurança e a confiabilidade dos sistemas financeiros.

Ensino e aprendizado O uso de inteligência artificial na educação não é mais um processo de inovação, mas uma necessidade.

Nesse contexto, Oo LangGraph pode ser utilizado para criar ambientes de aprendizagem personalizados, nos quais múltiplos agentes avaliam o progresso dos estudantes, oferecem exercícios sob medida e fornecem feedback em tempo real.

Essa abordagem permite manter um acompanhamento contínuo e eficaz do desempenho e das preferências individuais, potencializando a experiência educacional e favorecendo o aprendizado adaptativo e interativo.

Integração do LangGraph com outras ferramentas A integração do LangGraph com outras ferramentas é um dos seus maiores diferenciais, permitindo que agentes criados com ele acessem uma ampla gama de recursos externos de forma direta e eficiente.

Por ser parte do ecossistema LangChain, o LangGraph pode conectar-se facilmente a diversos modelos de linguagem, fornecedores de IA como OpenAI, Anthropic, Hugging Face, Azuree Google Cloud. Além disso, também há integração com APIs externas, bancos de dados e ferramentas de busca.

Essa capacidade torna possível que, durante a execução de um fluxo de trabalho, os agentes utilizem serviços especializados, consultem informações em tempo real e façam chamadas a APIs, tudo orquestrado de maneira coesa dentro do grafo.

Integração com LangSmith Além disso, o LangGraph integra-se com plataformas de monitoramento como o LangSmith, que facilita a análise e a depuração dos agentes, permitindo rastrear o desempenho de cada etapa e identificar possíveis gargalos ou erros.

Essa interoperabilidade faz do LangGraph uma ferramenta poderosa para construir sistemas de IA complexos e adaptáveis, que combinam o melhor de múltiplas tecnologias sem a necessidade de desenvolver tudo do zero, acelerando o desenvolvimento e garantindo maior robustez e flexibilidade.

Conclusão Ao longo do artigo, vimos como o LangGraph amplia o potencial das automações multiagentes, permitindo criar fluxos robustos, adaptativos e transparentes.

Também exploramos suas funcionalidades, integrações, benefícios e casos de uso. Evidenciando como o framework se destaca ao unir flexibilidade, escalabilidade e profundidade técnica.

Em um cenário onde aplicações de IA demandam cada vez mais autonomia e controle, o LangGraph surge não apenas como uma solução poderosa, mas como uma base sólida para o futuro de automações inteligentes.

Carreira de Especialista em IA Não pare por aqui! você pode se especializar ainda mais: o universo da IA está evoluindo rápido, e quem domina ferramentas como o LangGraph está sempre um passo à frente. Descubra a Carreira de Especialista em IA da Alura e comece hoje mesmo a construir seu lugar nessa revolução.

FAQ | Perguntas frequentes sobre LangGraph

O que é o LangGraph e para que ele serve? LangGraph é um framework Python que permite construir fluxos de trabalho de Inteligência Artificial com estado persistente usando estruturas baseadas em grafos. Ele é ideal para criar agentes de IA complexos que podem se adaptar dinamicamente a condições, entradas do usuário e resultados.

Quais são as principais vantagens do LangGraph sobre outras ferramentas de IA? Além da coordenação multiagente e suporte ao estado persistente, o LangGraph possibilita ramificações condicionais, loops, tratamento de erros e intervenção humana nos fluxos de trabalho, dando flexibilidade e robustez para aplicações avançadas como chatbots e sistemas colaborativos.

Como o LangGraph gerencia o estado e a memória durante a execução? O LangGraph mantém o estado global durante todo o ciclo de vida do fluxo de trabalho, armazenando informações importantes que permitem gerenciar conversas e tarefas de longa duração sem perda de contexto. Ele também facilita a integração com componentes de memória, como bancos de dados vetoriais.

LangGraph é compatível com quais modelos e serviços de IA? Ele integra-se facilmente com os principais provedores de modelos LLM, como OpenAI, Anthropic, Hugging Face e serviços em nuvem como Azure e Google Cloud. Também suporta chamadas diretas a APIs externas, facilitando a ampliação das capacidades dos agentes.

Preciso usar LangChain para utilizar o LangGraph? Não é obrigatório usar LangChain para utilizar o LangGraph. Embora façam parte do mesmo ecossistema e possam ser integrados, o LangGraph é um framework independente focado na orquestração de agentes com grafos e estado persistente.

Qual é o custo para usar o LangGraph? O LangGraph é um software open source gratuito para uso e desenvolvimento. Entretanto, custos adicionais podem ocorrer ao integrar provedores externos de modelos LLM ou serviços em nuvem, que possuem suas próprias políticas de cobrança.

