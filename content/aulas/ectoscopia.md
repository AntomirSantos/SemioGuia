---
topico: exame-fisico-geral/avaliacao-geral/ectoscopia
revisao: pendente
minutos: 8
caso:
  titulo: "\"Atitude ortopneica\""
  texto: "Leito 9. A paciente está sentada na beira da cama, com o tronco para a frente. O interno olhou da porta e já escreveu: \"atitude ortopneica, sugere causa cardíaca\"."
  figura: atitude-sentada
---

::: pergunta
titulo: O registro dele está pronto?
figura: atitude-sentada
opcoes:
  - texto: "Sim. A posição fala por si"
    retorno: "A posição só fala quando tem um motivo. Sem perguntar, ele está adivinhando."
  - texto: "Não. Falta perguntar por que ela está assim"
    retorno: "Isso. Cinco segundos de pergunta separam um sinal de um costume."
    certa: true
  - texto: "Quase. Falta contar a frequência cardíaca"
    retorno: "A frequência ajuda depois. Antes, é preciso saber se a posição alivia alguma coisa."
explica: "Uma posição só vale como sinal se **alivia** algo, ou se a pessoa **não a escolheu**. A pergunta certa é: \"melhora alguma coisa quando fica assim?\""
:::

::: pergunta
titulo: "Dez segundos na porta. Quem você atende primeiro?"
opcoes:
  - figura: rosto-mixedema
    texto: Rosto inchado e apático
    retorno: "Este rosto muda em meses. Precisa de exame, mas não corre risco nos próximos minutos."
  - figura: rosto-hipocratico
    texto: Olhos fundos e parados
    retorno: "Isso. Olhos fundos e parados, nariz fino, pele cinzenta. Este rosto muda o ritmo do exame."
    certa: true
  - figura: rosto-cushing
    texto: Rosto redondo e corado
    retorno: "Rosto redondo e corado se forma em semanas. Ele tem uma história a contar, sem pressa."
  - figura: rosto-normal
    texto: Rosto sem alterações
    retorno: "Aqui não há nada fora do comum. Ele pode esperar a sua vez."
explica: "É a **fácies hipocrática**, o rosto da doença grave avançada. Chame ajuda e veja **primeiro o que está piorando**. O resto do exame fica para depois."
:::

::: pergunta
titulo: Qual anotação ajuda mais o próximo médico?
opcoes:
  - texto: "\"Mau estado geral\""
    retorno: "O adjetivo sozinho não basta. Dois médicos diante do mesmo paciente muitas vezes discordam dele."
  - texto: "\"Paciente caída, com cara de doente\""
    retorno: "Dá uma ideia, mas cada um imagina uma coisa. Falta dizer o que você viu."
  - texto: "\"Mau estado geral: emagrecida, suando, não senta sem ajuda\""
    retorno: "Isso. O adjetivo comunica, e a descrição sustenta."
    certa: true
explica: "Bom, regular ou mau estado geral, **sempre com a prova ao lado**. Assim, amanhã alguém consegue dizer se ela melhorou ou piorou."
:::

::: ordena
titulo: "A escada da consciência. Qual vem primeiro?"
texto: Toque na ordem, do mais acordado ao mais profundo.
itens:
  - texto: "Acordado, mas meio desligado"
  - texto: "Dorme, acorda fácil e volta a dormir"
    cedo: "Este já dorme. Existe um degrau antes, em que a pessoa ainda está acordada."
  - texto: "Só acorda com estímulo forte"
    cedo: "Aqui chamar já não adianta. Procure antes quem ainda responde à sua voz."
  - texto: Não acorda com nada
    cedo: "Este é o último degrau. Procure alguém que ainda responde a algum estímulo."
explica: "São **obnubilação, sonolência, torpor e coma**. Na **confusão**, a pessoa está desatenta, lenta e perdida no tempo. O que mais importa é o rumo: descer um degrau entre duas visitas é urgência."
:::

::: pergunta
titulo: "Você chama, e nada. Aperta a unha, e ele geme. Sozinho, mexe o braço. Que degrau é?"
opcoes:
  - texto: Sonolência
    retorno: "Quem está sonolento acorda quando você chama. Ele só respondeu ao aperto."
  - texto: Torpor
    retorno: "Isso. Precisa de estímulo forte, mas ainda se mexe sozinho."
    certa: true
  - texto: Coma
    retorno: "No coma, não há resposta ao estímulo forte nem movimento próprio. Ele ainda tem os dois."
explica: "Fale. Fale alto. Toque. Só no fim use um estímulo doloroso leve. Registre o **menor estímulo que funcionou**."
:::

::: pergunta
titulo: "\"Como muito e emagreci 8 quilos.\" Qual destes rostos é o dela?"
opcoes:
  - figura: rosto-mixedema
    texto: Mixedematosa
    retorno: "Aqui as pálpebras pesam e o ar é apático. É o oposto: a tireoide trabalha de menos."
  - figura: rosto-acromegalia
    texto: Acromegálica
    retorno: "Aqui cresceram o nariz, os lábios e o queixo. É excesso de hormônio do crescimento."
  - figura: rosto-basedow
    texto: Basedowiana
    retorno: "Isso. Olhos salientes, pálpebras muito abertas, ar de espanto."
    certa: true
  - figura: rosto-cushing
    texto: Cushingoide
    retorno: "Rosto redondo e corado é excesso de cortisol. Nele, a pessoa costuma ganhar peso."
explica: "É o rosto do **hipertireoidismo**. O espanto vem da pálpebra, que fica puxada para cima. Agora procure tremor fino, pele quente e úmida e pulso rápido."
:::

::: pergunta
titulo: "\"De manhã acordo assim. À tarde, desincha.\" Que órgão você investiga?"
figura: rosto-renal
opcoes:
  - texto: O coração
    retorno: "O inchaço do coração desce com o peso. Ele aparece nos pés e piora no fim do dia."
  - texto: O rim
    retorno: "Isso. Inchaço que amanhece no rosto fala de rim."
    certa: true
  - texto: A tireoide
    retorno: "A tireoide lenta também engrossa as pálpebras. Mas o rosto não melhora à tarde."
explica: "É a **fácies renal**: pálpebras inchadas e palidez, piores de manhã. Meça a pressão, procure edema nas pernas e peça um exame de urina."
:::

::: pergunta
titulo: "Rosto de lua cheia. Qual é a primeira pergunta?"
figura: rosto-cushing
opcoes:
  - texto: "\"Usa ou usou corticoide?\""
    retorno: "Isso. A causa mais comum está na caixa de remédios."
    certa: true
  - texto: "\"Alguém na família é assim?\""
    retorno: "A família explica um traço de nascença. Este rosto apareceu depois, com as bochechas vermelhas."
  - texto: "\"Comeu muito sal ontem?\""
    retorno: "O inchaço do sal passa em um ou dois dias. Este rosto leva semanas para se formar."
explica: "Rosto redondo e corado aponta **excesso de cortisol**. Pergunte por comprimido, injeção, pomada e bombinha. Só depois pense em exame de hormônio."
:::

::: compara
titulo: Cinco rostos que se reconhecem da porta
estados:
  - nome: Acromegalia
    figura: rosto-acromegalia
    texto: "Nariz, lábios e queixo **crescem** aos poucos. É excesso de hormônio do crescimento no adulto."
  - nome: Parkinson
    figura: rosto-parkinson
    texto: "O rosto **para**. Olhar fixo, testa enrugada. Veja também se os braços balançam quando ele anda."
  - nome: Esclerodermia
    figura: rosto-esclerodermia
    texto: "A pele fica **dura e presa**, e os lábios, repuxados. É a esclerose sistêmica."
  - nome: Hanseníase
    figura: rosto-leonino
    texto: "Pele grossa, com nódulos. A **sobrancelha cai**. É a fácies leonina."
  - nome: Adenoide
    figura: rosto-adenoide
    texto: "**Boca sempre aberta.** O nariz está entupido há muito tempo. Olhe a garganta e os ouvidos."
:::

::: pergunta
titulo: "\"Ele sempre foi assim\", diz a esposa. O que você pede?"
figura: rosto-acromegalia
opcoes:
  - texto: Uma foto antiga de documento
    retorno: "Isso. A foto mostra em um minuto o que a convivência escondeu."
    certa: true
  - texto: Uma ressonância da cabeça
    retorno: "Pode chegar a hora dela. Antes, confirme que o rosto mudou de verdade."
  - texto: "Nada. Se é de família, é normal"
    retorno: "Pode ser. Mas quem convive não percebe a mudança lenta. Vale conferir."
explica: "Compare a foto e olhe pais e irmãos. E se nenhum padrão servir, escreva **fácies atípica**. A maioria das pessoas não tem fácies nenhuma."
:::

::: compara
titulo: Posições que têm motivo
estados:
  - nome: Sentada
    figura: atitude-sentada
    texto: "**Ortopneica.** Deitada, falta o ar. Pense em coração, asma ou barriga cheia de líquido."
  - nome: De joelhos
    figura: atitude-joelhos
    texto: "**Genupeitoral.** Assim o coração enche melhor. Pense em líquido em volta dele, o derrame pericárdico."
  - nome: De cócoras
    figura: atitude-cocoras
    texto: "A criança **para de brincar, se agacha e melhora**. Pense em doença do coração de nascença, com lábios azuis."
  - nome: Em arco
    figura: atitude-arco
    texto: "**Opistótono.** Aqui não há escolha: os músculos travaram. Pense em tétano e em meningite."
:::

::: pergunta
titulo: "Em qual destes corpos o coração fica mais deitado?"
opcoes:
  - figura: biotipo-longo
    texto: Longilíneo
    retorno: "No corpo comprido é o contrário: o coração fica em pé, perto do meio."
  - figura: biotipo-medio
    texto: Mediolíneo
    retorno: "Aqui ele fica inclinado, no meio do caminho entre os outros dois."
  - figura: biotipo-largo
    texto: Brevilíneo
    retorno: "Isso. No corpo curto e largo, o coração deita."
    certa: true
explica: "O **biotipo** serve para você saber onde pôr a mão. No brevilíneo, a ponta do coração vai para cima e para fora. No longilíneo, para baixo e para dentro."
:::

::: pergunta
titulo: "Passos curtos, corpo para a frente, braços parados. E ele acelera sem querer. O que você escreve?"
opcoes:
  - texto: "\"Marcha senil\""
    retorno: "Muita gente bem idosa anda sem nada disso. Esse nome só vale depois de afastar doença."
  - texto: "\"Marcha propulsiva, sugere Parkinson\""
    retorno: "Isso. Você descreveu primeiro, e o nome veio depois."
    certa: true
  - texto: "\"Marcha ceifante, sugere AVC\""
    retorno: "Na ceifante, uma perna só desenha um semicírculo no chão. Aqui os dois lados fazem igual."
explica: "Peça **5 metros**, ida e volta, com as pernas à mostra. Olhe a largura da base, o tamanho do passo, os braços e a diferença entre os lados."
:::

::: pergunta
titulo: "Volte ao leito 9. Se ela disser \"deitada, me falta o ar\", o que você faz?"
figura: atitude-sentada
opcoes:
  - texto: Peço que ela deite para eu confirmar
    retorno: "Deitar pode piorar muito a falta de ar. Dá para examinar tudo com ela sentada."
  - texto: "Olho a jugular e ouço o coração e as bases dos pulmões"
    retorno: "Isso. A posição levantou a suspeita, e o exame agora confirma."
    certa: true
  - texto: Anoto e volto na visita da tarde
    retorno: "Falta de ar que não deixa deitar não espera até a tarde."
explica: "Aí é **ortopneia** de verdade. Jugular cheia, terceira bulha e estertores nas bases apontam insuficiência cardíaca. Meça a saturação e comece a tratar ali mesmo, com ela sentada."
:::

::: fim
titulo: A pergunta de cinco segundos
desfecho: "\"Não, doutor. É que assim eu vejo melhor o celular.\" O interno riscou a frase. No leito 4, a mesma pergunta teve outra resposta, e ali havia mesmo um coração falhando."
linhas:
  - "**Dez segundos na porta:** respiração, cor, expressão, posição, mãos."
  - "**Adjetivo com prova.** \"Mau estado geral\" sozinho não diz nada."
  - "**Posição só é sinal** quando alivia algo ou quando a pessoa não a escolheu."
:::

::: resumo
linhas:
  - "**Da porta:** estado geral, consciência, rosto, posição, corpo, marcha."
  - "**Rosto:** a maioria é atípica. Na dúvida, peça uma foto antiga."
  - "**Posição:** pergunte se alivia alguma coisa. Se não alivia, é costume."
imagem: fig-08-4
:::

::: gaveta
titulo: O exame da porta
resumo: O que olhar antes de encostar
passos:
  - "Olhe por dez segundos: respiração, cor, expressão, posição, mãos."
  - "Escreva o estado geral com a prova ao lado."
  - "Fale com ele e avalie a consciência e a fala."
  - Olhe o rosto de frente e de lado.
  - "Pergunte se a posição alivia alguma coisa."
  - "De pé: postura e tipo de corpo."
  - "Andando: 5 metros, ida e volta."
blocos:
  - "conceito:O exame que começa antes da primeira manobra"
  - "tabela:Os blocos da ectoscopia"
  - "manobra:Ectoscopia sistematizada"
  - "checklist:Ectoscopia em 10 passos"
  - "perola:3"
:::

::: gaveta
titulo: Estado geral
resumo: Bom, regular ou mau, com a prova
pontos:
  - "**Escreva o que viu:** emagrecido, suando, não senta sem ajuda."
  - "**Serve de alerta:** estado geral ruim sem explicação pede investigação."
  - "**Bom estado geral** em doença grave indica boa reserva."
blocos:
  - "entendimento:Bom, regular ou mau estado geral"
:::

::: gaveta
titulo: Nível de consciência
resumo: Do acordado ao coma
pontos:
  - "**Obnubilação:** acordado, com o alerta um pouco baixo."
  - "**Sonolência:** acorda fácil e volta a dormir."
  - "**Confusão:** desatento, lento, perdido no tempo e no espaço."
  - "**Torpor:** só acorda com estímulo forte. Ainda se mexe sozinho."
  - "**Coma:** não acorda e não se mexe sozinho."
blocos:
  - "conceito:Uma escada entre a vigília e o coma"
  - "tabela:Graus de comprometimento do nível de consciência"
  - "pense:1"
  - "perola:1"
:::

::: gaveta
titulo: A fala
resumo: Garganta, músculo ou cérebro
pontos:
  - "**Disfonia:** voz rouca ou sumida. O problema está na garganta."
  - "**Disartria:** voz arrastada ou monótona. Está nos músculos da fala ou no comando deles."
  - "**Disfasia:** não entende ou não acha as palavras. Está no cérebro."
blocos:
  - "conceito:A fala entra no exame sem manobra"
:::

::: gaveta
titulo: "Rostos: rim, tireoide e gravidade"
resumo: Hipocrática, renal, basedowiana, mixedematosa
pontos:
  - "**Hipocrática:** olhos fundos e parados, nariz fino. Aja primeiro."
  - "**Renal:** pálpebras inchadas e palidez, piores de manhã."
  - "**Basedowiana:** olhos salientes, ar de espanto. Tireoide demais."
  - "**Mixedematosa:** pálpebras pesadas, ar apático. Tireoide de menos."
imagem: fig-08-1
blocos:
  - "conceito:Quando o rosto adianta o diagnóstico"
  - "tabela:Fácies típicas"
  - "ilustracao:fig-08-1"
  - "sinal:Fácies hipocrática"
  - "sinal:Fácies renal (nefrótica)"
  - "sinal:Fácies basedowiana"
  - "sinal:Fácies mixedematosa"
:::

::: gaveta
titulo: "Rostos: hormônio, nervo e pele"
resumo: Cushingoide, acromegálica, parkinsoniana, esclerodérmica
pontos:
  - "**Cushingoide:** redondo e corado. Pergunte por corticoide."
  - "**Acromegálica:** nariz, lábios e queixo crescidos. Peça foto antiga."
  - "**Parkinsoniana:** rosto parado, olhar fixo."
  - "**Esclerodérmica:** pele dura, lábios repuxados."
imagem: fig-08-2
blocos:
  - "ilustracao:fig-08-2"
  - "sinal:Fácies cushingoide (lua cheia)"
  - "sinal:Fácies acromegálica"
  - "sinal:Fácies parkinsoniana"
  - "sinal:Fácies esclerodérmica"
:::

::: gaveta
titulo: "Rostos: criança e hanseníase"
resumo: Adenoidiana e leonina
pontos:
  - "**Adenoidiana:** boca sempre aberta, nariz fino."
  - "**Leonina:** pele grossa com nódulos, sobrancelhas caídas."
imagem: fig-08-3
blocos:
  - "ilustracao:fig-08-3"
  - "sinal:Fácies adenoidiana"
  - "sinal:Fácies leonina"
:::

::: gaveta
titulo: Posição no leito
resumo: "Pergunte: melhora alguma coisa assim?"
pontos:
  - "**Sentada:** insuficiência cardíaca, asma, ascite volumosa."
  - "**De joelhos:** derrame pericárdico."
  - "**De cócoras:** tetralogia de Fallot."
  - "**Sobre o lado que dói:** dor da pleura."
  - "**Em arco:** tétano, meningite. Não é escolha."
blocos:
  - "conceito:A posição que o paciente escolhe"
  - "tabela:Atitudes voluntárias e o que sugerem"
  - "conceito:Atitudes involuntárias"
  - "ilustracao:fig-08-4"
:::

::: gaveta
titulo: Tipo de corpo
resumo: O biotipo mostra onde pôr a mão
pontos:
  - "**Brevilíneo:** curto e largo. Coração deitado, ponta mais para cima e para fora."
  - "**Mediolíneo:** proporções do meio."
  - "**Longilíneo:** comprido e fino. Coração em pé, ponta mais para baixo e para dentro."
imagem: fig-08-5
blocos:
  - "conceito:Três formas de corpo, três anatomias"
  - "tabela:Os três biotipos"
  - "ilustracao:fig-08-5"
  - "perola:2"
:::

::: gaveta
titulo: Marcha
resumo: Descreva antes de dar nome
pontos:
  - "**Peça:** 5 metros, ida e volta, com as pernas à mostra."
  - "**Olhe:** largura da base, tamanho do passo, braços, lados."
  - "**Marcha senil:** só depois de afastar doença."
blocos:
  - "conceito:A marcha como moldura"
  - "tabela:Marchas com nome"
  - "conceito:Marcha senil: um rótulo que exige exclusão"
:::

::: gaveta
titulo: O que costuma enganar
resumo: Cinco erros e um caso rápido
pontos:
  - "**Adjetivo sem descrição.** Ninguém sabe o que você viu."
  - "**Inventar uma fácies.** \"Atípica\" é uma resposta boa."
  - "**Dar valor a um costume.** Pergunte por que está assim."
blocos:
  - "conceito:Cinco erros que esvaziam a ectoscopia"
  - "relampago:1"
:::

::: gaveta
titulo: Postura e movimentos
resumo: Coluna, tremores e outros movimentos
nivel: completo
pontos:
  - "**Cifose:** coluna curvada para a frente. **Escoliose:** para o lado."
  - "**Movimento involuntário:** aparece em repouso ou na ação? É rítmico?"
blocos:
  - "conceito:Postura de pé e curvaturas da coluna"
  - "conceito:Movimentos involuntários"
:::

::: gaveta
titulo: Rostos menos comuns
resumo: Miastenia, paralisia facial e outros
nivel: completo
blocos:
  - "conceito:Fácies menos frequentes"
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
