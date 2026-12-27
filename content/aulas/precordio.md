---
topico: aparelho-cardiovascular/exame-cardiaco/inspecao-e-palpacao-do-precordio
revisao: pendente
minutos: 7
caso:
  titulo: O sopro que sumiu
  texto: >-
    Homem de 58 anos, hipertenso mal controlado. O preceptor descreveu um sopro na ponta do coração.
    Você encosta o estetoscópio no 5º espaço, na linha hemiclavicular, e não ouve nada.
  figura: precordio-normal
---

::: pergunta
titulo: O sopro não está onde devia. E agora?
texto: Seu estetoscópio está no 5º espaço, na linha hemiclavicular. Silêncio.
opcoes:
  - texto: Registro que não há sopro
    retorno: É tentador confiar no ponto decorado. Mas o sopro da ponta se ouve onde a ponta está, e você ainda não sabe onde ela bate.
  - texto: Palpo o tórax e procuro a ponta
    certa: true
    retorno: Primeiro a mão, depois o estetoscópio.
  - texto: Aperto mais o estetoscópio
    retorno: Apertar ajuda a ouvir sons agudos. Se o lugar estiver errado, a força não resolve.
explica: >-
  O 5º espaço é o endereço mais comum. Só a mão diz o endereço **deste** paciente.
  Quem palpa antes de auscultar, ausculta no lugar certo.
:::

::: toque
titulo: Onde a ponta deve bater?
texto: Adulto de porte médio, coração de tamanho normal. Toque no lugar.
figura: precordio-normal
alvo: { x: 0.6515, y: 0.7015, raio: 0.085 }
zonas:
  - { x0: 0, y0: 0, x1: 0.42, y1: 1, texto: "Você foi para o lado direito do paciente. A ponta aponta para a esquerda dele, que fica à sua direita na figura." }
  - { x0: 0.42, y0: 0, x1: 0.56, y1: 1, texto: "Aqui é o esterno e a beira dele. Quem fica logo atrás é o ventrículo direito. A ponta fica mais para fora." }
  - { x0: 0.56, y0: 0, x1: 1, y1: 0.6, texto: "Alto demais. Desça contando os espaços até o 5º." }
  - { x0: 0.56, y0: 0.8, x1: 1, y1: 1, texto: "Baixo demais para um coração de tamanho normal. Suba até o 5º espaço." }
  - { x0: 0.735, y0: 0, x1: 1, y1: 1, texto: "Para fora demais. O normal fica na linha que desce do meio da clavícula." }
perto: Quase. Procure o 5º espaço, na linha que desce do meio da clavícula.
explica: >-
  Este é o **ictus cordis**, ou choque da ponta: a ponta do ventrículo esquerdo encostando na parede.
  No adulto de porte médio, ele bate no **5º espaço**, na **linha hemiclavicular esquerda**.
depois:
  - { forma: linha, x1: 0.6515, y1: 0.2, x2: 0.6515, y2: 0.86, rotulo: Linha hemiclavicular esquerda }
  - { forma: ponto, x: 0.6515, y: 0.7015, cor: ok, rotulo: Ictus cordis }
:::

::: mostra
titulo: Achou? Então meça
figura: ictus-dedo
marcas:
  - { forma: linha, x1: 0.622, y1: 0.215, x2: 0.659, y2: 0.51, rotulo: Linha hemiclavicular esquerda }
texto: |
  Procure com vários dedos. Termine com um só, em cima da batida.

  O ictus normal cabe em **uma ou duas polpas digitais**: cerca de 2 a 3 cm.
:::

::: compara
titulo: O corpo muda o endereço
texto: Os três são normais. Compare onde a ponta bate em cada um.
estados:
  - nome: Mediolíneo
    figura: precordio-normal
    marcas:
      - { forma: linha, x1: 0.6515, y1: 0.2, x2: 0.6515, y2: 0.86, rotulo: Linha hemiclavicular }
      - { forma: ponto, x: 0.6515, y: 0.7015, cor: ok, rotulo: Ictus }
    texto: "Porte médio: **5º espaço, na linha**. É a posição de referência."
  - nome: Brevilíneo
    figura: precordio-normal
    marcas:
      - { forma: linha, x1: 0.6515, y1: 0.2, x2: 0.6515, y2: 0.86, rotulo: Linha hemiclavicular }
      - { forma: ponto, x: 0.707, y: 0.545, cor: ok, rotulo: Ictus }
    texto: "Tórax largo e curto: o ictus sobe para o **4º espaço**, cerca de **2 cm para fora**."
  - nome: Longilíneo
    figura: precordio-normal
    marcas:
      - { forma: linha, x1: 0.6515, y1: 0.2, x2: 0.6515, y2: 0.86, rotulo: Linha hemiclavicular }
      - { forma: ponto, x: 0.61, y: 0.692, cor: ok, rotulo: Ictus }
    texto: "Tórax estreito e comprido: **5º espaço**, de **1 a 2 cm para dentro** da linha."
:::

::: pergunta
titulo: Você procurou e não achou. É doença?
texto: Paciente deitado de costas. A mão não sente batida nenhuma na ponta.
opcoes:
  - texto: Não, e anoto "precórdio normal"
    retorno: A primeira metade está certa. Mas você não sentiu o ictus, então não sabe se ele é normal. Anote "ictus não palpável" e siga o exame.
  - texto: Sim, o coração bate fraco
    retorno: Parece lógico, mas em boa parte dos adultos saudáveis o ictus não chega à mão.
  - texto: Não, por si só
    certa: true
    retorno: Não achar, sozinho, não é doença.
explica: |
  Obesidade, enfisema, músculo e mama escondem a batida.

  Vire o paciente para o lado esquerdo e peça para soltar todo o ar. A ponta encosta na parede e aparece mais.

  **Adultos em que o ictus é palpável:**
barras:
  - { nome: Deitado de costas, de: 25, ate: 40 }
  - { nome: Deitado sobre o lado esquerdo, de: 50, ate: 73 }
:::

::: compara
titulo: E se o ventrículo esquerdo dilatar?
estados:
  - nome: Normal
    figura: precordio-normal
    marcas:
      - { forma: linha, x1: 0.6515, y1: 0.2, x2: 0.6515, y2: 0.86, rotulo: Linha hemiclavicular }
      - { forma: ponto, x: 0.6515, y: 0.7015, cor: ok, rotulo: Ictus }
    texto: A ponta bate no 5º espaço, na linha. Cabe em uma ou duas polpas.
  - nome: Dilatado
    figura: precordio-dilatado
    marcas:
      - { forma: linha, x1: 0.6515, y1: 0.2, x2: 0.6515, y2: 0.86, rotulo: Linha hemiclavicular }
      - { forma: ponto, x: 0.746, y: 0.784, cor: alerta, rotulo: Ictus }
    texto: "O ventrículo cresce e **empurra a ponta para baixo e para fora**. O ictus também alarga: **três polpas ou mais**."
:::

::: procura
titulo: Agora é com a sua mão
texto: >-
  Volte ao paciente de 58 anos. O desenho mostra um coração normal, e o dele pode não ser.
  Arraste o dedo pelo tórax e pare onde a batida for mais forte.
figura: precordio-normal
figuraDepois: precordio-dilatado
alvo: { x: 0.746, y: 0.784, raio: 0.06 }
alcance: 0.34
medidor: Força da batida no seu dedo
explica: >-
  O ictus deste paciente está no **6º espaço, para fora da linha hemiclavicular**, e ocupa **três polpas**.
  O coração dele não é o do primeiro desenho.
depois:
  - { forma: linha, x1: 0.6515, y1: 0.2, x2: 0.6515, y2: 0.86, rotulo: Linha hemiclavicular }
  - { forma: ponto, x: 0.6515, y: 0.7015, cor: neutra, rotulo: Onde se esperava }
  - { forma: ponto, x: 0.746, y: 0.784, cor: alerta, rotulo: Onde ele bate }
:::

::: pergunta
titulo: O que esse ictus conta?
texto: 6º espaço, para fora da linha, três polpas digitais.
opcoes:
  - texto: O ventrículo esquerdo dilatou
    certa: true
    retorno: Posição e tamanho contam a mesma história.
  - texto: O ventrículo direito cresceu
    retorno: É a troca mais comum. Mas o ventrículo direito não forma a ponta, e quase não muda o ictus.
  - texto: É só o biotipo dele
    retorno: O biotipo muda a posição. Ele não explica um ictus que ocupa três polpas.
explica: >-
  Quem forma a ponta é o ventrículo esquerdo. Ao dilatar, ele leva a ponta para baixo e para fora,
  e ela encosta em um pedaço maior da parede.
:::

::: pergunta
titulo: E se fosse o ventrículo direito?
texto: Ele também pode crescer. Onde a sua mão perceberia?
opcoes:
  - texto: Na ponta, como o esquerdo
    retorno: Quem forma a ponta é o esquerdo. Por isso um ictus normal não afasta doença do lado direito.
  - texto: Na fúrcula, acima do esterno
    retorno: O que pulsa ali é a aorta. Em gente saudável, isso aparece depois de esforço ou emoção.
  - texto: Na beira esquerda do esterno
    certa: true
    retorno: Ele mora logo atrás do esterno.
explica: >-
  Apoie a borda da mão na beira do esterno, embaixo. Se ela for **erguida em bloco a cada sístole**,
  pense em ventrículo direito hipertrofiado ou dilatado.
depois:
  figura: borda-esternal
  marcas:
    - { forma: ponto, x: 0.478, y: 0.545, cor: azul, rotulo: "Ventrículo direito, atrás do esterno" }
:::

::: pergunta
titulo: Ache o que faltou
texto: >-
  Um colega anotou: "Ictus no 6º espaço, para fora da linha. Coração aumentado."
  O que ele precisava conferir antes de concluir?
opcoes:
  - texto: A frequência cardíaca
    retorno: A frequência não muda o endereço da ponta. Procure algo que empurre o coração inteiro.
  - texto: O formato do tórax
    certa: true
    retorno: O coração pode mudar de lugar sem mudar de tamanho.
  - texto: A percussão do coração
    retorno: Ela só acerta nos corações muito grandes e saiu da rotina. Não separa coração grande de coração deslocado.
explica: >-
  Escoliose, tórax infundibuliforme (o peito escavado), derrame pleural e diafragma elevado, como na ascite,
  **deslocam o coração sem aumentá-lo**. Olhe o tórax primeiro.
:::

::: pergunta
titulo: Onde você ausculta a ponta agora?
texto: De volta ao paciente de 58 anos. Escolha o ponto.
figura: precordio-dilatado
marcas:
  - { forma: letra, x: 0.53, y: 0.63, texto: A }
  - { forma: letra, x: 0.6515, y: 0.7015, texto: B }
  - { forma: letra, x: 0.746, y: 0.784, texto: C }
opcoes:
  - texto: "A: na beira do esterno"
    retorno: Ali se ouve melhor a tricúspide. O sopro descrito era o da ponta.
  - texto: "B: no 5º espaço, na linha"
    retorno: É o endereço decorado, e foi ali que o sopro sumiu. Neste paciente, a ponta se mudou.
  - texto: "C: em cima do ictus"
    certa: true
    retorno: O foco mitral acompanha a ponta.
explica: Você muda o estetoscópio dois dedos para fora, e o sopro aparece. Ouça.
depois:
  figura: precordio-dilatado
  marcas:
    - { forma: ponto, x: 0.746, y: 0.784, cor: ok, rotulo: Foco mitral deste paciente }
  som: sopro-regurgitacao
:::

::: fim
titulo: O sopro estava lá
desfecho: >-
  O ventrículo esquerdo dilatou e levou a ponta para o 6º espaço. O sopro foi junto.
  Anote os dois achados e leve à equipe: eles justificam o ecocardiograma.
linhas:
  - "**Palpe antes de auscultar.** A mão dá o endereço do foco mitral."
  - "**Ictus para baixo e para fora, com três polpas ou mais:** pense em ventrículo esquerdo dilatado."
  - "**Beira do esterno que sobe em bloco:** pense em ventrículo direito."
:::

::: resumo
linhas:
  - "**Normal:** 5º espaço, linha hemiclavicular esquerda, uma ou duas polpas digitais."
  - "**Desceu e saiu, com três polpas ou mais:** pense em ventrículo esquerdo dilatado."
  - "**Beira do esterno que sobe em bloco:** pense em ventrículo direito."
imagem: inspecao-e-palpacao-do-precordio-1
:::

::: gaveta
titulo: Como examinar
resumo: Do olhar ao frêmito, em sete passos
passos:
  - Paciente de costas, tórax descoberto. Você do lado direito dele.
  - Olhe de lado, com luz rasante, e dos pés do leito. Procure abaulamento.
  - Procure o ictus com vários dedos, da ponta para o esterno. Termine com um só.
  - Anote o espaço, a distância da linha hemiclavicular e quantas polpas ele ocupa.
  - "Não achou? Decúbito lateral esquerdo, soltar todo o ar e segurar."
  - Borda da mão na beira esquerda do esterno. Depois, epigástrio e fúrcula.
  - Face palmar dos dedos nos focos, à procura de frêmito.
texto: "**Ausculte enquanto palpa:** só as bulhas dizem se o movimento é da sístole."
blocos:
  - "conceito:Duas mãos, um só gesto"
  - "manobra:Inspeção e palpação do precórdio"
  - "checklist:Inspeção e palpação do precórdio em 10 passos"
:::

::: gaveta
titulo: Onde fica e quanto mede o ictus
resumo: 5º espaço, linha hemiclavicular, uma ou duas polpas
pontos:
  - "**Mediolíneo:** 5º espaço, na linha hemiclavicular esquerda."
  - "**Brevilíneo:** 4º espaço, cerca de 2 cm para fora."
  - "**Longilíneo:** 5º espaço, 1 a 2 cm para dentro. Há referência que o situa no 6º espaço."
  - "**Extensão:** uma ou duas polpas, cerca de 2 a 3 cm."
  - "**Mobilidade:** anda 1 a 2 cm quando o paciente vira de lado."
  - "**É palpável** em 25 a 40% dos adultos de costas e em 50 a 73% sobre o lado esquerdo."
imagem: fig-16-1
blocos:
  - "conceito:Localização"
  - "ilustracao:fig-16-1"
  - "conceito:Extensão, intensidade e mobilidade"
  - "pense:1"
:::

::: gaveta
titulo: Ictus desviado ou aumentado
resumo: "Para baixo e para fora: ventrículo esquerdo"
pontos:
  - "**Para baixo e para fora:** o ventrículo esquerdo dilatou."
  - "**Três polpas ou mais:** dilatação ou hipertrofia."
  - "**Antes de concluir, olhe o tórax:** escoliose, tórax infundibuliforme, derrame pleural e diafragma elevado deslocam o coração sem aumentá-lo."
  - "**Ictus normal não afasta** sobrecarga do ventrículo direito."
blocos:
  - "sinal:Ictus cordis desviado ou aumentado"
  - "ilustracao:inspecao-e-palpacao-do-precordio-1"
  - "relampago:1"
:::

::: gaveta
titulo: Beira do esterno que levanta
resumo: Ventrículo direito hipertrofiado ou dilatado
pontos:
  - "**Como sentir:** borda da mão na beira esquerda do esterno, embaixo. Ela é erguida em bloco a cada sístole."
  - "**Pense em:** hipertrofia do ventrículo direito, hipertensão pulmonar, estenose pulmonar e cardiopatias congênitas."
  - "**Costuma vir com:** retração na ponta e pulsação no epigástrio."
imagem: fig-16-3
blocos:
  - "sinal:Levantamento em massa do precórdio (impulsão sistólica)"
  - "ilustracao:fig-16-3"
  - "entendimento:Por que o ventrículo direito não desloca o ictus"
:::

::: gaveta
titulo: Frêmito
resumo: O sopro que a mão sente
pontos:
  - "**Responda três perguntas:** onde, em que fase do ciclo e com que intensidade."
  - "**Significa** turbulência importante. Acompanha os sopros mais intensos."
  - "**Pense em:** estenose aórtica, estenose pulmonar, insuficiência mitral importante, comunicação interventricular e persistência do canal arterial."
blocos:
  - "sinal:Frêmito cardiovascular"
:::

::: gaveta
titulo: Abaulamento e outras pulsações
resumo: Parede que cresceu, epigástrio e fúrcula
pontos:
  - "**Abaulamento:** procure de lado, com luz rasante. O responsável habitual é o ventrículo direito dilatado, sobretudo na criança."
  - "**Epigástrio:** quase sempre é a aorta. No ângulo xifoesternal, pense em ventrículo direito. No fígado, pense na valva tricúspide."
  - "**Fúrcula:** é a crossa da aorta, comum depois de esforço. Batida muito forte pede investigar a aorta ou um estado hipercinético."
blocos:
  - "sinal:Abaulamento precordial"
  - "conceito:Pulsações epigástricas e de fúrcula"
:::

::: gaveta
titulo: Erros comuns
resumo: Cinco jeitos de perder o achado
passos:
  - Palpar sem auscultar.
  - Julgar a força do ictus em decúbito lateral. A posição serve para achar e medir.
  - Usar a linha mamilar como referência.
  - Concluir coração aumentado sem olhar o tórax.
  - Escrever "precórdio normal" quando o ictus não foi achado. Escreva "ictus não palpável".
blocos:
  - "conceito:Cinco erros que custam achados"
  - "perola:1"
  - "perola:2"
:::

::: gaveta
titulo: Propulsivo ou difuso?
resumo: Força fala de hipertrofia, área fala de dilatação
nivel: completo
pontos:
  - "**Difuso:** ocupa três polpas ou mais. Fala de dilatação."
  - "**Propulsivo:** levanta a mão a cada batida. Fala de hipertrofia."
  - Na clínica, os dois costumam vir juntos.
blocos:
  - "conceito:Propulsivo, difuso e globoso"
:::

::: gaveta
titulo: Hipercinético, sustentado ou retrátil?
resumo: O tempo do movimento, contra as bulhas
nivel: completo
pontos:
  - "**Hipercinético:** acaba no meio da sístole, só que mais amplo. Vale pouco sozinho."
  - "**Sustentado:** vai até B2 ou além. É sempre anormal."
  - "**Retrátil:** afunda na sístole. Pense em pericardite constritiva ou insuficiência tricúspide grave."
blocos:
  - "conceito:Hipercinético, sustentado e retrátil"
  - "conceito:Choque valvar e ritmo de galope à palpação"
:::

::: gaveta
titulo: Quando não é o coração
resumo: O que desloca o ictus sem aumentar nada
nivel: completo
pontos:
  - Escoliose e tórax infundibuliforme.
  - Derrame pleural.
  - "Diafragma elevado: ascite e obesidade."
  - "**A melhor referência** é a linha hemiclavicular. A pior é a linha mamilar."
blocos:
  - "conceito:Deslocamento do ictus, quando não é o coração"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as três frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
