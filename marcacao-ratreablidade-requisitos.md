# *Técnicas Estruturadas, Marcação e Rastreabilidade de Requisitos

>Este documento define as **diretrizes** para a estruturação, marcação e rastreabilidade integral de dados no contexto de desenvolvimento de sistemas e engenharia de software. Seu objetivo principal é **padronizar as técnicas de marcação textual**, a **anotação de metadados** e os **mecanismos de rastreabilidade de requisitos** ao longo de todo o ciclo de vida do projeto.

O escopo desta documentação abrange:

- a aplicação prática de marcação embutida (*inline markup*);
- a atribuição de identificadores únicos persistentes;
- a anotação semântica padronizada;
- a incorporação de esquemas estruturados especializados;
- a auditoria de consistência lógica e operacional.

Após a identificação inicial dos trechos relevantes em documentos de elicitação, entrevistas ou levantamentos de requisitos, aplica-se a marcação formal. Esse processo visa estruturar, categorizar e gerenciar as necessidades do sistema, garantindo transparência entre a equipe de desenvolvimento, analistas e partes interessadas. As principais técnicas que inserem elementos e atributos XML ou HTML diretamente no fluxo textual para assegurar a rastreabilidade integral abrangem um conjunto robusto de metodologias.

# 1. Marcação Embutida (Inline Markup)

A marcação embutida consiste em envolver partes específicas do texto com tags que carregam identificadores únicos ou atributos de controle de versão. É amplamente aplicada em engenharia de requisitos, documentação técnica e auditoria de alterações.

## 1.1. Tags HTML de Controle de Edição e Revisão**

As tags de controle de revisão registram modificações diretamente no fluxo textual. A tag `<ins>` (*inserted*) sinaliza trechos ou conteúdos novos adicionados ao documento, enquanto a tag `<del>` (*deleted*) identifica formalmente as informações removidas. Elas registram a autoria, a justificativa e a data da alteração por meio dos atributos `datetime` e `cite`.

```xml
<ins datetime="2026-11-12" cite="#ref1">texto inserido</ins> e <del>texto removido</del>.
```

## 1.2. Elementos de Âncora Textual e Identificadores de Tags**

A utilização de identificadores (como `id` e `name`) em elementos de âncora textual (ex.: `<p id="REQ-042">` ou `<span id="sec-1.2">`) cria pontos de referência exatos no texto. Essa prática facilita a navegação por meio de hiperlinks diretos, viabiliza a geração de sumários dinâmicos e simplifica a implementação de referências cruzadas entre diferentes seções.

```xml
<span id="sec-2.1">Capítulo 2</span>
```

## 1.3. Atributos Customizados em Tags**

A utilização de atributos customizados (como `data-*` no HTML5) permite associar metadados, identificadores de requisitos ou informações programáticas diretamente aos elementos textuais. Essa prática facilita a extração automatizada de dados por scripts e pipelines de integração contínua, assegurando a rastreabilidade entre o texto e sistemas externos (como gerenciadores de tarefas) sem comprometer a renderização visual.

```xml
<p data-req-id="REQ-889">Requisito de sistema</p>
```

## 1.4. Metadados Estruturados e Esquemas Personalizados**

A incorporação de metadados estruturados e esquemas personalizados estabelece uma camada semântica robusta. Essa abordagem mapeia dependências e históricos de alterações de forma transparente.

**Exemplo 1: Schema.org com Microdata** 

A anotação via Microdata define a semântica de entidades (como especificações técnicas), permitindo que ferramentas automáticas identifiquem versões e dependências operacionais.

```xml
<div itemscope itemtype="https://schema.org/TechArticle">
  <h1 itemprop="headline">Especificação de Requisitos de Software</h1>
  <p>Versão: <span itemprop="version">2.4.0</span></p>
  <div itemprop="dependencies" itemscope itemtype="https://schema.org/SoftwareSourceCode">
    <p>Módulo Relacionado: <span itemprop="codeRepository">https://github.com/org/core-module</span></p>
  </div>
</div>
```

**Exemplo 2: Namespaces XML Customizados (ReqIF/Custom)** 

Esquemas XML estendem a estrutura textual com atributos de engenharia (prioridade, status e rastreabilidade bidirecional entre requisitos e testes).

```xml
<req:specification xmlns:req="http://www.example.org/requirements/v1">
  <req:item id="REQ-2026-088" priority="high" status="approved">
    <req:statement>O sistema deve realizar a conciliação de dados em menos de 2 segundos.</req:statement>
    <req:verification-method>Automated Test</req:verification-method>
    <req:trace-link target="TEST-SUITE-402" type="verifiedBy"/>
  </req:item>
</req:specification>
```

**Exemplo 3: Dublin Core Embutido em RDF/XML** 

A integração do padrão Dublin Core provê um mecanismo auditável para rastrear a procedência das informações documentais.

```xml
<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"
         xmlns:dc="http://purl.org/dc/terms/">
  <rdf:Description rdf:about="#sec-1.4">
    <dc:title>Metadados Estruturados e Esquemas Personalizados</dc:title>
    <dc:creator>Equipe de Arquitetura</dc:creator>
    <dc:modified>2026-11-12</dc:modified>
  </rdf:Description>
</rdf:RDF>
```

#2. Atribuição de Identificadores Únicos Persistentes**

* **DOI (Identificador Digital de Objeto):** 

  `<article doi="10.1000/182">`

* **URNs (Nomes de Recursos Uniformes):**

   `urn:isbn:978-3-16-148410-0`

* **UUIDs:** 

  `id="f81d4fae-7dec-11d0-a765-00a0c91e6bf6"`

#3. Anotação Semântica Padronizada**

* **RDFa Embutido:** `<span property="dc:creator" resource="urn:person:john-doe">John Doe</span>`  
* **HTML Microdata:** `<div itemscope itemtype="[http://schema.org/Book](http://schema.org/Book)"><span itemprop="name">Título</span></div>`  
* **JSON-LD:** `<script type="application/ld+json">{"@context": "[https://schema.org](https://schema.org)", "@type": "Article"}</script>`

#4. Incorporação de Esquemas Estruturados Especializados**

##4.1. Metadados XMP**

Pacotes de metadados XMP (*Extensible Metadata Platform*) são incorporados em arquivos binários (como PDF ou SVG) para documentar a proveniência, autoria e formato dos documentos de especificação técnica.

##4.2. Doc-as-Code (AsciiDoc/Markdown + XML)**

O uso de comentários estruturados (ex.: `<!-- trace: REQ-104 -->`) viabiliza o mapeamento direto de sentenças a requisitos de sistema e metadados de auditoria, sem depender de bancos de dados externos.

#5. Aplicações Práticas e Marcação por Delimitadores XML**

Em ferramentas modernas de gestão de requisitos e ambientes de integração contínua, os trechos identificados em auditorias e transcrições de elicitação são delimitados por etiquetas (*tags*) padronizadas em XML. Essa abordagem garante a rastreabilidade lógica do conhecimento técnico, habilitando a automação de processos essenciais para a equipe de engenharia e negócios:

##Comparação das Técnicas**

| Técnica | Formato Base | Foco Principal de Rastreabilidade | Exemplo no Corpo do Texto |
| ----- | :---: | ----- | ----- |
| **Âncoras e IDs** | HTML / XML | Localização exata e links diretos para trechos | `<span id="REQ-101">O sistema deve...</span>` |
| **Tags de Revisão** | HTML / OOXML | Histórico de alterações, autoria e data | `<del datetime="2026-10-01">Texto antigo</del>` |
| **Padrão TEI** | XML | Crítica textual, fontes históricas e variantes | `<seg xml:id="s1" corresp="#fonteA">Trecho</seg>` |
| **RDFa / Microdata** | HTML | Proveniência de dados e web semântica | `<p property="prov:wasDerivedFrom">Dado</p>` |

```xml
<requisito id="REQ-001" categoria="seguranca" modulo="autenticacao" equipe="Squad Alpha">
  <papel>Administrador de Sistemas</papel>
  <acao>Auditoria de logs e conciliação de acessos</acao>
  <beneficio>Precisão na identificação de anomalias e conformidade com LGPD</beneficio>
</requisito>
```

* **Extração Automatizada:** Softwares de *parsing* varrem os documentos-fonte e compilam instantaneamente os trechos etiquetados em listas centralizadas. Isso otimiza o tempo de triagem das equipes, garante a atualização contínua dos relatórios de especificações e reduz erros na consolidação de evidências colhidas em reuniões.  
* **Geração de Matrizes de Rastreabilidade:** A marcação viabiliza o mapeamento automático de dependências entre requisitos, casos de teste, gravações de sessões de UX e artefatos de código. É possível acompanhar o impacto de alterações em tempo real, assegurando a cobertura integral das demandas operacionais do projeto.  
* **Integração Contínua de Dados Técnicos:** Ao estruturar as evidências textuais, facilita-se o consumo dos dados por APIs, plataformas de métricas e repositórios de CI/CD. Esse fluxo favorece a sincronização imediata entre dicionários de dados mestres e bases externas.  
* **Padronização de Taxonomias e Atributos:** O uso de esquemas XML assegura que atributos-chave (como perfis de acesso, eventos de sistema e *timestamps*) sejam registrados sob metadados uniformes e interoperáveis em toda a organização corporativa.  
* **Interoperabilidade e Exportação:** A estruturação em XML permite a exportação direta de dados entre sistemas heterogêneos institucionais, possibilitando o intercâmbio de cadastros entre diferentes parceiros e departamentos sem perda de contextualização.  
* **Auditoria Automática de Consistência:** Validadores XML automatizados identificam inconsistências de nomenclatura, duplicidade de registros ou lacunas de informação diretamente durante o fluxo de inserção de requisitos, antes da homologação final.  
* **Preservação Histórica e Versionamento:** A manutenção baseada em XML permite o versionamento cronológico das evidências ao longo de Sprints e ciclos de *release*. Cada alteração no status de um requisito fica registrada com carimbo de data e hora para auditorias retroativas.

#6. Mapeamento Estruturado para Histórias de Usuário (*User Stories*)**

Durante a decomposição analítica das demandas, os Product Owners (POs) e analistas destacam as três dimensões essenciais da necessidade informada no relato textual ou nas auditorias de processos:

* **O Papel (Quem):** Identifica o ator, perfil de acesso ou persona (ex.: Administrador, Usuário Final, Auditor Financeiro).  
* **A Ação (O quê):** Especifica a funcionalidade, operação ou tarefa necessária (ex.: conciliação de relatórios, processamento de pagamentos em lote).  
* **O Benefício (Por quê):** Explicita o valor agregado ou motivo de negócio (ex.: precisão na tomada de decisão, mitigação de riscos, redução de tempo operacional).

Cada requisito levantado é formalmente convertido no formato padrão de desenvolvimento ágil: *"Como [papel], eu quero [ação], para [benefício]"*, complementado por critérios claros de aceitação.

#7. Técnicas de Rastreabilidade e Frameworks de Leitura Ativa**

O objetivo da rastreabilidade é garantir o controle sobre a procedência de cada informação, estabelecendo conexões verificáveis entre os dados brutos e os artefatos finais de arquitetura:

* **Sistema de Coordenadas (Localização Exata):** Registro da localização espacial e temporal do trecho. Anota-se o identificador do documento, página, parágrafo ou exatidão de tempo em gravações (ex.: `[DOC01, p. 42, §3]` ou `[Gravação UX99, 4:48:19]`).  
* **Etiquetas e Metadados (*Tagging*):** Aplicação de palavras-chave (ex.: `#regra-de-negocio`, `#risco-legal`, `#auditoria-sistema`). Essa taxonomia permite agrupar trechos de múltiplos documentos sob uma mesma categoria analítica.  
* **Identificadores Únicos (IDs):** Atribuição de códigos sequenciais (ex.: `REQ-001` para requisitos, `INT26-001` para evidências de entrevistas).  
* **Links Bidirecionais (Método Zettelkasten):** Conexão direta entre notas. Sempre que um trecho for marcado, associa-se o código da evidência prévia que valida a informação (ex.: a evidência da entrevista `INT26-014` vincula-se diretamente ao Requisito `REQ-001`, que por sua vez se conecta ao Caso de Teste `CT-105`).

##7.1. Frameworks Clássicos de Leitura Ativa e Documentação**

* **Método Cornell:** Divida a página de anotações em três áreas (notas principais, palavras-chave na margem esquerda e resumo no rodapé). As palavras-chave servem como rastreadores para localizar os detalhes na coluna principal.  
* **Sistema SQ3R:** Transforme os subtítulos do texto em perguntas antes de ler. Durante a leitura de elicitação, marque apenas os trechos que respondem diretamente a essas perguntas.  
* **Matriz de Rastreabilidade:** Crie uma tabela simples associando o ID da Marcação, o Trecho Original, a Localização no documento primário e a Funcionalidade Sistêmica correspondente.