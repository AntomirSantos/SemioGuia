---
topico: sistema-vascular-periferico/exame-vascular-periferico/pulsos-arteriais-perifericos
revisao: pendente
minutos: 9
caso:
  titulo: A ferida que não fecha
  texto: >-
    Seu Ademar, 63 anos, tem diabetes e uma ferida na sola do pé direito há dois meses. Os curativos são bem
    feitos, e ela não fecha.
  figura: pe-dorso
---

::: toque
titulo: O sangue chega até aqui?
texto: >-
  Antes do curativo, sinta o pulso do pé direito. Toque onde você poria os dedos.
figura: pe-dorso
figuraDepois: pulso-pedioso
alvo: { x0: 0.58, y0: 0.46, x1: 0.75, y1: 0.76 }
zonas:
  - { x0: 0.5, y0: 0, x1: 0.86, y1: 0.42, texto: "Aqui é o tornozelo. Desça até o peito do pé." }
  - { x0: 0.4, y0: 0.44, x1: 0.56, y1: 0.78, texto: "Aqui você está do lado dos dedos menores. Vá mais para dentro, na direção do dedão." }
  - { x0: 0.4, y0: 0.79, x1: 0.8, y1: 0.97, texto: "Aqui já são os dedos. Suba um pouco, para o peito do pé." }
perto: Procure no peito do pé, perto do osso do dedão.
explica: >-
  É o **pulso pedioso**. Ele passa entre o osso do dedão e o do segundo dedo. Muda um pouco de lugar de uma pessoa
  para outra: se não achar, passe os dedos por **todo o peito do pé**.
:::

::: pergunta
titulo: Um fio
texto: Ali, o pulso de Seu Ademar é fraco, quase um fio. O que você faz agora?
figura: pulso-pedioso
opcoes:
  - texto: Anota “pulso fraco” e faz o curativo
    retorno: Fraco comparado a quê? Sozinho, esse achado diz pouco. Falta a outra metade do exame.
  - texto: Sente o mesmo ponto no outro pé
    certa: true
    retorno: Comparar não é um detalhe, é o exame.
  - texto: Pede logo um ultrassom das artérias
    retorno: Ele pode vir depois. Antes, dez segundos de mão dizem se há algo a procurar.
explica: >-
  Cada artéria se compara com **a sua igual do outro lado**. Quando uma é mais fraca, quase sempre há um aperto, ou um
  fechamento, naquele lado.
:::

::: examina
titulo: Em que ponto o sangue começa a faltar?
texto: >-
  Sinta os pares, de cima para baixo. A perna direita dele fica à sua esquerda. Responda com o primeiro ponto
  diferente.
figura: pernas-de-frente
gesto: sentir
minimo: 4
botao: É aqui
pontos:
  - { nome: Virilha direita, x: 0.35, y: 0.18, forca: 0.85, resposta: "Cheio, fácil de achar." }
  - { nome: Virilha esquerda, x: 0.65, y: 0.18, forca: 0.85, resposta: "Cheio, fácil de achar." }
  - { nome: Joelho direito, x: 0.36, y: 0.55, forca: 0.5, resposta: "Fundo, atrás do joelho. Você usa as duas mãos e sente." }
  - { nome: Joelho esquerdo, x: 0.64, y: 0.55, forca: 0.5, resposta: "Fundo, atrás do joelho. Você usa as duas mãos e sente." }
  - { nome: Pé direito, x: 0.32, y: 0.93, forca: 0.1, certa: true, resposta: "Um fio. Some se você aperta um pouco mais." }
  - { nome: Pé esquerdo, x: 0.68, y: 0.93, forca: 0.65, resposta: "Cheio.", retorno: "Este está cheio. É com ele que você compara o outro pé." }
perto: Aqui os dois lados são iguais. Continue descendo.
explica: >-
  O último par igual é o do **joelho**. O primeiro diferente é o do **pé**. O aperto está entre os dois, abaixo do joelho
  direito. Doença só nesse trecho é incomum, **exceto** no diabetes.
depois:
  - { forma: letra, x: 0.36, y: 0.55, texto: "2+", cor: ok, rotulo: Cheio }
  - { forma: letra, x: 0.32, y: 0.93, texto: "1+", cor: alerta, rotulo: Fraco }
:::

::: pergunta
titulo: Como você escreve isso?
texto: Amanhã, outra pessoa vai ler a sua anotação.
opcoes:
  - texto: “Pulsos dos pés presentes”
    retorno: É verdade, e esconde o problema. Quem ler vai achar que está tudo bem.
  - texto: “Pedioso fraco”
    retorno: De que lado? E fraco quanto? Quem ler não consegue comparar com o de amanhã.
  - texto: “Pedioso 1+ à direita, 2+ à esquerda, de 0 a 3+”
    certa: true
    retorno: Os dois lados e a escala.
explica: >-
  Pulso se escreve **aos pares**. Aqui, 0 é ausente, 1+ é fraco, **2+ é normal** e 3+ é aumentado. Existe outra escala, em
  que duas cruzes são o máximo. Por isso, diga qual você usou.
:::

::: toque
titulo: O outro pulso do pé
texto: >-
  O pé tem dois pulsos. O segundo passa pelo **lado de dentro** do tornozelo. Toque onde ele fica.
figura: tornozelo-dentro
figuraDepois: pulso-tibial
alvo: { x0: 0.385, y0: 0.46, x1: 0.53, y1: 0.82 }
zonas:
  - { x0: 0.26, y0: 0.58, x1: 0.375, y1: 0.84, texto: "Aqui você está em cima do osso saltado. A artéria passa logo atrás dele." }
  - { x0: 0.26, y0: 0, x1: 0.6, y1: 0.42, texto: "Aqui ela corre funda, entre os músculos. Desça até a altura do osso saltado." }
  - { x0: 0.38, y0: 0.84, x1: 0.56, y1: 1, texto: "Aqui já é o calcanhar. Suba um pouco." }
  - { x0: 0, y0: 0.7, x1: 0.25, y1: 1, texto: "Aqui é o arco do pé. Volte para perto do osso saltado." }
perto: Ache primeiro o osso saltado do tornozelo.
explica: >-
  É o **tibial posterior**. Ele passa atrás do osso saltado, o maléolo, a meio caminho do tendão do calcanhar.
:::

::: pergunta
titulo: É ele ou é você?
texto: >-
  Atrás do osso, você sente uma batida muito leve. Pode ser o pulso dele. Pode ser o do **seu próprio dedo**. Como
  tirar a dúvida?
figura: pulso-tibial
opcoes:
  - texto: Trocar pelo polegar, que sente melhor
    retorno: O polegar tem pulso próprio, e forte. Ele engana ainda mais.
  - texto: Apertar com mais força
    retorno: Apertar fecha a artéria fina do pé, e o pulso dele some de vez.
  - texto: Sentir o seu punho ao mesmo tempo
    certa: true
    retorno: Se os dois batem juntos, é você.
explica: >-
  Batiam juntos: era você. O tibial posterior direito dele **não aparece**. Para errar menos, use as polpas do
  indicador, do médio e do anular, **de leve**.
:::

::: pergunta
titulo: Onde os dois juntos são um perigo?
texto: >-
  Sentir os dois lados **ao mesmo tempo** é a melhor forma de comparar. Em um par de artérias, isso é proibido. Qual?
opcoes:
  - texto: Nos punhos
    retorno: Nos punhos pode, e ajuda. É assim que você nota qual dos dois é menor.
  - texto: No pescoço
    certa: true
    retorno: Carótidas, uma de cada vez.
  - texto: Nas virilhas
    retorno: Nas virilhas pode, e ajuda. Os dois pulsos devem chegar juntos.
explica: >-
  Se uma carótida já está fechada, apertar a outra **corta o sangue do cérebro**. O aperto ali também pode frear o
  coração e soltar um pedaço de placa. Um lado por vez, de leve. No idoso, ausculte antes.
:::

::: compara
titulo: A mão tem duas entradas
texto: O teste de Allen fecha uma para ver se a outra dá conta.
estados:
  - nome: 1. Fecha
    figura: allen-fechada
    texto: >-
      Você aperta a **radial**, do lado do polegar. A pessoa fecha a mão com força, e a palma perde a cor.
  - nome: 2. Abre
    figura: allen-normal
    texto: >-
      Ela abre a mão, e você **não solta** a radial. A cor volta rápido e por igual: a **ulnar**, do outro lado, deu conta
      sozinha.
:::

::: pergunta
titulo: E quando a cor volta assim?
texto: Nesta mão, a radial também está apertada. A cor demora e volta **em manchas**.
figura: allen-alterada
opcoes:
  - texto: A ulnar não dá conta sozinha
    certa: true
    retorno: Ela está estreita ou fechada.
  - texto: A radial está doente
    retorno: Quem fechou a radial foi o seu dedo. O teste fala da outra artéria.
  - texto: Está tudo bem, a cor voltou
    retorno: Voltou tarde e em ilhas. No normal, a palma cora por inteiro, de uma vez.
explica: >-
  O teste mostra a artéria que você **não** apertou. Para testar a radial, faça igual, apertando a ulnar.
:::

::: pergunta
titulo: O sopro que sumiu
texto: >-
  Há dois anos, uma senhora tinha um **sopro** na coxa: o barulho do sangue passando por um aperto. Hoje você ausculta
  o mesmo ponto e não ouve nada.
figura: arteria-placa
opcoes:
  - texto: A artéria melhorou
    retorno: Seria bom. Mas pense no que acontece com o barulho quando não passa mais nada.
  - texto: A artéria pode ter fechado
    certa: true
    retorno: Sem sangue passando, não há sopro.
  - texto: Você precisa apertar o estetoscópio
    retorno: Apertar cria sopro onde não existe. O toque é leve.
depois:
  figura: arteria-tampada
explica: >-
  O silêncio tem dois sentidos: artéria boa ou artéria **fechada**. Quem separa os dois é o pulso abaixo daquele ponto.
:::

::: pergunta
titulo: Dois dedos, dois pulsos
texto: >-
  Rapaz de 22 anos, pressão de **170 por 100** no braço. Você sente o punho e a virilha ao mesmo tempo. O que você
  faz agora?
tracados:
  - { curva: radial-de-perto, rotulo: No punho }
  - { curva: femoral-atrasado, rotulo: Na virilha }
opcoes:
  - texto: Mede a pressão nas pernas
    certa: true
    retorno: E compara com a dos braços.
  - texto: Receita um remédio e revê em um mês
    retorno: O remédio baixaria o número sem achar o motivo. A virilha já mostra onde procurar.
  - texto: Nada, porque a virilha fica mais longe
    retorno: Fica mais longe, mas na pessoa sadia não dá para dizer qual pulso chega primeiro.
explica: >-
  Pulso da virilha **atrasado e fraco**, em jovem com pressão alta: pense em **coarctação da aorta**. É um aperto na
  aorta. O sangue chega forte aos braços, e tarde às pernas.
:::

::: pergunta
titulo: Qual ausência preocupa mais?
texto: Às vezes você procura bem e não acha um pulso do pé. Em qual caso você pensa em doença?
opcoes:
  - texto: Falta só o pedioso, no peito do pé
    retorno: Sozinho, costuma ser só o jeito daquele pé. Falta em muita gente sadia.
  - texto: Falta só o tibial, atrás do osso
    retorno: Sozinho, também pode ser normal. Veja se o pedioso do mesmo pé está cheio.
  - texto: Faltam os dois no mesmo pé
    certa: true
    retorno: Em gente sadia, isso quase não acontece.
barras:
  - { nome: Falta o pedioso, de: 3, ate: 14 }
  - { nome: Falta o tibial posterior, de: 0, ate: 10 }
  - { nome: Faltam os dois, de: 0, ate: 2 }
explica: >-
  As barras são de gente **sadia**. Quando uma artéria do pé nasce pequena, a outra cresce e compensa. Faltarem as duas
  por acaso é raro. Os dois pulsos ausentes são o melhor sinal de artéria doente na perna.
:::

::: pergunta
titulo: Pulso cheio, dor ao andar
texto: >-
  Uma mulher sente a panturrilha doer a cada duas quadras. Deitada na maca, os dois pulsos do pé estão cheios. E
  agora?
opcoes:
  - texto: Não é artéria, os pulsos estão aí
    retorno: Até 1 em cada 3 pessoas com a doença tem pulso no pé em repouso. Falta procurar na hora certa.
  - texto: Sentir de novo com o joelho bem esticado
    retorno: O joelho todo esticado aperta a artéria e apaga o pulso até de gente sadia.
  - texto: Pedir que ela ande e sentir de novo
    certa: true
    retorno: Na hora da dor, o pulso pode sumir.
explica: >-
  O pulso é uma **onda de pressão**. Em repouso, ela ainda atravessa o aperto. Com o esforço, o músculo pede mais
  sangue, e a onda some no pé.
:::

::: fim
titulo: Dez segundos de mão
desfecho: >-
  Seu Ademar mediu a pressão do tornozelo e foi logo à cirurgia vascular. Sem sangue, nenhum curativo resolve. Com o
  sangue de volta, a ferida começou a fechar.
linhas:
  - "**Compare sempre:** cada artéria com a sua igual do outro lado."
  - "**Desça em ordem:** virilha, joelho, tornozelo e pé. O aperto fica entre o último cheio e o primeiro fraco."
  - "**Faltam os dois pulsos do mesmo pé:** pense em artéria doente."
:::

::: resumo
linhas:
  - "**Sempre aos pares:** de cima para baixo, os dois lados ao mesmo tempo."
  - "**Menos no pescoço:** uma carótida de cada vez."
  - "**Alarme:** os dois pulsos do mesmo pé ausentes, ou virilha atrasada em relação ao punho."
imagem: pulsos-arteriais-perifericos-1
:::

::: gaveta
titulo: Como examinar os pulsos
resumo: De cima para baixo, sempre os dois lados
passos:
  - A pessoa deitada e relaxada, com braços, pernas e pescoço à mostra. Mãos aquecidas.
  - Use as polpas do indicador, do médio e do anular. Nunca o polegar.
  - "**Pescoço:** uma carótida de cada vez, de leve."
  - "**Braços:** braquial, radial e ulnar."
  - "**Barriga:** aorta e ilíacas, com as coxas um pouco dobradas."
  - "**Pernas:** femoral, poplíteo, tibial posterior e pedioso, nessa ordem."
  - Sinta cada par ao mesmo tempo e anote os dois lados.
  - Sinta o punho e a virilha juntos.
  - Ausculte os trajetos sem apertar.
  - "**Diga entre quais dois pontos o pulso se perde.**"
imagem: fig-28-2
blocos:
  - "manobra:Sequência dos pulsos arteriais periféricos"
  - "checklist:Exame dos pulsos periféricos em 10 passos"
  - "ilustracao:fig-28-2"
:::

::: gaveta
titulo: Onde pôr os dedos
resumo: Procure primeiro o osso vizinho
pontos:
  - "**Femoral:** logo abaixo da prega da virilha, no meio dela."
  - "**Poplíteo:** atrás do joelho um pouco dobrado, com as duas mãos. É o mais difícil."
  - "**Tibial posterior:** atrás do maléolo de dentro."
  - "**Pedioso:** peito do pé, entre o primeiro e o segundo osso. Muda de lugar: varra tudo."
  - "**Joelho todo esticado** apaga os pulsos do pé."
blocos:
  - "tabela:Onde encostar os dedos"
  - "ilustracao:pulsos-arteriais-perifericos-1"
  - "conceito:Quais desses entram na rotina"
:::

::: gaveta
titulo: Comparar é o exame
resumo: Um lado contra o outro
pontos:
  - "**Mais fraco de um lado:** artéria estreita ou fechada naquele lado."
  - "**Pulso é onda de pressão.** Ele pode passar por um aperto, só que menor."
  - "**Cuidado:** às vezes o dedo sente a onda de um pulso de cima, trazida pelos tecidos."
blocos:
  - "conceito:Dez segundos de mão que substituem um exame"
  - "perola:1"
  - "entendimento:Por que a amplitude vale mais que a presença"
:::

::: gaveta
titulo: Como anotar
resumo: Os dois lados e a escala
pontos:
  - "**0** ausente, **1+** fraco, **2+** normal, **3+** aumentado."
  - Em outra escala, duas cruzes são o máximo. Diga qual você usou.
  - Na dúvida, descreva com palavras.
blocos:
  - "conceito:Três escalas para a mesma coisa, e por que isso importa no prontuário"
:::

::: gaveta
titulo: "Carótidas: uma de cada vez"
resumo: O único par que não se aperta junto
pontos:
  - Apertar as duas pode cortar o sangue do cérebro.
  - O aperto pode frear o coração, causar desmaio ou soltar placa.
  - "**No idoso:** ausculte antes de apalpar."
blocos:
  - "pense:1"
:::

::: gaveta
titulo: Frêmito e sopro
resumo: O que vibra e o que faz barulho
pontos:
  - "**Frêmito:** a artéria vibra sob os dedos. É aperto, ou ligação direta com uma veia."
  - "**Sopro só na batida:** aperto ou dilatação."
  - "**Sopro sem parar:** fístula, a ligação direta de uma artéria com uma veia."
  - "**Sopro que some** pode ser artéria que fechou."
  - Anemia e esforço também dão sopro, sem doença da artéria.
blocos:
  - "sinal:Frêmito arterial"
  - "conceito:A parede e o sopro"
:::

::: gaveta
titulo: Punho e virilha ao mesmo tempo
resumo: O teste do jovem com pressão alta
pontos:
  - "**Normal:** não dá para dizer qual chega primeiro."
  - "**Virilha atrasada e fraca:** pense em coarctação da aorta."
  - Meça a pressão nos dois braços e nas duas pernas.
blocos:
  - "conceito:Duas mãos, dois pulsos, uma pergunta"
:::

::: gaveta
titulo: Teste de Allen
resumo: A mão vive com uma artéria só?
passos:
  - Aperte a radial.
  - Peça que feche a mão com força.
  - Peça que abra, sem soltar a radial.
  - "**Normal:** a cor volta rápido e por igual."
  - "**Alterado:** demora e volta em manchas. A ulnar não dá conta."
imagem: fig-28-3
blocos:
  - "sinal:Manobra de Allen alterada"
  - "ilustracao:fig-28-3"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos ao sentir os pulsos
passos:
  - Usar o polegar.
  - Apertar as duas carótidas juntas.
  - Anotar “pedioso ausente” sem varrer todo o peito do pé.
  - Chamar de doença um único pulso ausente no pé.
  - Escrever cruzes sem dizer a escala.
  - Ficar tranquilo porque há pulso em repouso.
blocos:
  - "conceito:Seis erros na palpação dos pulsos"
  - "perola:2"
  - "relampago:1"
:::

::: gaveta
titulo: Quando falta um pulso do pé
resumo: Um só costuma ser normal, os dois não
nivel: completo
pontos:
  - "**Falta o pedioso:** 3 a 14 em cada 100 pessoas sadias."
  - "**Falta o tibial posterior:** até 10 em cada 100."
  - "**Faltam os dois:** no máximo 2 em cada 100."
blocos:
  - "conceito:O pulso pedioso ausente na pessoa saudável"
:::

::: gaveta
titulo: Dois examinadores concordam?
resumo: Sobre ter pulso, sim; sobre estar fraco, quase nunca
nivel: completo
pontos:
  - "**Tem ou não tem:** boa concordância."
  - "**Normal ou diminuído, um lado só:** quase um sorteio."
  - Por isso, sinta os dois lados juntos e pergunte qual é o menor.
blocos:
  - "tabela:Concordância entre observadores para o exame dos pulsos"
  - "conceito:Lendo a tabela: o achado que se reproduz e o que não se reproduz"
:::

::: gaveta
titulo: Pulsos fora do lugar
resumo: Falta em cima e aparece embaixo
nivel: completo
pontos:
  - "**Sinal de Cowie:** falta o femoral, e os de baixo estão lá. Uma artéria do embrião ficou no lugar da outra."
  - "**Em volta do joelho ou do cotovelo:** pulsos novos podem ser caminhos que contornam um fechamento."
blocos:
  - "conceito:Pulsos que não estão onde deveriam"
  - "sinal:Sinal de Cowie"
:::

::: gaveta
titulo: O pulso que some com a posição
resumo: Adson e as manobras do ombro
nivel: completo
pontos:
  - Sinta a radial, mude a posição do braço ou da cabeça e veja se ela some.
  - "**Some e aparece sopro acima da clavícula:** a artéria está sendo apertada ali."
  - Só vale se acontecer de novo, várias vezes.
blocos:
  - "conceito:Manobras que dependem do pulso: o desfiladeiro e a mão"
  - "sinal:Manobra de Adson"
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
