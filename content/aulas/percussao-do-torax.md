---
topico: aparelho-respiratorio/exame-do-torax/percussao-do-torax
revisao: pendente
minutos: 8
caso:
  titulo: O décimo dia de antibiótico
  texto: >-
    Homem de 66 anos, tratando pneumonia na base direita há dez dias. A febre baixa continua, e a falta
    de ar piorou. O colega quer trocar o antibiótico.
  figura: dedo-percute
---

::: examina
titulo: Bata o dedo nas costas dele
texto: Ligue o som. Toque nos pontos, de cima para baixo, comparando os dois lados. Onde o som morre?
figura: costas
gesto: percutir
minimo: 4
pontos:
  - { nome: "Em cima, à esquerda", x: 0.38, y: 0.17, som: percussao-clara, resposta: "Som cheio, que dura um pouco." }
  - { nome: "Em cima, à direita", x: 0.62, y: 0.17, som: percussao-clara, resposta: "Som cheio, que dura um pouco." }
  - { nome: "Meio, à esquerda", x: 0.4, y: 0.44, som: percussao-clara, resposta: "Som cheio, que dura um pouco." }
  - { nome: "Meio, à direita", x: 0.6, y: 0.44, som: percussao-clara, resposta: "Som cheio, que dura um pouco." }
  - { nome: "Base esquerda", x: 0.34, y: 0.72, som: percussao-clara, resposta: "Som cheio, que dura um pouco." }
  - { nome: "Base direita", x: 0.66, y: 0.72, som: percussao-macica, certa: true, resposta: "Som seco e curto. O dedo apoiado sente a parede dura." }
botao: O som morre aqui
perto: Aqui o som ainda é cheio. Continue descendo e compare as duas bases.
explica: >-
  Claro, claro, claro, e de repente o som morre. Você achou a base **direita**. Agora falta saber
  o que ela esconde.
depois:
  - { forma: ponto, x: 0.66, y: 0.72, cor: alerta, rotulo: Som seco e curto }
:::

::: pergunta
titulo: Por que o som morreu ali?
opcoes:
  - texto: O osso ali é mais grosso
    retorno: As costelas dos dois lados são iguais, e à esquerda o som veio cheio. A diferença está mais fundo.
  - texto: Há menos ar debaixo do dedo
    certa: true
    retorno: Ar deixa a parede vibrar.
  - texto: A batida foi mais fraca
    retorno: Isso também muda o som, e é bom desconfiar. Por isso a força é sempre a mesma. Aqui ela foi igual.
explica: |
  Percutir é repetir uma pergunta: **aqui há mais ou menos ar do que no mesmo ponto do outro lado?**

  O dedo apoiado também responde. Onde não há ar, ele sente a parede **dura**.
:::

::: pergunta
titulo: Quantos dedos encostam na pele?
texto: Olhe a mão que fica apoiada.
figura: dedo-percute
opcoes:
  - texto: A mão inteira, para dar firmeza
    retorno: Dá firmeza e estraga o som. A palma apoiada abafa a vibração, e qualquer lugar parece surdo.
  - texto: Um só
    certa: true
    retorno: Os outros ficam no ar.
  - texto: Três, para cobrir mais área
    retorno: Cobrir mais área parece bom. Mas cada dedo a mais segura a parede e apaga a nota.
explica: >-
  Apoie só o dedo médio ou o indicador. Bata nele com a ponta de um dedo da outra mão. **O punho se
  move, o cotovelo não.** São dois golpes secos, com a mesma força dos dois lados.
:::

::: compara
titulo: Do ar demais ao ar nenhum
texto: Ouça cada um e olhe o desenho. O que muda é a altura da nota e quanto ela dura.
estados:
  - nome: Timpânico
    tracados: [{ curva: nota-timpanica }]
    som: percussao-timpanica
    texto: "Som de **tambor**, com nota que dá para cantar. Ar preso em uma cavidade: estômago, pneumotórax."
  - nome: Hipersonoro
    tracados: [{ curva: nota-hipersonora }]
    som: percussao-hipersonora
    texto: "A nota do som claro, **mais forte e mais longa**. Ar demais nos alvéolos: enfisema, crise de asma."
  - nome: Claro
    tracados: [{ curva: nota-clara }]
    som: percussao-clara
    texto: "O som do **pulmão normal**, cheio de ar."
  - nome: Submaciço
    tracados: [{ curva: nota-submacica }]
    som: percussao-submacica
    texto: "Mais fraco e mais curto. **Pouco ar:** sobre o coração, na pneumonia, no derrame pequeno."
  - nome: Maciço
    tracados: [{ curva: nota-macica }]
    som: percussao-macica
    texto: "Seco, e o dedo sente a parede dura. **Nenhum ar:** sobre o fígado, no derrame grande."
:::

::: pergunta
titulo: Que som é este?
texto: Outro paciente. Fuma há 40 anos, e os dois lados soam assim. Ouça e compare os desenhos.
som: percussao-hipersonora
tracados:
  - { curva: nota-clara, rotulo: Pessoa saudável }
  - { curva: nota-hipersonora, rotulo: Este paciente }
opcoes:
  - texto: Claro
    retorno: A nota é parecida, por isso confunde. Mas olhe quanto ela dura e a altura que alcança.
  - texto: Timpânico
    retorno: Os dois falam de ar demais. Só que o timpânico soa como tambor, com nota de música.
  - texto: Hipersonoro
    certa: true
    retorno: A mesma nota, mais forte e mais longa.
explica: >-
  Em quem fuma há muitos anos, a **hipersonoridade** aumenta bastante a probabilidade de doença
  pulmonar obstrutiva (RV 7,3). O ar entra, mas não consegue sair.
:::

::: examina
titulo: Ache o único tambor do tórax normal
texto: >-
  Agora é uma pessoa saudável, de frente. Bata nos pontos. Só um lugar do tórax normal soa como tambor.
figura: torax-frente
figuraDepois: torax-visceras
gesto: percutir
minimo: 3
pontos:
  - { nome: "Direita, em cima", x: 0.34, y: 0.29, som: percussao-clara, resposta: "Som cheio." }
  - { nome: "Esquerda, em cima", x: 0.68, y: 0.29, som: percussao-clara, resposta: "Som cheio." }
  - { nome: "Ao lado do esterno, à esquerda", x: 0.58, y: 0.5, som: percussao-submacica, resposta: "Mais fraco e mais curto.", retorno: "É som de pouco ar: ali o coração fica atrás de uma beirada de pulmão. Procure um som que dure." }
  - { nome: "Embaixo, à direita", x: 0.3, y: 0.71, som: percussao-macica, resposta: "Seco. O dedo sente a parede dura.", retorno: "É som de nenhum ar: ali mora o fígado. O tambor está do outro lado." }
  - { nome: "Embaixo, à esquerda", x: 0.7, y: 0.74, som: percussao-timpanica, certa: true, resposta: "Nota de tambor, que demora a sumir." }
botao: É este o tambor
perto: Este é o som do pulmão normal. Desça e procure uma nota de tambor.
explica: >-
  É o **espaço de Traube**: o estômago com ar, logo atrás das costelas. Treine o ouvido ali. Se você
  ouvir tambor em outro lugar do tórax, pense em pneumotórax.
depois:
  - { forma: letra, x: 0.34, y: 0.324, texto: A, rotulo: "Pulmão: claro" }
  - { forma: letra, x: 0.602, y: 0.458, texto: B, rotulo: "Coração: submaciço" }
  - { forma: letra, x: 0.354, y: 0.698, texto: C, rotulo: "Fígado: maciço" }
  - { forma: letra, x: 0.646, y: 0.732, texto: D, rotulo: "Estômago: timpânico" }
:::

::: pergunta
titulo: Se fosse percutir por um motivo só, qual seria?
opcoes:
  - texto: Achar um nódulo no meio do pulmão
    retorno: Seria ótimo. Mas o nódulo fica cercado de ar, e o dedo não o percebe. Nenhum foi achado assim.
  - texto: Achar um derrame pleural
    certa: true
    retorno: É aqui que ela brilha.
  - texto: Achar uma pneumonia no começo
    retorno: Às vezes ela aparece. Só que, comparada com a radiografia, a percussão perde a maioria.
explica: |
  Som normal dos dois lados **reduz muito** a probabilidade de derrame (RV 0,1).

  **O que a percussão achou, comparada com a radiografia:**
barras:
  - { nome: Grandes derrames, de: 100, ate: 100 }
  - { nome: Pulmão sólido, de: 0, ate: 15 }
  - { nome: Nódulos, de: 0, ate: 0 }
:::

::: pergunta
titulo: Pulmão sólido ou líquido?
texto: >-
  Volte ao homem do antibiótico. Na base direita o som é maciço. Você põe a mão, ele diz "trinta e três",
  e **nada vibra**.
opcoes:
  - texto: É a pneumonia, que não melhorou
    retorno: Ela também deixa o som surdo. Mas o pulmão sólido conduz bem a voz, e a sua mão sentiria mais, e não menos.
  - texto: Há líquido entre o pulmão e a parede
    certa: true
    retorno: Som surdo e voz apagada, juntos.
  - texto: É o fígado, que fica à direita
    retorno: O fígado também soa maciço, na frente e embaixo. Nas costas, essa altura ainda deveria ser pulmão.
explica: |
  Leia sempre os dois juntos:

  **Surdo e vibra mais:** pulmão sólido. **Surdo e não vibra:** líquido, ou brônquio fechado.
depois:
  figura: pleura-derrame
:::

::: pergunta
titulo: Ele se inclina, e o som volta
texto: >-
  Você percute a **coluna** dele, sentado: maciça. Ele se inclina para a frente, e você bate no mesmo
  lugar, com a mesma força.
tracados:
  - { curva: nota-macica, rotulo: Sentado }
  - { curva: nota-clara, rotulo: Inclinado para a frente }
opcoes:
  - texto: O líquido está solto e escorreu
    certa: true
    retorno: Só o que é líquido sai do lugar.
  - texto: A pneumonia mudou de lugar
    retorno: Pulmão sólido não escorre. Se fosse ela, a coluna continuaria surda.
  - texto: O pulmão se encheu de ar outra vez
    retorno: Ele não abriria em dois segundos. Pense no que se move sozinho quando o corpo inclina.
explica: >-
  É o **sinal de Signorelli**. A coluna surda que clareia indica **derrame livre**. Se continuar surda,
  pense em pulmão sólido.
:::

::: pergunta
titulo: Ache o erro do colega
texto: >-
  À esquerda, ele bate forte. À direita, com pena do paciente, bate de leve. Anota:
  "submacicez à direita".
opcoes:
  - texto: Ele deveria ter começado pela direita
    retorno: A ordem não muda a nota. O que muda é o que ele fez diferente em cada lado.
  - texto: "Nenhum: som mais fraco é submacicez"
    retorno: Submacicez é um som mais fraco, é verdade. Mas ela só vale se a batida foi igual.
  - texto: Ele bateu com forças diferentes
    certa: true
    retorno: Batida fraca imita falta de ar.
explica: >-
  É o erro que mais cria achado falso. **Mesma força, mesmo ponto, dos dois lados.** Se o paciente sente
  dor, bata de leve nos dois.
:::

::: pergunta
titulo: Trocar o antibiótico resolve?
texto: "Décimo dia, febre, falta de ar, e agora um derrame à direita. O que fazer hoje?"
opcoes:
  - texto: Trocar e reavaliar em três dias
    retorno: O remédio pode até mudar. Mas se houver pus na pleura, ele não resolve sozinho, e três dias custam caro.
  - texto: Dar um diurético, porque é líquido
    retorno: O nome engana. Esse líquido vem da infecção ao lado, e não de água sobrando no corpo.
  - texto: Pedir imagem hoje e colher o líquido
    certa: true
    retorno: Antes de tratar, saiba que líquido é.
explica: >-
  Imagem **hoje**. Depois, puncionar e analisar o líquido. **Se for pus, ele precisa ser drenado.**
  Trocar o antibiótico sozinho não resolve.
:::

::: fim
titulo: O dedo achou o que o remédio não alcançava
desfecho: >-
  O som morreu na base direita, a voz não vibrou, e a coluna clareou quando ele se inclinou. Era derrame.
  Com a imagem e a punção no mesmo dia, o tratamento mudou de rumo.
linhas:
  - "**Compare o mesmo ponto dos dois lados,** com a mesma força."
  - "**Surdo e não vibra:** líquido. **Surdo e vibra mais:** pulmão sólido."
  - "**Percuta pelo derrame.** Som normal o torna pouco provável."
:::

::: resumo
linhas:
  - "**Mão:** um dedo só na pele, punho solto, dois golpes iguais dos dois lados."
  - "**Som:** mais ar, mais alto e longo. Menos ar, mais surdo, e a parede endurece."
  - "**Depois:** achou som surdo na base? Peça \"trinta e três\" e percuta a coluna com ele inclinado."
imagem: percussao-do-torax-1
:::

::: gaveta
titulo: Como percutir
resumo: Um dedo na pele, punho solto, oito passos
passos:
  - Paciente sentado, você atrás dele. Avise que não vai doer.
  - "Apoie só um dedo na pele, firme. Os outros e a palma ficam no ar."
  - Bata nele, na segunda falange, com a ponta de um dedo da outra mão.
  - Mova apenas o punho. O cotovelo fica parado.
  - "Dois golpes secos e iguais. Tire o dedo logo depois do segundo."
  - Desça de cada lado e volte comparando ponto com ponto.
  - "Faça os lados, com os braços dele erguidos, e depois a frente."
  - "Anote o som e a resistência que o dedo sentiu."
imagem: fig-22-1
blocos:
  - "conceito:O que a percussão pergunta"
  - "perola:1"
  - "manobra:Percussão dígito-digital do tórax"
  - "ilustracao:fig-22-1"
  - "checklist:Percussão do tórax em 10 passos"
:::

::: gaveta
titulo: Os cinco sons
resumo: Ouça e compare, do ar demais ao ar nenhum
pontos:
  - "**Timpânico:** ar preso. Estômago (normal), pneumotórax, caverna grande."
  - "**Hipersonoro:** ar demais nos alvéolos. Enfisema, crise de asma."
  - "**Claro:** pulmão normal."
  - "**Submaciço:** pouco ar. Coração (normal), pneumonia, derrame pequeno."
  - "**Maciço:** nenhum ar. Fígado (normal), derrame, pneumonia extensa, atelectasia."
sons:
  - { arquivo: percussao-timpanica, nome: Timpânico }
  - { arquivo: percussao-hipersonora, nome: Hipersonoro }
  - { arquivo: percussao-clara, nome: Claro }
  - { arquivo: percussao-submacica, nome: Submaciço }
  - { arquivo: percussao-macica, nome: Maciço }
blocos:
  - "tabela:Os cinco sons da percussão torácica"
  - "sinal:Macicez torácica à percussão"
  - "sinal:Hipersonoridade e timpanismo torácicos"
:::

::: gaveta
titulo: Mapa normal
resumo: Onde o tórax saudável já não soa claro
pontos:
  - "**Ápices:** claro até cerca de 3 cm acima da clavícula."
  - "**Direita, na frente:** claro até o 4º espaço. Fígado maciço a partir do 5º ou 6º."
  - "**Esquerda, na frente:** submaciço do coração, da 4ª à 6ª costela."
  - "**Abaixo, à esquerda:** timpânico do espaço de Traube."
  - "**Costas:** som mais fraco que na frente. Compare sempre pontos iguais."
blocos:
  - "ilustracao:percussao-do-torax-1"
  - "conceito:O mapa normal"
:::

::: gaveta
titulo: Líquido ou pulmão sólido?
resumo: Frêmito e sinal de Signorelli
pontos:
  - "**Primeiro o frêmito:** mais forte é pulmão sólido. Apagado é líquido, ou brônquio fechado."
  - "**Depois a coluna:** surda com ele sentado e clara quando se inclina é derrame livre."
  - "**Continuou surda:** pense em pulmão sólido."
blocos:
  - "sinal:Sinal de Signorelli"
:::

::: gaveta
titulo: Espaço de Traube
resumo: O tambor normal, e o baço que o cala
pontos:
  - "**Onde fica:** na frente, embaixo, à esquerda, sobre o fundo do estômago."
  - "**Ficou maciço?** Aumenta um pouco a probabilidade de baço grande (RV 2,1). Continue o exame do baço."
blocos:
  - "conceito:Espaço de Traube"
  - "relampago:1"
:::

::: gaveta
titulo: Erros comuns
resumo: Cinco jeitos de criar um som falso
passos:
  - Pousar a mão inteira na parede.
  - Bater com força diferente nos dois lados.
  - Bater com o cotovelo ou o ombro, com o punho duro.
  - Confundir hipersonoro com timpânico.
  - Medir o diafragma em centímetros com o dedo.
blocos:
  - "conceito:Cinco erros que estragam a percussão"
  - "perola:2"
  - "entendimento:Por que o mesmo pulmão pode soar diferente"
:::

::: gaveta
titulo: Quanto vale cada achado
resumo: Ótima para derrame, fraca para o resto
nivel: completo
pontos:
  - "**Som normal:** reduz muito a probabilidade de derrame (RV 0,1). Não afasta pneumonia."
  - "**Surdo de um lado:** aumenta a de derrame (RV 4,8) e, menos, a de pneumonia (RV 3,0)."
  - "**Hipersonoro em fumante antigo:** aumenta bastante a de doença obstrutiva (RV 7,3)."
blocos:
  - "conceito:O que a percussão prediz"
  - "pense:1"
:::

::: gaveta
titulo: Limites e movimento das bases
resumo: Compare os lados, não meça
nivel: completo
pontos:
  - "**Uma base que não desce,** enquanto a outra desce, mostra o lado da lesão."
  - "**Não anote centímetros:** o erro é de 1 a 3 cm."
blocos:
  - "conceito:Limites e mobilidade das bases"
  - "conceito:Até onde chega o golpe"
:::

::: gaveta
titulo: Nomes que caem em prova
resumo: Skoda, Grocco, Krönig e pote rachado
nivel: completo
pontos:
  - "**Ressonância skódica:** som aberto demais logo acima de um derrame."
  - "**Triângulo de Grocco:** área surda nas costas, do lado oposto ao de um grande derrame."
  - "**Istmo de Krönig:** faixa clara sobre o ápice do pulmão."
  - "**Pote rachado:** som sobre cavernas superficiais."
blocos:
  - "conceito:Epônimos que ainda circulam"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as três frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
