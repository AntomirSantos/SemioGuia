---
topico: sistema-nervoso/exame-neurologico/forca-tonus-e-reflexos
revisao: pendente
minutos: 13
caso:
  titulo: “Quero uma ressonância”
  texto: >-
    Tomás, 44 anos. “Minha perna direita está fraca há duas semanas.” Você pega o pedido de exame e para na
    primeira linha: ressonância **de quê**?
  figura: homem-de-frente
---

::: pergunta
titulo: O que você escreve no papel?
texto: Tomás está à sua frente, com a perna fraca. Só um exame vai ser liberado.
figura: homem-de-frente
opcoes:
  - texto: Coluna lombar, de onde saem os nervos da perna
    retorno: É o pedido mais comum, e pode errar o andar. Antes da lombar, a ordem passa pela cabeça, pelo pescoço e pelo tórax.
  - texto: Ainda não sei, o exame vai me dizer
    certa: true
    retorno: O martelo custa menos que a máquina, e vem antes dela.
  - texto: Cérebro, de onde sai a ordem de mexer
    retorno: Pode ser. Mas o caminho do cérebro até a perna é longo, e a lesão pode estar em qualquer ponto.
explica: >-
  A fraqueza só diz **que** há um problema. Quem diz **onde** são o tônus, o músculo e os reflexos. No fim da aula,
  você volta a este papel.
:::

::: ordena
titulo: Que nota tem essa força?
texto: Ponha em ordem, da mais fraca à mais forte.
itens:
  - { texto: O músculo não se contrai }
  - { texto: "Ele endurece, mas nada sai do lugar", cedo: "Endurecer já é alguma força. Há um degrau antes deste." }
  - { texto: "A perna desliza na cama, mas não sobe", cedo: "Aqui já há movimento. Antes dele, o músculo só endurece." }
  - { texto: "Ela sobe, mas cede ao seu toque", cedo: "Para subir, ela vence o próprio peso. Antes disso, ela só desliza." }
  - { texto: "Ela resiste à sua mão, mas perde", cedo: "Resistir à mão é mais do que vencer o peso. Ainda falta um degrau." }
  - { texto: Ela vence a sua mão, cedo: "Esta é a força normal, e fica por último." }
explica: >-
  São os graus **0 a 5**. O grau 4 é enorme, e vai de quase nada a quase normal. Por isso, **compare os dois lados,
  um logo depois do outro**. Tomás tem **4** na perna direita e **5** na esquerda.
:::

::: compara
titulo: Dois fios até o músculo
texto: Toda ordem passa por dois neurônios, um depois do outro. Toque em cada um.
estados:
  - nome: Primeiro fio
    texto: >-
      O vermelho, do **cérebro à medula**: neurônio motor **superior**. Ele também **freia** os reflexos. Cortado, o
      músculo fica fraco e **duro**, e os reflexos se soltam.
    figura: caminho-da-ordem
    marcas:
      - { forma: ponto, x: 0.452, y: 0.55, cor: alerta, rotulo: Neurônio motor superior }
  - nome: Segundo fio
    texto: >-
      O amarelo, da **medula ao músculo**: neurônio motor **inferior**. É o único que chega lá. Cortado, o músculo fica
      fraco, **mole e fino**, e o reflexo se apaga.
    figura: caminho-da-ordem
    marcas:
      - { forma: ponto, x: 0.6, y: 0.882, cor: azul, rotulo: Neurônio motor inferior }
:::

::: compara
titulo: O braço está duro. Duro como?
texto: O paciente relaxa, e **você** estica o cotovelo dele. Vá devagar, depois depressa.
estados:
  - nome: Canivete
    texto: >-
      Depressa, ele **trava**, e depois solta de uma vez. Devagar, quase não trava. É **espasticidade**: falta o freio do
      primeiro fio. Aparece mais no joelho.
    figura: cotovelo-1
    filme: { quadros: [cotovelo-2, cotovelo-2, cotovelo-2, cotovelo-2, cotovelo-4, cotovelo-6, cotovelo-6, cotovelo-6], ms: 170, pausa: 600 }
  - nome: Roda denteada
    texto: >-
      Ele cede aos **trancos**, como uma catraca, em qualquer velocidade. É **rigidez**, a dureza do parkinsonismo.
      Procure no punho também, bem devagar.
    figura: cotovelo-1
    filme: { quadros: [cotovelo-1, cotovelo-3, cotovelo-3, cotovelo-4, cotovelo-4, cotovelo-6, cotovelo-6], ms: 210 }
  - nome: Cera
    texto: >-
      A dureza é **igual** do começo ao fim, como quem dobra cera. Também é rigidez. Repare: aqui **não há fraqueza**.
    figura: cotovelo-1
    filme: { quadros: [cotovelo-2, cotovelo-3, cotovelo-4, cotovelo-5, cotovelo-6], ms: 330, vaiEVolta: true }
:::

::: toque
titulo: Onde o martelo bate?
texto: Joelho dobrado, perna solta. Toque no ponto do golpe.
figura: joelho-1
figuraDepois: joelho-2
alvo: { x: 0.512, y: 0.395, raio: 0.055 }
zonas:
  - { x0: 0.47, y0: 0.18, x1: 0.62, y1: 0.325, texto: "Aqui é a patela, e ela é osso. O tendão fica logo abaixo." }
  - { x0: 0.62, y0: 0.16, x1: 0.97, y1: 0.45, texto: "Aqui é a coxa. O músculo está aqui, mas o tendão dele passa pela frente do joelho." }
  - { x0: 0.47, y0: 0.5, x1: 0.64, y1: 0.8, texto: "Aqui já é a canela. Suba até logo abaixo da patela." }
perto: Procure logo abaixo da patela, antes do osso da canela.
explica: >-
  O golpe estica o **tendão**, o músculo sente e responde sozinho. O recado só vai até a medula e volta. Por isso o
  reflexo mostra se **aquele andar** da medula está vivo.
:::

::: compara
titulo: O mesmo golpe, quatro respostas
texto: A nota vai de 0 a ++++. Duas pessoas normais podem ter notas diferentes.
estados:
  - nome: Normal
    texto: "Nota **++**. Um chute curto, **igual** ao do outro lado."
    figura: joelho-1
    filme: { quadros: [joelho-2, joelho-3, joelho-4, joelho-3, joelho-1], ms: 130, pausa: 900 }
  - nome: Exaltado
    texto: "Nota **++++**. O chute é largo e vem com um toque leve. O **freio** se perdeu em algum ponto acima."
    figura: joelho-1
    filme: { quadros: [joelho-2, joelho-4, joelho-5, joelho-5, joelho-4, joelho-3, joelho-1], ms: 110, pausa: 900 }
  - nome: Clônus
    texto: "Empurre o pé para cima e **segure**. Ele bate sozinho enquanto a sua mão fica ali. É o exaltado no grau máximo."
    figura: clonus-1
    filme: { quadros: [clonus-2, clonus-3, clonus-2], ms: 90 }
  - nome: Ausente
    texto: "Nota **0**. O martelo bate, e nada acontece. O arco se abriu em algum ponto, ou o teste saiu mal feito."
    figura: joelho-1
    filme: { quadros: [joelho-2, joelho-1], ms: 260, pausa: 1100 }
:::

::: pergunta
titulo: Nada aconteceu. Você escreve “0”?
texto: Você bateu no tendão certo, com a perna solta. Nenhum movimento.
figura: joelho-1
filme: { quadros: [joelho-2, joelho-1], ms: 260, pausa: 1100 }
opcoes:
  - texto: Sim, porque o tendão estava certo
    retorno: O lugar estava certo. Mas há gente saudável com o reflexo escondido, e dá para tirá-lo de lá.
  - texto: Bato mais forte, até ele aparecer
    retorno: Mais força dói e prende a perna. O que falta não é pancada.
  - texto: Peço que ele prenda os dedos e puxe, e bato de novo
    certa: true
    retorno: A força das mãos solta o reflexo das pernas.
explica: >-
  É a manobra de **Jendrassik**: uma mão engancha na outra e puxa, na hora do golpe. Em idosos, ela fez aparecer **7 de
  cada 10** reflexos do calcanhar que pareciam ausentes. Zero só se escreve depois dela.
:::

::: toque
titulo: Por onde começa o risco?
texto: Agora a sola do pé, com um objeto sem ponta. Toque no ponto de partida.
figura: sola-limpa
figuraDepois: sola-5
alvo: { x: 0.545, y: 0.84, raio: 0.09 }
zonas:
  - { x0: 0.42, y0: 0.1, x1: 0.8, y1: 0.31, texto: "Os dedos são o fim do risco. Comece pela outra ponta do pé." }
  - { x0: 0.66, y0: 0.36, x1: 0.8, y1: 0.92, texto: "Este é o lado do dedão, o de dentro. O risco sobe pelo lado de fora." }
  - { x0: 0.54, y0: 0.36, x1: 0.66, y1: 0.72, texto: "No meio da sola vem cócega, e o pé foge." }
  - { x0: 0.42, y0: 0.31, x1: 0.54, y1: 0.72, texto: "O risco passa por aqui, mas começa mais embaixo." }
perto: Comece embaixo, do lado do dedo mínimo.
explica: >-
  Suba **devagar**, uns 5 segundos, pela borda de fora. Perto dos dedos, faça a curva para dentro, como um taco de
  hóquei. No pé normal, como este, os dedos **descem**.
depois:
  - { forma: ponto, x: 0.56, y: 0.85, cor: ok, rotulo: Começo do risco }
:::

::: pergunta
titulo: O que conta aqui?
texto: Agora, a sola direita do Tomás.
figura: sola-1
filme: { quadros: [sola-2, sola-3, sola-4, sola-4, sola-4], ms: 480 }
opcoes:
  - texto: Os dedos, que se abriram em leque
    retorno: Abriram mesmo, mas isso acontece em gente normal. O próprio Babinski avisou que o leque não conta.
  - texto: O dedão, que subiu
    certa: true
    retorno: No normal, ele desce com os outros.
  - texto: O pé, que fugiu da sua mão
    retorno: Fugir é cócega. Recomece devagar, e olhe só para o dedão.
explica: >-
  É o sinal de **Babinski**: o **primeiro fio** está lesado, entre o cérebro e a medula. Então não é a raiz lombar do
  Tomás. Falta saber a altura.
:::

::: examina
titulo: Agora, os outros reflexos do Tomás
texto: >-
  Toque em cada círculo para bater naquele tendão. Compare os lados. **Qual reflexo diz a altura da lesão?**
figura: reflexos-em-branco
figuraDepois: reflexos-anotados
gesto: tocar
pontos:
  - { nome: Bíceps direito, x: 0.098, y: 0.370, resposta: "++ O antebraço dobra um pouco.", retorno: "Está igual ao do outro lado. A lesão fica **abaixo** dele." }
  - { nome: Tríceps direito, x: 0.184, y: 0.212, resposta: "0 Nada se move, nem com o reforço.", certa: true }
  - { nome: Punho direito, x: 0.098, y: 0.530, resposta: "++ O antebraço dobra um pouco.", retorno: "Também está normal, e divide o andar com o bíceps. Procure um que **falhou**." }
  - { nome: Joelho direito, x: 0.240, y: 0.718, resposta: "++++ A perna dá um chute largo.", retorno: "Solto assim, ele diz que o freio se perdeu **acima**. Continue subindo." }
  - { nome: Calcanhar direito, x: 0.240, y: 0.882, resposta: "++++ O pé desce com força e continua batendo.", retorno: "Ele também perdeu o freio, e é o mais baixo de todos. A lesão está **bem acima**." }
  - { nome: Bíceps esquerdo, x: 0.902, y: 0.370, resposta: "++ O antebraço dobra um pouco.", retorno: "É o lado bom, e o bíceps direito está igual a ele. Siga para o próximo par." }
  - { nome: Tríceps esquerdo, x: 0.816, y: 0.212, resposta: "++ O antebraço estica um pouco.", retorno: "É o lado bom. Agora compare com o direito." }
  - { nome: Punho esquerdo, x: 0.902, y: 0.530, resposta: "++ O antebraço dobra um pouco.", retorno: "Aqui o punho responde bem. O do lado direito também: não é neste par." }
  - { nome: Joelho esquerdo, x: 0.760, y: 0.718, resposta: "++ A perna dá um chute curto.", retorno: "Este é o chute normal dele. O joelho direito passou muito disso." }
  - { nome: Calcanhar esquerdo, x: 0.760, y: 0.882, resposta: "++ O pé desce um pouco.", retorno: "Deste lado o pé desce uma vez e para. Do outro, ele continua batendo." }
minimo: 5
botao: A lesão está nesta altura
perto: Procure o reflexo que **sumiu**. Os que se soltaram ficam abaixo da lesão.
explica: >-
  O tríceps depende do andar **C7**, no pescoço. **Na altura** da lesão, o reflexo some. **Abaixo**, sem freio, eles se
  soltam. **Acima**, nada muda.
:::

::: toque
titulo: Onde os dois fios se encontram?
texto: >-
  No tríceps, falhou o **segundo** fio. Na perna, falhou o **primeiro**. Um lugar só explica os dois. Toque nele.
figura: caminho-da-ordem
alvo: { x0: 0.37, y0: 0.47, x1: 0.54, y1: 0.87 }
zonas:
  - { x0: 0.1, y0: 0.05, x1: 0.82, y1: 0.45, texto: "No cérebro só passa o primeiro fio. O reflexo do tríceps não sumiria." }
  - { x0: 0.55, y0: 0.77, x1: 0.73, y1: 0.95, texto: "No nervo só passa o segundo fio. Os reflexos da perna não se soltariam." }
  - { x0: 0.74, y0: 0.6, x1: 0.92, y1: 0.97, texto: "No músculo, o reflexo apaga e pronto. A perna não ficaria com reflexos soltos." }
perto: Siga o fio vermelho até onde ele entrega a ordem ao amarelo.
explica: |
  Na **medula**. E, pelo tríceps, na altura do **pescoço**. No papel do Tomás vai escrito: **ressonância da coluna
  cervical, urgente**.

  A queixa era na perna. Uma imagem da lombar não mostraria nada.
depois:
  - { forma: ponto, x: 0.46, y: 0.822, cor: alerta, rotulo: "Medula: o encontro dos dois neurônios" }
:::

::: pergunta
titulo: A fraqueza que a sua mão não pega
texto: >-
  Lívia, 38 anos, diz que o braço **direito** está “estranho” desde cedo. Contra a sua mão, a força parece igual. Você pede
  palmas para cima e **olhos fechados**. Onde está a lesão?
figura: bracos-1
filme: { quadros: [bracos-2, bracos-3, bracos-4, bracos-4, bracos-4], ms: 600, pausa: 900 }
opcoes:
  - texto: No ombro direito, que cansou
    retorno: Ombro cansado desce reto. Olhe a palma dela, que **virou** para dentro.
  - texto: No lado direito do cérebro
    retorno: O fio cruza no caminho. O lado direito do cérebro comanda o braço esquerdo.
  - texto: No lado esquerdo do cérebro
    certa: true
    retorno: O fio cruza, e o braço que falhou é o do outro lado.
explica: >-
  O braço **cai e vira a palma para dentro**. É o **desvio em pronação**, e pega a fraqueza que a mão não sente. Começou
  hoje, de repente? É **AVC** até prova em contrário.
:::

::: pergunta
titulo: Mole pode ser do cérebro?
texto: >-
  Homem de 70 anos. Há **duas horas**, o braço e a perna esquerdos pararam. Estão **moles**, e os reflexos desse lado sumiram.
opcoes:
  - texto: Sim, porque no começo tudo se apaga
    certa: true
    retorno: O endurecimento só chega dias ou semanas depois.
  - texto: Não, mole e sem reflexo é sempre o segundo fio
    retorno: É a regra, mas ela falha nas primeiras horas. E um nervo só não pega braço **e** perna.
  - texto: Não, porque o certo é esperar o Babinski
    retorno: Ele também pode faltar no começo. Esperar um sinal aqui custa tempo de cérebro.
explica: >-
  O que localiza é o **desenho**: braço e perna do **mesmo lado** apontam o primeiro fio. Acione o protocolo de **AVC**
  agora. Músculo mole não manda ninguém para a fila.
:::

::: fim
titulo: A queixa era na perna. A lesão, no pescoço
desfecho: >-
  A ressonância do Tomás mostrou um disco apertando a medula na altura de C7. A equipe de coluna foi chamada no mesmo dia.
  Um martelo, dez tendões e dois minutos escolheram a imagem certa.
linhas:
  - "**Duro, com reflexos soltos:** primeiro fio, do cérebro à medula."
  - "**Mole, com reflexo apagado:** segundo fio, da medula ao músculo."
  - "**Apagado em cima e solto embaixo:** medula, na altura do que apagou."
:::

::: resumo
linhas:
  - "**Força:** compare os lados, um logo depois do outro, e dê a nota de 0 a 5."
  - "**Tônus:** mude a velocidade. Se trava só depressa, é espasticidade."
  - "**Reflexos:** um sozinho diz pouco. Vale a diferença entre os lados, ou entre braço e perna."
imagem: forca-tonus-e-reflexos-2
:::

::: gaveta
titulo: Como examinar
resumo: Olhar, mexer, empurrar e bater
passos:
  - Olhe os músculos dos dois lados. Afinaram? Tremulam sozinhos?
  - Peça movimentos amplos, sem resistência.
  - Repita contra a sua mão, um músculo de cada vez, e compare na hora com o outro lado.
  - Peça que se levante da cadeira **sem usar as mãos**.
  - Com a pessoa relaxada, dobre e estique cotovelos e joelhos, devagar e depressa.
  - Bata nos cinco tendões de cada lado.
  - Empurre o pé para cima e segure, à procura de clônus.
  - Risque a sola e olhe o dedão.
blocos:
  - "conceito:Três perguntas, nesta ordem"
  - "perola:1"
  - "manobra:Exame da força, do tônus e dos reflexos"
  - "checklist:O exame motor em 10 passos"
:::

::: gaveta
titulo: Primeiro ou segundo fio?
resumo: Neurônio motor superior ou inferior
pontos:
  - "**Superior:** fraco, duro, reflexos soltos, Babinski. O músculo quase não afina."
  - "**Inferior:** fraco, mole, reflexo apagado, músculo fino que tremula."
  - "**Os dois juntos:** medula."
  - "**Logo no começo,** o superior também é mole e sem reflexo."
  - Quando o sinal falta, ele não afasta nada.
imagem: fig-46-5
blocos:
  - "tabela:Quadro-síntese das duas síndromes"
  - "ilustracao:fig-46-5"
  - "conceito:Lendo o quadro, e por que ele quase nunca aparece completo"
:::

::: gaveta
titulo: Olhar e medir os músculos
resumo: Afinou? Tremula?
pontos:
  - Compare os dois lados, com a pele à mostra.
  - Meça as duas panturrilhas no mesmo ponto. Até 1,5 cm de diferença é normal.
  - "**Tremulação sem fraqueza nem perda de músculo** costuma ser benigna."
blocos:
  - "conceito:O que a musculatura mostra antes de ser tocada"
:::

::: gaveta
titulo: "Tônus: mole ou duro"
resumo: Duro como canivete, catraca ou cera?
pontos:
  - "**Espasticidade:** trava quando você vai depressa. Flexores do braço e extensores da perna. Há fraqueza."
  - "**Rigidez:** igual em toda velocidade e direção. Não há fraqueza."
  - "**Roda denteada:** rigidez que cede aos trancos."
  - "**Mole:** segundo fio, cerebelo ou primeiras horas de uma lesão central."
blocos:
  - "conceito:Como se examina o tônus, e o que se procura"
  - "conceito:Espasticidade × rigidez: a diferença que muda o diagnóstico"
  - "sinal:Fenômeno do canivete"
  - "sinal:Sinal da roda denteada"
  - "tabela:As duas hipertonias lado a lado"
  - "conceito:Hipotonia, paratonia e as demais alterações"
:::

::: gaveta
titulo: "Força: a nota de 0 a 5"
resumo: O que cada grau quer dizer
pontos:
  - "**0:** nada. **1:** o músculo endurece."
  - "**2:** mexe, sem vencer o peso. **3:** vence o peso."
  - "**4:** vence o peso e parte da sua mão. **5:** normal."
  - Quadril e joelho vencem quase qualquer mão. Use a cadeira.
blocos:
  - "conceito:A técnica e o vocabulário"
  - "conceito:Graduar a força, e por que as escalas não se equivalem"
:::

::: gaveta
titulo: Qual músculo, qual raiz
resumo: Um movimento para cada andar
pontos:
  - "**C5:** dobrar o cotovelo. **C6:** levantar o punho."
  - "**C7:** esticar o cotovelo. **C8:** fechar a mão. **T1:** abrir o dedo mínimo."
  - "**L2:** dobrar o quadril. **L3:** esticar o joelho. **L4:** levantar o pé."
  - "**L5:** levantar o dedão. **S1:** ficar na ponta do pé."
blocos:
  - "conceito:Que músculo testar para que raiz"
  - "tabela:Inervação segmentar dos músculos (quase todo músculo recebe fibras de mais de uma raiz; ver texto)"
:::

::: gaveta
titulo: Fraqueza discreta
resumo: Olhos fechados, e o tempo mostra
pontos:
  - "**Braços:** palmas para cima, olhos fechados, 45 segundos. O lado fraco cai e vira a palma."
  - "**Pernas:** no ar, com o joelho dobrado. O lado fraco desce antes."
  - "**Antebraços que giram:** o doente para, e o outro roda em volta dele."
imagem: forca-tonus-e-reflexos-1
blocos:
  - "conceito:As manobras deficitárias"
  - "sinal:Desvio em pronação (braços estendidos)"
  - "ilustracao:forca-tonus-e-reflexos-1"
  - "pense:1"
:::

::: gaveta
titulo: "Reflexos: onde bater"
resumo: Cinco tendões, cinco alturas da medula
pontos:
  - "**Bíceps e punho:** C5 e C6."
  - "**Tríceps:** C7."
  - "**Joelho:** L2 a L4."
  - "**Calcanhar:** S1."
  - Músculo solto, golpe leve, e o outro lado logo em seguida.
blocos:
  - "ilustracao:forca-tonus-e-reflexos-2"
  - "conceito:A técnica, e um nome que atrapalha"
  - "ilustracao:fig-46-1"
  - "tabela:Os cinco reflexos profundos do exame de rotina"
:::

::: gaveta
titulo: "Reflexos: que nota dar"
resumo: E quando a nota quer dizer doença
pontos:
  - "**0** ausente, **+** fraco, **++** normal, **+++** vivo, **++++** exaltado."
  - Há outras escalas. Escreva qual você usou, ou escreva por extenso.
  - Reflexo alterado **sozinho** não é doença. Muito idoso saudável não tem o do calcanhar.
  - Vale quando um lado difere do outro, ou quando há outros sinais.
blocos:
  - "conceito:Graduar e registrar: três escalas para a mesma coisa"
  - "conceito:Quando o reflexo alterado significa doença"
  - "conceito:A manobra de Jendrassik"
:::

::: gaveta
titulo: Sinal de Babinski
resumo: Só o dedão importa
pontos:
  - Objeto sem ponta, da borda de fora do calcanhar até a base dos dedos, em 5 segundos.
  - "**Desce:** normal. **Sobe:** lesão do primeiro fio."
  - O leque dos outros dedos é normal.
  - Pode faltar no começo de uma lesão da medula.
imagem: fig-46-3
blocos:
  - "conceito:O cutâneo-plantar e o sinal de Babinski"
  - "sinal:Sinal de Babinski"
  - "ilustracao:fig-46-3"
  - "conceito:Os cutâneo-abdominais como moldura"
:::

::: gaveta
titulo: Clônus
resumo: O pé que bate enquanto você segura
pontos:
  - Empurre o pé para cima de uma vez e **mantenha** a mão.
  - Ele bate de 5 a 8 vezes por segundo enquanto você segura.
  - Vem sempre com reflexos exaltados.
blocos:
  - "conceito:Clônus"
  - "sinal:Clônus do pé e da rótula"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos com o martelo
passos:
  - Dar diagnóstico por um reflexo sozinho.
  - Escrever “ausente” sem fazer o reforço.
  - Testar quadril e joelho só contra a mão.
  - Ver Babinski no leque dos dedos.
  - Afastar lesão do cérebro porque o braço está mole.
  - Escrever “++” sem dizer a escala.
blocos:
  - "conceito:Seis erros no exame de força, tônus e reflexos"
  - "perola:2"
  - "relampago:1"
:::

::: gaveta
titulo: O peso de cada achado
resumo: Os números, e como ler cada um
nivel: completo
pontos:
  - "**Antebraços que giram em volta de um só** é o que mais pesa para lesão de um lado do cérebro."
  - "**Desvio em pronação** vem logo atrás, e a falta dele também ajuda."
  - "**Reflexo do bíceps ou do punho apagado,** em quem tem dor no pescoço, aponta a raiz C6."
blocos:
  - "tabela:Achados que detectam lesão hemisférica cerebral unilateral"
  - "conceito:Lendo a tabela, e o que ela diz sobre o exame de força"
  - "tabela:Reflexo diminuído como localizador de raiz"
  - "conceito:Lendo a tabela: reflexos, raízes e o pé diabético"
  - "conceito:Quanto os examinadores concordam no exame motor"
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
