---
topico: aparelho-respiratorio/exame-do-torax/palpacao-do-torax
revisao: pendente
minutos: 8
caso:
  titulo: "\"É muscular\""
  texto: >-
    Rapaz de 24 anos, alto e magro. Há duas horas, subindo uma escada, sentiu uma dor forte do lado
    direito do peito. Alguém já receitou um anti-inflamatório.
  figura: maos-juntas
---

::: pergunta
titulo: Você aperta, e dói. É muscular?
texto: Ele mostra o lugar. Quando você aperta ali, a dor piora na hora.
opcoes:
  - texto: "Sim: dor que aparece ao apertar vem da parede"
    retorno: É a conclusão mais comum, e a mais arriscada. Pleura inflamada e pulmão doente também doem ao aperto.
  - texto: "Ainda não sei: apertar e doer não afasta o pulmão"
    certa: true
    retorno: A dor ao apertar não encerra o exame.
  - texto: "Sim, se o eletrocardiograma vier normal"
    retorno: O eletrocardiograma fala do coração. Aqui falta examinar o pulmão.
explica: |
  Em dor aguda sem trauma, doer ao aperto diminui a probabilidade de **infarto** (RV 0,3).

  Só isso. Em pneumonia e embolia pulmonar, esse achado **não ajuda**. Continue com as mãos.
:::

::: examina
titulo: Passe os dedos na pele dele
texto: Toque nos pontos e leia o que os seus dedos sentem. Um deles muda o rumo da consulta.
figura: torax-frente
gesto: apertar
minimo: 3
pontos:
  - { nome: "Acima da clavícula direita", x: 0.36, y: 0.075, certa: true, resposta: "A pele estala, como se tivesse bolhas de ar embaixo." }
  - { nome: "Acima da clavícula esquerda", x: 0.64, y: 0.075, resposta: "Pele macia. Nada estala." }
  - { nome: "Onde ele sente a dor", x: 0.3, y: 0.42, resposta: "Dói quando você aperta. A pele é normal.", retorno: "A dor ele já tinha contado. Procure o que só os seus dedos podem achar." }
  - { nome: "O mesmo ponto, à esquerda", x: 0.7, y: 0.42, resposta: "Não dói. A pele é normal." }
botao: É este achado
perto: Aqui a pele é normal. Compare os dois lados acima das clavículas, onde a pele é mais frouxa.
explica: >-
  Os estalos são **ar debaixo da pele**, o enfisema subcutâneo. Esse ar escapou de algum lugar.
  Com dor e falta de ar, pense em **pneumotórax até prova em contrário**.
depois:
  - { forma: ponto, x: 0.36, y: 0.075, cor: alerta, rotulo: Estalos debaixo da pele }
:::

::: compara
titulo: Agora, os dois polegares
texto: Abrace a base do tórax por trás. Os dedos ficam grudados na pele, para a parede levar a mão.
estados:
  - nome: Ar solto
    figura: maos-juntas
    texto: "Polegares **juntos** na linha do meio, na altura da 9ª ou 10ª vértebra torácica."
  - nome: Inspiração
    figura: maos-abertas
    texto: "Peça ar fundo. No normal, os dois polegares se afastam **por igual**. Você não mede centímetros: compara os lados."
:::

::: toque
titulo: O rapaz puxou o ar. Qual polegar ficou parado?
texto: Você vê as costas dele. Toque no polegar que não andou.
figura: maos-desiguais
marcas:
  - { forma: linha, x1: 0.4925, y1: 0.12, x2: 0.4925, y2: 0.58, rotulo: Linha do meio }
alvo: { x0: 0.475, y0: 0.53, x1: 0.68, y1: 0.8 }
zonas:
  - { x0: 0.25, y0: 0.53, x1: 0.474, y1: 0.8, texto: "Este se afastou da linha do meio, como deveria. Procure o que continuou encostado nela." }
perto: Olhe só para os polegares. Um se afastou da linha do meio, e o outro não.
explica: >-
  O polegar **direito** não saiu do lugar. A assimetria pertence sempre ao lado que se move menos:
  **o lado parado é o doente.**
depois:
  - { forma: ponto, x: 0.52, y: 0.6, cor: alerta, rotulo: Ficou parado }
  - { forma: ponto, x: 0.42, y: 0.6, cor: ok, rotulo: Andou }
:::

::: pergunta
titulo: Polegares iguais afastam pneumonia?
texto: Outra paciente, com febre e tosse há quatro dias. Os dois polegares andaram por igual.
opcoes:
  - texto: "Sim: a pneumonia sempre segura um lado"
    retorno: Parece lógico, e engana. A maioria das pneumonias deixa os dois lados se moverem por igual.
  - texto: "Não: quase toda pneumonia passa sem esse sinal"
    certa: true
    retorno: O sinal igual não afasta nada aqui.
  - texto: "Sim, se ela respirou bem fundo"
    retorno: Respirar fundo mostra diferenças menores, e você deve pedir. Mesmo assim, o sinal falta em quase todas.
explica: |
  Só 5 em cada 100 pneumonias mostram essa diferença. Mas quando ela aparece em quem tem tosse e febre,
  aumenta **muito** a probabilidade de pneumonia (RV 44,1).

  É um sinal **raro e forte**: vale quando está presente.
:::

::: pergunta
titulo: Uma base que se move pouco é sempre pulmão?
texto: Homem com o fígado muito aumentado. A base direita quase não se expande.
opcoes:
  - texto: "Sim: é derrame até prova em contrário"
    retorno: Derrame é uma boa hipótese, e você vai procurá-lo. Mas repare no órgão que mora logo abaixo.
  - texto: "Não: o fígado grande também segura essa base"
    certa: true
    retorno: O que está embaixo também atrapalha.
  - texto: "É normal: a base direita se move menos"
    retorno: No normal, as duas bases se movem por igual. Um pouco mais forte à direita é a vibração da voz, e não o movimento.
explica: >-
  Fígado grande, baço grande e ascite **seguram a base por baixo**. Quem desempata é a voz: ponha a mão
  e peça "trinta e três".
:::

::: pergunta
titulo: Ele diz "trinta e três". O que a sua mão sente?
texto: >-
  A voz desce da laringe, passa pelos brônquios e pelo pulmão e chega à pele. Neste desenho há
  **líquido** entre o pulmão e a parede.
figura: pleura-derrame
opcoes:
  - texto: "Vibra mais: líquido conduz bem"
    retorno: A água conduz bem outros sons. Mas aqui ela afasta o pulmão da parede, e a vibração grave da voz se perde.
  - texto: "Vibra menos: há uma barreira no caminho"
    certa: true
    retorno: O que fica no meio do caminho apaga a voz.
  - texto: "Vibra igual: a voz passa pelos brônquios"
    retorno: Ela passa, sim. Só que os brônquios não chegam à pele. Falta o último trecho do caminho.
explica: >-
  Essa vibração se chama **frêmito toracovocal**. Pergunte sempre: **o que há entre o pulmão e a parede?**
:::

::: compara
titulo: A mesma voz, quatro caminhos
estados:
  - nome: Normal
    figura: pleura-normal
    texto: "O pulmão com ar encosta na parede. A mão sente uma vibração **leve**, igual dos dois lados."
  - nome: Pneumonia
    figura: pleura-pneumonia
    texto: "O pulmão ficou sólido, com o brônquio aberto. A voz corre melhor: vibra **mais**."
  - nome: Derrame
    figura: pleura-derrame
    texto: "Há líquido no meio. A mão sente **menos**, ou nada."
  - nome: Pneumotórax
    figura: pleura-pneumotorax
    texto: "Há ar no meio, e o pulmão murchou. A mão sente **menos**, ou nada."
:::

::: examina
titulo: Febre e tosse. Onde está a doença?
texto: >-
  É a paciente da febre. Ponha a mão em cada ponto enquanto ela diz "trinta e três".
  A barra mostra a força da vibração.
figura: costas
gesto: sentir
minimo: 4
pontos:
  - { nome: "Em cima, à esquerda", x: 0.38, y: 0.17, forca: 0.42, resposta: Vibração leve. }
  - { nome: "Em cima, à direita", x: 0.62, y: 0.17, forca: 0.56, resposta: "Um pouco mais forte que à esquerda.", retorno: "Em cima, à direita, quase todo mundo vibra um pouco mais: o brônquio direito é mais curto. Procure uma diferença grande." }
  - { nome: "Meio, à esquerda", x: 0.4, y: 0.42, forca: 0.45, resposta: Vibração leve. }
  - { nome: "Meio, à direita", x: 0.6, y: 0.42, forca: 0.5, resposta: Vibração leve. }
  - { nome: "Base esquerda", x: 0.34, y: 0.72, forca: 1, certa: true, resposta: "Bem forte. A voz parece bater na sua mão." }
  - { nome: "Base direita", x: 0.66, y: 0.72, forca: 0.48, resposta: Vibração leve. }
botao: A doença está aqui
perto: Aqui a vibração é parecida com a do outro lado. Desça e compare as duas bases.
explica: >-
  A base **esquerda** vibra muito mais. Ali o pulmão ficou sólido, com o brônquio aberto: é o quadro
  da **pneumonia**. A sua ausculta já tem endereço.
depois:
  - { forma: ponto, x: 0.34, y: 0.72, cor: alerta, rotulo: Vibra mais }
:::

::: pergunta
titulo: Ache o erro do colega
texto: >-
  Para ganhar tempo, ele põe uma mão de cada lado e pede "trinta e três" uma vez só.
  "Igual dos dois lados", conclui.
opcoes:
  - texto: Faltou pedir uma voz mais alta
    retorno: Voz fraca apaga a vibração nos dois lados, e vale pedir mais força. Mas há um erro maior nas mãos dele.
  - texto: "Nenhum: comparar ao mesmo tempo é mais justo"
    retorno: Parece justo. Só que as duas palmas não sentem igual, e a diferença pode ser dele, e não do paciente.
  - texto: Faltou usar a mesma mão dos dois lados
    certa: true
    retorno: Uma palma sente mais do que a outra.
explica: >-
  Use **sempre a mesma mão**, um lado depois do outro, na mesma altura. Desça do ápice para as bases,
  um degrau de cada vez.
:::

::: pergunta
titulo: Volte ao rapaz da escada
texto: >-
  Estalos acima da clavícula direita. Polegar direito parado. Se há ar entre o pulmão e a parede,
  o que você espera do "trinta e três" à direita?
opcoes:
  - texto: Vibração ausente
    certa: true
    retorno: O ar no meio do caminho apaga a voz.
  - texto: Vibração mais forte
    retorno: Mais forte é o pulmão sólido, da pneumonia. Aqui o pulmão murchou e se afastou da parede.
  - texto: Vibração igual dos dois lados
    retorno: Seria assim se o pulmão ainda encostasse na parede. Lembre do que estalou debaixo da pele.
explica: >-
  Foi o que você sentiu. Agora são **três achados do mesmo lado**: estalos, polegar parado e voz apagada.
  Os três contam a mesma história: **pneumotórax**.
depois:
  figura: pleura-pneumotorax
:::

::: pergunta
titulo: O que vem primeiro?
opcoes:
  - texto: Trocar o anti-inflamatório por um relaxante muscular
    retorno: A ideia de músculo já veio pronta, e a dor ao aperto a reforça. Mas músculo não põe ar debaixo da pele.
  - texto: Mandar à radiografia e esperar o laudo na sala
    retorno: A radiografia é necessária, e logo. Só que o ar pode continuar vazando. Ele não vai sozinho.
  - texto: Ver pulso, pressão e jugulares agora
    certa: true
    retorno: Primeiro, saber se ele corre perigo já.
explica: |
  Depois, oxigênio e radiografia, com alguém ao lado dele.

  **Pressão caindo com jugulares cheias é pneumotórax hipertensivo.** Nesse caso, descomprima sem esperar a radiografia.
:::

::: fim
titulo: As mãos mudaram o diagnóstico
desfecho: >-
  A dor ao aperto quase encerrou a consulta. Os estalos, o polegar parado e a voz apagada mostraram o
  pneumotórax. Ele foi para a radiografia com oxigênio e alguém ao lado.
linhas:
  - "**Dor ao apertar não afasta doença do pulmão.** Continue examinando."
  - "**O lado que se move menos ou vibra menos é o doente.** Compare sempre os mesmos pontos."
  - "**Frêmito forte:** pulmão sólido. **Frêmito apagado:** líquido, ar ou brônquio fechado."
:::

::: resumo
linhas:
  - "**Parede:** dor, massas e estalos. Estalou debaixo da pele, pense em pneumotórax."
  - "**Movimento:** polegares juntos na 9ª ou 10ª vértebra torácica. O que fica parado é o lado doente."
  - "**Voz:** mesma mão, mesmo ponto, \"trinta e três\". Mais forte é pulmão sólido. Mais fraca é barreira."
imagem: palpacao-do-torax-1
:::

::: gaveta
titulo: Como examinar
resumo: Parede, movimento e voz, em oito passos
passos:
  - Paciente sentado, tórax descoberto. Aqueça as mãos e avise antes de tocar.
  - Passe a polpa dos dedos na parede. Deixe o lugar da dor por último.
  - "Com o dorso das mãos, compare a temperatura dos dois lados."
  - Palpe os linfonodos do pescoço, das clavículas e das axilas.
  - "Ápices: mãos nos ombros, polegares quase juntos na altura da vértebra proeminente. Peça ar fundo."
  - "Bases: polegares juntos na 9ª ou 10ª vértebra torácica, dedos grudados na pele. Peça ar fundo."
  - "Voz: mão espalmada, \"trinta e três\". Sempre a mesma mão, comparando ponto com ponto."
  - "Anote a região e a comparação: \"frêmito menor na base direita\"."
blocos:
  - "conceito:Três perguntas para as mãos"
  - "perola:1"
  - "ilustracao:palpacao-do-torax-1"
  - "manobra:Palpação do tórax: parede, expansibilidade e frêmito"
  - "checklist:Palpação do tórax em 10 passos"
:::

::: gaveta
titulo: Expansibilidade
resumo: O lado que se move menos é o doente
pontos:
  - "**Compare, não meça.** Vale a diferença entre os dois polegares."
  - "**Um lado, em cima:** infecção ou cicatriz do ápice."
  - "**Um lado, embaixo:** derrame, fígado ou baço grande."
  - "**Um lado inteiro:** pneumotórax, derrame grande, atelectasia, dor, trauma."
  - "**Os dois lados:** enfisema, idade avançada, esclerodermia. Só nas bases: gravidez, ascite, obesidade grave."
imagem: fig-21-1
blocos:
  - "conceito:O que a manobra mede"
  - "ilustracao:fig-21-1"
  - "tabela:Redução da expansibilidade, onde e o que sugere"
:::

::: gaveta
titulo: Frêmito toracovocal
resumo: O caminho da voz até a sua mão
pontos:
  - "**Mais forte:** pulmão sólido com brônquio aberto. É a pneumonia."
  - "**Mais fraco ou ausente:** derrame, pneumotórax, pleura espessada, brônquio fechado."
  - "**Normal ser um pouco mais forte à direita,** sobretudo em cima: o brônquio direito é mais curto."
  - "**Fraco nos dois lados:** voz aguda ou fraca, parede espessa. Sozinho, não é doença."
imagem: fig-21-3
blocos:
  - "conceito:A técnica e o que a altera fisiologicamente"
  - "ilustracao:fig-21-2"
  - "sinal:Frêmito toracovocal alterado"
  - "ilustracao:fig-21-3"
  - "entendimento:Por que a pleura apaga o frêmito e a consolidação o reforça"
  - "pense:1"
:::

::: gaveta
titulo: Estalos debaixo da pele
resumo: Enfisema subcutâneo, ar onde não devia
pontos:
  - "**Procure** acima das clavículas e entre as costelas."
  - "**Pneumotórax até prova em contrário,** sobretudo com dor ou falta de ar."
  - "**Não confunda com inchaço:** o inchaço afunda e deixa marca. O ar estala."
blocos:
  - "sinal:Enfisema subcutâneo"
:::

::: gaveta
titulo: Dor ao apertar
resumo: O que ela afasta, e o que não afasta
pontos:
  - "**Dor aguda sem trauma:** diminui a probabilidade de infarto (RV 0,3)."
  - "**Pneumonia, embolia e doença coronariana crônica:** não ajuda."
  - "**Reproduzir a dor não encerra a investigação.**"
blocos:
  - "conceito:Dor provocada: o que ela significa e o que não significa"
:::

::: gaveta
titulo: Temperatura, inchaço e linfonodos
resumo: O que mais a mão colhe na parede
pontos:
  - "**Um lado mais quente:** pode haver pleura ou pulmão inflamado embaixo."
  - "**Inchaço acima das clavículas:** pense em veia cava superior obstruída."
  - "**Linfonodo duro, isolado e recente** acima da clavícula ou na axila: suspeite de câncer."
blocos:
  - "conceito:O que mais a mão colhe na parede"
:::

::: gaveta
titulo: Erros comuns
resumo: Cinco jeitos de inventar ou perder um achado
passos:
  - Trocar de mão no meio do exame.
  - Chamar de reduzido um frêmito que é fraco nos dois lados.
  - Estranhar o frêmito um pouco mais forte à direita.
  - Pousar a mão em vez de grudar os dedos na pele.
  - Parar o exame porque a dor apareceu ao apertar.
blocos:
  - "conceito:Cinco erros que falseiam a palpação"
  - "perola:2"
  - "relampago:1"
:::

::: gaveta
titulo: Frêmitos que não vêm da voz
resumo: Catarro e pleura áspera sob a mão
nivel: completo
pontos:
  - "**Frêmito brônquico:** catarro vibrando. Muda com a tosse."
  - "**Frêmito pleural:** as duas folhas da pleura raspando. Some quando o líquido chega."
blocos:
  - "conceito:Frêmito brônquico e frêmito pleural"
:::

::: gaveta
titulo: Quanto vale cada sinal
resumo: Os números da expansão e do frêmito
nivel: completo
pontos:
  - "**Um lado parado, com tosse e febre:** aumenta muito a probabilidade de pneumonia (RV 44,1), mas só aparece em 5% delas."
  - "**Um lado parado, em internados com queixa respiratória:** aumenta bastante a de derrame (RV 8,1). Movimento igual a reduz (RV 0,3)."
  - "**Frêmito menor de um lado:** aumenta a probabilidade de derrame (RV 5,7). Igual, reduz bastante (RV 0,2)."
blocos:
  - "conceito:O que a expansibilidade assimétrica prediz"
  - "conceito:O que o frêmito diminuído prediz"
  - "tabela:Frêmito toracovocal por mecanismo"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as três frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
