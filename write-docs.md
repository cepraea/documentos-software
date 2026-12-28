# Docs as code[¶](https://www.writethedocs.org/guide/docs-as-code/#docs-as-code)

autor: [Eric Holscher](http://ericholscher.com/) e a comunidade Write the Docs

Documentação como Código (*Docs as Code*) refere-se a uma filosofia que defende que você deve escrever a documentação usando as mesmas ferramentas que usa para escrever o código:

- Rastreadores de Problemas
- Controle de versão (Git)
- Marcação de texto simples (Markdown, reStructuredText, Asciidoc)
- Revisões de código
- Testes automatizados

Isso significa seguir os mesmos fluxos de trabalho das equipes de desenvolvimento e estar integrado à equipe de produto. Isso possibilita uma cultura em que redatores e desenvolvedores se sentem responsáveis ​​pela documentação e trabalham juntos para torná-la a melhor possível.

Em geral, uma abordagem *de Documentação como Código* oferece os seguintes benefícios:

- Os redatores se integram melhor às equipes de desenvolvimento.
- Os desenvolvedores costumam escrever um primeiro rascunho da documentação.
- Você pode bloquear a incorporação de novos recursos se eles não incluírem documentação, o que incentiva os desenvolvedores a escreverem sobre os recursos enquanto eles ainda estão em desenvolvimento.

Há muito mais envolvido na criação de um fluxo de trabalho *de Documentação como Código* adequado.

## Recomendamos a leitura de alguns livros

- [Documentação como código: Colabore e automatize para aprimorar a documentação técnica](https://www.amazon.com/Docs-Like-Code-Collaborate-Documentation-ebook/dp/B0BPN3YYSX/) - Anne Gentle
- [Redação Técnica Moderna: Uma Introdução à Documentação de Software](https://www.amazon.com/Modern-Technical-Writing-Introduction-Documentation-ebook/dp/B01A2QL9SS) - Andrew Etter
- [Criando Documentação para o Sucesso: Uma Abordagem Abrangente para Documentação de Desenvolvedores](https://www.amazon.com/Crafting-Docs-Success-End-End-ebook/dp/B0CD9RHQ4F/) - Diana Lakatos

Além disso, existe um conjunto de ferramentas de código aberto que demonstra como a abordagem de documentação como código pode ser implementada.

- [docToolchain](/docToolchain/README2.md)

## *ocumentação como código em Write the Docs [¶](https://www.writethedocs.org/guide/docs-as-code/#docs-as-code-at-write-the-docs)

Ao longo dos anos, o Write the Docs realizou diversas palestras que abordaram esse tema.

# Palestras e recursos sobre Docs as Code

## Conferências Write the Docs (2015–2022)

| Ano  | Região           | Palestrantes / Organização                                    | Resumo e vídeo                                                                                                                                                                                                                                                                                                                                                                                        |
| ---- | ---------------- | ------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2015 | América do Norte | Riona MacNamara (Google)                                      | Falou sobre como a adoção do *Docs as Code* transformou completamente a forma como o Google produz documentação. Assista à [palestra de Riona MacNamara sobre Docs as Code no Google](https://www.youtube.com/watch?v=EnB8GtPuauw).                                                                                                                                                                                                             |
| 2016 | América do Norte | Representantes da Rackspace, Microsoft, Balsamiq e Twitter    | Discussão em grupo sobre como essas empresas estão adotando práticas de *Docs as Code*. Assista ao [painel sobre Docs as Code com Rackspace, Microsoft, Balsamiq e Twitter](https://www.youtube.com/watch?v=Y2TGwUPb8R4).                                                                                                                                                                                                                       |
| 2016 | Europa           | Margaret Eker e Jennifer Rondeau (Rackspace e Capital One)    | Apresentação sobre conceitos e práticas de *Docs as Code*. Assista à [apresentação de Margaret Eker e Jennifer Rondeau sobre Docs as Code](https://www.youtube.com/watch?v=JvRd7MmAxPw).                                                                                                                                                                                                                                                        |
| 2016 | Europa           | Rachel Whitten (Pantheon)                                     | Apresentação sobre a implementação de abordagens de *Docs as Code*. Assista à [apresentação de Rachel Whitten sobre implementação de Docs as Code](https://www.youtube.com/watch?v=dHdBsNxtKeI).                                                                                                                                                                                                                                                |
| 2017 | América do Norte | Jodie Putrino (F5)                                            | Relato prático da experiência desenvolvendo documentação como código. Assista ao [relato de Jodie Putrino sobre documentação como código na F5](https://www.youtube.com/watch?v=Mzu-c-FoOdw).                                                                                                                                                                                                                                                   |
| 2018 | Europa           | Predrag Mandic                                                | Falou sobre como o princípio *Docs as Code* economiza dinheiro e tempo, capacita os documentadores, simplifica processos de documentação de testes e traz satisfação a uma base diversificada de clientes. Assista à [palestra de Predrag Mandic sobre benefícios de Docs as Code](https://www.youtube.com/watch?v=oW7rWJ2xNZU).                                                                                                                |
| 2019 | Europa           | Jen Lambourne (Serviço Digital do Governo do Reino Unido)     | Compartilhou a experiência do Serviço Digital do Governo do Reino Unido ao adotar uma abordagem de *Docs as Code*. Assista à [palestra de Jen Lambourne sobre Docs as Code no Governo do Reino Unido](https://www.youtube.com/watch?v=Ql9Il7tssik).                                                                                                                                                                                             |
| 2020 | Europa           | Diana Lakatos (platformOS)                                    | Apresentou processos totalmente remotos desenvolvidos pela platformOS para ajudar membros da comunidade a contribuir com conteúdo e código para o portal de desenvolvedores, incluindo os motivos da adoção de *Docs as Code*, o fluxo de trabalho editorial para colaboradores e a implementação via GitHub. Assista à [palestra de Diana Lakatos sobre fluxos editoriais remotos na platformOS](https://www.youtube.com/watch?v=zm5Iw7jsyC4). |
| 2021 | América do Norte | Swapnil Ogale                                                 | Compartilhou sua visão sobre a transição de ferramentas tradicionais de escrita técnica para uma abordagem de *Docs as Code*. Assista à [palestra de Swapnil Ogale sobre transição para Docs as Code](https://www.youtube.com/watch?v=FQ7DkPOw3Cc).                                                                                                                                                                                             |
| 2022 | América do Norte | Marcia Riefer Johnston e Dave May (Amazon Web Services — AWS) | Contaram a história da transição de sua equipe para *Docs as Code*: o que funcionou, o que não funcionou e quais são os próximos passos. Assista à [palestra de Marcia Riefer Johnston e Dave May sobre Docs as Code na AWS](https://www.youtube.com/watch?v=Cxuo3udElcE).                                                                                                                                                                     |

Os conceitos de *Docs as Code* são amplamente praticados na indústria de software e estão sendo cada vez mais adotados pela comunidade de desenvolvedores.

---

## *Docs as Code* em outras conferências, videoaulas e artigos

A abordagem já foi apresentada em diversas outras conferências ou em transmissões em vídeo por diferentes palestrantes.

| Ano | Evento / Canal | Local | Palestrantes | Conteúdo e link |
| --- | --- | --- | --- | --- |
| 2017 | Software Architecture Summit 2017 | Berlim, Alemanha | Gernot Starke e Ralf D. Müller | Workshop de meio dia: [Guia do Mochileiro para Documentação de Arquitetura](https://software-architecture-summit.de/softwarearchitektur/hitchhikers-guide-to-architecture-documentation/). |
| 2018 | *I'd Rather Be Writing* | Online | Tom Johnson | [Apresentação sobre ferramentas e fluxos de trabalho de Docs as Code](https://www.youtube.com/watch?v=Z3e_38WS-2Q). |
| 2018 | Greach | Madrid, Espanha | Ralf D. Müller | [Docs as Code: arc42, AsciiDoc, Gradle e outros combinados](https://www.youtube.com/watch?v=GkXpe-tZtNg). |
| 2018 | FrOSCon | Sankt Augustin, Alemanha | Christoph Stoettner | [Documentação com qualquer editor](https://media.ccc.de/v/froscon2018-2192-documentation_with_any_editor). |

---

## Veja também

Navegue por palestras e artigos da newsletter no [índice de tópicos sobre Docs as Code do Write the Docs](https://www.writethedocs.org/topics/#docs-as-code).


Veja também

Navegue por palestras e artigos da newsletter sobre [documentação como código](https://www.writethedocs.org/topics/#docs-as-code) em nosso índice de tópicos.
