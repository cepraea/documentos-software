# Mapa de Recursos do StrictDoc

- **UID:** `SDOC_FEATURE_MAP`
- **Versão:** Commit do Git: `5ab61c5`, Branch do Git: `HEAD`
- **Data:** `2026-12-11 11:49:04`

Este documento fornece uma visão geral abrangente de todos os recursos disponíveis no StrictDoc, da perspectiva do usuário. Inclui descrições e capturas de tela relevantes para ilustrar a funcionalidade de cada recurso. Cada entrada está vinculada à documentação adicional, como o [Guia do Usuário do StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG), que oferece mais detalhes, instruções de uso e exemplos para ajudar os usuários a entender e utilizar efetivamente os recursos do StrictDoc.

---

## 1. Marcação de texto SDoc

- **MID (Seção):** `01c07ca347a24181a92a5be6c8431094`
- **UID:** `SECTION-FM-SDoc-text-markup`

### 1.1. Definição

- **MID (Seção):** `dfd4d2d77c7247819e476f360ffff639`

#### 1.1.1. Marcação de texto SDoc

- **MID:** `4c40803dd0f04af88fd722ba6b732270`
- **UID:** `SDOC-FEAT-1`
- **Status:** `Stable`

A linguagem de marcação SDoc é um formato híbrido inspirado em TOML, YAML, ASN.1 e HTML/XML, projetado especificamente para estruturar documentos técnicos com grandes volumes de requisitos. Ela visa codificar documentos que abrangem desde várias centenas até alguns milhares de páginas A4 impressas, mantendo o ruído de marcação mínimo para preservar a legibilidade. O formato suporta tanto estruturas rasas quanto profundamente aninhadas, acomodando até 9–10 níveis de aninhamento de capítulos, e permite múltiplos campos de metainformação ao redor de cada requisito.

**Documentação:**

- [6. Sintaxe SDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-SDoc-syntax)

### 1.2. Caso de uso

- **MID:** `3f422abd9abe4717a995ae4150df12e3`

O principal caso de uso do SDoc é modelar a estrutura de um documento técnico composto por dezenas ou centenas de requisitos técnicos. Os seguintes requisitos de alto nível para a marcação são, portanto, relevantes:

- Codificar documentos de tamanho razoável (até várias centenas ou alguns milhares de páginas A4 impressas).
- Visualizar grandes blocos de texto de requisitos sem excesso de ruído de marcação.
- Suportar documentos com estrutura aninhada (2–4 níveis) ou profundamente aninhada (especificações técnicas detalhadas com até 9–10 níveis de aninhamento de capítulos).
- Suportar múltiplos campos para metainformações de requisitos, fazendo com que um requisito pareça "um texto com algumas metainformações ao redor".

A marcação SDoc tem se mantido bastante estável desde sua criação, mas a flexibilidade do analisador TextX permite modificações fáceis na linguagem em caso de evoluções futuras. Qualquer feedback sobre o design atual da linguagem de marcação é bem-vindo.

### 1.3. Inspirações

- **MID:** `fa7b37153def4eb4a6e9dcee079cba2a`

A marcação SDoc é um híbrido de TOML e YAML com alguma influência de HTML/XML e [ASN.1](https://en.wikipedia.org/wiki/ASN.1). O uso de cada um desses formatos como está — bem como do formato JSON — foi considerado, mas descartado durante o design.

**TOML: sintaxe de colchetes**

Do TOML, o StrictDoc herdou a sintaxe de colchetes `[]` para criar os blocos `[REQUIREMENT]`, `[SECTION]` e outros, mas utiliza sintaxe semelhante à do YAML para os campos desses blocos. Por exemplo:

```sdoc
[REQUIREMENT]
TITLE: Requirement ABC
STATEMENT: The system A shall do B when C.
```

**TOML/YAML: arrays e dicionários**

O StrictDoc possui suporte rudimentar a arrays e dicionários. Por exemplo, a sintaxe para definir a `[GRAMMAR]` do documento assemelha-se ao que seria um array de registros em YAML:

```sdoc
[GRAMMAR]
ELEMENTS:
- TAG: REQUIREMENT
  FIELDS:
  - TITLE: UID
    TYPE: String
    REQUIRED: True
  - TITLE: LEVEL
    TYPE: String
    REQUIRED: False
```

**Capitalização de palavras-chave reservadas do ASN.1**

Do ASN.1, o StrictDoc adota a ideia de manter todos os campos reservados em letras maiúsculas. Isso ajuda a distinguir visualmente o conteúdo da gramática do conteúdo do usuário.

**Seções aninhadas**

Do HTML, adotou-se a ideia de tags de abertura e fechamento para evitar a indentação excessiva que seria necessária para suportar documentos profundamente aninhados com até 6 ou 8 níveis (por exemplo, `1.1.1.1.1.1.1...`):

```sdoc
[SECTION](SECTION)
TITLE: Section 1

[SECTION](SECTION)
TITLE: Section 1.1
...

[/SECTION](/SECTION)

[/SECTION](/SECTION)
```

Adotar HTML ou XML diretamente não pareceu uma boa opção devido ao forte ruído visual gerado ao redor do conteúdo real pelas tags delimitadoras.

**Strings de múltiplas linhas**

O suporte a strings de múltiplas linhas é feito por uma solução personalizada que evita o aninhamento de texto multilinha e indica visualmente o início e o fim da string de maneira inequívoca. Eis como uma string multilinha é declarada:

```sdoc
[REQUIREMENT]
TITLE: Requirement ABC
STATEMENT: >>>
The multiline requirement statement without any nesting.
<<<
```

**Opções descartadas**

Adotar TOML ou YAML diretamente não pareceu uma boa opção porque esses formatos foram projetados para arquivos de configuração ou serialização de dados, e não para documentos extensos com centenas de requisitos. Os problemas mais evidentes ao reutilizar TOML ou YAML diretamente seriam codificar documentos profundamente aninhados e suportar strings de múltiplas linhas legíveis e não aninhadas.

### 1.4. Capturas de tela

- **MID:** `87b1538be72a4ff7945b5bb95f856471`

![Captura de tela demonstrando a sintaxe de marcação SDoc em um editor de texto](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_SDoc.png)

---

## 2. Exportação HTML

- **MID (Seção):** `27bb9f0875d84d79bb882f6ca98ee1fa`

### 2.1. Definição

- **MID (Seção):** `4a0844b5938a488a89ac4b379fc7d956`

#### 2.1.1. Exportação HTML do StrictDoc

- **MID:** `8e6604c8b27b450cbd21c12dc8572291`
- **UID:** `SDOC-FEAT-2`

O recurso de exportação HTML estática do StrictDoc permite gerar documentação abrangente a partir de arquivos `.sdoc` em um formato HTML bem estruturado. Ele utiliza uma representação eficiente em memória das árvores de documentos, suportando documentos em larga escala com milhares de requisitos mantendo bom desempenho. A saída HTML preserva a hierarquia de requisitos, incluindo relações pai-filho, para facilitar a rastreabilidade e a análise de cobertura. Além disso, o mecanismo de geração incremental do StrictDoc garante atualizações rápidas ao regenerar apenas documentos modificados, viabilizando o manuseio eficiente de especificações extensas.

**Documentação:**

- [4.1. Exportação HTML estática](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Static-HTML-export)

### 2.2. Capturas de tela

- **MID:** `4e46063e2031418298b55a1861179900`

![Captura de tela da exportação HTML do StrictDoc exibindo a árvore de documentos do projeto](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_HTMLExport_01_Index.png)

---

## 3. Interface gráfica de usuário baseada na web

- **MID (Seção):** `3ef4254efd8547a8adaf37e100f22724`

### 3.1. Definição

- **MID (Seção):** `bd3e1273cb244616956bddfc22c05638`

#### 3.1.1. Interface gráfica de usuário baseada na web do StrictDoc

- **MID:** `2c1cde585d5944b5b7b5a0d5f72a98ed`
- **UID:** `SDOC-FEAT-3`
- **Status:** `Stable`

O StrictDoc apresenta uma interface web editável que permite aos usuários visualizar e modificar requisitos diretamente no navegador. Essa interface oferece uma maneira amigável de interagir com arquivos `.sdoc`, permitindo a edição em tempo real de documentos e requisitos. As alterações feitas pela interface web são salvas automaticamente de volta nos arquivos de texto originais, garantindo a sincronização entre a interface do usuário e a estrutura subjacente do documento. A interface web também suporta a visualização de hierarquias e relações de requisitos, facilitando o gerenciamento de documentos complexos com múltiplos níveis aninhados e requisitos vinculados.

**Documentação:**

- [4.2. Servidor web](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Web-server)
- [24.2. Limitações da interface web do usuário](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_LIMIT_WEB)

### 3.2. Capturas de tela

- **MID:** `6b5989db0e984c42b12440993c885987`

![Captura de tela da interface web do StrictDoc exibindo a visualização de documentos](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_WebUI.png)

![Captura de tela da interface web do StrictDoc exibindo a edição de requisitos](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_WebUI_2.png)

---

## 4. Rastreabilidade entre requisitos e código-fonte

- **MID (Seção):** `5ac3e3c690494371bd9de04be5eae0b0`

### 4.1. Definição

- **MID (Seção):** `538d26fae4644debbc8f244709b8be7b`

#### 4.1.1. Rastreabilidade entre requisitos e código-fonte

- **MID:** `e14eee106ea443e598378e55401914dc`
- **UID:** `SDOC-FEAT-4`

O StrictDoc suporta rastreabilidade entre requisitos e código-fonte, permitindo a criação de vínculos entre requisitos especificados em arquivos `.sdoc` e arquivos de código-fonte relevantes. Esse recurso garante que cada requisito seja adequadamente atendido na implementação, associando-o aos segmentos correspondentes da base de código. Os vínculos de rastreabilidade são definidos por meio de referências personalizadas, permitindo que as equipes acompanhem quais partes do código satisfazem requisitos específicos. Essa capacidade é essencial para conformidade, validação e manutenção da consistência entre a documentação e a implementação real. Essas conexões podem ser visualizadas nas exportações HTML geradas, fornecendo uma visão clara e navegável da relação entre requisitos e código-fonte.

**Documentação:**

- [11. Rastreabilidade entre requisitos e código-fonte](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-TRACEABILITY-REQS-TO-SOURCE-CODE)

### 4.2. Capturas de tela

- **MID:** `ceec313d9ec040b9bcaaf64967ed6af8`

![Captura de tela 1 da rastreabilidade entre requisitos e código-fonte no StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_TraceabilityToSource_1.png)

![Captura de tela 2 da rastreabilidade entre requisitos e código-fonte no StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_TraceabilityToSource_2.png)

---

## 5. Gramática de documento

- **MID (Seção):** `a436d31c5f324eb0bb6b35f0a6ce598d`

### 5.1. Definição

- **MID (Seção):** `f20223cddcb14e40b45f99045e2d3a3a`

#### 5.1.1. Gramáticas de documento personalizadas

- **MID:** `0bfcb6144dde487791d4f01164dd7e7c`
- **UID:** `SDOC-FEAT-5`

O recurso "Gramática de documento" (*Document grammar*) permite estender a gramática padrão para atender às necessidades específicas do projeto, sendo particularmente útil para setores com documentação de requisitos especializada, como automotivo ou aeroespacial. Esse recurso suporta a definição de campos personalizados como `PRIORITY`, `VERIFICATION` ou tags específicas de domínio como `ASIL` para padrões de segurança automotiva. Gramáticas personalizadas são declaradas no nível do documento usando a diretiva `[GRAMMAR]`, permitindo especificar campos personalizados e seus tipos de dados, como `String`, `SingleChoice` e `MultipleChoice`. Esses campos podem ser marcados como obrigatórios, garantindo consistência nos documentos de requisitos.

**Documentação:**

- [6.3. Gramática do documento](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-DOCUMENT-GRAMMAR)

### 5.2. Capturas de tela

- **MID:** `f4763b00f9624cfd8b44f8e571f2aec6`

![Captura de tela da configuração de gramática de documento personalizada no StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_Grammar.png)

---

## 6. Documentos composáveis

- **MID (Seção):** `5b511eac439c4e0a8aa2c60499be88d0`

### 6.1. Definição

- **MID (Seção):** `ab4bc7b948154dbfbd4956d41cda8b75`

#### 6.1.1. Documentos composáveis

- **MID:** `e7b2d61545eb414f97345ecac25c52cc`
- **UID:** `SDOC-FEAT-6`

O recurso "Documentos composáveis" (*Composable Documents*) no StrictDoc permite criar documentos compostos a partir de documentos SDoc menores e independentes. Essa abordagem modular permite gerenciar cada fragmento de documento separadamente, o que é particularmente útil ao lidar com documentos de requisitos grandes e complexos.

**Documentação:**

- [6.2.6. `DOCUMENT_FROM_FILE` – Compondo documentos a partir de outros documentos](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#UG_COMPOSABLE_DOCUMENTS)

---

## 7. Exportação para RST

- **MID (Seção):** `dd4d9c0d593b46f8a0abfb3fd91356ae`

### 7.1. Definição

- **MID (Seção):** `ab0e4d27b6334b44bd4b46425842cdbe`

#### 7.1.1. Exportação para RST

- **MID:** `dd686a557c3e4e50ba89538a74d39383`
- **UID:** `SDOC-FEAT-8`
- **Status:** `Stable`

O recurso "Exportação para RST" no StrictDoc permite converter documentação SDoc para o formato reStructuredText (RST), compatível com o gerador de documentação Sphinx. Esse processo viabiliza um fluxo de conversão em duas etapas, no qual documentos SDoc podem ser exportados primeiro para RST e, em seguida, processados pelo Sphinx para gerar sites HTML, documentos PDF ou outros formatos. Esse recurso é especialmente útil para usuários que já possuem um pipeline de documentação baseado em Sphinx, integrando as capacidades de gerenciamento de requisitos do StrictDoc ao Sphinx.

**Documentação:**

- [8.2. Exportação HTML via Sphinx](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-HTML-export-via-Sphinx)
- [8.3. Exportação PDF via Sphinx/LaTeX](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-PDF-export-via-Sphinx-LaTeX)
- [24.1. Limitações do suporte a RST pelo StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_LIMIT_RST)

### 7.2. Capturas de tela

- **MID:** `f0a7041347444f3a822129120faf0fcd`

**Exportação para RST e PDF usando Sphinx/LaTeX**

![Captura de tela de documento PDF gerado a partir da exportação RST via Sphinx e LaTeX](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_RSTExport_01_SphinxPDF.png)

---

## 8. Exportação para PDF

- **MID (Seção):** `2e8e39a2198e4f8aa18a470a892e4d25`

### 8.1. Definição

- **MID (Seção):** `381ebcd10ee241aaaa9fe3654870961c`

#### 8.1.1. Exportação para PDF

- **MID:** `5be4f35be2eb49faae7c33b5a2d83251`
- **UID:** `SDOC-FEAT-10`
- **Status:** `Experimental`

O recurso HTML2PDF no StrictDoc permite a impressão em PDF baseada na web utilizando ChromeDriver e Google Chrome. Essa abordagem usa a biblioteca Python Selenium para automatizar a impressão de conteúdo HTML diretamente para o formato PDF, garantindo que o documento final reflita exatamente o conteúdo HTML renderizado no navegador. O recurso permite exportar conteúdo para PDF pela interface web ou pela interface de linha de comando, assegurando que a saída corresponda fielmente à página web, sem necessidade de formatação ou ajustes adicionais.

**Documentação:**

- [23.6. Gerador de documentos HTML2PDF](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-HTML2PDF-document-generator)

### 8.2. Capturas de tela

- **MID:** `2d8b04efe57d4c0aa543ed974ace868e`

---

## 9. Motor de consultas e tela de pesquisa

- **MID (Seção):** `15d6e791674c4c0ab54afb6a781f35c9`

### 9.1. Definição

- **MID (Seção):** `91177d3444d9437e87032875ac8fcd7d`

#### 9.1.1. Motor de consultas e tela de pesquisa

- **MID:** `9c1e6cb601294891bcaae2b8c9042c59`
- **UID:** `SDOC-FEAT-7`
- **Status:** `Experimental`

O recurso "Motor de consultas e tela de pesquisa" (*Query Engine and Search Screen*) no StrictDoc oferece ferramentas para pesquisar e filtrar requisitos dentro de documentos. Ele utiliza uma sintaxe inspirada em Python para executar consultas complexas na árvore de documentos, permitindo localizar seções ou requisitos específicos com base em atributos como títulos, relações pai-filho ou campos personalizados. A tela de pesquisa está integrada à interface web, onde os usuários podem elaborar consultas com operadores lógicos (por exemplo, `AND`, `OR`) e filtros de atributos (por exemplo, `node.is_requirement`).

**Documentação:**

- [23.2. Pesquisa e filtragem](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Search-and-filtering)

### 9.2. Capturas de tela

- **MID:** `631f1620053342c8a398a1a5d458f873`

![Captura de tela da tela de pesquisa (Search Screen) do StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_SearchScreen_01.png)

---

## 10. Estatísticas do projeto

- **MID (Seção):** `3475f60f31b5488aab981fd2b7b12d4c`

### 10.1. Definição

- **MID (Seção):** `9bbcc02a46194852b9616ea4437ce976`

#### 10.1.1. Estatísticas do projeto

- **MID:** `2dd0b514a24f43a287a4096d0be0af58`
- **UID:** `SDOC-FEAT-11`
- **Status:** `Experimental`

O recurso "Estatísticas do projeto" (*Project Statistics*) no StrictDoc fornece uma visão geral do status e dos detalhes de um projeto de documentação, apresentando dados estatísticos sobre requisitos, estrutura dos documentos e cobertura.

**Documentação:**

- [14. Tela de estatísticas do projeto](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Project-statistics-screen)

### 10.2. Capturas de tela

- **MID:** `7d215ba517fc4aee9dfb381279297cc7`

![Captura de tela 1 da tela de estatísticas do projeto no StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_StatisticsScreen_01.png)

![Captura de tela 2 da tela de estatísticas do projeto no StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_StatisticsScreen_02.png)

---

## 11. Diff/Changelog da documentação

- **MID (Seção):** `0b3d7fad0ee643ef83617745c51e8e72`

### 11.1. Definição

- **MID (Seção):** `9cdf4d3af1014aea923f77b112e6b1e3`

#### 11.1.1. Diff/Changelog da documentação

- **MID:** `e9da42f8e39b438a8e8eada16b280706`
- **UID:** `SDOC-FEAT-12`
- **Status:** `Experimental`

O recurso "Diff/Changelog da documentação" no StrictDoc permite rastrear e comparar alterações feitas entre diferentes versões da documentação do projeto, destacando modificações em nível granular, como conteúdo adicionado, excluído ou alterado no documento.

**Documentação:**

- [23.5. Tela de Diff/Changelog](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Diff-changelog-screen)

### 11.2. Capturas de tela

- **MID:** `c60c6fab5740469aa251bfa3a805f21f`

![Captura de tela 1 da tela de Diff/Changelog do StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_DiffChangelog_1.png)

![Captura de tela 2 da tela de Diff/Changelog do StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_DiffChangelog_2.png)

---

## 12. Suporte a ReqIF

- **MID (Seção):** `f655f9a2bde044489233fa03d2891de1`

### 12.1. Definição

- **MID (Seção):** `1627a126e1184c5e9050206f2f1ab725`

#### 12.1.1. Suporte a ReqIF

- **MID:** `2845463f977d4b51ac788c2fc9cbd894`
- **UID:** `SDOC-FEAT-13`
- **Status:** `Experimental`

O recurso de suporte a ReqIF no StrictDoc permite importar e exportar para o formato ReqIF, facilitando a interoperabilidade com outras ferramentas de gerenciamento de requisitos. ReqIF é um padrão baseado em XML amplamente utilizado para troca de dados de requisitos. O fluxo de importação permite converter arquivos ReqIF em documentos SDoc, enquanto o fluxo de exportação permite converter conteúdo SDoc de volta para o formato ReqIF.

A implementação do suporte a ReqIF é específica por ferramenta devido à flexibilidade do padrão ReqIF. Diferentes ferramentas podem estruturar e nomear seus campos de maneiras distintas, o que significa que os fluxos de exportação e importação podem exigir ajustes dependendo das ferramentas envolvidas. O StrictDoc fornece seu próprio modelo para conversão entre ReqIF e SDoc, tornando-o adaptável a casos de uso específicos enquanto busca compatibilidade com o formato recomendado pelo *ReqIF Implementation Guide*.

**Documentação:**

- [12. Suporte a ReqIF](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-ReqIF-support)

---

## 13. Configuração do projeto

- **MID (Seção):** `e1109c5b3b1c4068a0eace811684f0c0`

### 13.1. Definição

- **MID (Seção):** `3c2a1a37e11c425184042d6dab3f050a`

#### 13.1.1. Configuração do projeto

- **MID:** `8fc72d79bfe940aba2cf041e263b92df`
- **UID:** `SDOC-FEAT-9`

O arquivo `strictdoc_config.py` é um arquivo de configuração em nível de projeto usado no StrictDoc para gerenciar diversas definições. Esse arquivo permite personalizar funcionalidades selecionadas, caminhos de documentos, caminhos de arquivos-fonte, entre outros.

As principais opções configuráveis via `strictdoc_config.py` incluem:

- **Título do projeto:** define o título do projeto.
- **Seleção de recursos:** seleciona funcionalidades adicionais a ativar ou desativar, como recursos de rastreabilidade ou ferramentas experimentais.
- **Personalização de caminhos:** diretório de cache, diretório de assets, caminhos de inclusão/exclusão de documentos, caminhos de inclusão/exclusão de arquivos-fonte, etc.

Essa configuração garante que o StrictDoc opere de acordo com as necessidades específicas de um determinado projeto, tornando-o mais flexível e adaptável.

Anteriormente, o StrictDoc utilizava um arquivo `strictdoc.toml` para a mesma finalidade. A configuração em TOML está obsoleta (*deprecated*) e exibirá um aviso; consulte `SECTION-UG-MIGRATE-CONFIG-2025-Q4` para instruções de migração.

**Documentação:**

- [17.1. Configuração em nível de projeto](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_OPTIONS_PROJECT_LEVEL)

### 13.2. Capturas de tela

- **MID:** `275658296e5342acab72102589096f15`

![Captura de tela do arquivo de configuração legado strictdoc.toml, substituído por strictdoc_config.py](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Screenshot_StrictDocTOML.png)


