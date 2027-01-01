---
topico: cabeca-e-pescoco/exame-de-cabeca-e-pescoco/tireoide-e-pescoco
revisao: pendente
minutos: 9
caso:
  titulo: Apareceu um caroço
  texto: >-
    Marta, 42 anos, sentiu um caroço no pescoço ao passar um creme, há dois meses. Não dói. Ela quer saber uma
    coisa só: “é ruim?”.
  figura: pescoco-curvo
---

::: toque
titulo: Primeiro, os olhos
texto: >-
  Olhe o pescoço dela **de perfil**. Da garganta até o osso do peito, a linha deveria descer reta. Toque onde
  ela sai do caminho.
figura: pescoco-curvo
alvo: { x0: 0.36, y0: 0.52, x1: 0.64, y1: 0.72 }
zonas:
  - { x0: 0.5, y0: 0.08, x1: 1, y1: 0.32, texto: "Este é o queixo, e ele é assim mesmo. Desça pela frente do pescoço." }
  - { x0: 0.3, y0: 0.76, x1: 0.75, y1: 1, texto: "Aqui já começa o peito. Suba um pouco." }
perto: Siga a linha da frente do pescoço, de cima para baixo.
explica: >-
  Ali a linha **faz barriga**. Quando a tireoide cresce, ela empurra a pele para a frente, e o perfil mostra o
  que de frente passa despercebido.
depois:
  - { forma: linha, x1: 0.9, y1: 0.62, x2: 0.56, y2: 0.62, cor: alerta, rotulo: A linha faz barriga }
:::

::: pergunta
titulo: De quem é esse caroço?
texto: Pode ser tireoide, linfonodo, cisto ou vaso. O que você pede agora?
figura: pescoco-curvo
opcoes:
  - texto: Que ela deite, para você apalpar
    retorno: A palpação é com ela sentada. E antes da mão ainda há uma prova para os olhos.
  - texto: Um gole de água
    certa: true
    retorno: Veja o que ele faz quando ela engole.
  - texto: Um ultrassom, e espera o laudo
    retorno: Ele ajuda depois. Antes, dá para saber aqui mesmo de onde o caroço vem.
depois:
  figura: pescoco-curvo
  filme: { quadros: [gole-fora-1, gole-fora-2, gole-fora-3, gole-fora-3, gole-fora-3, gole-fora-3, gole-fora-2, gole-fora-1], ms: 130, pausa: 1100 }
explica: >-
  Ele **sobe, para um instante e desce** junto com a garganta. O que sobe com o gole é tireoide, ou está preso
  a ela. O que fica parado é outra coisa.
:::

::: pergunta
titulo: Por que ele sobe?
texto: Agora por dentro, no mesmo gole.
figura: gole-dentro-0
filme: { quadros: [gole-dentro-1, gole-dentro-2, gole-dentro-3, gole-dentro-3, gole-dentro-3, gole-dentro-3, gole-dentro-2, gole-dentro-1], ms: 130, pausa: 1100 }
opcoes:
  - texto: A água que passa empurra o caroço
    retorno: A água passa por trás da traqueia, sem encostar nele. Veja o que sobe junto.
  - texto: Os músculos do pescoço apertam a pele
    retorno: A pele fica no lugar. Quem anda são a laringe e a glândula.
  - texto: A tireoide está amarrada à laringe
    certa: true
    retorno: A laringe sobe para engolir, e leva a glândula.
explica: >-
  Ligamentos prendem a tireoide à laringe e à traqueia. Por isso as duas andam **juntas**. O caroço dela anda
  com a glândula: é um **nódulo da tireoide**.
:::

::: toque
titulo: Onde seus dedos procuram?
texto: >-
  Na vida real, o pescoço vem fechado. O **1** é o pomo de Adão, e o **2** é o osso do peito. Toque onde fica o
  meio da tireoide.
figura: pescoco-fechado
marcas:
  - { forma: letra, x: 0.5, y: 0.41, texto: "1", cor: azul, rotulo: Pomo de Adão }
  - { forma: letra, x: 0.5, y: 0.8, texto: "2", cor: azul, rotulo: Osso do peito }
figuraDepois: pescoco-tireoide
alvo: { x0: 0.35, y0: 0.5, x1: 0.65, y1: 0.7 }
zonas:
  - { x0: 0.25, y0: 0.2, x1: 0.75, y1: 0.49, texto: "Aí está a laringe. Muita gente procura a tireoide alto demais. Desça." }
  - { x0: 0.2, y0: 0.72, x1: 0.8, y1: 0.95, texto: "Aí já é o osso do peito. Suba um pouco." }
  - { x0: 0.1, y0: 0.4, x1: 0.34, y1: 0.71, texto: "Dos lados passam os músculos e os vasos. O meio dela fica na linha do meio." }
  - { x0: 0.66, y0: 0.4, x1: 0.9, y1: 0.71, texto: "Dos lados passam os músculos e os vasos. O meio dela fica na linha do meio." }
perto: Procure entre os dois números, na linha do meio.
explica: >-
  Desça do pomo de Adão até um anel duro, a **cricoide**. Logo abaixo dela está o **istmo**, a ponte entre os
  dois lados da tireoide.
depois:
  - { forma: linha, x1: 0.88, y1: 0.5, x2: 0.56, y2: 0.5, cor: azul }
  - { forma: linha, x1: 0.88, y1: 0.6, x2: 0.52, y2: 0.585, cor: ok }
  - { forma: letra, x: 0.92, y: 0.5, texto: C, cor: azul, rotulo: Cricoide }
  - { forma: letra, x: 0.92, y: 0.6, texto: I, cor: ok, rotulo: Istmo }
:::

::: ordena
titulo: Agora, as mãos
texto: A palpação por trás, passo a passo.
figura: palpar-tireoide
itens:
  - { texto: "Avise, e fique de pé atrás dela" }
  - { texto: Peça que ela baixe um pouco o queixo, cedo: "Primeiro o seu lugar. Mãos no pescoço sem aviso assustam." }
  - { texto: Ache a cricoide e o istmo, cedo: "Com o queixo alto, os músculos ficam duros e escondem tudo." }
  - { texto: Empurre a traqueia e procure o lobo, cedo: "Sem achar o istmo, você não sabe onde o lobo começa." }
  - { texto: Peça outro gole de água, cedo: "O gole serve para sentir a glândula passar. Ponha os dedos nela antes." }
explica: >-
  Uma mão empurra a traqueia, e a outra procura o lobo desse lado. A tireoide normal quase nunca se acha, e isso
  é **bom sinal**. A da Marta tem um nódulo de 3 cm.
:::

::: pergunta
titulo: Ela trabalha demais?
texto: A tireoide da Marta está grande. O que isso diz sobre a função?
opcoes:
  - texto: Nada, só pelo pescoço não dá para saber
    certa: true
    retorno: Tamanho e função são perguntas diferentes.
  - texto: Trabalha demais, porque cresceu
    retorno: Parece lógico, mas a glândula também cresce quando falta iodo e ela não dá conta.
  - texto: Trabalha normalmente, porque não dói
    retorno: Dor fala de inflamação ou sangramento. Ela não mede a função.
explica: >-
  Cerca de **8 em cada 10** pessoas com bócio têm a função normal. A mão mede o **tamanho**. Quem conta a
  **função** é o resto do corpo.
:::

::: pergunta
titulo: Quem tem o pulso a 120?
texto: Duas pessoas com bócio do mesmo tamanho. Olhe o rosto.
opcoes:
  - texto: A do rosto inchado
    figura: rosto-mixedema
    retorno: Aqui a glândula faz **de menos**. Pulso lento, pele fria e seca, voz lenta e rouca.
  - texto: A do olhar assustado
    figura: rosto-basedow
    certa: true
    retorno: Aqui a glândula faz **demais**.
explica: >-
  **Demais:** pulso rápido, tremor fino, pele quente e úmida, branco acima da íris. Marta não tem nada disso: pulso
  76, mãos firmes, pele normal. Falta só o exame de sangue para confirmar.
:::

::: pergunta
titulo: E se subir com a língua?
texto: >-
  Menino de 7 anos, com um caroço redondo no meio do pescoço. Ele sobe com o gole, e sobe **também quando o
  menino põe a língua para fora**. O que é?
opcoes:
  - texto: Um linfonodo inflamado
    retorno: Linfonodo não é preso à língua nem à laringe. Ele fica parado nas duas provas.
  - texto: Um cisto do caminho da tireoide
    certa: true
    retorno: É o **cisto tireoglosso**.
  - texto: Um nódulo, como o da Marta
    retorno: O nódulo da tireoide sobe com o gole. Com a língua para fora, ele fica no lugar.
explica: >-
  Antes do nascimento, a tireoide desce da língua até o pescoço. O cisto é um resto desse caminho. Às vezes, ali
  está **toda a tireoide** da criança: ninguém retira sem conferir antes.
:::

::: examina
titulo: Qual caroço preocupa mais?
texto: "Três pessoas, um caroço em cada uma. O desenho junta os três. Sinta todos: qual você investiga primeiro?"
figura: pescoco-fechado
gesto: sentir
minimo: 3
botao: É este
pontos:
  - nome: Embaixo da mandíbula
    x: 0.34
    y: 0.16
    resposta: "Mole e solto. Dói, e a garganta dói junto, desde ontem."
    retorno: Dor e infecção por perto apontam inflamação. Ele deve sumir em poucas semanas.
  - nome: Do lado do pescoço
    x: 0.66
    y: 0.38
    resposta: "Mole, escorrega sob a pele. Está igual há dez anos."
    retorno: Mole, solto e parado há anos. Combina com um lipoma, que é gordura.
  - nome: Acima da clavícula
    x: 0.69
    y: 0.68
    resposta: "Duro, e não sai do lugar. Não dói. Há um mês era menor."
    certa: true
perto: Este pode esperar. Compare os três.
explica: >-
  Aqui o silêncio pesa mais que a dor: **indolor, preso e crescendo**. Caroço **acima da clavícula** é suspeito sempre,
  porque pode vir do tórax, da mama ou do abdome. E qualquer um que passe de **4 semanas** merece uma resposta.
depois:
  - { forma: letra, x: 0.69, y: 0.68, texto: "!", cor: alerta, rotulo: Sempre suspeito }
:::

::: pergunta
titulo: “É de tanto gritar”
texto: >-
  Feirante de 60 anos, **rouco há dois meses**. Ele diz que é do trabalho e pede um remédio para a voz. O que
  você examina?
opcoes:
  - texto: O pescoço, à procura da tireoide
    certa: true
    retorno: O nervo da voz passa colado nela.
  - texto: Só a garganta, e receita repouso da voz
    retorno: Rouquidão do grito melhora em dias. Esta já dura dois meses.
  - texto: Os pulmões, porque a voz sai com o ar
    retorno: O ar empurra, mas quem faz a voz são as cordas vocais. Siga o nervo que manda nelas.
explica: >-
  Um tumor da tireoide pode apertar esse nervo, e uma corda vocal **para**. Nódulo com rouquidão, com linfonodo ou
  preso ao que está em volta: pense em câncer. E alguém precisa **olhar as cordas vocais** dele.
:::

::: pergunta
titulo: “É ruim?”
texto: Marta espera a resposta. O nódulo dela se move, e a voz está normal. O que responde à pergunta?
opcoes:
  - texto: A dureza do nódulo nos seus dedos
    retorno: Parece um bom guia, mas os estudos não confirmam. Dureza sozinha não separa um do outro.
  - texto: Retirar o nódulo e mandar analisar
    retorno: Quase todos são benignos. Você operaria muita gente sem precisar. Há um caminho menor.
  - texto: A punção com agulha fina
    certa: true
    retorno: É ela que responde, e não a sua mão.
explica: >-
  Antes dela vêm o **TSH e o ultrassom**: eles dizem se este nódulo precisa da agulha. Mais de **95 em cada 100** são
  benignos. Mas **menos de 1 em cada 3** cânceres mostra algum sinal ao exame. Mão tranquila não libera ninguém.
:::

::: pergunta
titulo: A rolha no gargalo
texto: >-
  Homem de 66 anos, bócio antigo, com falta de ar ao se deitar. Você pede que ele **erga os braços** até encostar
  na cabeça, por 1 a 2 minutos. O que você teme ver?
figura: bracos-abaixados
opcoes:
  - texto: As mãos pálidas e sem pulso
    retorno: Isso seria falta de sangue nos braços. O aperto do bócio pega as veias do pescoço.
  - texto: O rosto roxo e as veias saltadas
    certa: true
    retorno: O sangue do rosto não consegue descer.
  - texto: O bócio inteiro à mostra
    retorno: O que desceu para o tórax continua lá. Com os braços para cima, ele só aperta mais.
depois:
  figura: bracos-erguidos
explica: >-
  O bócio que desce para o tórax é a **rolha**, e a entrada do tórax é o **gargalo**. Braços para cima apertam os
  dois. É o **sinal de Pemberton**. Pergunte também de tosse e de comida que entala.
:::

::: fim
titulo: Um copo de água e dez dedos
desfecho: >-
  O exame de sangue da Marta veio normal, e a punção mostrou um nódulo benigno. Ela vai acompanhar com ultrassom.
  Saiu da consulta sabendo o que é o caroço.
linhas:
  - "**Sobe com o gole?** É tireoide, ou está preso a ela."
  - "**A mão mede o tamanho.** A função está no pulso, na pele e nos olhos."
  - "**Indolor, preso ou crescendo:** agulha fina, e sem demora."
:::

::: resumo
linhas:
  - "**Veja antes de pegar:** de perfil, e durante um gole de água."
  - "**O istmo** fica logo abaixo da cricoide, abaixo do pomo de Adão."
  - "**Caroço há mais de 4 semanas**, ou com sinal de alerta: punção com agulha fina."
imagem: tireoide-e-pescoco-1
:::

::: gaveta
titulo: Como examinar a tireoide
resumo: Olhar, dar água, apalpar
passos:
  - Sentada, com o pescoço à mostra. Um copo de água ao lado.
  - Olhe de frente e de perfil, com o queixo um pouco alto.
  - Peça um gole e veja o que sobe.
  - Avise antes de tocar. Fique atrás ou na frente, como for melhor para você.
  - Peça que baixe um pouco o queixo.
  - "Ache o pomo de Adão, depois a cricoide, e logo abaixo o istmo."
  - Empurre a traqueia para um lado e procure o lobo do outro. Repita.
  - Peça outro gole com os dedos no lugar.
  - Se estiver grande, ponha o estetoscópio em cima e procure um sopro.
imagem: fig-15-2
blocos:
  - "manobra:Inspeção e palpação da tireoide"
  - "checklist:Pescoço e tireoide em 10 passos"
  - "conceito:A palpação: duas abordagens, e uma divergência de dedos"
  - "ilustracao:fig-15-2"
:::

::: gaveta
titulo: O pescoço inteiro
resumo: Pele, forma, posição e movimento
pontos:
  - Compare os dois lados e veja se a cabeça se mexe bem.
  - "**Traqueia fora do meio:** massa, ar ou líquido que empurra, ou pulmão que puxa."
  - Veias, linfonodos e nuca dura têm assunto próprio.
blocos:
  - "conceito:Um pescoço, muitos donos"
  - "conceito:Pele, forma, posição e mobilidade"
:::

::: gaveta
titulo: Onde fica a tireoide
resumo: Quatro marcos na linha do meio
pontos:
  - "**De cima para baixo:** hioide, pomo de Adão, cricoide, anéis da traqueia."
  - O istmo fica logo abaixo da cricoide, uns 4 cm abaixo do pomo de Adão.
  - "**Alta demais, em gente magra:** parece bócio, e não é."
  - "**Baixa, no idoso:** esconde-se atrás da clavícula."
blocos:
  - "conceito:Os reparos da linha média"
  - "ilustracao:tireoide-e-pescoco-1"
  - "conceito:Onde ela está, e por que às vezes não se acha"
:::

::: gaveta
titulo: O gole de água
resumo: Sobe, para e desce
pontos:
  - A tireoide sobe de 1,5 a 3,5 cm, para um instante e volta.
  - "**Provavelmente não é tireoide:** o que fica parado, o que não faz a pausa e o que volta antes."
blocos:
  - "perola:1"
  - "conceito:A inspeção, e o gole de água"
  - "pense:1"
:::

::: gaveta
titulo: Bócio
resumo: Como descrever o que você achou
pontos:
  - "**Anote:** tamanho, superfície, consistência, se se move, se dói, se está quente, se treme ou sopra."
  - "**Achou um nódulo?** TSH e ultrassom. Eles dizem se precisa de agulha."
  - "**Dói:** inflamação, infecção ou sangramento."
  - "**Grande, com a função de menos:** falta de iodo."
  - "**Grande, com a função demais:** doença de Graves."
  - "**Cerca de 8 em 10:** função normal."
blocos:
  - "conceito:O que descrever, e o que a palpação normal encontra"
  - "conceito:O vocabulário do bócio"
  - "sinal:Bócio"
:::

::: gaveta
titulo: "Função: demais ou de menos?"
resumo: A resposta está no resto do corpo
pontos:
  - "**Demais:** pulso rápido, tremor, pele quente e úmida, emagrece, não suporta calor."
  - "**De menos:** pulso lento, pele fria e seca, voz lenta e rouca, ganha peso, não suporta frio."
blocos:
  - "entendimento:A palpação não diz se a glândula está funcionando"
:::

::: gaveta
titulo: Caroço no pescoço
resumo: Três perguntas e uma lista de alerta
passos:
  - Está no meio ou de lado?
  - Sobe quando a pessoa engole?
  - Sobe quando ela põe a língua para fora?
  - "**Alerta:** não dói, está preso, cresce, a voz ficou rouca, a comida entala, a pessoa emagrece ou passou dos 40."
  - "**Sempre suspeito:** acima da clavícula."
  - "**Passou de 4 semanas:** punção com agulha fina, e não retirada."
blocos:
  - "conceito:O que mais existe no pescoço, e como não confundir"
  - "perola:2"
  - "perola:3"
:::

::: gaveta
titulo: Sinal de Pemberton
resumo: Braços para cima, rosto roxo
pontos:
  - Braços erguidos, encostados na cabeça, por 1 a 2 minutos.
  - "**Positivo:** o rosto fica cheio ou roxo, e as veias do pescoço saltam."
  - Aponta um bócio que desceu para o tórax e aperta as veias.
imagem: fig-15-4
blocos:
  - "conceito:O bócio que desce para o tórax e o sinal de Pemberton"
  - "sinal:Sinal de Pemberton"
  - "ilustracao:fig-15-4"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos no pescoço
passos:
  - Chamar de bócio o que só se sente com o pescoço esticado.
  - Dizer que é normal porque não achou.
  - Confundir pescoço largo com bócio.
  - Apalpar sem pedir o gole.
  - Ler a função pelo tamanho.
  - Achar que todo sopro na tireoide é doença de Graves.
blocos:
  - "conceito:Seis erros no exame do pescoço e da tireoide"
  - "relampago:1"
:::

::: gaveta
titulo: O quanto cada achado pesa no bócio
resumo: Ver e sentir, com o pescoço em posição normal
nivel: completo
pontos:
  - "**Vê e sente, com o pescoço normal:** o bócio é quase certo."
  - "**Só aparece com o pescoço esticado:** não decide nada."
blocos:
  - "tabela:Detecção de bócio pelo exame físico"
  - "conceito:Lendo a tabela do bócio, e o que a palpação confunde"
:::

::: gaveta
titulo: O que pesa a favor de câncer
resumo: Três achados, e a falta deles não libera
nivel: completo
pontos:
  - "**Pesam muito:** linfonodo no pescoço, corda vocal parada e nódulo preso."
  - "**Pesa pouco:** ter 4 cm ou mais."
  - "**Menos de 1 em cada 3** cânceres mostra algum destes sinais."
blocos:
  - "tabela:Achados que predizem carcinoma"
  - "conceito:Lendo a tabela do carcinoma"
:::

::: gaveta
titulo: Os sinais do corpo, com números
resumo: O que mais pesa em cada lado
nivel: completo
pontos:
  - "**Função demais:** branco acima da íris é o que mais pesa. Depois vem o tremor fino."
  - "**Função de menos:** voz lenta e rouca, pele fria e seca, pulso lento. Nenhum afasta a doença quando falta."
blocos:
  - "conceito:Os achados corporais do hipo e do hipertireoidismo, com números"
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
