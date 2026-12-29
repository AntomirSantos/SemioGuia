---
topico: exame-fisico-geral/avaliacao-geral/antropometria-e-hidratacao
revisao: pendente
minutos: 7
caso:
  titulo: "\"Ele está muito caidinho\""
  texto: "Homem de 78 anos, com vômitos há dois dias. A filha está preocupada. Você pinça a pele dele, solta, e a prega demora a voltar."
  figura: prega-clavicula
---

::: pergunta
titulo: "A prega demorou. Ele está desidratado?"
opcoes:
  - texto: "Sim. Prega lenta é falta de água"
    retorno: "Aos 78 anos, a prega demora até em quem bebeu bem. Sozinha, ela não decide."
  - texto: Ainda não dá para dizer
    retorno: "Isso. Nesta idade a pele engana, e outras pistas pesam mais."
    certa: true
  - texto: "Não. É só a idade"
    retorno: "Pode ser a idade. Mas ele vomita há dois dias, então a falta de água continua na lista."
explica: "Quem puxa a pele de volta é uma fibra elástica, a elastina. Ela se gasta com os anos. No idoso, duas respostas valem mais que a prega: **quanto pesava** e **quantas vezes urinou**."
:::

::: pergunta
titulo: "Por que pinçar aqui, e não no antebraço?"
figura: prega-clavicula
opcoes:
  - texto: Porque no antebraço dói mais
    retorno: "A pinça certa quase não dói em nenhum dos dois. O motivo é outro."
  - texto: Porque aqui a pele é mais fina
    retorno: "Pele fina não ajuda. A prega precisa pegar também a gordura que está embaixo."
  - texto: Porque no antebraço a prega engana mais
    retorno: "Isso. É onde quase todo mundo pinça, e um dos lugares que mais falham."
    certa: true
explica: "Servem a pele **abaixo da clavícula**, a do **esterno** e a da **coxa**. Segure 3 segundos e solte. Se a prega continua de pé por **3 segundos ou mais**, está alterada."
:::

::: pergunta
titulo: Qual pergunta ajuda mais agora?
opcoes:
  - texto: "\"O senhor sente a pele seca?\""
    retorno: "Aos 78 anos, quase todo mundo sente. A resposta não separa quem perdeu água."
  - texto: "\"Quanto pesava na última consulta?\""
    retorno: "Isso. O peso de antes transforma uma impressão em número."
    certa: true
  - texto: "\"Costuma beber bastante água?\""
    retorno: "O hábito conta pouco. O que importa são os dois dias de vômito, sem repor."
explica: "Quem perde peso em **dois dias** perdeu água, e não gordura. Cada quilo que sumiu é mais ou menos **um litro**."
:::

::: pergunta
titulo: "Pesava 60 kg e hoje pesa 56. De que tamanho é a perda?"
opcoes:
  - texto: Leve
    retorno: "Leve vai até 5% do peso. Para ele, seriam 3 kg, e ele perdeu 4."
  - texto: Moderada
    retorno: "Isso. São 4 de 60, quase 7% do peso."
    certa: true
  - texto: Grave
    retorno: "Grave é mais de 10%. Para ele, seriam mais de 6 kg."
explica: "Até **5%** é leve. De **5 a 10%**, moderada. **Mais de 10%**, grave. Nenhum sinal da pele consegue dizer isso: só o peso dá o tamanho da perda."
:::

::: compara
titulo: O mesmo rosto, com água e sem água
estados:
  - nome: Com água
    figura: rosto-hidratado
    texto: "Olhos no lugar. Lábios lisos. Língua úmida, com brilho."
  - nome: Sem água
    figura: rosto-seco
    texto: "Olhos **fundos**. Lábios rachados. Língua seca, com **sulcos**."
:::

::: pergunta
titulo: "Qual destes achados mais fala a favor de falta de água?"
opcoes:
  - texto: Fraqueza
    retorno: "Fraqueza aparece em quase toda doença. Nos estudos, ela não separou quem tinha pouca água."
  - texto: Olhos fundos
    retorno: "Isso. É um dos sinais que mais aumentam a suspeita."
    certa: true
  - texto: Enchimento capilar lento
    retorno: "Parece lógico. Mas, no estudo que o testou, ele não ajudou a achar quem tinha pouca água."
explica: "**A favor:** olhos fundos, boca e nariz secos, axila seca, prega lenta. **Contra:** língua sem sulcos e prega que volta rápido. Junte os sinais, porque nenhum decide sozinho."
:::

::: pergunta
titulo: "Outra paciente foi de 62 para 54 kg em três meses. Bebe e urina bem. O que ela perdeu?"
opcoes:
  - texto: Água
    retorno: "Água se perde em dias, e ela bebe e urina bem."
  - texto: Músculo e gordura
    retorno: "Isso. O tempo diz do que é feito o peso que sumiu."
    certa: true
  - texto: "Nada demais, é da idade"
    retorno: "Emagrecer sem querer não é da idade. Cerca de 2 em cada 3 dessas pessoas têm uma doença que explica."
explica: "**Em dias, é água. Em meses, é músculo e gordura.** Quem emagrece sem dieta precisa de investigação. A causa costuma aparecer já na conversa, no exame e nos primeiros exames de sangue."
:::

::: toque
titulo: Onde passa a fita da cintura?
texto: Toque na altura certa.
figura: cintura
figuraDepois: cintura-fita
alvo: { x0: 0.02, y0: 0.5, x1: 0.98, y1: 0.625 }
zonas:
  - { x0: 0.3, y0: 0.625, x1: 0.7, y1: 0.75, texto: "O umbigo parece um bom guia, mas muda de lugar quando a barriga cresce. Suba um pouco." }
  - { x0: 0, y0: 0, x1: 1, y1: 0.5, texto: "Aqui ainda há costela. Desça até a parte mole." }
  - { x0: 0, y0: 0.625, x1: 1, y1: 1, texto: "Aqui já é o osso da bacia. Suba até a parte mole." }
perto: "Procure a parte mole, entre a última costela e o osso da bacia."
explica: "A fita passa **no meio do caminho** entre a última costela e a crista ilíaca. Reta, encostada na pele, sem apertar."
:::

::: pergunta
titulo: "Altura 1,70 m, cintura 98 cm e IMC 24,8. O que você diz a ele?"
opcoes:
  - texto: "\"IMC normal. Está tudo certo\""
    retorno: "O IMC não sabe onde está a gordura. A dele está na barriga, a que mais faz mal."
  - texto: "\"A cintura passou da metade da altura. Há risco\""
    retorno: "Isso. Metade de 170 é 85, e ele tem 98."
    certa: true
  - texto: "\"Só um exame de composição corporal responde\""
    retorno: "A fita já respondeu. Ela prevê o risco melhor que o IMC, em qualquer consultório."
explica: "A cintura deve medir **menos da metade da altura**. No homem, o risco sobe a partir de **94 cm** e muito acima de 102. Na mulher, **80** e 88."
:::

::: pergunta
titulo: "Mulher de 80 anos, IMC 26. Está acima do peso?"
opcoes:
  - texto: "Sim. Passou de 25"
    retorno: "25 é o corte do adulto. Aos 80 anos, a tabela é outra."
  - texto: "Não. Está na faixa da idade dela"
    retorno: "Isso. No idoso, a faixa vai de 22 a 27."
    certa: true
  - texto: "Sim. Já é obesidade"
    retorno: "No adulto, obesidade começa em 30. Ela está longe disso."
explica: "Abaixo de **22**, é baixo peso. Acima de **27**, excesso. Escreva sempre **qual tabela usou**, para o próximo não ler com a régua errada."
:::

::: pergunta
titulo: "Num idoso, qual é o primeiro sinal de músculo indo embora?"
opcoes:
  - texto: O peso cai na balança
    retorno: "O peso pode nem mudar, porque a gordura ocupa o lugar do músculo."
  - texto: A panturrilha afina
    retorno: "Ela afina, mas isso vem depois. Antes, o músculo já trabalha pior."
  - texto: O passo fica lento
    retorno: "Isso. A função cai antes da massa."
    certa: true
explica: "É a **sarcopenia**. Cronometre 4 metros de caminhada: até **5 segundos** é o esperado. Depois teste o aperto da mão. Por último, a fita na panturrilha: abaixo de **31 cm**, investigue."
depois:
  figura: panturrilha-fita
:::

::: pergunta
titulo: "Volte ao primeiro paciente: 4 kg a menos, boca seca, urinou uma vez hoje. E agora?"
figura: prega-clavicula
opcoes:
  - texto: "Repor líquido, achar a causa e pesar de novo amanhã"
    retorno: "Isso. O peso de amanhã vai dizer se você acertou."
    certa: true
  - texto: Esperar o exame de sangue para começar
    retorno: "O sódio e a creatinina ajudam a ajustar. Mas o peso e a urina já mandam começar."
  - texto: Dar um remédio para enjoo e liberar
    retorno: "O vômito para, e os 4 litros continuam faltando. Isso derruba a pressão e o rim dele."
explica: "Meça a pressão **deitado e de pé**. Colha sódio, potássio e creatinina. Reponha com calma e reavalie sempre, porque o coração de 78 anos também sofre com excesso."
:::

::: fim
titulo: Quem respondeu foi a balança
desfecho: "Era uma virose que passou pela casa inteira. Dois dias depois, ele pesava 59,5 kg e reclamava do café. A prega continuava lenta."
linhas:
  - "**No idoso, a pele engana.** Pergunte o peso de antes e quantas vezes urinou."
  - "**Até 5% é leve, até 10% é moderada, mais que isso é grave.**"
  - "**Cintura:** no meio, entre a costela e a bacia. Menos da metade da altura."
:::

::: resumo
linhas:
  - "**Falta de água:** quanto pesava, quanto pesa, quantas vezes urinou."
  - "**Prega:** abaixo da clavícula, esterno ou coxa. No idoso, vale menos."
  - "**Cintura:** no meio, entre a última costela e a crista ilíaca. Menos da metade da altura."
imagem: antropometria-e-hidratacao-1
:::

::: gaveta
titulo: Falta de água
resumo: Os sinais e o tamanho da perda
passos:
  - "Pergunte o que perdeu: vômito, diarreia, febre, suor."
  - "Compare o peso de hoje com o último registrado."
  - "Pergunte quantas vezes urinou desde ontem."
  - "Olhe os olhos, a boca, a língua e a axila."
  - "Faça a prega abaixo da clavícula, no esterno ou na coxa."
  - "Na criança pequena, sinta a fontanela."
pontos:
  - "**Leve:** até 5% do peso."
  - "**Moderada:** de 5 a 10%."
  - "**Grave:** mais de 10%."
imagem: fig-09-3
blocos:
  - "conceito:Seis parâmetros e um número"
  - "ilustracao:fig-09-3"
  - "conceito:Graus e tipos de desidratação"
  - "tabela:Sinais de hipovolemia e o que cada um acrescenta"
  - "perola:2"
:::

::: gaveta
titulo: Prega da pele
resumo: Onde pinçar e quanto esperar
passos:
  - "Pegue a pele com a gordura de baixo, entre o polegar e o indicador."
  - Segure por 3 segundos e solte.
  - "Conte. De 3 segundos em diante, está alterada."
pontos:
  - "**Prefira:** abaixo da clavícula, esterno, coxa."
  - "**Evite:** antebraço."
  - "**No idoso:** pode ser lenta só pela idade."
imagem: fig-09-2
blocos:
  - "entendimento:Turgor, onde, como e por que envelhece mal"
  - "sinal:Turgor cutâneo diminuído (prega lenta)"
  - "ilustracao:fig-09-2"
:::

::: gaveta
titulo: "Peso, altura e fitas"
resumo: Como medir sem erro
passos:
  - "**Peso:** descalço, pouca roupa, no centro da balança calibrada."
  - "**Altura:** cinco pontos na parede, cabeça reta, olhar para a frente."
  - "**Cintura:** fita reta, no meio entre a última costela e a crista ilíaca."
  - "**Panturrilha:** sentado, joelho em ângulo reto, na parte mais larga."
  - "Anote a data, a hora e como mediu."
blocos:
  - "conceito:Os números que o exame geral produz"
  - "manobra:Peso, altura e circunferências"
  - "ilustracao:antropometria-e-hidratacao-1"
  - "checklist:Antropometria e hidratação em 10 passos"
  - "perola:1"
:::

::: gaveta
titulo: IMC
resumo: Peso dividido pela altura duas vezes
pontos:
  - "**Baixo peso:** menos de 18,5."
  - "**Normal:** 18,5 a 24,9."
  - "**Sobrepeso:** 25 a 29,9."
  - "**Obesidade:** 30 ou mais. Grau II a partir de 35, grau III a partir de 40."
  - "**No idoso:** a faixa normal vai de 22 a 27."
  - "**Não mostra:** onde está a gordura, nem o que é músculo."
blocos:
  - "conceito:O que o IMC mede e o que não mede"
  - "tabela:Classificação do IMC no adulto (OMS 2000)"
:::

::: gaveta
titulo: Cintura e risco
resumo: A gordura que mais faz mal
pontos:
  - "**Regra fácil:** cintura menor que metade da altura."
  - "**Homem:** risco a partir de 94 cm, muito alto acima de 102."
  - "**Mulher:** risco a partir de 80 cm, muito alto acima de 88."
blocos:
  - "conceito:Circunferência da cintura, não circunferência abdominal"
  - "tabela:Risco de morbidade cardiovascular segundo a circunferência da cintura (OMS 1998)"
  - "relampago:1"
:::

::: gaveta
titulo: Nutrição
resumo: Peso, músculo, gordura e história
pontos:
  - "**Olhe:** músculo, gordura, pele, cabelo e olhos."
  - "**Pergunte:** quanto pesava há três meses? Fez dieta?"
  - "**Emagreceu sem querer:** cerca de 2 em cada 3 têm uma doença que explica."
blocos:
  - "conceito:A avaliação nutricional é do paciente, não da balança"
  - "conceito:Graduação da desnutrição pelo déficit de peso, e por que ela não basta"
:::

::: gaveta
titulo: O que costuma enganar
resumo: Seis erros de medida
pontos:
  - "**Medir no umbigo** e chamar de cintura."
  - "**Usar a tabela do adulto** no idoso."
  - "**Copiar o peso** sem saber como foi medido."
blocos:
  - "conceito:Seis erros que distorcem a medida"
:::

::: gaveta
titulo: Músculo do idoso
resumo: "Sarcopenia: função, força e massa"
nivel: completo
pontos:
  - "**Passo:** 4 metros em até 5 segundos."
  - "**Aperto de mão:** homem abaixo de 30 kg, mulher abaixo de 20 kg, é pouca força."
  - "**Panturrilha:** abaixo de 34 cm na mulher e de 33 no homem é pouca massa. Abaixo de 31, investigue."
imagem: fig-09-4
blocos:
  - "conceito:Sarcopenia"
  - "ilustracao:fig-09-4"
  - "pense:1"
:::

::: gaveta
titulo: O idoso e as tabelas
resumo: "Altura, IMC e água depois dos 60"
nivel: completo
blocos:
  - "conceito:Antropometria na pessoa idosa"
  - "conceito:Hidratação na pessoa idosa"
:::

::: gaveta
titulo: Além do IMC
resumo: O que os estudos acrescentam
nivel: completo
blocos:
  - "conceito:Limitações do IMC e as medidas que o complementam"
  - "conceito:O que a evidência acrescenta à avaliação nutricional"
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
