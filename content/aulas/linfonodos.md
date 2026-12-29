---
topico: exame-fisico-geral/avaliacao-geral/linfonodos
revisao: pendente
minutos: 7
caso:
  titulo: "\"É só uma íngua\""
  texto: "Mulher de 46 anos. Há dois meses, sentiu um caroço no pescoço. \"Não dói, doutor, é só uma íngua.\" Nesse tempo, emagreceu 6 quilos sem fazer dieta."
  figura: palpar-pescoco
---

::: examina
titulo: Sinta o pescoço dela. Onde está o que preocupa?
texto: Toque nos pontos e compare. Depois, responda com o último que tocou.
figura: pescoco-examinar
figuraDepois: pescoco-linfonodos
gesto: sentir
pontos:
  - nome: Atrás da cabeça
    x: 0.64
    y: 0.5
    resposta: "Nada. A pele desliza lisa sobre o osso."
    retorno: "Aqui não há nada para sentir. Continue descendo pelo pescoço."
  - nome: Na frente da orelha
    x: 0.39
    y: 0.45
    resposta: "Nada. Só o osso da mandíbula, que se mexe quando ela abre a boca."
    retorno: "Aqui há só a articulação da mandíbula. Continue procurando."
  - nome: Embaixo da mandíbula
    x: 0.3
    y: 0.655
    resposta: "Dois carocinhos de meio centímetro, elásticos como borracha. Escorregam debaixo do dedo."
    retorno: "Pequenos, elásticos e soltos são comuns em gente sadia, ainda mais perto da boca."
  - nome: No meio do pescoço
    x: 0.48
    y: 0.605
    resposta: "Um carocinho de meio centímetro, elástico e solto."
    retorno: "Este é pequeno e escorrega. Há outro, mais embaixo, que não se mexe."
  - nome: Acima da clavícula
    x: 0.485
    y: 0.79
    resposta: "Um caroço de 3 cm, duro como pedra. Você empurra, e ele não sai do lugar."
    certa: true
minimo: 4
botao: É este que preocupa
perto: "Compare três coisas: o tamanho, a dureza e se ele se mexe."
explica: "Grande, duro e preso, **acima da clavícula**. Para sentir melhor ali, peça que ela faça força com a boca fechada: o espaço sobe em direção ao seu dedo."
:::

::: pergunta
titulo: "É do lado esquerdo. De onde vem a linfa que passa ali?"
figura: ducto-toracico
opcoes:
  - texto: Só do braço esquerdo
    retorno: "O braço também passa por ali. Mas siga o tubo amarelo: ele vem de bem mais longe."
  - texto: Só da garganta
    retorno: "A garganta drena para linfonodos mais acima, ao longo do pescoço."
  - texto: "Também da barriga e da pelve"
    retorno: "Isso. O tubo amarelo sobe de lá e deságua bem ali."
    certa: true
explica: "O tubo é o **ducto torácico**. Um tumor do estômago ou do ovário pode aparecer **primeiro no pescoço**. Do lado direito, pense em tórax. Mas não feche: quando o tumor vem da barriga, 1 em cada 4 vezes o caroço está à direita."
:::

::: compara
titulo: O mesmo gesto, duas respostas
estados:
  - nome: Solto
    figura: linfonodo-movel
    texto: "Você empurra, e ele **escorrega**. É o esperado: separado, elástico, sem dor, de até 1 cm."
  - nome: Preso
    figura: linfonodo-fixo
    texto: "Você empurra, e ele **não sai do lugar**. A doença rompeu a cápsula e grudou nos vizinhos."
:::

::: pergunta
titulo: Qual destes achados mais aumenta a suspeita de câncer?
opcoes:
  - texto: Estar preso
    retorno: "Isso. É o achado de maior peso no exame."
    certa: true
  - texto: Doer ao toque
    retorno: "A dor fala contra, mas só um pouco. Um tumor que sangra por dentro também dói."
  - texto: Haver linfonodos em vários lugares
    retorno: "Parece grave, mas a mononucleose faz igual. Nos estudos, isso não separou os casos."
explica: "**Preso**, duro, com 3 cm ou mais, acima da clavícula. Some a idade acima de 40 anos e a perda de peso. Ela tem **tudo isso**."
:::

::: pergunta
titulo: "Estudante de 20 anos, garganta inflamada há três dias e uma íngua de 1,5 cm, solta e dolorida. A mãe quer biópsia. E você?"
opcoes:
  - texto: "Encaminho para biópsia sem demora"
    retorno: "Três dias é tempo de infecção. E a causa está logo ao lado: a garganta."
  - texto: "Trato a garganta e examino de novo em algumas semanas"
    retorno: "Isso. O tempo vai confirmar o que o toque já sugere."
    certa: true
  - texto: "Digo que não é nada e que não precisa voltar"
    retorno: "Provavelmente não é nada mesmo. Mas, se ela crescer ou não sumir, a história muda. Marque o retorno."
explica: "Três perguntas resolvem quase tudo: **há quanto tempo, de onde vem e como é ao toque**. Dias a semanas falam de infecção. Semanas a meses pedem investigação."
:::

::: pergunta
titulo: "No posto de saúde, de cada 100 pessoas com íngua, quantas têm câncer?"
opcoes:
  - texto: Cerca de 1
    retorno: "Isso. Quase todas somem sozinhas ou têm uma infecção por perto."
    certa: true
  - texto: Cerca de 20
    retorno: "Esse é o número do ambulatório especializado, para onde vão as que não melhoraram."
  - texto: Cerca de 50
    retorno: "É bem menos. Se fosse assim, toda dor de garganta pediria biópsia."
explica: "O mesmo caroço vale diferente conforme **onde você atende**. No posto, cerca de 1 em 100. No ambulatório de casos que não melhoram, cerca de 1 em 5."
:::

::: pergunta
titulo: "Como os dedos se movem para achar um linfonodo pequeno?"
figura: palpar-pescoco
opcoes:
  - texto: "Apertam em pinça, como num músculo"
    retorno: "Na pinça, o pequeno escapa, e a barriga do músculo parece um caroço."
  - texto: "Batem de leve, como na percussão"
    retorno: "Bater serve para ouvir. Aqui você quer sentir o relevo."
  - texto: "Deslizam a pele sobre algo firme"
    retorno: "Isso. Entre o dedo e o fundo firme, o linfonodo aparece."
    certa: true
explica: "Use a polpa de três dedos, em **círculos curtos**, contra um osso ou um músculo. No pescoço, fique **atrás** da pessoa, com a cabeça dela um pouco para a frente, e compare os dois lados."
:::

::: pergunta
titulo: Por que o médico segura o braço dele?
figura: palpar-axila
opcoes:
  - texto: Para contar o pulso ao mesmo tempo
    retorno: "Uma coisa de cada vez. A mão que segura tem outro motivo."
  - texto: Para o músculo relaxar
    retorno: "Isso. Com o braço apoiado, o peitoral amolece e os dedos entram."
    certa: true
  - texto: Para esticar a pele da axila
    retorno: "Pele esticada fecha o caminho. Aqui você quer tudo frouxo."
explica: "Se ele sustenta o próprio braço, o músculo endurece e **esconde tudo**. Com a outra mão em garra, suba até o fundo da axila e desça deslizando contra as costelas."
:::

::: toque
titulo: "Ferida no dedo mínimo direito dele. Que linfonodo recebe essa linfa primeiro?"
texto: Toque nele.
figura: tronco-examinar
figuraDepois: tronco-linfonodos
alvo: { x: 0.25, y: 0.625, raio: 0.09 }
zonas:
  - { x0: 0.64, y0: 0.55, x1: 0.88, y1: 0.72, texto: "O lugar é esse, mas do lado esquerdo dele. A ferida está no direito, que fica à sua esquerda." }
  - { x0: 0.2, y0: 0.45, x1: 0.8, y1: 0.56, texto: "A axila recebe depois. Há uma parada antes, mais perto da mão." }
  - { x0: 0.2, y0: 0.3, x1: 0.8, y1: 0.45, texto: "Aqui é o fim do caminho. Comece pela parada mais perto da ferida." }
  - { x0: 0.25, y0: 0.8, x1: 0.75, y1: 1, texto: "A virilha recebe a linfa da perna. A ferida está na mão." }
perto: "Siga o braço a partir da mão, até encontrar o primeiro linfonodo."
explica: "São os **epitrocleanos**, 2 a 3 cm acima da ponta de dentro do cotovelo. Em gente sadia, quase nunca se sente algo ali. Aumentados dos **dois lados**, pense em mononucleose, sarcoidose e linfoma."
:::

::: pergunta
titulo: "Caroço na virilha. O que conferir antes de chamar de linfonodo?"
opcoes:
  - texto: Se ele pulsa e se muda com a tosse
    retorno: "Isso. Você precisa afastar um vaso e uma alça de intestino."
    certa: true
  - texto: Se existe outro igual do outro lado
    retorno: "Comparar ajuda sempre. Só que não evita o engano perigoso deste lugar."
  - texto: Se a pele por cima está vermelha
    retorno: "Pele vermelha sugere inflamação. Falta saber se aquilo é mesmo um linfonodo."
explica: "**Pulsa?** Pode ser aneurisma. **Cresce com a tosse?** É hérnia. Já um linfonodo pequeno e solto na virilha é comum em gente sadia, pelas feridas repetidas do pé e da perna."
:::

::: pergunta
titulo: "Volte à primeira paciente: 3 cm, duro, preso, acima da clavícula. O que fazer?"
figura: palpar-pescoco
opcoes:
  - texto: Antibiótico por dez dias e reavaliar
    retorno: "Dois meses e um caroço preso não combinam com infecção comum. O antibiótico só atrasa."
  - texto: Esperar três meses para ver se cresce
    retorno: "Ele já é grande, duro e preso. Esperar aqui rouba tempo de tratamento."
  - texto: "Procurar a origem agora e encaminhar para biópsia"
    retorno: "Isso. Um linfonodo assim se investiga sem demora, doa ou não."
    certa: true
explica: "Examine **mamas, tórax, barriga e pelve**, peça imagem e marque a **biópsia**. Conte a ela o que você procura e por quê, sem prometer e sem assustar."
:::

::: fim
titulo: Não era só uma íngua
desfecho: "A biópsia mostrou uma doença que tinha começado no ovário. Ela não sentia nada na barriga. O tratamento começou no mesmo mês, porque alguém examinou acima da clavícula."
linhas:
  - "**Três perguntas:** há quanto tempo, de onde vem, como é ao toque."
  - "**Alarme:** preso, duro, grande ou acima da clavícula."
  - "**Dias a semanas:** trate a causa e reavalie. **Semanas a meses:** investigue."
:::

::: resumo
linhas:
  - "**Pergunte:** há quanto tempo, de onde vem a linfa, como é ao toque."
  - "**Normal:** separado, solto, elástico, sem dor, de até 1 cm."
  - "**Alarme:** preso, duro, 3 cm ou mais, acima da clavícula."
imagem: linfonodos-1
:::

::: gaveta
titulo: Como palpar
resumo: Deslizar contra algo firme
passos:
  - "**Pescoço:** fique atrás da pessoa. Polpa dos dedos em círculos curtos, dos dois lados."
  - "**Acima da clavícula:** peça que faça força com a boca fechada."
  - "**Axila:** segure o braço dela. Suba com a mão em garra e deslize contra as costelas."
  - "**Cotovelo:** 2 a 3 cm acima da ponta de dentro, em pinça."
  - "**Virilha:** deitada, coxa um pouco aberta. Veja se pulsa e se muda com a tosse."
  - "Meça em centímetros, nas duas direções."
imagem: fig-11-3
blocos:
  - "conceito:O princípio que rege toda a palpação"
  - "manobra:Palpação das cadeias linfonodais"
  - "ilustracao:fig-11-3"
  - "ilustracao:fig-11-4"
  - "checklist:Exame dos linfonodos em 10 passos"
:::

::: gaveta
titulo: O que cada grupo drena
resumo: Do lugar para a origem
pontos:
  - "**Atrás da cabeça e da orelha:** couro cabeludo."
  - "**Embaixo da mandíbula:** boca, lábios, face."
  - "**Ao longo do pescoço:** garganta, laringe, tireoide."
  - "**Acima da clavícula:** tórax. À esquerda, também barriga e pelve."
  - "**Axila:** braço, mama, parede do tórax."
  - "**Cotovelo:** mão e antebraço, do lado do dedo mínimo."
  - "**Virilha:** perna, genitais, ânus."
blocos:
  - "conceito:Um filtro que denuncia o território que drena"
  - "tabela:Cadeias acessíveis e o que drenam"
  - "ilustracao:linfonodos-1"
:::

::: gaveta
titulo: Como descrever
resumo: "Lugar, tamanho, dureza e se ele se mexe"
pontos:
  - "**Onde está** e quantos são."
  - "**Tamanho:** em centímetros, nas duas direções."
  - "**Consistência:** elástico, mole ou duro."
  - "**Mobilidade:** solto ou preso."
  - "**Dor**, união entre eles e a pele por cima."
imagem: fig-11-6
blocos:
  - "conceito:Sete características e um linfonodo normal"
  - "ilustracao:fig-11-6"
  - "entendimento:Tamanho: quatro referências que não coincidem"
  - "perola:1"
:::

::: gaveta
titulo: Grave ou não?
resumo: O que aumenta e o que diminui a suspeita
pontos:
  - "**Aumentam muito:** estar preso, ter 3 cm ou mais."
  - "**Aumentam:** coceira no corpo todo, perda de peso, dureza, acima da clavícula, mais de 40 anos."
  - "**Diminuem:** dor de garganta junto, menos de 2 cm, dor ao toque."
  - "**Não ajudam:** febre, manchas na pele, baço palpável, vários lugares."
blocos:
  - "conceito:Antes dos sinais, a probabilidade pré-teste"
  - "tabela:O que muda a probabilidade de doença grave em quem tem adenomegalia"
  - "tabela:Características do linfonodo benigno e do maligno"
  - "conceito:Achados que não ajudam, e por quê"
  - "pense:1"
:::

::: gaveta
titulo: Trato ou investigo?
resumo: O tempo decide
pontos:
  - "**Dias a semanas:** infecção ou inflamação. Trate a causa e reavalie."
  - "**Semanas a meses:** tumor, tuberculose ou inflamação crônica. Investigue."
  - "**Acima da clavícula:** investigue sempre, sem demora."
blocos:
  - "relampago:1"
  - "perola:2"
:::

::: gaveta
titulo: Acima da clavícula
resumo: O nódulo de Virchow
pontos:
  - "**À esquerda:** barriga e pelve, pelo ducto torácico."
  - "**À direita:** tórax, braço e pescoço. Quando o tumor vem da barriga, 1 em cada 4 vezes ele aparece deste lado."
  - "**Metade** das pessoas ainda não sabe que tem a doença."
imagem: fig-11-5
blocos:
  - "conceito:Supraclavicular: o nódulo de Virchow"
  - "sinal:Nódulo de Virchow (linfonodo supraclavicular)"
  - "ilustracao:fig-11-5"
:::

::: gaveta
titulo: O que costuma enganar
resumo: Seis erros comuns
pontos:
  - "**Palpar em pinça**, como músculo."
  - "**Comparar com alimento.** Escreva em centímetros."
  - "**Ficar tranquilo porque dói.**"
  - "**Pular a fossa acima da clavícula.**"
blocos:
  - "conceito:Seis erros que comprometem a conclusão"
:::

::: gaveta
titulo: "Perna que não desincha"
resumo: "Linfedema e sinal de Stemmer"
nivel: completo
passos:
  - "Tente pinçar a pele do segundo dedo do pé."
  - "**Faz prega:** sinal negativo."
  - "**Não faz prega:** sinal positivo. Fala a favor de linfedema."
imagem: fig-11-7
blocos:
  - "sinal:Linfedema e sinal de Stemmer"
  - "ilustracao:fig-11-7"
:::

::: gaveta
titulo: Pontuação de risco
resumo: O escore que junta os achados
nivel: completo
blocos:
  - "conceito:O escore de linfonodo de Vassilakopoulos"
:::

::: gaveta
titulo: Síndromes e imitadores
resumo: Nem todo caroço é linfonodo
nivel: completo
pontos:
  - "**Ferida no dedo, febre e linfonodo:** síndrome ulceroglandular."
  - "**Olho vermelho e linfonodo na frente da orelha:** síndrome de Parinaud."
blocos:
  - "conceito:Síndromes com nome e imitadores de linfonodo"
  - "conceito:Localizada × generalizada: duas definições em uso"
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
