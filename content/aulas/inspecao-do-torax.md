---
topico: aparelho-respiratorio/exame-do-torax/inspecao-do-torax
revisao: pendente
minutos: 9
caso:
  titulo: O homem sentado na maca
  texto: >-
    Homem de 70 anos, fumante desde jovem. Da porta, você o vê com os braços apoiados nos joelhos.
    Ele solta o ar com os lábios quase fechados. Você ainda não encostou nele.
  figura: esforco-sentado
---

::: pergunta
titulo: O que você faz primeiro?
texto: Ele ainda não percebeu que você está olhando.
opcoes:
  - texto: Peço para ele deitar e ausculto
    retorno: A pressa é compreensível. Mas deitado ele respira pior, e você perde a postura que ele mesmo escolheu.
  - texto: Fico mais um minuto só olhando
    certa: true
    retorno: Olhar vem antes de tocar.
  - texto: Pergunto há quanto tempo falta o ar
    retorno: A pergunta é boa e vem já. Só que falar muda a respiração, e este minuto não volta.
explica: |
  Agora ele respira **como respirava antes de você chegar**. Quatro perguntas guiam o olhar.

  Que forma tem o tórax? Como ele se move? **Quanto custa respirar?** O corpo guarda sinal de doença antiga?
:::

::: pergunta
titulo: Por que a pele dele afunda?
texto: De perto, a cada inspiração, a pele afunda em três lugares.
figura: tiragem
marcas:
  - { forma: letra, x: 0.45, y: 0.425, texto: A, rotulo: Fúrcula esternal }
  - { forma: letra, x: 0.72, y: 0.4, texto: B, rotulo: Fossa supraclavicular }
  - { forma: letra, x: 0.42, y: 0.6, texto: C, rotulo: Espaço intercostal }
opcoes:
  - texto: Os músculos do pescoço puxam a pele
    retorno: Eles saltam com o esforço, e você também vai vê-los. Mas eles erguem as costelas. Não afundam a pele entre elas.
  - texto: Ele emagreceu, e as costelas aparecem
    retorno: Em magros, uma tiragem leve nas laterais é normal. Aqui ela pega três lugares, e só na inspiração.
  - texto: O ar não entra bem, e a parede é sugada
    certa: true
    retorno: A parede é sugada para dentro.
explica: >-
  É a **tiragem**. Ele puxa com força, o ar não vem, e a pressão ali dentro cai demais.
  **Onde afunda é onde o ar não chega.**
:::

::: pergunta
titulo: E se a pele afundasse só de um lado?
texto: Outro paciente. A metade direita inteira do tórax afunda. A esquerda, não. Onde está o obstáculo?
opcoes:
  - texto: Na traqueia
    retorno: Ela serve aos dois pulmões. Um aperto ali faria os dois lados afundarem.
  - texto: No brônquio principal direito
    certa: true
    retorno: É ele que serve aquele lado inteiro.
  - texto: Nos brônquios finos dos dois pulmões
    retorno: É o que acontece na asma. Só que aí a tiragem aparece dos dois lados.
explica: O tamanho da área que afunda conta a **altura** do obstáculo. Compare na próxima tela.
:::

::: compara
titulo: Quanto afunda, onde entupiu
estados:
  - nome: Um ponto
    figura: torax-frente
    marcas:
      - { forma: ponto, x: 0.3, y: 0.6, cor: alerta, rotulo: Onde a pele afunda }
    texto: "O obstáculo está no **território logo abaixo**. É o que acontece na atelectasia."
  - nome: Um lado
    figura: torax-frente
    marcas:
      - { forma: ponto, x: 0.36, y: 0.27, cor: alerta, rotulo: Onde a pele afunda }
      - { forma: ponto, x: 0.31, y: 0.43, cor: alerta }
      - { forma: ponto, x: 0.29, y: 0.6, cor: alerta }
    texto: "O obstáculo está no **brônquio principal** daquele lado."
  - nome: Dois lados
    figura: torax-frente
    marcas:
      - { forma: ponto, x: 0.36, y: 0.27, cor: alerta, rotulo: Onde a pele afunda }
      - { forma: ponto, x: 0.31, y: 0.43, cor: alerta }
      - { forma: ponto, x: 0.29, y: 0.6, cor: alerta }
      - { forma: ponto, x: 0.64, y: 0.27, cor: alerta }
      - { forma: ponto, x: 0.69, y: 0.43, cor: alerta }
      - { forma: ponto, x: 0.71, y: 0.6, cor: alerta }
    texto: |
      O obstáculo está **acima da divisão da traqueia**, como um corpo estranho na laringe.

      Ou está espalhado por **todos os brônquios finos**, como na asma.
:::

::: pergunta
titulo: Qual dos três preocupa mais?
texto: Você vê os três da porta da enfermaria.
opcoes:
  - texto: Tórax em tonel, respirando tranquilo
    retorno: O tonel tem fama. Mas ele quase não muda a probabilidade de doença, e aparece em idosos saudáveis.
  - texto: Tórax normal, com o pescoço saltando a cada inspiração
    certa: true
    retorno: O esforço diz o que está acontecendo agora.
  - texto: Peito escavado desde criança
    retorno: Quase sempre é de nascença e não pede pressa. Anote, porque ele muda o lugar do coração.
explica: >-
  **Forma é moldura, esforço é gravidade.** A forma conta o passado da pessoa.
  O pescoço que salta mostra que o diafragma já não dá conta sozinho.
:::

::: compara
titulo: As formas que você vai encontrar
estados:
  - nome: Normal
    figura: forma-normal
    texto: "**Mais largo do que fundo.** É a referência para todas as outras."
  - nome: Tonel
    figura: forma-tonel
    texto: "Quase tão fundo quanto largo, com as costelas na horizontal. Aparece no enfisema e também no idoso **sem** doença."
  - nome: Escavado
    figura: forma-escavada
    texto: "A parte de baixo do esterno afunda. É o tórax **infundibuliforme**, quase sempre de nascença."
  - nome: Pombo
    figura: forma-pombo
    texto: "O esterno vai para a frente. É o tórax **cariniforme**, de nascença ou por raquitismo. Não prejudica o pulmão."
  - nome: Escoliose
    figura: forma-escoliose
    texto: "A coluna curva para o lado e para trás. Leve, é comum. **Acentuada, limita a respiração.**"
:::

::: pergunta
titulo: Suas mãos nas costelas dele. O que você espera?
texto: >-
  Apoie uma mão em cada rebordo costal. No normal, a inspiração **afasta** as mãos.
  O diafragma deste homem está achatado pelo ar preso.
figura: diafragma-achatado
opcoes:
  - texto: Elas se afastam ainda mais
    retorno: Seria assim se o diafragma ainda fosse uma cúpula. Ele empurraria as costelas para fora.
  - texto: Elas se aproximam
    certa: true
    retorno: O diafragma achatado puxa as costelas para dentro.
  - texto: Elas não se movem
    retorno: Ele faz força, e alguma coisa se move. Pense para onde puxa um músculo que já está reto.
explica: >-
  É o **sinal de Hoover**, ou paradoxo costal. Ele aumenta um pouco a probabilidade de doença
  pulmonar obstrutiva (RV 4,2). A ausência dele quase não afasta.
:::

::: pergunta
titulo: Ache o erro do colega
texto: >-
  Outro paciente com falta de ar. O colega procurou o movimento abdominal paradoxal com ele **sentado**.
  Não viu nada e vai anotar "ausente".
opcoes:
  - texto: "Nenhum: sentado, o diafragma trabalha mais"
    retorno: Parece lógico. Mas quem revela o sinal é o peso das vísceras. Sentado, ele some.
  - texto: Faltou pedir uma inspiração com força
    retorno: Fundo ou raso, o sinal continua escondido nesta posição. O que o revela é outra coisa.
  - texto: Faltou deitar o paciente
    certa: true
    retorno: O sinal só aparece com o paciente deitado.
explica: >-
  Deitado, o diafragma fraco vira um pano frouxo. O tórax sobe, e o **abdome afunda**.
  Para negar um sinal, procure-o na posição em que ele aparece.
depois:
  figura: abdome-afunda
  marcas:
    - { forma: ponto, x: 0.555, y: 0.14, cor: alerta, rotulo: O abdome afunda quando o tórax sobe }
:::

::: examina
titulo: De que lado está a doença?
texto: >-
  Na maca ao lado, uma mulher com febre e falta de ar. Olhe as costas dela enquanto respira fundo.
  A barra mostra quanto cada ponto se move.
figura: costas
gesto: olhar
minimo: 3
pontos:
  - { nome: "Em cima, à esquerda", x: 0.38, y: 0.2, forca: 0.75, resposta: Sobe bem. }
  - { nome: "Em cima, à direita", x: 0.62, y: 0.2, forca: 0.72, resposta: Sobe bem. }
  - { nome: "Base esquerda", x: 0.35, y: 0.68, forca: 0.85, resposta: É onde mais se abre. }
  - { nome: "Base direita", x: 0.65, y: 0.68, forca: 0.15, certa: true, resposta: "Quase não se move, e a pele afunda entre as costelas." }
botao: A doença está aqui
perto: Este ponto se move bem. Compare as duas bases e procure a que ficou para trás.
explica: >-
  **O lado que se move menos é o lado doente.** Em muitas pneumonias, essa diferença surge antes
  de a radiografia mudar. Agora a sua ausculta já sabe onde procurar.
depois:
  - { forma: ponto, x: 0.65, y: 0.68, cor: alerta, rotulo: Move-se menos }
  - { forma: ponto, x: 0.35, y: 0.68, cor: ok, rotulo: Move-se bem }
:::

::: pergunta
titulo: Saturação de 85% e nenhum azul
texto: A mesma mulher tem anemia grave. O oxímetro marca 85%, e a língua está rosada. O aparelho errou?
opcoes:
  - texto: "Sim: com 85% ela estaria azul"
    retorno: Com hemoglobina normal, o azul aparece perto disso. Falta olhar o hemograma dela.
  - texto: "Não: falta hemoglobina para o azul aparecer"
    certa: true
    retorno: O azul depende de quantidade, não de porcentagem.
  - texto: "Não, mas sem azul não é grave"
    retorno: É a troca mais perigosa. Quem mostra a gravidade aqui são o esforço e o oxímetro, e não a cor.
explica: >-
  A cor azul surge com cerca de **2,38 g/dL** de hemoglobina sem oxigênio. Quem tem hemoglobina de 8 g/dL
  só chega lá com saturação **perto de 70%**. Língua rosada não garante oxigênio.
:::

::: toque
titulo: Encoste duas unhas iguais. O que você procura?
texto: Toque no lugar que some no baqueteamento digital.
figura: unhas-janela
alvo: { x0: 0.42, y0: 0, x1: 0.58, y1: 0.42 }
zonas:
  - { x0: 0.15, y0: 0.5, x1: 0.85, y1: 1, texto: "Aqui são as articulações dos dedos. Olhe mais para cima, onde as unhas se encostam." }
perto: Quase. Procure o espaço de luz entre as duas unhas.
explica: >-
  É a **janela de Schamroth**, um losango de luz. Quando a ponta do dedo engorda, a janela some.
  Janela ausente aumenta bastante a probabilidade de baqueteamento (RV 8).
depois:
  - { forma: ponto, x: 0.5, y: 0.2, cor: ok, rotulo: Janela em losango }
:::

::: pergunta
titulo: No homem da maca, a janela sumiu. E agora?
figura: unhas-sem-janela
opcoes:
  - texto: "Nada: é efeito do cigarro"
    retorno: O cigarro sozinho não engorda a ponta dos dedos. Mas uma doença que ele causa, sim.
  - texto: Peço exame de fungo da unha
    retorno: O fungo muda a unha. Aqui quem cresceu foi a ponta do dedo, por baixo dela.
  - texto: Peço radiografia de tórax
    certa: true
    retorno: Baqueteamento pede imagem do tórax.
explica: >-
  Em uma série de 350 pessoas com baqueteamento, **80% tinham doença respiratória**.
  Pense em câncer de pulmão, bronquiectasias, abscesso, empiema e fibrose.
:::

::: pergunta
titulo: Ele ficou mais quieto. Melhorou?
texto: Meia hora depois, o pescoço já não salta tanto. Ele está sonolento e responde com uma palavra só.
opcoes:
  - texto: "Sim: o esforço diminuiu"
    retorno: É a leitura mais tentadora. Mas quem melhora fica alerta e fala frases inteiras.
  - texto: "Não: ele está se cansando"
    certa: true
    retorno: Esforço que cai sem melhora é exaustão.
  - texto: "Não sei: ele passou a noite acordado"
    retorno: Pode ter passado. Mas com falta de ar, sonolência é alarme até prova em contrário.
explica: >-
  O músculo cansou, e a respiração pode parar. **Chame ajuda agora** e prepare suporte para respirar.
  Não saia do lado dele.
:::

::: fim
titulo: Só de olhar, você achou a gravidade
desfecho: >-
  A tiragem e a postura mostraram quanto custava respirar. O sinal de Hoover falou de ar preso.
  As unhas pediram a radiografia. E a sonolência chamou a equipe a tempo.
linhas:
  - "**Forma é moldura, esforço é gravidade.**"
  - "**Onde a pele afunda, o ar não chega.** O tamanho da área conta a altura do obstáculo."
  - "**O lado que se move menos é o doente.** E esforço que some com sonolência é emergência."
:::

::: resumo
linhas:
  - "**Primeiro o esforço:** tiragem, pescoço saltando, lábios semicerrados, braços apoiados."
  - "**Depois o lado:** quem se move menos é o doente."
  - "**Por fim, cor e dedos:** língua azul é cianose central. Janela que sumiu pede radiografia."
imagem: fig-20-3
:::

::: gaveta
titulo: Como examinar
resumo: Do parado ao movimento, em oito passos
passos:
  - Paciente sentado, braços soltos. Peça licença e descubra só o necessário.
  - Dê um passo para trás. Olhe de frente, de perfil e por trás.
  - "Parado: forma, coluna, cicatrizes, veias, áreas fundas ou saltadas."
  - "Em movimento: compare os dois lados por várias respirações."
  - Procure a pele que afunda entre as costelas, acima das clavículas, na fúrcula e no epigástrio.
  - "Olhe o pescoço e o rosto: músculos saltando, lábios semicerrados, asas do nariz."
  - "Deite o paciente: a barriga sobe ou afunda na inspiração?"
  - Termine nos lábios, na língua e nas unhas.
blocos:
  - "conceito:Quatro perguntas antes de encostar a mão"
  - "perola:1"
  - "manobra:Inspeção estática e dinâmica do tórax"
  - "checklist:Inspeção do tórax em 10 passos"
:::

::: gaveta
titulo: Linhas e limites do pulmão
resumo: O endereço de cada achado
pontos:
  - "**Frente:** medioesternal, esternal, paraesternal e hemiclavicular."
  - "**Lado:** axilar anterior, média e posterior."
  - "**Costas:** vertebral e escapular."
  - "**Ápice:** cerca de 3 cm acima da clavícula."
  - "**Base na expiração:** 6ª costela na frente, 8ª ao lado, 10ª vértebra torácica atrás. Na inspiração, desce pelo menos dois espaços."
  - "**A ponta da escápula é o começo das bases**, e não o fim."
imagem: inspecao-do-torax-1
blocos:
  - "conceito:Linhas verticais e regiões"
  - "ilustracao:inspecao-do-torax-1"
  - "entendimento:Onde os pulmões realmente estão"
:::

::: gaveta
titulo: Tiragem
resumo: Onde afunda é onde o ar não chega
pontos:
  - "**Onde procurar:** entre as costelas, acima das clavículas, na fúrcula e no epigástrio, sempre na inspiração."
  - "**Um ponto só:** obstáculo no território logo abaixo."
  - "**Um lado inteiro:** brônquio principal daquele lado."
  - "**Os dois lados:** acima da divisão da traqueia, ou todos os brônquios finos."
  - "**Pense em:** corpo estranho, tampão de muco, tumor, laringite, asma, enfisema, atelectasia."
blocos:
  - "sinal:Tiragem"
  - "ilustracao:fig-20-3"
:::

::: gaveta
titulo: Pescoço, lábios e postura
resumo: Outros sinais de que respirar está custando caro
pontos:
  - "**Pescoço saltando:** escalenos e esternocleidomastóideo ajudam o diafragma. Aparece cedo na obstrução."
  - "**Lábios semicerrados:** soltar o ar devagar mantém os brônquios abertos."
  - "**Braços apoiados e corpo inclinado:** o diafragma volta à forma de cúpula e trabalha melhor."
  - "**Tipo de respiração:** sentado, move-se mais o tórax. Deitado, mais o abdome. Quem muda o padrão é a posição, e não o sexo."
blocos:
  - "conceito:Musculatura acessória e lábios semicerrados"
  - "conceito:Tipo respiratório"
:::

::: gaveta
titulo: Movimentos ao contrário
resumo: Sinal de Hoover e abdome paradoxal
pontos:
  - "**Sinal de Hoover:** na inspiração, os rebordos costais se aproximam. O diafragma está achatado pelo ar preso."
  - "**Movimento abdominal paradoxal:** deitado, o tórax sobe e o abdome afunda. O diafragma está fraco dos dois lados."
  - "**Procure o segundo com o paciente deitado.** Sentado, ele some."
imagem: fig-20-6
blocos:
  - "sinal:Sinal de Hoover (paradoxo costal)"
  - "ilustracao:fig-20-5"
  - "sinal:Movimento abdominal paradoxal"
  - "ilustracao:fig-20-6"
  - "relampago:1"
:::

::: gaveta
titulo: Formas do tórax
resumo: Tonel, escavado, de pombo, em sino, com escoliose
pontos:
  - "**Tonel:** quase tão fundo quanto largo. Enfisema, e também idoso sem doença."
  - "**Chato:** pouca profundidade. Pessoas altas e magras."
  - "**Escavado (infundibuliforme):** muda o lugar do coração."
  - "**De pombo (cariniforme):** não prejudica o pulmão."
  - "**Em sino:** parte de baixo larga. Fígado e baço grandes, ascite volumosa."
  - "**Cifoescoliose acentuada:** limita a respiração."
imagem: fig-20-2
blocos:
  - "conceito:O tórax normal e seus desvios"
  - "tabela:Formas do tórax e o que sugerem"
  - "ilustracao:fig-20-2"
:::

::: gaveta
titulo: Cianose
resumo: Olhe a língua, e lembre da hemoglobina
pontos:
  - "**Central:** lábios, língua e boca azuis. O sangue já sai azul do coração."
  - "**Periférica:** só mãos, pés, nariz e orelhas. O sangue fica azul no caminho."
  - "**Depende de quantidade:** cerca de 2,38 g/dL de hemoglobina sem oxigênio."
  - "**No anêmico,** só aparece com saturação muito baixa. A falta de azul não tranquiliza."
blocos:
  - "conceito:Cianose"
  - "entendimento:Por que o paciente anêmico não fica cianótico"
  - "pense:1"
:::

::: gaveta
titulo: Baqueteamento digital
resumo: A janela entre as unhas some
pontos:
  - "**Teste de Schamroth:** encoste as unhas de dois dedos iguais. Deve sobrar um losango de luz."
  - "**Sem losango:** é baqueteamento até prova em contrário. Peça radiografia de tórax."
  - "**Pense em:** câncer de pulmão, bronquiectasias, abscesso, empiema, fibrose, endocardite, cirrose e forma hereditária."
imagem: fig-20-4
blocos:
  - "sinal:Baqueteamento digital (hipocratismo digital)"
  - "ilustracao:fig-20-4"
:::

::: gaveta
titulo: Erros comuns
resumo: Cinco jeitos de perder o achado
passos:
  - Olhar só de frente. As costas mostram melhor a diferença entre os lados.
  - Olhar a forma e esquecer o esforço.
  - Concluir doença obstrutiva a partir do tórax em tonel.
  - Procurar o abdome paradoxal com o paciente sentado.
  - Tranquilizar-se porque não há cianose.
blocos:
  - "conceito:Cinco erros que custam achados"
  - "perola:2"
:::

::: gaveta
titulo: Achados de um lado só
resumo: Lemos Torres, Ramond, retrações e abaulamentos
nivel: completo
pontos:
  - "**Lemos Torres:** na expiração, os espaços entre as costelas ficam saltados de um lado. Sugere derrame pleural."
  - "**Ramond:** músculos ao lado da coluna duros de um lado só. Sugere pleura inflamada."
  - "**Lado encolhido:** sequela de tuberculose ou atelectasia antiga."
  - "**Traqueia fora do meio:** fibrose e atelectasia puxam. Derrame grande empurra."
blocos:
  - "conceito:Assimetrias localizadas"
  - "sinal:Sinal de Ramond"
  - "sinal:Sinal de Lemos Torres"
:::

::: gaveta
titulo: Quanto vale cada sinal
resumo: Os números do tonel, do esforço e dos paradoxos
nivel: completo
pontos:
  - "**Tonel:** quase não muda a probabilidade de doença obstrutiva (RV 1,5)."
  - "**Pescoço saltando:** aumenta um pouco (RV 3,3)."
  - "**Lábios semicerrados:** aumentam um pouco (RV 2,7)."
  - "**A falta deles quase não afasta,** porque a doença leve não os mostra."
blocos:
  - "conceito:Tórax em tonel: o que a evidência sustenta"
  - "conceito:O que o esforço respiratório prediz"
  - "conceito:Paradoxo costal, respiração assíncrona e movimento abdominal paradoxal"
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
