---
topico: sistema-nervoso/exame-neurologico/marcha-e-sinais-meningeos
revisao: pendente
minutos: 12
caso:
  titulo: Tudo normal na maca
  texto: >-
    Ivo, 47 anos, hipertenso, acordou “sem firmeza”. Deitado, ele tem força, sente tudo, e os reflexos são bons. O dedo
    dele acerta o nariz. A alta já está escrita.
  figura: anda-cerebelar-1
---

::: pergunta
titulo: Falta alguma coisa?
texto: Ele está deitado, e cada teste deu certo. O que você faz antes de assinar a alta?
opcoes:
  - texto: Repito os reflexos, com mais calma
    retorno: Eles já estavam bons. Repetir o mesmo teste traz a mesma resposta.
  - texto: Peço que ele se levante e ande
    certa: true
    retorno: É o teste que a maca não deixa fazer.
  - texto: Nada, porque o exame está completo
    retorno: Deitado, ninguém precisa se equilibrar. Uma parte do exame ainda não aconteceu.
explica: >-
  Andar junta força, sensibilidade, visão, labirinto e cerebelo. Há doença do cerebelo em que **só a marcha**
  está alterada. Antes de ver o Ivo andar, treine o olho com outras pessoas.
:::

::: mostra
titulo: Primeiro, um andar normal
texto: >-
  Suba o olhar, dos pés à cabeça. Os **pés** ficam perto um do outro. Os **passos** são iguais. Os **braços**
  balançam trocados com as pernas. O **tronco** fica reto. Guarde essa imagem: ela é a sua régua.
figura: anda-normal-1
filme: { quadros: [anda-normal-2, anda-normal-3, anda-normal-4, anda-normal-5, anda-normal-6, anda-normal-7, anda-normal-8], ms: 130 }
:::

::: pergunta
titulo: Os dois lados são iguais?
texto: Comece sempre por aí. Compare as pernas deste homem. O que a direita dele não faz?
figura: anda-ceifante-1
filme: { quadros: [anda-ceifante-2, anda-ceifante-3, anda-ceifante-4, anda-ceifante-5, anda-ceifante-6, anda-ceifante-7, anda-ceifante-8], ms: 190 }
opcoes:
  - texto: Não aguenta o peso, e ele manca
    retorno: Ele apoia bem nela. Olhe o que acontece quando ela sai do chão.
  - texto: Não sai do chão, e fica para trás
    retorno: Ela sai, e vai para a frente. Só que por um caminho mais longo.
  - texto: Não dobra, e dá a volta por fora
    certa: true
    retorno: Dura e esticada, ela ficou comprida demais para passar reto.
explica: |
  O pé desenha um semicírculo no chão, como uma foice. É a **marcha ceifante**. O braço do mesmo lado fica
  dobrado junto do corpo.

  A causa é a **espasticidade** de um lado só, em geral de um AVC antigo do lado **oposto** do cérebro.
:::

::: pergunta
titulo: E aqui, o que não se mexe?
texto: Agora os dois lados são iguais. Alguma coisa devia balançar, e está parada.
figura: anda-parkinson-1
filme: { quadros: [anda-parkinson-2, anda-parkinson-3, anda-parkinson-4, anda-parkinson-5, anda-parkinson-6, anda-parkinson-7, anda-parkinson-8], ms: 105 }
opcoes:
  - texto: Os braços
    certa: true
    retorno: Eles ficam dobrados, na frente do corpo, e não acompanham as pernas.
  - texto: Os joelhos
    retorno: Os joelhos dobram, pouco, mas dobram. Suba o olhar.
  - texto: Os pés
    retorno: Os pés andam, em passinhos curtos e rápidos. Suba o olhar.
explica: >-
  O corpo vai em bloco, inclinado para a frente. Os passos são miúdos e se apressam sozinhos. É a **marcha
  parkinsoniana**, e a causa é a **rigidez** dos dois lados.
:::

::: pergunta
titulo: Por que ela sobe tanto o joelho?
texto: Olhe o pé direito dela no ar. Depois olhe o joelho.
figura: anda-escarvante-1
filme: { quadros: [anda-escarvante-2, anda-escarvante-3, anda-escarvante-4, anda-escarvante-5, anda-escarvante-6, anda-escarvante-7, anda-escarvante-8], ms: 150 }
opcoes:
  - texto: O joelho está duro e não desce
    retorno: Ele dobra até mais que o outro. O problema está mais embaixo.
  - texto: O pé dói, e ela foge do chão
    retorno: Quem tem dor no pé pisa rápido e de leve. Ela pisa firme. Olhe a ponta do pé no ar.
  - texto: O pé está caído e ia raspar no chão
    certa: true
    retorno: O joelho sobe para compensar o pé.
explica: >-
  O músculo que levanta o pé está fraco. O calcanhar toca, e a ponta bate logo depois: **dois sons de um pé, um
  do outro**. É a **marcha escarvante**. Procure lesão do **nervo fibular** ou da raiz **L5**.
:::

::: pergunta
titulo: Qual lado está fraco?
texto: Você a vê por trás. Quando o pé **direito** dela sai do chão, o quadril **direito** cai.
figura: anda-anserina-1
filme: { quadros: [anda-anserina-2, anda-anserina-3, anda-anserina-4, anda-anserina-5, anda-anserina-6, anda-anserina-7, anda-anserina-8], ms: 165 }
opcoes:
  - texto: O direito, que é o lado que cai
    retorno: É o que parece. Mas o pé direito está no ar, e quem segura a bacia é a perna que ficou no chão.
  - texto: O esquerdo, que ficou no chão
    certa: true
    retorno: É a perna apoiada que segura a bacia.
  - texto: Nenhum, é só o jeito dela de andar
    retorno: Cada um tem o seu jeito, é verdade. Mas uma bacia firme não cai a cada passo.
explica: >-
  Os músculos do lado do quadril, **glúteos médio e mínimo**, seguram a bacia no apoio. Nela, os dois lados
  falham, um de cada vez, e ela ginga: é a **marcha anserina**. Pense em doença do próprio músculo.
:::

::: compara
titulo: Dois jeitos de andar com os pés afastados
texto: Os dois alargam a base para não cair. Toque em um e no outro. Para onde cada um olha?
estados:
  - nome: Cerebelo doente
    texto: >-
      Olha para a **frente**. Os passos saem desiguais, e o corpo balança para **todos** os lados, como em quem
      bebeu. O corpo sente o chão. O que falta é acertar a medida.
    figura: anda-cerebelar-1
    filme: { quadros: [anda-cerebelar-2, anda-cerebelar-3, anda-cerebelar-4, anda-cerebelar-5, anda-cerebelar-6, anda-cerebelar-7, anda-cerebelar-8], ms: 200 }
  - nome: Pés que não sentem
    texto: >-
      Olha para o **chão**. Joga os pés para a frente, e os calcanhares batem com força. Falta a noção de onde
      os pés estão, e os **olhos** tomam o lugar dela.
    figura: anda-talonante-1
    filme: { quadros: [anda-talonante-2, anda-talonante-3, anda-talonante-4, anda-talonante-5, anda-talonante-6, anda-talonante-7, anda-talonante-8], ms: 180 }
:::

::: pergunta
titulo: A luz do corredor apagou
texto: Quem dos dois passa a cair?
opcoes:
  - texto: Quem olha para a frente
    figura: anda-cerebelar-5
    retorno: Este já balançava com a luz acesa. Os olhos dele não estavam resolvendo o problema.
  - texto: Quem olha para o chão
    figura: anda-talonante-5
    certa: true
    retorno: Os olhos eram a muleta dela.
explica: >-
  Quem não sente os pés **piora muito no escuro**. É a **marcha talonante**, por lesão dos nervos ou da parte de
  trás da medula. Pergunte: “a senhora se desequilibra no banho, de olhos fechados?”
:::

::: pergunta
titulo: Agora é a vez do Ivo
texto: Ele se levanta e anda até a porta. De onde vem o problema?
figura: anda-cerebelar-1
filme: { quadros: [anda-cerebelar-2, anda-cerebelar-3, anda-cerebelar-4, anda-cerebelar-5, anda-cerebelar-6, anda-cerebelar-7, anda-cerebelar-8], ms: 200 }
opcoes:
  - texto: Do cerebelo, mesmo com o dedo acertando o nariz
    certa: true
    retorno: Pés afastados, passos desiguais, balanço para todos os lados.
  - texto: Do labirinto, porque ele se queixou de tontura
    retorno: O labirinto doente puxa sempre para o **mesmo** lado. Ivo balança para todos.
  - texto: Do cansaço, porque ele dormiu mal
    retorno: O cansaço deixa o passo lento. Ele não afasta os pés, nem deixa um passo diferente do outro.
explica: >-
  Começou de repente: pense em **AVC do cerebelo**. A alta fica suspensa. E cuidado: a **tomografia** pode sair
  normal nas primeiras horas. Se ele não consegue andar, um exame normal não o libera.
:::

::: pergunta
titulo: Em quem você não dobra o pescoço?
texto: Agora, as meninges. O teste dobra a cabeça do paciente para a frente. Um destes três não pode passar por ele.
opcoes:
  - texto: Renan, 24 anos, com febre e dor de cabeça
    retorno: É para ele que o teste foi feito.
  - texto: Bruna, 30 anos, que caiu da moto há uma hora
    certa: true
    retorno: Uma vértebra quebrada pode ferir a medula quando o pescoço dobra.
  - texto: Dona Zilda, 80 anos, com o pescoço duro há anos
    retorno: Com ela pode, com jeito. Gire a cabeça também. A artrose prende **todos** os movimentos.
explica: >-
  Depois de um trauma, o pescoço fica **parado** até a coluna ser liberada. Também não dobre se há suspeita de
  tumor ou sangue na parte de trás do crânio: o cerebelo pode descer, apertar o tronco e matar.
:::

::: compara
titulo: O queixo encosta no peito?
texto: Tire o travesseiro. Ponha a mão atrás da cabeça e leve-a para a frente, **sem forçar**.
estados:
  - nome: Nuca livre
    texto: O queixo chega ao peito, sem luta. Escreva assim mesmo, “o queixo encosta no peito”.
    figura: nuca-deitada
    filme: { quadros: [nuca-livre], ms: 900 }
  - nome: Nuca rígida
    texto: >-
      A cabeça trava no começo do caminho, e a pessoa não controla isso. Escreva o que você viu: “o queixo **não**
      encosta no peito”.
    figura: nuca-deitada
    filme: { quadros: [nuca-rigida], ms: 900 }
:::

::: pergunta
titulo: Você só mexeu na cabeça
texto: Este é o Renan. Uma mão segura o peito dele, e a outra dobra o pescoço. O que mais se mexeu?
figura: nuca-deitada
filme: { quadros: [nuca-rigida, brudzinski-1, brudzinski-2, brudzinski-2], ms: 480 }
opcoes:
  - texto: O tronco, que subiu junto com a cabeça
    retorno: A mão no peito está ali para impedir isso. Olhe para a outra ponta do corpo.
  - texto: Os braços, que se dobraram de dor
    retorno: Os braços ficaram no lugar. Olhe mais para baixo.
  - texto: As pernas, que se dobraram sozinhas
    certa: true
    retorno: Ninguém encostou nelas.
explica: |
  É o sinal de **Brudzinski**. Dobrar o pescoço puxa a medula para cima e estica os nervos inflamados. Dobrar
  quadril **e** joelho afrouxa esses nervos, e o corpo faz isso sozinho.
:::

::: pergunta
titulo: A mesma corda, puxada por baixo
texto: >-
  Coxa dobrada em ângulo reto. Agora você tenta esticar o joelho dele, e ele **trava no meio do caminho**. O que
  você puxou?
figura: kernig-dobrada
filme: { quadros: [kernig-meio, kernig-trava, kernig-trava], ms: 480 }
opcoes:
  - texto: O nervo ciático, que puxa a medula para baixo
    certa: true
    retorno: Ele corre por trás do quadril e do joelho, e vai até a medula.
  - texto: A cápsula do joelho, que está inflamada
    retorno: Com a coxa esticada na cama, esse mesmo joelho abre inteiro. O problema não está nele.
  - texto: O músculo da frente da coxa, que está curto
    retorno: O da frente é o que estica o joelho. O que repuxa fica atrás.
explica: >-
  É o sinal de **Kernig**. Por isso a pessoa com meningite gosta de ficar **de lado, toda encolhida**: com tudo
  dobrado, a corda afrouxa. Faça dos dois lados.
:::

::: pergunta
titulo: Nuca livre. Ele pode ir embora?
texto: >-
  Henrique, 45 anos. Há **duas horas**, no meio do almoço, veio a pior dor de cabeça da vida, de uma vez só. Está sem
  febre, e o queixo encosta no peito.
figura: nuca-deitada
filme: { quadros: [nuca-livre], ms: 1100 }
opcoes:
  - texto: Sim, porque sangue nas meninges trava a nuca
    retorno: Trava, mas não na hora. O sangue leva tempo para irritar as meninges.
  - texto: Sim, se um analgésico tirar a dor
    retorno: Dor que melhora com remédio não afasta sangramento. O que conta é **como** ela começou.
  - texto: Não, porque a nuca pode levar até 24 horas para travar
    certa: true
    retorno: Duas horas é cedo demais para confiar na nuca.
explica: >-
  Dor de cabeça que chega ao máximo **de repente** pede **tomografia agora**. Com a meningite é parecido: nuca
  livre **não afasta**. Os sinais valem quando aparecem. Quando faltam, não liberam ninguém.
:::

::: fim
titulo: Ninguém recebe alta sem andar
desfecho: >-
  A ressonância do Ivo mostrou um AVC no cerebelo, e ele ficou internado. Na maca, estava tudo normal. Foram
  dez metros de corredor que mudaram a noite dele.
linhas:
  - "**Antes do nome,** pergunte: os dois lados são iguais?"
  - "**Pés afastados:** quem olha para o chão piora no escuro."
  - "**Nuca livre** não afasta meningite, nem sangramento recente."
:::

::: resumo
linhas:
  - "**Só um lado diferente:** dor, articulação presa, fraqueza ou espasticidade."
  - "**Os dois lados iguais:** rigidez, cerebelo ou pés que não sentem."
  - "**Nuca:** sem travesseiro, sem forçar, nunca depois de trauma. Livre não quer dizer normal."
imagem: marcha-e-sinais-meningeos-1
:::

::: gaveta
titulo: Como examinar a marcha
resumo: Dez metros de corredor, ida e volta
passos:
  - Peça que a pessoa ande pelo menos 5 metros e volte, descalça, com as pernas à vista.
  - "Pergunte primeiro: os dois lados são iguais?"
  - Olhe a distância entre os pés, o passo, a altura do pé, os braços, o tronco e o caminho.
  - Repita na ponta dos pés e nos calcanhares.
  - Peça dez passos em linha, um pé encostado no outro.
  - Escreva o que viu antes de dar um nome.
blocos:
  - "conceito:Duas coisas que só se veem com o paciente fora da maca"
  - "perola:1"
  - "manobra:Exame da marcha e pesquisa dos sinais meníngeos"
  - "checklist:Marcha e sinais meníngeos em 10 passos"
:::

::: gaveta
titulo: "A primeira pergunta: os dois lados são iguais?"
resumo: Ela divide as causas ao meio
pontos:
  - "**Diferentes:** dor, articulação presa ou fraqueza."
  - "**Iguais:** rigidez, cerebelo, pés que não sentem ou doença frontal."
  - "**Espasticidade** pode dar as duas coisas: um lado no AVC, os dois na lesão da medula."
  - No consultório geral, a causa mais comum é a **artrite**.
blocos:
  - "conceito:Quatro origens e uma primeira pergunta"
  - "ilustracao:marcha-e-sinais-meningeos-1"
:::

::: gaveta
titulo: As marchas com nome
resumo: O que se vê e de onde vem
pontos:
  - O nome ajuda a conversar. O que fica no prontuário é a **descrição**.
  - Duas pessoas concordam mais sobre “pés afastados” do que sobre um nome.
blocos:
  - "tabela:As marchas com nome"
  - "conceito:Lendo a tabela: os detalhes que separam marchas parecidas"
:::

::: gaveta
titulo: Marcha ceifante
resumo: A perna dura que dá a volta
pontos:
  - A perna fica esticada, comprida demais, e desenha um semicírculo.
  - O braço do mesmo lado fica dobrado.
  - "**Causa:** espasticidade de um lado, quase sempre por AVC."
  - Braço que balança menos, sozinho, não vale. Muita gente saudável tem.
blocos:
  - "sinal:Marcha ceifante (hemiplégica)"
  - "sinal:Marcha em tesoura"
:::

::: gaveta
titulo: Marcha parkinsoniana
resumo: Em bloco, com passos miúdos
pontos:
  - Corpo inclinado, braços parados, passos que se apressam.
  - A distância entre os pés é **estreita**, e não larga.
  - "**Passos curtos e arrastados** também aparecem em outras doenças e em idosos."
blocos:
  - "sinal:Marcha parkinsoniana"
  - "conceito:Marcha de pequenos passos: uma divergência interna que precisa ser dita"
:::

::: gaveta
titulo: "Fraqueza: escarvante e anserina"
resumo: O pé que cai e o quadril que cai
pontos:
  - "**Escarvante:** o pé cai e o joelho sobe. Nervo fibular, raiz L5 ou polineuropatia."
  - "**Anserina:** o quadril do lado que está no ar cai. Os músculos da bacia falham dos dois lados."
  - "**Trendelenburg:** a mesma coisa de um lado só. O lado fraco é o que **pisa**."
blocos:
  - "sinal:Marcha escarvante"
  - "sinal:Marcha anserina (do pato)"
:::

::: gaveta
titulo: Marcha antálgica
resumo: Quem tem dor foge da perna que dói
pontos:
  - A pessoa sai depressa da perna doente. O passo do lado **bom** fica curto.
  - "**Dor no joelho:** ele vai duro."
  - "**Dor no quadril:** o tronco se inclina para cima do lado que dói, na hora do apoio."
blocos:
  - "sinal:Marcha antálgica (claudicante)"
:::

::: gaveta
titulo: "Quem cambaleia: três origens"
resumo: Cerebelo, pés que não sentem ou labirinto
pontos:
  - "**Cerebelo:** passos desiguais, balança para todos os lados. Já cambaleia de olhos abertos."
  - "**Pés que não sentem:** olha para o chão e bate o calcanhar. Piora muito no escuro."
  - "**Labirinto:** desvia sempre para o **mesmo** lado, o doente."
imagem: fig-48-2
blocos:
  - "sinal:Marcha atáxica cerebelar (do ébrio)"
  - "sinal:Marcha talonante (atáxica sensitiva)"
  - "sinal:Marcha vestibular (em estrela)"
  - "ilustracao:fig-48-2"
  - "pense:1"
:::

::: gaveta
titulo: Andar na linha (marcha em tandem)
resumo: Dez passos, um pé encostado no outro
pontos:
  - Olhos abertos, sem apoio, em linha reta.
  - "**Alterada:** um ou mais passos para o lado."
  - Estreitar os pés mostra o desequilíbrio que a marcha comum esconde.
  - Fique ao lado, pronto para segurar.
blocos:
  - "conceito:Marcha em tandem"
:::

::: gaveta
titulo: Rigidez de nuca
resumo: O queixo encosta no peito?
pontos:
  - Deitado, **sem travesseiro**, a mão atrás da cabeça, sem forçar.
  - "**Escreva:** “o queixo encosta” ou “não encosta no peito”."
  - "**Gire a cabeça também.** A meninge prende a flexão. A artrose prende tudo."
  - "**Não faça** depois de trauma, nem com suspeita de massa na fossa posterior."
  - "**Pode faltar:** nas primeiras 24 horas de um sangramento e no coma profundo."
blocos:
  - "conceito:Rigidez de nuca: a semiotécnica que faltava"
  - "sinal:Rigidez de nuca"
  - "perola:2"
:::

::: gaveta
titulo: Brudzinski e Kernig
resumo: A mesma corda, por cima e por baixo
pontos:
  - "**Brudzinski:** uma mão no peito, a outra dobra o pescoço. Quadris e joelhos dobram sozinhos."
  - "**Kernig:** coxa em ângulo reto, estique o joelho. Ele trava, com dor atrás."
  - Faça a nuca primeiro. Quem já sentiu dor ajuda menos no teste seguinte.
imagem: marcha-e-sinais-meningeos-2
blocos:
  - "conceito:Kernig, Brudzinski e o mecanismo comum"
  - "sinal:Sinal de Brudzinski"
  - "sinal:Sinal de Kernig"
  - "ilustracao:marcha-e-sinais-meningeos-2"
:::

::: gaveta
titulo: Lasègue
resumo: Dor que desce pela perna
pontos:
  - Deitado, levante a perna esticada, sem dobrar o joelho.
  - "**Positivo:** a dor desce pela perna, por volta de 30 graus."
  - "**Dor só nas costas** não conta."
  - Se levantar a perna **boa** faz doer a ruim, o sinal pesa mais.
blocos:
  - "conceito:Lasègue: o sinal radicular vizinho"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos no corredor e na maca
passos:
  - Afastar meningite porque a nuca está livre.
  - Dobrar o pescoço de quem sofreu um trauma.
  - Dizer “nuca rígida” sem girar a cabeça.
  - Confiar na nuca livre poucas horas depois da dor súbita.
  - Achar fraqueza porque um braço balança menos.
  - Dar o nome da marcha antes de descrever.
blocos:
  - "conceito:Seis erros na marcha e nos sinais meníngeos"
  - "relampago:1"
:::

::: gaveta
titulo: O peso dos sinais meníngeos
resumo: Os números, e como ler cada um
nivel: completo
pontos:
  - "**Nuca rígida na dor de cabeça súbita:** aumenta muito a chance de sangramento."
  - "**Nuca livre:** quase não muda a suspeita, nem de meningite, nem de sangue."
  - Um em cada três idosos internados tem o pescoço rígido **sem** meningite.
blocos:
  - "tabela:Frequência dos achados na meningite bacteriana aguda e na hemorragia subaracnóidea"
  - "tabela:Desempenho dos sinais meníngeos"
  - "conceito:Lendo as duas tabelas, e a ressalva de sensibilidade"
  - "conceito:A concordância entre observadores, e por que a técnica explícita importa"
  - "conceito:Acentuação da cefaleia: uma manobra que este guia não ensina"
:::

::: gaveta
titulo: Marcha, demência e quedas
resumo: O que o andar prevê
nivel: completo
pontos:
  - "**Demência com a marcha ruim desde cedo** raramente é Alzheimer."
  - "**Quem para de andar para conversar** cai mais nos meses seguintes."
  - "**Levantar, andar 3 metros e voltar** em menos de 15 segundos fala contra queda."
blocos:
  - "tabela:Marcha na doença de Parkinson, na demência e no risco de queda"
  - "conceito:Lendo a tabela: a marcha como instrumento diagnóstico e prognóstico"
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
