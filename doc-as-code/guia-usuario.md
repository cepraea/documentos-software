# Guia do Usuário

- **UID:** `SDOC_UG`
- **Versão:** Commit do Git: `5ab61c5`, Branch do Git: `HEAD`
- **Data:** `2026-12-11 11:49:04`

---

## 1. Introdução

- **MID (Seção):** `75a595ff028741d0bf9067bba8fb787a`
- **MID (Texto):** `27023bf63c414fd998437961c77a0e2e`

StrictDoc é um software para documentação técnica e gerenciamento de requisitos.

Resumo das funcionalidades do StrictDoc:

- Os arquivos de documentação são armazenados como arquivos de texto legíveis por humanos.
- O StrictDoc suporta dois formatos de documento de entrada: SDoc (`*.sdoc`) e Markdown (`*.md`; veja [23.1. Suporte a Markdown (experimental)][1]).
- O StrictDoc lê esses arquivos e constrói uma representação em memória da árvore do documento.
- A partir dessa representação em memória, o StrictDoc pode gerar a documentação em diversos formatos, incluindo HTML, RST, ReqIF, PDF, JSON e Excel.
- O StrictDoc possui uma interface de usuário baseada na web que permite visualizar e editar documentos e requisitos. As alterações são gravadas em arquivos `.sdoc` e Markdown.
- A ferramenta tem como foco a modelagem de documentos de requisitos e especificações. Esses documentos consistem em múltiplas declarações como "o sistema X deve fazer Y", chamadas de requisitos.
- Os requisitos podem ser interligados para formar relações, como "pai-filho". A partir dessas conexões, podem ser derivadas diversas funcionalidades úteis, como [rastreabilidade de requisitos][2] e abrangência da documentação.
- Rastreabilidade entre requisitos e arquivos de código-fonte (experimental). Consulte [11. Rastreabilidade entre requisitos e código-fonte][3].
- Suporte para gramática de documentos e campos personalizados. A gramática do StrictDoc pode ser estendida para suportar campos especiais arbitrários, como `PRIORIDADE`, `PROPRIETÁRIO` ou até mesmo campos mais especializados, como "Nível de Integridade de Segurança Automotiva (ASIL)" ou "Método de verificação". Consulte [6.3. Gramática do documento][4].
- O desempenho do analisador [textX][5] e a geração incremental paralela de documentos são excelentes: a geração de árvores de documentos com até 2.000 a 3.000 requisitos em páginas HTML leva apenas alguns segundos. A partir da segunda execução, somente os documentos alterados são regenerados. Ainda é possível otimizar o desempenho.

Veja também um resumo das limitações existentes do StrictDoc em [24. Limitações do StrictDoc][6].

### 1.1. Entre em contato com os desenvolvedores

- **MID (Seção):** `bcd0cf7c13cf4cf2ab176455aedc0c90`
- **UID:** `SDOC_UG_CONTACT`
- **MID (Texto):** `3ae6491057674be1abf057b7e0d9bf21`

Participe da lista de discussão do StrictDoc no [grupo do StrictDoc no groups.io][7]. A partir do primeiro trimestre de 2025, este será o principal canal para discussões gerais e anúncios sobre o StrictDoc, unindo três comunidades anteriormente separadas: e-mail, GitHub e Discord.

Para discussões mais interativas, junte-se a nós no [servidor do StrictDoc no Discord][8].

Os desenvolvedores também podem ser contatados por e-mail: Stanislav Pankevich ([e-mail de Stanislav Pankevich][9]) e Maryna Balioura ([e-mail de Maryna Balioura][10]).

Consulte também [Perguntas frequentes (F.A.Q.)][11] para tópicos comuns e [Solução de problemas][12] para resolver os problemas mais frequentes.

#### 1.1.1. Horário de atendimento do StrictDoc

- **MID (Seção):** `8e4ede8cdc70402b91a59026d31a7020`
- **MID (Texto):** `c46def916b6f4df692c95f47414feebb`

A equipe do StrictDoc realiza uma reunião semanal de atendimento com duração de 1 hora. O *StrictDoc Office Hours* oferece um espaço aberto para usuários e colaboradores se conectarem com a equipe principal. A participação espontânea é muito bem-vinda — sinta-se à vontade para participar a qualquer momento com perguntas, ideias ou feedback.

Por padrão, esses horários são usados para o desenvolvimento do StrictDoc, a menos que um tópico específico seja acordado com antecedência. O objetivo é equilibrar as principais prioridades de desenvolvimento com as contribuições da comunidade. Embora a equipe siga um roteiro bem definido, essas sessões criam um espaço para discutir solicitações de recursos, melhorias e outros tópicos mais importantes para os usuários — especialmente os colaboradores mais ativos.

As atualizações da agenda são publicadas no calendário quando necessário. Você pode se inscrever no [calendário público do Google do StrictDoc][13]. Ao adicionar o calendário, recomenda-se ativar as notificações para eventos novos e atualizados, garantindo que você seja informado caso a agenda de um evento seja atualizada com anúncios ou se o evento for cancelado.

---

## 2. Exemplos

- **MID (Seção):** `e0a00ca3085f444187050ce9576aa31b`

### 2.1. Olá Mundo

- **MID (Seção):** `2122186075e8455181178b01331101fa`
- **UID:** `SDOC_UG_HELLO_WORLD`
- **MID (Texto):** `ffbdb80fb21d48adbaeffb782d7994a2`

Exemplo de "Olá Mundo" na linguagem de texto SDoc:

```sdoc
[DOCUMENT]
TITLE: Requisitos de Alto Nível
PREFIX: HLR-

[REQUIREMENT]
UID: HLR-1
TITLE: Requisito inicial de alto nível
STATEMENT: >>>
O sistema deverá fornecer um aplicativo "Olá, mundo!".
<<<
```

---

Abra um programa de terminal de linha de comando compatível com o seu sistema. Após instalar o StrictDoc (veja [3. Instalando o StrictDoc][14] abaixo), use o comando `strictdoc new` para gerar um esqueleto de projeto "Olá, mundo!".

```bash
cd <uma pasta principal de sua escolha>
```

Execute o StrictDoc da seguinte forma:

```bash
strictdoc new hello_world
```

O resultado esperado:

```text
╔═════════════════════════════════════════════════════════════╗
║ Esqueleto do projeto StrictDoc criado                       ║
╚═════════════════════════════════════════════════════════════╝

Local: hello_world

Próximos passos:
1. Acesse o diretório do projeto: cd hello_world
2. Exporte a documentação HTML estática: strictdoc export .
3. Inicie o servidor web: strictdoc server .

Tempo total de execução ........................................ 0,01s
```

### 2.2. Repositório de exemplos StrictDoc

- **MID (Seção):** `83369fc77d584407b530b179a449479b`
- **MID (Texto):** `d6bde8e4055b42138d216b48692c8f26`

O repositório [strictdoc-examples][15] contém uma coleção de exemplos básicos. Visite o repositório e leia o arquivo `README` para obter mais detalhes.

### 2.3. Repositório de modelos StrictDoc

- **MID (Seção):** `0a736f05ab154b2599988b63201d4f10`
- **MID (Texto):** `47c2088447d7452ba28962ee220ba63a`

O repositório [strictdoc-templates][16] contém uma coleção crescente de modelos de padrões da indústria, como DO-178C (aviação) e ECSS-E-ST-40C (espacial).

### 2.4. Outros exemplos

- **MID (Seção):** `2b2e39c48cc740e5b8452d76881f667d`
- **MID (Texto):** `2eaa8bfe5a354fcbb704ea7fd94f3a0a`

Para um exemplo mais completo, consulte o arquivo-fonte desta documentação, que foi escrito usando o StrictDoc: [strictdoc_01_user_guide.sdoc][17].

- [Exportação HTML do StrictDoc (site oficial)][18]

---

## 3. Instalando o StrictDoc

- **MID (Seção):** `821b818006a14ed7aeb025d9ac8fe8b6`
- **UID:** `SDOC_UG_GETTING_STARTED`

### 3.1. Requisitos

- **MID (Seção):** `4e9f094a7b2949edb23c817c5e2276e4`
- **MID (Texto):** `e7e4c2982d8e49deaa9b7413a09a4efa`

- Python 3.10+
- macOS, Linux ou Windows
- Programa de terminal de linha de comando

Dependendo do sistema operacional, um programa de terminal pode ser, por exemplo:

- Terminal ou iTerm2 no macOS
- GNOME Terminal ou Konsole no Linux
- Terminal ou PowerShell no Windows

É necessário um programa de terminal para inserir todos os comandos descritos neste guia do usuário.

### 3.2. Instalando o StrictDoc como um pacote Pip (método recomendado)

- **MID (Seção):** `914da2bf10364a6fbd9fc7f48b96c6e5`
- **MID (Texto):** `872a60c673854cfd909787f2379d88c7`

```bash
pip install strictdoc
```

### 3.3. Instalando a versão "nightly" do StrictDoc como um pacote Pip

- **MID (Seção):** `b3e2c50e2d7e46acbce7ea0c646776ca`
- **MID (Texto):** `867f22a2767a434586d1ee4f7ee161fb`

Às vezes, leva algum tempo até que os recursos e correções mais recentes cheguem à versão estável do Pip. Nesse caso, é possível instalar um pacote Pip diretamente do repositório Git:

```bash
pip install -U --pre git+[https://github.com/strictdoc-project/strictdoc.git@main](https://github.com/strictdoc-project/strictdoc.git@main)
```

### 3.4. Instalando o StrictDoc em um contêiner Docker

- **MID (Seção):** `9e95ac9422f44aae92c0615176153815`
- **MID (Texto):** `32e04944c2a14ead93248ff1ea37a68d`

O StrictDoc pode ser instalado com uma imagem Docker dedicada. Para construir a imagem:

```bash
docker build . \
  --build-arg STRICTDOC_SOURCE=pypi \
  -t strictdoc:latest
```

O argumento `STRICTDOC_SOURCE` é opcional (o valor padrão é `pypi`) e pode ser usado para especificar qual revisão do Git o contêiner deve usar ao instalar o StrictDoc com `pip install`. Valores possíveis: um nome de branch (por exemplo, `main`) ou um hash de commit.

Para executar o contêiner:

```bash
docker run \
  --name strictdoc \
  --rm \
  -e HOST_UID=$(id -u) \
  -e HOST_GID=$(id -g) \
  -v "$(pwd):/data" \
  -i -t \
  strictdoc:latest \
  /bin/bash -c "strictdoc export --formats=html"
```

| Opção | Descrição |
| --- | --- |
| `--rm` | Remove o contêiner ao sair dele. |
| `HOST_UID` e `HOST_GID` | Variáveis de ambiente usadas para informar ao contêiner que ele deve criar um usuário `strictdoc` com esses valores. Isso permite que o conteúdo gerado pelo contêiner seja visível fora dele, com as permissões do usuário do host. |
| `-v "<pasta em host>:/data"` | Normalmente, a pasta no host deve ser a pasta que contém a documentação do StrictDoc. A pasta `/data` deve sempre ser especificada sem alterações, pois é onde o contêiner Docker foi projetado para operar. |
| `/bin/bash -c "..."` | Normalmente, esse comando será `strictdoc export`, mas também pode ser omitido, caso em que o `docker run` entrará no contêiner via shell interativo. |

Se você estiver entrando no contêiner manualmente, o comando `strictdoc` pode ser executado da seguinte forma:

```bash
bash-5.1# strictdoc export .
bash-5.1# exit
```

A documentação deverá ser gerada em `./output/html`, que é acessível tanto no host quanto dentro do contêiner.

### 3.5. Instalando o StrictDoc como um pacote Snap (não mantido)

- **MID (Seção):** `e441594df15841d38f717194b722f3de`
- **MID (Texto):** `2adfe1bc6be542c3885ca4ea80b8d6e1`

Este método de instalação do StrictDoc não recebe mais manutenção. Se você deseja utilizá-lo, consulte as instruções em `developer/snap/README.md`.

### 3.6. Instalando o StrictDoc com Nix

- **MID (Seção):** `4af1193170a7416d81a799344dfc8ed6`
- **MID (Texto):** `2045b5e37fc34a83b7457c43d816bf2c`

O StrictDoc está [empacotado no nixpkgs][19] como `strictdoc`. Você pode experimentar sem instalar com `nix-shell`:

```bash
nix-shell -p strictdoc
```

Ou execute com `nix`:

```bash
nix run nixpkgs#strictdoc
```

Você também pode adicioná-lo aos pacotes do seu sistema com:

```nix
environment.systemPackages = [ pkgs.strictdoc ];
```

### 3.7. Executando o StrictDoc como um binário independente (experimental)

- **MID (Seção):** `14d29ed55bd94f39858248860f9f8ee7`
- **MID (Texto):** `97deb96f348549d29f495c63c2a3e00c`

O binário independente executa o StrictDoc sem a necessidade de instalar o Python. O binário é compilado com o PyInstaller. Os arquivos `.zip` estão anexados como recursos a cada versão na [página de versões do StrictDoc no GitHub][20].

Cada arquivo `.zip` contém o binário para uma plataforma:

- `strictdoc-<versão>-linux-x86_64.zip`
- `strictdoc-<versão>-darwin-arm64.zip` (apenas macOS em dispositivos Apple Silicon)
- `strictdoc-<versão>-windows-amd64.zip`

Descompacte o arquivo e execute o binário `strictdoc` na pasta `strictdoc` (`strictdoc.exe` no Windows). Mantenha a pasta `_internal` ao lado do executável.

```bash
strictdoc/strictdoc export docs/
strictdoc/strictdoc server docs/
```

Notas da plataforma:

- A exportação para HTML2PDF requer o Google Chrome. O arquivo executável não inclui o Chrome.
- O binário do macOS não está assinado. Se o macOS bloquear o binário, remova o atributo de quarentena com `xattr -dr com.apple.quarantine strictdoc`.

Para gerar o binário e o arquivo `.zip` a partir de um checkout do StrictDoc, execute:

```bash
invoke release-pyinstaller --output-dir build/pyinstaller_dist
```

---

## 4. Executando o StrictDoc

- **MID (Seção):** `6cc72bf1a2a94999954e148a6bef374c`

### 4.1. Exportação HTML estática

- **MID (Seção):** `1685e4d63d9746b784b4a55f17b0de30`
- **UID:** `SECTION-UG-Static-HTML-export`
- **MID (Texto):** `c092847abfa04295b63f943c951f24c8`

A maneira mais fácil de ver o recurso de exportação de HTML estático em ação é executar o exemplo [2.1. Olá Mundo][21]. O comando `export` é o principal responsável pela geração de documentação. O formato de exportação nativo do StrictDoc é HTML. O comando `export` suporta diversos parâmetros, incluindo a opção de selecionar formatos de exportação (HTML, RST, Excel, etc.). As opções podem ser exploradas com a opção `--help`:

```bash
strictdoc export --help
```

### 4.2. Servidor web

- **MID (Seção):** `1a059d3ae7da45f8b53f3d74f3580980`
- **UID:** `SECTION-UG-Web-server`
- **MID (Texto):** `1fc9f6f4f84d47439bf6aa3404227ca4`

O StrictDoc oferece suporte a uma interface de usuário baseada na web. O servidor web do StrictDoc é iniciado por meio do comando `server`, que aceita como parâmetro o caminho para uma árvore de documentação:

```bash
strictdoc server .
```

O comando `server` aceita diversas opções. Para explorá-las, execute:

```bash
strictdoc server --help
```

O StrictDoc usa `127.0.0.1` como host padrão e `5111` como porta padrão. Ao executar dentro do Docker, o argumento `--host` pode ser especificado — por exemplo, `--host 0.0.0.0` ou um host ou endereço IP mais específico. O host e a porta também podem ser configurados no arquivo de configuração Python; veja [17.1.12.1. Host e porta][22].

> [!NOTE]
> A implementação da interface web está em andamento. Consulte [24.2. Limitações da interface web do usuário][23] para uma visão geral das limitações existentes.

#### 4.2.1. Recarregamento ao vivo (`--watch`)

- **MID (Seção):** `3556cc0790954c0dadab5da0c80cdfcc`
- **MID (Texto):** `f48a8731afa84849af3c06f302d24c98`

A opção `--watch` permite a detecção automática de alterações nos arquivos e a atualização instantânea de todos os navegadores conectados:

```bash
strictdoc server --watch .
```

Quando `--watch` está ativo, o StrictDoc monitora os arquivos de documentos de entrada em busca de alterações. Se um arquivo for modificado por uma ferramenta externa (como um editor de texto ou uma operação de controle de versão), o StrictDoc reconstrói a árvore de documentação e envia um sinal de recarregamento para todas as abas do navegador conectadas.

> [!NOTE]
> A recarga automática só é acionada por alterações externas nos arquivos monitorados. Edições feitas pela própria interface web do StrictDoc não acionam uma recarga, já que o servidor já lida com essas alterações internamente.

### 4.3. Considerações de segurança

- **MID (Seção):** `9f7fcbdd8e564af8986349deb09745a5`
- **UID:** `SECTION-UG-Security-considerations`
- **MID (Texto):** `4fa89608f70e4a84a0e4b2930da28bbe`

> [!WARNING]
> **Resumindo:** o servidor web do StrictDoc ainda não está totalmente protegido contra uso inseguro. Tornar o StrictDoc seguro para implantação em redes públicas é um esforço contínuo. O uso das interfaces de linha de comando e web do StrictDoc é mais seguro quando o servidor web não está implantado em uma rede pública.

Devido às limitações atuais (consulte [24.2. Limitações da interface web do usuário][23]), o StrictDoc exige a execução de um servidor por meio de uma interface de linha de comando em uma janela ou processo do sistema operacional e a confirmação das alterações nos documentos usando o Git em outra janela ou processo do sistema operacional. Implantar o StrictDoc como um servidor web compartilhado é impraticável, pois ainda requer confirmações manuais nos arquivos SDoc por meio da linha de comando do servidor usando o Git.

O plano de desenvolvimento futuro para o StrictDoc visa permitir seu uso como um aplicativo de servidor independente, o que inclui a resolução dos seguintes problemas relacionados à segurança.

O que torna o servidor web do StrictDoc inseguro:

- A interface web não está totalmente protegida contra entradas inseguras, como strings ou arquivos malformados. O servidor web não realiza verificações abrangentes de integridade no tamanho e na validade das entradas em todos os seus endpoints HTTP.
- O StrictDoc utiliza o módulo [pickle][24] para armazenar em cache os arquivos SDoc, melhorando significativamente o desempenho. No entanto, o módulo `pickle` não é seguro. Os arquivos serializados (`pickle`) são atualmente armazenados na pasta `/tmp`, o que representa riscos em determinadas circunstâncias.
- As propriedades relacionadas à segurança do analisador textX/Arpeggio ainda não são totalmente compreendidas. Foi aberta uma discussão para acompanhar isso no projeto original: [textX — Considerações de segurança (#422)][25].
- Diversos usos de expressões regulares podem ser inseguros, alguns dos quais foram identificados pelo analisador CodeQL do GitHub.
- Os aspectos de segurança das dependências do StrictDoc ainda não foram analisados.

Problemas conhecidos relacionados à segurança são rastreados no GitHub sob o [rótulo "Security" do StrictDoc][26].

À medida que o StrictDoc se torna utilizável sem acesso pela linha de comando, todos os problemas conhecidos precisarão ser resolvidos ou reconhecidos como limitações conhecidas. Estamos empenhados em aprimorar continuamente a funcionalidade e a segurança do StrictDoc e agradecemos o feedback e as contribuições dos usuários nessa área.

---

## 5. Suporte a IDE

- **MID (Seção):** `6d489d82b2e24bfeb2919be24262468f`
- **UID:** `SDOC_UG_IDE_SUPPORT`
- **MID (Texto):** `aad57726976f4882982458de90d168c7`

A sintaxe de marcação da linguagem StrictDoc (SDoc) pode ser ativada em todas as IDEs que suportam as gramáticas do TextMate. Quando a gramática StrictDoc é integrada a uma IDE, a sintaxe SDoc passa a ser destacada, assim como qualquer outra sintaxe (Markdown, RST, Python, etc.).

As gramáticas do TextMate podem ser definidas nos formatos JSON ou PLIST. A [sintaxe do Sublime Text][27] é semelhante à gramática do TextMate, mas possui mais recursos e não é mais compatível com versões anteriores das gramáticas JSON e PLIST do TextMate.

Sabe-se que as seguintes IDEs funcionam:

- Microsoft Visual Studio Code (TextMate JSON)
- PyCharm e WebStorm da JetBrains (TextMate JSON). Espera-se que as outras [IDEs da JetBrains][28] também funcionem.
- Eclipse (TextMate JSON)
- Sublime Text (Sublime Syntax)
- Neovim (gramática Tree-sitter)

Devido às incompatibilidades entre esses formatos, os arquivos de marcação são fornecidos em repositórios separados:

- [strictdoc-project/strictdoc.tmLanguage][29] — Arquivos de gramática TextMate para StrictDoc (JSON).
- [strictdoc-project/strictdoc.tmbundle][30] — Arquivos de gramática TextMate para StrictDoc (PLIST).
- [strictdoc-project/strictdoc.sublime-syntax][31] — Realce de sintaxe da marcação StrictDoc no Sublime Text.
- [manueldiagostino/tree-sitter-strictdoc][32] — Analisador Tree-sitter StrictDoc para Neovim.
- [awschult002/strictdoc.nvim][33] — Plugin Neovim para StrictDoc (Lua puro): realce de sintaxe, indentação visual aninhada, formatação (`:StrictdocFormat`, formatação opcional ao salvar), integração com `:make` via `strictdoc format` com correção rápida de erros, navegação entre nós e objetos de texto, recolhimento de código, visualização de estrutura de tópicos e saltos entre tags para UIDs e âncoras em arquivos `.sdoc`.

As instruções para instalar a linguagem de marcação StrictDoc podem ser encontradas em todos os repositórios.

Para qualquer outra IDE, quando possível, recomenda-se usar o formato JSON do TextMate, a menos que se saiba que uma determinada IDE suporta apenas o formato de pacote TextMate (`.tmbundle`). A exceção é o Sublime Text, que possui seu próprio formato.

> [!NOTE]
> A gramática TextMate e a sintaxe Sublime para StrictDoc fornecem apenas realce de sintaxe. Recursos mais avançados, como autocompletar e validação profunda de requisitos, só podem ser obtidos com uma implementação dedicada do Protocolo de Servidor de Linguagem (LSP) para StrictDoc. O LSP para StrictDoc está no roteiro de longo prazo do projeto; consulte [Melhoria: Servidor de Protocolo de Linguagem para linguagem de texto SDoc (#577)][34].

---

## 6. Sintaxe SDoc

- **MID (Seção):** `24fb3436fa8c4b36929183eaac269376`
- **UID:** `SECTION-UG-SDoc-syntax`
- **MID (Texto):** `556a4f61a4884f3088a743a0717f397f`

O StrictDoc define uma sintaxe especial para escrever documentos de especificações. Essa sintaxe é chamada SDoc e sua gramática é codificada com a ferramenta [textX][5]. A gramática é definida usando a linguagem textX para definição de gramáticas e está localizada no arquivo [grammar.py][35].

Eis como um documento SDoc mínimo possível se parece:

```sdoc
[DOCUMENT]
TITLE: StrictDoc
```

Esta documentação foi escrita usando o StrictDoc. Aqui está o arquivo-fonte: [strictdoc_01_user_guide.sdoc][17].

### 6.1. Estrutura do documento

- **MID (Seção):** `43c9624d3c97433a97f8e8f39e2dd784`
- **MID (Texto):** `5419c0c9bfcc4922ac5aa79ddb333188`

Um documento SDoc consiste em uma declaração `[DOCUMENT]` seguida por uma sequência de **nós folha** ou **nós compostos**.

Um **nó folha** não pode conter nenhum nó filho; é simplesmente um nó com campos de texto. Os nós folha padrão são definidos como `[TEXT]` ou `[REQUIREMENT]`. Qualquer outro nó folha personalizado (`[...]`) pode ser registrado por um usuário em uma gramática de documento, conforme descrito em [6.3. Gramática do documento][4].

Exemplo de um nó folha:

```sdoc
[REQUIREMENT]
STATEMENT: StrictDoc será baseado em um modelo de documento.
```

Um **nó composto** pode conter outros nós compostos ou nós folha. O nó composto padrão é `[SECTION](SECTION)`, que modela uma seção ou capítulo em um documento. Qualquer outro nó composto (`[...](...)`) pode ser registrado por um usuário em uma gramática de documento.

Exemplo de um nó composto:

```sdoc
[SECTION](SECTION)
TITLE: Modelo de documento

[REQUIREMENT]
STATEMENT: StrictDoc será baseado em um modelo de documento.

[/SECTION](/SECTION)
```

Os elementos do documento são descritos mais detalhadamente em [6.2. Elementos do documento][36].

### 6.2. Elementos do documento

- **MID (Seção):** `b4ceeb12bdf1448cb97b7974d4980189`
- **UID:** `SECTION-UG-DOCUMENT-ELEMENTS`

#### 6.2.1. `DOCUMENT`

- **MID (Seção):** `db088d5977934056a851a24988e9266c`
- **UID:** `SECTION-UG-Document`
- **MID (Texto):** `4b5c6f6fd70e44be8e5be10a38427e77`

O elemento `[DOCUMENT]` deve sempre estar presente em um documento SDoc. Ele é a raiz do grafo de um documento SDoc.

```sdoc
[DOCUMENT]
TITLE: StrictDoc
```

Os seguintes campos de `DOCUMENT` são permitidos:

| Campo | Descrição |
| --- | --- |
| `TITLE` | Título do documento (obrigatório). |
| `UID` | Identificador único do documento. |
| `VERSION` | Versão atual do documento. As macros especiais `@GIT_VERSION` e `@GIT_BRANCH` podem ser usadas para obter a versão do documento do Git automaticamente. Exemplo: `VERSION: @GIT_VERSION (Git branch: @GIT_BRANCH)`. |
| `DATE` | Data de publicação do documento. As macros especiais `@GIT_COMMIT_DATE` e `@GIT_COMMIT_DATETIME` podem ser usadas para obter a data do documento do Git. Exemplo: `DATE: @GIT_COMMIT_DATETIME`. |
| `CLASSIFICATION` | Classificação de segurança do documento, por exemplo: Público, Interno, Restrito, Confidencial. |
| `PREFIX` (anteriormente `REQ_PREFIX`) | Prefixo de requisito usado para a geração automática de UIDs. Consulte [9.1. Atribuição automática de UID de requisitos][37]. Este campo era chamado de `REQ_PREFIX`, mas foi descontinuado desde o segundo trimestre de 2025. O alias `REQ_PREFIX` será removido do código-fonte no terceiro trimestre de 2025. |
| `ROOT` | Define se um documento é um objeto raiz em um grafo de rastreabilidade. Assume-se que um documento raiz não possui requisitos pai. O cálculo das estatísticas do projeto ignorará todos os requisitos do documento raiz ao calcular a métrica de requisitos de nível não raiz sem relação com nenhum requisito pai. |
| `OPTIONS` | Opções de configuração do documento. |

A declaração `[DOCUMENT]` deve sempre conter um campo `TITLE`. Os demais campos são opcionais. O campo `OPTIONS` pode ser utilizado para especificar as opções de configuração do documento.

> [!NOTE]
> A sequência dos campos é definida pela gramática do documento, ou seja, não deve ser alterada.

##### 6.2.1.1. Opções de configuração do documento

- **MID (Seção):** `c75dc4ddd0c349e489817076877394a7`
- **UID:** `DOCUMENT_FIELD_OPTIONS`
- **MID (Texto):** `45f3cb9a3da54852a83670af72a4d21b`

O campo `OPTIONS` pode ter os seguintes atributos:

| Campo | Valores de atributos |
| --- | --- |
| `ENABLE_MID` | `False` (padrão), `True` |
| `MARKUP` | `RST` (padrão), `HTML`, `Text` |
| `AUTO_LEVELS` | `On` (padrão), `Off` |
| `VIEW_STYLE` | `Inline` (padrão), `Table`, `Zebra` |
| `NODE_IN_TOC` | `True` (padrão), `False` |

###### 6.2.1.1.1. `ENABLE_MID`

- **MID (Seção):** `0f566e0d07bf4194adabc4fba2fdf919`
- **MID (Texto):** `196b9e9d857548bebecc698903a593de`

Consulte [6.2.4.1. MID – Identificador de máquina][38].

###### 6.2.1.1.2. `MARKUP`

- **MID (Seção):** `8cef59608d3942c88dc554f5531e2d8a`
- **MID (Texto):** `19f65eabcd1c4f28a0091133979b5b6e`

A opção `MARKUP` controla qual renderizador de marcação será usado. As opções disponíveis são: `RST`, `HTML` e `Text`. O padrão é `RST`.

###### 6.2.1.1.3. `AUTO_LEVELS`

- **MID (Seção):** `48c614864015426b8cb98d423201ad43`
- **MID (Texto):** `915b35a9193348108e60968f9b60c1d0`

A opção `AUTO_LEVELS` controla o sistema de numeração automática dos níveis de seção do StrictDoc. As opções disponíveis são: `On` e `Off`. O padrão é `On`.

No caso de `On`, os campos `[SECTION].LEVEL` devem estar ausentes ou podem conter apenas `None` para excluir essa seção da numeração automática de seções do StrictDoc. Veja também [6.2.4.3. LEVEL][39]. Em caso de `Off`, todos os campos `[SECTION].LEVEL` devem ser preenchidos.

###### 6.2.1.1.4. `VIEW_STYLE`

- **MID (Seção):** `8cde71c0f4d448c2a8939f9a81af7ac7`
- **UID:** `SECTION-UG-VIEW_STYLE`
- **MID (Texto):** `538a721c42824ad6b94a2f54780887ea`

A opção `VIEW_STYLE` controla se os elementos de requisito são exibidos em linha ou como blocos de tabela. As opções disponíveis são:

- `Narrative`
- `Inline`
- `Table`
- `Zebra`
- `Simple`

O estilo padrão é `Narrative`. Esse estilo exibe metadados e imprime os campos dos nós sem tabelas ao redor, sendo mais adequado para documentos em que os nós contêm conteúdo descritivo (ou seja, parágrafos de texto). Os estilos `Inline`, `Table` e `Zebra` são variações de um formato baseado em tabela, projetado para nós semelhantes a requisitos. O estilo `Simple` é a opção mais básica, mostrando apenas o conteúdo dos campos do nó, sem quaisquer metadados.

```sdoc
[DOCUMENT]
TITLE: Olá mundo
OPTIONS:
VIEW_STYLE: Narrative
```

> [!NOTE]
> A opção `VIEW_STYLE` também pode ser especificada individualmente para cada elemento gramatical; veja [6.3.2.3. VIEW_STYLE][40].

###### 6.2.1.1.5. `NODE_IN_TOC`

- **MID (Seção):** `bdf01de0fc414b70a6a07118396b23b0`
- **MID (Texto):** `e9e7522f3a094f5ea809f7bae93384d7`

A opção `NODE_IN_TOC` controla se o título do requisito aparece no sumário (TOC). As opções disponíveis são: `True` e `False`. O padrão é `True`.

```sdoc
[DOCUMENT]
TITLE: Olá mundo
OPTIONS:
NODE_IN_TOC: True
```

##### 6.2.1.2. Metadados adicionais

- **MID (Seção):** `726b6a1a2f854e82a7670cb8480b887e`
- **MID (Texto):** `f86d45b7ad1a48ec919b43a695ca9126`

O StrictDoc permite a adição de metadados adicionais no elemento `[DOCUMENT]`. O campo `METADATA:` aceita qualquer número de entradas, cada uma consistindo em um par chave-valor em uma linha separada. As chaves devem começar com uma letra e terminar com dois pontos, mas não possuem outras restrições.

```sdoc
[DOCUMENT]
TITLE: Olá mundo
OPTIONS:
NODE_IN_TOC: True
METADATA:
AUTHOR: John Doe
APPROVED BY: Jane Smith
```

Os metadados adicionais também são incluídos na primeira página do PDF exportado. Isso é útil para exibir informações específicas do documento, como o nome do autor ou os identificadores do projeto.

> [!NOTE]
> A página inicial pode ser ainda mais personalizada usando a diretiva `html2pdf_template` em `strictdoc_config.py`. Veja [17.1.6. Caminho para o modelo HTML2PDF personalizado][41].

#### 6.2.2. Nós folha

- **MID (Seção):** `93085eee6a214a0a85aa94472f0a0a6c`
- **UID:** `SECTION-UG-Leaf-nodes`

##### 6.2.2.1. `TEXT`

- **MID (Seção):** `23cbc84e92294aa0aeb0bb279d914480`
- **MID (Texto):** `4474709783b74b1ca31fa754c712344e`

Um nó de texto é o nó de documento mais básico, usado para texto normal de documento. O `[TEXT]` é um dos elementos folha padrão declarados na gramática padrão do StrictDoc. Veja [6.3. Gramática do documento][4].

```sdoc
[DOCUMENT]
TITLE: StrictDoc

[TEXT]
STATEMENT: >>>
StrictDoc é um software para documentação técnica.
<<<
```

De acordo com a [regra estrita nº 2 da seção 6.5.2: Nenhum conteúdo é permitido fora da gramática SDoc][42], conteúdo arbitrário não pode ser escrito fora da estrutura gramatical do StrictDoc. O nó `[TEXT]` é, portanto, o elemento gramatical designado para escrever conteúdo de texto arbitrário, a menos que outros nós, como `REQUIREMENT`, sejam usados em seu lugar.

> [!WARNING]
> Se o seu projeto ainda usa tags `[FREETEXT]` antigas, considere migrar para a nova sintaxe `[TEXT]`. A justificativa por trás da mudança `FREETEXT` para `TEXT` e o caminho de migração são descritos em [26.1. Migração FREETEXT-TEXT (junho de 2024)][43].

##### 6.2.2.2. `REQUIREMENT`

- **MID (Seção):** `6426b56116ba428fbba395c79dc2eacc`
- **MID (Texto):** `f221cd0c72f846b385ec2f0a9ddd15d5`

O elemento `REQUIREMENT` é usado para criar requisitos, por exemplo, requisitos técnicos ou requisitos de projeto. Semelhante ao `TEXT`, o `REQUIREMENT` é um elemento folha padrão declarado na gramática padrão do StrictDoc; veja [6.3. Gramática do documento][4].

```sdoc
[DOCUMENT]
TITLE: StrictDoc

[REQUIREMENT]
TITLE: Gerenciamento de requisitos
STATEMENT: O StrictDoc deverá permitir o gerenciamento de requisitos.
```

Os seguintes campos de `REQUIREMENT` são suportados por padrão:

| Campo | Descrição |
| --- | --- |
| `UID` | Identificador único do requisito. |
| `LEVEL` | Define a numeração de nível de seção/requisito. |
| `STATUS` | Status do requisito, por exemplo: `Draft`, `Active`, `Deleted`. |
| `TAGS` | Etiquetas do requisito (palavras alfanuméricas separadas por vírgulas). |
| `TITLE` | Título do requisito. |
| `STATEMENT` | A descrição do requisito. O campo pode ser de linha única ou de múltiplas linhas. |
| `RATIONALE` | Justificativa do requisito. O campo pode ser de linha única ou de múltiplas linhas. |
| `COMMENT` | Comentários adicionais. O campo pode ser de linha única ou de várias linhas. Observação: é possível ter vários campos de comentários. |
| `RELATIONS` | Lista de relações de requisitos. |

Atualmente, todos os campos de `[REQUIREMENT]` são opcionais, mas pelo menos o campo `STATEMENT` ou o campo `TITLE` deve estar presente.

#### 6.2.3. Nós compostos

- **MID (Seção):** `a1ad4861e5bc442baf38383b29c901a1`
- **UID:** `UG_COMPOSITE_NODE`
- **MID (Texto):** `ce69fe89236a4bcfa104a640def4b64a`

Um nó composto é semelhante a um nó folha comum, mas também pode aninhar outros nós. Este elemento pode ser útil em documentos de especificação de nível inferior, nos quais uma determinada seção deve descrever uma única funcionalidade e a descrição requer um ou mais níveis de aninhamento. Nesses casos, pode ser natural usar um nó composto que esteja fortemente conectado a vários subnós relacionados.

O elemento `[SECTION](SECTION)` é um nó composto reservado na gramática padrão do StrictDoc, usado para representar seções ou capítulos aninhados de um documento. Os usuários também podem definir nós compostos personalizados, registrando-os na gramática do documento da seguinte forma:

```sdoc
[GRAMMAR]
ELEMENTS:
- TAG: COMPOSITE_REQUIREMENT
  PROPERTIES:
    IS_COMPOSITE: True
  FIELDS:
  - TITLE: MID
    TYPE: String
    REQUIRED: False
  - TITLE: UID
    TYPE: String
    REQUIRED: False
  - TITLE: STATEMENT
    TYPE: String
    REQUIRED: True

[COMPOSITE_REQUIREMENT](COMPOSITE_REQUIREMENT)
STATEMENT: Declaração

[REQUIREMENT]
STATEMENT: Subdeclaração nº 1

[REQUIREMENT]
STATEMENT: Subdeclaração nº 2

[REQUIREMENT]
STATEMENT: Subdeclaração nº 3

[/COMPOSITE_REQUIREMENT](/COMPOSITE_REQUIREMENT)
```

> [!NOTE]
> Requisitos compostos não devem ser usados em todos os documentos. Na maioria dos casos, uma combinação simples de elementos `[SECTION](SECTION)` e `[REQUIREMENT]` aninhados é suficiente. Veja também [21. Considerações sobre portabilidade][44].

##### 6.2.3.1. `SECTION`

- **MID (Seção):** `c8c15acf52a24c99922bdae6711f5120`
- **UID:** `ELEMENT_SECTION`
- **MID (Texto):** `14e5fea31b1c41bf8c743f18e51053e0`

> [!WARNING]
> A partir do segundo trimestre de 2025, o StrictDoc passou a usar uma nova sintaxe `[SECTION](SECTION)` para declarar seções (anteriormente `[SECTION]`). Se você já é usuário, siga o guia de migração [26.2. Migração de `[NODE](NODE)` (2025 Q2-Q3)][45].

O elemento `[SECTION](SECTION)` pode ser usado para criar capítulos de documentos e agrupar requisitos em grupos lógicos. É equivalente ao uso de `#`, `##`, `###`, etc., em Markdown e `====`, `----`, `~~~~` em RST.

```sdoc
[DOCUMENT]
TITLE: StrictDoc

[SECTION](SECTION)
TITLE: Requisitos de alto nível

[REQUIREMENT]
UID: HIGH-001
STATEMENT: ...

[/SECTION](/SECTION)

[SECTION](SECTION)
TITLE: Requisitos de implementação

[REQUIREMENT]
UID: IMPL-001
STATEMENT: ...

[/SECTION](/SECTION)
```

###### 6.2.3.1.1. Seções aninhadas

- **MID (Seção):** `9a571c9363ee4dc4a3cdc56abd2c57a7`
- **MID (Texto):** `fa700a9b975f493ba7ec2fd0a7b44bbe`

As seções podem ser aninhadas umas dentro das outras.

```sdoc
[DOCUMENT]
TITLE: StrictDoc

[SECTION](SECTION)
TITLE: Capítulo

[SECTION](SECTION)
TITLE: Subcapítulo

[REQUIREMENT]
STATEMENT: ...

[/SECTION](/SECTION)

[/SECTION](/SECTION)
```

O StrictDoc cria números de seção automaticamente. No exemplo acima, as seções terão seus títulos numerados da seguinte forma: `1 Capítulo` e `1.1 Subcapítulo`.

###### 6.2.3.1.2. Definição gramatical da seção

- **MID (Seção):** `0f52cfb294af480e806f0434d0a07757`
- **MID (Texto):** `7f2967ea1a41426ba15c0bdde2664920`

O elemento `[SECTION](SECTION)` é registrado por padrão na gramática do StrictDoc, mas os usuários podem substituir essa declaração definindo-o manualmente na especificação da gramática. Veja [6.3. Gramática do documento][4].

A gramática padrão de `[SECTION](SECTION)` é equivalente à seguinte definição manual:

```sdoc
[GRAMMAR]
ELEMENTS:
- TAG: SECTION
  PROPERTIES:
    IS_COMPOSITE: True
    PREFIX: None
    VIEW_STYLE: Narrative
  FIELDS:
  - TITLE: MID
    TYPE: String
    REQUIRED: False
  - TITLE: UID
    TYPE: String
    REQUIRED: False
  - TITLE: LEVEL
    TYPE: String
    REQUIRED: True
  - TITLE: PREFIX
    TYPE: String
    REQUIRED: True
  - TITLE: TITLE
    TYPE: String
    REQUIRED: True
```

O usuário pode adicionar qualquer campo personalizado à declaração gramatical. No entanto, o conjunto padrão de campos geralmente abrange a maioria dos casos de uso.

#### 6.2.4. Campos reservados

- **MID (Seção):** `324938c23b864864b4e8ff6a67b589a5`
- **MID (Texto):** `4d69fa95bd974d859973dbb34679a7c4`

Embora seja possível declarar uma gramática com campos totalmente personalizados, existe um conjunto fixo de campos reservados que o StrictDoc utiliza para a apresentação do sumário e da estrutura do documento:

| Campo reservado | Descrição |
| --- | --- |
| `MID` | Identificador de máquina do requisito. |
| `UID` | UID do requisito. |
| `LEVEL` | Controla se um nó recebe um número automático no TOC ou não. Veja [6.2.4.3. LEVEL][39]. |
| `STATUS` | Atualmente, só tem efeito na tela de Estatísticas do Projeto, que mostra o detalhamento do status dos requisitos. |
| `TITLE` | Título do requisito. O StrictDoc depende deste campo para criar a estrutura do documento e o sumário. |
| `STATEMENT` | Declaração do requisito. O StrictDoc apresenta este campo como um bloco longo de texto. |
| `COMMENT` | Um ou mais comentários sobre um requisito. |
| `RATIONALE` | A justificativa para um requisito. Apresentada visualmente da mesma forma que um comentário. |
| `RELATIONS` (anteriormente `REFS`) | O StrictDoc depende deste campo para vincular requisitos e construir informações de rastreabilidade. Este campo deve ser declarado após todos os outros campos de um nó. Nota: o campo `REFS` está obsoleto e foi substituído por `RELATIONS`. |

##### 6.2.4.1. `MID` – Identificador de máquina

- **MID (Seção):** `79b128720cd74a548d291e223b61c4bc`
- **UID:** `SECTION-UG-Machine-identifiers-MID`
- **MID (Texto):** `7fe2832d60014259a8d67a09f1db102a`

O StrictDoc suporta a geração automática de identificadores de máquina (MIDs). Este recurso opcional pode ser ativado individualmente para cada documento através da opção de configuração `ENABLE_MID` no nível do documento.

Se os MIDs estiverem ativados, o documento também deve fornecer uma gramática explícita para seus nós (consulte [6.3. Gramática do documento][4]), pois a gramática padrão não inclui o identificador `MID` para seus elementos `TEXT` e `REQUIREMENT` padrão. Todos os elementos da gramática devem incluir o campo `MID`.

```sdoc
[DOCUMENT]
TITLE: Olá, mundo!
OPTIONS:
ENABLE_MID: True

[GRAMMAR]
ELEMENTS:
- TAG: TEXT
  FIELDS:
  - TITLE: MID
    TYPE: String
    REQUIRED: True
  - TITLE: STATEMENT
    TYPE: String
    REQUIRED: True
- TAG: REQUIREMENT
  FIELDS:
  - TITLE: MID
    TYPE: String
    REQUIRED: True
  - TITLE: UID
    TYPE: String
    REQUIRED: True
  - TITLE: TITLE
    TYPE: String
    REQUIRED: True
  - TITLE: STATEMENT
    TYPE: String
    REQUIRED: True
```

Quando a opção `ENABLE_MID` está ativada, o StrictDoc gera automaticamente campos `MID` sempre que o documento é gravado de volta no sistema de arquivos. Com o servidor web, os MIDs são gerados automaticamente quando um documento, seção ou requisito é salvo. Com a interface de linha de comando, a geração do `MID` pode ser iniciada com um comando de exportação: executar `strictdoc export --formats sdoc` em um documento com `ENABLE_MID: True` fará com que todos os nós recebam MIDs gerados automaticamente.

> [!NOTE]
> O StrictDoc oferece a opção `ENABLE_MID` para cada documento individualmente, pois isso permite a integração de documentos com `MID` habilitado juntamente com documentos de terceiros, nos casos em que o recurso `MID` pode não ser necessário ou possível.

**Documentos Markdown**

Para documentos Markdown, o comportamento `ENABLE_MID` é ativado automaticamente — nenhuma opção em nível de documento é necessária. Em vez disso, a presença de um campo `MID` em um elemento gramatical personalizado é o sinal de ativação. Quando um arquivo de gramática `.gra.md` declara um campo `MID` para um tipo de elemento, o gravador Markdown insere automaticamente um identificador de máquina para cada nó desse tipo que ainda não o possua. Na próxima leitura, o valor persistido é tratado como permanente.

Exemplo de gramática com `MID` declarado:

```markdown
# Gramática Markdown StrictDoc

## Element: REQUIREMENT

### Field: MID

**Type**: String
**Required**: False

### Field: UID

**Type**: String
**Required**: False

### Field: STATEMENT

**Type**: String
**Required**: False
```

Com esta gramática anexada (`**Grammar**: requirements.gra.md`), qualquer nó `REQUIREMENT` que ainda não tenha um campo `**MID**` receberá um na primeira gravação.

###### 6.2.4.1.1. Identificadores únicos vs. identificadores de máquina (`MID` vs. `UID`)

- **MID (Seção):** `4afebe421fe341b8b609b1c24f47b708`
- **MID (Texto):** `a5a3d62d90f646aa8fac43795aa8fcbb`

Identificadores de máquina (MIDs) diferem de identificadores únicos (UIDs) e não os substituem. Um requisito, seção ou nó de documento pode ter ambos os campos `MID` e `UID` definidos. Por exemplo:

```sdoc
[REQUIREMENT]
MID: 06ab121d3c0f4d8c94652323b8f735c6
UID: SDOC-SSS-70
STATUS: Active
TITLE: Mover nós entre documentos
STATEMENT: >>>
A Ferramenta de Requisitos deverá permitir mover nós (seções, requisitos) entre documentos.
<<<
```

Vantagens de usar identificadores de máquina:

1. Os identificadores de máquina fornecem um meio robusto de identificar documentos, seções, requisitos ou nós personalizados. Um `MID` pode identificar unicamente um determinado nó, independentemente de outros campos como `UID` ou `TITLE`.
2. Os MIDs aumentam a portabilidade dos dados de requisitos. Mesmo quando convenções de nomenclatura de `UID` mudam ou nós são realocados, o `MID` continua identificando unicamente o nó original.
3. A identificação única de nós via MIDs permite rastreamento preciso de alterações usando a funcionalidade Diff/Changelog do StrictDoc. Isso permite que o algoritmo associe com exatidão requisitos, seções ou nós de documento, mesmo se forem movidos, renomeados ou sofrerem alterações de metadados.

Para projetos maiores, especialmente aqueles com ciclos de manutenção prolongados, recomenda-se fortemente ativar identificadores de máquina no início do ciclo de vida do projeto. Essa abordagem proativa garante rastreamento e gerenciamento robustos da documentação durante toda a duração do projeto.

##### 6.2.4.2. `UID`

- **MID (Seção):** `6a7c6a10b0fc4db7a5b32abedc3bb31c`
- **MID (Texto):** `2c3b050a2cd0444fb8948bb6adcb7085`

Identificador único do requisito. O StrictDoc não impõe limitações ao formato de um `UID`. Exemplos de convenções típicas para nomear UIDs:

- `REQ-001`, `SCA-001` (escalabilidade), `PERF-001` (desempenho), etc.
- `cES1008`, `cTBL6000.1` (exemplo dos requisitos cFS da NASA)
- Requisitos sem número, por exemplo `SDOC-HIGH-DATA-MODEL` (StrictDoc)
- `SAVOIR.OBC.PM.80` (diretrizes SAVOIR)

```sdoc
[DOCUMENT]
TITLE: StrictDoc

[REQUIREMENT]
UID: SDOC-HIGH-DATA-MODEL
STATEMENT: O StrictDoc deverá ser baseado em um modelo de dados.
```

> [!NOTE]
> Alguns documentos não utilizam identificadores únicos, o que torna impossível rastrear seus requisitos entre si. Na estrutura do StrictDoc, assume-se que um bom documento de requisitos tem todos os seus requisitos unicamente identificáveis; no entanto, o campo `UID` é opcional para acomodar documentos sem conexões entre requisitos.

##### 6.2.4.3. `LEVEL`

- **MID (Seção):** `f01eced244e842e28c0729d8458ac935`
- **UID:** `UG_NODE_WITHOUT_A_LEVEL`
- **MID (Texto):** `094425a33e8941d9a0016b4ed714c664`

Uma seção pode não ter um nível associado a ela. Para habilitar esse comportamento, o campo `LEVEL` deve ser definido como `None`.

```sdoc
[DOCUMENT]
TITLE: Documento Olá Mundo

[SECTION](SECTION)
TITLE: Seção 1
[/SECTION](/SECTION)

[SECTION](SECTION)
LEVEL: None
TITLE: Seção fora de sequência
[/SECTION](/SECTION)

[SECTION](SECTION)
TITLE: Seção 2
[/SECTION](/SECTION)
```

A seção sem nível será ignorada pelo sistema de numeração automática de níveis de seção do StrictDoc (`1`, `1.1`, `1.2`, `2`, ...).

O comportamento da opção `LEVEL: None` é recursivo. Se uma seção pai tiver seu `LEVEL` definido como `None`, todos os níveis de suas subseções e requisitos serão definidos automaticamente como `LEVEL: None` pelo StrictDoc.

##### 6.2.4.4. `STATUS`

- **MID (Seção):** `05c39a0bc4d9482ca4199c84b1981948`

##### 6.2.4.5. `TAGS`

- **MID (Seção):** `448aa949724e4361a5b2f317c40c7492`
- **MID (Texto):** `d7c2d72f849b413cb312d44813d25d5a`

Permite adicionar tags a um `[REQUIREMENT]`. As tags são uma lista separada por vírgulas de palavras únicas. Apenas tags alfanuméricas (`a-z`, `A-Z`, `0-9` e sublinhado `_`) são suportadas.

##### 6.2.4.6. `TITLE`

- **MID (Seção):** `62480ac9dbdf4e4fb5c533abefa19997`
- **MID (Texto):** `f5f9008f417e40aa8acd9da18ccd89d1`

O título do requisito. Todo requisito deve ter seu campo `TITLE` especificado.

> [!NOTE]
> Muitos documentos reais possuem requisitos com declarações e títulos, mas alguns documentos usam apenas declarações sem título — caso em que o `UID` torna-se o `TITLE`, e vice-versa.

Exemplo:

```sdoc
[DOCUMENT]
TITLE: StrictDoc

[REQUIREMENT]
UID: REQ-001
STATEMENT: O StrictDoc deverá permitir o gerenciamento de requisitos.
```

##### 6.2.4.7. `STATEMENT`

- **MID (Seção):** `fb3b2d0bbf4c43abaa09b29b106346d4`
- **MID (Texto):** `cea069906c2e4329bea0d97744984ba8`

A declaração do requisito. O campo pode ser de linha única ou de múltiplas linhas. Todo requisito deverá ter seu campo `STATEMENT` especificado.

##### 6.2.4.8. `RATIONALE`

- **MID (Seção):** `bf35d37584b34aabb5bf3b2e144beecb`
- **MID (Texto):** `7e63bdbce418401da8eb5aa607fd8fc2`

Um requisito deve ter um campo `RATIONALE` que explica ou justifica por que o requisito existe. Assim como os comentários, o campo de justificativa pode ser de linha única ou de múltiplas linhas.

```sdoc
[DOCUMENT]
TITLE: StrictDoc

[REQUIREMENT]
UID: REQ-001
STATEMENT: O StrictDoc deverá permitir o gerenciamento de requisitos.
COMMENT: Esclareça o significado ou forneça informações adicionais aqui.
RATIONALE: A presença do REQ-001 é justificada.
```

##### 6.2.4.9. `COMMENT`

- **MID (Seção):** `165b33aa61474a1db0ca0bd1f1279ba4`
- **MID (Texto):** `3928acde165b4505943154199ecd739a`

Um requisito pode ter um ou mais comentários explicando o requisito. Os comentários podem ser de linha única ou de múltiplas linhas.

```sdoc
[DOCUMENT]
TITLE: StrictDoc

[REQUIREMENT]
UID: REQ-001
STATEMENT: O StrictDoc deverá permitir o gerenciamento de requisitos.
COMMENT: Esclareça o significado ou forneça informações adicionais aqui.
COMMENT: >>>
Este é um comentário de múltiplas linhas.

O conteúdo é dividido por \n\n. Cada bloco é renderizado como um parágrafo separado.
<<<
```

##### 6.2.4.10. `RELATIONS`

- **MID (Seção):** `f10fd08172054423be7c00fcd16e61e9`
- **UID:** `SDOC_UG_REQUIREMENT_RELATIONS`
- **MID (Texto):** `c0c9c15d57e742ed80f12b8895f01de0`

O campo `RELATIONS` é usado para conectar requisitos entre si:

```sdoc
[DOCUMENT]
TITLE: StrictDoc

[REQUIREMENT]
UID: REQ-001
STATEMENT: O StrictDoc deverá permitir o gerenciamento de requisitos.

[REQUIREMENT]
UID: REQ-002
TITLE: Título do requisito nº 2
STATEMENT: Declaração do requisito nº 2
RELATIONS:
- TYPE: Parent
  VALUE: REQ-001
- TYPE: File
  VALUE: /full/path/file.py
```

Os tipos de relação suportados são: `Parent`, `Child` e `File`. Para serem usadas em um requisito, as relações devem primeiro ser registradas na gramática do documento. A gramática padrão define as relações `Parent` e `File`. Consulte [6.3.3. Relações][46] para mais detalhes.

O campo `RELATIONS` deve ser o último campo de um requisito.

Para relações `TYPE: Parent` e `TYPE: Child`, o atributo `VALUE` contém o `UID` do requisito pai ou filho. Um requisito pode referenciar múltiplos requisitos pai ou filho adicionando múltiplos itens `TYPE`/`VALUE`. Definir referências circulares (por exemplo, `Req-A ⇒ Req-B ⇒ Req-C ⇒ Req-A`) resulta em erros de validação e deve ser evitado.

O atributo `VALUE` em `TYPE: File` contém um nome de arquivo que referencia a implementação de (partes de) este requisito. Um requisito pode adicionar múltiplas referências a arquivos adicionando múltiplos itens `TYPE: File`/`VALUE`.

> [!NOTE]
> Na maioria dos projetos de requisitos, apenas as relações `Parent` devem ser usadas, possivelmente com papéis (`ROLE`). A relação `Child` deve ser usada apenas em casos específicos. Consulte [6.3.3.2. Relações Parent vs. Child][47] para mais detalhes.

> [!NOTE]
> Em um futuro próximo, planeja-se adicionar informações sobre referências externas (por exemplo, documentos de políticas da empresa, especificações técnicas, requisitos regulatórios, etc.).

> [!WARNING]
> Por design, o StrictDoc só exibirá links de pai ou filho se ambos os requisitos conectados por uma referência tiverem o campo `UID` definido.

###### 6.2.4.10.1. Papéis de relação (`Relation roles`)

- **MID (Seção):** `c357b57be45a4871a6dfb877483de702`
- **MID (Texto):** `a54f41576b2d40df92041862bef13600`

Uma relação de requisito pode ser especializada com um papel (`ROLE`). O papel deve ser registrado na gramática do documento; veja [6.3.3. Relações][46].

```sdoc
[DOCUMENT]
TITLE: Exemplo

[GRAMMAR]
ELEMENTS:
- TAG: REQUIREMENT
  FIELDS:
  - TITLE: UID
    TYPE: String
    REQUIRED: True
  - TITLE: TITLE
    TYPE: String
    REQUIRED: True
  - TITLE: STATEMENT
    TYPE: String
    REQUIRED: True
  RELATIONS:
  - TYPE: Parent
    ROLE: Refines

[REQUIREMENT]
UID: REQ-2
TITLE: Título do requisito
STATEMENT: >>>
Declaração do requisito.
<<<
RELATIONS:
- TYPE: Parent
  VALUE: REQ-1
  ROLE: Refines
```

Neste exemplo, `REQ-1` é o pai de `REQ-2` e `REQ-2` refina (`Refines`) `REQ-1`.

O nome reverso de um papel, se necessário, é configurado na gramática com `REVERSE_ROLE`. Ele não é repetido nas relações individuais dos requisitos. Consulte [6.3.3.1. Papéis de relação][48] para a sintaxe na gramática.

---

itrários, como "PRIORIDADE", "PROPRIETÁRIO" ou até mesmo campos mais especializados, como "Nível de Integridade de Segurança Automotiva (ASIL)" ou "Método de verificação". Consulte [🔗 6.3. Gramática do documento](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-DOCUMENT-GRAMMAR). - O desempenho do analisador [textX](https://github.com/textX/textX) e a geração incremental paralela de documentos são excelentes: a geração de árvores de documentos com até 2000 a 3000 requisitos em páginas HTML leva apenas alguns segundos. A partir da segunda execução, somente os documentos alterados são regenerados. Ainda é possível otimizar o desempenho. Veja também um resumo das limitações existentes do StrictDoc: [🔗 24. Limitações do StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_LIMIT). SDOC_UG_CONTACT Incoming links from: [Text node from section "21. Portability considerations"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#e15260727be84ce394386a4f95c627ae) [Text node from document "F.A.Q."](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_03_faq.sdoc.html#5acdfccd5771492f95b70328bd599cf7) 2 ### 1.1. Entre em contato com os desenvolvedores MID: bcd0cf7c13cf4cf2ab176455aedc0c90 UID: SDOC_UG_CONTACT MID: 3ae6491057674be1abf057b7e0d9bf21 DECLARAÇÃO: Participe da lista de discussão do StrictDoc no groups.io: [https://groups.io/g/strictdoc](https://groups.io/g/strictdoc). A partir do primeiro trimestre de 2025, este será o principal canal para discussões gerais e anúncios sobre o StrictDoc, unindo três comunidades anteriormente separadas: e-mail, GitHub e Discord. Para discussões mais interativas, junte-se a nós no Discord. Aqui está o link de convite: [https://discord.gg/4BAAME9MmG](https://discord.gg/4BAAME9MmG). Os desenvolvedores também podem ser contatados por e-mail: Stanislav Pankevich [s.pankevich@gmail.com](mailto:s.pankevich@gmail.com) e Maryna Balioura [mettta@gmail.com](mailto:mettta@gmail.com). Consulte também [🔗 Perguntas frequentes](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_03_faq.sdoc.html#SDOC_FAQ) para tópicos comuns e [🔗 Solução de problemas](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_05_troubleshooting.sdoc.html#SDOC_TROUBLESHOOTING) para solucionar os problemas mais frequentes. #### 1.1.1. Horário de atendimento do StrictDoc MID: 8e4ede8cdc70402b91a59026d31a7020 MID: c46def916b6f4df692c95f47414feebb DECLARAÇÃO: A equipe do StrictDoc realiza uma reunião semanal de atendimento com duração de 1 hora. O StrictDoc Office Hours oferece um espaço aberto para usuários e colaboradores se conectarem com a equipe principal. A participação espontânea é muito bem-vinda – sinta-se à vontade para participar a qualquer momento com perguntas, ideias ou feedback. Por padrão, esses horários são usados ​​para o desenvolvimento do StrictDoc, a menos que um tópico específico seja acordado com antecedência. O objetivo é equilibrar as principais prioridades de desenvolvimento com as contribuições da comunidade. Embora a equipe siga um roteiro bem definido, essas sessões criam um espaço para discutir solicitações de recursos, melhorias e outros tópicos que são mais importantes para os usuários — especialmente os colaboradores mais ativos. As atualizações da agenda serão publicadas no calendário quando necessário. Aqui está um [calendário público do Google](https://calendar.google.com/calendar/embed?src=9e52bdb79398efa1c138c5938a54d48918b2858a9564f7326477879ec27c34b3%40group.calendar.google.com&ctz=Europe%2FBerlin) ao qual você pode se inscrever. Ao adicionar o calendário, recomenda-se ativar as notificações para eventos novos e atualizados. Isso garante que você será informado caso a agenda de um evento seja atualizada com anúncios ou se o evento for cancelado. ## 2. Exemplos MID: e0a00ca3085f444187050ce9576aa31b SDOC_UG_HELLO_WORLD Incoming link from: [Text node from section "4.1. Static HTML export"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#c092847abfa04295b63f943c951f24c8) 1 ### 2.1. Olá Mundo MID: 2122186075e8455181178b01331101fa UID: SDOC_UG_HELLO_WORLD MID: ffbdb80fb21d48adbaeffb782d7994a2 DECLARAÇÃO: Exemplo de "Olá Mundo" na linguagem de texto SDoc: ``` [DOCUMENTO] TÍTULO: Requisitos de Alto Nível PREFIXO: HLR- [REQUISITO] UID: HLR-1 TÍTULO: Requisito inicial de alto nível DECLARAÇÃO: >>> O sistema deverá fornecer um aplicativo "Olá, mundo!". <<< ``` --- Abra um programa de terminal de linha de comando compatível com o seu sistema. Após instalar o StrictDoc (veja [🔗 3. Instalando o StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_GETTING_STARTED) abaixo), use o comando strictdoc new para gerar um esqueleto de projeto "Olá, mundo!". ``` cd <uma pasta principal de sua escolha> ``` Execute o StrictDoc da seguinte forma: ``` strictdoc novo hello_world ``` O resultado esperado: ``` ╔═════════════════════════════════════════════════════════════╗ ║ Esqueleto do projeto StrictDoc criado ║ ╚════════════════════════════════════════════════════════════════╝ Local: hello_world Próximos passos: 1. Acesse o diretório do projeto: cd hello_world 2. Exporte a documentação HTML estática: strictdoc export . 3. Inicie o servidor web: strictdoc server . Tempo total de execução ........................................ 0,01s ``` ### 2.2. Repositório de exemplos StrictDoc MID: 83369fc77d584407b530b179a449479b MID: d6bde8e4055b42138d216b48692c8f26 DECLARAÇÃO: O repositório [strictdoc-examples](https://github.com/strictdoc-project/strictdoc-examples) contém uma coleção de exemplos básicos. Visite o repositório e leia o arquivo README para obter mais detalhes. ### 2.3. Repositório de modelos StrictDoc MID: 0a736f05ab154b2599988b63201d4f10 MID: 47c2088447d7452ba28962ee220ba63a DECLARAÇÃO: The [strictdoc-templates](https://github.com/strictdoc-project/strictdoc-templates) repository contains a growing collection of templates from the industry standards like DO-178C (aviation) and ECSS-E-ST-40C (space). ### 2.4. Outros exemplos MID: 2b2e39c48cc740e5b8452d76881f667d MID: 2eaa8bfe5a354fcbb704ea7fd94f3a0a DECLARAÇÃO: Para um exemplo mais completo, consulte o arquivo fonte desta documentação, que foi escrito usando o StrictDoc: [strictdoc_01_user_guide.sdoc](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc). - [Exportação HTML do StrictDoc (este site)](https://strictdoc.readthedocs.io/en/latest/) SDOC_UG_COMEÇANDO Incoming link from: [Text node from section "2.1. Hello World"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#ffbdb80fb21d48adbaeffb782d7994a2) 1 ## 3. Instalando o StrictDoc MID: 821b818006a14ed7aeb025d9ac8fe8b6 UID: SDOC_UG_COMEÇANDO ### 3.1. Requisitos MID: 4e9f094a7b2949edb23c817c5e2276e4 MID: e7e4c2982d8e49deaa9b7413a09a4efa DECLARAÇÃO: - Python 3.10+ - macOS, Linux ou Windows - Programa de terminal de linha de comando Dependendo do sistema operacional, um programa de terminal pode ser, por exemplo: - Terminal ou iTerm2 no macOS - Terminal Gnome ou konsole no Linux - Terminal ou PowerShell no Windows. É necessário um programa de terminal para inserir todos os comandos descritos neste guia do usuário. ### 3.2. Instalando o StrictDoc como um pacote Pip (método recomendado) MID: 914da2bf10364a6fbd9fc7f48b96c6e5 MID: 872a60c673854cfd909787f2379d88c7 STATEMENT: ``` pip install strictdoc ``` ### 3.3. Instalando a versão "nightly" do StrictDoc como um pacote Pip MID: b3e2c50e2d7e46acbce7ea0c646776ca MID: 867f22a2767a434586d1ee4f7ee161fb DECLARAÇÃO: Às vezes, leva algum tempo até que os recursos e correções mais recentes cheguem à versão estável do Pip. Nesse caso, é possível instalar um pacote Pip diretamente do repositório Git: ``` pip install -U --pre git+https://github.com/strictdoc-project/strictdoc.git@main ``` ### 3.4. Instalando o StrictDoc em um contêiner Docker MID: 9e95ac9422f44aae92c0615176153815 MID: 32e04944c2a14ead93248ff1ea37a68d DECLARAÇÃO: O StrictDoc pode ser instalado com uma imagem Docker dedicada. Para construir a imagem: ``` docker build . \ --build-arg STRICTDOC_SOURCE=pypi \ -t strictdoc:latest ``` The STRICTDOC_SOURCE argument is optional (default value is pypi) and can be used to specify which Git revision the container shall check out when installing StrictDoc with pip install. Possible values: a branch name, e.g., main, or a commit hash. To run the container: ``` docker run \ --name strictdoc \ --rm \ -e HOST_UID=$(id -u) \ -e HOST_GID=$(id -g) \ -v "$(pwd):/data" \ -i -t \ strictdoc:latest \ /bin/bash -c "strictdoc export --formats=html" ``` | **Opção** | **Descrição** | | --- | --- | | --rm | Remova o contêiner ao sair dele. | | HOST_UID e HOST_GID | Essas variáveis ​​de ambiente são usadas para informar ao contêiner que ele deve criar um usuário strictdoc com esses valores. Isso permite que o conteúdo gerado pelo contêiner seja visível fora dele, com as permissões do usuário do host. | | -v "<pasta em host>:/data" | Normalmente, a pasta no host deve ser a pasta que contém a documentação do StrictDoc. A pasta /data deve sempre ser especificada sem alterações, pois é onde o contêiner Docker foi projetado para operar. | | /bin/bash -c "..." | Normalmente, esse comando será `strictdoc export`, mas também pode ser omitido, caso em que o `docker run` entrará no contêiner via SSH. | Se você estiver entrando no contêiner manualmente, o comando strictdoc pode ser executado da seguinte forma: ``` bash-5.1# strictdoc export . bash-5.1# exit ``` A documentação deverá ser gerada em ./output/html, que é acessível tanto no host quanto dentro do container. ### 3.5. Instalando o StrictDoc como um pacote Snap (não mantido) MID: e441594df15841d38f717194b722f3de MID: 2adfe1bc6be542c3885ca4ea80b8d6e1 DECLARAÇÃO: Este método de instalação do StrictDoc não recebe mais manutenção. Se você deseja utilizá-lo, consulte as instruções em developer/snap/README.md. ### 3.6. Instalando o StrictDoc com Nix MID: 4af1193170a7416d81a799344dfc8ed6 MID: 2045b5e37fc34a83b7457c43d816bf2c DECLARAÇÃO: O StrictDoc está [empacotado no nixpkgs](https://search.nixos.org/packages?query=strictdoc) como strictdoc. Você pode experimentar sem instalar com nix-shell: ``` nix-shell -p strictdoc ``` ou execute nix: ``` nix run nixpkgs#strictdoc ``` Ou você pode adicioná-lo aos pacotes do seu sistema com: ``` ambiente.Pacotes do sistema = [ pacotes.strictdoc ]; ``` ### 3.7. Executando o StrictDoc como um binário independente (experimental) MID: 14d29ed55bd94f39858248860f9f8ee7 MID: 97deb96f348549d29f495c63c2a3e00c DECLARAÇÃO: The standalone binary runs StrictDoc without a Python installation. The binary is built with PyInstaller. The zip files are attached as assets to each release on the [GitHub releases page](https://github.com/strictdoc-project/strictdoc/releases). Each zip file contains the binary for one platform: - strictdoc-<version>-linux-x86_64.zip - strictdoc-<version>-darwin-arm64.zip (macOS on Apple Silicon only) - strictdoc-<version>-windows-amd64.zip Unzip the file and run the strictdoc executable in the strictdoc folder (strictdoc.exe on Windows). Keep the _internal folder next to the executable. ``` strictdoc/documentação de exportação strictdoc/documentação do servidor strictdoc/documentação do servidor strictdoc/ ``` Notas da plataforma: - A exportação para HTML2PDF requer o Google Chrome. O arquivo executável não inclui o Chrome. - O binário do macOS não está assinado. Se o macOS bloquear o binário, remova o atributo de quarentena com xattr -dr com.apple.quarantine strictdoc. Para gerar o binário e o arquivo zip a partir de um checkout do StrictDoc, execute: ``` invoke release-pyinstaller --output-dir build/pyinstaller_dist ``` ## 4. Executando StrictDoc MID: 6cc72bf1a2a94999954e148a6bef374c SECTION-UG-Static-HTML-export Incoming link from: [2.1.1. StrictDoc HTML export](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-2) 1 ### 4.1. Exportação HTML estática MID: 1685e4d63d9746b784b4a55f17b0de30 UID: SECTION-UG-Static-HTML-export MID: c092847abfa04295b63f943c951f24c8 DECLARAÇÃO: A maneira mais fácil de ver o recurso de exportação de HTML estático em ação é executar o exemplo [🔗 2.1. Olá Mundo](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_HELLO_WORLD) . O comando de exportação é o principal responsável pela geração de documentação. O formato de exportação nativo do StrictDoc é HTML. O comando de exportação suporta diversos parâmetros, incluindo a opção de selecionar formatos de exportação (HTML, RST, Excel, etc.). As opções podem ser exploradas com o --ajuda comando ``` strictdoc export --help ``` SEÇÃO-UG-Servidor Web Incoming link from: [3.1.1. StrictDoc web-based graphical user interface](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-3) 1 ### 4.2. Servidor web MID: 1a059d3ae7da45f8b53f3d74f3580980 UID: SEÇÃO-UG-Servidor Web MID: 1fc9f6f4f84d47439bf6aa3404227ca4 DECLARAÇÃO: O StrictDoc oferece suporte a uma interface de usuário baseada na web. O servidor web do StrictDoc é iniciado por meio do comando `server`, que aceita como parâmetro o caminho para uma árvore de documentação. ``` servidor strictdoc. ``` O comando do servidor aceita diversas opções. Para explorar as opções, execute: ``` servidor strictdoc --ajuda ``` O StrictDoc usa 127.0.0.1 como host padrão e 5111 como porta padrão. Ao executar dentro do Docker, o argumento host --host pode ser especificado, por exemplo, --host 0.0.0.0 ou um host ou endereço IP mais específico. O host e a porta também podem ser configurados no arquivo de configuração do Python, veja [🔗 17.1.12.1. Host e porta](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Host-and-port). Observação A implementação da interface web está em andamento. Consulte [🔗 24.2. Limitações da interface web do usuário](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_LIMIT_WEB) para uma visão geral das limitações existentes. #### 4.2.1. Recarregamento ao vivo (--watch) MID: 3556cc0790954c0dadab5da0c80cdfcc MID: f48a8731afa84849af3c06f302d24c98 DECLARAÇÃO: O --assistir Essa opção permite a detecção automática de alterações nos arquivos e a atualização instantânea de todos os navegadores conectados: ``` servidor strictdoc --watch . ``` Quando --assistir Quando ativo, o StrictDoc monitora os arquivos de documentos de entrada em busca de alterações. Se um arquivo for modificado por uma ferramenta externa (como um editor de texto ou uma operação de controle de versão), o StrictDoc reconstrói a árvore de documentação e envia um sinal de recarregamento para todas as abas do navegador conectadas. Observação A recarga automática só é acionada por alterações externas nos arquivos monitorados. Edições feitas pela própria interface web do StrictDoc não acionam uma recarga, já que o servidor já lida com essas alterações internamente. SEÇÃO-UG-Considerações de segurança Incoming link from: [Text node from section "25. Known issues"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#9282f2d7218a4f2e967b6df45b0347ab) 1 ### 4.3. Considerações de segurança MID: 9f7fcbdd8e564af8986349deb09745a5 UID: SEÇÃO-UG-Considerações de segurança MID: 4fa89608f70e4a84a0e4b2930da28bbe DECLARAÇÃO: Aviso **Resumindo**: o servidor web do StrictDoc ainda não está totalmente protegido contra uso inseguro. Tornar o StrictDoc seguro para implantação em redes públicas é um esforço contínuo. O uso das interfaces de linha de comando e web do StrictDoc deve ser mais seguro se o servidor web não estiver implantado em uma rede pública. Devido às limitações atuais (consulte [🔗 24.2. Limitações da interface de usuário web](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_LIMIT_WEB)), o StrictDoc exige a execução de um servidor por meio de uma interface de linha de comando em uma janela ou processo do sistema operacional e a confirmação das alterações nos documentos usando o Git em outra janela ou processo do sistema operacional. Implantar o StrictDoc como um servidor web compartilhado é impraticável, pois ainda requer confirmações manuais nos arquivos SDoc por meio da linha de comando do servidor usando o Git. O plano de desenvolvimento futuro para o StrictDoc visa permitir seu uso como um aplicativo de servidor independente, o que inclui a resolução dos seguintes problemas relacionados à segurança. O que torna o servidor web do StrictDoc inseguro: - A interface web não está totalmente protegida contra entradas inseguras, como strings ou arquivos malformados. O servidor web não realiza verificações abrangentes de integridade no tamanho e na validade das entradas em todos os seus endpoints HTTP. - O StrictDoc utiliza o módulo [pickle](https://docs.python.org/3/library/pickle.html) para armazenar em cache os arquivos SDoc, melhorando significativamente o desempenho. No entanto, o módulo pickle não é seguro. Os arquivos serializados (pickle) são atualmente armazenados na pasta /tmp, o que representa riscos em determinadas circunstâncias. - As propriedades relacionadas à segurança do analisador textX/Arpeggio ainda não são compreendidas. Abrimos uma solicitação para acompanhar isso no projeto original: [textX - Considerações de segurança (#422)](https://github.com/textX/textX/discussions/422). - Diversos usos de expressões regulares podem ser inseguros, alguns dos quais foram identificados pelo analisador CodeQL do GitHub. - Os aspectos de segurança das dependências do StrictDoc ainda não foram analisados. Problemas conhecidos relacionados à segurança são rastreados no GitHub, sob o [rótulo "Security"](https://github.com/strictdoc-project/strictdoc/issues?q=is%3Aissue+is%3Aopen+security+label%3ASecurity). À medida que o StrictDoc se torna utilizável sem acesso pela linha de comando, todos os problemas conhecidos precisarão ser resolvidos ou reconhecidos como limitações conhecidas. Estamos empenhados em aprimorar continuamente a funcionalidade e a segurança do StrictDoc e agradecemos o feedback e as contribuições dos usuários nessa área. SDOC_UG_IDE_SUPPORT ## 5. Suporte a IDE MID: 6d489d82b2e24bfeb2919be24262468f UID: SDOC_UG_IDE_SUPPORT MID: aad57726976f4882982458de90d168c7 DECLARAÇÃO: A sintaxe de marcação da linguagem StrictDoc (SDoc) pode ser ativada em todas as IDEs que suportam as gramáticas do TextMate. Quando a gramática StrictDoc é integrada a uma IDE, a sintaxe SDoc passa a ser destacada, assim como qualquer outra sintaxe, como Markdown, RST, Python, etc. As gramáticas do TextMate podem ser definidas nos formatos JSON ou PLIST. A [sintaxe do Sublime Text](https://www.sublimetext.com/docs/syntax.html) é semelhante à gramática do TextMate, mas possui mais recursos e não é mais compatível com versões anteriores das gramáticas JSON e PLIST do TextMate. Sabe-se que os seguintes IDEs funcionam: - Microsoft Visual Studio Code (TextMate JSON) - PyCharm e WebStorm da JetBrains (TextMate JSON). Espera-se que os outros [IDEs da JetBrains](https://www.jetbrains.com/products/) também funcionem. - Eclipse (TextMate JSON) - Sublime Text (Sublime Syntax) - Neovim (Tree-sitter grammar) Due to the incompatibilities between these formats, the markup files are provided in separate repositories: - [strictdoc-project/strictdoc.tmLanguage](https://github.com/strictdoc-project/strictdoc.tmLanguage) – Arquivos de gramática TextMate para StrictDoc (JSON). - [strictdoc-project/strictdoc.tmbundle](https://github.com/strictdoc-project/strictdoc.tmbundle) – Arquivos de gramática TextMate para StrictDoc (PLIST). - [strictdoc-project/strictdoc.sublime-syntax](https://github.com/strictdoc-project/strictdoc.sublime-syntax) – Realce de sintaxe da marcação StrictDoc no Sublime Text. - [manueldiagostino/tree-sitter-strictdoc](https://github.com/manueldiagostino/tree-sitter-strictdoc) – Analisador Tree-sitter StrictDoc para Neovim. - [awschult002/strictdoc.nvim](https://github.com/awschult002/strictdoc.nvim) – Plugin Neovim para StrictDoc (Lua puro): realce de sintaxe, indentação visual aninhada, formatação (:StrictdocFormat, formatação opcional ao salvar), integração com :make via formato strictdoc com correção rápida de erros, navegação entre nós e objetos de texto, recolhimento de código, visualização de estrutura de tópicos e saltos entre tags para UIDs e âncoras em arquivos .sdoc . As instruções para instalar a linguagem de marcação StrictDoc podem ser encontradas em todos os repositórios. Para qualquer outra IDE, quando possível, recomenda-se usar o formato JSON do TextMate, a menos que se saiba que uma determinada IDE suporta apenas o formato de pacote TextMate (.tmbundle). A exceção é o Sublime Text, que possui seu próprio formato. Observação A gramática TextMate e a sintaxe Sublime para StrictDoc fornecem apenas realce de sintaxe. Recursos mais avançados, como autocompletar e validação profunda de requisitos, só podem ser obtidos com uma implementação dedicada do Protocolo de Servidor de Linguagem (LSP) para StrictDoc. O LSP para StrictDoc está no roteiro de longo prazo do StrictDoc; consulte [Melhoria: Servidor de Protocolo de Linguagem para linguagem de texto SDoc #577](https://github.com/strictdoc-project/strictdoc/issues/577). SECTION-UG-SDoc-syntax Incoming link from: [1.1.1. SDoc text markup](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-1) 1 ## 6. Sintaxe SDoc MID: 24fb3436fa8c4b36929183eaac269376 UID: SECTION-UG-SDoc-syntax MID: 556a4f61a4884f3088a743a0717f397f DECLARAÇÃO: O StrictDoc define uma sintaxe especial para escrever documentos de especificações. Essa sintaxe é chamada SDoc e sua gramática é codificada com a ferramenta [textX](https://github.com/textX/textX) . A gramática é definida usando a linguagem textX para definição de gramáticas e está localizada em um arquivo de gramática: [grammar.py](https://github.com/strictdoc-project/strictdoc/blob/main/strictdoc/formats/sdoc/grammar/grammar.py). Eis como um documento SDoc mínimo possível se parece: ``` [DOCUMENTO] TÍTULO: StrictDoc ``` Esta documentação foi escrita usando o StrictDoc. Aqui está o arquivo fonte: [strictdoc_01_user_guide.sdoc](https://github.com/strictdoc-project/strictdoc/blob/main/docs/strictdoc_01_user_guide.sdoc). ### 6.1. Estrutura do documento MID: 43c9624d3c97433a97f8e8f39e2dd784 MID: 5419c0c9bfcc4922ac5aa79ddb333188 STATEMENT: Um documento SDoc consiste em uma declaração [DOCUMENT] seguida por uma sequência de **nós folha** ou **nós compostos**. Um **nó folha** não pode conter nenhum nó filho. É simplesmente um nó com campos de texto. Os nós folha padrão são definidos como [TEXTO] ou [REQUISITO]. Qualquer outro [...] Um nó folha personalizado pode ser registrado por um usuário em uma gramática de documento conforme descrito abaixo em [🔗 6.3. Gramática de documento](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-DOCUMENT-GRAMMAR). Exemplo de um nó folha: ``` [REQUISITO] DECLARAÇÃO: StrictDoc será baseado em um modelo de documento. ``` Um **nó composto** pode conter outros nós compostos ou nós folha. O nó composto padrão é [SECTION](SECTION), que modela uma seção/capítulo em um documento. Qualquer outro [...] Um nó composto pode ser registrado por um usuário em uma gramática de documento. Exemplo de um nó composto: ``` [SEÇÃO](SEÇÃO) TÍTULO: Modelo de documento [REQUISITO] DECLARAÇÃO: StrictDoc será baseado em um modelo de documento. [/SECTION](/SECTION) ``` Os elementos do documento são descritos mais detalhadamente abaixo em [🔗 6.2. Elementos do documento](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-DOCUMENT-ELEMENTS). ELEMENTOS DO DOCUMENTO - SEÇÃO-UG Incoming link from: [Text node from section "6.1. Document structure"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#5419c0c9bfcc4922ac5aa79ddb333188) 1 ### 6.2. Document elements MID: b4ceeb12bdf1448cb97b7974d4980189 UID: SECTION-UG-DOCUMENT-ELEMENTS Documento SECTION-UG Incoming link from: [Text node from section "23.2.1. Query engine"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#29ffc3e91d8045589b0837f647286128) 1 #### 6.2.1. DOCUMENTO MID: db088d5977934056a851a24988e9266c UID: Documento SECTION-UG MID: 4b5c6f6fd70e44be8e5be10a38427e77 DECLARAÇÃO: O elemento [DOCUMENT] deve sempre estar presente em um documento SDoc. Ele é a raiz do grafo de um documento SDoc. ``` [DOCUMENTO] TÍTULO: StrictDoc ``` Os seguintes campos de DOCUMENTO são permitidos: | **Campo** | **Descrição** | | --- | --- | | TÍTULO | Título do documento (obrigatório) | | UID | Identificador único do documento | | VERSÃO | Versão atual do documento. As macros especiais @-GIT_VERSION e GIT_BRANCH podem ser usadas para obter a versão do documento do Git automaticamente. Exemplo: VERSION: @GIT_VERSION (Git branch: @GIT_BRANCH). | | DATA | Data de publicação do documento. As macros especiais @GIT_COMMIT_DATE e GIT_COMMIT_DATETIME podem ser usadas para obter a data do documento do Git. Exemplo: DATE: @GIT_COMMIT_DATETIME. | | CLASSIFICAÇÃO | Classificação de segurança do documento, por exemplo, Público, Interno, Restrito, Confidencial. | | PREFIXO (anteriormente REQ_PREFIX) | Prefixo de requisito que deve ser usado para a geração automática de UIDs. Consulte [🔗 9.1. Atribuição automática de UID de requisitos](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Automatic-assignment-of-requirements-UID). Este campo era chamado de REQ_PREFIX, mas foi descontinuado desde o segundo trimestre de 2025. O alias REQ_PREFIX será removido do código-fonte no terceiro trimestre de 2025. | | RAIZ | Define se um documento é um objeto raiz em um gráfico de rastreabilidade. Assume-se que um documento raiz não possui requisitos pai. O cálculo das estatísticas do projeto ignorará todos os requisitos do documento raiz ao calcular a métrica. Nível não raiz requisitos não relacionados a nenhum requisito principal. | | OPÇÕES | Opções de configuração do documento | A declaração DOCUMENTO deve sempre conter um campo TÍTULO. Os demais campos são opcionais. O campo OPÇÕES pode ser utilizado para especificar as opções de configuração do documento. Observação A sequência dos campos é definida pela gramática do documento, ou seja, não deve ser alterada. OPÇÕES_DE_CAMPO_DO_DOCUMENTO ##### 6.2.1.1. Opções de configuração do documento MID: c75dc4ddd0c349e489817076877394a7 UID: OPÇÕES_DE_CAMPO_DO_DOCUMENTO MID: 45f3cb9a3da54852a83670af72a4d21b DECLARAÇÃO: O campo OPTIONS pode ter os seguintes campos de atributo: | **Campo** | **Valores de atributos** | | --- | --- | | ENABLE_MID | Falso (padrão), Verdadeiro | | MARCAÇÃO | RST (padrão), HTML, Texto | | AUTO_LEVELS | Ligado (padrão), Desligado | | VIEW_STYLE | Em linha (padrão), Tabela, Zebra | | NODE_IN_TOC | Verdadeiro (padrão), Falso | ###### 6.2.1.1.1. ENABLE_MID MID: 0f566e0d07bf4194adabc4fba2fdf919 MID: 196b9e9d857548bebecc698903a593de DECLARAÇÃO: Consulte [🔗 6.2.4.1. MID – Identificador de máquina](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Machine-identifiers-MID). ###### 6.2.1.1.2. MARCAÇÃO MID: 8cef59608d3942c88dc554f5531e2d8a MID: 19f65eabcd1c4f28a0091133979b5b6e DECLARAÇÃO: A opção MARKUP controla qual renderizador de marcação será usado. As opções disponíveis são: RST, HTML e Texto. O padrão é RST. ###### 6.2.1.1.3. AUTO_LEVELS MID: 48c614864015426b8cb98d423201ad43 MID: 915b35a9193348108e60968f9b60c1d0 DECLARAÇÃO: A opção AUTO_LEVELS controla o sistema de numeração automática dos níveis de seção do StrictDoc. As opções disponíveis são: Ligado / Desligado. O padrão é Ligado. No caso de "Ligado", o [SEÇÃO].NÍVEL Os campos devem estar ausentes ou podem conter apenas None para excluir essa seção da numeração automática de seções do StrictDoc. Veja também [🔗 6.2.4.3. LEVEL](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#UG_NODE_WITHOUT_A_LEVEL). Em caso de desligado, todos [SEÇÃO].NÍVEL Os campos devem ser preenchidos. SECTION-UG-VIEW_STYLE Incoming link from: [Text node from section "6.3.2.3. VIEW_STYLE"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#4678706b4c864f459d1b478cd703fcc1) 1 ###### 6.2.1.1.4. VIEW_STYLE MID: 8cde71c0f4d448c2a8939f9a81af7ac7 UID: SECTION-UG-VIEW_STYLE MID: 538a721c42824ad6b94a2f54780887ea DECLARAÇÃO: A opção VIEW_STYLE controla se os elementos do requisito são exibidos em linha ou como blocos de tabela. As opções disponíveis são: - Narrativa - Em linha - Tabela - Zebra - Simples O estilo padrão é Narrativo. Esse estilo exibe metadados e imprime os campos dos nós sem as tabelas ao redor, sendo mais adequado para documentos em que os nós contêm conteúdo descritivo (ou seja, parágrafos de texto). Os estilos Inline, Table e Zebra são variações de um formato baseado em tabela, projetado para nós semelhantes a requisitos. O estilo Simples é a opção mais básica, mostrando apenas o conteúdo dos campos do nó, sem quaisquer metadados. ``` [DOCUMENTO] TÍTULO: Olá mundo OPÇÕES: VIEW_STYLE: Narrativa ``` Observação A opção VIEW_STYLE também pode ser especificada individualmente para cada elemento gramatical, veja [🔗 6.3.2.3. VIEW_STYLE](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-VIEW_STYLE-2). ###### 6.2.1.1.5. NODE_IN_TOC MID: bdf01de0fc414b70a6a07118396b23b0 MID: e9e7522f3a094f5ea809f7bae93384d7 DECLARAÇÃO: A opção NODE_IN_TOC controla se o título do requisito aparece no sumário. As opções disponíveis são: True / Falso. O padrão é Verdadeiro. ``` [DOCUMENTO] TÍTULO: Olá mundo OPÇÕES: NODE_IN_TOC: Verdadeiro ``` ##### 6.2.1.2. Metadados adicionais MID: 726b6a1a2f854e82a7670cb8480b887e MID: f86d45b7ad1a48ec919b43a695ca9126 DECLARAÇÃO: O StrictDoc permite a adição de metadados adicionais no elemento [DOCUMENT] . O campo METADATA: aceita qualquer número de entradas, cada uma consistindo em um par chave-valor em uma linha separada. As chaves devem começar com uma letra e terminar com dois pontos, mas não são restringidas de outra forma. ``` [DOCUMENTO] TÍTULO: Olá mundo OPÇÕES: NODE_IN_TOC: Verdadeiro METADADOS: AUTOR: John Doe APROVADO POR: Jane Smith ``` Os metadados adicionais também são incluídos na primeira página do PDF exportado. Isso é útil para exibir informações específicas do documento, como o nome do autor ou os identificadores do projeto. Observação A página inicial pode ser ainda mais personalizada usando a diretiva html2pdf_template em strictdoc_config.py. Veja [🔗 17.1.6. Caminho para o modelo HTML2PDF personalizado](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Path-to-custom-HTML2PDF-template). SECTION-UG-Leaf-nodes Incoming link from: [Text node from section "6.3.2.1. IS_COMPOSITE"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#5396d4571b4c4204b093a44980a489ed) 1 #### 6.2.2. Nós folha MID: 93085eee6a214a0a85aa94472f0a0a6c UID: SECTION-UG-Leaf-nodes ##### 6.2.2.1. TEXTO MID: 23cbc84e92294aa0aeb0bb279d914480 MID: 4474709783b74b1ca31fa754c712344e DECLARAÇÃO: Um nó de texto é o nó de documento mais básico, usado para texto normal de documento. O [TEXT] é um dos elementos folha padrão declarados na gramática padrão do StrictDoc. Veja [🔗 6.3. Gramática do documento](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-DOCUMENT-GRAMMAR). ``` [DOCUMENTO] TÍTULO: StrictDoc [TEXTO] DECLARAÇÃO: >>> StrictDoc é um software para documentação técnica. <<< ``` De acordo com a [regra estrita nº 2 da seção 6.5.2: Nenhum conteúdo é permitido fora da gramática SDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Strict-rule-2), conteúdo arbitrário não pode ser escrito fora da estrutura gramatical do StrictDoc. O nó [TEXT] é, portanto, um elemento gramatical designado para escrever conteúdo de texto arbitrário, a menos que outros nós, como REQUIREMENT, sejam usados ​​em seu lugar. Aviso Se o seu projeto ainda usa tags [FREETEXT] antigas , considere migrar para a nova sintaxe [TEXT]. A justificativa por trás da mudança FREETEXT-TEXT e o caminho de migração são descritos em [🔗 26.1. Migração FREETEXT-TEXT (junho de 2024)](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-FREETEXT-TEXT). ##### 6.2.2.2. REQUISITO MID: 6426b56116ba428fbba395c79dc2eacc MID: f221cd0c72f846b385ec2f0a9ddd15d5 DECLARAÇÃO: O REQUISITO é usado para criar requisitos, por exemplo, requisitos técnicos ou requisitos de projeto. Semelhante ao TEXT, o REQUIREMENT é um elemento folha padrão declarado na gramática padrão do StrictDoc, veja [🔗 6.3. Gramática do documento](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-DOCUMENT-GRAMMAR). ``` [DOCUMENTO] TÍTULO: StrictDoc [REQUISITO] TÍTULO: Gerenciamento de requisitos DECLARAÇÃO: O StrictDoc deverá permitir o gerenciamento de requisitos. ``` Os seguintes campos de REQUISITO são suportados por padrão: | **Campo** | **Descrição** | | --- | --- | | UID | Identificador único do requisito | | NÍVEL | Definir numeração de nível de seção/requisito | | STATUS | Status da solicitação, por exemplo, Rascunho, Ativa, Excluída | | TAGS | Etiquetas do requisito (palavras alfanuméricas separadas por vírgulas) | | TÍTULO | Título do requisito | | DECLARAÇÃO | A descrição do requisito. O campo pode ser de linha única ou de múltiplas linhas. | | JUSTIFICATIVA | Justificativa do requisito. O campo pode ser de linha única ou de múltiplas linhas. | | COMENTÁRIO | Comentários à justificativa. O campo pode ser de linha única ou de várias linhas. Observação: É possível ter vários campos de comentários. | | RELAÇÕES | Lista de relações de requisitos. | Atualmente, todos os campos de [REQUIREMENT] são opcionais, mas pelo menos o campo STATEMENT ou o campo TITLE devem estar presentes. UG_COMPOSITE_NODE Incoming links from: [Text node from section "6.3.2.1. IS_COMPOSITE"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#5396d4571b4c4204b093a44980a489ed) [Text node from section "21. Portability considerations"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#e15260727be84ce394386a4f95c627ae) 2 #### 6.2.3. Nós compostos MID: a1ad4861e5bc442baf38383b29c901a1 UID: UG_COMPOSITE_NODE MID: ce69fe89236a4bcfa104a640def4b64a DECLARAÇÃO: Um nó composto é semelhante a um nó folha comum, mas também pode aninhar outros nós. Este elemento pode ser útil em documentos de especificação de nível inferior, onde uma determinada seção deve descrever uma única funcionalidade e a descrição requer um ou mais níveis de aninhamento. Nesses casos, pode ser natural usar um nó composto que esteja fortemente conectado a vários subnós relacionados. O elemento [SECTION](SECTION) é um nó composto reservado na gramática padrão do StrictDoc, usado para representar seções ou capítulos aninhados de um documento. Os usuários também podem definir nós compostos personalizados, registrando-os na gramática do documento da seguinte forma: ``` [GRAMÁTICA] ELEMENTOS: - TAG: REQUISITO_COMPOSTO PROPRIEDADES: IS_COMPOSITE: Verdadeiro CAMPOS: - TÍTULO: MID TIPO: String OBRIGATÓRIO: Falso - TÍTULO: UID TIPO: String OBRIGATÓRIO: Falso - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro [COMPOSITE_REQUIREMENT](COMPOSITE_REQUIREMENT) DECLARAÇÃO: Declaração [REQUISITO] DECLARAÇÃO: Subdeclaração nº 1 [REQUISITO] DECLARAÇÃO: Subdeclaração nº 2 [REQUISITO] DECLARAÇÃO: Subdeclaração nº 3 [/COMPOSITE_REQUIREMENT](/COMPOSITE_REQUIREMENT) ``` Observação Requisitos compostos não devem ser usados ​​em todos os documentos. Na maioria dos casos, uma combinação simples de elementos [SECTION](SECTION) e [REQUIREMENT](REQUIREMENT) aninhados é suficiente. Veja também [🔗 21. Considerações sobre portabilidade](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#UG_PORTABILITY_CONSIDERATIONS). SEÇÃO_DE_ELEMENTO ##### 6.2.3.1. SEÇÃO MID: c8c15acf52a24c99922bdae6711f5120 UID: SEÇÃO_DE_ELEMENTO MID: 14e5fea31b1c41bf8c743f18e51053e0 DECLARAÇÃO: Aviso A partir do segundo trimestre de 2025, o StrictDoc passará a usar uma nova sintaxe [SECTION](SECTION) para declarar seções (anteriormente [SECTION]). Se você já é usuário, siga o guia de migração [🔗 26.2. Migração de [NODE](NODE) (2025 Q2-Q3)](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-NODE-MIGRATION). O elemento [SECTION](SECTION) pode ser usado para criar capítulos de documentos e agrupar requisitos em grupos lógicos. É equivalente ao uso de #, ##, ###, etc., em Markdown e ====, ----, ~~~~ em RST ``` [DOCUMENTO] TÍTULO: StrictDoc [SEÇÃO](SEÇÃO) TÍTULO: Requisitos de alto nível [REQUISITO] UID: ALTA-001 DECLARAÇÃO: ... [/SECTION](/SECTION) [SEÇÃO](SEÇÃO) TÍTULO: Requisitos de implementação [REQUISITO] UID: IMPL-001 DECLARAÇÃO: ... [/SECTION](/SECTION) ``` ###### 6.2.3.1.1. Seções aninhadas MID: 9a571c9363ee4dc4a3cdc56abd2c57a7 MID: fa700a9b975f493ba7ec2fd0a7b44bbe DECLARAÇÃO: As seções podem ser aninhadas umas dentro das outras. ``` [DOCUMENTO] TÍTULO: StrictDoc [SEÇÃO](SEÇÃO) TÍTULO: Capítulo [SEÇÃO](SEÇÃO) TÍTULO: Subcapítulo [REQUISITO] DECLARAÇÃO: ... [/SECTION](/SECTION) [/SECTION](/SECTION) ``` O StrictDoc cria números de seção automaticamente. No exemplo acima, as seções terão seus títulos numerados da seguinte forma: 1 Capítulo e 1.1 Subcapítulo. ###### 6.2.3.1.2. Definição gramatical da seção MID: 0f52cfb294af480e806f0434d0a07757 MID: 7f2967ea1a41426ba15c0bdde2664920 DECLARAÇÃO: O elemento [SECTION](SECTION) é registrado por padrão na gramática do StrictDoc, mas os usuários podem substituir essa declaração definindo-o manualmente na especificação da gramática. Veja [🔗 6.3. Gramática do documento](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-DOCUMENT-GRAMMAR). A gramática padrão [SECTION](SECTION) é equivalente à seguinte definição manual: ``` [GRAMÁTICA] ELEMENTOS: - TAG: SEÇÃO PROPRIEDADES: IS_COMPOSITE: Verdadeiro PREFIXO: Nenhum VIEW_STYLE: Narrativa CAMPOS: - TÍTULO: MID TIPO: String OBRIGATÓRIO: Falso - TÍTULO: UID TIPO: String OBRIGATÓRIO: Falso - TÍTULO: NÍVEL TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: PREFIXO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro ``` O usuário pode adicionar qualquer campo personalizado à declaração gramatical. No entanto, o conjunto padrão de campos geralmente abrange a maioria dos casos de uso. #### 6.2.4. Campos reservados MID: 324938c23b864864b4e8ff6a67b589a5 MID: 4d69fa95bd974d859973dbb34679a7c4 DECLARAÇÃO: Embora seja possível declarar uma gramática com campos totalmente personalizados, existe um conjunto fixo de campos reservados que o StrictDoc utiliza para a apresentação do sumário e da estrutura do documento: | **Campo reservado** | **Descrição** | | --- | --- | | MID | Identificador de máquina do requisito | | UID | UID do requisito | | NÍVEL | Controla se um nó recebe um número automático no TOC ou não. Veja [🔗 6.2.4.3. NÍVEL](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#UG_NODE_WITHOUT_A_LEVEL). | | STATUS | Atualmente, só tem efeito na tela de Estatísticas do Projeto, que mostra as estatísticas de detalhamento do Status dos Requisitos. | | TÍTULO | Título do requisito. O StrictDoc depende deste campo para criar a estrutura do documento e o sumário. | | DECLARAÇÃO | Declaração de requisito. O StrictDoc apresenta este campo como um longo bloco de texto. | | COMENTÁRIO | Um ou mais comentários sobre um requisito. | | JUSTIFICATIVA | A justificativa para uma exigência. Apresentada visualmente da mesma forma que um comentário. | | RELAÇÕES (anteriormente REFS) | O StrictDoc depende deste campo para vincular requisitos e construir informações de rastreabilidade. Este campo deve ser declarado após todos os outros campos de um nó. Nota: O campo REFS está obsoleto e foi substituído por RELATIONS. | SECTION-UG-Machine-identifiers-MID Incoming links from: [Text node from section "6.2.1.1.1. ENABLE_MID"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#196b9e9d857548bebecc698903a593de) [Text node from section "12.3. ReqIF options"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#57dd1fb10ba64e2f8e0b75baf772b634) [Text node from section "23.5. Diff/changelog screen"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#131a7392a33f4225a62539dd173a920b) [Text node from section "82. 0.0.48 (2024-01-24)"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_04_release_notes.sdoc.html#6cff333594d6430886053b59b265e806) 4 ##### 6.2.4.1. MID – Identificador da máquina MID: 79b128720cd74a548d291e223b61c4bc UID: SECTION-UG-Machine-identifiers-MID MID: 7fe2832d60014259a8d67a09f1db102a DECLARAÇÃO: O StrictDoc suporta a geração automática de identificadores de máquina (MIDs). Este recurso opcional pode ser ativado individualmente para cada documento através da opção de configuração ENABLE_MID no nível do documento . Se os MIDs estiverem ativados, o documento também deve fornecer uma gramática explícita para seus nós (consulte [🔗 6.3. Gramática do documento](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-DOCUMENT-GRAMMAR)), pois a gramática padrão não inclui o identificador MID para seus elementos TEXT e REQUIREMENT padrão. Todos os elementos da gramática devem incluir o campo MID. ``` [DOCUMENTO] TÍTULO: Olá, mundo! OPÇÕES: ENABLE_MID: Verdadeiro [GRAMÁTICA] ELEMENTOS: - TAG: TEXTO CAMPOS: - TÍTULO: MID TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro - TAG: REQUISITO CAMPOS: - TÍTULO: MID TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: UID TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro ``` Quando a opção ENABLE_MID está ativada, o StrictDoc gera automaticamente campos MID sempre que o documento é gravado de volta no sistema de arquivos. Com o servidor web, os MIDs são gerados automaticamente quando um documento, seção ou requisito é salvo. Com a interface de linha de comando, a geração do MID pode ser iniciada com um comando de exportação. Executando Exportação strictdoc --formatos sdoc Em um documento com ENABLE_MID: True, todos os nós terão MIDs gerados automaticamente. Observação O StrictDoc oferece a opção ENABLE_MID para cada documento individualmente, pois isso permite a integração de documentos com MID habilitado juntamente com documentos de terceiros, nos casos em que o recurso MID pode não ser necessário ou possível. **Documentos Markdown** Para documentos Markdown, o comportamento ENABLE_MID é ativado automaticamente — nenhuma opção em nível de documento é necessária. Em vez disso, a presença de um campo MID em um elemento gramatical personalizado é o sinal de ativação. Quando um arquivo de gramática .gra.md declara um campo MID para um tipo de elemento, o gravador Markdown insere automaticamente um identificador de máquina para cada nó desse tipo que ainda não o possua. Na próxima leitura, o valor persistido é tratado como permanente. Exemplo de gramática com MID declarado: ``` # Gramática Markdown StrictDoc ## Elemento: REQUISITO ### Campo: MID **Tipo**: String **Obrigatório**: Falso ### Campo: UID **Tipo**: String **Obrigatório**: Falso ### Campo: DECLARAÇÃO **Tipo**: String **Obrigatório**: Falso ``` Com esta gramática anexada (**Gramática**: requirements.gra.md), qualquer nó REQUIREMENT que ainda não possua um campo **MID** receberá um na primeira gravação de retorno. ###### 6.2.4.1.1. Identificadores únicos versus identificadores de máquina (MID versus UID) MID: 4afebe421fe341b8b609b1c24f47b708 MID: a5a3d62d90f646aa8fac43795aa8fcbb DECLARAÇÃO: Os identificadores de máquina (MIDs) diferem dos identificadores únicos (UIDs) e não os substituem. Um requisito, seção ou nó de documento pode ter campos MID e UID definidos. Por exemplo: ``` [REQUISITO] MID: 06ab121d3c0f4d8c94652323b8f735c6 UID: SDOC-SSS-70 STATUS: Ativo TÍTULO: Mover nós entre documentos DECLARAÇÃO: >>> A Ferramenta de Requisitos deverá permitir a movimentação de nós (seções, requisitos) entre documentos. <<< ``` Vantagens da utilização de identificadores de máquina: 1. Os identificadores de máquina fornecem um meio robusto de identificar documentos, seções, requisitos ou nós personalizados. Um MID pode identificar exclusivamente um determinado nó, independentemente de outros campos como UID ou TITLE. 2. Os MIDs aumentam a portabilidade dos dados de requisitos. Mesmo quando as convenções de nomenclatura do UID mudam ou os nós são realocados, o MID continua a identificar exclusivamente o nó original. 3. A identificação única de nós por meio de MIDs permite o rastreamento preciso de alterações usando a funcionalidade Diff/Changelog do StrictDoc. Isso permite que o algoritmo corresponda com precisão a requisitos, seções ou nós de documentos, mesmo que sejam movidos, renomeados ou sofram alterações de metadados. Para projetos de maior porte, especialmente aqueles com ciclos de manutenção prolongados, recomendamos fortemente a ativação dos identificadores de máquina logo no início do ciclo de vida do projeto. Essa abordagem proativa garante um rastreamento e gerenciamento robustos da documentação durante toda a duração do projeto. ##### 6.2.4.2. UID MID: 6a7c6a10b0fc4db7a5b32abedc3bb31c MID: 2c3b050a2cd0444fb8948bb6adcb7085 DECLARAÇÃO: Identificador único do requisito. O StrictDoc não impõe nenhuma limitação ao formato de um UID. Exemplos de convenções típicas para nomear UIDs: - REQ-001, SCA-001 (escalabilidade), PERF-001 (desempenho), etc - cES1008, cTBL6000.1 (exemplo dos requisitos cFS da NASA) - Requisitos sem número, por exemplo. SDOC-HIGH-DATA-MODEL (StrictDoc) - SAVOIR.OBC.PM.80 (diretrizes SAVOIR) ``` [DOCUMENTO] TÍTULO: StrictDoc [REQUISITO] UID: SDOC-HIGH-DATA-MODEL DECLARAÇÃO: StrictDoc deverá ser baseado em um modelo de dados. ``` Observação Alguns documentos não utilizam identificadores únicos, o que impossibilita rastrear seus requisitos entre si. No framework do StrictDoc, assume-se que um bom documento de requisitos possui todos os seus requisitos identificáveis ​​de forma única; contudo, o campo UID é opcional para acomodar documentos sem conexões entre os requisitos. UG_NODE_WITHOUT_A_LEVEL Incoming links from: [Text node from section "6.2.1.1.3. AUTO_LEVELS"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#915b35a9193348108e60968f9b60c1d0) [Text node from section "6.2.4. Reserved fields"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#4d69fa95bd974d859973dbb34679a7c4) [Text node from section "21. Portability considerations"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#e15260727be84ce394386a4f95c627ae) 3 ##### 6.2.4.3. NÍVEL MID: f01eced244e842e28c0729d8458ac935 UID: UG_NODE_WITHOUT_A_LEVEL MID: 094425a33e8941d9a0016b4ed714c664 DECLARAÇÃO: Uma seção não pode ter nenhum nível associado a ela. Para habilitar esse comportamento, o campo NÍVEL deve ser definido como Nenhum. ``` [DOCUMENTO] TÍTULO: Olá mundo doc [SEÇÃO](SEÇÃO) TÍTULO: Seção 1 [/SECTION](/SECTION) [SEÇÃO](SEÇÃO) NÍVEL: Nenhum TÍTULO: Seção fora da banda [/SECTION](/SECTION) [SEÇÃO](SEÇÃO) TÍTULO: Seção 2 [/SECTION](/SECTION) ``` A seção sem nível será ignorada pelo sistema de numeração automática dos níveis de seção do StrictDoc (1, 1.1, 1.2, 2, ...). O comportamento da opção LEVEL: None é recursivo. Se uma seção pai tiver seu LEVEL definido como None, os níveis de todas as suas subseções e requisitos serão definidos automaticamente como LEVEL: None pelo StrictDoc. ##### 6.2.4.4. STATUS MID: 05c39a0bc4d9482ca4199c84b1981948 ##### 6.2.4.5. TAGS MID: 448aa949724e4361a5b2f317c40c7492 MID: d7c2d72f849b413cb312d44813d25d5a DECLARAÇÃO: Permite adicionar etiquetas a um [REQUISITO]. As etiquetas são uma lista de palavras individuais separadas por vírgulas. Apenas etiquetas alfanuméricas (az, AZ, 0-9 e sublinhado) são suportadas. ##### 6.2.4.6. TÍTULO MID: 62480ac9dbdf4e4fb5c533abefa19997 MID: f5f9008f417e40aa8acd9da18ccd89d1 DECLARAÇÃO: O título do requisito. Todo requisito deve ter seu campo TÍTULO especificado. Observação Muitos documentos do mundo real possuem requisitos com declarações e títulos, mas alguns documentos usam apenas declarações sem título, caso em que seu UID se torna seu TÍTULO e vice-versa. Exemplo: ``` [DOCUMENTO] TÍTULO: StrictDoc [REQUISITO] UID: REQ-001 DECLARAÇÃO: O StrictDoc deverá permitir o gerenciamento de requisitos. ``` ##### 6.2.4.7. DECLARAÇÃO MID: fb3b2d0bbf4c43abaa09b29b106346d4 MID: cea069906c2e4329bea0d97744984ba8 DECLARAÇÃO: A declaração do requisito. O campo pode ser de linha única ou de múltiplas linhas. Todo requisito deve ter seu campo DECLARAÇÃO especificado. ##### 6.2.4.8. JUSTIFICATIVA MID: bf35d37584b34aabb5bf3b2e144beecb MID: 7e63bdbce418401da8eb5aa607fd8fc2 DECLARAÇÃO: Um requisito deve ter um campo JUSTIFICATIVA que explique/justifique a razão da sua existência. Assim como os comentários, o campo de justificativa pode ter uma ou várias linhas. ``` [DOCUMENTO] TÍTULO: StrictDoc [REQUISITO] UID: REQ-001 DECLARAÇÃO: O StrictDoc deverá permitir o gerenciamento de requisitos. COMENTÁRIO: Esclareça o significado ou forneça informações adicionais aqui. JUSTIFICATIVA: A presença do REQ-001 é justificada. ``` ##### 6.2.4.9. COMENTÁRIO MID: 165b33aa61474a1db0ca0bd1f1279ba4 MID: 3928acde165b4505943154199ecd739a DECLARAÇÃO: Um requisito pode ter um ou mais comentários explicando-o. Os comentários podem ser de uma única linha ou de várias linhas. ``` [DOCUMENTO] TÍTULO: StrictDoc [REQUISITO] UID: REQ-001 DECLARAÇÃO: O StrictDoc deverá permitir o gerenciamento de requisitos. COMENTÁRIO: Esclareça o significado ou forneça informações adicionais aqui. COMENTÁRIO: >>> Este é um comentário de várias linhas. O conteúdo é dividido por \n\n. Cada linha é exibida como um parágrafo separado. <<< ``` SDOC_UG_REQUIREMENT_RELATIONS ##### 6.2.4.10. RELAÇÕES MID: f10fd08172054423be7c00fcd16e61e9 UID: SDOC_UG_REQUIREMENT_RELATIONS MID: c0c9c15d57e742ed80f12b8895f01de0 DECLARAÇÃO: O campo RELATIONS é usado para conectar os requisitos entre si: ``` [DOCUMENTO] TÍTULO: StrictDoc [REQUISITO] UID: REQ-001 DECLARAÇÃO: O StrictDoc deverá permitir o gerenciamento de requisitos. [REQUISITO] UID: REQ-002 TÍTULO: Título do Requisito nº 2 DECLARAÇÃO: Declaração de requisito nº 2 RELAÇÕES: - TIPO: Pai VALOR: REQ-001 - TIPO: Arquivo VALOR: /caminho/completo/arquivo.py ``` Os tipos de relação suportados são: Pai, Filho e Arquivo. Para serem usadas em um requisito, as relações devem primeiro ser registradas na gramática do documento. A gramática padrão define as relações Pai e Arquivo. Consulte [🔗 6.3.3. Relações](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_GRAMMAR_RELATIONS) para obter mais detalhes. O campo RELATIONS deve ser o último campo de um requisito. Para relações TYPE: Parent e TYPE: Child , o atributo VALUE contém o UID do requisito pai/filho . Um requisito pode referenciar múltiplos requisitos pai ou filho adicionando múltiplos TYPE./Itens de VALOR. Definindo referências circulares, por exemplo. Req-A ⇒ Req-B ⇒ Reg-C ⇒ Req-A resulta em erros de validação e deve ser evitado. O atributo TYPE: File - VALUE contém um nome de arquivo que referencia a implementação (de partes) deste requisito. Um requisito pode adicionar múltiplos requisitos de referência a arquivos adicionando múltiplos itens TYPE: File - VALUE . Observação Na maioria dos projetos de requisitos, somente as relações Pai devem ser usadas, possivelmente com funções. A relação Filho deve ser usada apenas em casos específicos. Consulte [🔗 6.3.3.2. Relações Pai vs. Filho](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_GRAMMAR_RELATIONS_PARENT_VS_CHILD) para obter mais detalhes. Observação Em um futuro próximo, está previsto adicionar informações sobre referências externas (por exemplo, documentos de políticas da empresa, especificações técnicas, requisitos regulamentares, etc.). Aviso Por definição, o StrictDoc só exibirá links pai ou filho se ambos os requisitos conectados por uma referência tiverem um UID definido. ###### 6.2.4.10.1. Funções de relacionamento MID: c357b57be45a4871a6dfb877483de702 MID: a54f41576b2d40df92041862bef13600 DECLARAÇÃO: Uma relação de requisito pode ser especializada com uma função. A função deve ser registrada na gramática do documento, veja [🔗 6.3.3. Relações](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_GRAMMAR_RELATIONS). ``` [DOCUMENTO] TÍTULO: Exemplo [GRAMÁTICA] ELEMENTOS: - TAG: REQUISITO CAMPOS: - TÍTULO: UID TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro RELAÇÕES: - TIPO: Pai FUNÇÃO: Refina [REQUISITO] UID: REQ-2 TÍTULO: Título do requisito DECLARAÇÃO: >>> Declaração de requisito. <<< RELAÇÕES: - TIPO: Pai VALOR: REQ-1 FUNÇÃO: Refina ``` Neste exemplo, REQ-1 é o pai de REQ-2 e REQ-2 refina REQ-1. O nome inverso de uma função, se necessário, é configurado na gramática com REVERSE_ROLE. Ele não é repetido em relações de requisitos individuais. Consulte [🔗 6.3.3.1. Funções de relação](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Relation-roles) para a sintaxe da gramática. SEÇÃO-UG-Campos de linha única vs. multilinhas Incoming links from: [Text node from section "6.3. Document grammar"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#4c2244d6affb4653844f730e1de88266) [Text node from section "6.4.1. Links"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#8b07c82f462348a58c3ab81be4db753d) 2 #### 6.2.5. Campos de linha única versus campos de várias linhas MID: b25de974c19746be8eff551919e6d6e1 UID: SEÇÃO-UG-Campos de linha única vs. multilinhas MID: affdbd758a2b44c2af9f3d61fe4414c2 DECLARAÇÃO: Para cada campo de nó, o StrictDoc suporta campos de linha única e de múltiplas linhas. Exemplo: ``` [NÓ] TÍTULO: Campo de linha única DECLARAÇÃO: >>> Campo multilinha. <<< ``` A seguir, um resumo da convenção atual do StrictDoc para o uso de campos de linha única versus campos de múltiplas linhas: No caso de uso padrão e mais comum, os campos de linha única são usados ​​para metadados como MID, UID, TITLE, TAGS, etc. Os campos de múltiplas linhas são usados ​​para o conteúdo real do documento ou requisito, como STATEMENT, RATIONALE, COMMENT e campos semelhantes. Os campos de linha única são analisados ​​como texto simples, não como RST. Para renderizar RST ou para ter [LINK: ...] reconhecido como HTML, o campo deve ser multilinha. Por convenção, cada nó contém um campo primário de múltiplas linhas: STATEMENT, CONTENT ou DESCRIPTION. Todos os campos anteriores ao campo primário de múltiplas linhas devem ser campos de linha única que armazenam metadados, e todos os campos posteriores ao campo primário de múltiplas linhas devem normalmente conter conteúdo de múltiplas linhas. Uma alternativa a esta regra se aplica quando um nó não possui um campo de conteúdo, caso em que o campo TITLE serve como limite entre campos de linha única e campos de múltiplas linhas. Se um nó não possuir nem um campo de conteúdo nem um campo TITLE, todos os campos serão tratados como de múltiplas linhas. Há uma discussão em andamento no GitHub sobre a formalização da convenção de linha única e multilinha no formato SDoc: [https://github.com/strictdoc-project/strictdoc/discussions/2221](https://github.com/strictdoc-project/strictdoc/discussions/2221). Comentários dos usuários são bem-vindos. UG_DOCUMENTOS_COMPOSÍVEIS Incoming links from: [Text node from section "8.4. JSON"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#4d956edcd00846a98f59778dd7de9257) [Text node from section "21. Portability considerations"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#e15260727be84ce394386a4f95c627ae) [6.1.1. Composable documents](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-6) 3 #### 6.2.6. DOCUMENTO_DE_ARQUIVO – Compondo documentos a partir de outros documentos MID: 57df0956302f4c728f6b35606320b660 UID: UG_DOCUMENTOS_COMPOSÍVEIS MID: 6ed881a7cb8949cab3d1a1836846b716 DECLARAÇÃO: Observação Os documentos componíveis são um recurso inicial, com apenas 50% da implementação concluída. Consulte [a Epic: UI: Documentos componíveis](https://github.com/strictdoc-project/strictdoc/issues/1698) para obter uma visão geral dos aspectos que ainda faltam. Os arquivos .sdoc do StrictDoc podem ser construídos desde a inclusão de outros documentos, onde um documento pode ser incluído, até no máximo um documento que o inclua. O elemento [DOCUMENT_FROM_FILE] pode ser usado em qualquer lugar onde elementos do corpo do documento possam ser usados ​​(por exemplo, [SECTION], [REQUIREMENT], [TEXT] etc.) e será avaliado inserindo seu conteúdo do arquivo referenciado por sua propriedade FILE: no documento pai. Os arquivos incluídos devem ser documentos SDoc válidos e ter a extensão .sdoc padrão. Aqui está um exemplo de um par de arquivos semelhante aos exemplos acima. Primeiro, o arquivo .sdoc tem um [DOCUMENT_FROM_FILE] que faz referência ao segundo arquivo. ``` [DOCUMENTO] TÍTULO: StrictDoc [DOCUMENT_FROM_FILE] ARQUIVO: include.sdoc [TEXTO] DECLARAÇÃO: >>> Este texto encontra-se no documento principal. <<< ``` Em seguida, o arquivo referenciado, include.sdoc: ``` [DOCUMENTO] TÍTULO: Seção ABC [TEXTO] DECLARAÇÃO: >>> Este texto encontra-se no documento em anexo. <<< ``` Que, após a inclusão, resultará no seguinte documento: ``` [DOCUMENTO] TÍTULO: StrictDoc [SEÇÃO](SEÇÃO) TÍTULO: Seção ABC [TEXTO] DECLARAÇÃO: >>> Este texto encontra-se no documento em anexo. <<< [TEXTO] DECLARAÇÃO: >>> Este texto encontra-se no documento principal. <<< ``` Observação O recurso Documentos Componíveis pertence à lista de recursos que podem ser menos portáteis quando se trata de integração com outras ferramentas. Veja [🔗 21. Considerações sobre portabilidade](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#UG_PORTABILITY_CONSIDERATIONS). MID: 952dd638d61c45ab950f271d53e56b2f DECLARAÇÃO: O modelo e a sintaxe do SDoc fornecem um conjunto de elementos padrão, juntamente com a opção para os usuários criarem nós personalizados. Os nós folha padrão são [TEXT] e [REQUIREMENT], enquanto o nó composto padrão é [SECTION](SECTION). 

Esses nós padrão são descritos abaixo. Para criar um nó personalizado, os usuários devem declará-lo em uma gramática de documento. As instruções para criar gramáticas são fornecidas em [🔗 6.3. Gramática de documento](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-DOCUMENT-GRAMMAR).

SEÇÃO-UG-GRAMÁTICA-DOCUMENTO 
Incoming links from: [Text node from section "1. Introduction"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#27023bf63c414fd998437961c77a0e2e) [Text node from section "6.1. Document structure"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#5419c0c9bfcc4922ac5aa79ddb333188) [Text node from section "6.2.2.1. TEXT"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#4474709783b74b1ca31fa754c712344e) [Text node from section "6.2.2.2. REQUIREMENT"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#f221cd0c72f846b385ec2f0a9ddd15d5) [Text node from section "6.2.3.1.2. Section grammar definition"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#7f2967ea1a41426ba15c0bdde2664920) [Text node from section "6.2.4.1. MID – Machine identifier"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#7fe2832d60014259a8d67a09f1db102a) [Text node from section "6.2. Document elements"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#952dd638d61c45ab950f271d53e56b2f) [5.1.1. Custom document grammars](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-5) 8

### 6.3. Gramática do documento

MID: 0d29071c7f924ecdb11fc32da4ecc5e
UID: SEÇÃO-UG-GRAMÁTICA-DOCUMENTO
MID: 4c2244d6affb4653844f730e1de88266
DECLARAÇÃO: Observação Diferentes setores industriais possuem seus próprios tipos de documentos de requisitos com metadados especializados.

Exemplos: ASIL na indústria automotiva ou o campo HERITAGE em alguns documentos de requisitos da NASA. Para projetos maiores que um pequeno, é melhor definir uma gramática de documento logo no início. A gramática de documento implícita padrão funciona para testes rápidos, mas projetos reais geralmente precisam de campos extras ou tipos de nós personalizados. Começar com sua própria gramática economiza tempo mais tarde. As instruções para definir uma gramática de documento seguem abaixo. O StrictDoc permite a declaração de gramáticas de documentos com campos personalizados específicos para um determinado documento. Primeiramente, esses campos precisam ser registrados no nível do documento usando o campo [GRAMMAR]. O exemplo a seguir define uma gramática com três elementos: SECTION, TEXT e REQUIREMENT, onde o elemento REQUIREMENT inclui vários campos personalizados, como o campo VERIFICATION . ``` [DOCUMENTO] TÍTULO: Como declarar a gramática de um documento [GRAMÁTICA] ELEMENTOS: - TAG: SEÇÃO PROPRIEDADES: IS_COMPOSITE: Verdadeiro PREFIXO: Nenhum VIEW_STYLE: Narrativa CAMPOS: - TÍTULO: MID TIPO: String OBRIGATÓRIO: Falso - TÍTULO: UID TIPO: String OBRIGATÓRIO: Falso - TÍTULO: NÍVEL TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: PREFIXO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro - TAG: TEXTO CAMPOS: - TÍTULO: UID TIPO: String OBRIGATÓRIO: Falso - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro - TAG: REQUISITO CAMPOS: - TÍTULO: UID TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: VERIFICAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: COMENTÁRIO TIPO: String OBRIGATÓRIO: Verdadeiro ``` Esta declaração configura o analisador para reconhecer os campos declarados conforme definidos pelo usuário. Declarar um campo específico como REQUIRED: True torna esse campo obrigatório para todos os requisitos do documento. Quando os campos são registrados no nível do documento, torna-se possível declará-los como campos especiais [REQUIREMENT] : ``` [REQUISITO] UID: ABC-123 VERIFICAÇÃO: Teste DECLARAÇÃO: O sistema A deverá fazer B. COMENTÁRIO: Comentário de teste. ``` Cada elemento gramatical deve ter exatamente um campo de conteúdo denominado STATEMENT, DESCRIPTION ou CONTENT. O campo de conteúdo desempenha um papel fundamental na interface de usuário HTML, bem como em outros formatos de exportação. Todos os campos anteriores ao campo de conteúdo são considerados metadados. Os campos de metadados são considerados de linha única. O campo de conteúdo e todos os campos subsequentes aceitam strings de linha única e de múltiplas linhas. Consulte [🔗 6.2.5. Campos de linha única vs. de múltiplas linhas](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Single-vs-multiline-fields) para obter mais detalhes. Observação A ordem dos campos em cada nó do documento deve corresponder à ordem de sua declaração na gramática. #### 6.3.1. Tipos de campo suportados MID: 269600f411374fce975c3d7110ae74b6 MID: a437c871dc3d46dba80460d5c8c22cf6 DECLARAÇÃO: Os tipos de campo suportados são: | **Tipo de campo** | **Descrição** | | --- | --- | | String | String simples | | Escolha Única | Comportamento semelhante a um Enum, apenas uma opção é possível. Deve ser de linha única e, portanto, precisa ser definido antes do campo de conteúdo. | | Múltipla Escolha | Palavras separadas por vírgulas com opções fixas. Deve estar em uma única linha e, portanto, precisa ser definida antes do campo de conteúdo. | | Tag | Lista de etiquetas/palavras-chave separadas por vírgulas. Somente etiquetas alfanuméricas (az, AZ, 0-9 e sublinhado) são suportadas. | Observação O **tipo de campo** também influencia a forma como o campo é apresentado na interface do editor web. Um campo SingleChoice habilita uma função de preenchimento automático, o que é útil em casos onde os mesmos valores são inseridos repetidamente (como responsáveis ​​pelos requisitos, tipos de casos de teste ou campos de status). Exemplo: ``` [DOCUMENTO] TÍTULO: Como declarar uma gramática com diferentes tipos de campo [GRAMÁTICA] ELEMENTOS: - TAG: TEXTO CAMPOS: - TÍTULO: UID TIPO: String OBRIGATÓRIO: Falso - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro - TAG: REQUISITO CAMPOS: - TÍTULO: UID TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: ASIL TIPO: Escolha única (A, B, C, D) OBRIGATÓRIO: Verdadeiro - TÍTULO: VERIFICAÇÃO TIPO: Questões de múltipla escolha (Revisão, Análise, Inspeção, Teste) OBRIGATÓRIO: Verdadeiro - TÍTULO: UNIDADE TIPO: Tag OBRIGATÓRIO: Verdadeiro - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: COMENTÁRIO TIPO: String OBRIGATÓRIO: Verdadeiro OBRIGATÓRIO: Verdadeiro RELAÇÕES: - Tipo: Pai - Digite: Arquivo [TEXTO] DECLARAÇÃO: >>> Este documento é um exemplo de uma gramática personalizada SDoc simples. <<< [REQUISITO] UID: ABC-123 ASIL: A VERIFICAÇÃO: Revisão, Teste UNIDADE: OBC, RTU TÍTULO: Função B DECLARAÇÃO: O sistema A deverá fazer B. COMENTÁRIO: Comentário de teste. RELAÇÕES: - TIPO: Pai VALOR: REQ-001 - TIPO: Arquivo VALOR: /caminho/completo/arquivo.py ``` #### 6.3.2. Propriedades dos elementos gramaticais MID: 3b9af7a4f6444664aa9e76343b477236 ##### 6.3.2.1. IS_COMPOSITE MID: e1e5bda619f549188d8d7ae158aeaa44 MID: 5396d4571b4c4204b093a44980a489ed DECLARAÇÃO: A propriedade IS_COMPOSITE controla se um nó de documento será tratado como um nó folha, por exemplo, [NODE], ou um nó composto, por exemplo, [NODE](NODE). ``` [GRAMÁTICA] ELEMENTOS: - TAG: NÓ PROPRIEDADES: IS_COMPOSITE: Falso CAMPOS: - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro - TAG: NÓ_COMPOSITE PROPRIEDADES: IS_COMPOSITE: Verdadeiro CAMPOS: - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro [NÓ] TÍTULO: Nó folha [COMPOSITE_NODE](COMPOSITE_NODE) TÍTULO: Nó composto [/COMPOSITE_NODE](/COMPOSITE_NODE) ``` Observação Consulte [🔗 6.2.2. Nós folha](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Leaf-nodes) e [🔗 6.2.3. Nós compostos](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#UG_COMPOSITE_NODE) para uma descrição geral de nós folha versus nós compostos. ##### 6.3.2.2. PREFIXO MID: f2c8342dd6f5432c95ef6f80cf5e87ba MID: 19d4dcbf0cd24f84996bcddb778e348c DECLARAÇÃO: A propriedade PREFIX declarada para um elemento gramatical determina o prefixo que será adicionado automaticamente a um UID ao criar um novo requisito por meio da interface web do StrictDoc ou do comando manage auto-uuid. ``` [GRAMÁTICA] ELEMENTOS: - TAG: REQUISITO PROPRIEDADES: PREFIXO: REQ- CAMPOS: - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro ``` Consulte [🔗 9.1. Atribuição automática de UID de requisitos](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Automatic-assignment-of-requirements-UID). SECTION-UG-VIEW_STYLE-2 Incoming link from: [Text node from section "6.2.1.1.4. VIEW_STYLE"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#538a721c42824ad6b94a2f54780887ea) 1 ##### 6.3.2.3. VIEW_STYLE MID: 61df1b83c27e43909ad5640cf0d78962 UID: SECTION-UG-VIEW_STYLE-2 MID: 4678706b4c864f459d1b478cd703fcc1 DECLARAÇÃO: A propriedade VIEW_STYLE controla qual modelo deve ser usado para renderizar um determinado nó. ``` [GRAMÁTICA] ELEMENTOS: - TAG: REQUISITO PROPRIEDADES: VIEW_STYLE: Narrativa CAMPOS: - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro ``` Se VIEW_STYLE não for especificado no nível do elemento de gramática, o StrictDoc procurará o estilo de visualização na declaração VIEW_STYLE no nível do documento, veja [🔗 6.2.1.1.4. VIEW_STYLE](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-VIEW_STYLE). SDOC_UG_GRAMMAR_RELATIONS Incoming links from: [Text node from section "6.2.4.10. RELATIONS"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#c0c9c15d57e742ed80f12b8895f01de0) [Text node from section "6.2.4.10.1. Relation roles"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#a54f41576b2d40df92041862bef13600) 2 #### 6.3.3. Relações MID: 04828fd96e2e42f3810af276d06859c1 UID: SDOC_UG_GRAMMAR_RELATIONS MID: 012b0350547a48fc9ab3fbd6d9b5d502 DECLARAÇÃO: A configuração gramatical personalizada inclui a seção opcional REACIONAL:, que especifica as relações que um determinado documento suporta. ``` [DOCUMENTO] TÍTULO: Documento de teste [GRAMÁTICA] ELEMENTOS: - TAG: REQUISITO CAMPOS: - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro RELAÇÕES: - TIPO: Pai [REQUISITO] DECLARAÇÃO: >>> Esta é uma declaração. <<< RELAÇÕES: - TIPO: Pai VALOR: ID-001 ``` Os tipos de relação suportados são Pai, Filho e Arquivo. As relações Pai/Filho são válidas entre requisitos, enquanto a relação Arquivo conecta um requisito a um arquivo. As relações gramaticais padrão, quando uma gramática personalizada não é especificada, são Parent e File. SEÇÃO-UG-Funções-de-relacionamento Incoming links from: [Text node from section "6.2.4.10.1. Relation roles"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#a54f41576b2d40df92041862bef13600) [Text node from section "11.4. File relations roles"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#4f477cb2e0ca42aaac814042f795b982) 2 ##### 6.3.3.1. Funções de relacionamento MID: 16ce47f32874421986a5a843c5aeb2bf UID: SEÇÃO-UG-Funções-de-relacionamento MID: 01b8aa59963b42518d98c4e6b5e3259b DECLARAÇÃO: A gramática personalizada do StrictDoc oferece suporte à configuração de funções de relacionamento. As relações Pai e Filho podem ser ainda mais especializadas com funções, como Refina, Implementa, Verifica, etc. ``` [DOCUMENTO] TÍTULO: Documento de teste [GRAMÁTICA] ELEMENTOS: - TAG: REQUISITO CAMPOS: - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro RELAÇÕES: - TIPO: Pai FUNÇÃO: Refina ``` Com essa gramática, o StrictDoc permitirá apenas a criação de requisitos que tenham relações de pai com a função `Refines` especificada. Quaisquer outras relações gerarão erros de validação. Opcionalmente, uma função pode definir um nome de exibição reverso usando REVERSE_ROLE: ``` [DOCUMENTO] TÍTULO: Documento de teste [GRAMÁTICA] ELEMENTOS: - TAG: REQUISITO CAMPOS: - TÍTULO: UID TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro RELAÇÕES: - TIPO: Pai FUNÇÃO: Refina REVERSE_ROLE: Refinado por [REQUISITO] UID: REQ-1 TÍTULO: Requisito pai [REQUISITO] UID: REQ-2 TÍTULO: Requisito filho RELAÇÕES: - TIPO: Pai VALOR: REQ-1 FUNÇÃO: Refina ``` Neste exemplo, REQ-2 tem uma relação de parentesco com REQ-1 com a função: Refina. Quando a relação é exibida a partir de REQ-2 para REQ-1, O StrictDoc mostra Refinamentos. Quando a mesma relação é exibida de REQ-1 voltar para REQ-2, StrictDoc mostra Refinado por. O campo REVERSE_ROLE só é definido na gramática. As relações de requisitos individuais ainda especificam apenas o ROLE canônico . O campo REVERSE_ROLE não pode ser usado sem ROLE. Se REVERSE_ROLE for omitido, o StrictDoc exibirá ROLE em ambas as direções. Observação Veja também [🔗 11.4. Funções de relações de arquivos](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-File-relations-roles). SDOC_UG_GRAMMAR_RELATIONS_PARENT_VS_CHILD Incoming link from: [Text node from section "6.2.4.10. RELATIONS"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#c0c9c15d57e742ed80f12b8895f01de0) 1 ##### 6.3.3.2. Relações entre pais e filhos MID: ed4e4d30b3eb46ca976295aa27ede9e3 UID: SDOC_UG_GRAMMAR_RELATIONS_PARENT_VS_CHILD MID: b119e614781044eab641e20eaec872e5 DECLARAÇÃO: **Resumindo:** se não houver um motivo convincente para usar as relações de filho, evite usá-las. A maioria dos documentos de requisitos técnicos pode ser modelada apenas com um tipo de relação "Pai". Um gráfico de rastreabilidade típico para um projeto de requisitos é geralmente do tipo "filho para pai", onde os requisitos "pai" de nível superior são referidos como "pais" pelos seus requisitos "filhos". Por exemplo, em um documento (principal): ``` [REQUISITO] UID: PAI-1 TÍTULO: Requisito pai DECLARAÇÃO: >>> ... <<< ``` Em algum lugar em outro documento filho: ``` [REQUISITO] UID: FILHO-1 TÍTULO: Requisito filho DECLARAÇÃO: >>> ... <<< RELAÇÕES: - TIPO: Pai VALOR: PARENT-001 ``` Em alguns casos muito específicos, pode ser desejável também usar as relações de filho. Por exemplo, a criação de uma chamada Matriz de Conformidade entre uma norma e um requisito de projeto pode usar a relação de filho para conectar o requisito da norma de nível superior com um requisito técnico de nível de projeto: ``` [DOCUMENTO] TÍTULO: Matriz de Conformidade Padrão X [GRAMÁTICA] ELEMENTOS: - TAG: REQUISITO CAMPOS: - TÍTULO: CONFORMIDADE TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro RELAÇÕES: - TIPO: Pai - TIPO: Filho [REQUISITO] CONFORMIDADE: Em conformidade. TÍTULO: STANDARD-001 DECLARAÇÃO: >>> Esta é uma declaração de conformidade relativa ao requisito STANDARD-001 da Norma X... <<< RELAÇÕES: - TIPO: Pai VALOR: STANDARD-001 - TIPO: Filho VALOR: PROJETO-001 ``` Com essa configuração, o StrictDoc gera o gráfico de rastreabilidade correto que irá conectar os requisitos do PROJETO com os requisitos da NORMA por meio dos requisitos da matriz de conformidade. Outro exemplo pode ser a adaptação dos requisitos de um projeto pronto para uso (OTS) aos requisitos de nível superior do projeto do usuário. Um documento de requisitos intermediário pode ser criado para conectar os requisitos principais do projeto do usuário aos requisitos secundários imutáveis ​​do projeto OTS. Esse documento intermediário pode vincular o requisito do usuário ao requisito principal e o projeto OTS ao requisito secundário. Os dois exemplos acima envolvem uma atividade chamada "adaptação", na qual um documento intermediário (a Matriz de Conformidade) serve como interface entre duas camadas de documentos. A adaptação significa que um usuário pode implementar apenas um subconjunto de um padrão e especificar explicitamente quais requisitos são implementados, quais não são e onde ocorrem desvios do padrão. #### 6.3.4. IMPORT_FROM_FILE – Importando gramática de um arquivo MID: cd7d9c9b0efe443895d1b6eb44a3799b MID: df106206da0e446e87021fbf711fdb65 DECLARAÇÃO: A gramática de um documento pode ser descrita em um arquivo separado com a extensão .sgra e importada para um documento. Esse recurso pode ser útil quando vários documentos precisam compartilhar a mesma gramática. Exemplo: ``` [DOCUMENTO] TÍTULO: Documento 1 [GRAMÁTICA] IMPORTAR_DE_ARQUIVO: grammar.sgra [REQUISITO] TÍTULO: Título do requisito DECLARAÇÃO: >>> Declaração de requisito. <<< ``` Um arquivo de gramática tem a extensão grammar.sgra e contém uma declaração de gramática usual que começa com uma tag [GRAMMAR] . ``` [GRAMÁTICA] ELEMENTOS: - TAG: REQUISITO CAMPOS: - TÍTULO: TÍTULO TIPO: String OBRIGATÓRIO: Verdadeiro - TÍTULO: DECLARAÇÃO TIPO: String OBRIGATÓRIO: Verdadeiro ``` Quando uma [GRAMMAR] é declarada com uma linha IMPORT_FROM_FILE, a gramática do arquivo de gramática torna-se a gramática do documento como se tivesse sido declarada diretamente no documento. Observação A edição das gramáticas definidas nos arquivos .sgra só pode ser feita com um editor de texto; essa funcionalidade ainda não está implementada na interface web editável. ##### 6.3.4.1. Aliases gramaticais MID: 00d5670e058d43b1b293da87e22c3a26 MID: eba1c3f3a9364f1c8785c30c6fa5f3cc DECLARAÇÃO: Para permitir o compartilhamento de uma gramática entre vários documentos, possivelmente localizados em diretórios diferentes, um alias de gramática pode ser usado da seguinte forma: ``` [DOCUMENTO] TÍTULO: Olá mundo [GRAMÁTICA] IMPORTAR_DE_ARQUIVO: @my_grammar ``` O próprio alias gramatical deve ser registrado na configuração do projeto: ``` de strictdoc.core.project_config importar Configuração do Projeto def create_config() -> Configuração do Projeto: config = Configuração do Projeto( título_do_projeto="Documentação StrictDoc", recursos_do_projeto=[ # Intencionalmente nada ], gramáticas={ "@my_grammar": "grammar.sgra", }, ) retornar config ``` O caminho da gramática deve ser especificado em relação ao diretório que contém o arquivo de configuração do projeto. SDOC_UG_LINKS_AND_ANCHORS Incoming links from: [Text node from section "6.4.1. Links"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#8b07c82f462348a58c3ab81be4db753d) [Text node from section "6.4.1. Links"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#8b07c82f462348a58c3ab81be4db753d) [Text node from section "9. 0.31.0 (2026-11-18)"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_04_release_notes.sdoc.html#95aef4d99b47420082ed3e6c589a5cfc) [Text node from section "9. 0.31.0 (2026-11-18)"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_04_release_notes.sdoc.html#95aef4d99b47420082ed3e6c589a5cfc) 4 ### 6.4. Links MID: d4292ad751ca407b8147e7204a934c4e UID: SDOC_UG_LINKS_AND_ANCHORS MID: 6ce1010a003146ec9e3e8d77ee89a082 DECLARAÇÃO: O StrictDoc permite a criação de links embutidos para seções do documento, âncoras, requisitos e elementos gramaticais personalizados. #### 6.4.1. Links MID: ac7ccc30e5bf489cb4929302c8ec21cf MID: 8b07c82f462348a58c3ab81be4db753d DECLARAÇÃO: Elementos que possuem um UID podem ser referenciados a partir de qualquer campo multilinha de um nó usando a tag [LINK: <UID>]. Exemplo: O seguinte link faz referência a uma seção: [🔗 6.4. Links](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_LINKS_AND_ANCHORS). A tag LINK possui um título de link opcional: [LINK: <UID>, <título do link>]. O link exibe o título em vez do título do nó ou âncora vinculado. Um link com título não possui o prefixo 🔗. Consequentemente, o link é lido como parte de uma frase. Um título de link sem aspas não pode conter aspas duplas (") ou caracteres especiais (]. Inclua esses caracteres entre aspas duplas no título do link. [ÂNCORA: ...] O título segue a mesma regra. Exemplo: Esta frase contém um [link com um título personalizado](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_LINKS_AND_ANCHORS). Na interface web, o widget de link insere uma tag LINK em um campo multilinha com marcação RST ou Markdown. O widget exibe uma lista de destinos de link ao lado do cursor: documentos, seções, nós e âncoras com um UID. Para abrir a lista: - Digite [LINK:. - Abra o menu Inserir e selecione **Link**. Para abrir o menu Inserir, digite / em qualquer lugar no campo ou clique no botão + em uma linha vazia. O widget escreve [LINK: no cursor. Digite parte do UID ou do título para filtrar a lista. O filtro pode conter várias palavras. Os resultados do documento atual aparecem primeiro. Selecione um resultado com as teclas de seta e Enter ou Tab, ou com um clique. A tecla Esc fecha a lista e mantém o texto digitado. No menu Inserir, o texto digitado após / Filtra o menu. Selecione um widget com as teclas de seta e Enter ou Tab, ou com um clique. A tecla Esc fecha o menu e mantém o texto digitado. Um widget em linha, como **um Link**, insere sua tag no cursor. Em uma linha vazia, a tag forma seu próprio parágrafo. Um widget de bloco, como **uma Tabela** ou **uma Âncora**, insere seu bloco após o parágrafo que contém o cursor. Observação A adição de uma tag LINK só funciona quando ela é colocada em campos de várias linhas preenchidos com >>>...<<<. Os campos de linha única não suportam a sintaxe RST nem tags como [LINK:...]Veja também: [🔗 6.2.5. Campos de linha única vs. campos de várias linhas](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Single-vs-multiline-fields). #### 6.4.2. Âncoras MID: a1d9bb6b7df84b5eb6bf355542a5288a MID: 294d6a0e96424dc8a93d6502c43e8501 DECLARAÇÃO: A tag [ANCHOR: <id da âncora>, <título opcional da âncora>] cria uma âncora que pode ser referenciada de outras páginas usando [LINK <ID da âncora>]. O título opcional pode ser uma string sem aspas, mas deve estar entre aspas duplas se contiver caracteres especiais. Na interface web, o widget de âncora insere uma tag ANCHOR em um campo multilinha com marcação RST ou Markdown. Abra o menu Inserir e selecione **Âncora**. Insira o UID e, opcionalmente, o título da âncora. O widget verifica o UID enquanto você digita: o UID deve seguir a sintaxe de UID e não deve ser usado no projeto ou por outra âncora no campo. O widget coloca o título entre aspas duplas quando necessário. Exemplo: Este é um link para o Anchor: [🔗 Anchor ABC](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#ANCHOR-EXAMPLE). Observação ANCHOR é uma tag de bloco. Ela deve ser colocada no início de uma linha, seguida por uma quebra de linha. ##### 6.4.2.1. Exemplo de âncora MID: 26b105a45eda470497148a7903ca731b MID: ba71ef8f24b342178b28e87b7609b8d7 DECLARAÇÃO: Esta seção contém uma âncora chamada Âncora ABC. EXEMPLO DE ÂNCORA Incoming link from: [Text node from section "6.4.2. Anchors"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#294d6a0e96424dc8a93d6502c43e8501) 1 ### 6.5. Regras de sintaxe MID: ec9dcd4ad28a4852bc47723e667006df SECTION-UG-Strict-rule-1 #### 6.5.1. Regra estrita nº 1: Uma linha em branco entre todos os nós MID: 926894ac8efc4e99943741691b3d4efe UID: SECTION-UG-Strict-rule-1 MID: 2ebd1f2d3c8746a383d71232756c3bd3 DECLARAÇÃO: A gramática do StrictDoc exige que cada nó, como [REQUIREMENT], [SECTION](SECTION), etc., seja separado dos nós adjacentes por exatamente uma linha em branco. Essa regra é válida para todos os nós. A ausência de uma linha em branco ou a presença de mais de uma linha em branco entre dois nós resultará em um erro de análise sintática do SDoc. SECTION-UG-Strict-rule-2 Incoming link from: [Text node from section "6.2.2.1. TEXT"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#4474709783b74b1ca31fa754c712344e) 1 #### 6.5.2. Regra estrita nº 2: Nenhum conteúdo fora da gramática SDoc é permitido. MID: 1e465597f02842de92852be3a57f84cb UID: SECTION-UG-Strict-rule-2 MID: 686eb01cf7db44c4bd1edd72ccb02ed0 DECLARAÇÃO: A gramática do StrictDoc não permite que nenhum conteúdo seja escrito fora das construções gramaticais do SDoc. Presume-se que o conteúdo crítico será sempre escrito na forma de nós folha e nós compostos, como [REQUIREMENT] e [SECTION](SECTION). O conteúdo não crítico deve ser especificado usando os nós folha [TEXT] . SECTION-UG-Strict-rule-3 #### 6.5.3. Regra estrita nº 3: Proibidas strings vazias MID: c741dd299b044fc9b72510256d48589e UID: SECTION-UG-Strict-rule-3 MID: c01ab5711463497498c91a968179d63c DECLARAÇÃO: A gramática do StrictDoc não permite strings vazias. Essa regra se aplica tanto a strings de linha única quanto a strings de múltiplas linhas, e tanto a campos de seção quanto a campos de requisito. Um campo está ausente ou é uma string não vazia. Os seguintes padrões são todos inválidos para campos de linha única: ``` [SEÇÃO](SEÇÃO) TÍTULO: [SEÇÃO](SEÇÃO) TÍTULO: (qualquer número de espaços após os dois pontos) [REQUISITO] DECLARAÇÃO: [REQUISITO] DECLARAÇÃO: (qualquer número de espaços após os dois pontos) ``` Os seguintes padrões são todos inválidos para campos de várias linhas: ``` [REQUISITO] COMENTÁRIO: >>> <<< [REQUISITO] COMENTÁRIO: >>> (qualquer número de espaços) <<< ``` Se precisar fornecer um espaço reservado para um campo que você sabe que precisa ser preenchido em breve, adicione "TBD" (a ser feito pela nossa equipe) ou "TBC" (a ser confirmado com um cliente ou fornecedor). A tela Estatísticas do Projeto fornece métricas para contabilizar o número de itens TBD (A Determinar) e TBC (A Confirmar) em um documento, auxiliando na avaliação da maturidade do documento. Essa é uma prática comum em setores regulamentados. Consulte [🔗 14. Tela Estatísticas do Projeto](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Project-statistics-screen) para obter mais detalhes. ## 7. Marcação MID: 31eb939aa5684f74b86be93ea7f14f7b MID: a3d675f38a1341548722239e994e55e1 DECLARAÇÃO: A formatação Restructured Text (reST) é a formatação padrão suportada pelo StrictDoc. A formatação reST pode ser escrita dentro de todos os blocos de texto do StrictDoc, como STATEMENT, COMMENT, RATIONALE, etc. Consulte a [documentação da sintaxe rest](https://docutils.sourceforge.io/rst.html) para obter uma referência completa. Observação O StrictDoc suporta um subconjunto Docutils do RST, não um subconjunto Sphinx. Veja [🔗 24.1. Limitações do suporte a RST pelo StrictDoc](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_LIMIT_RST). O suporte para TeX e HTML está planejado. ### 7.1. Imagens MID: 64d48546374e4bfd881733b0174fbebe MID: e87ffdf6195c481cb39bc3d1ec29eca6 DECLARAÇÃO: Para inserir uma imagem em um documento, crie uma pasta chamada _assets ao lado do documento e coloque o arquivo de imagem dentro dela. Este é um exemplo de como as imagens são incluídas usando a sintaxe reST: ``` [TEXTO] DECLARAÇÃO: >>> .. image:: _assets/sandbox1.svg :alt: Demonstração do Sandbox :class: imagem <<< ``` Observação Ao editar um requisito ou bloco de texto na interface web, você pode **arrastar e soltar** arquivos de imagem em um campo de várias linhas ou **colar** uma imagem da área de transferência. O StrictDoc carrega os arquivos para o diretório _assets do documento e insere referências usando a marcação de documento configurada. #### 7.1.1. Caminhos de imagem com caracteres curinga para exportação RST/Sphinx MID: 821447ebb4404103a8214f5d838842ff MID: 1aea9a21a4ea4dd791a749465992058d DECLARAÇÃO: O StrictDoc estende a diretiva de imagem RST com caminhos baseados em curingas para documentos exportados para RST/Sphinx: ``` [TEXTO] DECLARAÇÃO: >>> .. image:: _assets/diagram.* <<< ``` Um caminho curinga permite que o Sphinx selecione o formato de imagem para cada formato de saída. Por exemplo, o Sphinx pode usar diagram.svg para saída em HTML e diagram.png para saída em LaTeX/PDF. Armazene ambos os arquivos no mesmo diretório com o mesmo nome raiz. Substitua a extensão do arquivo na diretiva de imagem por *, como mostrado acima. Em documentos configurados para usar a marcação RST, a interface web cria o caminho curinga quando um upload completa um par de vetor e raster. Se o campo já contiver uma referência direta a um arquivo, o editor substitui esse caminho sem mover a diretiva da imagem. Em documentos configurados para usar marcação HTML ou Markdown, a interface web insere uma referência direta a cada arquivo carregado. Ela não usa caracteres curinga para caminhos de imagem. SEÇÃO-UG-Tabelas ### 7.2. Tabelas MID: 01b73b2f291f4b9bafcae607f87cbe1e UID: SEÇÃO-UG-Tabelas MID: 26737917a6634aea97b3cefaf981522d DECLARAÇÃO: A interface web possui um editor de tabelas para todos os campos de múltiplas linhas com marcação RST ou Markdown. Campos com outras marcações, como HTML ou Texto, não possuem editor de tabelas. O editor de tabelas insere e edita tabelas como texto simples em Markdown: tabelas de grade RST e tabelas com barras verticais (pipe) em Markdown. O texto da tabela no campo permanece editável manualmente. Quando o cursor estiver dentro de uma tabela, um botão ao lado do campo abrirá a tabela no editor. Para inserir uma nova tabela, abra o menu Inserir e selecione **Tabela**. Para abrir o menu Inserir, digite / Em qualquer lugar do campo, ou clique no botão + em uma linha vazia. O editor de tabelas reconhece as seguintes tabelas: - RST: tabelas em formato de grade sem células mescladas. Uma célula pode conter várias linhas e parágrafos. - Markdown: as tabelas com barras verticais que o StrictDoc renderiza como tabelas. Uma tabela termina em uma linha em branco ou no início de outro bloco, como um cabeçalho ou uma lista. Uma linha imediatamente após uma tabela representa uma linha da tabela, mesmo sem o caractere `\`. |O editor insere uma quebra de linha em uma célula como <br> e o | caractere como \|. O editor ignora tabelas em blocos de código delimitados. Em uma tabela Markdown, uma linha pode ter menos células do que a linha de cabeçalho. A página exibe as células ausentes como vazias, e o editor de tabelas as escreve como células vazias. Uma linha também pode ter mais células do que a linha de cabeçalho. A página não exibe as células extras, portanto, o campo destaca essa tabela em vermelho e as células extras em um vermelho mais intenso. O editor de tabelas mantém as células extras em colunas adicionadas e não as exclui. O editor de tabelas não abre nem altera outras tabelas, como por exemplo, tabelas simples RST. tabela de lista, tabela csv, ou tabelas em formato de grade com células mescladas. Depois de corrigir manualmente uma tabela para um dos formatos acima, o editor poderá abri-la. O editor de tabelas sempre exibe uma linha de cabeçalho: - RST: se todas as células do cabeçalho estiverem vazias, o editor grava a tabela sem uma linha de cabeçalho. - Markdown: uma tabela de barras verticais sempre possui uma linha de cabeçalho. Suas células podem estar vazias. O editor de tabelas mantém o alinhamento das colunas de uma tabela Markdown, mas não pode alterá-lo. Em uma célula do editor de tabela, você pode inserir um link: digite [LINK:, ou digite / e selecione **Link**. O menu Inserir de uma célula só tem **a opção Link**: uma âncora deve iniciar uma linha do texto do campo e o editor não suporta tabelas aninhadas. Uma tabela está alinhada quando os separadores de coluna estão nas mesmas posições em todas as linhas: | nas linhas e, em RST, + nas bordas. As colunas podem ser mais largas que o texto. Uma tabela fica desalinhada quando você digita em suas células. Quando o cursor está em uma tabela desalinhada, o botão **Formatar tabela**, abaixo do botão Editar, alinha a tabela sem abrir o editor. O RST não aceita tabelas desalinhadas. Portanto, quando você altera uma tabela RST e o cursor sai da tabela ou o campo perde o foco, o editor de tabelas alinha a tabela. Uma tabela que você não alterou permanece como está. Uma tabela Markdown é válida mesmo desalinhada, então o editor de tabelas a alinha somente quando você clica no botão. Se uma linha desalinhada contiver um caractere "\" | dentro de uma célula, o editor de tabelas não conseguirá diferenciar as células e não reconhecerá a tabela. Corrija a linha manualmente. ### 7.3. Suporte a Mathjax MID: 83066d011cef4e8694aac5fbe90a357e MID: abdf406fe10847929dd7cb12a030456f DECLARAÇÃO: O StrictDoc inclui a biblioteca JavaScript [MathJax](https://www.mathjax.org/) em todos os modelos de documento por padrão. Nenhuma configuração é necessária para usar o MathJax. Exemplos de utilização do MathJax: ``` [TEXTO] DECLARAÇÃO: >>> O seguinte fragmento será renderizado com MathJax: .. raw:: latex html $$ \mathbf{\underline{k}}_{\text{a}} = \mathbf{\underline{i}}_{\text{a}} \times \mathbf{\underline{j}}_{\text{a}} $$ <<< ``` A sintaxe no estilo Sphinx também é suportada: ``` [TEXTO] DECLARAÇÃO: >>> A seguinte fórmula :math:`a^2 + b^2 = c^2` é renderizada em linha com o texto. Ao usar a diretiva math, os $$ que a envolvem não são necessários. .. math:: \mathbf{\underline{k}}_{\text{a}} = \mathbf{\underline{i}}_{\text{a}} \times \mathbf{\underline{j}}_{\text{a}} >>> ``` Consulte [🔗 17.1.11. Selecionando recursos](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_CONFIG_FEATURES) para a descrição de outros recursos. ## 8. Formatos de exportação MID: 3e761d05262f44d29f48476c89ce3ca2 ### 8.1. Árvore de documentação HTML por StrictDoc MID: 110260c57dbb47da87662686bc73d6e7 MID: a6bfffddf89045a1a7ecf55c9681fe14 DECLARAÇÃO: Esta é uma opção de exportação padrão suportada pelo StrictDoc. O comando a seguir cria uma exportação em HTML: ``` strictdoc export docs/ --formats=html --output-dir output-html ``` Exemplo Esta documentação foi exportada pelo StrictDoc para HTML: [Exportação HTML do StrictDoc](https://strictdoc.readthedocs.io/) As opções --formats=html e --diretório-de-saída output-html pode ser ignorado porque a exportação HTML é uma opção de exportação padrão e a pasta de saída padrão é output. O StrictDoc não detecta arquivos .sdoc na pasta de saída. Isso se baseia na premissa de que o StrictDoc não deve ler nada na pasta de saída, que se destina a artefatos de saída transitórios. SEÇÃO-UG-Links-de-entrada #### 8.1.1. Links de entrada MID: dcc6a2bc11424cf2b114b25a7f65530d UID: SEÇÃO-UG-Links-de-entrada MID: 742831d32ca54791b53c1dbbbd070b55 DECLARAÇÃO: Para permitir a integração do StrictDoc com ferramentas externas, como rastreadores de bugs, sistemas de gerenciamento de projetos ou wikis, o StrictDoc oferece suporte a links de entrada estáveis ​​para qualquer nó que possua um UID. Para criar um link estável, clique no botão "Copiar link estável" localizado no canto superior esquerdo de um requisito ou bloco de seção: ![copiar link estável](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/Feature_Copy_Stable_Link.png) Os links estáveis ​​têm o formato de um URL que aponta para a página principal do projeto, seguido pelo UID (ou MID) como âncora. Por exemplo: http://your-strictdoc-site/#SDOC_UG_HELLO_WORLD http://your-strictdoc-site/#742831d32ca54791b53c1dbbbd070b55 Ao abrir um link desse tipo, o StrictDoc resolve automaticamente o UID (ou MID) e redireciona o usuário para a página e posição apropriadas dentro do projeto. Isso permite que os requisitos sejam movidos entre seções ou arquivos sem quebrar as referências externas. SECTION-UG-HTML-export-via-Sphinx Incoming link from: [7.1.1. Export to RST](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-8) 1 ### 8.2. Exportação HTML via Sphinx MID: f6091bab49714c1fa72c2fbca12c970b UID: SECTION-UG-HTML-export-via-Sphinx MID: bf8160f43703418db306785c48463123 DECLARAÇÃO: O comando a seguir cria uma exportação RST: ``` strictdoc export YourDoc.sdoc --formats=rst --output-dir output ``` Os arquivos RST criados podem ser copiados para um projeto criado usando o Sphinx; consulte [Introdução ao Sphinx](https://docs.readthedocs.io/en/stable/intro/getting-started-with-sphinx.html). ``` cp -v output/YourDoc.rst path/to/sphinx-project/source/ cd path/to/sphinx-project && make html ``` SECTION-UG-PDF-export-via-Sphinx-LaTeX Incoming link from: [7.1.1. Export to RST](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-8) 1 ### 8.3. Exportação para PDF via Sphinx/LaTeX MID: c95a2b4c4fbd40fcbd92fe7f24c2cd91 UID: SECTION-UG-PDF-export-via-Sphinx-LaTeX MID: 58595abe6ff148afbb45e2b6adc25110 DECLARAÇÃO: O comando a seguir cria uma exportação RST: ``` strictdoc export YourDoc.sdoc --formats=rst --output-dir output ``` Os arquivos RST criados podem ser copiados para um projeto criado usando o Sphinx; consulte [Introdução ao Sphinx](https://docs.readthedocs.io/en/stable/intro/getting-started-with-sphinx.html). ``` cp -v output/YourDoc.rst path/to/sphinx-project/source/ cd path/to/sphinx-project && make latexpdf ``` A criação do PDF requer a instalação de um conjunto de ferramentas LaTeX (por exemplo, xelatex). Para uma forma independente de gerar PDFs diretamente do StrictDoc sem Sphinx/LaTeX, consulte a seção [🔗 23.6. Gerador de documentos HTML2PDF](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-HTML2PDF-document-generator) . ### 8.4. JSON MID: e33a21323e2b48d692ed85cc56fd06e6 MID: 4d956edcd00846a98f59778dd7de9257 DECLARAÇÃO: O comando a seguir cria uma exportação JSON: ``` strictdoc export YourDoc.sdoc --formats=json --output-dir output/ ``` A estrutura do JSON exportado reflete, em grande parte, a estrutura dos objetos SDoc subjacentes que representam a árvore do projeto, documentos, seções, requisitos e outros nós. Quando os documentos exportados são incluídos em outros documentos usando o [recurso 🔗 6.2.6. DOCUMENT_FROM_FILE – Composição de documentos a partir de outros documentos](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#UG_COMPOSABLE_DOCUMENTS), a exportação JSON não inclui os documentos incluídos, mas apenas os documentos que os incluíram, com o conteúdo incluído. Isso pode ser alterado adicionando o --documentos incluídos opção ## 9. Gerenciar a árvore de projetos MID: 40050f96b9a64f57bbb0ad01f4d37264 SEÇÃO-UG-Atribuição-automática-de-requisitos-UID Incoming links from: [Text node from section "6.2.1. DOCUMENT"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#4b5c6f6fd70e44be8e5be10a38427e77) [Text node from section "6.3.2.2. PREFIX"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#19d4dcbf0cd24f84996bcddb778e348c) [Text node from section "23.1.1. PREFIX"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#eb5d29a4dc144f0587f25a2bb7d0a420) 3 ### 9.1. Atribuição automática de UID de requisitos MID: 7f4b56d2a1104f539489bf7ddcdb1469 UID: SEÇÃO-UG-Atribuição-automática-de-requisitos-UID MID: ed367ed0bc284d4d9318bf6c844c3e3e DECLARAÇÃO: Para atribuir UIDs de requisitos automaticamente: ``` strictdoc manage auto-uid <caminho-para-a-árvore-do-projeto> ``` O comando percorre todos os requisitos na árvore do projeto e atribui UIDs ausentes automaticamente. A árvore do projeto é modificada no local. O comando grava os UIDs em documentos SDoc ( .sdoc) e Markdown (.md, .markdown ). Por padrão, a atribuição ocorre com base na máscara de requisito REQ-, portanto, os requisitos receberão os UIDs de REQ-001, REQ-002, ... Se for fornecida uma máscara de requisitos ao nível do documento ou ao nível da secção, os UIDs serão gerados com base nessa máscara. Uma máscara de requisitos em nível de documento: ``` [DOCUMENTO] TÍTULO: Olá mundo doc PREFIXO: MYDOC- ``` Uma máscara de requisitos em nível de seção: ``` [SEÇÃO](SEÇÃO) TÍTULO: Seção 2. PREFIXO: LEVEL2-REQ- ``` ### 9.2. Criando um novo nó MID: b881ce79cf9546aa9019237072b0f1c0 MID: fb2d94f9dbc144d6b545286c3ab08c9d DECLARAÇÃO: Para criar um novo nó em um documento: ``` strictdoc manage novo <caminho-para-a-árvore-do-projeto> ``` O comando adiciona um novo nó ao final do documento de destino. O nó recebe um MID exclusivo e o próximo UID disponível para o documento. Os campos obrigatórios (conforme definidos pela gramática do documento) são definidos como TBD; os campos não obrigatórios permanecem vazios. O StrictDoc lê todos os documentos na árvore do projeto antes de criar o nó, para que o UID gerado não entre em conflito com UIDs em nenhum outro documento. **Selecionando o documento de destino** Quando a árvore do projeto contiver mais de um documento, use --document-path Para especificar em qual documento adicionar o nó: ``` strictdoc manage new <caminho-para-a-árvore-do-projeto> --caminho-do-documento <caminho-para-o-documento> ``` **Selecionando o nó pai** Usar --parent-uid-or-mid Para adicionar o novo nó dentro de um documento existente ou de um nó composto (seção): ``` strictdoc manage new <caminho-para-a-árvore-do-projeto> --parent-uid-ou-mid <uid-ou-mid> ``` Ambas as opções podem ser combinadas. Quando ambas são fornecidas, o StrictDoc valida se o nó pai especificado está realmente presente no documento especificado. **Selecionando o tipo de nó** Usar --tipo-de-nó Para especificar qual tipo de elemento gramatical o novo nó deve usar: ``` strictdoc manage new <caminho-para-a-árvore-do-projeto> --node-type <TYPE> ``` O valor deve corresponder a uma tag de elemento gramatical definida no documento (por exemplo, REQUIREMENT, FEATURE ou qualquer tipo personalizado). Se o tipo não existir na gramática, o comando será encerrado com um erro listando os tipos disponíveis. Quando --tipo-de-nó Se a opção for omitida, o gerenciamento de novos produtos aplica o seguinte padrão: - Se o documento não tiver uma gramática explícita, ou se a sua gramática incluir um elemento REQUIREMENT, o tipo de nó será definido como REQUIREMENT por padrão . - Se o documento tiver uma gramática personalizada sem o elemento REQUIREMENT, o comando será encerrado com um erro e solicitará ao usuário que especifique o elemento. --tipo-de-nó. ## 10. Formatar a árvore do projeto MID: b7298d44826e4a5d8f5a7d056bf90ec1 MID: a93595f44d65475db1d25661db43ce7f DECLARAÇÃO: O comando de formatação strictdoc lê todos os documentos SDoc e Markdown na árvore do projeto e os reescreve formatados: - O comando alinha as tabelas de grade RST desalinhadas e as tabelas de barras verticais Markdown. - O comando ajusta o texto de acordo com a opção de configuração document_line_width do projeto . ``` Formato strictdoc <caminho-para-a-árvore-do-projeto> ``` O comando realiza a formatação no local: todos os documentos são reescritos em seus caminhos originais. A opção `document_line_width` deve ser configurada no arquivo de configuração do projeto para que o texto seja quebrado em linhas. Caso contrário, o comando ainda reescreve todos os documentos e alinha as tabelas, mas não altera a largura da linha. **Formatação de tabelas** Uma tabela está alinhada quando os separadores de células estão nas mesmas colunas em todas as linhas. Uma tabela editada manualmente em um editor de texto geralmente fica desalinhada. O RST rejeita tabelas em formato de grade ("Tabela malformada"), e uma tabela em Markdown torna-se difícil de ler. O comando alinha essas tabelas nos campos de várias linhas de documentos com marcação RST ou Markdown. Em uma tabela alinhada, cada coluna tem a mesma largura que sua linha de texto mais longa. O comando omite uma linha de cabeçalho vazia de uma tabela RST. O comando mede a largura do texto da mesma forma que o docutils. Um caractere largo do Leste Asiático, por exemplo, um caractere CJK ou um emoji, ocupa a largura de dois caracteres. Todos os outros caracteres ocupam a largura de um caractere. Como resultado, o docutils aceita uma tabela RST alinhada, e uma tabela Markdown alinhada é exibida corretamente em uma fonte monoespaçada. Em uma tabela Markdown, os dados nas linhas são a fonte da verdade, e não o número de colunas na linha de cabeçalho. Uma tabela tem tantas colunas quanto a sua linha mais larga. Se uma linha tiver mais células do que a linha de cabeçalho, o comando adiciona células vazias à linha de cabeçalho. Como resultado, as células extras se tornam colunas e a página exibe as células extras. ``` Antes: +-----+-----+ | Nome | Valor | +=====+=====+ | A | B | +-----+-----+ Depois: +------+-------+ | Nome | Valor | +======+=======+ | A | B | +------+-------+ ``` O comando não altera as seguintes tabelas: - Tabelas alinhadas, incluindo tabelas com colunas mais largas que o texto. - Tabelas que o comando não consegue analisar completamente, por exemplo, tabelas RST com intervalos (spans). - Tabelas em blocos literais RST (após ::, e no código, bloco de códigoe diretivas de código-fonte) e em blocos de código delimitados por Markdown. A página exibe um bloco de código como texto pré-formatado e não analisa uma tabela dentro dele. Tal tabela é um exemplo de marcação, e seu autor pode desalinhá-la propositalmente. **Configurando a largura da linha** Para ativar a formatação automática da largura da linha, defina `document_line_width` na configuração do projeto: ``` de strictdoc.core.project_config importar Configuração do Projeto def create_config() -> Configuração do Projeto: config = Configuração do Projeto( largura_da_linha_do_documento=80, ) retornar config ``` O valor mínimo aceitável é 80. Quando definido, os escritores SDoc e Markdown ajustam parágrafos de texto longos à largura configurada. Conteúdo estruturado, como listas com marcadores, listas numeradas, blocos de código recuados, diretivas RST e blocos de código delimitados por Markdown, permanece inalterado. **Integração com a interface web** Quando o parâmetro `document_line_width` está configurado, o servidor web também aplica o limite de largura de linha ao salvar as edições do nó de volta para o sistema de arquivos. REQUISITOS DE RASTREABILIDADE DA SEÇÃO PARA O CÓDIGO-FONTE Incoming links from: [Text node from section "1. Introduction"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#27023bf63c414fd998437961c77a0e2e) [4.1.1. Traceability between requirements and source code](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-4) 2 ## 11. Rastreabilidade entre requisitos e código-fonte MID: fa1cc31842144440a8ca310c7c0dedb2 UID: REQUISITOS DE RASTREABILIDADE DA SEÇÃO PARA O CÓDIGO-FONTE MID: 4398b17f61ad4dd290e72d7888597f48 DECLARAÇÃO: O StrictDoc permite conectar requisitos a arquivos de código-fonte de duas maneiras: 1. Vincular arquivos de origem a requisitos adicionando marcadores especiais no código-fonte sem modificar os requisitos. 2. Vincular requisitos a arquivos de origem adicionando relações nos requisitos sem alterar o código-fonte. A vantagem da primeira abordagem é que os requisitos permanecem independentes do código-fonte e dos detalhes de implementação. Marcadores especiais são adicionados exclusivamente aos arquivos de origem, criando rastreabilidade até os requisitos. A vantagem da segunda abordagem é que a rastreabilidade até os arquivos de origem é estabelecida sem qualquer modificação no código-fonte. Isso pode ser útil em projetos onde adicionar marcadores ao código-fonte é indesejável ou inviável. Ambas as opções podem ser usadas de forma independente ou combinada, dependendo da configuração do projeto e da alocação de componentes de software. Para ativar a rastreabilidade até os arquivos de origem, configure o projeto com um recurso específico: ``` de strictdoc.core.project_config importar Configuração do Projeto def create_config() -> Configuração do Projeto: config = Configuração do Projeto( recursos_do_projeto=[ "REQUISITO_PARA_RASTREABILIDADE_DA_ORIGEM" ], ) retornar config ``` Por padrão, o StrictDoc procura arquivos de origem no diretório a partir do qual o comando strictdoc é executado. Isso pode ser alterado usando a opção source_root_path no nível do projeto. Consulte [🔗 17.1. Configuração em nível de projeto](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_OPTIONS_PROJECT_LEVEL) para obter mais detalhes sobre as opções em nível de projeto. O repositório [strictdoc-examples](https://github.com/strictdoc-project/strictdoc-examples) contém exemplos executáveis, incluindo o exemplo de rastreabilidade de requisitos para código-fonte. SEÇÃO-UG-Análise-analítica-de-código-fonte-com-reconhecimento-de-linguagem Incoming links from: [Text node from section "11.2. Linking source code to requirements"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#c787c538cc0a422fb2898b525ec1006d) [Text node from section "11.3. Linking requirements to source code"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#1c06fb7b90114633801d177459f482b5) 2 ### 11.1. Análise sintática de código-fonte com reconhecimento de linguagem MID: 845ff817ad9d483796b9dc6016bfc3c7 UID: SEÇÃO-UG-Análise-analítica-de-código-fonte-com-reconhecimento-de-linguagem MID: 07bfe045a4934dd29d97fdb8ac567b7c DECLARAÇÃO: Para analisar o código-fonte e calcular a rastreabilidade aos requisitos, o StrictDoc usa analisadores sintáticos específicos para cada linguagem, para os tipos de arquivo de origem suportados. Para outros tipos de arquivo de origem, o StrictDoc utiliza um analisador sintático genérico, independente de linguagens de programação específicas e suas construções, como classes ou funções. A análise sintática com reconhecimento de linguagem reconhece a sintaxe de linguagens selecionadas, permitindo principalmente a rastreabilidade de funções (em Python, C/C++, Rust, Ada e outras), classes (em Python, C++, Modelica e outras), componentes Modelica e testes (Python, C++, Robot Framework) aos requisitos. A análise sintática com reconhecimento de idioma é ativada automaticamente para tipos de arquivo de origem compatíveis quando a rastreabilidade de requisito para origem está habilitada: ``` de strictdoc.core.project_config importar Configuração do Projeto def create_config() -> Configuração do Projeto: config = Configuração do Projeto( recursos_do_projeto=[ "REQUISITO_PARA_RASTREABILIDADE_DA_ORIGEM" ], ) retornar config ``` ### 11.2. Vinculação do código-fonte aos requisitos MID: 2cde4b7a4d42450c84c93989aeb4d53d MID: c787c538cc0a422fb2898b525ec1006d DECLARAÇÃO: Para conectar um arquivo de origem a um requisito, um marcador @relation dedicado deve ser adicionado ao arquivo de origem. Vários tipos de marcadores são suportados, dependendo da linguagem de programação. Por exemplo, a opção scope=class está disponível para arquivos Python, mas não para arquivos C, pois C não suporta classes. O marcador aceita argumentos tanto () quanto {}. Observação Escopos específicos da linguagem, como classe, função e componente, estão disponíveis para tipos de arquivo de origem suportados. Consulte [🔗 11.1. Análise de código-fonte com reconhecimento de linguagem](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Language-aware-parsing-of-source-code). Também é possível usar marcadores @relation e ser compatível com o Doxygen. Veja [🔗 22.1. Doxygen](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Doxygen). **1) Vincular um arquivo a um requisito** O marcador deve ser adicionado ao primeiro comentário do arquivo. ``` """ Este arquivo implementa ... @relation(REQ-1, scope=file) """ ``` **2) Vincular uma classe a um requisito (somente em Python)** ``` classe Foo: """ Esta classe implementa ... @relation(REQ-1, scope=class) """ ``` **3) Vinculação de itens de linguagem a um requisito (Python, C, C++, Rust, Ada, Modelica)** Em Python, marcadores @relation podem ser colocados dentro de [docstrings](https://peps.python.org/pep-0257/#what-is-a-docstring) para vincular funções e classes. ``` classe Foo: def barra(próprio): """ Esta função implementa ... @relation(REQ-1, scope=function) """ ``` Para as linguagens C e C++, se um marcador @relation estiver incluído no protótipo de uma declaração de função (o que é a prática mais comum), o StrictDoc também cria um link entre o requisito e a definição da função C correspondente. ``` /** * Algum texto. * * @relation(REQ-1, scope=function) */ vazio olá_mundo(vazio) { imprimir("Olá, Mundo\n"); } ``` Para Ada, os marcadores @relation são colocados no --O StrictDoc comenta diretamente acima da declaração ou do corpo de um subprograma. Assim como em C, se o marcador estiver na declaração (por exemplo, em um arquivo .ads), o StrictDoc também vincula a exigência ao corpo do subprograma correspondente. ``` pacote Olá é -- Algum texto. -- -- @relation(REQ-1, scope=function) procedimento Olá_Mundo; fim Olá; ``` O leitor Ada encontra marcadores em -- comentários, incluindo --! e --- comentários. Um marcador deve iniciar a linha de comentário, então -- Implementa @relation(REQ-1, escopo=arquivo) é ignorado. Linhas de comentário consecutivas formam um bloco de comentário. Uma linha em branco ou uma linha de código encerra o bloco. O marcador `scope=file` deve estar no primeiro bloco de comentários do arquivo. Se uma linha em branco ou código separar o cabeçalho do arquivo do marcador, o marcador não estará no primeiro bloco e o StrictDoc o ignorará. O marcador `scope=function` deve estar no bloco imediatamente acima da sub-rotina, sem nenhuma linha em branco. ``` -- Copyright (c) ACME. -- @relation(REQ-1, scope=file) com Ada.Text_IO; --! @relation(REQ-2, scope=function) procedimento Olá_Mundo é começar Ada.Texto_IO.Put_Line ("Olá"); -- @relation(REQ-3, scope=line) fim Olá_Mundo; ``` Em Rust, o marcador `@relation` pode ser inserido em [comentários de documentação](https://doc.rust-lang.org/rust-by-example/meta/doc.html#doc-comments) para inferir automaticamente o item vinculado. Isso funciona para quase todos os elementos da linguagem Rust, como módulos, funções, traits, enums ou structs. ``` /*! * Este módulo faz... * @relation(REQ-1) */ usar std::fmt; /** * Com este enum, ... * @relation(REQ-2) */ pub enum Simpatia { /// Esta variante significa... /// @relation(REQ-3) Legal, E esta variante significa... /// @relation(REQ-4) Incrível, } /** * Implementa a trait Debug para Niceness. * @relation(REQ-5) */ impl fmt::Depurar para Simpatia { /// @relation(REQ-6) fn fmt(&próprio, f: &mut fmt::Formatador) -> fmt::Resultado { combinar *próprio { /// @relation(REQ-7) Simpatia::Legal => { escrever!(f, ":-)") } /// @relation(REQ-8) Simpatia::Incrível => { escrever!(f, ":-D") } } } } ``` Para Modelica, um marcador `@relation` na string de descrição de uma classe ou componente vincula a classe ou o componente. O marcador pode omitir o escopo. Um escopo específico deve ser `class` para uma classe e `component` para um componente. As ferramentas Modelica mantêm as strings de descrição ao reescrever um arquivo. ``` dentro Rig; modelo Verificar "Verificações de TC-1 @relation(TC-1, scope=class)" Real req1Check "Verificação de elevação @relation(REQ-1, escopo=componente)"; Real req2Check "Verificação de queda @relation(REQ-2)"; equação ... fim Verificar; ``` Em comentários Modelica, o StrictDoc lê marcadores de arquivo, linha e intervalo. O StrictDoc ignora marcadores de classe ou componente em um comentário e exibe um aviso. Se o StrictDoc não conseguir analisar um arquivo Modelica, ele exibe um aviso e lê os marcadores de arquivo, linha e intervalo do arquivo, sem classes e componentes. **4) Vincular um intervalo a um requisito** ``` def comida(): # @relation(REQ-1, scope=range_start) imprimir("Olá, Mundo!") # @relation(REQ-1, scope=range_end) ``` **5) Vincular uma única linha a um requisito** ``` def comida(): # @relation(REQ-1, scope=line) imprimir("Olá, Mundo!") ``` Observação Em Rust, marcadores de linha e de intervalo são suportados em comentários normais, mas não em comentários de documentação. ### 11.3. Vinculação de requisitos ao código-fonte MID: a72c5eceff5c446c968c0e23bda3d933 MID: 1c06fb7b90114633801d177459f482b5 DECLARAÇÃO: A vinculação dos requisitos aos arquivos de origem é organizada com um tipo de relação especial, Arquivo. Observação Links específicos para cada idioma estão disponíveis para os tipos de arquivo de origem suportados. Consulte [🔗 11.1. Análise de código-fonte com reconhecimento de idioma](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Language-aware-parsing-of-source-code). **1) Vincular um requisito a um arquivo fonte completo** ``` [REQUISITO] UID: REQ-001 RELAÇÕES: - TIPO: Arquivo VALOR: arquivo.py TÍTULO: Referência de arquivo DECLARAÇÃO: Este requisito faz referência ao arquivo. ``` **2) Vincular um requisito a um intervalo em um arquivo de origem** ``` [REQUISITO] UID: REQ-002 TÍTULO: Referência de arquivo de intervalo DECLARAÇÃO: Este requisito faz referência ao arquivo file.py. RELAÇÕES: - TIPO: Arquivo VALOR: arquivo.py INTERVALO_DE_LINHAS: 2, 4 ``` **3) Vincular um requisito a itens de linguagem em um arquivo de origem** ``` [REQUISITO] UID: REQ-002 TÍTULO: Referência de função DECLARAÇÃO: Este requisito faz referência a uma função em um arquivo. RELAÇÕES: - TIPO: Arquivo VALOR: arquivo.py FUNÇÃO: olá_mundo - TIPO: Arquivo VALOR: arquivo.c FUNÇÃO: Foo.hello_world_2 - TIPO: Arquivo VALOR: arquivo.rs FUNÇÃO: <file::FooTuple as file::FooTrait>::bar - TIPO: Arquivo VALOR: Rig/Check.mo FUNÇÃO: Rig.Check.req1Check ``` Observação As regras para construir o caminho completo de um identificador dependem da linguagem do arquivo de origem. Para vincular a funções Python em classes, o nome da classe deve ser adicionado no seguinte formato: <class nome>.<função nome>Para criar links para qualquer identificador Rust, são utilizados [caminhos canônicos](https://doc.rust-lang.org/reference/paths.html#canonical-paths%3E) para um único arquivo. Um link para uma classe ou componente Modelica utiliza o nome Modelica totalmente qualificado, que começa com o pacote da cláusula ` within`. `FUNCTION` e `CLASS` criam links para classes e componentes. Para exibir um link para um componente como um componente, utilize `ELEMENT: component`. Veja o exemplo abaixo. **4) Vincular um requisito a uma classe em um arquivo fonte (Python, Modelica)** ``` [REQUISITO] UID: REQ-002 TÍTULO: Referência de classe DECLARAÇÃO: Este requisito faz referência a uma classe em um arquivo. RELAÇÕES: - TIPO: Arquivo VALOR: arquivo.py CLASSE: Foo ``` **5) Vincular um requisito a um componente em um arquivo de origem (somente Modelica)** ``` [REQUISITO] UID: REQ-003 TÍTULO: Referência de componente DECLARAÇÃO: Este requisito faz referência a um componente em um arquivo. RELAÇÕES: - TIPO: Arquivo VALOR: Rig/Check.mo ELEMENTO: componente ID: Rig.Check.req1Check ``` O StrictDoc mostra este link como componente Rig.Check.req1Check. Uma relação FUNCTION com o mesmo componente é mostrada como função Rig.Check.req1Check(). SEÇÃO-UG-Relações-de-arquivos-funções Incoming link from: [Text node from section "6.3.3.1. Relation roles"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#01b8aa59963b42518d98c4e6b5e3259b) 1 ### 11.4. Funções de relações de arquivos MID: 38599400293a4b31a7cb6cb748f3dfe5 UID: SEÇÃO-UG-Relações-de-arquivos-funções MID: 4f477cb2e0ca42aaac814042f795b982 DECLARAÇÃO: O StrictDoc suporta funções de relação tanto para nós SDoc com TYPE: File quanto para marcadores de arquivo de origem. Para estabelecer um link direto com uma função de um nó SDoc para um arquivo de origem: ``` [REQUISITO] UID: REQ-002 TÍTULO: Foo DECLARAÇÃO: Barra RELAÇÕES: - TIPO: Arquivo VALOR: arquivo.py FUNÇÃO: Teste ``` Para estabelecer um link reverso de um arquivo de origem para um nó SDoc: ``` /** * Algum texto. * * @relation(REQ-1, scope=function, role=Implementation) */ vazio olá_mundo(vazio) { imprimir("Olá, Mundo\n"); } ``` Observação Consulte [🔗 6.3.3.1. Funções de relação](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Relation-roles) para uma descrição geral das relações do SDoc. ### 11.5. Ignorando marcadores de código-fonte MID: b893f545d95d457e8366928c467a2f5d MID: 5c9881f6fa2847b3b95ef0cad131cfb3 DECLARAÇÃO: Às vezes, é necessário ignorar. @relação(...) Marcadores em uma seção específica de um arquivo. Isso pode ser feito usando a palavra-chave especial skip, como mostrado abaixo: ``` # @relation(skip, scope=range_start) # @relation(REQ-001, scope=range_start) ... # @relation(REQ-001, scope=range_end) # @relation(skip, scope=range_end) ``` Neste exemplo, a relação de omissão faz com que o StrictDoc ignore o REQ-001 requisito, para que não apareça nas informações de rastreabilidade. SEÇÃO-UG-Análise-SDoc-nós-de-origem Incoming link from: [Text node from section "58. 0.9.2 (2025-06-28)"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_04_release_notes.sdoc.html#d56dfede85b84e07bd5ecddc82a576fc) 1 ### 11.6. Análise de nós SDoc a partir de comentários no código-fonte (experimental, apenas para C/C++ e Rust) MID: c9da7df725564208971e7ee058ad8d73 UID: SEÇÃO-UG-Análise-SDoc-nós-de-origem MID: 72fe8c3f618042578850cfdf01868b6c DECLARAÇÃO: Observação Observação: Muitas vezes, é prático evitar manter especificações de teste e documentos similares separadamente do código-fonte, já que as informações estão intimamente relacionadas. Além de reconhecer o @relação(...) Além dos marcadores descritos acima, o StrictDoc também pode ler os campos de nós SDoc quando eles são definidos em comentários no código-fonte. ``` /** * Algum texto. * * @relation(REQ-1, scope=function) * * INTENTION: Intenção... * * INPUT: Isto * é * uma declaração * \n\n * E este é o parágrafo da mesma declaração. * * EXPECTED_RESULTS: Isto é um comentário. */ vazio caso_de_teste_1(vazio) { imprimir("Olá mundo\n"); } ``` Para habilitar a análise de nós SDoc, habilite a rastreabilidade de requisito para fonte e registre o arquivo de origem correspondente na configuração strictdoc_config.py da seguinte forma: ``` de strictdoc.core.project_config importar Configuração do Projeto, Entrada de nós de origem def create_config() -> Configuração do Projeto: config = Configuração do Projeto( recursos_do_projeto=[ "REQUISITO_PARA_RASTREABILIDADE_DA_ORIGEM", ], # Se forem definidos include_source_paths personalizados, o arquivo de origem correspondente deverá ser incluído. include_source_paths=["tests/**"], nós_de_origem=[ Entrada de nós de origem( caminho="tests/", uid="TEST_DOC", tipo_de_nó="TEST_SPEC" ) ], ) retornar config ``` Com a declaração acima, o StrictDoc localizará o documento com o UID especificado e o preencherá automaticamente com descrições analisadas. Isso permite que o usuário comece com um modelo básico de sua escolha, sabendo que ele será preenchido com conteúdo extraído dos arquivos de origem. Exemplo de modelo de documento: ``` [DOCUMENTO] MID: c2d4542d5f1741c88dfcb4f68ad7dcbd TÍTULO: Especificação de teste UID: TEST_DOC ``` Suporte SECTION-UG-ReqIF Incoming link from: [12.1.1. ReqIF support](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-13) 1 ## 12. Suporte a ReqIF MID: 31411ccbe80144868da8961ea2dd38bc UID: Suporte SECTION-UG-ReqIF MID: b510d9337e604bfda366f2ec605f4c88 DECLARAÇÃO: O StrictDoc oferece suporte inicial para exportação e importação no formato ReqIF. Observação Não é possível implementar um único procedimento de exportação/importação que funcione bem para todos os arquivos XML ReqIF produzidos por diferentes ferramentas de gerenciamento de requisitos. O fluxo de trabalho de exportação/importação é, portanto, específico para cada ferramenta. Consulte [🔗 12.4. Detalhes da implementação do ReqIF](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-REQIF-DETAILS) para obter mais informações. Formatos suportados: - Exportação/importação "nativa" do StrictDoc entre SDoc e ReqIF Formatos planejados: - O formato recomendado pelo [Guia de Implementação do ReqIF](https://www.ps-ent-2023.de/fileadmin/prod-download/PSI_ImplementationGuide_ReqIF_V1-7.pdf) busca harmonizar os desenvolvimentos do ReqIF com as ferramentas de gerenciamento de requisitos. ### 12.1. Fluxo de importação (ReqIF -> SDoc) MID: 81f3e7ff2e584f789e0076d0ab560d45 MID: 079ed6d7ec3f4040b59efce7ccd37267 DECLARAÇÃO: ``` strictdoc converter entrada.reqif saída.sdoc ``` O comando faz o seguinte: 1. O ReqIF é analisado a partir de um arquivo XML para o modelo ReqIF em memória usando a biblioteca reqif . 2. O modelo em memória ReqIF é convertido para o modelo em memória SDoc. Nesse caso, sdoc indica que o procedimento nativo de conversão de ReqIF para SDoc deve ser usado. 3. O modelo SDoc em memória é gravado em um arquivo .sdoc. ### 12.2. Fluxo de exportação (SDoc -> ReqIF) MID: 7d1678af20a84f5d8263061f36332773 MID: 94641cac6b9748bfa2de8648ff197584 DECLARAÇÃO: ``` strictdoc export --formats=reqif-sdoc %S/input.sdoc ``` O comando faz o seguinte: 1. O arquivo SDoc é analisado e convertido para um modelo SDoc em memória. 2. O modelo SDoc em memória é convertido para um modelo ReqIF em memória usando o procedimento nativo de conversão SDoc-para-ReqIF, conforme indicado por reqif-sdoc argumento 3. O modelo ReqIF em memória é convertido em um arquivo XML ReqIF usando a biblioteca reqif. SECTION-UG-ReqIF-options Incoming link from: [Text node from section "75. 0.0.55 (2024-04-28)"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_04_release_notes.sdoc.html#00abb07e55534a75a8cfd50d8cfc5732) 1 ### 12.3. Opções ReqIF MID: c87ecf181d564e44ad1981558bf2cab0 UID: SECTION-UG-ReqIF-options MID: 57dd1fb10ba64e2f8e0b75baf772b634 DECLARAÇÃO: As seguintes opções estão disponíveis para os comandos de exportação/importação do ReqIF. --reqif-multiline-is-xhtml Esta opção faz com que o StrictDoc exporte todos os campos de múltiplas linhas como atributos XHTML, e não como STRING (o comportamento padrão). Isso é útil para a integração com ferramentas como o Polarion, que assumem o XHTML como formato principal para escrever texto em múltiplas linhas. --reqif-import-markup={RST,HTML,Text} Esta opção faz com que o StrictDoc importe documentos ReqIF para SDoc, definindo a opção MARKUP para o valor de marcação fornecido. O valor padrão é RST, que é a marcação padrão do StrictDoc. Ao trabalhar com outras ferramentas ReqIF, é muito comum que esta opção possa ser definida como HTML. É provável que, com esta opção, a opção anterior --reqif-multiline-is-xhtml também deve ser ativado. --reqif-enable-mid Esta opção requer que a opção de identificadores de máquina esteja habilitada (consulte [🔗 6.2.4.1. MID – Identificador de máquina](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Machine-identifiers-MID)) e permite que todos os identificadores de máquina (MID) dos nós sejam exportados como IDENTIFICADORES ReqIF. Esta opção pode ser útil quando a estabilidade do MID/IDENTIFICADOR dos nós de documento, seção e requisito é crítica ao realizar operações iterativas de exportação/importação. Todas as opções também podem ser especificadas no arquivo de configuração Python do projeto, da seguinte forma: ``` de strictdoc.core.project_config importar Configuração do Projeto def create_config() -> Configuração do Projeto: config = Configuração do Projeto( reqif_multiline_is_xhtml=Verdadeiro, reqif_import_markup="HTML", reqif_enable_mid=Verdadeiro, ) retornar config ``` DETALHES DA SEÇÃO REQIF Incoming link from: [Text node from section "12. ReqIF support"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#b510d9337e604bfda366f2ec605f4c88) 1 ### 12.4. Detalhes da implementação do ReqIF MID: 95643ee2edb84ad8b86f9cf2bb74aaae UID: DETALHES DA SEÇÃO REQIF MID: edd5c3bf902e48deaee3248d12087a75 DECLARAÇÃO: O ReqIF é um [padrão](https://www.omg.org/spec/ReqIF) mantido pelo Object Management Group (OMG). Uma característica importante do padrão ReqIF é que ele exige uma estrutura XML fixa, mas ainda deixa certos detalhes em aberto para a implementação pelos desenvolvedores do ReqIF e das ferramentas de gerenciamento de requisitos. Especificamente, cada ferramenta pode usar seus próprios nomes de campo e estrutura para representar requisitos e seções/capítulos. Para acomodar as diferenças entre os arquivos ReqIF produzidos por diversas ferramentas, o processamento do ReqIF é dividido em duas camadas: 1) A análise sintática do ReqIF a partir de arquivos XML .reqif para a árvore de objetos Python na memória do ReqIF, bem como a conversão da árvore na memória do ReqIF de volta para arquivos XML do ReqIF, foi extraída para uma biblioteca separada: [strictdoc-project/reqif](https://github.com/strictdoc-project/reqif). 2) Conversão entre árvores em memória de SDoc e ReqIF. Esta camada faz parte do StrictDoc. Para obter uma visão geral mais detalhada do formato ReqIF e da implementação da biblioteca reqif, consulte a documentação do [strictdoc-project/reqif](https://github.com/strictdoc-project/reqif) . ## 13. Suporte do Excel MID: 5ad8e72bdcfb4ac1b942468af9180657 MID: 65c1657a8fb04179960fca4ece265b18 DECLARAÇÃO: O StrictDoc oferece suporte a arquivos Excel XLS/XLSX na entrada e Excel XLSX na saída. Na entrada, os cabeçalhos da planilha1 são usados ​​para compor uma gramática personalizada e os requisitos são importados uma linha por requisito. O importador se esforça ao máximo para reconhecer os nomes dos cabeçalhos e mapeá-los para os campos de requisito do strictdoc. Observação O processo de ida e volta "SDoc -> Excel -> SDoc" ainda não é suportado. ### 13.1. Fluxo de importação (Excel XLS/XLSX -> SDoc) MID: 4a34ea5da82b4e469cf5a87178f69536 MID: b01355b5a6d54409a0c7a684376a5278 DECLARAÇÃO: ``` strictdoc convert input.xls output.sdoc --input-format=excel ``` O comando faz o seguinte: 1. O arquivo Excel é analisado e convertido para o modelo SDoc em memória usando a biblioteca xlrd para arquivos XLS ou a biblioteca openpyxl para arquivos XLSX. 2. O modelo SDoc em memória é gravado em um arquivo .sdoc. ### 13.2. Fluxo de exportação (SDoc -> Excel XLSX) MID: 1cbdef9ee67b4392a3bdb64276e90e36 MID: 14161a9fa81d427f8a5a21367359339e DECLARAÇÃO: ``` strictdoc export --formats=excel --output-dir=Output input.sdoc ``` O comando faz o seguinte: 1. O arquivo SDoc é analisado e convertido para um modelo SDoc em memória. 2. O modelo SDoc em memória é convertido em um arquivo Excel XLSX usando a biblioteca XlsWriter . Para exportar apenas os campos selecionados: ``` strictdoc export --formats=excel --fields=UID,STATUS --output-dir=Output input.sdoc ``` Para exportar uma pasta com vários arquivos SDoc, especifique o caminho para uma pasta ou um ponto (.) para o diretório atual: ``` strictdoc export --formats=excel . ``` Se o diretório de saída Caso nenhuma opção seja fornecida, a pasta output/ assume o valor padrão. SEÇÃO-UG-Tela de estatísticas do projeto Incoming links from: [Text node from section "6.5.3. Strict rule #3: No empty strings"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#c01ab5711463497498c91a968179d63c) [10.1.1. Project Statistics](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-11) 2 ## 14. Tela de estatísticas do projeto MID: 241afbf6b7af40189eec8054d0d0201c UID: SEÇÃO-UG-Tela de estatísticas do projeto MID: 2fefc893de83432fa852886cc3a05fea DECLARAÇÃO: A tela de estatísticas do projeto exibe informações úteis sobre um projeto de documentação, bem como algumas estatísticas baseadas em requisitos. Para ativar a tela de estatísticas do projeto, adicione/edite o arquivo de configuração strictdoc_config.py na raiz do seu repositório com o conteúdo da documentação. ``` de strictdoc.core.project_config importar Configuração do Projeto def create_config() -> Configuração do Projeto: config = Configuração do Projeto( título_do_projeto="Meu projeto", recursos_do_projeto=[ "TELA DE ESTATÍSTICAS DO PROJETO" ], ) retornar config ``` Este recurso não está habilitado por padrão porque não foi suficientemente testado pelos usuários. O aspecto específico que requer testes extensivos está relacionado à interação do StrictDoc com o Git para recuperar informações de commits. Ainda existem alguns casos extremos e preocupações com a portabilidade que não foram examinados, como testes no Windows, testes em projetos que não possuem controle de versão Git e chamadas ao StrictDoc fora da pasta raiz do projeto. ### 14.1. Gerador de estatísticas personalizadas fornecidas pelo usuário (experimental) MID: aa84a8c59a904c9dbb1052b1bff169bf MID: 7cf15de69efc46a5abe6b6fc786e4b71 DECLARAÇÃO: O StrictDoc permite que os usuários criem seus próprios geradores de estatísticas personalizados. Para conectar um gerador personalizado, adicione-o ao arquivo de configuração strictdoc_config.py da seguinte forma: ``` de strictdoc.core.project_config importar Configuração do Projeto def create_config() -> Configuração do Projeto: config = Configuração do Projeto( título_do_projeto="Documentação StrictDoc", gerador_de_estatísticas="custom_statistics.CustomStatisticsGenerator", ) retornar config ``` O caminho especificado pela variável de configuração deve ser um caminho válido para um arquivo Python, e o último componente deve fazer referência a uma classe geradora de estatísticas existente. O StrictDoc adiciona automaticamente o caminho de entrada do documento aos seus caminhos de busca em Python, portanto, o caminho especificado deve ser detectável em relação ao local onde os documentos SDoc são lidos. Um gerador de estatísticas é uma classe que itera sobre o índice de rastreabilidade, coleta e calcula estatísticas relevantes sobre o gráfico de rastreabilidade e armazena os resultados como uma lista de objetos Metric e MetricSection . Observação O gerador de estatísticas integrado do StrictDoc é um bom exemplo de como implementar um personalizado. Veja [SDocStatisticsGenerator](https://github.com/strictdoc-project/strictdoc/blob/6f57747e6a1b5b3cb29c0047f9df5959da64ebb1/docs/sdoc_project_statistics.py). ## 15. Ferramenta para diagramação e criação de gráficos de sereias MID: 61b3fa2fc31140ae95ae1a651cb18355 MID: 6a4e4467a5c0451ea8291fd94309d525 DECLARAÇÃO: A ferramenta Mermaid permite criar diagramas dentro da marcação StrictDoc/RST da seguinte forma: ``` [TEXTO] DECLARAÇÃO: >>> .. raw:: html <pre class="mermaid"> gráfico TD A[Inserir Definição do Gráfico] --> B(Visualizar) B --> C{decidir} C --> D[Manter] C --> E[Editar Definição] E --> B D --> F[Salvar Imagem e Código] F --> B </pre> <<< ``` Exemplo: O recurso Mermaid está ativado por padrão. Nenhuma configuração é necessária para usar os diagramas Mermaid. ## 16. Ferramenta de diagramação PlantUML MID: 241e0e27e1c74262a97a9aaaefda6064 MID: 6bd707bcbc2b4e77b65a8d7d02607daa DECLARAÇÃO: Os diagramas PlantUML podem ser criados dentro da marcação StrictDoc/RST da seguinte forma: ``` [TEXT] STATEMENT: >>> .. raw:: html <pre class="plantuml"> @startuml Alice -> Bob: Hello @enduml </pre> <<< ``` Example: Markdown documents can use a fenced code block tagged plantuml instead: ```` ```plantuml @startuml Alice -> Bob: Hello @enduml ``` ```` Like Mermaid, PlantUML diagrams are rendered entirely in the browser using a vendored copy of the PlantUML engine: diagram source never leaves the machine viewing the document. PlantUML is enabled by default. No configuration is required to use PlantUML diagrams. ## 17. Configuration MID: 17a8adb92c8d4e7992e869355e73912d MID: 1b42e7a029f5452abbf1fe35411f8e3d STATEMENT: Warning StrictDoc is migrating from TOML to Python for its configuration files, see the migration note: [🔗 26.3. Migrating StrictDoc Configuration: Python Replaces TOML (2025 Q4)](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-MIGRATE-CONFIG-2025-Q4). Once the new Python configuration syntax has been sufficiently tested, using TOML will trigger deprecation warnings. The removal of TOML support is expected to take place in 2026-Q1. SDOC_UG_OPTIONS_PROJECT_LEVEL Incoming links from: [Text node from section "11. Traceability between requirements and source code"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#4398b17f61ad4dd290e72d7888597f48) [13.1.1. Project configuration](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-9) 2 ### 17.1. Project-level configuration MID: 05f82bdf26f141738d2f511133633a2d UID: SDOC_UG_OPTIONS_PROJECT_LEVEL MID: 6449098df878484fbe8aed8a8b0e9a97 STATEMENT: StrictDoc supports reading configuration from a Python config file. The file must be called strictdoc_config.py and shall be stored in the same folder which is provided as a path to the SDoc documents. For example, strictdoc export . will make StrictDoc recognize the config file, if it is stored under the current directory. #### 17.1.1. Project title MID: 3671119d6a304d0b80c63f7e31faee88 MID: 12501275599f4d7a954892e1a56778b9 STATEMENT: This option specifies a project title. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_title="StrictDoc Documentation", ) return config ``` #### 17.1.2. Path to assets MID: 22741629bf054d6784faf541393e90d0 MID: 7d1102cda98c4ea18c6e646b73511097 STATEMENT: By default, StrictDoc copies its CSS/JS and other asset files to a folder _static in the HTML output directory. Sometimes, it is desirable to change the folder name. For example, the GitHub Pages static website engine expects the assets to be found in the assets folder. The html_assets_strictdoc_dir allows changing the assets folder name: ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( dir_for_sdoc_assets="assets", ) return config ``` SECTION-UG-Path-to-cache-dir Incoming link from: [Text node from section "1. Caching issues"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_05_troubleshooting.sdoc.html#9a32ac13510d401cbc1a608259652c78) 1 #### 17.1.3. Path to cache dir MID: 9fbabb0a6d0e46648f58ba7245776bd9 UID: SECTION-UG-Path-to-cache-dir MID: e94e9762cc0e4e1eafe57d0d9e03eb5b STATEMENT: StrictDoc uses caching when reading and writing artifacts. By default, all cache files are stored in the output/_cache directory. If a custom output directory is specified, the cache will be placed in the _cache subdirectory within that output directory. It is possible to override the default cache location using the cache_dir option in the configuration file. For example, setting it to ./output/build will store cache files there. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( dir_for_sdoc_cache="./strictdoc_cache", ) return config ``` One reserved value for this parameter is $TMPDIR which makes StrictDoc generate temporary files in the OS temporary directory under strictdoc_cache folder. See [🔗 8. Caching artifacts](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_25_design.sdoc.html#SECTION-DD-Caching-artifacts) for an overview of how caching works. #### 17.1.4. Path to source root MID: 2c54380e174e42b6ba8eff74173ceb0f MID: be42ecf5c8a84fc3bca0b73ea50647de STATEMENT: When the REQUIREMENT_TO_SOURCE_TRACEABILITY feature is activated, StrictDoc looks for source files in the directory from which the strictdoc program is run. This can be changed with the source_root_path option. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_features=[ "REQUIREMENT_TO_SOURCE_TRACEABILITY", ], source_root_path="source_root/", ) return config ``` The source_root_path option supports relative paths, e.g. ../source_root/. #### 17.1.5. Document line width MID: 1ad7ea8831fa4a779d0e5837fb034222 MID: 6f7162b49f78452ba7aa07930db4b568 STATEMENT: The document_line_width option sets the maximum line width for document content. When set, the SDoc and Markdown writers automatically wrap long text paragraphs to the configured number of columns whenever a document is saved. This affects both the strictdoc format command and the web server's save operations. The minimum accepted value is 80. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( document_line_width=80, ) return config ``` Structured content is never wrapped: bullet lists, numbered lists, indented blocks (code), RST directives (.. code::, etc.), and Markdown fenced code blocks are preserved as-is. SECTION-UG-Path-to-custom-HTML2PDF-template Incoming link from: [Text node from section "6.2.1.2. Additional Metadata"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#f86d45b7ad1a48ec919b43a695ca9126) 1 #### 17.1.6. Path to custom HTML2PDF template MID: 499fa0144cbd48c687ba0d5f9f7cb846 UID: SECTION-UG-Path-to-custom-HTML2PDF-template MID: 225dc4d22c084a67ae049fca1098bc1a STATEMENT: StrictDoc uses an internal default template when exporting documents in PDF format. If the front page, header, or footer needs to be customised, it is possible to provide a custom template with the html2pdf_template option. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( html2pdf_template="assets/template/index.jinja", project_features=[ "HTML2PDF", ], ) return config ``` When specified, the provided template will override the internal default template. The path can be absolute or relative to the project root. Note An example template can be found [here](https://github.com/strictdoc-project/strictdoc/tree/main/tests/end2end/screens/pdf/view_pdf_document_custom_template/html2pdf_template) SECTION-UG-Path-to-custom-favicon #### 17.1.7. Path to custom favicon MID: 92780916709f45f297bc5287261ddbbd UID: SECTION-UG-Path-to-custom-favicon MID: 2e900240190f4d06b7abc2f0b33d4070 STATEMENT: By default, StrictDoc uses its own favicon for the HTML export and the server. A project can supply its own favicon file with the favicon_path option. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( favicon_path="your_folder/favicon.svg", ) return config ``` The path must be relative to the project root and point to an existing file. Any common favicon format is supported (.svg, .ico, .png, etc.). favicon_path applies in every mode, including StrictDoc's own development and test server, overriding the built-in favicon there too. SECTION-UG-Path-to-custom-CSS #### 17.1.8. Path to custom CSS MID: 9e1d20127e414cd9aef3ba264bfe1330 UID: SECTION-UG-Path-to-custom-CSS MID: c2f61430b5f34551a2fe8476a21a7225 STATEMENT: A project can supply its own stylesheet with the custom_css_path option, to extend or override StrictDoc's default styles in the HTML export and on the server. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( custom_css_path="your_folder/custom.css", ) return config ``` The path must be relative to the project root and point to an existing file. The referenced CSS file is applied on top of StrictDoc's own stylesheets, so only the rules that need to be changed have to be specified. #### 17.1.9. Include/exclude document paths MID: 593a2abbdaa5470988103c70e87c4cfc MID: 27e5981c451d4ad4938ab622e3cf0be2 STATEMENT: Use include_doc_paths and exclude_doc_paths paths to whitelist/blacklist paths to SDoc documents. In the following example, StrictDoc will look for all files in the input project directory, except all documents in the tests/ folder. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( include_doc_paths=[ "/docs/*.sdoc" ], exclude_doc_paths=[ "/tests/**" ], ) return config ``` The behavior of wildcard symbols * and ** is as follows: - The * expands to any combination of symbols that represent a valid file name, excluding the forward and backward slashes, which limits this wildcard to only match a single directory. - The ** expands to any combination of valid file name symbols, possibly separated by any number of slashes. | **Example** | **Description** | | --- | --- | | /docs/* or /docs/*.sdoc | Match all documents found in the root docs/ folder but not in its subdirectories. | | /docs/** | Match all documents found in the root docs/ folder and all its subdirectories. | | **docs/** | Match all documents found in paths that contain the docs/ path component. | Note See [🔗 20.1. Finding document and source files](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Finding-document-and-source-files) for a description of performance considerations related to file discovery. #### 17.1.10. Include/exclude source files paths MID: 7284798d60a340c2a6369c651d1ee6be MID: 3908f98fab5c47668ba752d0e93033ab STATEMENT: Use include_source_paths and exclude_source_paths to whitelist/blacklist paths to source files when the traceability between requirements and source files feature is enabled. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_features=[ "REQUIREMENT_TO_SOURCE_TRACEABILITY" ], include_source_paths=[ "/src/**" ], exclude_source_paths=[ "/src/tests/**" ], ) return config ``` The behavior of the wildcards is the same as for the include_doc_paths/exclude_doc_paths options. The paths are relative to source_root_path. A pattern like **/*.adb needs at least one folder, so it does not match hello.adb at the top of the source root. Use **.adb to match the files in all folders. Note See [🔗 20.1. Finding document and source files](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Finding-document-and-source-files) for a description of performance considerations related to file discovery. SDOC_UG_CONFIG_FEATURES Incoming links from: [Text node from section "7.3. Mathjax support"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#abdf406fe10847929dd7cb12a030456f) [Text node from section "23. Experimental features"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#5b400736aec54789b2ed3ebcffcf961e) 2 #### 17.1.11. Selecting features MID: b355fc6730d14eb1892ac6a25e47bf59 UID: SDOC_UG_CONFIG_FEATURES MID: f43d8170c44b4d70ada2816fe71caf07 STATEMENT: StrictDoc has optional features and features that are developed with a lower priority. The feature of exporting the SDoc documents to HTML document view is a core feature and is always enabled. The option features allows selecting which additional features should be activated or not. The following is an example of the default configuration. The same features are active/inactive when the option features is not specified. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_title="StrictDoc Documentation", project_features=[ # Stable features that are enabled by default. "TABLE_SCREEN", "TRACEABILITY_SCREEN", "DEEP_TRACEABILITY_SCREEN", # These features are disabled by default. # "REQIF", # "HTML2PDF", # "PROJECT_STATISTICS_SCREEN", # "TRACEABILITY_MATRIX_SCREEN", # "REQUIREMENT_TO_SOURCE_TRACEABILITY" ], ) return config ``` See [🔗 23. Experimental features](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_EXPERIMENTAL_FEATURES) where the experimental features are outlined. ##### 17.1.11.1. Enable all features MID: 39f7752d17c848e4ae9acd53eaf8048b MID: d33880e1740d4d0892852cc8c425f66f STATEMENT: To select all available features, stable and experimental, specify ALL_FEATURES. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_features=[ "ALL_FEATURES" ], ) return config ``` The advantage of this option is that all feature toggles become activated, and all extra screens and buttons are generated and visible. The disadvantage is that StrictDoc spends more time rendering extra screens that might not be needed by a particular user. If ALL_FEATURES is present, all features are activated, regardless of any other features that are also specified or not. ##### 17.1.11.2. Disable all features MID: 35173b0d735a4d4f8c06256d1d4e1f89 MID: 9cf2ac683b7a4e939286146ef00631c1 STATEMENT: To disable all features, specify the features option but leave it empty: ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_features=[ # Nothing specified. ], ) return config ``` #### 17.1.12. Server configuration MID: fc0da01a4a114ddd888a90fd6a29e456 SECTION-UG-Host-and-port Incoming link from: [Text node from section "4.2. Web server"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#1fc9f6f4f84d47439bf6aa3404227ca4) 1 ##### 17.1.12.1. Host and port MID: c520cefdfe3e47ccb1a0ada95ee5c4f0 UID: SECTION-UG-Host-and-port MID: 9943131c688c400b99e2db9ec4854480 STATEMENT: By default, StrictDoc runs the server on 127.0.0.1:5111. Use the [server] section to configure the host and port as follows. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_title='Test project with a host "localhost" and a port 5000', server_host="localhost", server_port=5000, ) return config ``` SECTION-UG-Chunked-documents-threshold ##### 17.1.12.2. Chunked documents threshold MID: 6ebd68891d4a4d518093415cbd6f5f2e UID: SECTION-UG-Chunked-documents-threshold MID: ff77928f09094995acb61af071157431 STATEMENT: When a document contains many nodes, the StrictDoc server can render the document in lazily loaded chunks to speed up the initial page load. The lazy_document_loading_threshold option controls the threshold number of nodes: the chunked rendering is activated for documents that contain more than this number of nodes. The default value is 200. Setting the option to 0 disables the chunked rendering completely. Threshold values below 100 also become the chunk size: the documents are loaded in chunks of min(threshold, 100) nodes. Set the lazy_document_loading_threshold option in strictdoc_config.py to configure this option. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_title="Test project", lazy_document_loading_threshold=100, ) return config ``` SECTION-UG-Compressed-document-chunks Incoming link from: [Text node from section "9. 0.31.0 (2026-11-18)"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_04_release_notes.sdoc.html#95aef4d99b47420082ed3e6c589a5cfc) 1 ##### 17.1.12.3. Compressed document chunks MID: 7c4360866e154a9dbab1fe5b81903a0b UID: SECTION-UG-Compressed-document-chunks MID: f6cdd8ac176542e88b7c9c2b0f728134 STATEMENT: By default, the static HTML export compresses the chunks of a chunked document. StrictDoc writes each chunk to a separate .js chunk file next to the HTML page of the document. Each chunk file stores the chunk HTML gzip-compressed and base64-encoded. As a result, the chunk files are much smaller. The browser decompresses the chunks with DecompressionStream, also when the HTML page opens from file://. To store the chunks as plain HTML strings, set the lazy_document_loading_compress_chunks option to False in strictdoc_config.py. Disable the compression in these cases: - The browser that opens the export does not support DecompressionStream. - The chunk files must stay searchable as text. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_title="Test project", lazy_document_loading_compress_chunks=False, ) return config ``` #### 17.1.13. Custom node prefix MID: 5f4f551fe2061ca8933ae95bd07f547e MID: 8a2e2a2b3f5445f8a1f3d1f0b8a6d0e1 STATEMENT: By default, a node's UID prefix is derived from the document grammar: either the element's PREFIX property, or the document/section prefix a node is nested under. A user can override this behavior for the whole project by registering a custom Python function via ProjectConfig's custom_node_prefix_function argument. The function is called whenever a new node's prefix needs to be determined: by strictdoc manage new, by strictdoc manage auto-uid, and by the web interface's "Add node" actions. It receives the node that a new sibling/child is being created under (or, for manage auto-uid, the existing node that is missing a UID), the node's grammar element, the containing document, the traceability index, and the project config. The function must return either a prefix string, or None to fall back to the default StrictDoc behavior described above. The function must be registered in the StrictDoc Python config file: ``` from typing import Optional, Union from strictdoc.api import ( GrammarElement, ProjectConfig, SDocDocument, SDocNode, TraceabilityIndex, ) def custom_node_prefix( node: Union[SDocNode, SDocDocument], grammar_element: GrammarElement, document: SDocDocument, traceability_index: TraceabilityIndex, project_config: ProjectConfig, ) -> Optional[str]: if document.reserved_uid == "MY_UID": return "MY_UID_PREFIX-" # Revert to the default behavior. return None def create_config() -> ProjectConfig: return ProjectConfig( project_title="My Project", custom_node_prefix_function=custom_node_prefix, ) ``` #### 17.1.14. Custom node UID MID: 2f9c4d6a1b3e4f5c9a7d8e6b0c1a2f3d MID: 7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e STATEMENT: By default, a new node's full UID is the concatenation of its resolved prefix (see "Custom node prefix" above) and the next available number: f"{prefix}{next_number}". A user can override this composition step for the whole project by registering a custom Python function via ProjectConfig's custom_node_uid_function argument, for example to zero-pad the number or use a different separator. The function is called at the same points as custom_node_prefix_function: by strictdoc manage new, by strictdoc manage auto-uid, and by the web interface's "Add node" actions. It receives the already-resolved prefix and next available number, together with the same node/grammar element/document/ traceability index/project config context. The function must return either a UID string, or None to fall back to the default f"{prefix}{next_number}" composition. The function must be registered in the StrictDoc Python config file: ``` from typing import Optional, Union from strictdoc.api import ( GrammarElement, ProjectConfig, SDocDocument, SDocNode, TraceabilityIndex, ) def custom_node_uid( prefix: str, next_number: int, node: Union[SDocNode, SDocDocument], grammar_element: GrammarElement, document: SDocDocument, traceability_index: TraceabilityIndex, project_config: ProjectConfig, ) -> Optional[str]: if document.reserved_uid == "MY_UID": return f"{prefix}{next_number:04d}" # Revert to the default behavior. return None def create_config() -> ProjectConfig: return ProjectConfig( project_title="My Project", custom_node_uid_function=custom_node_uid, ) ``` ### 17.2. Command-line interface options MID: cc720b525adf46849f6117c18c97905e #### 17.2.1. Project title MID: d69f1fe42c754a34a5f360f47d4b4a5b MID: 81d8e1beb5904cb78dfde2712ff3f311 STATEMENT: By default, StrictDoc generates a project tree with a project title "Untitled Project". To specify the project title use the option --project-title. ``` strictdoc export --project-title "My Project" . ``` #### 17.2.2. Parallelization MID: 6ea7b264c142461398e9c8711cfec8d3 MID: f8ff07833ff942dfabdad2412350cd0c STATEMENT: To improve performance for the large document trees (1000+ requirements), StrictDoc parallelizes reading and generation of the documents using process-based parallelization: multiprocessing.Pool and multiprocessing.Queue. Parallelization improves performance but can also complicate understanding behavior of the code if something goes wrong. To disable parallelization use the --no-parallelization option: ``` strictdoc export --no-parallelization docs/ ``` Note Currently, only the generation of HTML documents is parallelized, so this option will only have effect on the HTML export. All other export options are run from the main thread. Reading of the SDoc documents is parallelized for all export options and is disabled with this option as well. ## 18. Python API MID: 8030a2ceb5014b9881529ef39d3c1fb7 MID: 4504bffd6ced4aa78848ee9e03fdd4b7 STATEMENT: At present, StrictDoc lacks a documented public Python API. Nevertheless, users can leverage StrictDoc's internal API to enhance existing functions or create custom import, export, and analysis tools. The architecture of StrictDoc is highly modular, so for each functional block there shall always be a dedicated Python class with a public interface, see [🔗 3. High-level architecture](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_25_design.sdoc.html#SECTION-DD-High-level-architecture). One good example is the SDWriter class, which exercises the complete export of the Python data objects to the SDoc format. Since, the SDoc format is the primary data format of StrictDoc, the SDWriter is quite feature-rich in what it does and covers. The RSTWriter is less powerful because it does not reflect the full data model, but is probably worth a look as well. The strictdoc/formats/reqif folder contains exporter/importer routines for the ReqIF format. There, the core classes from the Python data model, e.g. SDocNode, Section, Document, Grammar, etc. are created or read from and to the ReqIF format. The ManageAutoUIDCLICommand class features a good use of all APIs that one may need to read/update/write back a SDoc document tree: - The TraceabilityIndex is created from a project config. The traceability index is the main class for storing the whole traceability graph in Python objects. It has plenty of methods for reading and writing things from the graph. - The DocumentUIDAnalyzer is an example of how the objects are manipulated in memory. - And finally the final sequence writes the mutated traceability graph back to files using SDWriter. The [tests/integration/examples/python_api](https://github.com/strictdoc-project/strictdoc/tree/main/tests/integration/examples/python_api) folder contains user-requested or community-contributed examples of scripts that use the Python API. For any custom Python API request, for example, a need to do a more advanced data analysis on SDoc data, open a GitHub issue and your specific issue will be handled. ## 19. User plugins MID: 014eacb7e5fc4f82966a32ebedc5e69a MID: 1b399003cf974018ab5e35773b88922e STATEMENT: StrictDoc allows a user to register a Python plugin class which will have its methods/hooks called while StrictDoc runs a given command. The only hook supported at the moment is traceability_index_build_finished, which is called right after StrictDoc has finished reading all input documents and source files, and after it has finished calculating the entire traceability index. The plugin must be registered in the StrictDoc Python config file: ``` import os import sys from strictdoc.api import ProjectConfig sys.path.append(os.path.dirname(__file__)) from user_plugin import UserPlugin def create_config() -> ProjectConfig: config = ProjectConfig( project_title="StrictDoc Documentation", user_plugin=UserPlugin() ) return config ``` The plugin class can be implemented as follows: ``` from strictdoc.api import StrictDocPlugin, TraceabilityIndex class UserPlugin(StrictDocPlugin): def traceability_index_build_finished( self, traceability: TraceabilityIndex ): pass ``` ### 19.1. Custom validations MID: a1738fcf350746388f6b2d51fbce7806 MID: c2eb6745410d414eb883c565c603f0c7 STATEMENT: The StrictDoc plugin feature can be used to implement custom validations specific to a user project. Example: ``` from strictdoc.api import ( SDocDocumentIterator, SDocNode, StrictDocPlugin, TraceabilityIndex, ) class UserPlugin(StrictDocPlugin): def traceability_index_build_finished( self, traceability: TraceabilityIndex ): for document in traceability.document_tree.document_list: assert document.meta is not None document_iterator = SDocDocumentIterator(document) for node, _ in document_iterator.all_content( print_fragments=False, ): # Attach a validation issue to the entire node. traceability.validation_index.add_issue( node, issue="The whole node is really bad.", field=None, subject=f"Node: {node.reserved_title}", ) # Attach a validation issue to a specific field of the node. traceability.validation_index.add_issue( node, issue="UID field is really bad.", field="UID", subject=f"Node: {node.reserved_title}", ) ``` The nodes with validation issues attached will be displayed as follows: ![Validation example](https://strictdoc.readthedocs.io/en/stable/stable/docs/_assets/StrictDoc_UserGuide_ValidationExample.png) Warning This custom validations feature is not yet fully supported in the editable web interface. If a user modifies a given node, its validations may not be updated or re-evaluated correctly. See [https://github.com/strictdoc-project/strictdoc/issues/1229](https://github.com/strictdoc-project/strictdoc/issues/1229) for more details. SECTION-UG-Performance-considerations Incoming link from: [Text node from section "25. Known issues"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#9282f2d7218a4f2e967b6df45b0347ab) 1 ## 20. Performance considerations MID: 31d6e96f4688447d9c0934caa37956fb UID: SECTION-UG-Performance-considerations SECTION-UG-Finding-document-and-source-files Incoming links from: [Text node from section "17.1.9. Include/exclude document paths"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#27e5981c451d4ad4938ab622e3cf0be2) [Text node from section "17.1.10. Include/exclude source files paths"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#3908f98fab5c47668ba752d0e93033ab) 2 ### 20.1. Finding document and source files MID: d6d7c073a4bd4793a8ef58247dceef5f UID: SECTION-UG-Finding-document-and-source-files MID: fbdd39974b224826a2b5c7fd8c0f44d1 STATEMENT: When the number of document and source files grows, StrictDoc has to iterate over the contents of the disk using the filters specified in the configuration file. When searching for information, StrictDoc considers filters such as include/exclude_doc_paths and include/exclude_source_paths, as well as the .gitignore file found in the root project folder. When the number of folders to search and the number of source files grows to thousands or more, StrictDoc has to perform many regular expression matches. This can slow down the documentation generation process if the filters are not optimized well enough. Every rule specified in the search filters in the configuration file or in .gitignore becomes a regular expression that StrictDoc has to evaluate for every folder and file being iterated over. The following guidelines are therefore relevant: - The search filters used should be as precise as possible to help StrictDoc decide as quickly as possible whether it should whitelist or blacklist a given path. - The search is performed using Python's os.walk(<project root>, topdown=True). The search is therefore top-down, which allows exclude filters to be applied at the first point of contact with undesired folders. If an undesired folder is detected, the search does not descend into that folder and entirely skips its contents. - If a folder to be included or excluded is a root-level folder, the search string should start with / to indicate that StrictDoc should apply this rule only to root-level folders, ignoring all other paths as it descends into subdirectories. Example: /strictdoc/foo/ instead of foo. - Similarly, if a folder to be excluded is not at the root level but is known to be a subdirectory of a specific root-level directory, it is better to specify the full path. For example, instead of **/Output/, it is better to specify /tests/integration/**/Output/ to ensure that StrictDoc does not consider directories outside tests/integration. - If a user project produces many cache artifacts using multiple tools, it is recommended to store them all in a single cache folder, for example build/tool1_cache, build/tool2_cache, etc., and configure StrictDoc to ignore only the /build/ folder instead of several separate ones. This reduces the number of lookups StrictDoc has to perform during the search. - When whitelisting paths, it is better to specify paths that are known to contain wildcards in specific locations. For example, use src/**.py and tests/**.py instead of *.py. UG_PORTABILITY_CONSIDERATIONS Incoming links from: [Text node from section "6.2.3. Composite nodes"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#ce69fe89236a4bcfa104a640def4b64a) [Text node from section "6.2.6. DOCUMENT_FROM_FILE – Composing documents from other documents"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#6ed881a7cb8949cab3d1a1836846b716) [Text node from section "25. Known issues"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#9282f2d7218a4f2e967b6df45b0347ab) 3 ## 21. Portability considerations MID: cb5115ac9a6d47a198ceac81c9d49b60 UID: UG_PORTABILITY_CONSIDERATIONS MID: e15260727be84ce394386a4f95c627ae STATEMENT: Note **TL;DR**: The following topic of portability becomes relevant if documentation created with StrictDoc has to be exported to another tool and especially if the other tool has to export the content back to StrictDoc. Writing custom export/import generators may be needed to enable a full interoperability when the less portable features are used. The portability of documentation, particularly when it involves requirements, shares similarities to the portability of programming languages. StrictDoc has several features that are useful but they can also limit the interoperability of the documentation/requirements when the content is exchanged with other tools. The following is a list of features that are considered less portable when it comes to interfacing with other tools through the existing export/import interfaces: - [🔗 6.2.6. DOCUMENT_FROM_FILE – Composing documents from other documents](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#UG_COMPOSABLE_DOCUMENTS). Composing documents from other documents is a useful feature but it may not be directly supported by other tools. When exporting to JSON or ReqIF, StrictDoc by default does not export included documents but only the including documents. - [🔗 6.2.3. Composite nodes](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#UG_COMPOSITE_NODE). A Composite Requirement is a useful concept which is natively supported by StrictDoc but it may be supported less by other tools. - [🔗 6.2.4.3. LEVEL](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#UG_NODE_WITHOUT_A_LEVEL). Table of contents hierarchy where some nodes do not have TOC levels (or have custom TOC levels) can cause problems when exporting/importing documentation content if an interfacing tool does not support custom TOC nodes. Note It is easier to extend StrictDoc to produce a format supported by a given tool than it is to make the other tool export a 100%-identical content back to StrictDoc. If there is a need to interface with a tool X and something is missing in StrictDoc, please reach out to the developers (see [🔗 1.1. Contact the developers](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_CONTACT)). ## 22. Interoperability with other tools MID: d49d64a25f654d0c9b39023e87e5fa19 SECTION-UG-Doxygen Incoming link from: [Text node from section "11.2. Linking source code to requirements"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#c787c538cc0a422fb2898b525ec1006d) 1 ### 22.1. Doxygen MID: dc83f93c820944b6b04c0923a7ad7e69 UID: SECTION-UG-Doxygen MID: a8664547ac7e41399d7d8d263869abc6 STATEMENT: HTML documentation generated by StrictDoc can be integrated with Doxygen documentation. Doxygen includes a TAGFILE feature that allows linking to external documentation. This tagfile is in XML format and looks like this: ``` <?xml version='1.0' encoding='UTF-8' standalone='yes' ?> <tagfile doxygen_version="1.9.8"> <compound kind="file"> <name>REQ-1</name> <filename>strictdocfolder/mystrictdocreq.sdoc.html#REQ-1</filename> </compound> </tagfile> ``` StrictDoc automatically generates a Doxygen tagfile containing the requirements using the export command: ``` strictdoc export . --formats=html,doxygen ``` When a requirement is referenced in a source code comment block with the command \ref REQ-1, Doxygen includes a link to the corresponding <filename/> in the output. The location of the StrictDoc export can be specified in the TAGFILE field, either as a relative path, e.g., TAGFILES = strictdoc.tag=../../strictdoc, or as an absolute URL, e.g., TAGFILES = strictdoc.tag=http://example.com/strictdoc. To make the StrictDoc @relation keyword work with Doxygen, an alias has to be created: ``` ALIASES += relation{2}="\ref \1" ``` resulting in the following syntax to be recognized by Doxygen: @relation{REQ-1, scope=function}. Relevant Doxygen documentation: - [Linking to external documentation](https://www.doxygen.nl/manual/external.html) - [TAGFILES](https://www.doxygen.nl/manual/config.html#cfg_tagfiles) ### 22.2. Valispace MID: 1296f265cdd948d8a5c02fbfc1cc4065 MID: 5fe39dedfa4640d2bd7127ff23b0e3de STATEMENT: Valispace provides a Python API, including an example script for exporting all project requirements in JSON format. See [Examples: Get a complete project requirements tree](https://github.com/valispace/ValispacePythonAPI/pull/22). The GetAllProjectRequirementsTree.py script can be used to create a converter that generates SDoc text files customized to the specifics of the project. SDOC_UG_EXPERIMENTAL_FEATURES Incoming link from: [Text node from section "17.1.11. Selecting features"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#f43d8170c44b4d70ada2816fe71caf07) 1 ## 23. Experimental features MID: e3596b4fb0804ac28a8bb3d06bd81953 UID: SDOC_UG_EXPERIMENTAL_FEATURES MID: 5b400736aec54789b2ed3ebcffcf961e STATEMENT: At any point in time, StrictDoc supports features that are still experimental. These features are either not fully developed or their testing has not been completed yet. A feature is considered stable when all its known edge cases have been covered and enough users report that they have used and tested this feature. See also [🔗 17.1.11. Selecting features](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SDOC_UG_CONFIG_FEATURES) for general instructions. SECTION-UG-Markdown-support Incoming link from: [Text node from section "1. Introduction"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#27023bf63c414fd998437961c77a0e2e) 1 ### 23.1. Markdown support (experimental) MID: f32e122437ba4f6193d9eac3b8eb8abd UID: SECTION-UG-Markdown-support MID: 5ca22eb4638e4b13867a88176b217ce0 STATEMENT: StrictDoc supports Markdown as an input and output format for traceable documents. Markdown documents can contain sections, requirements, custom node types, metadata, and traceability relations. This section provides a short introduction. For custom node types, fields, grammars, and relations, see [🔗 Markdown Specification](https://strictdoc.readthedocs.io/en/stable/stable/spec/Markdown.md.html#SDOC_MARKDOWN_SPEC). **1. Minimal example:** ``` # Document example ## Section example ### Requirement example **UID**: REQ-1 System A shall do B. ``` In the example above, the line System A shall do B. is implicitly converted to a requirement statement. **2. Example with relations and all explicit content fields:** ``` # Requirements specification ## Section A This is a section with two requirements. ### Requirement **UID**: REQ-1 \ **Status**: Active **Statement**: The system shall show a message. **Rationale**: Users need feedback. ### Requirement **UID**: REQ-2 \ **Status**: Active \ **Relations**: - **Type**: Parent \ **ID**: REQ-1 **Statement**: The system shall show "Hello". **Rationale**: This is a simple example. ``` Note The backward slashes are needed to ensure that, when browsing in non-StrictDoc Markdown browsers, the meta fields are rendered close to each other, forming a meta information block. #### 23.1.1. PREFIX MID: 02948e1a50634a3ba993500500380c9e MID: eb5d29a4dc144f0587f25a2bb7d0a420 STATEMENT: The PREFIX meta field controls the prefix used when auto-generating UIDs. It can be set at the document level or at the section level. See [🔗 9.1. Automatic assignment of requirements UID](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Automatic-assignment-of-requirements-UID). **1. Document-level PREFIX:** The PREFIX field is placed in the H1 meta block, immediately after the document title. ``` # Requirements specification **PREFIX**: MYDOC- ## Section ### Requirement **UID**: MYDOC-001 System A shall do B. ``` **2. Section-level PREFIX:** A section can declare its own prefix by using the **TYPE**: SECTION meta field together with **PREFIX**. The section-level prefix overrides the document-level prefix for all requirements within that section. ``` # Requirements specification ## Chapter 2 **TYPE**: SECTION \ **PREFIX**: LEVEL2-REQ- ### Requirement **UID**: LEVEL2-REQ-001 System A shall do B. ``` SECTION-UG-Markdown-front-matter #### 23.1.2. YAML front matter MID: f31d40e0cd834df68d7c691dfb55e09d UID: SECTION-UG-Markdown-front-matter MID: e25de1cbe71a49778d30824814cb4b72 STATEMENT: A Markdown document can store its document metadata in a YAML front matter block, in the metadata block after the H1 heading, or in both. The front matter starts on the first line of the file and is enclosed in two --- lines. ``` --- UID: DOC-1 Version: 1.10 name: example-writing-guide description: Rules for writing short documentation. --- # Example writing guide ## Rule of thumb **UID**: RULE-1 Make documentation useful. ``` StrictDoc reads the front matter keys the same way as the keys of the H1 metadata block: - Grammar attaches a grammar file or a grammar alias. - UID, Version, Date, Classification, and Prefix set the matching document options. These reserved keys are case-sensitive. - Any other key, such as name and description in the example above, becomes custom document metadata. The document title is always the text of the H1 heading. The front matter has the following constraints: - The YAML must be a mapping of unique keys to single values. StrictDoc rejects lists and nested mappings. - StrictDoc reads all values as text. For example, 1.10 stays 1.10, and true stays true. - A key must not be in both the front matter and the H1 metadata block. **Metadata placement on write** StrictDoc writes a Markdown document back with strictdoc format and after an edit in the web interface. StrictDoc then places each metadata field according to the source document: - No front matter: all fields go to the H1 metadata block. - Front matter and no H1 metadata block: all fields go to the front matter. - Front matter and an H1 metadata block: the reserved fields go to the H1 metadata block, also a reserved field from the front matter. Each custom field goes back to the place it came from. A new custom field goes to the front matter. The last case suits a document that other tools also read. For example, the front matter holds the name and description of an agent skill, and the H1 metadata block holds the StrictDoc fields. In each place, the reserved fields come first, in the order Grammar, UID, Version, Date, Classification, Prefix. The custom fields follow in their original order. The reserved keys keep their capitalization, for example Version. SECTION-UG-Markdown-deep-headings #### 23.1.3. Deep headings (more than six levels) MID: 3f33a1441f8140ba886ff91371197503 UID: SECTION-UG-Markdown-deep-headings MID: 299c3572be2d4e5c9d06b2ce327d377b STATEMENT: CommonMark recognizes headings with at most six # characters, so a Markdown document can normally nest sections only five levels below the document title. SDoc documents, however, support arbitrary nesting depth. To allow deeply nested documents to round-trip through the Markdown format, StrictDoc deviates from CommonMark on this point: the Markdown reader accepts headings with seven or more # characters, following the precedent of Pandoc's Markdown reader, and the Markdown writer emits such headings for nodes nested deeper than six levels. **Example of a requirement nested seven levels below the document title:** ``` # Deep headings example ## Level 1 ### Level 2 #### Level 3 ##### Level 4 ###### Level 5 ####### Level 6 ######## Deep requirement **UID**: REQ-DEEP-1 **Statement**: Statement nested seven levels below the document. ``` Note Headings deeper than six levels are a non-CommonMark extension: other Markdown tools, such as GitHub or VS Code, render seven or more # characters as plain paragraph text. Documents that must remain fully portable to such tools should not nest sections deeper than six levels. SECTION-UG-Search-and-filtering Incoming link from: [9.1.1. Query engine and search screen](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-7) 1 ### 23.2. Search and filtering MID: 72fdb23051184714ab32e22859504a77 UID: SECTION-UG-Search-and-filtering MID: de584af947a445e5bcc782bab6a93baf STATEMENT: StrictDoc supports search and filtering of document content. However, this feature has not been extensively tested and is hidden behind a feature flag. To activate it, enable the corresponding setting in the strictdoc_config.py configuration file: ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_features=[ "SEARCH" ], ) return config ``` The web interface includes the Search screen, designed for conducting queries against a document tree. The command-line interface supports filtering of requirements and sections through the export commands. #### 23.2.1. Query engine MID: f2d766a310ef41959b0c6d581d042420 MID: 29ffc3e91d8045589b0837f647286128 STATEMENT: The syntax of the search query is inspired by Python, utilizing a fixed grammar that converts search queries into corresponding Python expressions. Important rules: - Node properties and functions are accessed through node. or node["FIELD"] expressions. - and and or expressions must be grouped using round brackets. - Only double quotes are accepted for strings. - For text fields, "text" in node["FIELD"] checks substring membership. The quantified forms any([...]) in node["FIELD"], all([...]) in node["FIELD"], and none([...]) in node["FIELD"] apply the same substring check to each listed string. - For node["TAGS"], quantified list membership checks exact comma-space-separated tag values. | **Query** | **Description** | | --- | --- | | node.is_requirement | Find all requirements. | | node.is_section | Find all sections. | | node.is_root | Find all requirements or sections from documents with ROOT: True. See [🔗 6.2.1. DOCUMENT](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Document) for the description of the ROOT option. | | (node.is_requirement and "System" in node["TITLE"]) | Find all requirements with a TITLE that contains "System". | | (node.is_requirement and node.has_parent_requirements) | Find all requirements which have parent requirements. | | (node.is_requirement and node.has_child_requirements) | Find all requirements which have child requirements. | | any(["tag_a", "tag_b"]) in node["TAGS"] | Find all nodes that have at least one of the listed tags. | | all(["tag_a", "tag_b"]) in node["TAGS"] | Find all nodes that have every listed tag. | | none(["excluded_a", "excluded_b"]) in node["TAGS"] | Find all nodes that have none of the listed tags. | #### 23.2.2. Filtering content MID: 2da071ad45054d168a5ae2982266fb77 MID: d52d86750ad54ce1b3263ebb092451c0 STATEMENT: The export command-line interface command supports filtering documentation content with the --filter-nodes option. The option is based on the Query Engine, so the same rules that are valid for Search also apply for filtering. When a filter is applied, only the whitelisted nodes will be exported. Example: ``` strictdoc export . --filter-nodes '"System" in node["TITLE"]' ``` ``` strictdoc export . --filter-nodes 'any(["tag_a", "tag_b"]) in node["TAGS"]' ``` ### 23.3. Document tree map screen MID: 875c097b4da348938ed71de4b8e8e73b MID: 36067f1c73c545fea0b2408b32ee8a9a STATEMENT: The Document Tree Map screen, or simply Tree Map, provides an interactive visualization of the document tree and of requirements coverage by source files and tests. The screen renders three maps: the complete document tree, requirements coverage by source files, and requirements coverage by tests. A node's area represents its weight, and its color represents the coverage value for the selected map. Hold Shift over a node to see its title, MID, and UID. The feature can be activated as follows: ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_title="My project", project_features=[ "TREE_MAP_SCREEN" ], ) return config ``` The feature has experimental status because it has only been tested against StrictDoc's own documentation. Several questions still remain to be answered: - How to allow users to customize this screen with their own additional visualizations. - How to allow users to customize rules for color-coding the document nodes. - How should the traceability mechanics work when there are multiple levels of requirements and a given requirement can reference either source files or child requirements. SECTION-UG-drawio-diagram-editor ### 23.4. draw.io diagram editor MID: dda985df58304ee591086108ae15cd17 UID: SECTION-UG-drawio-diagram-editor MID: 1bd0d0fcee7d46209eb3b15f195507c4 STATEMENT: In the Web UI, multiline fields with RST or Markdown markup have a diagram editor. The editor opens the [draw.io](https://www.drawio.com/) editor in a modal window. You can create a diagram, edit a diagram, or draw on an image of the project, for example add arrows and labels to a screenshot. The feature can be activated as follows: ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_title="My project", project_features=[ "DRAWIO" ], ) return config ``` **Diagram files** A diagram is an image with the draw.io diagram embedded in it. The browser shows the file as an image, and draw.io opens the same file as an editable diagram. The editor saves a diagram as two files with one name: - <name>.drawio.svg: the main file. - <name>.drawio.png: a copy for outputs that cannot show SVG, such as LaTeX. Both files hold the diagram data, so you can also edit either file in the draw.io desktop application. On each save, the editor writes both files. A diagram with only one of the files gets the missing file on the next save. **Highlights in the field** The field highlights each image reference that the editor can open: the diagrams and the other images of the project. The reference that holds the caret has a stronger highlight. **Creating a diagram** Open the insert menu on an empty line and select **Diagram**. The header of the modal has the name of the new diagram, which you can change. The editor saves the diagram into the assets folder of the node, the same folder as uploaded images, and inserts a reference: - RST: .. image:: ./_assets/<node folder>/<name>.drawio.*. The wildcard lets each output take its format, see "Wildcard image paths for RST/Sphinx export". - Markdown: ![](./_assets/<node folder>/<name>.drawio.svg). A new diagram never overwrites a file. If the name is taken, the modal shows an error, and the drawing stays in the editor. **Editing a diagram** When the caret is in an image reference whose path ends with .drawio.svg, .drawio.png, or .drawio.*, the **Edit diagram** button next to the field opens the diagram. Saving writes the files in place, and the reference stays as it is. A diagram that several nodes show changes for all of them. **Drawing on an image** For any other image of the project, the button is **Draw on image**. The editor opens a new diagram with the image as a locked shape, so the image does not move while you draw. To move or resize the image, unlock it in draw.io with **Arrange > Unlock**. When you save, the editor creates a new diagram next to the original image and names it after the image. The reference in the field changes to the new diagram. The original image file stays in its place, unchanged. **Closing the editor** To close the editor without saving, use the **Exit** button of draw.io or the **Close** button of the modal. The Escape key does not close the modal, so a key press cannot lose a drawing. **Where the draw.io editor comes from** By default, the editor loads the public draw.io editor from https://embed.diagrams.net, which needs an internet connection. The diagram data stays in the browser and the StrictDoc server. The project configuration can choose another source: - drawio_url: the address of another draw.io editor, for example one hosted in a company network. - drawio_editor="local": StrictDoc downloads the draw.io editor once and serves it itself. The editor then works without the internet. - drawio_path: StrictDoc serves a draw.io editor that you provide, for a network without access to GitHub. ``` config = ProjectConfig( project_features=["DRAWIO"], drawio_url="https://drawio.example.com/", ) ``` With drawio_editor="local", StrictDoc downloads the draw.war file of the draw.io version that it is tested with from the draw.io releases on GitHub, about 51 MB, on the first start of the server. StrictDoc checks the checksum of the file and unpacks it into its cache, about 145 MB. The next starts use the unpacked copy. If the download fails, the server starts without the diagram editor and prints the error. ``` config = ProjectConfig( project_features=["DRAWIO"], drawio_editor="local", ) ``` With drawio_path, download draw.war from [https://github.com/jgraph/drawio/releases](https://github.com/jgraph/drawio/releases) yourself, put it into the project or another folder, and give its path. The path can also name a folder unpacked from draw.war. StrictDoc does not read the files of such a folder as documents. ``` config = ProjectConfig( project_features=["DRAWIO"], drawio_path="tools/draw.war", ) ``` drawio_url cannot be used together with drawio_editor="local" or drawio_path. The diagram editor works only with the StrictDoc web server. The static HTML export shows the diagrams as ordinary images. SECTION-UG-Diff-changelog-screen Incoming link from: [11.1.1. Documentation diff/changelog](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-12) 1 ### 23.5. Diff/changelog screen MID: aa7ebc36cd2947ac9aa293d6c76d8848 UID: SECTION-UG-Diff-changelog-screen MID: 131a7392a33f4225a62539dd173a920b STATEMENT: The "Git Diff/Changelog" experimental feature in StrictDoc allows users to track changes between different versions of requirement documents. This feature provides a visual diff by highlighting what content has been added, removed, or modified within the SDoc files, using a style similar to Git diffs. It helps in maintaining version history, ensuring that changes are traceable, and supports auditing by showing how requirements evolve over time. To activate the Diff/Changelog screen, add/edit the strictdoc_config.py config file in the root of your repository with documentation content. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_title="My project", project_features=[ "DIFF" ], ) return config ``` With the feature enabled, the editable web server interface displays the corresponding Diff/Changelog screen, where users can select Git revisions to compare for change tracking. To use the feature with a command-line interface: ``` strictdoc export . --generate-diff-git="HEAD^..HEAD" ``` Robust MID-based change tracking For optimal results when using the Diff/Changelog feature in a StrictDoc-based project, it is strongly recommended to enable Machine Identifiers (MIDs) for all project artifacts, such as TEXT, REQUIREMENT, and others. Without MIDs, StrictDoc relies on change tracking based on node UIDs, which is less reliable due to at least the following two issues: 1. The need to maintain UIDs for sections and text nodes, not only for requirements. 2. Possible changes to node UIDs. If a node UID changes, for example due to a change in project conventions, StrictDoc cannot reliably determine whether the node has been modified or relocated in later versions of the documentation tree. For more details, see [🔗 6.2.4.1. MID – Machine identifier](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#SECTION-UG-Machine-identifiers-MID). SECTION-UG-HTML2PDF-document-generator Incoming links from: [Text node from section "8.3. PDF export via Sphinx/LaTeX"](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_01_user_guide.sdoc.html#58595abe6ff148afbb45e2b6adc25110) [8.1.1. Export to PDF](https://strictdoc.readthedocs.io/en/stable/stable/docs/strictdoc_02_feature_map.sdoc.html#SDOC-FEAT-10) 2 ### 23.6. HTML2PDF document generator MID: 0a4573d025f14e61b84aad14349d42f4 UID: SECTION-UG-HTML2PDF-document-generator MID: 6e610b9a381f4b5d9d26004dd286e001 STATEMENT: StrictDoc offers an experimental feature for converting HTML documents into PDF files. This feature aims to deliver a good PDF printing experience without the necessity of installing more sophisticated printing systems like LaTeX. There are three methods of PDF printing available: 1. Through the command-line interface with the strictdoc export --formats=html2pdf ... command. 2. Within the web interface by clicking the 'Export to PDF' button. 3. Also in the web interface, by navigating to a 'PDF' view of a document and using the browser's built-in Print function. The first two methods require the Chrome browser and chromedriver to be installed on the user's computer. StrictDoc downloads chromedriver on demand by default, or uses a pre installed executable if strictdoc export --chromedriver=/path/to/chromedriver or the equivalent strictdoc_config.py option is given. StrictDoc keeps the downloaded chromedriver in a per-user cache folder, so that a new output folder does not download it again: - Linux: $XDG_CACHE_HOME/strictdoc or ~/.cache/strictdoc - Windows: %LOCALAPPDATA%\strictdoc\cache - macOS: ~/Library/Caches/strictdoc If the dir_for_sdoc_cache option or the STRICTDOC_CACHE_DIR environment variable sets a cache folder, StrictDoc keeps chromedriver in that folder instead. By default, StrictDoc attempts to detect an existing Chrome/Chromium installation. If Chrome is installed in a non-standard location, its binary can be specified explicitly with strictdoc export --chrome-binary=/path/to/chrome or the equivalent strictdoc_config.py option. When printing from the command line (the first method), you can use the --generate-bundle-document option to have StrictDoc generate a single PDF document that bundles together all individual PDFs. The bundle document gets the document version/date information from Git by default which can be controlled in the strictdoc_config.py config (the default values are shown): ``` bundle_document_version = "@GIT_VERSION (Git branch: @GIT_BRANCH)" bundle_document_date = "@GIT_COMMIT_DATETIME" ``` To disable bundle document version/date automatic generation, set bundle_document_version/bundle_document_date to empty strings or use any custom values. The third method, the PDF screen, presents a version of the document that is optimized for browser printing. This approach allows for the creation of neatly formatted PDF documents or directly printed documents. Although this method is compatible with any browser, Chrome is recommended for the best printing results. Unlike Firefox and Safari, Chrome maintains the document's internal hyperlinks in the printed PDF. To activate the HTML2PDF screen in the web interface, add/edit the strictdoc_config.py config file in the root of your repository with documentation content. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_title="My project", project_features=[ "HTML2PDF" ], ) return config ``` This feature is not enabled by default because the implementation has not been completed yet. The underlying JavaScript library is being improved with respect to how the SDoc HTML content is split between pages, in particular the splitting of HTML <table> tags is being worked out. #### 23.6.1. Forcing a page break for each node MID: 2f3f0488d9564d43a7fdb6f071b1cae9 MID: 202f6fffba9f4000a95cd69933839fc3 STATEMENT: The html2pdf_forced_page_break_nodes allows specifying which nodes should always start on a new page when printed to PDF using the HTML2PDF feature. It is especially useful for documents that contain very large, descriptive requirement nodes with a lot of text. In such cases, starting each node on a new page helps avoid having the beginning of a node lost in the middle of a page. Example of strictdoc_config.py: ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_features=[ "HTML2PDF", ], html2pdf_forced_page_break_nodes=[ "REQUIREMENT" ] ) return config ``` ### 23.7. Test report integration MID: 74291dc6cfae47d2bae33066024f3807 MID: 07e78a4847554fbd87c44d7b11133f68 STATEMENT: StrictDoc can read test report files from several testing tools as SDoc content, which allows establishing traceability between requirements, test cases, and test results. To enable traceability for imported test reports, enable requirement-to-source traceability. It is recommended to provide a dedicated folder for test report XML files to not mix human-written SDoc content and auto-generated test reports. ``` from strictdoc.core.project_config import ProjectConfig def create_config() -> ProjectConfig: config = ProjectConfig( project_features=[ "REQUIREMENT_TO_SOURCE_TRACEABILITY", ], include_doc_paths=[ "/docs/**", # A dedicated folder where StrictDoc could find JUnit XML. "/reports/**", ], ) return config ``` #### 23.7.1. JUnit XML MID: e9c94abacb12425980aec8ed7ee752cb MID: eba63ebd45624139a8773cf42fe7d670 STATEMENT: JUnit XML format is mostly identical between different tools that produce it but there are subtle differences that must be handled case by case. StrictDoc supports several JUnit XML flavors. To be discovered by StrictDoc, the XML files must have one of the following extensions: | Tool | Extension | | --- | --- | | Pytest | .pytest.junit.xml | | CTest | .ctest.junit.xml | | Google Test | .gtest.junit.xml | | LLVM Integrated Tester (LIT) | .lit.junit.xml | | cargo-nextest | .nextest.junit.xml | Note After the existing JUnit XML flavors have been implemented, it should be easy to add more tools in case their output differs. Warning The JUnit XML feature's status is experimental. The functionality has been implemented and passes basic integration tests but it has not received enough testing by the users. StrictDoc's own documentation is already using this feature and the JUnit XML traceability will be part of StrictDoc's own qualification package. It is expected that the JUnit XML will become a stable feature by no late than 2025 Q4. #### 23.7.2. LLVM Integrated Tester JUnit XML specifics MID: 06d9dbbeca204f5e8d0042e142b615bd

---

### Tela de Estatísticas do Projeto *(seção sem cabeçalho no original)*

- **MID (Texto):** `2fefc893de83432fa852886cc3a05fea`

A tela de estatísticas do projeto exibe informações úteis sobre um projeto de documentação, bem como algumas estatísticas baseadas em requisitos.

Para ativar a tela de estatísticas do projeto, adicione ou edite o arquivo de configuração `strictdoc_config.py` na raiz do seu repositório com conteúdo de documentação:

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_title="My project",
        project_features=[
            "PROJECT_STATISTICS_SCREEN"
        ],
    )
    return config
```

Este recurso não vem habilitado por padrão porque ainda não passou por testes suficientes pelos usuários. O aspecto específico que requer testes extensivos está relacionado à interação do StrictDoc com o Git para recuperar informações de commit. Ainda restam certos casos de borda não examinados e preocupações de portabilidade, por exemplo: testes no Windows, testes em projetos sem controle de versão Git e execução do StrictDoc fora da pasta raiz do projeto.

### 14.1. Gerador de estatísticas customizado fornecido pelo usuário (experimental)

- **MID:** `aa84a8c59a904c9dbb1052b1bff169bf`
- **MID:** `7cf15de69efc46a5abe6b6fc786e4b71`

O StrictDoc permite que usuários escrevam seus próprios geradores de estatísticas customizados. Para conectar um gerador customizado, adicione-o ao arquivo de configuração `strictdoc_config.py` da seguinte forma:

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_title="StrictDoc Documentation",
        statistics_generator="custom_statistics.CustomStatisticsGenerator",
    )
    return config
```

O caminho especificado pela variável de configuração deve ser um caminho válido para um arquivo Python, e o último componente deve referenciar uma classe existente de gerador de estatísticas. O StrictDoc adiciona automaticamente o caminho de entrada dos documentos aos seus caminhos de busca do Python, portanto o caminho especificado deve ser localizável de forma relativa ao diretório onde os documentos SDoc são lidos.

Um gerador de estatísticas é uma classe que itera sobre o índice de rastreabilidade (`traceability index`), coleta e calcula estatísticas relevantes sobre o grafo de rastreabilidade e armazena os resultados como uma lista de objetos `Metric` e `MetricSection`.

> [!NOTE]
> O gerador de estatísticas integrado do StrictDoc é um bom exemplo de como implementar um gerador customizado. Consulte o código-fonte do [SDocStatisticsGenerator no GitHub][1].

---

## 15. Ferramenta de diagramação e gráficos Mermaid

- **MID:** `61b3fa2fc31140ae95ae1a651cb18355`
- **MID:** `6a4e4467a5c0451ea8291fd94309d525`

A ferramenta Mermaid permite criar diagramas dentro da marcação StrictDoc/RST da seguinte forma:

```rst
[TEXT]
STATEMENT: >>>
.. raw:: html

    <pre class="mermaid">
    graph TD
        A[Enter Chart Definition] --> B(Preview)
        B --> C{decide}
        C --> D[Keep]
        C --> E[Edit Definition]
        E --> B
        D --> F[Save Image and Code]
        F --> B
    </pre>
<<<
```

O Mermaid vem habilitado por padrão. Nenhuma configuração é necessária para utilizar diagramas Mermaid.

---

## 16. Ferramenta de diagramação PlantUML

- **MID:** `241e0e27e1c74262a97a9aaaefda6064`
- **MID:** `6bd707bcbc2b4e77b65a8d7d02607daa`

Diagramas PlantUML podem ser criados dentro da marcação StrictDoc/RST da seguinte forma:

```rst
[TEXT]
STATEMENT: >>>
.. raw:: html

    <pre class="plantuml">
    @startuml
    Alice -> Bob: Hello
    @enduml
    </pre>
<<<
```

Documentos Markdown podem utilizar, em vez disso, um bloco de código cercado marcado como `plantuml`:

~~~markdown
```plantuml
@startuml
Alice -> Bob: Hello
@enduml
```
~~~

Assim como o Mermaid, os diagramas PlantUML são renderizados inteiramente no navegador utilizando uma cópia embarcada (*vendored*) da engine PlantUML: o código-fonte do diagrama nunca sai da máquina que está visualizando o documento. O PlantUML vem habilitado por padrão. Nenhuma configuração é necessária para utilizar diagramas PlantUML.

---

## 17. Configuração

- **MID:** `17a8adb92c8d4e7992e869355e73912d`
- **MID:** `1b42e7a029f5452abbf1fe35411f8e3d`

> [!WARNING]
> O StrictDoc está migrando de TOML para Python nos seus arquivos de configuração; consulte a nota de migração em [Seção 26.3 — Migrando a configuração do StrictDoc: Python substitui TOML (2025 Q4)][2]. Assim que a nova sintaxe de configuração em Python tiver sido suficientemente testada, o uso de TOML passará a emitir avisos de descontinuação (*deprecation warnings*). A remoção do suporte a TOML está prevista para ocorrer em 2026-Q1.

### 17.1. Configuração em nível de projeto

- **UID:** `SDOC_UG_OPTIONS_PROJECT_LEVEL`
- **MID:** `05f82bdf26f141738d2f511133633a2d`
- **MID:** `6449098df878484fbe8aed8a8b0e9a97`
- **Links recebidos (2):**
  - [Nó de texto da seção 11 — Rastreabilidade entre requisitos e código-fonte][3]
  - [Seção 13.1.1 — Configuração de projeto no Mapa de Recursos][4]

O StrictDoc suporta a leitura de configuração a partir de um arquivo Python. O arquivo deve se chamar `strictdoc_config.py` e deve ser armazenado na mesma pasta fornecida como caminho para os documentos SDoc. Por exemplo, executar `strictdoc export .` fará com que o StrictDoc reconheça o arquivo de configuração caso ele esteja armazenado no diretório atual.

#### 17.1.1. Título do projeto

- **MID:** `3671119d6a304d0b80c63f7e31faee88`
- **MID:** `12501275599f4d7a954892e1a56778b9`

Esta opção especifica o título de um projeto.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_title="StrictDoc Documentation",
    )
    return config
```

#### 17.1.2. Caminho para assets

- **MID:** `22741629bf054d6784faf541393e90d0`
- **MID:** `7d1102cda98c4ea18c6e646b73511097`

Por padrão, o StrictDoc copia seus arquivos CSS, JS e outros *assets* para uma pasta `_static` dentro do diretório de saída HTML. Em alguns casos, é desejável alterar o nome da pasta. Por exemplo, o motor de sites estáticos do GitHub Pages espera encontrar os *assets* na pasta `assets`. A opção `html_assets_strictdoc_dir` (configurada via `dir_for_sdoc_assets`) permite alterar o nome da pasta de *assets*:

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        dir_for_sdoc_assets="assets",
    )
    return config
```

#### 17.1.3. Caminho para o diretório de cache

- **UID:** `SECTION-UG-Path-to-cache-dir`
- **MID:** `9fbabb0a6d0e46648f58ba7245776bd9`
- **MID:** `e94e9762cc0e4e1eafe57d0d9e03eb5b`
- **Links recebidos (1):**
  - [Nó de texto da seção 1 — Problemas de cache (Troubleshooting)][5]

O StrictDoc utiliza cache ao ler e gravar artefatos. Por padrão, todos os arquivos de cache são armazenados no diretório `output/_cache`. Se um diretório de saída customizado for especificado, o cache será colocado no subdiretório `_cache` dentro desse diretório de saída. É possível sobrescrever o local padrão do cache usando a opção `cache_dir` (configurada via `dir_for_sdoc_cache`) no arquivo de configuração. Por exemplo, definir o valor como `./output/build` armazenará os arquivos de cache nesse local.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        dir_for_sdoc_cache="./strictdoc_cache",
    )
    return config
```

Um valor reservado para este parâmetro é `$TMPDIR`, que faz com que o StrictDoc gere arquivos temporários no diretório temporário do sistema operacional dentro da pasta `strictdoc_cache`. Consulte a [Seção 8 — Caching de artefatos no documento de design][6] para uma visão geral de como o cache funciona.

#### 17.1.4. Caminho para a raiz do código-fonte

- **MID:** `2c54380e174e42b6ba8eff74173ceb0f`
- **MID:** `be42ecf5c8a84fc3bca0b73ea50647de`

Quando o recurso `REQUIREMENT_TO_SOURCE_TRACEABILITY` está ativado, o StrictDoc procura arquivos de código-fonte no diretório a partir do qual o programa `strictdoc` é executado. Esse comportamento pode ser alterado com a opção `source_root_path`.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_features=[
            "REQUIREMENT_TO_SOURCE_TRACEABILITY",
        ],
        source_root_path="source_root/",
    )
    return config
```

A opção `source_root_path` suporta caminhos relativos, por exemplo, `../source_root/`.

#### 17.1.5. Largura de linha do documento

- **MID:** `1ad7ea8831fa4a779d0e5837fb034222`
- **MID:** `6f7162b49f78452ba7aa07930db4b568`

A opção `document_line_width` define a largura máxima de linha para o conteúdo do documento. Quando configurada, os escritores SDoc e Markdown quebram automaticamente parágrafos longos de texto no número configurado de colunas sempre que um documento é salvo. Isso afeta tanto o comando `strictdoc format` quanto as operações de salvamento do servidor web. O valor mínimo aceito é `80`.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        document_line_width=80,
    )
    return config
```

Conteúdos estruturados nunca sofrem quebra automática de linha: listas com marcadores, listas numeradas, blocos indentados (código), diretivas RST (`.. code::`, etc.) e blocos de código cercados em Markdown são preservados como estão.

#### 17.1.6. Caminho para template HTML2PDF customizado

- **UID:** `SECTION-UG-Path-to-custom-HTML2PDF-template`
- **MID:** `499fa0144cbd48c687ba0d5f9f7cb846`
- **MID:** `225dc4d22c084a67ae049fca1098bc1a`
- **Links recebidos (1):**
  - [Nó de texto da seção 6.2.1.2 — Metadados Adicionais][7]

O StrictDoc utiliza um template padrão interno ao exportar documentos no formato PDF. Se a capa, o cabeçalho ou o rodapé precisarem ser customizados, é possível fornecer um template customizado com a opção `html2pdf_template`.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        html2pdf_template="assets/template/index.jinja",
        project_features=[
            "HTML2PDF",
        ],
    )
    return config
```

Quando especificado, o template fornecido sobrescreve o template padrão interno. O caminho pode ser absoluto ou relativo à raiz do projeto.

> [!NOTE]
> Um exemplo de template pode ser encontrado no [diretório de template HTML2PDF customizado no GitHub][8].

#### 17.1.7. Caminho para favicon customizado

- **UID:** `SECTION-UG-Path-to-custom-favicon`
- **MID:** `92780916709f45f297bc5287261ddbbd`
- **MID:** `2e900240190f4d06b7abc2f0b33d4070`

Por padrão, o StrictDoc utiliza seu próprio favicon na exportação HTML e no servidor. Um projeto pode fornecer seu próprio arquivo de favicon com a opção `favicon_path`.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        favicon_path="your_folder/favicon.svg",
    )
    return config
```

O caminho deve ser relativo à raiz do projeto e apontar para um arquivo existente. Qualquer formato comum de favicon é suportado (`.svg`, `.ico`, `.png`, etc.). A opção `favicon_path` aplica-se a todos os modos, incluindo o servidor de desenvolvimento e testes do próprio StrictDoc, sobrescrevendo também o favicon integrado nesse ambiente.

#### 17.1.8. Caminho para CSS customizado

- **UID:** `SECTION-UG-Path-to-custom-CSS`
- **MID:** `9e1d20127e414cd9aef3ba264bfe1330`
- **MID:** `c2f61430b5f34551a2fe8476a21a7225`

Um projeto pode fornecer sua própria folha de estilo com a opção `custom_css_path`, para estender ou sobrescrever os estilos padrão do StrictDoc na exportação HTML e no servidor.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        custom_css_path="your_folder/custom.css",
    )
    return config
```

O caminho deve ser relativo à raiz do projeto e apontar para um arquivo existente. O arquivo CSS referenciado é aplicado sobre as folhas de estilo próprias do StrictDoc, portanto apenas as regras que precisam ser alteradas devem ser especificadas.

#### 17.1.9. Incluir/excluir caminhos de documentos

- **MID:** `593a2abbdaa5470988103c70e87c4cfc`
- **MID:** `27e5981c451d4ad4938ab622e3cf0be2`

Utilize `include_doc_paths` e `exclude_doc_paths` para criar listas de permissão (*whitelist*) e de exclusão (*blacklist*) de caminhos para documentos SDoc. No exemplo a seguir, o StrictDoc buscará todos os arquivos no diretório de entrada do projeto, exceto todos os documentos na pasta `tests/`.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        include_doc_paths=[
            "/docs/*.sdoc",
        ],
        exclude_doc_paths=[
            "/tests/**",
        ],
    )
    return config
```

O comportamento dos símbolos coringa (*wildcards*) `*` e `**` é o seguinte:

- O `*` expande-se para qualquer combinação de símbolos que represente um nome de arquivo válido, excluindo barras normais e invertidas, o que limita este coringa a corresponder apenas a um único diretório.
- O `**` expande-se para qualquer combinação de símbolos válidos de nome de arquivo, possivelmente separados por qualquer número de barras.

| Exemplo | Descrição |
| --- | --- |
| `/docs/*` ou `/docs/*.sdoc` | Corresponde a todos os documentos encontrados na pasta raiz `docs/`, mas não em seus subdiretórios. |
| `/docs/**` | Corresponde a todos os documentos encontrados na pasta raiz `docs/` e em todos os seus subdiretórios. |
| `**docs/**` | Corresponde a todos os documentos encontrados em caminhos que contenham o componente de caminho `docs/`. |

> [!NOTE]
> Consulte a [Seção 20.1 — Encontrando documentos e arquivos de código-fonte][9] para uma descrição das considerações de desempenho relacionadas à descoberta de arquivos.

#### 17.1.10. Incluir/excluir caminhos de arquivos de código-fonte

- **MID:** `7284798d60a340c2a6369c651d1ee6be`
- **MID:** `3908f98fab5c47668ba752d0e93033ab`

Utilize `include_source_paths` e `exclude_source_paths` para definir listas de inclusão e exclusão de caminhos de arquivos de código-fonte quando o recurso de rastreabilidade entre requisitos e código-fonte estiver habilitado.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_features=[
            "REQUIREMENT_TO_SOURCE_TRACEABILITY",
        ],
        include_source_paths=[
            "/src/**",
        ],
        exclude_source_paths=[
            "/src/tests/**",
        ],
    )
    return config
```

O comportamento dos coringas é o mesmo das opções `include_doc_paths`/`exclude_doc_paths`. Os caminhos são relativos a `source_root_path`. Um padrão como `**/*.adb` exige pelo menos uma pasta, portanto não corresponde a `hello.adb` no topo da raiz do código-fonte. Utilize `**.adb` para corresponder aos arquivos em todas as pastas.

> [!NOTE]
> Consulte a [Seção 20.1 — Encontrando documentos e arquivos de código-fonte][9] para uma descrição das considerações de desempenho relacionadas à descoberta de arquivos.

#### 17.1.11. Seleção de recursos

- **UID:** `SDOC_UG_CONFIG_FEATURES`
- **MID:** `b355fc6730d14eb1892ac6a25e47bf59`
- **MID:** `f43d8170c44b4d70ada2816fe71caf07`
- **Links recebidos (2):**
  - [Nó de texto da seção 7.3 — Suporte ao MathJax][10]
  - [Nó de texto da seção 23 — Recursos experimentais][11]

O StrictDoc possui recursos opcionais e recursos desenvolvidos com menor prioridade. O recurso de exportar documentos SDoc para visualização em documento HTML é um recurso central (*core*) e está sempre habilitado. A opção `features` (`project_features`) permite selecionar quais recursos adicionais devem ser ativados ou não.

A seguir está um exemplo da configuração padrão. Os mesmos recursos ficam ativos/inativos quando a opção `features` não é especificada.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_title="StrictDoc Documentation",
        project_features=[
            # Recursos estáveis habilitados por padrão.
            "TABLE_SCREEN",
            "TRACEABILITY_SCREEN",
            "DEEP_TRACEABILITY_SCREEN",
            # Estes recursos vêm desabilitados por padrão.
            # "REQIF",
            # "HTML2PDF",
            # "PROJECT_STATISTICS_SCREEN",
            # "TRACEABILITY_MATRIX_SCREEN",
            # "REQUIREMENT_TO_SOURCE_TRACEABILITY"
        ],
    )
    return config
```

Consulte a [Seção 23 — Recursos experimentais][12], onde os recursos experimentais são detalhados.

##### 17.1.11.1. Habilitar todos os recursos

- **MID:** `39f7752d17c848e4ae9acd53eaf8048b`
- **MID:** `d33880e1740d4d0892852cc8c425f66f`

Para selecionar todos os recursos disponíveis, estáveis e experimentais, especifique `ALL_FEATURES`.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_features=[
            "ALL_FEATURES",
        ],
    )
    return config
```

A vantagem desta opção é que todos os seletores de recursos (*feature toggles*) ficam ativados e todas as telas e botões extras são gerados e exibidos. A desvantagem é que o StrictDoc gasta mais tempo renderizando telas extras que podem não ser necessárias para um usuário específico. Se `ALL_FEATURES` estiver presente, todos os recursos são ativados, independentemente de quaisquer outros recursos terem sido especificados ou não.

##### 17.1.11.2. Desabilitar todos os recursos

- **MID:** `35173b0d735a4d4f8c06256d1d4e1f89`
- **MID:** `9cf2ac683b7a4e939286146ef00631c1`

Para desabilitar todos os recursos, especifique a opção `project_features`, mas deixe-a vazia:

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_features=[
            # Nada especificado.
        ],
    )
    return config
```

#### 17.1.12. Configuração do servidor

- **MID:** `fc0da01a4a114ddd888a90fd6a29e456`

##### 17.1.12.1. Host e porta

- **UID:** `SECTION-UG-Host-and-port`
- **MID:** `c520cefdfe3e47ccb1a0ada95ee5c4f0`
- **MID:** `9943131c688c400b99e2db9ec4854480`
- **Links recebidos (1):**
  - [Nó de texto da seção 4.2 — Servidor web][13]

Por padrão, o StrictDoc executa o servidor em `127.0.0.1:5111`. Utilize os parâmetros de servidor (`server_host` e `server_port`) para configurar o host e a porta da seguinte forma:

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_title='Test project with a host "localhost" and a port 5000',
        server_host="localhost",
        server_port=5000,
    )
    return config
```

##### 17.1.12.2. Limiar de documentos em chunks

- **UID:** `SECTION-UG-Chunked-documents-threshold`
- **MID:** `6ebd68891d4a4d518093415cbd6f5f2e`
- **MID:** `ff77928f09094995acb61af071157431`

Quando um documento contém muitos nós, o servidor do StrictDoc pode renderizar o documento em *chunks* carregados sob demanda (*lazy loading*) para acelerar o carregamento inicial da página. A opção `lazy_document_loading_threshold` controla o número limite de nós: a renderização em *chunks* é ativada para documentos que contenham mais do que esse número de nós.

O valor padrão é `200`. Definir a opção como `0` desabilita completamente a renderização em *chunks*. Valores de limiar abaixo de `100` também passam a ser o tamanho do *chunk*: os documentos são carregados em *chunks* de `min(threshold, 100)` nós. Configure a opção `lazy_document_loading_threshold` em `strictdoc_config.py` para ajustar esse comportamento:

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_title="Test project",
        lazy_document_loading_threshold=100,
    )
    return config
```

##### 17.1.12.3. Chunks de documento comprimidos

- **UID:** `SECTION-UG-Compressed-document-chunks`
- **MID:** `7c4360866e154a9dbab1fe5b81903a0b`
- **MID:** `f6cdd8ac176542e88b7c9c2b0f728134`
- **Links recebidos (1):**
  - [Nó de texto da seção 9 — Notas de versão 0.31.0 (2026-11-18)][14]

Por padrão, a exportação HTML estática comprime os *chunks* de um documento fragmentado. O StrictDoc grava cada *chunk* em um arquivo `.js` separado ao lado da página HTML do documento. Cada arquivo de *chunk* armazena o HTML do *chunk* comprimido com `gzip` e codificado em `base64`. Como resultado, os arquivos de *chunk* ficam muito menores. O navegador descomprime os *chunks* com `DecompressionStream`, inclusive quando a página HTML é aberta via `file://`.

Para armazenar os *chunks* como strings HTML em texto plano, defina a opção `lazy_document_loading_compress_chunks` como `False` em `strictdoc_config.py`. Desabilite a compressão nos seguintes casos:

- O navegador que abre a exportação não suporta `DecompressionStream`.
- Os arquivos de *chunk* precisam permanecer pesquisáveis como texto.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_title="Test project",
        lazy_document_loading_compress_chunks=False,
    )
    return config
```

#### 17.1.13. Prefixo de nó customizado

- **MID:** `5f4f551fe2061ca8933ae95bd07f547e`
- **MID:** `8a2e2a2b3f5445f8a1f3d1f0b8a6d0e1`

Por padrão, o prefixo UID de um nó é derivado da gramática do documento: seja pela propriedade `PREFIX` do elemento, seja pelo prefixo do documento/seção sob o qual o nó está aninhado. Um usuário pode sobrescrever esse comportamento para todo o projeto registrando uma função Python customizada por meio do argumento `custom_node_prefix_function` de `ProjectConfig`.

A função é chamada sempre que o prefixo de um novo nó precisa ser determinado: por `strictdoc manage new`, por `strictdoc manage auto-uid` e pelas ações de "Add node" da interface web. Ela recebe o nó sob o qual um novo irmão/filho está sendo criado (ou, para `manage auto-uid`, o nó existente sem UID), o elemento de gramática do nó, o documento contêiner, o índice de rastreabilidade e a configuração do projeto. A função deve retornar uma string de prefixo ou `None` para recorrer ao comportamento padrão do StrictDoc descrito acima.

A função deve ser registrada no arquivo de configuração Python do StrictDoc:

```python
from typing import Optional, Union

from strictdoc.api import (
    GrammarElement,
    ProjectConfig,
    SDocDocument,
    SDocNode,
    TraceabilityIndex,
)


def custom_node_prefix(
    node: Union[SDocNode, SDocDocument],
    grammar_element: GrammarElement,
    document: SDocDocument,
    traceability_index: TraceabilityIndex,
    project_config: ProjectConfig,
) -> Optional[str]:
    if document.reserved_uid == "MY_UID":
        return "MY_UID_PREFIX-"
    # Reverte para o comportamento padrão.
    return None


def create_config() -> ProjectConfig:
    return ProjectConfig(
        project_title="My Project",
        custom_node_prefix_function=custom_node_prefix,
    )
```

#### 17.1.14. UID de nó customizado

- **MID:** `2f9c4d6a1b3e4f5c9a7d8e6b0c1a2f3d`
- **MID:** `7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e`

Por padrão, o UID completo de um novo nó é a concatenação de seu prefixo resolvido (veja "Prefixo de nó customizado" acima) com o próximo número disponível: `f"{prefix}{next_number}"`. Um usuário pode sobrescrever essa etapa de composição para todo o projeto registrando uma função Python customizada por meio do argumento `custom_node_uid_function` de `ProjectConfig`, por exemplo, para preencher o número com zeros à esquerda (*zero-pad*) ou usar um separador diferente.

A função é chamada nos mesmos pontos que `custom_node_prefix_function`: por `strictdoc manage new`, por `strictdoc manage auto-uid` e pelas ações de "Add node" da interface web. Ela recebe o prefixo já resolvido e o próximo número disponível, juntamente com o mesmo contexto de nó/elemento de gramática/documento/índice de rastreabilidade/configuração do projeto. A função deve retornar uma string de UID ou `None` para recorrer à composição padrão `f"{prefix}{next_number}"`.

A função deve ser registrada no arquivo de configuração Python do StrictDoc:

```python
from typing import Optional, Union

from strictdoc.api import (
    GrammarElement,
    ProjectConfig,
    SDocDocument,
    SDocNode,
    TraceabilityIndex,
)


def custom_node_uid(
    prefix: str,
    next_number: int,
    node: Union[SDocNode, SDocDocument],
    grammar_element: GrammarElement,
    document: SDocDocument,
    traceability_index: TraceabilityIndex,
    project_config: ProjectConfig,
) -> Optional[str]:
    if document.reserved_uid == "MY_UID":
        return f"{prefix}{next_number:04d}"
    # Reverte para o comportamento padrão.
    return None


def create_config() -> ProjectConfig:
    return ProjectConfig(
        project_title="My Project",
        custom_node_uid_function=custom_node_uid,
    )
```

### 17.2. Opções de interface de linha de comando (CLI)

- **MID:** `cc720b525adf46849f6117c18c97905e`

#### 17.2.1. Título do projeto

- **MID:** `d69f1fe42c754a34a5f360f47d4b4a5b`
- **MID:** `81d8e1beb5904cb78dfde2712ff3f311`

Por padrão, o StrictDoc gera uma árvore de projeto com o título `"Untitled Project"`. Para especificar o título do projeto, utilize a opção `--project-title`:

```bash
strictdoc export --project-title "My Project" .
```

#### 17.2.2. Paralelização

- **MID:** `6ea7b264c142461398e9c8711cfec8d3`
- **MID:** `f8ff07833ff942dfabdad2412350cd0c`

Para melhorar o desempenho em árvores de documentos grandes (mais de 1.000 requisitos), o StrictDoc paraleliza a leitura e a geração dos documentos usando paralelização baseada em processos: `multiprocessing.Pool` e `multiprocessing.Queue`. A paralelização melhora o desempenho, mas também pode dificultar o entendimento do comportamento do código caso algo dê errado. Para desabilitar a paralelização, utilize a opção `--no-parallelization`:

```bash
strictdoc export --no-parallelization docs/
```

> [!NOTE]
> Atualmente, apenas a geração de documentos HTML é paralelizada, portanto esta opção só terá efeito na exportação HTML. Todas as demais opções de exportação são executadas na *thread* principal. A leitura dos documentos SDoc é paralelizada para todas as opções de exportação e também é desabilitada com esta opção.

---

## 18. API Python

- **MID:** `8030a2ceb5014b9881529ef39d3c1fb7`
- **MID:** `4504bffd6ced4aa78848ee9e03fdd4b7`

No momento, o StrictDoc não possui uma API Python pública documentada. Ainda assim, os usuários podem aproveitar a API interna do StrictDoc para aprimorar funções existentes ou criar ferramentas customizadas de importação, exportação e análise. A arquitetura do StrictDoc é altamente modular, de modo que, para cada bloco funcional, há sempre uma classe Python dedicada com uma interface pública; consulte a [Seção 3 — Arquitetura de alto nível no documento de design][15].

Um bom exemplo é a classe `SDWriter`, que executa a exportação completa dos objetos de dados Python para o formato SDoc. Como o formato SDoc é o formato de dados primário do StrictDoc, o `SDWriter` é bastante rico em recursos no que faz e cobre. O `RSTWriter` é menos poderoso porque não reflete o modelo de dados completo, mas provavelmente também vale a pena ser analisado.

A pasta `strictdoc/formats/reqif` contém rotinas de exportação e importação para o formato ReqIF. Nela, as classes centrais do modelo de dados Python (por exemplo, `SDocNode`, `Section`, `Document`, `Grammar`, etc.) são criadas ou lidas de e para o formato ReqIF.

A classe `ManageAutoUIDCLICommand` apresenta um bom uso de todas as APIs que alguém pode precisar para ler, atualizar e gravar de volta uma árvore de documentos SDoc:

- O `TraceabilityIndex` é criado a partir de uma configuração de projeto (`ProjectConfig`). O índice de rastreabilidade é a classe principal para armazenar todo o grafo de rastreabilidade em objetos Python e possui diversos métodos para ler e gravar dados no grafo.
- O `DocumentUIDAnalyzer` é um exemplo de como os objetos são manipulados em memória.
- Por fim, a sequência final grava o grafo de rastreabilidade modificado de volta nos arquivos utilizando `SDWriter`.

A pasta [exemplos de uso da API Python em tests/integration/examples/python_api][16] contém exemplos solicitados por usuários ou contribuídos pela comunidade de scripts que utilizam a API Python. Para qualquer solicitação customizada de API Python — por exemplo, a necessidade de realizar uma análise de dados mais avançada sobre dados SDoc — abra uma *issue* no GitHub para que seu caso específico seja tratado.

---

## 19. Plugins de usuário

- **MID:** `014eacb7e5fc4f82966a32ebedc5e69a`
- **MID:** `1b399003cf974018ab5e35773b88922e`

O StrictDoc permite que o usuário registre uma classe de plugin Python cujos métodos/*hooks* serão chamados enquanto o StrictDoc executa um determinado comando. O único *hook* suportado no momento é `traceability_index_build_finished`, que é chamado logo após o StrictDoc terminar de ler todos os documentos de entrada e arquivos de código-fonte, e após finalizar o cálculo de todo o índice de rastreabilidade.

O plugin deve ser registrado no arquivo de configuração Python do StrictDoc:

```python
import os
import sys

from strictdoc.api import ProjectConfig

sys.path.append(os.path.dirname(__file__))
from user_plugin import UserPlugin


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_title="StrictDoc Documentation",
        user_plugin=UserPlugin(),
    )
    return config
```

A classe de plugin pode ser implementada da seguinte forma:

```python
from strictdoc.api import StrictDocPlugin, TraceabilityIndex


class UserPlugin(StrictDocPlugin):
    def traceability_index_build_finished(
        self, traceability: TraceabilityIndex
    ):
        pass
```

### 19.1. Validações customizadas

- **MID:** `a1738fcf350746388f6b2d51fbce7806`
- **MID:** `c2eb6745410d414eb883c565c603f0c7`

O recurso de plugins do StrictDoc pode ser usado para implementar validações customizadas específicas para um projeto de usuário. Exemplo:

```python
from strictdoc.api import (
    SDocDocumentIterator,
    SDocNode,
    StrictDocPlugin,
    TraceabilityIndex,
)


class UserPlugin(StrictDocPlugin):
    def traceability_index_build_finished(
        self, traceability: TraceabilityIndex
    ):
        for document in traceability.document_tree.document_list:
            assert document.meta is not None
            document_iterator = SDocDocumentIterator(document)
            for node, _ in document_iterator.all_content(
                print_fragments=False,
            ):
                # Anexa um problema de validação ao nó inteiro.
                traceability.validation_index.add_issue(
                    node,
                    issue="The whole node is really bad.",
                    field=None,
                    subject=f"Node: {node.reserved_title}",
                )
                # Anexa um problema de validação a um campo específico do nó.
                traceability.validation_index.add_issue(
                    node,
                    issue="UID field is really bad.",
                    field="UID",
                    subject=f"Node: {node.reserved_title}",
                )
```

Os nós com problemas de validação anexados serão exibidos conforme a imagem a seguir:

![Exemplo visual de exibição de nós com problemas de validação customizada na interface do StrictDoc][img-1]

> [!WARNING]
> Este recurso de validações customizadas ainda não é totalmente suportado na interface web editável. Se um usuário modificar um determinado nó, suas validações podem não ser atualizadas ou reavaliadas corretamente. Consulte a [issue #1229 no repositório do StrictDoc no GitHub][17] para mais detalhes.

---

## 20. Considerações de desempenho

- **UID:** `SECTION-UG-Performance-considerations`
- **MID:** `31d6e96f4688447d9c0934caa37956fb`
- **Links recebidos (1):**
  - [Nó de texto da seção 25 — Problemas conhecidos][18]
- **Referência relacionada (`SECTION-UG-Finding-document-and-source-files` — Links recebidos: 2):**
  - [Nó de texto da seção 17.1.9 — Incluir/excluir caminhos de documentos][19]
  - [Nó de texto da seção 17.1.10 — Incluir/excluir caminhos de arquivos de código-fonte][20]

### 20.1. Encontrando arquivos de documentação e código-fonte

- **MID (Seção):** `d6d7c073a4bd4793a8ef58247dceef5f`
- **UID:** `SECTION-UG-Finding-document-and-source-files`
- **MID (Texto):** `fbdd39974b224826a2b5c7fd8c0f44d1`

Quando o número de arquivos de documentação e de código-fonte cresce, o StrictDoc precisa iterar sobre o conteúdo do disco usando os filtros especificados no arquivo de configuração. Ao pesquisar informações, o StrictDoc considera filtros como `include_doc_paths`/`exclude_doc_paths` e `include_source_paths`/`exclude_source_paths`, bem como o arquivo `.gitignore` encontrado na pasta raiz do projeto.

Quando o número de pastas a pesquisar e o número de arquivos-fonte chegam a milhares ou mais, o StrictDoc precisa executar muitas correspondências de expressões regulares. Isso pode tornar o processo de geração de documentação lento se os filtros não estiverem bem otimizados. Cada regra especificada nos filtros de pesquisa do arquivo de configuração ou no `.gitignore` torna-se uma expressão regular que o StrictDoc precisa avaliar para cada pasta e arquivo iterado.

Portanto, as seguintes diretrizes são relevantes:

- Os filtros de pesquisa utilizados devem ser tão precisos quanto possível para ajudar o StrictDoc a decidir rapidamente se deve incluir (*whitelist*) ou excluir (*blacklist*) um determinado caminho.
- A pesquisa é realizada usando `os.walk(<project root>, topdown=True)` do Python. A busca é, portanto, de cima para baixo (*top-down*), o que permite aplicar filtros de exclusão no primeiro ponto de contato com pastas indesejadas. Se uma pasta indesejada for detectada, a pesquisa não desce para dentro dela e ignora completamente seu conteúdo.
- Se uma pasta a ser incluída ou excluída estiver no nível raiz, a string de pesquisa deve começar com `/` para indicar que o StrictDoc deve aplicar essa regra apenas a pastas de nível raiz, ignorando todos os outros caminhos ao descer em subdiretórios. Exemplo: `/strictdoc/foo/` em vez de `foo`.
- Da mesma forma, se uma pasta a ser excluída não estiver no nível raiz, mas for sabidamente um subdiretório de um diretório raiz específico, é melhor especificar o caminho completo. Por exemplo, em vez de `**/Output/`, é melhor especificar `/tests/integration/**/Output/` para garantir que o StrictDoc não considere diretórios fora de `tests/integration`.
- Se um projeto gera muitos artefatos de cache usando várias ferramentas, recomenda-se armazená-los em uma única pasta de cache (por exemplo, `build/tool1_cache`, `build/tool2_cache`, etc.) e configurar o StrictDoc para ignorar apenas a pasta `/build/` em vez de várias pastas separadas. Isso reduz o número de consultas que o StrictDoc precisa realizar durante a pesquisa.
- Ao adicionar caminhos à lista de permissões, é melhor especificar caminhos que sabidamente contenham curingas em locais específicos. Por exemplo, use `src/**.py` e `tests/**.py` em vez de `*.py`.

---

## 21. Considerações sobre portabilidade

- **MID (Seção):** `cb5115ac9a6d47a198ceac81c9d49b60`
- **UID:** `UG_PORTABILITY_CONSIDERATIONS`
- **MID (Texto):** `e15260727be84ce394386a4f95c627ae`

> [!NOTE]
> **Resumindo:** o tópico de portabilidade torna-se relevante se a documentação criada com o StrictDoc precisar ser exportada para outra ferramenta — especialmente se a outra ferramenta precisar exportar o conteúdo de volta para o StrictDoc. Pode ser necessário criar geradores de exportação/importação personalizados para garantir a interoperabilidade completa quando os recursos menos portáteis forem utilizados.

A portabilidade da documentação, especialmente quando envolve requisitos, apresenta semelhanças com a portabilidade de linguagens de programação. O StrictDoc possui diversos recursos úteis, mas que também podem limitar a interoperabilidade da documentação e dos requisitos quando o conteúdo é compartilhado com outras ferramentas.

A seguir, uma lista de funcionalidades consideradas menos portáteis em termos de integração com outras ferramentas através das interfaces de exportação/importação existentes:

- [6.2.6. `DOCUMENT_FROM_FILE` – Compondo documentos a partir de outros documentos][1]. Compor documentos a partir de outros documentos é um recurso útil, mas pode não ser suportado diretamente por outras ferramentas. Ao exportar para JSON ou ReqIF, o StrictDoc, por padrão, não exporta os documentos incluídos, mas apenas os documentos que os incluem.
- [6.2.3. Nós compostos][2]. Um requisito composto é um conceito útil suportado nativamente pelo StrictDoc, mas que pode ter suporte limitado em outras ferramentas.
- [6.2.4.3. `LEVEL`][3]. A hierarquia do sumário (TOC), na qual alguns nós não possuem níveis ou possuem níveis personalizados, pode causar problemas ao exportar/importar conteúdo da documentação se uma ferramenta externa não suportar nós de sumário personalizados.

> [!NOTE]
> É mais fácil estender o StrictDoc para produzir um formato compatível com uma determinada ferramenta do que fazer com que a outra ferramenta exporte um conteúdo 100% idêntico de volta para o StrictDoc. Se houver necessidade de integração com uma ferramenta X e algo estiver faltando no StrictDoc, entre em contato com os desenvolvedores (consulte [1.1. Entre em contato com os desenvolvedores][4]).

---

## 22. Interoperabilidade com outras ferramentas

- **MID (Seção):** `d49d64a25f654d0c9b39023e87e5fa19`

### 22.1. Doxygen

- **MID (Seção):** `dc83f93c820944b6b04c0923a7ad7e69`
- **UID:** `SECTION-UG-Doxygen`
- **MID (Texto):** `a8664547ac7e41399d7d8d263869abc6`

A documentação HTML gerada pelo StrictDoc pode ser integrada à documentação Doxygen. O Doxygen inclui um recurso `TAGFILE` que permite a criação de links para documentação externa. Este arquivo de tags está em formato XML e tem a seguinte aparência:

```xml
<?xml version='1.0' encoding='UTF-8' standalone='yes' ?>
<tagfile doxygen_version="1.9.8">
  <compound kind="file">
    <name>REQ-1</name>
    <filename>strictdocfolder/mystrictdocreq.sdoc.html#REQ-1</filename>
  </compound>
</tagfile>
```

O StrictDoc gera automaticamente um arquivo de tags Doxygen contendo os requisitos usando o comando `export`:

```bash
strictdoc export . --formats=html,doxygen
```

Quando um requisito é referenciado em um bloco de comentários no código-fonte com o comando `\ref REQ-1`, o Doxygen inclui um link para o `<filename/>` correspondente na saída.

O local da exportação StrictDoc pode ser especificado no campo `TAGFILES`, seja como um caminho relativo (por exemplo, `TAGFILES = strictdoc.tag=../../strictdoc`) ou como uma URL absoluta (por exemplo, `TAGFILES = strictdoc.tag=http://example.com/strictdoc`).

Para que a palavra-chave `@relation` do StrictDoc funcione com o Doxygen, é necessário criar um alias:

```ini
ALIASES += relation{2}="\ref \1"
```

Isso resulta no reconhecimento da seguinte sintaxe pelo Doxygen: `@relation{REQ-1, scope=function}`.

Documentação relevante do Doxygen:

- [Doxygen — Links para documentação externa][5]
- [Doxygen — Configuração de `TAGFILES`][6]

### 22.2. Valispace

- **MID (Seção):** `1296f265cdd948d8a5c02fbfc1cc4065`
- **MID (Texto):** `5fe39dedfa4640d2bd7127ff23b0e3de`

A Valispace fornece uma API em Python, incluindo um script de exemplo para exportar todos os requisitos do projeto em formato JSON. Veja o exemplo [Valispace Python API — Obter árvore completa de requisitos do projeto][7]. O script `GetAllProjectRequirementsTree.py` pode ser usado para criar um conversor que gera arquivos de texto SDoc personalizados de acordo com as especificidades do projeto.

---

## 23. Recursos experimentais

- **MID (Seção):** `e3596b4fb0804ac28a8bb3d06bd81953`
- **UID:** `SDOC_UG_EXPERIMENTAL_FEATURES`
- **MID (Texto):** `5b400736aec54789b2ed3ebcffcf961e`

Em qualquer momento, o StrictDoc oferece suporte a recursos que ainda estão em fase experimental. Esses recursos ou não estão totalmente desenvolvidos ou seus testes ainda não foram concluídos. Uma funcionalidade é considerada estável quando todos os seus casos extremos conhecidos foram cobertos e um número suficiente de usuários relata que utilizou e testou essa funcionalidade.

Veja também [17.1.11. Selecionando recursos][8] para instruções gerais.

### 23.1. Suporte a Markdown (experimental)

- **MID (Seção):** `f32e122437ba4f6193d9eac3b8eb8abd`
- **UID:** `SECTION-UG-Markdown-support`
- **MID (Texto):** `5ca22eb4638e4b13867a88176b217ce0`

O StrictDoc suporta Markdown como formato de entrada e saída para documentos rastreáveis. Documentos Markdown podem conter seções, requisitos, tipos de nós personalizados, metadados e relações de rastreabilidade. Esta seção fornece uma breve introdução. Para tipos de nós, campos, gramáticas e relações personalizados, consulte [Especificação Markdown][9].

**1. Exemplo mínimo:**

```markdown
# Exemplo de documento

## Exemplo de seção

### Exemplo de requisito

**UID**: REQ-1

O sistema A deverá fazer B.
```

No exemplo acima, a linha `"O sistema A deverá fazer B."` é implicitamente convertida em uma declaração de requisito.

**2. Exemplo com relações e todos os campos de conteúdo explícitos:**

```markdown
# Especificação de requisitos

## Seção A

Esta seção possui dois requisitos.

### Requisito

**UID**: REQ-1 \
**Status**: Active

**Statement**: O sistema deverá exibir uma mensagem.

**Rationale**: Os usuários precisam de feedback.

### Requisito

**UID**: REQ-2 \
**Status**: Active \
**Relations**:
- **Type**: Parent \
  **ID**: REQ-1

**Statement**: O sistema deverá exibir "Olá".

**Rationale**: Este é um exemplo simples.
```

> [!NOTE]
> As barras invertidas (`\`) são necessárias para garantir que, ao visualizar os arquivos em renderizadores que não suportam Markdown do StrictDoc, os campos de metadados sejam exibidos próximos uns dos outros, formando um bloco coeso de metadados.

#### 23.1.1. `PREFIX`

- **MID (Seção):** `02948e1a50634a3ba993500500380c9e`
- **MID (Texto):** `eb5d29a4dc144f0587f25a2bb7d0a420`

O metacampo `PREFIX` controla o prefixo usado na geração automática de UIDs. Ele pode ser definido no nível do documento ou no nível da seção. Consulte [9.1. Atribuição automática de UID de requisitos][10].

**1. `PREFIX` em nível de documento:**

O campo `PREFIX` é inserido no bloco de metadados H1, imediatamente após o título do documento.

```markdown
# Especificação de requisitos

**PREFIX**: MYDOC-

## Seção

### Requisito

**UID**: MYDOC-001

O sistema A deverá fazer B.
```

**2. `PREFIX` em nível de seção:**

Uma seção pode declarar seu próprio prefixo usando o metacampo `**TYPE**: SECTION` em conjunto com `**PREFIX**`. O prefixo em nível de seção substitui o prefixo em nível de documento para todos os requisitos dentro dessa seção.

```markdown
# Especificação de requisitos

## Capítulo 2

**TYPE**: SECTION \
**PREFIX**: LEVEL2-REQ-

### Requisito

**UID**: LEVEL2-REQ-001

O sistema A deverá fazer B.
```

#### 23.1.2. YAML front matter

- **MID (Seção):** `f31d40e0cd834df68d7c691dfb55e09d`
- **UID:** `SECTION-UG-Markdown-front-matter`
- **MID (Texto):** `e25de1cbe71a49778d30824814cb4b72`

Um documento Markdown pode armazenar seus metadados em um bloco de *front matter* YAML, no bloco de metadados após o título H1, ou em ambos. O *front matter* começa na primeira linha do arquivo e é delimitado por duas linhas `---`.

```markdown
---
UID: DOC-1
Version: 1.10
name: example-writing-guide
description: Rules for writing short documentation.
---

# Guia de escrita de exemplo

## Regra geral

**UID**: RULE-1

Torne a documentação útil.
```

O StrictDoc lê as chaves do *front matter* da mesma forma que as chaves do bloco de metadados H1:

- `Grammar` anexa um arquivo de gramática ou um alias de gramática.
- `UID`, `Version`, `Date`, `Classification` e `Prefix` definem as opções correspondentes do documento. Essas chaves reservadas diferenciam maiúsculas de minúsculas.
- Qualquer outra chave, como `name` e `description` no exemplo acima, torna-se um metadado personalizado do documento.

O título do documento é sempre o texto do cabeçalho H1.

O *front matter* possui as seguintes restrições:

- O YAML deve ser um mapeamento de chaves únicas para valores únicos. O StrictDoc rejeita listas e mapeamentos aninhados.
- O StrictDoc lê todos os valores como texto. Por exemplo, `1.10` permanece `1.10` e `true` permanece `true`.
- Uma chave não deve estar presente simultaneamente no *front matter* e no bloco de metadados H1.

**Posicionamento de metadados na gravação**

O StrictDoc grava um documento Markdown de volta com `strictdoc format` e após uma edição na interface web. Em seguida, o StrictDoc posiciona cada campo de metadados de acordo com o documento de origem:

- **Sem *front matter*:** todos os campos vão para o bloco de metadados H1.
- **Com *front matter* e sem bloco de metadados H1:** todos os campos vão para o *front matter*.
- **Com *front matter* e bloco de metadados H1:** os campos reservados vão para o bloco de metadados H1 (inclusive campos reservados oriundos do *front matter*). Cada campo personalizado volta para o local de onde veio. Um novo campo personalizado vai para o *front matter*.

O último caso é adequado para um documento que outras ferramentas também leem — por exemplo, quando o *front matter* armazena `name` e `description` de uma *agent skill* e o bloco de metadados H1 armazena os campos do StrictDoc.

Em cada local, os campos reservados vêm primeiro, na ordem `Grammar`, `UID`, `Version`, `Date`, `Classification`, `Prefix`. Os campos personalizados seguem em sua ordem original. As chaves reservadas mantêm sua capitalização, por exemplo `Version`.

#### 23.1.3. Cabeçalhos profundos (mais de seis níveis)

- **MID (Seção):** `3f33a1441f8140ba886ff91371197503`
- **UID:** `SECTION-UG-Markdown-deep-headings`
- **MID (Texto):** `299c3572be2d4e5c9d06b2ce327d377b`

O CommonMark reconhece cabeçalhos com no máximo seis caracteres `#`, portanto um documento Markdown normalmente pode aninhar seções apenas cinco níveis abaixo do título do documento. Documentos SDoc, no entanto, suportam profundidade de aninhamento arbitrária.

Para permitir que documentos profundamente aninhados façam *round-trip* através do formato Markdown, o StrictDoc desvia do CommonMark neste ponto: o leitor Markdown aceita cabeçalhos com sete ou mais caracteres `#`, seguindo o precedente do leitor Markdown do Pandoc, e o gravador Markdown emite esses cabeçalhos para nós aninhados em profundidade superior a seis níveis.

**Exemplo de um requisito aninhado sete níveis abaixo do título do documento:**

```markdown
# Exemplo de cabeçalhos profundos

## Nível 1

### Nível 2

#### Nível 3

##### Nível 4

###### Nível 5

####### Nível 6

######## Requisito profundo

**UID**: REQ-DEEP-1

**Statement**: Declaração aninhada sete níveis abaixo do documento.
```

> [!NOTE]
> Cabeçalhos com mais de seis níveis são uma extensão fora do CommonMark: outras ferramentas Markdown, como GitHub ou VS Code, renderizam sete ou mais caracteres `#` como texto de parágrafo comum. Documentos que precisam permanecer totalmente portáveis para essas ferramentas não devem aninhar seções além de seis níveis.

### 23.2. Pesquisa e filtragem

- **MID (Seção):** `72fdb23051184714ab32e22859504a77`
- **UID:** `SECTION-UG-Search-and-filtering`
- **MID (Texto):** `de584af947a445e5bcc782bab6a93baf`

O StrictDoc suporta pesquisa e filtragem de conteúdo de documentos. No entanto, esse recurso não foi extensivamente testado e está oculto atrás de uma *feature flag*. Para ativá-lo, habilite a configuração correspondente no arquivo `strictdoc_config.py`:

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_features=[
            "SEARCH"
        ],
    )
    return config
```

A interface web inclui a tela de Pesquisa (*Search*), projetada para executar consultas em uma árvore de documentos. A interface de linha de comando suporta filtragem de requisitos e seções através dos comandos `export`.

#### 23.2.1. Motor de consultas (Query engine)

- **MID (Seção):** `f2d766a310ef41959b0c6d581d042420`
- **MID (Texto):** `29ffc3e91d8045589b0837f647286128`

A sintaxe de consulta de pesquisa é inspirada no Python, utilizando uma gramática fixa que converte consultas de pesquisa em expressões Python correspondentes.

Regras importantes:

- Propriedades e funções de nós são acessadas por meio de expressões `node.` ou `node["FIELD"]`.
- Expressões `and` e `or` devem ser agrupadas usando parênteses.
- Apenas aspas duplas são aceitas para strings.
- Para campos de texto, `"text" in node["FIELD"]` verifica a presença de substring. As formas quantificadas `any([...]) in node["FIELD"]`, `all([...]) in node["FIELD"]` e `none([...]) in node["FIELD"]` aplicam a mesma verificação de substring a cada string listada.
- Para `node["TAGS"]`, a pertinência quantificada em lista verifica valores exatos de tags separadas por vírgula e espaço.

| Consulta | Descrição |
| --- | --- |
| `node.is_requirement` | Encontra todos os requisitos. |
| `node.is_section` | Encontra todas as seções. |
| `node.is_root` | Encontra todos os requisitos ou seções de documentos com `ROOT: True`. Consulte [6.2.1. `DOCUMENT`][11] para a descrição da opção `ROOT`. |
| `(node.is_requirement and "System" in node["TITLE"])` | Encontra todos os requisitos cujo `TITLE` contém `"System"`. |
| `(node.is_requirement and node.has_parent_requirements)` | Encontra todos os requisitos que possuem requisitos pai. |
| `(node.is_requirement and node.has_child_requirements)` | Encontra todos os requisitos que possuem requisitos filho. |
| `any(["tag_a", "tag_b"]) in node["TAGS"]` | Encontra todos os nós que possuem pelo menos uma das tags listadas. |
| `all(["tag_a", "tag_b"]) in node["TAGS"]` | Encontra todos os nós que possuem todas as tags listadas. |
| `none(["excluded_a", "excluded_b"]) in node["TAGS"]` | Encontra todos os nós que não possuem nenhuma das tags listadas. |

#### 23.2.2. Filtrando conteúdo

- **MID (Seção):** `2da071ad45054d168a5ae2982266fb77`
- **MID (Texto):** `d52d86750ad54ce1b3263ebb092451c0`

O comando `export` da interface de linha de comando suporta a filtragem de conteúdo de documentação com a opção `--filter-nodes`. A opção é baseada no motor de consultas (*Query Engine*), portanto as mesmas regras válidas para Pesquisa também se aplicam à filtragem. Quando um filtro é aplicado, apenas os nós permitidos (*whitelisted*) são exportados.

Exemplos:

```bash
strictdoc export . --filter-nodes '"System" in node["TITLE"]'
```

```bash
strictdoc export . --filter-nodes 'any(["tag_a", "tag_b"]) in node["TAGS"]'
```

### 23.3. Tela de mapa em árvore do documento (Document tree map screen)

- **MID (Seção):** `875c097b4da348938ed71de4b8e8e73b`
- **MID (Texto):** `36067f1c73c545fea0b2408b32ee8a9a`

A tela *Document Tree Map*, ou simplesmente *Tree Map*, fornece uma visualização interativa da árvore de documentos e da cobertura de requisitos por arquivos-fonte e testes. A tela renderiza três mapas: a árvore completa de documentos, a cobertura de requisitos por arquivos-fonte e a cobertura de requisitos por testes. A área de um nó representa seu peso, e sua cor representa o valor de cobertura para o mapa selecionado. Mantenha `Shift` pressionado sobre um nó para ver seu título, `MID` e `UID`.

O recurso pode ser ativado da seguinte forma:

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_title="My project",
        project_features=[
            "TREE_MAP_SCREEN"
        ],
    )
    return config
```

O recurso possui status experimental porque foi testado apenas na própria documentação do StrictDoc. Várias questões ainda precisam ser respondidas:

- Como permitir que os usuários personalizem esta tela com suas próprias visualizações adicionais.
- Como permitir que os usuários personalizem as regras de codificação por cores dos nós do documento.
- Como a mecânica de rastreabilidade deve funcionar quando há múltiplos níveis de requisitos e um determinado requisito pode referenciar tanto arquivos-fonte quanto requisitos filho.

### 23.4. Editor de diagramas draw.io

- **MID (Seção):** `dda985df58304ee591086108ae15cd17`
- **UID:** `SECTION-UG-drawio-diagram-editor`
- **MID (Texto):** `1bd0d0fcee7d46209eb3b15f195507c4`

Na interface web (Web UI), campos de múltiplas linhas com marcação RST ou Markdown possuem um editor de diagramas. O editor abre o [draw.io][12] em uma janela modal. Você pode criar um diagrama, editar um diagrama ou desenhar sobre uma imagem do projeto — por exemplo, adicionar setas e rótulos a uma captura de tela.

O recurso pode ser ativado da seguinte forma:

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_title="My project",
        project_features=[
            "DRAWIO"
        ],
    )
    return config
```

**Arquivos de diagrama**

Um diagrama é uma imagem com o diagrama draw.io incorporado nela. O navegador exibe o arquivo como uma imagem, e o draw.io abre o mesmo arquivo como um diagrama editável. O editor salva um diagrama como dois arquivos com o mesmo nome:

- `<name>.drawio.svg`: o arquivo principal.
- `<name>.drawio.png`: uma cópia para saídas que não suportam SVG, como LaTeX.

Ambos os arquivos contêm os dados do diagrama, portanto você também pode editar qualquer um deles no aplicativo desktop do draw.io. A cada salvamento, o editor grava ambos os arquivos. Um diagrama que possua apenas um dos arquivos recebe o arquivo ausente no próximo salvamento.

**Destaques no campo**

O campo destaca cada referência de imagem que o editor pode abrir: os diagramas e as demais imagens do projeto. A referência onde está o cursor de texto (*caret*) recebe um destaque mais forte.

**Criando um diagrama**

Abra o menu de inserção em uma linha vazia e selecione **Diagram**. O cabeçalho do modal exibe o nome do novo diagrama, que você pode alterar. O editor salva o diagrama na pasta de assets do nó (a mesma pasta de imagens enviadas) e insere uma referência:

- **RST:** `.. image:: ./_assets/<node folder>/<name>.drawio.*`. O curinga permite que cada saída utilize seu formato adequado; veja "Wildcard image paths for RST/Sphinx export".
- **Markdown:** `![](./_assets/<node folder>/<name>.drawio.svg)`.

Um novo diagrama nunca sobrescreve um arquivo existente. Se o nome já estiver em uso, o modal exibe um erro e o desenho permanece no editor.

**Editando um diagrama**

Quando o cursor está em uma referência de imagem cujo caminho termina em `.drawio.svg`, `.drawio.png` ou `.drawio.*`, o botão **Edit diagram** ao lado do campo abre o diagrama. Salvar grava os arquivos no mesmo local e a referência permanece inalterada. Um diagrama exibido por vários nós é atualizado em todos eles.

**Desenhando sobre uma imagem**

Para qualquer outra imagem do projeto, o botão exibido é **Draw on image**. O editor abre um novo diagrama com a imagem como uma forma bloqueada, para que ela não se mova enquanto você desenha. Para mover ou redimensionar a imagem, desbloqueie-a no draw.io em **Arrange > Unlock**. Ao salvar, o editor cria um novo diagrama ao lado da imagem original e o nomeia a partir dela. A referência no campo muda para o novo diagrama, enquanto o arquivo de imagem original permanece inalterado em seu local.

**Fechando o editor**

Para fechar o editor sem salvar, use o botão **Exit** do draw.io ou o botão **Close** do modal. A tecla `Escape` não fecha o modal, evitando que um toque acidental faça perder um desenho.

**De onde vem o editor draw.io**

Por padrão, o editor carrega o editor público do draw.io em [embed.diagrams.net][13], o que requer conexão com a internet. Os dados do diagrama permanecem no navegador e no servidor do StrictDoc. A configuração do projeto pode escolher outra origem:

- `drawio_url`: endereço de outro editor draw.io, por exemplo, hospedado em uma rede corporativa.
- `drawio_editor="local"`: o StrictDoc baixa o editor draw.io uma única vez e o serve localmente, funcionando sem internet.
- `drawio_path`: o StrictDoc serve um editor draw.io fornecido por você, ideal para redes sem acesso ao GitHub.

```python
config = ProjectConfig(
    project_features=["DRAWIO"],
    drawio_url="[https://drawio.example.com/](https://drawio.example.com/)",
)
```

Com `drawio_editor="local"`, o StrictDoc baixa o arquivo `draw.war` da versão testada do draw.io a partir dos lançamentos no GitHub (cerca de 51 MB) na primeira inicialização do servidor. O StrictDoc verifica o checksum do arquivo e o descompacta em seu cache (cerca de 145 MB). As inicializações seguintes usam a cópia descompactada. Se o download falhar, o servidor inicia sem o editor de diagramas e imprime o erro.

```python
config = ProjectConfig(
    project_features=["DRAWIO"],
    drawio_editor="local",
)
```

Com `drawio_path`, baixe o `draw.war` na [página de lançamentos do draw.io no GitHub][14], coloque-o no projeto ou em outra pasta e informe seu caminho. O caminho também pode apontar para uma pasta descompactada a partir de `draw.war`. O StrictDoc não lê os arquivos dessa pasta como documentos.

```python
config = ProjectConfig(
    project_features=["DRAWIO"],
    drawio_path="tools/draw.war",
)
```

`drawio_url` não pode ser usado em conjunto com `drawio_editor="local"` ou `drawio_path`. O editor de diagramas funciona apenas com o servidor web do StrictDoc; a exportação HTML estática exibe os diagramas como imagens comuns.

### 23.5. Tela de Diff/Changelog

- **MID (Seção):** `aa7ebc36cd2947ac9aa293d6c76d8848`
- **UID:** `SECTION-UG-Diff-changelog-screen`
- **MID (Texto):** `131a7392a33f4225a62539dd173a920b`

O recurso experimental "Git Diff/Changelog" no StrictDoc permite aos usuários rastrear alterações entre diferentes versões de documentos de requisitos. Este recurso fornece um diff visual destacando o que foi adicionado, removido ou modificado nos arquivos SDoc, usando um estilo semelhante aos diffs do Git. Ele auxilia na manutenção do histórico de versões, garante a rastreabilidade das mudanças e apoia auditorias mostrando como os requisitos evoluem ao longo do tempo.

Para ativar a tela Diff/Changelog, adicione ou edite o arquivo de configuração `strictdoc_config.py` na raiz do seu repositório com conteúdo de documentação:

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_title="My project",
        project_features=[
            "DIFF"
        ],
    )
    return config
```

Com o recurso habilitado, a interface do servidor web editável exibe a tela Diff/Changelog correspondente, onde os usuários podem selecionar revisões do Git para comparar e rastrear alterações.

Para usar o recurso na interface de linha de comando:

```bash
strictdoc export . --generate-diff-git="HEAD^..HEAD"
```

**Rastreamento robusto de alterações baseado em `MID`**

Para obter os melhores resultados ao usar o recurso Diff/Changelog em um projeto baseado em StrictDoc, recomenda-se fortemente habilitar identificadores de máquina (MIDs) para todos os artefatos do projeto, como `TEXT`, `REQUIREMENT` e outros. Sem MIDs, o StrictDoc depende do rastreamento de alterações baseado em UIDs de nós, o que é menos confiável devido a pelo menos dois problemas:

1. A necessidade de manter UIDs para seções e nós de texto, não apenas para requisitos.
2. Possíveis alterações nos UIDs dos nós. Se o `UID` de um nó mudar — por exemplo, devido a uma mudança nas convenções do projeto —, o StrictDoc não conseguirá determinar de forma confiável se o nó foi modificado ou realocado em versões posteriores da árvore de documentação.

Para mais detalhes, consulte [6.2.4.1. `MID` – Identificador de máquina][15].

### 23.6. Gerador de documentos HTML2PDF

- **MID (Seção):** `0a4573d025f14e61b84aad14349d42f4`
- **UID:** `SECTION-UG-HTML2PDF-document-generator`
- **MID (Texto):** `6e610b9a381f4b5d9d26004dd286e001`

O StrictDoc oferece um recurso experimental para converter documentos HTML em arquivos PDF. Este recurso visa oferecer uma boa experiência de impressão em PDF sem a necessidade de instalar sistemas de impressão mais complexos como LaTeX.

Existem três métodos de impressão em PDF disponíveis:

1. Pela interface de linha de comando, com o comando `strictdoc export --formats=html2pdf ...`.
2. Na interface web, clicando no botão **Export to PDF**.
3. Também na interface web, navegando até a visualização **PDF** de um documento e usando a função de impressão nativa do navegador.

Os dois primeiros métodos exigem que o navegador Chrome e o `chromedriver` estejam instalados no computador do usuário. O StrictDoc baixa o `chromedriver` sob demanda por padrão, ou utiliza um executável pré-instalado se `strictdoc export --chromedriver=/path/to/chromedriver` ou a opção equivalente em `strictdoc_config.py` for fornecida.

O StrictDoc mantém o `chromedriver` baixado em uma pasta de cache por usuário, de modo que uma nova pasta de saída não precise baixá-lo novamente:

- **Linux:** `$XDG_CACHE_HOME/strictdoc` ou `~/.cache/strictdoc`
- **Windows:** `%LOCALAPPDATA%\strictdoc\cache`
- **macOS:** `~/Library/Caches/strictdoc`

Se a opção `dir_for_sdoc_cache` ou a variável de ambiente `STRICTDOC_CACHE_DIR` definir uma pasta de cache, o StrictDoc armazena o `chromedriver` nessa pasta.

Por padrão, o StrictDoc tenta detectar uma instalação existente do Chrome/Chromium. Se o Chrome estiver instalado em um local não padrão, seu binário pode ser especificado explicitamente com `strictdoc export --chrome-binary=/path/to/chrome` ou com a opção equivalente em `strictdoc_config.py`.

Ao imprimir pela linha de comando (primeiro método), você pode usar a opção `--generate-bundle-document` para que o StrictDoc gere um único documento PDF reunindo todos os PDFs individuais. O documento consolidado obtém as informações de versão e data a partir do Git por padrão, o que pode ser controlado em `strictdoc_config.py` (valores padrão mostrados abaixo):

```python
bundle_document_version = "@GIT_VERSION (Git branch: @GIT_BRANCH)"
bundle_document_date = "@GIT_COMMIT_DATETIME"
```

Para desabilitar a geração automática de versão/data do documento consolidado, defina `bundle_document_version` e `bundle_document_date` como strings vazias ou use valores personalizados.

O terceiro método — a tela PDF — apresenta uma versão do documento otimizada para impressão no navegador, permitindo criar documentos PDF bem formatados ou imprimi-los diretamente. Embora compatível com qualquer navegador, o Chrome é recomendado para melhores resultados de impressão: ao contrário do Firefox e do Safari, o Chrome preserva os hiperlinks internos do documento no PDF impresso.

Para ativar a tela HTML2PDF na interface web, adicione ou edite o arquivo de configuração `strictdoc_config.py` na raiz do repositório:

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_title="My project",
        project_features=[
            "HTML2PDF"
        ],
    )
    return config
```

Este recurso não vem habilitado por padrão porque a implementação ainda não foi concluída. A biblioteca JavaScript subjacente está sendo aprimorada quanto à forma como o conteúdo HTML do SDoc é dividido entre páginas — em especial a quebra de tags HTML `<table>`.

#### 23.6.1. Forçando quebra de página para cada nó

- **MID (Seção):** `2f3f0488d9564d43a7fdb6f071b1cae9`
- **MID (Texto):** `202f6fffba9f4000a95cd69933839fc3`

A opção `html2pdf_forced_page_break_nodes` permite especificar quais nós devem sempre começar em uma nova página ao imprimir para PDF usando o recurso HTML2PDF. Isso é especialmente útil para documentos que contêm nós de requisitos muito grandes e descritivos com bastante texto, evitando que o início de um nó fique perdido no meio de uma página.

Exemplo de `strictdoc_config.py`:

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_features=[
            "HTML2PDF",
        ],
        html2pdf_forced_page_break_nodes=[
            "REQUIREMENT"
        ],
    )
    return config
```

### 23.7. Integração de relatórios de teste

- **MID (Seção):** `74291dc6cfae47d2bae33066024f3807`
- **MID (Texto):** `07e78a4847554fbd87c44d7b11133f68`

O StrictDoc pode ler arquivos de relatórios de teste de diversas ferramentas de teste como conteúdo SDoc, permitindo estabelecer rastreabilidade entre requisitos, casos de teste e resultados de teste.

Para habilitar a rastreabilidade de relatórios de teste importados, ative `REQUIREMENT_TO_SOURCE_TRACEABILITY`. Recomenda-se fornecer uma pasta dedicada para arquivos XML de relatórios de teste para não misturar conteúdo SDoc escrito por humanos com relatórios gerados automaticamente.

```python
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    config = ProjectConfig(
        project_features=[
            "REQUIREMENT_TO_SOURCE_TRACEABILITY",
        ],
        include_doc_paths=[
            "/docs/**",
            # Pasta dedicada onde o StrictDoc encontra arquivos JUnit XML.
            "/reports/**",
        ],
    )
    return config
```

#### 23.7.1. JUnit XML

- **MID (Seção):** `e9c94abacb12425980aec8ed7ee752cb`
- **MID (Texto):** `eba63ebd45624139a8773cf42fe7d670`

O formato JUnit XML é majoritariamente idêntico entre as diferentes ferramentas que o produzem, mas existem diferenças sutis que precisam ser tratadas caso a caso. O StrictDoc suporta diversas variantes de JUnit XML. Para serem descobertos pelo StrictDoc, os arquivos XML devem ter uma das seguintes extensões:

| Ferramenta | Extensão |
| --- | --- |
| Pytest | `.pytest.junit.xml` |
| CTest | `.ctest.junit.xml` |
| Google Test | `.gtest.junit.xml` |
| LLVM Integrated Tester (LIT) | `.lit.junit.xml` |
| cargo-nextest | `.nextest.junit.xml` |

> [!NOTE]
> Com as variantes existentes de JUnit XML já implementadas, deve ser simples adicionar mais ferramentas caso suas saídas apresentem diferenças.

> [!WARNING]
> O status do recurso JUnit XML é experimental. A funcionalidade foi implementada e passa nos testes básicos de integração, mas ainda não recebeu testes suficientes por parte dos usuários. A própria documentação do StrictDoc já utiliza esse recurso e a rastreabilidade JUnit XML fará parte do pacote de qualificação do StrictDoc. Espera-se que o JUnit XML torne-se um recurso estável até, no máximo, o 4º trimestre de 2025.

#### 23.7.2. Especificidades de JUnit XML do LLVM Integrated Tester

- **MID (Seção):** `06d9dbbeca204f5e8d0042e142b615bd`
