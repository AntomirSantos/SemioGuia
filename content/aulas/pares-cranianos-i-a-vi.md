---
topico: sistema-nervoso/exame-neurologico/pares-cranianos-i-a-vi
revisao: pendente
minutos: 13
caso:
  titulo: “Estou vendo tudo dobrado”
  texto: >-
    Dona Alzira, 54 anos. Desde ontem, vê duas imagens de tudo. A cabeça dói há um mês, mais de manhã. A tomografia só sai à
    tarde. Você tem uma lanterna e um dedo.
  figura: olhar-parado
---

::: pergunta
titulo: O que você faz primeiro?
texto: Ela olha para você e vê dois.
figura: olhar-parado
opcoes:
  - texto: Acendo a lanterna nas pupilas
    retorno: A luz vem daqui a pouco. Antes, descubra se o problema é de um olho ou da dupla.
  - texto: Tapo um olho, e pergunto se ainda são duas
    certa: true
    retorno: Um gesto separa dois mundos.
  - texto: Peço para ela seguir o meu dedo
    retorno: É o segundo passo. Se ela vê dois com um olho só, o dedo não vai explicar nada.
explica: |
  **Sumiu ao tapar:** os dois olhos não apontam para o mesmo lugar. Pense em músculo e nervo.

  **Continuou com um olho só:** o defeito é dentro do olho, como grau ou catarata. Com ela, sumiu.
:::

::: pergunta
titulo: Qual olho não vai?
texto: Agora ela segue o seu dedo, para a direita **dela**.
figura: olhar-parado
filme: { quadros: [sexto-1, sexto-2, sexto-2, sexto-2], ms: 450, pausa: 700 }
opcoes:
  - texto: O direito dela
    certa: true
    retorno: Ele parou no meio, e não foi para fora.
  - texto: O esquerdo dela
    retorno: Esse foi até o canto, perto do nariz. A direita dela fica à **sua esquerda**.
  - texto: Nenhum, os dois foram juntos
    retorno: Olhe de novo o branco dos olhos. Um deles deixou de andar no meio do caminho.
explica: >-
  As duas imagens se afastam **mais** quando ela olha para o lado do músculo fraco. Pergunte isso sempre: “para que lado piora?”.
  A resposta sobra para dois músculos, um em cada olho.
:::

::: toque
titulo: Que músculo falhou?
texto: Este é o olho direito dela, visto de lado. A frente fica à direita. Toque no músculo que puxa **para fora**.
figura: musculos-do-olho
alvo: { x0: 0.36, y0: 0.34, x1: 0.8, y1: 0.5 }
zonas:
  - { x0: 0.28, y0: 0.15, x1: 0.84, y1: 0.325, texto: "Este puxa para **cima**. O olho dela sobe bem." }
  - { x0: 0.53, y0: 0.53, x1: 0.93, y1: 0.84, texto: "Este passa por baixo e gira o olho. Procure o que está de frente para você." }
  - { x0: 0.24, y0: 0.5, x1: 0.52, y1: 0.8, texto: "Este puxa para **baixo**. O olho dela desce bem." }
perto: É o maior deles nesta vista, bem no meio.
explica: >-
  É o **reto lateral**. Ele tem um nervo só para ele, o **VI**. Guarde o nome, e uma dúvida: por que o VI parou de trabalhar?
depois:
  - { forma: ponto, x: 0.5, y: 0.42, cor: alerta, rotulo: "Reto lateral, do VI nervo" }
:::

::: pergunta
titulo: Quantos nervos falharam?
texto: >-
  Seu Wilson, 58 anos. A cabeça explodiu de dor há uma hora, e a pálpebra caiu. Você a ergue com o dedo.
figura: olhos-terceiro
filme: { quadros: [olhos-terceiro-erguida], ms: 1500 }
opcoes:
  - texto: Três, o da pálpebra, o da pupila e o do olho
    retorno: Três de uma vez seria muito azar. Existe um nervo que faz as três coisas.
  - texto: Nenhum, a pálpebra está cansada
    retorno: Pálpebra cansada não abre a pupila, nem desvia o olho.
  - texto: Um só, o III
    certa: true
    retorno: Pálpebra, pupila e quase todo o olho são dele.
explica: |
  O **III** move quatro dos seis músculos. Os outros dois têm nervo próprio: o **VI**, para fora, e o **IV**, para baixo e para
  dentro.

  Com a **pupila grande**, um aneurisma pode estar apertando o nervo. **Imagem dos vasos agora.**
:::

::: pergunta
titulo: Qual olho está doente?
texto: Moça de 27 anos, com a vista embaçada. A lanterna vai de um olho ao outro, sem parar.
figura: luz-olho-direito
filme: { quadros: [luz-olho-esquerdo], ms: 1400 }
opcoes:
  - texto: O direito dela, onde as duas pupilas fecham
    retorno: Ali as duas **fecharam**. A luz entrou bem por esse olho.
  - texto: O esquerdo dela, onde as duas pupilas abrem
    certa: true
    retorno: A luz está lá, e mesmo assim elas abrem.
  - texto: Nenhum, porque as pupilas são sempre iguais
    retorno: Iguais elas são mesmo, porque a ordem vai para as duas. O que conta é **com a luz em qual olho** elas abrem.
explica: >-
  Por esse olho chega pouca luz ao cérebro. É o **defeito aferente** (Marcus Gunn), e aponta o **nervo óptico** ou a retina.
  Fique de 1 a 3 segundos em cada olho, sem se demorar no suspeito.
:::

::: examina
titulo: Veja o que ele vê
texto: >-
  Seu Abel, 71 anos, bate o ombro nas portas há uma semana. Ele tapou um olho, e com o outro olha para o seu nariz. Mostre dedos
  nos quatro cantos. **Onde ele não vê?**
figura: campo-medico
gesto: tocar
pontos:
  - { nome: "Em cima, à esquerda dele", x: 0.13, y: 0.24, resposta: "“Dois dedos.”", retorno: "Aqui ele vê bem. Compare com o outro lado, na mesma altura." }
  - { nome: "Em cima, à direita dele", x: 0.87, y: 0.24, resposta: "“Não vejo dedo nenhum.”", certa: true }
  - { nome: "Embaixo, à esquerda dele", x: 0.13, y: 0.7, resposta: "“Cinco dedos.”", retorno: "Este canto está inteiro, como o de cima. Falta testar o outro lado." }
  - { nome: "Embaixo, à direita dele", x: 0.87, y: 0.7, resposta: "“Você está mostrando alguma coisa?”", certa: true }
minimo: 4
botao: Ele não vê deste lado
perto: Procure o lado em que ele não contou os dedos.
explica: >-
  Some a metade **direita**, e a falha para bem na **linha do meio**. Você tapa o outro olho, repete, e some a **mesma**
  metade. Por isso ele bate nas portas.
depois:
  - { forma: ponto, x: 0.87, y: 0.24, cor: alerta, rotulo: Onde ele não vê }
  - { forma: ponto, x: 0.87, y: 0.7, cor: alerta }
:::

::: compara
titulo: Quatro mapas, quatro lugares
texto: Só uma pergunta importa. A falha **para na linha do meio**, e aparece em quais olhos?
estados:
  - nome: Seu Abel
    texto: "Falta o **mesmo lado** nos dois olhos. A lesão fica **atrás do cruzamento**, do lado oposto. Em geral, é um AVC."
    figura: campo-mesmo-lado
  - nome: Um olho
    texto: "Um olho apaga, e o outro vê tudo. A lesão fica **antes do cruzamento**: retina ou nervo óptico."
    figura: campo-um-olho
  - nome: Lados de fora
    texto: "Faltam os dois lados de **fora**, como um cavalo com viseira. Onde será?"
    figura: campo-lados-de-fora
  - nome: Normal
    texto: "Os dois olhos veem os quatro cantos. Mostre dedos dos **dois lados juntos**, no fim: há quem só perceba um."
    figura: campo-inteiro
:::

::: toque
titulo: Onde está a falha?
texto: >-
  Moça de 31 anos, sem menstruar há um ano. Não vê os **dois lados de fora**. Toque no lugar que explica.
figura: caminho-da-visao
alvo: { x: 0.5, y: 0.465, raio: 0.075 }
zonas:
  - { x0: 0.22, y0: 0.08, x1: 0.45, y1: 0.38, texto: "Por aqui passa um olho só. O outro não falharia." }
  - { x0: 0.55, y0: 0.08, x1: 0.78, y1: 0.38, texto: "Por aqui passa um olho só. O outro não falharia." }
  - { x0: 0.12, y0: 0.58, x1: 0.49, y1: 0.97, texto: "Daqui para trás, sumiria o **mesmo lado** nos dois olhos." }
  - { x0: 0.51, y0: 0.58, x1: 0.88, y1: 0.97, texto: "Daqui para trás, sumiria o **mesmo lado** nos dois olhos." }
perto: Procure onde as fibras de um olho encontram as do outro.
explica: >-
  É o **quiasma**. Só as fibras que olham para **fora** cruzam ali. Logo abaixo fica a **hipófise**, e um tumor dela aperta o
  cruzamento. A menstruação que parou conta a mesma história.
depois:
  - { forma: ponto, x: 0.5, y: 0.465, cor: alerta, rotulo: "Quiasma, logo acima da hipófise" }
:::

::: pergunta
titulo: “Dormiu o rosto inteiro”
texto: Ele não sente a bochecha, a orelha, nem o canto da mandíbula. É o V nervo?
figura: faixas-do-rosto
opcoes:
  - texto: Não, porque passou do território dele
    certa: true
    retorno: A orelha e o canto da mandíbula são do pescoço.
  - texto: Sim, o V cuida do rosto todo
    retorno: Quase todo. Olhe a orelha e o canto da mandíbula. Eles ficam **fora** das três faixas.
  - texto: Não, quem sente o rosto é o VII
    retorno: O VII **mexe** o rosto. Quem sente é o V.
explica: >-
  O **V**, o trigêmeo, tem três faixas: testa, bochecha e queixo. Encoste o algodão em cada uma, dos dois lados. Se a dormência
  passa delas, a causa não é só ele.
:::

::: pergunta
titulo: Um olho piscou, o outro não
texto: Você encosta um fio de algodão no olho **direito** dele. Só o esquerdo pisca. O que falhou?
figura: cornea-toca
filme: { quadros: [cornea-so-esquerdo, cornea-so-esquerdo], ms: 700 }
opcoes:
  - texto: O V direito, que sente o algodão
    retorno: Se ele não sentisse, **nenhum** dos dois olhos piscaria.
  - texto: O VII esquerdo, que fecha o outro olho
    retorno: O olho esquerdo piscou. O nervo dele está bom.
  - texto: O VII direito, que fecha o olho
    certa: true
    retorno: O aviso chegou, porque o outro olho piscou. Faltou a força para fechar.
explica: >-
  A sensação **entra** pelo V do lado tocado. A ordem **sai** pelos dois VII. Um toque só testa dois nervos. Em idosos
  saudáveis, ele pode faltar.
:::

::: pergunta
titulo: Que frasco você abre?
texto: Homem de 30 anos, com uma pancada na cabeça há um mês. “A comida ficou sem gosto.”
opcoes:
  - texto: Amônia, porque é bem forte
    retorno: Ela arde, e quem sente o ardor é o V. Até quem perdeu o olfato reage.
  - texto: Café, uma narina de cada vez
    certa: true
    retorno: Conhecido, suave, e sem uma narina ajudar a outra.
  - texto: Café, com as duas narinas livres
    retorno: O cheiro é bom. Mas uma narina boa esconde a que não sente.
explica: >-
  É o **I** nervo, o olfatório. Os fios dele passam por furinhos no osso, e uma pancada pode cortá-los. Sem cheiro, a comida
  perde quase todo o sabor. Mas a causa mais comum ainda é o nariz entupido.
:::

::: pergunta
titulo: De volta à Dona Alzira
texto: Falta o fundo do olho. À esquerda, um normal. À direita, o dela.
figura: fundo-dois
opcoes:
  - texto: A pressão dentro da cabeça está alta
    certa: true
    retorno: A borda do disco sumiu, e em volta há sangue.
  - texto: Está normal, só um pouco mais vermelho
    retorno: Siga a borda do disco claro com os olhos. No normal, ela dá a volta. No dela, some.
  - texto: É catarata, que embaça tudo
    retorno: A catarata embaça a imagem inteira. Aqui, os vasos estão nítidos, e só a borda do disco sumiu.
explica: |
  É o **papiledema**. Com a dor que piora de manhã, ele muda tudo: **imagem hoje**, e nada de punção lombar antes dela.

  E o VI? Ele é comprido e fino, e a pressão o estica. Ele avisa, mas **não diz onde** está o problema.
:::

::: fim
titulo: O nervo só deu o aviso
desfecho: >-
  A imagem mostrou um tumor no alto da cabeça, longe do VI. Dona Alzira foi operada naquela semana, e as duas imagens voltaram a
  ser uma. Uma lanterna e um dedo adiantaram a fila da tomografia.
linhas:
  - "**Visão dupla:** tape um olho antes de tudo."
  - "**III com pupila grande:** imagem dos vasos agora."
  - "**Borda do disco apagada:** pressão alta na cabeça. Não espera."
:::

::: resumo
linhas:
  - "**Dedo:** siga as seis direções, e pergunte para que lado piora."
  - "**Campo:** a falha para na linha do meio? Está em um olho, ou nos dois?"
  - "**Lanterna:** de um olho ao outro. As pupilas que abrem na luz entregam o lado."
imagem: fig-44-2
:::

::: gaveta
titulo: Como examinar
resumo: Do cheiro ao algodão, na ordem dos números
passos:
  - "**I:** café, olhos fechados, uma narina por vez."
  - "**II:** ler algo, um olho por vez. Depois, os quatro cantos do campo."
  - "**Pupilas:** sala escura, luz em cada olho, e de um para o outro."
  - "**III, IV e VI:** seguir o dedo nas seis direções, com a cabeça parada."
  - "**V:** algodão na testa, na bochecha e no queixo, dos dois lados."
  - "**V:** trincar os dentes e abrir a boca. O queixo desvia?"
  - "**V e VII:** por último, o fio de algodão na córnea."
blocos:
  - "manobra:Exame dos pares cranianos de I a VI"
  - "checklist:Pares cranianos I a VI em 10 passos"
  - "tabela:Os doze pares cranianos e o que se examina em cada um"
  - "conceito:Doze nervos, e o que o clínico geral faz com eles"
  - "perola:1"
:::

::: gaveta
titulo: "Olfato: o I nervo"
resumo: Café, e nunca amônia
pontos:
  - Serve café, canela ou cravo.
  - "**Dos dois lados, com nariz entupido:** quase sempre é do nariz."
  - "**Depois de uma pancada, ou de um lado só:** investigue."
blocos:
  - "conceito:Pouco testado, e nem sempre à toa"
:::

::: gaveta
titulo: Ver nítido
resumo: Um olho de cada vez, com os óculos
pontos:
  - Peça para ler algo ou descrever a sala.
  - "**Embaça um olho só:** olho, retina ou nervo óptico."
  - "**Lesão no fundo do cérebro** costuma poupar a nitidez, e roubar um lado do campo."
blocos:
  - "conceito:Acuidade à beira do leito"
:::

::: gaveta
titulo: Campo de visão
resumo: Quatro cantos, um olho de cada vez
pontos:
  - Fique a menos de um metro, na mesma altura. Ele tapa um olho, e você fecha o seu, do mesmo lado.
  - Mostre 1, 2 ou 5 dedos em cada canto.
  - "**Um olho só:** retina ou nervo óptico."
  - "**Os dois lados de fora:** quiasma."
  - "**O mesmo lado nos dois:** atrás do quiasma, no lado oposto do cérebro."
imagem: pares-cranianos-i-a-vi-1
blocos:
  - "ilustracao:pares-cranianos-i-a-vi-1"
  - "conceito:Campos por confrontação: a técnica e a fronteira que decide"
  - "ilustracao:fig-44-2"
:::

::: gaveta
titulo: Fundo do olho
resumo: Siga a borda do disco
pontos:
  - "**Borda nítida:** normal."
  - "**Borda apagada, vasos tortos, sangue em volta:** papiledema."
  - Ele pode faltar no começo. Fundo normal **não afasta** pressão alta na cabeça.
imagem: fig-44-6
blocos:
  - "conceito:Fundo de olho: o que se procura"
  - "sinal:Edema de papila (papiledema)"
  - "ilustracao:fig-44-6"
:::

::: gaveta
titulo: Pupilas e lanterna
resumo: De um olho ao outro, sem parar
pontos:
  - "**Fecham com a luz nos dois olhos:** normal."
  - "**Abrem com a luz em um deles:** defeito aferente nesse olho."
  - "**Pequenas, só reagem para perto:** Argyll-Robertson."
  - "**Pequena, com pálpebra um pouco caída:** Horner."
imagem: pares-cranianos-i-a-vi-2
blocos:
  - "conceito:O que já está ensinado, e o que se acrescenta aqui"
  - "ilustracao:pares-cranianos-i-a-vi-2"
  - "conceito:A manobra da luz alternante e o defeito aferente"
  - "sinal:Defeito pupilar aferente relativo (pupila de Marcus Gunn)"
  - "conceito:Duas síndromes pupilares que se reconhecem à beira do leito"
  - "sinal:Pupila de Argyll-Robertson"
  - "pense:1"
:::

::: gaveta
titulo: Síndrome de Horner
resumo: Pálpebra um pouco caída, pupila pequena
pontos:
  - O fio vai do tronco do cérebro ao tórax, e sobe para o olho.
  - "**Com dor no pescoço, de repente:** a carótida pode ter se rasgado. Imagem dos vasos agora."
  - "**Com dor no ombro e mão fraca:** olhe o topo do pulmão."
blocos:
  - "conceito:Horner: da tríade ao endereço"
  - "sinal:Síndrome de Claude Bernard-Horner"
  - "conceito:Horner com números, e o que a topografia muda"
:::

::: gaveta
titulo: Visão dupla
resumo: Seis perguntas, nesta ordem
passos:
  - Some quando tapa um olho? Se não some, é do próprio olho.
  - Piora no fim do dia? Pense em miastenia.
  - A pálpebra caiu? III nervo, ou miastenia.
  - O olho está saltado? Pense em tireoide.
  - Houve pancada no rosto? Pense em fratura.
  - Para que lado piora? O músculo fraco olha para lá.
blocos:
  - "conceito:Diplopia: as perguntas que vêm antes do nervo"
:::

::: gaveta
titulo: Seis músculos, três nervos
resumo: III para quase tudo, IV e VI para um cada
pontos:
  - "**VI:** só o reto lateral. Leva o olho para fora."
  - "**IV:** só o oblíquo superior. Dói descer a escada, porque o olho não vai para baixo e para dentro."
  - "**III:** os outros quatro, a pálpebra e a pupila."
imagem: fig-44-5
blocos:
  - "conceito:Seis músculos, três nervos"
  - "tabela:Os seis músculos oculares, sua ação e seu nervo"
  - "ilustracao:fig-44-5"
  - "conceito:Ptose do III par, ptose do simpático, e o nistagmo"
  - "ilustracao:fig-44-4"
:::

::: gaveta
titulo: "Rosto: o V nervo"
resumo: Três faixas para sentir, e a força de morder
pontos:
  - "**Testa, bochecha e queixo**, dos dois lados."
  - O canto da mandíbula e a orelha são de nervos do pescoço.
  - "**Abriu a boca e o queixo desviou:** ele vai para o lado fraco."
  - "**Zóster na testa ou no nariz:** antiviral e oftalmologista, sem demora."
imagem: fig-44-7
blocos:
  - "conceito:Sensibilidade da face, mastigação e o reflexo córneo-palpebral"
  - "ilustracao:fig-44-7"
  - "sinal:Sinal de Hutchinson"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos com lanterna e dedo
passos:
  - Testar o cheiro com amônia.
  - Dizer que o campo é normal só porque a pessoa contou os dedos.
  - Demorar com a luz no olho suspeito.
  - Achar que toda visão dupla é de nervo.
  - Dispensar a imagem porque a pupila está normal.
  - Confiar demais em um piscar que falta.
blocos:
  - "conceito:Seis erros no exame dos pares I a VI"
  - "perola:2"
  - "relampago:1"
:::

::: gaveta
titulo: O peso de cada achado
resumo: Os números, e como ler cada um
nivel: completo
pontos:
  - "**Não contar os dedos em um canto** quase fecha o defeito de campo."
  - "**Contar todos** não afasta: a manobra perde defeitos pequenos."
  - "**III com pupila poupada** também pede imagem."
blocos:
  - "tabela:Campos visuais por confrontação: o que a manobra rende"
  - "conceito:Lendo a tabela dos campos visuais"
  - "conceito:Onde estão as paralisias oculomotoras, e a regra da pupila poupada"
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
