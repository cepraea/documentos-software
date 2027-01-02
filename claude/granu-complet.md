# CST-010 | Como construir e validar o universo de referência

**Proposta operacional complementar à REF-MET-001 v0.3.0**  
**Estado** — Para ensaio. Sem homologação, revisão independente ou comprovação de ausência de viés.

## 1. Decisão que o procedimento deve sustentar

Para uma tarefa e uma versão identificadas, quais informações são necessárias para que uma resposta atenda ao pedido? Quais diferenças precisam permanecer reconhecíveis para que o destinatário interprete ou utilize a informação corretamente?

**Regra central.** Um item entra no denominador porque sua ausência compromete um critério da tarefa. A frequência com que ele aparece nas respostas, a facilidade de encontrá-lo e a preferência de um avaliador não justificam sua inclusão.

| Símbolo | Objeto | Unidade de contagem |
| :---: | --- | --- |
| `U_0` | Inventário de candidatos, incluindo exclusões e pendências | Candidato identificado |
| `U_e` | Conjunto de obrigações informacionais aplicáveis, necessárias e sem duplicação | Uma obrigação avaliável por ID |
| `U_c` | Subconjunto de U_e classificado como integralmente representado segundo `EST-001` | Um ID de U_e, contado uma vez |
| `D_r` | Distinções cuja perda altera uma interpretação, decisão, ação ou critério exigido | Um par e a diferença observável, em contexto determinado |
| `D_c` | Subconjunto de D_r cuja perda impede o aceite por critério explícito | Uma distinção crítica |

Os conjuntos e suas quantidades são objetos diferentes.
Por exemplo, em um universo de três obrigações, `U_e` é a lista identificada e `|U_e| = 3` é o denominador.
A granularidade dos registros da resposta pode diferir da unidade de contagem do referencial.

## 2. Preparar a avaliação antes da leitura das respostas

Registre:

- o pedido original,
- a finalidade,
- o público,
- a ação ou decisão esperada,
- os limites,
- os critérios de aceite
- as exclusões.
- Diferencie instruções expressas de interpretações propostas.
- Preserve a versão ou uma cópia das fontes.
- Se duas interpretações igualmente plausíveis mudarem o denominador, apresente os dois cenários como condicionais ou registre a decisão necessária.
- Não escolha a interpretação que favorece uma resposta.

**Referencial delimitado**:
Quando o pedido nomeia uma lista, um contrato ou uma seção específica:
1. Declare quais partes integram a referência.
2. Examine todas elas e registre um destino para cada trecho pertinente.
3. O encerramento exige conseguir recuperar esse inventário.

**Referencial aberto**:
Quando a tarefa não determina todas as fontes:
1. Registre de antemão quais perguntas auxiliares serão pesquisadas, onde, em que período, com quais consultas e sob quais critérios de pertinência e autoridade.
2. Inclua uma busca por exceções e contraexemplos.
3. Para encerrar a busca, execute o plano e uma rodada adicional de contestação.
4. Se a rodada identificar nova obrigação necessária, atualize o inventário e repita a contestação.
5. Se o recurso disponível acabar antes disso, declare a limitação e mantenha a referência provisória.
6. A ausência de novidades em uma rodada não prova exaustividade.

**Separação de funções**:
1. Quem constrói a referência trabalha, sempre que possível, sem acesso às respostas avaliadas, à autoria e às notas.
2. Quem revisa produz primeiro uma lista independente a partir do mesmo pedido e das fontes.
3. Depois, ambos comparam a união das listas.
4. Registre se houve acesso prévio às respostas.
5. Nesse caso, classifique a construção como retrospectiva.
6. Uma segunda leitura pelo mesmo autor não demonstra independência.

## 3. Procedimento de construção

| ID | Operação | Execução e registro esperado |
| --- | --- | --- |
| `UE-01` | Delimitar | Atribuir ID a cada obrigação do pedido ou do aceite. Registrar a origem literal e o resultado que ela exige. |
| `UE-02` | Extrair por finalidade | Para cada obrigação, perguntar o que o destinatário precisa saber, distinguir ou executar para satisfazê-la. Registrar cada candidato mesmo que ainda falte evidência. |
| `UE-03` | Extrair por fonte | Em percurso separado, examinar as fontes pertinentes em busca de definições, condições, limites e exceções. Vincular cada candidato ao trecho e à obrigação correspondente. |
| `UE-04` | Normalizar | Unificar paráfrases. Preservar negações, condições e quantificadores. Distinguir componentes obrigatórios em conjunto de alternativas igualmente válidas. Manter os IDs de origem. |
| `UE-05` | Testar necessidade | Construir uma resposta mínima que cumpra o critério e retirar apenas o conteúdo do candidato, inclusive paráfrases. Registrar qual resultado se torna impossível, incorreto ou indeterminável. Se uma alternativa ainda satisfaz o mesmo critério, registrar a equivalência. |
| `UE-06` | Classificar | Aplicar a tabela de decisão da seção 4. Para cada exclusão, registrar ID, fundamento e possibilidade de revisão. Uma fonte inacessível não torna dispensável uma informação necessária. |
| `UE-07` | Derivar distinções | Aplicar o procedimento da seção 5 aos conceitos que podem ser confundidos ou que produzem consequências diferentes. |
| `UE-08` | Contestar | Comparar as listas independentes, inclusive itens exclusivos de um avaliador. Examinar exclusões e buscar uma resposta que cumpra toda a lista mas falhe na tarefa. Registrar e resolver divergências com evidência. |
| `UE-09` | Fixar a versão | Aplicar os controles da seção 6. Registrar versão, data, responsáveis, decisões, unidades, distinções e regras de correspondência. Preservar uma cópia antes de pontuar. |
| `UE-10` | Aplicar | Comparar todas as respostas da mesma rodada à mesma versão. Vincular cada classificação ao trecho correspondente. Se surgir lacuna no referencial, seguir a regra de revisão da seção 6. |

## 4. Regra de inclusão e unidade de contagem

A classificação segue a ordem da tabela. Uma equivalência recebe o destino final do seu ID canônico. O avaliador registra uma decisão por candidato e preserva os vínculos da decisão anterior em caso de revisão.

| Situação | Decisão | Efeito no denominador |
| --- | --- | --- |
| Duas formulações satisfazem a mesma obrigação | Vincular ao ID canônico como equivalência | Contar uma única vez |
| O item cai em exclusão expressa ou é comprovadamente inaplicável | Excluir com justificativa | Não contar |
| A aplicabilidade, o significado ou a autorização para exigir o item permanece indefinida | Registrar pendência | Se puder alterar o resultado, impedir a fixação definitiva |
| A tarefa exige expressamente a informação ou sua ausência inviabiliza um critério demonstrável | Incluir, com regra de reconhecimento e vínculo à origem | Contar uma vez |
| A informação apenas enriquece o conteúdo e a remoção preserva o aceite | Registrar como complementar | Não contar |
| A análise não permite decidir entre as situações anteriores | Registrar pendência | Manter o referencial provisório |

**Controle de peso.** Uma obrigação com componentes conjuntos pode exigir todos para receber `EST-001`. Se o critério avaliar o grupo, contabilize o grupo e preserve os componentes como elementos de diagnóstico. Se a tarefa avaliar os componentes separadamente, contabilize os componentes e mantenha o grupo como organizador. Nunca conte simultaneamente o grupo e seus componentes pelo mesmo conteúdo. Registre a escolha antes da pontuação.

**Critério de correspondência.** Descreva o significado mínimo, as formulações alternativas aceitas, os elementos conjuntivos e pelo menos um caso de fronteira. Uma menção ao tema não satisfaz por si só o conteúdo esperado. Não exija coincidência literal, salvo pedido expresso. Avalie a correção factual e a sustentação separadamente.

## 5. Aplicação a D_r e D_c

1. Percorra cada obrigação e identifique alternativas, estados vizinhos, limites, exceções, níveis de permissão e termos passíveis de confusão. Consulte os critérios INC-DST-001 a 007 da proposta v0.3.0. Registre também distinções impostas diretamente pela tarefa, ainda que estejam mal representadas em U_0.
2. Para cada par, formule dois casos idênticos em tudo o que for relevante, alterando apenas a propriedade que distingue os elementos. Registre o resultado exigido em cada caso. O resultado pode ser uma interpretação, além de uma ação.
3. Inclua em D_r se a troca puder causar erro relevante para a finalidade e houver critério observável para detectar a confusão. Mantenha a justificativa de exclusão dos demais candidatos. A ordem A/B ou B/A não duplica o par no mesmo contexto.
4. Inclua em D_c apenas quando a perda impedir um critério indispensável de aceite. Registre o ID desse critério. Se a criticidade for desconhecida e puder alterar o aceite, registre a pendência.
5. Teste uma versão em que os dois elementos foram fundidos. O avaliador deve detectar a perda. Se a fusão passar, revise a regra de distinção. Se revelar uma obrigação indispensável ausente de U_e, retorne a UE-02 antes de fixar a versão.

**Exemplo do domínio esportivo.** Para a regra “não respondeu” não equivale a “indisponível”, mantenha atleta e atividade constantes. No caso A não há resposta. No caso B há declaração explícita de indisponibilidade. O resultado exigido é conseguir recuperar qual fato ocorreu. Uma representação que grave ambos apenas como “indisponível” perde a distinção. Um total agregado de pessoas ainda sem disponibilidade confirmada não basta, sozinho, para provar que os registros individuais foram fundidos. A verificação deve alcançar o objeto exigido pelo critério.

## 6. Validação, encerramento e revisão

| Controle | Evidência de passagem | Se falhar |
|---|---|---|
| V-01 · Pedido → referência | Cada obrigação informacional tem ID em U_e ou condição de aplicabilidade resolvida. Obrigações de formato e execução têm verificação própria. | Procurar omissões ou separar a obrigação não informacional. |
| V-02 · Referência → pedido | Cada item de U_e e D_r possui origem, justificativa e regra observável. Cada elemento de D_c aponta para o aceite. | Revisar a inclusão sem apagar o histórico. |
| V-03 · Inventário | Cada candidato tem um destino. Não há contagem duplicada, ID sem origem ou conflito determinante pendente. | Manter provisório. |
| V-04 · Necessidade | A retirada do significado obrigatório faz falhar o critério previsto. Paráfrases válidas e mudanças de ordem preservam a decisão. | Corrigir a unidade ou a regra de reconhecimento. |
| V-05 · Suficiência no escopo | Uma tentativa documentada de produzir uma resposta que cubra a lista e falhe no resultado não deixou contraexemplo relevante sem tratamento. | Corrigir U_e ou o teste de resultado, conforme a causa. |
| V-06 · Distinções | Toda distinção crítica foi testada com casos contrastantes, incluindo uma fusão incorreta. | Revisar o par, o critério ou a criticidade. |
| V-07 · Independência | Para alegar revisão independente, existem listas iniciais separadas, decisões divergentes e sua resolução. A exposição às respostas foi declarada. | Limitar a conclusão a uma referência provisória ou retrospectiva, conforme o caso. |
| V-08 · Comparabilidade | As respostas a comparar usam a mesma finalidade, o mesmo recorte, a mesma versão e a mesma unidade de contagem. | Separar cenários ou repetir a pontuação de todas as respostas. |

O perfil Leve pode trabalhar com um recorte provisório identificado. Uma comparação apresentada como independente exige evidência de revisão independente. Para o perfil Auditável, preserve também as versões anteriores, as justificativas individuais e o registro da autoridade competente quando houver decisão de escopo. Uma discordância metodológica se resolve confrontando critérios e fontes. Alterações de produto, escopo ou aceite dependem da autoridade responsável.

**Descoberta tardia.** Registre a lacuna, sua origem, a data de descoberta e o efeito esperado. Uma resposta pode revelar uma candidata, mas a inclusão requer justificativa independente no pedido ou nas fontes. Mantenha a pontuação anterior associada à versão original. Para uma nova comparação, fixe outra versão e reaplique-a a todas as respostas. Não use a versão revisada como prova de avaliação cega da mesma amostra.

## 7. Medição e limite da conclusão

Para |U_e| > 0, calcule a cobertura integral observada como 100 × |U_c| / |U_e|. Registre separadamente quantidades de EST-001, EST-002, EST-003 e EST-005. A soma deve ser igual a |U_e|. Os itens comprovadamente não aplicáveis ficam fora do denominador, com justificativa. Se |U_e| = 0, não emita percentual.

Uma pendência sobre o que deveria entrar em U_e afeta o referencial. Uma incerteza sobre o que uma resposta cobriu em um universo já fixado recebe EST-005 e permanece no denominador. Havendo k casos EST-005, a cobertura integral possível varia de 100 × |U_c| / |U_e| até 100 × (|U_c| + k) / |U_e|, mantendo os demais estados. Essa faixa expressa a incerteza de classificação, sem interpretação estatística.

A aprovação de uma resposta depende ainda dos critérios de correção, sustentação e uso aplicáveis. Uma falha crítica prevalece sobre o percentual. A presença de todo o conteúdo só demonstra cobertura da referência examinada.

## 8. Demonstração retrospectiva com a pergunta sobre requisito

**Pedido original.** “O que é requisito?” A pergunta isolada não exige cobrir todos os sentidos do IREB. Para tornar o exemplo testável, adota-se aqui a finalidade ilustrativa de explicar os três sentidos da entrada *Requirement* do glossário CPRE [F4]. Cada sentido tem o mesmo peso. A definição do recorte é posterior às respostas já vistas nesta conversa.

| ID | Obrigação com origem em F4 | Conteúdo exigido para EST-001 | Efeito da remoção |
|---|---|---|---|
| UE-R01 | Sentido 1 | Necessidade percebida por uma parte interessada | Perde-se o sentido da necessidade percebida. |
| UE-R02 | Sentido 2 | Capacidade ou propriedade que se exige de um sistema, abrangendo ambas as possibilidades | Perde-se o sentido da exigência dirigida ao sistema. |
| UE-R03 | Sentido 3 | Representação documentada de uma necessidade, capacidade ou propriedade, abrangendo as três possibilidades | Perde-se o sentido documental. |

Decisões de seleção para o exemplo:

| Candidato | Destino | Justificativa |
|---|---|---|
| “Característica exigida do sistema”, quando equivalente a propriedade | Vinculado a UE-R02 | A mesma propriedade não ganha um segundo ponto por paráfrase. |
| Separar capacidade e propriedade dentro de UE-R02 | Dois componentes de diagnóstico | O contrato pontua o sentido completo. Somente uma das alternativas representa cobertura parcial. |
| Método de redação | Complementar | O pedido delimitado exige explicar os sentidos. Pode ser atendido sem ensinar a redigir. |
| Critério de teste de software | Fora do recorte | A entrada examinada não exige demonstrar implementação. |
| Necessidade percebida × representação documentada | Distinção relevante | A declaração de uma necessidade e o documento que a registra têm papéis diferentes. Uma mesma frase pode expressar ambos. A distinção não exige documentos separados. |

### Ensaio de sensibilidade da contagem

A resposta construída para o ensaio foi “Um requisito pode ser a representação documentada de uma necessidade, de uma capacidade ou de uma propriedade.”

| Referencial ilustrativo | Total | Integral | Ausente | Cobertura |
|---|---:|---:|---:|---:|
| Um ponto por sentido, com grupos de tamanhos 1, 2 e 3 | 3 | 1 | 2 | 33,33% |
| Um ponto por proposição da decomposição original | 6 | 3 | 3 | 50,00% |

A resposta menciona necessidade, capacidade e propriedade como conteúdos documentados. Ela não afirma que uma necessidade percebida por uma parte interessada já é um sentido de requisito, nem que capacidades e propriedades exigidas do sistema constituem outro. Na segunda contagem, o sentido documental recebe metade do peso. Neste caso, a diferença de 16,67 pontos percentuais resulta da escolha de pesos. Nos casos com sentidos incompletos, também faz diferença exigir o grupo inteiro para pontuar. Para a finalidade declarada no exemplo, vale a primeira linha.

### Verificação reproduzível da pontuação

Considere seis variáveis binárias. A primeira indica o sentido 1. A segunda e a terceira indicam as duas possibilidades do sentido 2. As três últimas indicam as três possibilidades do sentido 3. Cada variável representa o conteúdo em seu contexto, e não apenas a ocorrência de uma palavra.

O teste abaixo percorre as 64 combinações formais. O cálculo por sentido completo e o cálculo por proposição coincidiram em 12 e divergiram em 52. A comparação usa frações sem arredondamento. O teste também verifica que acrescentar conteúdo correto não reduz a contagem de sentidos completos.

~~~python
from itertools import product

def pontos(bits):
    a, b, c, d, e, f = bits
    return a + b*c + d*e*f

iguais = diferentes = 0
for bits in product((0, 1), repeat=6):
    # Comparar pontos(bits)/3 com sum(bits)/6.
    if 2 * pontos(bits) == sum(bits):
        iguais += 1
    else:
        diferentes += 1
    for i in range(6):
        ampliado = bits[:i] + (1,) + bits[i+1:]
        assert pontos(ampliado) >= pontos(bits)

assert (iguais, diferentes) == (12, 52)
print(iguais, diferentes)
~~~

A proporção 52/64 não estima a frequência da divergência em respostas reais. As combinações não foram amostradas de respostas e não há premissa de que sejam igualmente prováveis. O teste começa depois da classificação semântica. Ele não avalia se diferentes pessoas concordam sobre a presença das proposições.

### Controles de comportamento esperado

| Alteração controlada | Resultado que a regra deve produzir |
|---|---|
| Repetir a resposta documental duas vezes | Manter 1/3 integral. |
| Apresentar os três sentidos completos em uma frase ou em seis registros | Manter 3/3 integrais com o contrato por sentido. |
| Omitir “propriedade” apenas do sentido 2, preservando os demais sentidos completos | Registrar 2/3 integrais e 1/3 parcial. |
| Acrescentar um tutorial de redação sem recuperar os dois sentidos ausentes | Manter 1/3 integral. |
| Localizar, após a pontuação, um novo critério considerado obrigatório | Registrar proposta de revisão e preservar a nota antiga vinculada ao contrato anterior. |

**Releitura do exemplo anterior de 100% e 30%.** A lista curta previa definição, finalidade e exemplo. A longa acrescentava sete itens sobre elaboração e auditoria. Os cálculos 3/3 e 3/10 são coerentes com as premissas ilustrativas. O exemplo não demonstrou a necessidade nem a suficiência dos dez itens. Ele alterou a finalidade e o denominador simultaneamente. Para avaliar a capacidade de auditar, inclua um exercício com um defeito conhecido e examine se o destinatário consegue localizá-lo e justificá-lo. O desempenho nesse exercício é uma evidência diferente da presença de conteúdo na resposta.

## 9. Registro mínimo reutilizável

Copie este bloco para cada rodada. Registre as classificações das respostas em separado, depois de identificar a versão de referência.

~~~text
Rodada | finalidade | critérios | limites | perfil | versão | data
Tipo de referência | fontes e versões | recorte ou plano de busca | regra de encerramento
Exposição prévia às respostas | construtor | revisor | divergências | resolução

Candidato | ID de origem | fonte e trecho | significado | critério afetado
Teste de remoção | consequência | decisão | justificativa | ID canônico
Componentes obrigatórios | alternativas válidas | caso de fronteira | unidade de contagem

Distinção | ID de origem | contexto | A | B | diferença observável | consequência
Criticidade | critério de aceite | resultado da fusão | decisão | justificativa

Controle V-01 a V-08 | resultado | evidência | pendência | limite da conclusão
Versão fixada | U_e | D_r | D_c | exclusões | limitações

Resposta | versão de referência | unidade | trecho | estado | justificativa
Totais por estado | denominador | cobertura | falhas críticas | conclusão autorizada
Revisão | alteração | motivo independente | afetados | versões reavaliadas
~~~

## 10. Fundamentação e limites de transferência

- **[F1]** [Cochrane Handbook, capítulo 3, seção 3.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-03). Fundamenta a definição prévia dos critérios de inclusão e exclusão e a justificativa de mudanças posteriores.
- **[F2]** [Cochrane Handbook, capítulo 4, seção 4.6, quadro 4.6.c](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04). Fundamenta a seleção independente e a resolução previamente planejada de divergências em revisões de estudos. O uso aqui é uma adaptação à seleção de unidades informacionais.
- **[F3]** [TREC 2024 RAG, plano de avaliação, etapas 1 a 3](https://trec-rag.github.io/annoucements/evaluation/). Distingue a curadoria de unidades informacionais da avaliação da cobertura nas respostas. Na proposta do TREC, a coleta de trechos pode envolver os próprios sistemas participantes. A separação prévia aqui proposta é uma escolha de desenho para esta aplicação.
- **[F4]** [IREB, CPRE Online Glossary, entrada Requirement, sentidos 1 a 3](https://cpre.ireb.org/en/downloads-and-resources/glossary). Base conceitual do exemplo. A ponderação igual por sentido é uma decisão local de avaliação.

Os códigos UE-01 a UE-10, os controles V-01 a V-08, os testes de retirada e fusão, a regra de parada e a forma de pontuação são propostas deste documento. Nenhuma das fontes comprova a eficácia do procedimento combinado. Antes dos ensaios HIP-001 a HIP-008, registre qual referência cada ensaio usa e quais afirmações ela permite testar.
