---
topico: exame-fisico-geral/avaliacao-geral/pele-mucosas-e-faneros
revisao: pendente
minutos: 8
caso:
  titulo: "\"Será que é alergia?\""
  texto: Menina de 4 anos, com febre desde a manhã. Apareceram pintas vermelhas na perna. A mãe pergunta se foi algo que ela comeu.
  figura: manchas-escuras
---

::: pergunta
titulo: "Encoste um vidro na pele dela. O que acontece com as manchas?"
figura: manchas-escuras
aperta: { figura: manchas-escuras-vidro, texto: Aperte a figura para encostar o vidro }
opcoes:
  - texto: Somem debaixo do vidro
    retorno: "Aperte de novo e compare. Embaixo do vidro, elas têm a mesma cor da pele ao lado."
  - texto: Continuam ali
    retorno: "Isso. O aperto não tirou a cor."
    certa: true
explica: "Se a mancha **fica**, o sangue já saiu do vaso, e apertar não o empurra de volta. A alergia comum não faz isso."
:::

::: compara
titulo: Aperte as duas e sinta a diferença
estados:
  - nome: Some
    figura: manchas-claras
    aperta: { figura: manchas-claras-vidro, texto: Aperte para encostar o vidro }
    texto: "O sangue está **dentro** do vaso, que abriu demais. Apertou, ele sai, e a pele clareia. É o vermelho da alergia, do sol e de muitas viroses."
  - nome: Fica
    figura: manchas-escuras
    aperta: { figura: manchas-escuras-vidro, texto: Aperte para encostar o vidro }
    texto: "O sangue está **fora** do vaso. Apertar não muda nada. É mancha **hemorrágica**."
:::

::: pergunta
titulo: "Febre e manchas que não somem. O que você faz com a menina?"
opcoes:
  - texto: "Antialérgico, e volta amanhã"
    retorno: "A mancha da alergia some quando você aperta. Esta não some, e amanhã pode ser tarde."
  - texto: "Hemograma, e espero o resultado"
    retorno: "O hemograma entra na coleta. Mas o antibiótico não espera por ele."
  - texto: "Chamo ajuda, pego uma veia e trato agora"
    retorno: "Isso. Febre com mancha que fica é emergência até prova em contrário."
    certa: true
explica: "Pode ser **doença meningocócica**, que piora em horas. Acesso, volume, culturas e **antibiótico cedo**. Tire toda a roupa dela: outras manchas podem estar escondidas."
:::

::: compara
titulo: Três nomes para o sangue fora do vaso
estados:
  - nome: Petéquias
    figura: petequias
    texto: "Em **ponto**. Pequenas, de até 1 cm."
  - nome: Víbices
    figura: vibices
    texto: "Em **linha**, como um risco."
  - nome: Equimose
    figura: equimose
    texto: "Em **placa**, com mais de 1 cm. Muda de cor com os dias: vermelha, roxa, azul e amarela."
:::

::: toque
titulo: "Agora, a palidez. Onde ela aparece melhor?"
texto: A pálpebra de baixo está puxada. Toque no lugar que mais ajuda.
figura: olho-normal
alvo: { x0: 0.26, y0: 0.55, x1: 0.76, y1: 0.73 }
zonas:
  - { x0: 0, y0: 0, x1: 1, y1: 0.55, texto: "No branco do olho você procura o amarelo. Para a palidez, desça um pouco." }
  - { x0: 0, y0: 0.73, x1: 1, y1: 1, texto: "Aqui é o dedo que puxa. Olhe a faixa que ele deixou à mostra." }
perto: "Procure a faixa vermelha, na borda da pálpebra de baixo."
explica: "É a **rima da conjuntiva**. Sem anemia, a borda é bem vermelha e o resto é mais claro. São **duas cores**."
depois:
  - { forma: letra, x: 0.5, y: 0.655, texto: "1", cor: ok, rotulo: "Borda vermelha: a rima" }
:::

::: pergunta
titulo: Em qual destes olhos você desconfia de anemia?
opcoes:
  - figura: olho-normal
    texto: Borda vermelha
    retorno: "Aqui há duas cores: a borda vermelha e o resto mais claro. É o normal."
  - figura: olho-palido
    texto: Tudo da mesma cor
    retorno: "Isso. A borda perdeu o vermelho, e tudo ficou pálido por igual."
    certa: true
  - figura: olho-amarelo
    texto: Branco do olho amarelo
    retorno: "Aqui o branco do olho ficou amarelo. É outra pergunta: bilirrubina."
explica: "É o lugar que **mais aumenta a suspeita** de anemia. Depois dele, as pregas da palma da mão. A unha não ajuda. E mucosa corada **não descarta**: na dúvida, peça o hemograma."
:::

::: pergunta
titulo: "Pele amarela, olhos brancos. Qual pergunta resolve?"
opcoes:
  - texto: "\"Tem comido muita cenoura ou mamão?\""
    retorno: "Isso. O pigmento desses alimentos pinta a pele e poupa o olho."
    certa: true
  - texto: "\"Já teve hepatite?\""
    retorno: "Na hepatite, o olho amarela antes da pele. Os dela estão brancos."
  - texto: "\"A urina está escura?\""
    retorno: "Urina escura acompanha a bilirrubina alta. Aí o olho também estaria amarelo."
explica: "É a **carotenodermia**, que não faz mal. Aparece mais nas palmas e nas plantas. Guarde a regra: pele amarela com olho e boca poupados **não é icterícia**."
:::

::: compara
titulo: "Icterícia: os três primeiros lugares do amarelo"
texto: Sempre perto da janela, com luz natural.
estados:
  - nome: Olho
    figura: olho-amarelo
    texto: "É onde aparece primeiro. Puxe a pálpebra e olhe também a parte **coberta**, que o sol não escurece."
  - nome: Freio da língua
    figura: freio-amarelo
    texto: "Peça que encoste a ponta da língua no céu da boca."
  - nome: Céu da boca
    figura: palato-amarelo
    texto: "Peça que incline a cabeça para trás e abra bem a boca."
:::

::: pergunta
titulo: Olho branco afasta bilirrubina alta?
opcoes:
  - texto: "Afasta. O amarelo aparece logo"
    retorno: "Ele demora. Com bilirrubina de 3, vários examinadores olham e não percebem."
  - texto: "Afasta, se a luz for boa"
    retorno: "A luz natural ajuda muito. Mesmo assim, o começo escapa de muita gente."
  - texto: "Não afasta. O começo passa despercebido"
    retorno: "Isso. Perto do limite, o olho humano falha."
    certa: true
explica: "O amarelo começa a aparecer com **2 a 3 mg/dL** de bilirrubina, o dobro ou o triplo do normal. Nesse ponto, só 7 ou 8 de cada 10 examinadores percebem. Na dúvida, peça o exame."
:::

::: pergunta
titulo: "Dedos azuis. O que você olha para saber de onde vem?"
figura: mao-azul
opcoes:
  - texto: A língua
    retorno: "Isso. A língua é quente e bem irrigada. Ela só fica azul quando falta oxigênio no sangue."
    certa: true
  - texto: As unhas dos pés
    retorno: "Elas também ficam azuis só de frio. Não separam uma causa da outra."
  - texto: A ponta do nariz
    retorno: "O nariz esfria fácil, como os dedos. Você precisa de um lugar sempre quente."
explica: "Se só os dedos estão azuis, pense em frio ou em sangue que passa devagar. **Aqueça a mão** e olhe de novo."
:::

::: compara
titulo: A língua decide
estados:
  - nome: Azul
    figura: lingua-azul
    texto: "**Cianose central.** Falta oxigênio no sangue: pulmão ou coração. Aquecer não muda. Dar oxigênio costuma melhorar."
  - nome: Rosada
    figura: lingua-rosa
    texto: "**Cianose periférica.** O sangue está bom, mas passa devagar: frio, pouca circulação ou veia fechada. Aquecer melhora."
:::

::: pergunta
titulo: "Uma bolinha de 4 mm, com líquido claro dentro. Qual destas é?"
opcoes:
  - figura: lesao-papula
    texto: Pápula
    retorno: "Aqui dentro há células, e não líquido. Se você furar, não sai nada."
  - figura: lesao-bolha
    texto: Bolha
    retorno: "Também tem líquido claro, mas passa de 1 cm. A dele tem 4 mm."
  - figura: lesao-pustula
    texto: Pústula
    retorno: "Aqui o conteúdo é pus, amarelo. O dele é claro."
  - figura: lesao-vesicula
    texto: Vesícula
    retorno: "Isso. Líquido claro e menos de 1 cm."
    certa: true
explica: "Duas perguntas dão o nome: **o que tem dentro** e **passa de 1 cm**? Sólida e pequena, pápula. Líquida e pequena, vesícula. Líquida e grande, bolha. Com pus, pústula."
:::

::: pergunta
titulo: "Cansaço há meses e falta de ferro grave. Qual unha você espera?"
opcoes:
  - figura: unha-vidro
    texto: Vidro de relógio
    retorno: "Esta é curva para fora, com a ponta do dedo larga. Faz pensar em pulmão e coração."
  - figura: unha-colher
    texto: Em colher
    retorno: "Isso. O meio afundou, e uma gota de água ficaria parada ali."
    certa: true
  - figura: unha-sulco
    texto: Sulco atravessado
    retorno: "O sulco marca uma doença que parou o crescimento da unha semanas atrás."
  - figura: unha-descolada
    texto: Descolada
    retorno: "A ponta se soltou do leito. Pense em tireoide acelerada."
explica: "É a **coiloníquia**. Peça hemograma e ferritina, e pergunte **por onde o ferro está saindo**: menstruação, estômago, intestino."
:::

::: pergunta
titulo: "Homem de 60 anos: olhos amarelos, calafrios e dor abaixo das costelas, à direita. Dá para esperar?"
opcoes:
  - texto: "Dá. Remédio para dor e retorno em uma semana"
    retorno: "O calafrio avisa que há infecção. Junto com o amarelo, ela pode estar no caminho da bile."
  - texto: "Não. Pode ser infecção da via biliar"
    retorno: "Isso. Bile parada e bactéria viram infecção no sangue em horas."
    certa: true
  - texto: "Dá, se os olhos não piorarem"
    retorno: "O tom do amarelo não mede a gravidade. A febre com calafrio, sim, mudou tudo."
explica: "Amarelo, febre com calafrio e dor à direita formam a **tríade de Charcot**. Pense em **colangite**. Hoje: culturas, antibiótico, ultrassom e avaliação da cirurgia."
:::

::: fim
titulo: Um pedaço de vidro mudou a noite
desfecho: "Não era alergia. A menina tinha uma doença meningocócica no começo. O antibiótico correu na veia em minutos, e ela voltou para casa em dez dias."
linhas:
  - "**Aperte a mancha.** Some: sangue dentro do vaso. Fica: sangue fora."
  - "**Febre com mancha que fica** é emergência."
  - "**Palidez** na borda da pálpebra. **Amarelo** no olho. **Azul** na língua."
:::

::: resumo
linhas:
  - "**Mancha vermelha:** aperte. Se fica, é sangue fora do vaso."
  - "**Cor:** palidez na borda da pálpebra, amarelo no olho, azul na língua."
  - "**Lesão:** o que tem dentro e se passa de 1 cm."
imagem: pele-mucosas-e-faneros-1
:::

::: gaveta
titulo: "Mancha vermelha: aperte"
resumo: Some ou fica?
passos:
  - "Aperte com o dedo ou com uma lâmina de vidro transparente."
  - "**Sumiu:** sangue dentro do vaso. Eritema, alergia, virose, aranha vascular."
  - "**Ficou:** sangue fora do vaso. Mancha hemorrágica."
  - "**Ficou e tem febre:** emergência. Tire toda a roupa e procure outras."
imagem: fig-10-7
blocos:
  - "conceito:Digitopressão, vitropressão e puntipressão"
  - "ilustracao:fig-10-7"
  - "perola:1"
:::

::: gaveta
titulo: Sangue fora do vaso
resumo: "Ponto, linha ou placa"
pontos:
  - "**Petéquias:** pontos de até 1 cm."
  - "**Víbices:** em linha."
  - "**Equimose:** placa com mais de 1 cm."
  - "**Cor da equimose:** vermelha até 2 dias, roxa até o 4º, azul até o 6º, amarela até o 8º."
imagem: fig-10-8
blocos:
  - "sinal:Manchas hemorrágicas (petéquias, víbices e equimoses)"
  - "ilustracao:fig-10-8"
:::

::: gaveta
titulo: Palidez
resumo: Borda da pálpebra e palma da mão
passos:
  - Puxe a pálpebra de baixo com delicadeza.
  - "Compare a borda com a parte mais perto do olho."
  - "**Duas cores:** normal. **Uma cor só, pálida:** suspeite de anemia."
  - "Olhe também as pregas da palma da mão."
pontos:
  - "**Pele escura:** use a palma, a planta e as mucosas."
  - "**Unha:** não ajuda."
  - "**Mucosa corada** não descarta anemia."
blocos:
  - "conceito:Palidez: onde procurar"
  - "entendimento:O método da rima conjuntival"
  - "sinal:Palidez da rima conjuntival"
  - "ilustracao:pele-mucosas-e-faneros-1"
  - "tabela:O que cada sítio de palidez acrescenta na suspeita de anemia"
  - "pense:1"
:::

::: gaveta
titulo: Amarelo
resumo: "Icterícia: olho, freio da língua, céu da boca"
passos:
  - "Procure luz natural."
  - "Olhe o branco do olho, também sob a pálpebra."
  - "Peça a língua para cima e olhe o freio. Depois, o céu da boca."
pontos:
  - "**Começa a aparecer:** bilirrubina de 2 a 3 mg/dL. Antes disso, só no exame."
  - "**Com febre, calafrio e dor à direita:** colangite. É para hoje."
imagem: fig-10-4
blocos:
  - "conceito:Icterícia: onde procurar"
  - "sinal:Icterícia"
  - "ilustracao:fig-10-4"
  - "conceito:A partir de que nível a icterícia se vê"
  - "relampago:1"
:::

::: gaveta
titulo: Azul
resumo: "Cianose: a língua decide"
pontos:
  - "**Central:** língua azul. Pulmão ou coração. Aquecer não muda."
  - "**Periférica:** língua rosada, dedos azuis. Frio ou circulação lenta. Aquecer melhora."
  - "**Só um braço ou uma perna:** veia fechada."
  - "**Anemia esconde a cianose.** Meça a saturação."
imagem: fig-10-5
blocos:
  - "conceito:Cianose: onde olhar e um esquema prático"
  - "sinal:Cianose"
  - "ilustracao:fig-10-5"
:::

::: gaveta
titulo: Nomes das lesões
resumo: O que tem dentro e o tamanho
pontos:
  - "**Mancha:** só muda a cor. O dedo não sente nada."
  - "**Pápula:** sólida, até 1 cm. **Nódulo:** sólido, mais fundo."
  - "**Vesícula:** líquido, até 1 cm. **Bolha:** líquido, mais de 1 cm."
  - "**Pústula:** com pus."
  - "**Erosão:** perda rasa. **Úlcera:** chega à derme e deixa cicatriz."
imagem: fig-10-1
blocos:
  - "conceito:Um vocabulário de seis grupos"
  - "ilustracao:fig-10-1"
  - "tabela:Resumo operacional das lesões elementares"
  - "ilustracao:fig-10-2"
:::

::: gaveta
titulo: "Unhas, cabelos e pelos"
resumo: O que cada unha conta
pontos:
  - "**Em colher:** falta de ferro grave."
  - "**Em vidro de relógio:** pulmão, coração."
  - "**Sulco atravessado:** uma doença semanas atrás."
  - "**Descolada na ponta:** hipertireoidismo."
  - "**Pontos brancos:** comum em quem é sadio."
imagem: fig-10-6
blocos:
  - "conceito:Cabelos, pelos e unhas"
  - "tabela:Alterações das unhas com nome próprio"
  - "ilustracao:fig-10-6"
  - "sinal:Manobra de Sabouraud (tração dos cabelos)"
:::

::: gaveta
titulo: Como examinar a pele
resumo: "Luz, pele à mostra e comparação"
passos:
  - "Luz natural, ou a mais clara que houver."
  - "Descubra uma região de cada vez."
  - "Olhe a cor da pele e das mucosas."
  - "Passe a polpa de três dedos sobre cada lesão."
  - "Compare com o outro lado do corpo."
  - "Termine nas unhas, no cabelo e nos pelos."
blocos:
  - "conceito:O órgão mais extenso do corpo, examinado em três perguntas"
  - "manobra:Exame da pele, das mucosas e dos fâneros"
  - "checklist:Pele, mucosas e fâneros em 10 passos"
:::

::: gaveta
titulo: O que costuma enganar
resumo: Seis erros comuns
pontos:
  - "**Olhar só a lesão da queixa.** A que decide pode estar em outro lugar."
  - "**Não apertar** a mancha vermelha."
  - "**Procurar palidez na unha.**"
blocos:
  - "conceito:Seis erros que custam achados"
:::

::: gaveta
titulo: Amarelo que não é icterícia
resumo: "Cenoura, gordura e remédio"
nivel: completo
pontos:
  - "**Carotenodermia:** palmas e plantas alaranjadas, olho e boca poupados."
  - "**Gordura no olho:** poupa a volta da íris."
blocos:
  - "conceito:Icterícia × carotenodermia e outras cores amarelas"
  - "entendimento:Esclera ou conjuntiva? Duas leituras da mesma observação"
  - "conceito:Graduação em cruzes e progressão craniocaudal"
:::

::: gaveta
titulo: Outras cores da pele
resumo: "Vitiligo, melasma e outras manchas"
nivel: completo
blocos:
  - "conceito:Discromias comuns"
:::

::: gaveta
titulo: Os dois ângulos da unha
resumo: Qual deles você mediu?
nivel: completo
blocos:
  - "entendimento:Dois ângulos diferentes na mesma unha"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as frases finais
nivel: completo
blocos:
  - "cena:1"
  - "conceito:Onde este tópico encontra os outros"
  - "resumo:1"
:::
