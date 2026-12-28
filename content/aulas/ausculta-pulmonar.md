---
topico: aparelho-respiratorio/exame-do-torax/ausculta-pulmonar
revisao: pendente
minutos: 9
caso:
  titulo: "\"Já parou de chiar\""
  texto: >-
    Mulher de 22 anos com asma, em crise desde a madrugada. Às 7 horas, chiava alto. Às 9 horas, o colega
    diz: "Melhorou, quase não chia mais". Ela está quieta, de olhos quase fechados.
  figura: ausculta-costas
---

::: pergunta
titulo: Ela está de blusa. O que você faz?
texto: Você tem o estetoscópio na mão, e a enfermaria está cheia.
opcoes:
  - texto: Ausculto por cima da blusa, para ganhar tempo
    retorno: Economiza segundos e custa o exame. O tecido roçando imita estalos e atrito com perfeição.
  - texto: Peço licença e ausculto na pele
    certa: true
    retorno: O receptor toca a pele, sempre.
  - texto: Deixo descansar, já que ela se acalmou
    retorno: Quieta e de olhos fechados não é o mesmo que calma. Ela precisa do exame agora.
explica: >-
  Peça silêncio e respiração um pouco mais funda, de boca entreaberta. Comece pelas costas, de cima
  para baixo, **comparando os dois lados**. Desça bem abaixo da ponta da escápula.
:::

::: compara
titulo: O mesmo ar, sons diferentes
texto: Ouça e olhe o desenho. O primeiro morro é a inspiração. O segundo é a expiração.
estados:
  - nome: Traqueia
    tracados: [{ curva: folego-bronquico }]
    som: som-traqueal
    texto: "No **pescoço**. Som forte e áspero, com uma pausa. A expiração é a mais longa."
  - nome: Brônquios
    tracados: [{ curva: folego-bronquico }]
    som: som-bronquico
    texto: "**Junto ao esterno**. Parecido com o da traqueia, um pouco mais fraco na expiração."
  - nome: Transição
    tracados: [{ curva: folego-igual }]
    som: som-broncovesicular
    texto: "**Entre as escápulas, à direita**, e no alto do esterno. As duas fases são iguais."
  - nome: Pulmão
    tracados: [{ curva: folego-normal }]
    som: murmurio-vesicular
    texto: "**Em quase todo o tórax**. Suave, com a expiração curta e fraca. É o murmúrio vesicular."
:::

::: pergunta
titulo: Este som está no lugar certo?
texto: Você ouve isto **embaixo, nas costas**, de um lado só.
tracados: [{ curva: folego-bronquico }]
som: som-bronquico
opcoes:
  - texto: "Sim: é o som dos brônquios"
    retorno: O som é mesmo o dos brônquios. Mas eles não ficam ali. Perto da base, só deveria chegar o murmúrio.
  - texto: "Sim, se a pessoa respira fundo"
    retorno: Respirar fundo deixa o murmúrio mais forte. Ele continua suave, sem pausa e com a expiração curta.
  - texto: "Não: ali só deveria chegar o murmúrio"
    certa: true
    retorno: É um som normal no lugar errado.
explica: |
  O pulmão com ar é um **filtro**: deixa passar o grave e segura o agudo. Se ele fica sólido,
  o som dos brônquios passa inteiro até a pele.

  **Som brônquico embaixo, nas costas, é sempre anormal.**
depois:
  figura: pleura-pneumonia
:::

::: pergunta
titulo: Ouça. Qual desenho é este som?
som: estertores-finos
opcoes:
  - texto: Estalos no começo e na expiração
    tracado: { curva: folego-estalos-grossos }
    retorno: Há estalos, você ouviu bem. Preste atenção na hora em que eles vêm e em quantos são.
  - texto: Um som contínuo, musical
    tracado: { curva: folego-sibilo }
    retorno: Este seria um chiado, como um assobio comprido. O que você ouviu vem picado.
  - texto: Muitos estalos no fim da inspiração
    certa: true
    tracado: { curva: folego-estalos-finos }
    retorno: Curtos, agudos e no fim.
explica: >-
  São os **estertores finos**. As vias pequenas estavam coladas e se abrem uma por uma, quando o pulmão
  já está quase cheio.
:::

::: compara
titulo: Dois estalos, dois lugares
estados:
  - nome: Finos
    figura: alveolos-colados
    tracados: [{ curva: folego-estalos-finos }]
    som: estertores-finos
    texto: "**Do meio para o fim** da inspiração. Pneumonia, congestão do coração, fibrose."
  - nome: Grossos
    figura: bronquio-catarro
    tracados: [{ curva: folego-estalos-grossos }]
    som: estertores-grossos
    texto: "**No começo** da inspiração e na expiração. É catarro borbulhando: bronquite crônica, bronquiectasias."
:::

::: pergunta
titulo: Ele tosse, e os estalos somem
texto: Homem que tosse com catarro há anos. Você ouve estalos na base, pede uma tosse e ouve o mesmo ponto.
opcoes:
  - texto: Era catarro no brônquio
    certa: true
    retorno: A tosse tirou o catarro do caminho.
  - texto: Eram vias pequenas se abrindo
    retorno: Essas continuam se abrindo a cada inspiração, com ou sem tosse. Os estalos teriam ficado.
  - texto: Era a pleura inflamada raspando
    retorno: A pleura também range depois da tosse, e fica mais alta quando você aperta o receptor.
explica: |
  **A tosse separa os dois em dois segundos.** Grossos mudam ou somem. Finos ficam.

  Todo achado leva quatro respostas: **onde, em que momento, muda com a tosse, muda com a posição**.
:::

::: examina
titulo: Ache o ponto que não combina
texto: >-
  Homem de 61 anos, fumante, com tosse há dois meses. Ligue o som e ausculte as costas dele,
  comparando os lados.
figura: costas
gesto: auscultar
minimo: 5
pontos:
  - { nome: "Em cima, à esquerda", x: 0.38, y: 0.16, som: murmurio-vesicular, resposta: "Suave. Expiração curta." }
  - { nome: "Em cima, à direita", x: 0.62, y: 0.16, som: murmurio-vesicular, resposta: "Suave. Expiração curta." }
  - { nome: "Entre as escápulas, à esquerda", x: 0.42, y: 0.35, som: murmurio-vesicular, resposta: "Suave. Expiração curta." }
  - { nome: "Entre as escápulas, à direita", x: 0.58, y: 0.35, som: som-broncovesicular, resposta: "As duas fases iguais.", retorno: "É diferente do outro lado, e é normal: ali o brônquio direito passa perto da pele. Procure um som a mais." }
  - { nome: "Abaixo da escápula esquerda", x: 0.33, y: 0.58, som: sibilos, certa: true, resposta: "Um assobio comprido." }
  - { nome: "Abaixo da escápula direita", x: 0.67, y: 0.58, som: murmurio-vesicular, resposta: "Suave. Expiração curta." }
  - { nome: "Base esquerda", x: 0.35, y: 0.78, som: murmurio-vesicular, resposta: "Suave. Expiração curta." }
  - { nome: "Base direita", x: 0.65, y: 0.78, som: murmurio-vesicular, resposta: "Suave. Expiração curta." }
botao: O problema está aqui
perto: Aqui o som é o esperado. Ausculte os pontos que faltam, sempre comparando os lados.
explica: |
  É um **sibilo em um lugar só**: um brônquio está apertado. Pense em **tumor** ou corpo estranho, e peça
  imagem do tórax.

  Sibilos espalhados pelos dois lados contam outra história: asma ou bronquite.
depois:
  - { forma: ponto, x: 0.33, y: 0.58, cor: alerta, rotulo: Sibilo localizado }
  - { forma: ponto, x: 0.58, y: 0.35, cor: ok, rotulo: "Diferente, e normal" }
:::

::: pergunta
titulo: Onde está o aperto?
texto: Paciente rouco, puxando o ar com força. O som vem na **inspiração** e é mais forte no **pescoço**.
som: estridor
tracados: [{ curva: folego-estridor }]
opcoes:
  - texto: Na laringe ou na traqueia
    certa: true
    retorno: Inspiração e pescoço apontam para cima.
  - texto: Nos brônquios, é um sibilo
    retorno: O tom é quase o mesmo. Mas o sibilo vem na expiração e é mais forte sobre o tórax.
  - texto: Nos alvéolos
    retorno: Dali vêm estalos curtos, e não um som contínuo e musical.
explica: >-
  É o **estridor**. A passagem do ar está quase fechada lá em cima. **É urgência:** não saia do lado dele
  e chame ajuda.
depois:
  figura: laringe-estreita
:::

::: pergunta
titulo: Ache o erro do colega
texto: >-
  Ele suspeita de asma e pede: "Sopra com toda a força". No fim da expiração, um chiado discreto. "Achei!"
opcoes:
  - texto: O chiado de um lado só não vale
    retorno: Um lado só também vale, e muito, quando aparece sozinho. O problema aqui é como ele surgiu.
  - texto: "Nenhum: chiado é chiado"
    retorno: O som é igual, por isso engana. Peça o mesmo a um colega saudável e ouça o que acontece.
  - texto: Quase todo mundo chia se soprar com força
    certa: true
    retorno: O sopro forçado aperta brônquios normais.
explica: >-
  O sibilo que informa é o **espontâneo**, na respiração de sempre. O fabricado pela manobra não muda
  probabilidade nenhuma.
:::

::: compara
titulo: Junte a batida, a voz e o som
estados:
  - nome: Pneumonia
    figura: pleura-pneumonia
    texto: |
      Bate **surdo**, vibra **mais**.

      Som brônquico e estertores finos.
  - nome: Derrame
    figura: pleura-derrame
    texto: |
      Bate **surdo**, vibra **menos**.

      Quase nenhum som sobre o líquido. O lado pode ficar saltado.
  - nome: Pneumotórax
    figura: pleura-pneumotorax
    texto: |
      Bate como **tambor**, vibra **menos**.

      Quase nenhum som, de repente e de um lado só.
  - nome: Asma
    figura: bronquio-estreito
    tracados: [{ curva: folego-sibilo }]
    texto: |
      Bate claro ou **aberto demais**. Vibra normal ou menos.

      Expiração longa, com sibilos dos dois lados.
:::

::: pergunta
titulo: Qual é o quadro?
texto: "Base direita: som surdo, nenhuma vibração e quase nenhum murmúrio. As costelas desse lado estão **encolhidas**, e a traqueia foi para a direita."
opcoes:
  - texto: Pneumonia
    retorno: O som surdo combina. Mas o pulmão sólido com brônquio aberto vibraria mais e deixaria passar o som brônquico.
  - texto: Derrame pleural
    retorno: Foi quase. Surdo, sem vibração e sem murmúrio é ele também. Só que líquido empurra, e aqui o lado encolheu.
  - texto: Atelectasia, com um brônquio fechado
    certa: true
    retorno: O pulmão murchou e puxou tudo.
explica: >-
  Derrame e atelectasia soam quase iguais. O desempate é **olhar**: o derrame grande **empurra**, e a
  atelectasia **puxa** a traqueia e as costelas.
:::

::: pergunta
titulo: Volte à moça da asma. Ela melhorou?
texto: Na pele dela, o murmúrio quase não existe, dos dois lados. Restou um chiado fino e distante.
tracados:
  - { curva: folego-sibilo, rotulo: Às 7 horas }
  - { curva: folego-fraco, rotulo: Às 9 horas }
opcoes:
  - texto: "Sim: o chiado foi embora"
    retorno: Foi o que o colega pensou. Mas se fosse melhora, o murmúrio teria voltado, e ela falaria frases inteiras.
  - texto: "Não: o ar quase não passa mais"
    certa: true
    retorno: Para chiar, o ar precisa passar.
  - texto: "Não sei: falta a radiografia"
    retorno: A radiografia pode ajudar depois. O que você já ouviu e viu basta para agir.
explica: >-
  É o **tórax silencioso**. Pouco ar entrando, pouco som saindo, paciente sonolenta: ela está exausta.
  **O volume do chiado não mede a gravidade.**
:::

::: pergunta
titulo: E agora?
opcoes:
  - texto: Anotar "chia menos" e reavaliar em uma hora
    retorno: Foi assim que duas horas se perderam. Em uma hora, ela pode ter parado de respirar.
  - texto: Levar para a sala de emergência e chamar ajuda
    certa: true
    retorno: Agora, e sem sair do lado dela.
  - texto: Pedir que ela sopre com força, para confirmar
    retorno: Ela não tem força para isso, e o resultado não mudaria nada.
explica: |
  Oxigênio, broncodilatador contínuo, corticoide e **material de via aérea ao lado do leito**.

  No próximo plantão, escreva o que importa: como está o murmúrio, como ela fala e como está a consciência.
:::

::: fim
titulo: O silêncio era o sinal mais grave
desfecho: >-
  Quem ouviu só o chiado achou que ela melhorava. Você ouviu o murmúrio, viu a sonolência e chamou ajuda.
  Ela chegou à sala de emergência a tempo.
linhas:
  - "**Primeiro o som da respiração,** depois os sons a mais, por fim a voz."
  - "**Onde, em que momento, com a tosse, com a posição.** Sem isso, um estalo não diz nada."
  - "**Asma que parou de chiar pode estar parando de respirar.**"
:::

::: resumo
linhas:
  - "**Murmúrio:** igual dos dois lados? Fraco, longo ou fora do lugar é achado."
  - "**Sons a mais:** estalos finos no fim, grossos no começo e com a tosse. Sibilo no tórax, estridor no pescoço."
  - "**Junte:** batida, voz e som. Tórax silencioso na asma é emergência."
imagem: ausculta-pulmonar-1
:::

::: gaveta
titulo: Como auscultar
resumo: Na pele, de cima para baixo, em oito passos
passos:
  - Silêncio na sala. Paciente sentado, receptor direto na pele.
  - "Ensine a respirar: um pouco mais fundo, de boca entreaberta, sem fazer barulho."
  - "Comece pelas costas e compare ponto com ponto."
  - "Desça bem abaixo da ponta da escápula: ali estão as bases."
  - "Faça os lados, com os braços erguidos, e depois a frente."
  - Em cada ponto, ouça uma inspiração e uma expiração inteiras.
  - "Achou algo? Peça uma tosse e ouça de novo no mesmo lugar."
  - "Suspeitou de pulmão sólido ou de líquido? Ouça a voz."
imagem: fig-23-1
blocos:
  - "conceito:Três coisas se escutam no pulmão"
  - "perola:1"
  - "manobra:Ausculta pulmonar"
  - "ilustracao:fig-23-1"
  - "checklist:Ausculta pulmonar em 10 passos"
:::

::: gaveta
titulo: Sons normais
resumo: Cada som tem o seu lugar
pontos:
  - "**Traqueal:** pescoço. Expiração mais longa, com pausa."
  - "**Brônquico:** junto ao esterno."
  - "**Broncovesicular:** alto do esterno e entre as escápulas, à direita. As duas fases são iguais."
  - "**Murmúrio vesicular:** quase todo o tórax. Expiração curta e fraca."
sons:
  - { arquivo: som-traqueal, nome: Som traqueal }
  - { arquivo: som-bronquico, nome: Som brônquico }
  - { arquivo: som-broncovesicular, nome: Som broncovesicular }
  - { arquivo: murmurio-vesicular, nome: Murmúrio vesicular }
blocos:
  - "ilustracao:ausculta-pulmonar-1"
  - "tabela:Sons respiratórios normais"
  - "som:som-traqueal"
  - "som:som-bronquico"
  - "som:som-broncovesicular"
  - "som:murmurio-vesicular"
:::

::: gaveta
titulo: Murmúrio alterado
resumo: Fraco, longo ou fora do lugar
pontos:
  - "**Fraco ou ausente de um lado:** líquido, ar, pleura espessada, brônquio fechado."
  - "**Fraco dos dois lados:** enfisema, asma grave, respiração rasa por dor."
  - "**Expiração longa:** o ar não consegue sair. Asma, bronquite, doença obstrutiva."
  - "**Som brônquico embaixo, nas costas:** sempre anormal. É pulmão sólido encostado na parede."
blocos:
  - "conceito:Murmúrio vesicular: intensidade e a expiração prolongada"
  - "entendimento:Som brônquico fora do lugar"
  - "sinal:Sopro tubário (som brônquico fora do lugar)"
:::

::: gaveta
titulo: Estertores finos e grossos
resumo: O momento e a tosse decidem
pontos:
  - "**Finos:** do meio para o fim da inspiração. A tosse não muda. Pneumonia, congestão, fibrose."
  - "**Grossos:** começo da inspiração e expiração. Mudam ou somem com a tosse. Bronquite crônica, bronquiectasias."
sons:
  - { arquivo: estertores-finos, nome: Estertores finos }
  - { arquivo: estertores-grossos, nome: Estertores grossos }
blocos:
  - "tabela:Estertores finos e grossos"
  - "sinal:Estertores finos (crepitantes)"
  - "sinal:Estertores grossos (bolhosos)"
  - "som:estertores-finos"
  - "som:estertores-grossos"
  - "pense:1"
:::

::: gaveta
titulo: Sibilo, ronco e estridor
resumo: Ar passando por um lugar apertado
pontos:
  - "**Sibilo:** agudo, na expiração, mais forte no tórax. Espalhado é asma. Em um lugar só, tumor ou corpo estranho."
  - "**Ronco:** grave, também na expiração. Catarro ou brônquio inchado."
  - "**Estridor:** na inspiração, mais forte no pescoço. **É urgência.**"
sons:
  - { arquivo: sibilos, nome: Sibilos }
  - { arquivo: roncos, nome: Roncos }
  - { arquivo: estridor, nome: Estridor }
imagem: fig-23-3
blocos:
  - "conceito:Contínuos: roncos, sibilos e estridor"
  - "sinal:Sibilos"
  - "sinal:Estridor"
  - "ilustracao:fig-23-3"
  - "som:roncos"
  - "som:estridor"
  - "som:sibilos"
:::

::: gaveta
titulo: Atrito pleural
resumo: Couro rangendo dentro do peito
pontos:
  - "**Som:** grave, irregular, mais forte na inspiração."
  - "**Aperte o receptor:** o atrito fica mais alto. Os estertores, não."
  - "**A tosse não o tira.** Se ele sumir com o passar dos dias, pode ser líquido chegando."
sons:
  - { arquivo: atrito-pleural, nome: Atrito pleural }
imagem: fig-23-2
blocos:
  - "sinal:Atrito pleural"
  - "ilustracao:fig-23-2"
  - "som:atrito-pleural"
:::

::: gaveta
titulo: A voz no estetoscópio
resumo: Broncofonia, pectorilóquia e egofonia
pontos:
  - "**Normal:** a voz chega abafada, sem dar para entender."
  - "**Broncofonia:** mais forte, ainda sem entender."
  - "**Pectorilóquia:** dá para entender as palavras. Na mais intensa, até o cochicho."
  - "**Egofonia:** o \"i\" comprido vira um \"a\" anasalado, em uma área pequena."
  - "**Apagada:** líquido, ar ou brônquio fechado."
blocos:
  - "conceito:Broncofonia, pectorilóquia e egofonia"
  - "sinal:Egofonia"
:::

::: gaveta
titulo: Junte tudo
resumo: Pneumonia, derrame, pneumotórax, atelectasia, enfisema, asma
pontos:
  - "**Pneumonia:** surdo, frêmito forte, som brônquico e estertores."
  - "**Derrame:** maciço, frêmito e murmúrio ausentes. Empurra."
  - "**Atelectasia:** surdo, frêmito e murmúrio ausentes. Puxa: lado encolhido."
  - "**Pneumotórax:** timpânico, frêmito e murmúrio ausentes. De repente, um lado."
  - "**Enfisema:** hipersonoro, frêmito e murmúrio fracos nos dois lados."
  - "**Asma:** expiração longa e sibilos espalhados."
blocos:
  - "conceito:Como ler a tabela integradora"
  - "tabela:Síndromes pleuropulmonares: inspeção, palpação, percussão e ausculta"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos que a orelha comete
passos:
  - Auscultar por cima da roupa.
  - Parar na ponta da escápula.
  - Pedir para soprar com força e comemorar o sibilo.
  - Tranquilizar-se com o tórax silencioso na asma.
  - Não pedir uma tosse.
  - Ouvir a voz em todo o tórax, onde a mão já respondeu.
blocos:
  - "conceito:Seis erros que enganam a orelha"
  - "perola:2"
  - "relampago:1"
:::

::: gaveta
titulo: Por que o pulmão é um filtro
resumo: Uma ideia só explica frêmito, voz e som brônquico
nivel: completo
blocos:
  - "entendimento:Por que o pulmão é um filtro e o que isso explica"
:::

::: gaveta
titulo: Quanto vale cada achado
resumo: Os números da ausculta
nivel: completo
pontos:
  - "**Murmúrio normal:** reduz muito a probabilidade de derrame (RV 0,1)."
  - "**Murmúrio fraco de um lado:** aumenta a de derrame (RV 5,2)."
  - "**Som brônquico, com tosse e febre:** aumenta um pouco a de pneumonia (RV 3,3). Egofonia também (RV 4,1)."
  - "**Estertores só no começo da inspiração:** aumentam muito a de doença obstrutiva (RV 14,6)."
blocos:
  - "conceito:O que a ausculta prediz"
  - "conceito:A cronologia dos estertores diz mais que a presença deles"
  - "conceito:A intensidade do sibilo não mede a gravidade"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as três frases finais
nivel: completo
blocos:
  - "cena:1"
  - "conceito:Onde este tópico encontra os outros"
  - "resumo:1"
:::
