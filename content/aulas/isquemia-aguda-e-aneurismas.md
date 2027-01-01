---
topico: sistema-vascular-periferico/exame-vascular-periferico/isquemia-aguda-e-aneurismas
revisao: pendente
minutos: 9
caso:
  titulo: A perna esfriou de repente
  texto: >-
    Seu Arlindo, 74 anos, almoçava quando a perna direita formigou, doeu forte e esfriou. Ele nunca teve dor ao andar. Chega
    de cadeira de rodas, com o pé branco.
  figura: pernas-uma-fria
---

::: pergunta
titulo: O que você pergunta antes de tudo?
figura: pernas-uma-fria
opcoes:
  - texto: “O senhor tem pressão alta?”
    retorno: Vai ser útil, e pode esperar cinco minutos. Há um relógio correndo nesta perna.
  - texto: “A que horas começou?”
    certa: true
    retorno: Anote em horas, e não “hoje cedo”.
  - texto: “De zero a dez, quanto dói?”
    retorno: A dor engana aqui. Ela pode ser fraca numa perna em perigo.
explica: >-
  Sem sangue, a perna aguenta poucas horas. Entre **4 e 6 horas**, a lesão pode ficar sem volta. A de Seu Arlindo começou
  às 14h. São 16h.
:::

::: examina
titulo: Até onde o sangue chega?
texto: >-
  Sinta o pulso e a temperatura, de cima para baixo, nos dois lados. Responda com o **primeiro ponto sem pulso**. A perna
  direita fica à sua esquerda.
figura: pernas-uma-fria
gesto: sentir
minimo: 4
botao: Some aqui
pontos:
  - { nome: Virilha direita, x: 0.35, y: 0.18, forca: 0.75, resposta: "Pulso cheio. Pele morna." }
  - { nome: Virilha esquerda, x: 0.65, y: 0.18, forca: 0.8, resposta: "Pulso cheio. Pele morna." }
  - { nome: Joelho direito, x: 0.36, y: 0.55, forca: 0, certa: true, resposta: "Nenhum pulso atrás do joelho. A pele ainda está morna." }
  - { nome: Joelho esquerdo, x: 0.64, y: 0.55, forca: 0.5, resposta: "Pulso fundo, presente. Pele morna." }
  - { nome: Pé direito, x: 0.32, y: 0.93, forca: 0, resposta: "Nenhum pulso. Pele gelada.", retorno: "Aqui também falta, mas não é o primeiro ponto. Suba e confira o joelho." }
  - { nome: Pé esquerdo, x: 0.68, y: 0.93, forca: 0.6, resposta: "Pulso cheio. Pele morna." }
perto: Aqui há pulso. Continue descendo pela perna direita.
explica: >-
  Pulso na virilha e nada no joelho: a artéria fechou **na coxa**. Repare que o joelho ainda está morno. O frio e a palidez
  começam **vários centímetros abaixo** do fechamento. Procure sempre mais acima.
depois:
  - { forma: letra, x: 0.35, y: 0.18, texto: "2+", cor: ok, rotulo: Último pulso }
  - { forma: letra, x: 0.36, y: 0.55, texto: "0", cor: alerta, rotulo: Primeiro sem pulso }
:::

::: compara
titulo: Dois jeitos de fechar de repente
estados:
  - nome: Embolia
    figura: embolia
    texto: >-
      O coágulo **veio de longe** e entalou onde a artéria se divide. A parede é lisa. Não havia nenhum desvio pronto, e a
      dor é súbita e forte.
  - nome: Trombose
    figura: trombose-na-placa
    texto: >-
      O coágulo **nasceu ali**, em cima de uma placa antiga. O caminho já era estreito havia anos, e o corpo tinha aberto
      desvios.
:::

::: pergunta
titulo: De onde veio o coágulo dele?
texto: Ele andava sem dor nenhuma. Agora, sinta o punho.
figura: pulso-radial
ritmo: { curva: pulso-fibrilacao, x: 0.7, y: 0.66 }
opcoes:
  - texto: De uma placa na coxa
    retorno: Placa antiga costuma avisar antes, com dor ao andar. Ele andava bem.
  - texto: De uma veia da perna
    retorno: Coágulo de veia sobe para o **pulmão**. Ele não chega à artéria da perna.
  - texto: Do coração
    certa: true
    retorno: O pulso não tem ordem nenhuma.
explica: >-
  É **fibrilação atrial**. O sangue fica parado num canto do coração e coagula. Um pedaço se solta e segue a corrente até
  entalar. Perna fria de repente: **dedos no punho e estetoscópio no peito**.
:::

::: ordena
titulo: Quem sofre primeiro?
texto: Sem sangue, cada parte da perna aguenta um tempo. Toque na ordem em que elas sofrem.
itens:
  - { texto: "Nervo: o pé formiga e adormece" }
  - { texto: "Músculo: dói e perde a força", cedo: "Antes dele, outro tecido já reclamou. Foi com formigamento que tudo começou." }
  - { texto: "Pele: manchas que não somem e bolhas", cedo: "A pele aguenta mais que o nervo e o músculo. Quando ela mostra, já é tarde." }
  - { texto: Osso, cedo: "O osso é o que aguenta mais tempo sem sangue." }
explica: >-
  A **dormência** é o primeiro relógio, e a **fraqueza** é o segundo. Manchas e bolhas são o aviso de que o tempo está
  acabando, ou já acabou.
:::

::: pergunta
titulo: Ainda dá tempo?
texto: >-
  Você toca os dedos dele, e ele não sente nada até o **meio do pé**. O tornozelo ainda se mexe, com pouca força.
figura: perna-que-mexe
opcoes:
  - texto: Sim, com calma, porque ele mexe
    retorno: O nervo já falhou além dos dedos, e a força está caindo. Isso não espera.
  - texto: Sim, se for agora
    certa: true
    retorno: É a perna que se salva, se ninguém esperar.
  - texto: Não, esta perna está perdida
    retorno: Perna perdida não sente nem mexe nada. A dele ainda responde.
explica: >-
  Três perguntas valem mais que um aparelho: **ele sente? Ele mexe? Há pulso acima?** Dormência que passa dos dedos, com
  fraqueza, é **ameaça imediata**.
:::

::: pergunta
titulo: E esta outra perna?
texto: Ela está assim desde ontem. Mantenha o dedo na figura e olhe a cor.
figura: perna-perdida
aperta: { figura: perna-perdida-dedo, texto: Aperte a figura para pôr o dedo na mancha }
opcoes:
  - texto: A cor não some, e isso é muito ruim
    certa: true
    retorno: O tecido já morreu ali.
  - texto: A cor some e volta devagar
    retorno: Aperte de novo e compare. Em volta do dedo, a mancha continua igual.
  - texto: É só um hematoma, vai clarear
    retorno: Hematoma fica num lugar só. Aqui, a perna inteira está manchada, e os dedos, pretos.
depois:
  figura: perna-azul
  aperta: { figura: perna-azul-dedo, texto: Aperte para comparar com uma perna que ainda tem sangue }
explica: >-
  Cor que não some é **cianose fixa**: o sangue coagulou nos vasos pequenos, e não há volta. No alto da tela
  há agora outra perna. Aperte: a pele dela **clareia** em volta do dedo. Ali ainda há sangue andando.
:::

::: pergunta
titulo: A angiotomografia fica a 40 minutos
texto: São 16h15, e Seu Arlindo está na sua frente. O que você faz?
opcoes:
  - texto: Faz o exame e decide com o resultado
    retorno: O diagnóstico já está na sua mão. Esperar o resultado custa músculo.
  - texto: Aquece a perna e observa por uma hora
    retorno: O problema não é o frio, é a falta de sangue. Uma hora parada é uma hora perdida.
  - texto: Chama a cirurgia vascular e começa heparina
    certa: true
    retorno: O exame de imagem só entra se não atrasar.
explica: >-
  A **heparina** impede que o coágulo cresça, se nada a contraindica. Quem resolve é a cirurgia vascular, reabrindo a
  artéria. Isquemia aguda se diagnostica com **os olhos, as mãos e o relógio**.
:::

::: pergunta
titulo: No leito ao lado, dói pouco
texto: >-
  Senhora que há anos para de andar por dor na panturrilha. Hoje a perna esfriou, e a dor é leve. O que você faz?
figura: arteria-tampada
opcoes:
  - texto: Examina com a mesma pressa
    certa: true
    retorno: A dor fraca engana.
  - texto: Deixa para amanhã, porque quase não dói
    retorno: Olhe os vasos finos em volta da artéria. Eles escondem a dor, e não o perigo.
  - texto: Trata como a dor ao andar de sempre
    retorno: A de sempre passa quando ela para. Esta começou hoje, com a perna fria.
explica: >-
  Anos de artéria estreita abriram **desvios**, e eles ainda levam algum sangue. Por isso dói menos. Nela, confie no
  **pulso, na sensibilidade e na força**, e não na queixa.
:::

::: toque
titulo: O dedo azul
texto: >-
  O dedão ficou azul de repente, e dói. Os pulsos do pé estão **cheios**. O problema não está no dedo. Toque de onde ele
  pode ter vindo.
figura: dedo-azul
figuraDepois: aneurisma-popliteo
alvo: { x0: 0.4, y0: 0.15, x1: 0.68, y1: 0.35 }
zonas:
  - { x0: 0.3, y0: 0.84, x1: 0.47, y1: 1, texto: "O dedo é a vítima. Procure a fonte mais acima." }
  - { x0: 0.48, y0: 0.78, x1: 0.7, y1: 1, texto: "Os pulsos do pé estão cheios. A artéria daqui está aberta. Suba mais." }
  - { x0: 0.45, y0: 0.4, x1: 0.76, y1: 0.76, texto: "Aqui a artéria é só o caminho. Continue subindo, até a dobra." }
  - { x0: 0.32, y0: 0, x1: 0.68, y1: 0.12, texto: "Pode vir de mais alto, até da barriga. Mas há um lugar bem conhecido logo abaixo." }
perto: Siga a perna para cima, até a dobra de trás.
explica: >-
  A artéria de trás do joelho, a **poplítea**, está dilatada: é um **aneurisma**. Dentro dele se formam coágulos, e pedaços
  descem até o dedo. Dedo azul de repente: **suba** e procure a fonte, no joelho e na barriga.
:::

::: pergunta
titulo: Dois centímetros é muito?
texto: O ultrassom mediu a poplítea dele. Tem **2 cm** de largura. É aneurisma?
figura: aneurisma-coagulos
opcoes:
  - texto: Não, só a partir de 3 cm
    retorno: Esse número é da **aorta**, que é bem mais larga. Cada artéria tem a sua medida.
  - texto: Sim, ela passou muito do esperado
    certa: true
    retorno: O que conta é a medida daquela artéria.
  - texto: Só se doer ou pulsar
    retorno: Quase todo aneurisma é silencioso. O nome depende da largura, e não do sintoma.
explica: >-
  Aneurisma é a artéria **mais de 50% mais larga** que o esperado para ela. Uma aorta de 2 cm é normal. Uma poplítea de 2 cm
  **é aneurisma**.
:::

::: pergunta
titulo: O som que não para
texto: >-
  Mulher, dois dias depois de um **cateterismo** pela virilha. Ausculte o lugar da punção. O que aconteceu ali?
som: sopro-continuo
opcoes:
  - texto: A artéria fechou
    retorno: Artéria fechada não faz barulho nenhum. Aqui há sangue passando o tempo todo.
  - texto: A artéria se ligou à veia
    certa: true
    retorno: É uma **fístula arteriovenosa**.
  - texto: Nada, é o som normal da artéria
    retorno: O normal é silêncio, ou um som curto em cada batida. Este não descansa entre elas.
explica: >-
  O sangue passa da artéria para a veia **sem parar**, e o sopro também não para. E se você sentir uma bola que **se abre para os
  lados** a cada batida? Pense em **falso aneurisma**: sangue que escapou pela parede.
:::

::: fim
titulo: O relógio da perna
desfecho: >-
  Às 17h, Seu Arlindo entrou no centro cirúrgico, e o coágulo saiu. A perna voltou a esquentar. A fibrilação também passou a
  ser tratada, para que não aconteça de novo.
linhas:
  - "**Pergunte a hora.** Entre 4 e 6 horas, a lesão pode ficar sem volta."
  - "**Sente? Mexe? Há pulso acima?** As respostas dizem quanto tempo resta."
  - "**Dedo azul de repente:** suba e procure a fonte, atrás do joelho e na barriga."
:::

::: resumo
linhas:
  - "**Fria, pálida e sem pulso, de repente:** emergência. Não espere a imagem."
  - "**Dormência além dos dedos, com fraqueza:** ainda se salva, se for agora."
  - "**Não sente, não mexe, e a mancha não some:** já não há volta."
imagem: isquemia-aguda-e-aneurismas-1
:::

::: gaveta
titulo: Como examinar a perna que esfriou
resumo: Hora, cor, temperatura, pulso, sensibilidade e força
passos:
  - Pergunte a que horas começou. Anote em horas.
  - Descubra as duas pernas e compare.
  - Veja a cor. Há mancha roxa? Aperte e veja se some.
  - Marque até onde a pele está fria.
  - Sinta os pulsos, de cima para baixo, nos dois lados.
  - Toque o pé de leve, começando pelos dedos. Ele sente?
  - Peça que mexa os dedos e o tornozelo.
  - Aperte a panturrilha. Dói? Está dura?
  - "**Chame a cirurgia vascular.** A imagem não pode atrasar."
blocos:
  - "conceito:O único tópico deste capítulo em que o relógio faz parte do exame"
  - "perola:1"
  - "manobra:Avaliação do membro agudamente isquêmico"
  - "checklist:Membro agudamente isquêmico em 10 passos"
:::

::: gaveta
titulo: Dá tempo?
resumo: Quatro degraus, pela sensibilidade e pela força
pontos:
  - "**Viável:** sente e mexe tudo."
  - "**Ameaçada:** dormência só nos dedos."
  - "**Ameaça imediata:** dormência além dos dedos, com alguma fraqueza."
  - "**Sem volta:** não sente, não mexe, mancha que não some, músculo encurtado."
blocos:
  - "tabela:Os achados que separam o membro que espera do membro que não espera"
  - "conceito:Lendo a tabela, e o que ela deliberadamente não traz"
  - "ilustracao:isquemia-aguda-e-aneurismas-1"
:::

::: gaveta
titulo: Em que ordem a perna sofre
resumo: Nervo, músculo, pele e osso
pontos:
  - Formigamento ou dormência costuma vir antes da dor.
  - Palidez e frio começam vários centímetros abaixo do fechamento.
  - Depois vêm o roxo, a perda de sensibilidade e a perda de força.
  - "**Bolhas:** isquemia grave e avançada."
blocos:
  - "conceito:O que acontece, na ordem em que acontece"
:::

::: gaveta
titulo: Embolia ou trombose?
resumo: Veio de longe, ou nasceu ali
pontos:
  - "**Embolia:** de repente, sem dor ao andar antes. Procure fibrilação atrial."
  - "**Trombose:** em cima de placa antiga. Já havia dor ao andar."
  - "**A dor fraca engana:** os desvios escondem a dor, e não o perigo."
imagem: fig-31-2
blocos:
  - "ilustracao:fig-31-2"
  - "entendimento:Por que a mesma oclusão dói mais em quem nunca teve claudicação"
:::

::: gaveta
titulo: Onde a artéria fechou?
resumo: Acima de onde o frio começa
pontos:
  - Ache o último pulso presente e o primeiro ausente.
  - "**Cuidado:** logo acima do fechamento, o pulso pode estar até mais forte."
  - O frio marca o limite de baixo, e não o lugar.
blocos:
  - "pense:1"
:::

::: gaveta
titulo: O que é um aneurisma
resumo: Artéria mais de 50% mais larga que o esperado
pontos:
  - "**Verdadeiro:** as três camadas da parede se alargaram."
  - "**Falso:** o sangue escapou por um furo e pulsa do lado de fora."
  - "**Onde:** aorta na barriga, aorta no tórax e atrás do joelho."
  - "**Quem:** homens, pessoas idosas e quem fuma."
  - "**Micótico:** apesar do nome, é de bactéria. Parece um abscesso."
blocos:
  - "conceito:O vocabulário, que aqui é o conteúdo"
:::

::: gaveta
titulo: Como o aneurisma aparece
resumo: Quase sempre em silêncio
pontos:
  - "**Na barriga:** pulsação que se abre para os lados. Visível abaixo do umbigo, levanta suspeita."
  - "**No tórax:** rouquidão, tosse ou dificuldade de engolir."
  - "**Atrás do joelho:** uma bola que pulsa, ou um dedo azul."
  - "**Rompeu:** dor nas costas ou na barriga, e choque."
blocos:
  - "conceito:O que o exame encontra, e onde este guia já ensinou cada parte"
:::

::: gaveta
titulo: Dedo azul de repente
resumo: O dedo é a vítima, a fonte está acima
pontos:
  - Os pulsos do pé podem estar cheios.
  - Procure atrás do joelho e na barriga.
  - Placas em qualquer ponto do caminho também soltam pedaços.
imagem: fig-31-3
blocos:
  - "sinal:Aneurisma poplíteo e síndrome do artelho azul"
  - "ilustracao:fig-31-3"
  - "perola:2"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos com a perna fria
passos:
  - Relaxar porque dói pouco.
  - Achar que a artéria fechou onde o frio começa.
  - Anotar “perna roxa” sem apertar a mancha.
  - Testar a sensibilidade e a força uma vez só.
  - Chamar de aneurisma toda pulsação visível na barriga.
  - Ver o dedo azul e examinar só o dedo.
blocos:
  - "conceito:Seis erros na isquemia aguda e nos aneurismas"
  - "relampago:1"
:::

::: gaveta
titulo: Depois de um cateterismo
resumo: Ausculte e apalpe o lugar da punção
nivel: completo
pontos:
  - "**Sopro que não para:** fístula entre artéria e veia. Quase fecha o diagnóstico."
  - "**Bola que se abre a cada batida:** falso aneurisma."
sons:
  - { arquivo: sopro-continuo, nome: Sopro contínuo }
blocos:
  - "conceito:Dois sinais que decidem uma complicação iatrogênica"
:::

::: gaveta
titulo: E os “cinco P” da isquemia?
resumo: Por que este guia não usa a lista
nivel: completo
pontos:
  - A lista muda de um livro para outro, com cinco ou seis palavras.
  - Aqui, você segue o exame em ordem e dá peso à sensibilidade e à força.
blocos:
  - "conceito:A lista dos P: o que este guia faz com ela"
:::

::: gaveta
titulo: A partir de que tamanho?
resumo: Duas definições de aneurisma
nivel: completo
pontos:
  - "**Por proporção:** mais de 50% do esperado. Vale para qualquer artéria."
  - "**Por medida:** mais de 3 a 4 cm. Vale só para a aorta da barriga."
  - Anote a largura e o nome da artéria.
blocos:
  - "conceito:Duas definições de aneurisma que não medem a mesma coisa"
:::

::: gaveta
titulo: Dois examinadores concordam?
resumo: Na busca do aneurisma da aorta, mais ou menos
nivel: completo
pontos:
  - A concordância é média. Anote como foi o exame, e não só o resultado.
blocos:
  - "conceito:A concordância do achado de aneurisma"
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
