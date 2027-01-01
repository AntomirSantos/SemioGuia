---
topico: sistema-vascular-periferico/exame-vascular-periferico/doenca-venosa-cronica-e-trombose
revisao: pendente
minutos: 10
caso:
  titulo: A perna inchou depois da viagem
  texto: >-
    Helena, 38 anos, desceu do ônibus depois de 12 horas sentada. No dia seguinte, a perna esquerda amanheceu inchada e
    dolorida. A direita está normal.
  figura: panturrilhas
---

::: pergunta
titulo: “Homans negativo, trombose improvável”
texto: >-
  Um colega dobrou o pé de Helena para cima. A panturrilha não doeu, e ele escreveu essa frase na ficha. O que você faz?
figura: homans
opcoes:
  - texto: Confio, porque o sinal clássico deu negativo
    retorno: Ele falha nos dois sentidos. Há trombose sem dor, e dor sem trombose.
  - texto: Repito a manobra, com mais força
    retorno: Mais força só traz mais dor. O sinal continua sem dizer se há coágulo.
  - texto: Não me apoio nisso, e examino a perna toda
    certa: true
    retorno: O sinal de Homans não decide nada sozinho.
explica: >-
  **Nenhum sinal, sozinho, afasta a trombose.** Metade das pessoas com trombose não sente nada. O que ajuda é
  **medir**, **somar** os achados e pedir o exame certo.
:::

::: toque
titulo: Onde passa a fita?
texto: >-
  Para comparar, a fita passa na mesma altura nas duas pernas. Ache o osso saltado abaixo do joelho e desça **10 cm**.
  Toque nessa altura, na perna inchada.
figura: panturrilhas
figuraDepois: panturrilhas-fita
alvo: { x0: 0.42, y0: 0.31, x1: 0.68, y1: 0.48 }
zonas:
  - { x0: 0.4, y0: 0, x1: 0.68, y1: 0.28, texto: "No joelho, a fita mede osso. Desça 10 cm a partir do osso saltado." }
  - { x0: 0.42, y0: 0.55, x1: 0.68, y1: 1, texto: "Aqui a perna já afinou. Suba até a parte mais cheia da panturrilha." }
  - { x0: 0.05, y0: 0, x1: 0.36, y1: 1, texto: "Esta é a direita. Ela também será medida. Comece pela inchada." }
perto: Procure a parte mais cheia da panturrilha.
explica: >-
  Dez centímetros abaixo da **tuberosidade da tíbia**, o osso saltado na frente. Meça as **duas** pernas e anote os dois
  números.
:::

::: pergunta
titulo: 36 e 39 centímetros
texto: A direita mede 36 cm, e a esquerda, 39. O que esses números dizem?
figura: panturrilhas-fita
opcoes:
  - texto: Nada, toda perna tem uma diferença dessas
    retorno: Uma pequena diferença é comum. Acima de **1,5 cm**, já é anormal.
  - texto: A suspeita subiu, e falta confirmar
    certa: true
    retorno: São 3 cm de diferença.
  - texto: É trombose, com certeza
    retorno: Outras doenças também incham uma perna só. A fita aumenta a suspeita, e não fecha o caso.
barras:
  - { nome: Com a perna inchada e dolorida, de: 20, ate: 25 }
  - { nome: Com 2 cm ou mais de diferença, de: 34, ate: 41 }
explica: >-
  As barras mostram quantas, em cada 100 pessoas com a suspeita, têm mesmo trombose. Nenhum outro sinal da perna
  pesa mais do que a fita, e nem ela decide sozinha.
:::

::: compara
titulo: As outras três manobras
texto: Você vai encontrar estes nomes nas provas e nas fichas.
estados:
  - nome: Olow
    figura: olow
    texto: A mão aperta a panturrilha **contra o osso**. Dor forte é a resposta positiva.
  - nome: Denecke
    figura: denecke
    texto: O polegar aperta a **planta do pé**. Dor forte fala das veias do pé.
  - nome: Bandeira
    figura: bandeira
    texto: Com o joelho dobrado, balance a panturrilha. A normal **balança solta**. A empastada não se mexe.
:::

::: toque
titulo: O perigo está na ponta
texto: >-
  Este é o coágulo, dentro da veia. O sangue sobe em direção ao coração. Toque na parte que pode ir parar no **pulmão**.
figura: trombo-solto
alvo: { x0: 0.38, y0: 0.08, x1: 0.62, y1: 0.43 }
zonas:
  - { x0: 0.28, y0: 0.5, x1: 0.62, y1: 1, texto: "Esta parte está colada na parede. Procure a que balança no sangue." }
  - { x0: 0, y0: 0, x1: 0.26, y1: 1, texto: "Este é o músculo em volta. O coágulo está dentro da veia." }
  - { x0: 0.75, y0: 0, x1: 1, y1: 1, texto: "Este é o músculo em volta. O coágulo está dentro da veia." }
perto: Procure a parte mais fina e mais solta.
explica: >-
  A **ponta solta** balança. Se quebrar, ela sobe pelo coração e entala no pulmão: é a **embolia pulmonar**. Por isso a
  trombose tem pressa. Perna inchada com **falta de ar**? Pense nela primeiro.
:::

::: pergunta
titulo: A mancha em meia-lua
texto: >-
  Outro paciente, outra panturrilha inchada de repente. Mas olhe perto do tornozelo. O que é essa mancha?
figura: tornozelo-crescente
opcoes:
  - texto: O coágulo, que desceu pela veia
    retorno: O coágulo fica dentro da veia, e o sangue dela sobe. Ele não mancha o tornozelo.
  - texto: A pele castanha das varizes antigas
    retorno: A castanha leva anos, e se espalha em volta do tornozelo. Esta é roxa e apareceu agora.
  - texto: Sangue que escorreu da panturrilha
    certa: true
    retorno: Algo se rompeu lá em cima.
explica: >-
  É a pista do **cisto de Baker roto**: uma bolsa de líquido atrás do joelho que estourou. Um músculo rasgado faz igual. De
  cada cinco pessoas com suspeita de trombose, **cerca de quatro** têm outra coisa. Procure a outra coisa.
:::

::: pergunta
titulo: Qual perna não pode esperar?
texto: As duas incharam desde a raiz da coxa. Nas duas há trombose numa veia grande.
opcoes:
  - texto: Branca e quente
    figura: flegmasia-branca
    retorno: Também é grave, e se trata hoje. Mas nela ainda passa sangue de volta. Olhe a cor da outra.
  - texto: Azul e fria
    figura: flegmasia-azul
    certa: true
    retorno: Quase nenhum sangue consegue sair dela.
explica: >-
  Com a saída fechada, o sangue novo também para de entrar. Surgem bolhas, e a perna pode **morrer**. Azul, fria e muito
  inchada: **cirurgia vascular agora**. O nome é **flegmasia cerulea dolens**.
:::

::: compara
titulo: Agora, as veias que adoecem devagar
texto: Como o sangue sobe, se não há um coração na perna?
estados:
  - nome: Andando
    figura: veia-solta
    filme: { quadros: [veia-aperta, veia-solta], ms: 800 }
    texto: >-
      O músculo **aperta**, e o sangue sobe. O músculo solta, e as válvulas **fecham**, para ele não voltar. É a bomba da
      panturrilha.
  - nome: Válvula doente
    figura: veia-doente
    texto: >-
      A veia alargou, e as válvulas não se encontram. O sangue **desce** e fica parado. A perna pesa e incha no fim da
      tarde.
:::

::: pergunta
titulo: Como você olha as veias dela?
texto: >-
  Dona Neide, 58 anos, cozinheira, passa o dia em pé. À tarde, as pernas pesam e incham. Como você a examina?
opcoes:
  - texto: Deitada, com boa luz
    retorno: Deitada, as veias se esvaziam, e as varizes quase somem.
  - texto: Em pé, primeiro a dois metros
    certa: true
    retorno: Em pé, as veias enchem e aparecem.
  - texto: Sentada, com as pernas esticadas
    retorno: Com as pernas esticadas, as veias ficam meio vazias, e a coxa se esconde.
explica: >-
  De longe, você vê o conjunto. De perto, os detalhes. Depois, toque: a variz **murcha** sob o dedo. Um cordão duro,
  vermelho e dolorido é outra coisa: **flebite**.
:::

::: compara
titulo: Os degraus da doença
texto: Toque em cada um. De um para o outro, a doença avança.
estados:
  - nome: Vasinhos
    figura: perna-vasinhos
    texto: Linhas finas, vermelhas ou azuis. Podem arder, mas quase sempre só incomodam pela aparência.
  - nome: Varizes
    figura: perna-varizes
    texto: Veias largas e tortas, que não voltam ao normal.
  - nome: Inchaço
    figura: perna-edema
    texto: Vem à tarde, e a **meia deixa marca**. Some depois de uma noite de sono. Costuma ser maior de um lado.
  - nome: Pele
    figura: perna-castanha
    texto: O sangue parado escapa e deixa **ferro** na pele. Ela fica castanha, seca e dura.
  - nome: Ferida
    figura: perna-ulcera
    texto: A pele doente se abre com qualquer batida, e demora meses para fechar.
:::

::: pergunta
titulo: Onde o nome muda?
texto: >-
  As três pernas têm **doença venosa crônica**. Só uma já tem **insuficiência** venosa crônica, o nome da fase avançada.
  Qual?
opcoes:
  - texto: Com vasinhos
    figura: perna-vasinhos
    retorno: Há veias visíveis, e mais nada. A perna ainda dá conta do sangue.
  - texto: Com varizes
    figura: perna-varizes
    retorno: A veia está doente, mas a perna ainda não mostra as consequências. Nem toda variz é insuficiência.
  - texto: Com a marca da meia
    figura: perna-edema
    certa: true
    retorno: Ela está inchada. A perna já não devolve o sangue.
explica: >-
  Do **inchaço** em diante, o nome é **insuficiência venosa crônica**. Entram aí a pele castanha e a ferida.
:::

::: toque
titulo: O endereço da ferida
texto: A ferida da veia abre quase sempre no mesmo lugar. Esta é a face de dentro da perna. Toque nele.
figura: perna-por-dentro
figuraDepois: perna-ulcera
alvo: { x0: 0.54, y0: 0.6, x1: 0.88, y1: 0.83 }
zonas:
  - { x0: 0.33, y0: 0, x1: 0.95, y1: 0.45, texto: "Ferida acima do meio da perna raramente é da veia. Desça." }
  - { x0: 0.02, y0: 0.87, x1: 0.48, y1: 1, texto: "Na ponta do pé, pense primeiro na artéria." }
  - { x0: 0.76, y0: 0.9, x1: 0.92, y1: 1, texto: "No calcanhar, pense na artéria ou na pressão do apoio." }
perto: Procure logo acima do osso saltado do tornozelo.
explica: >-
  Logo **acima do tornozelo, por dentro**. Ali passam as veias que ligam a rede de fora à de dentro, e elas são as
  primeiras a falhar.
:::

::: pergunta
titulo: Antes de enfaixar
texto: Meses depois, Dona Neide tem uma ferida nesse lugar. O tratamento é **apertar** a perna. O que você confere antes?
figura: perna-ulcera
opcoes:
  - texto: Os pulsos dos pés
    certa: true
    retorno: Apertar só ajuda se chega sangue.
  - texto: A largura da panturrilha
    retorno: Serve para escolher a meia. Mas não diz se a perna aguenta ser apertada.
  - texto: Se as varizes somem com ela deitada
    retorno: Isso confirma que são veias. O risco do aperto está em outro vaso.
explica: >-
  Perna com **artéria estreita** já recebe pouco sangue. Apertar pode tirar o resto e matar a pele. Sinta os pulsos e peça o
  **índice tornozelo-braço** antes de comprimir.
:::

::: fim
titulo: A fita valeu mais que o sinal
desfecho: >-
  Helena fez o ultrassom no mesmo dia. Havia trombose na veia de trás do joelho. Começou o anticoagulante naquela tarde e
  foi para casa andando. Se o exame fosse demorar, o remédio começaria antes dele.
linhas:
  - "**Nenhum sinal afasta a trombose.** Meça as duas pernas e some os achados."
  - "**Ultrassom no mesmo dia.** A ponta solta do coágulo vai para o pulmão."
  - "**Veia se examina em pé.** E, antes de apertar, sinta os pulsos."
:::

::: resumo
linhas:
  - "**Uma perna inchou de repente:** meça as duas e peça ultrassom. Não confie no Homans."
  - "**Azul, fria e muito inchada:** emergência."
  - "**Inchaço, pele castanha ou ferida:** já é insuficiência venosa. Sinta os pulsos antes de comprimir."
imagem: fig-30-1
:::

::: gaveta
titulo: A perna inchou de repente
resumo: O que procurar, comparando os lados
passos:
  - Meça as duas panturrilhas, 10 cm abaixo do osso saltado.
  - Veja se a perna inteira inchou, ou só a panturrilha.
  - Procure veias cheias na pele, que ontem não apareciam.
  - Sinta se ela está mais quente que a outra.
  - Pergunte por câncer, cirurgia, imobilização e viagem longa.
  - "**Ultrassom no mesmo dia.**"
imagem: doenca-venosa-cronica-e-trombose-1
blocos:
  - "ilustracao:doenca-venosa-cronica-e-trombose-1"
  - "conceito:O que se procura na perna aguda"
  - "perola:2"
:::

::: gaveta
titulo: Pode não ser trombose
resumo: De cada cinco suspeitas, cerca de quatro são outra coisa
pontos:
  - "**Cisto de Baker roto:** mancha roxa em meia-lua perto do tornozelo."
  - "**Infecção:** pele vermelha, quente e dolorida, com febre."
  - "**Músculo rasgado:** dor súbita durante um esforço."
blocos:
  - "conceito:A pergunta que vem antes dos sinais: quem realmente tem trombose"
  - "ilustracao:fig-30-4"
:::

::: gaveta
titulo: As quatro manobras
resumo: Conheça pelo nome, e não decida por elas
pontos:
  - "**Homans:** dobrar o pé para cima."
  - "**Olow:** apertar a panturrilha contra o osso."
  - "**Denecke-Payr:** apertar a planta do pé com o polegar."
  - "**Bandeira:** balançar a panturrilha. A empastada não se mexe."
imagem: fig-30-5
blocos:
  - "ilustracao:fig-30-5"
  - "sinal:Sinal de Homans"
  - "conceito:As outras três manobras da panturrilha"
  - "sinal:Manobra de Olow"
  - "sinal:Manobra de Denecke-Payr"
  - "sinal:Sinal da bandeira"
:::

::: gaveta
titulo: Perna branca e perna azul
resumo: Trombose de veia grande
pontos:
  - "**Branca e quente:** inchaço desde a raiz da coxa. Trate hoje."
  - "**Azul e fria:** bolhas e risco de perder a perna. Emergência."
  - "**Cordão vermelho e dolorido na pele:** flebite. Não diz nada sobre as veias fundas."
imagem: fig-30-6
blocos:
  - "conceito:Tromboflebite superficial, flebite e as duas flegmasias"
  - "sinal:Phlegmasia alba e cerulea dolens"
  - "ilustracao:fig-30-6"
:::

::: gaveta
titulo: Como examinar as veias
resumo: Em pé, de longe e depois de perto
passos:
  - A pessoa em pé, com as pernas e as coxas à mostra.
  - A dois metros, olhe de frente, de lado e de costas.
  - De perto, procure vasinhos, varizes, manchas e feridas.
  - Passe os dedos. A variz murcha, e o cordão duro dói.
  - Deitada, compare a temperatura e meça as panturrilhas.
  - "**Sinta os pulsos dos pés.**"
blocos:
  - "perola:1"
  - "manobra:Exame venoso dos membros inferiores"
  - "checklist:Exame venoso em 10 passos"
:::

::: gaveta
titulo: Os degraus, do vasinho à ferida
resumo: O nome muda no inchaço
pontos:
  - "**Vasinhos e varizes:** doença venosa crônica."
  - "**Do inchaço em diante:** insuficiência venosa crônica."
  - "**Leque de vasinhos no tornozelo:** aviso de que a pele vem a seguir."
  - "**Pele castanha:** ferro do sangue que escapou."
  - "**Gargalo de garrafa:** perna dura e fina embaixo, larga em cima."
imagem: fig-30-2
blocos:
  - "ilustracao:fig-30-2"
  - "conceito:O vocabulário da inspeção, do menor ao maior"
  - "sinal:Coroa flebectásica"
  - "sinal:Dermatite ocre"
  - "sinal:Lipodermatoesclerose"
  - "pense:1"
:::

::: gaveta
titulo: Por que pesa à tarde
resumo: A bomba da panturrilha
pontos:
  - Andar aciona a bomba. Ficar em pé, parado, não.
  - A dor da veia melhora **andando** e com as **pernas para cima**.
  - "Na artéria é o contrário: andar dói, e erguer piora."
blocos:
  - "entendimento:Por que doer à tarde e melhorar andando"
  - "ilustracao:fig-30-1"
  - "conceito:Duas doenças no mesmo membro, e uma delas tem pressa"
:::

::: gaveta
titulo: O inchaço da veia
resumo: À tarde, mais de um lado
pontos:
  - Some com uma noite de repouso. Se não some, procure outra causa.
  - "**Dos dois lados por igual:** olhe as veias do pescoço, a urina e os remédios."
blocos:
  - "conceito:O edema venoso: o que é próprio dele"
:::

::: gaveta
titulo: A ferida da veia
resumo: Acima do tornozelo, por dentro
pontos:
  - Rasa, com pele castanha em volta. Melhora com a perna para cima.
  - Abre depois de uma batida pequena ou de coçar.
  - "**Antes de comprimir:** pulsos e índice tornozelo-braço."
blocos:
  - "conceito:A úlcera venosa e o endereço que ela escolhe"
  - "sinal:Úlcera venosa"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos com as veias
passos:
  - Procurar varizes com a pessoa deitada.
  - Afastar trombose porque o Homans deu negativo.
  - Comparar as pernas no olho, sem fita.
  - Esperar sempre uma perna quente. Nas primeiras horas, ela esfria.
  - Achar que a flebite da pele fala das veias fundas.
  - Mandar comprimir sem sentir os pulsos.
blocos:
  - "conceito:Seis erros no exame venoso"
  - "relampago:1"
:::

::: gaveta
titulo: O que pesa e o que engana
resumo: Os sinais de trombose, com números
nivel: completo
pontos:
  - "**Pesam um pouco:** 2 cm de diferença, veias cheias na pele, perna toda inchada e mais quente."
  - "**Não pesam:** Homans, vermelhidão, dor ao apertar, perna fria e cordão."
  - "**Nenhum afasta** a doença quando falta."
blocos:
  - "tabela:Acurácia dos sinais físicos na trombose venosa profunda"
  - "conceito:Lendo a tabela: quatro achados fracos e nenhum achado excludente"
:::

::: gaveta
titulo: Escore de Wells
resumo: Somar vale mais que procurar um sinal
nivel: completo
pontos:
  - Junta fatores de risco, achados e a chance de ser outra doença.
  - Usa 3 cm de diferença entre as panturrilhas.
  - Chance baixa ou alta ajuda. A do meio, não.
blocos:
  - "conceito:O escore de Wells: o que ele é e o que ele não é"
:::

::: gaveta
titulo: A história do sinal de Homans
resumo: Nem o autor gostava dele
nivel: completo
pontos:
  - Anote o que você fez e o que aconteceu, e não só “Homans positivo”.
blocos:
  - "conceito:A história do sinal de Homans, que o próprio Homans não quis"
:::

::: gaveta
titulo: Testes antigos das varizes
resumo: Trendelenburg, Perthes, percussão e tosse
nivel: completo
pontos:
  - O ultrassom com Doppler tomou o lugar deles.
  - Dois quase nunca dão negativo. Por isso, o resultado positivo diz pouco.
blocos:
  - "tabela:Testes clínicos venosos comparados ao duplex scan"
  - "conceito:Lendo a tabela: o que restou das manobras venosas clássicas"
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
