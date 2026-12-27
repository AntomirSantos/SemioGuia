---
topico: aparelho-cardiovascular/exame-cardiaco/sopros-cardiacos
revisao: pendente
minutos: 8
caso:
  titulo: Apareceu um sopro no leito 12
  texto: >-
    O residente já quer pedir o ecocardiograma. Antes disso, você tem dois minutos,
    duas mãos e um estetoscópio. Dá para chegar perto do diagnóstico.
  figura: posicao-sentado
---

::: pergunta
titulo: O que você quer saber primeiro?
texto: Você encostou o estetoscópio e o sopro está lá.
opcoes:
  - texto: Se ele é forte ou fraco
    retorno: A força chama a atenção, mas não aponta a causa. Sopro forte pode vir de defeito pequeno.
  - texto: Em que foco ele é mais alto
    retorno: O foco ajuda, mas engana. Um sopro mais alto na ponta pode ter nascido na aorta.
  - texto: Se ele é da sístole ou da diástole
    certa: true
    retorno: O lugar no ciclo vem primeiro.
explica: |
  Palpe a carótida enquanto ausculta. O sopro que bate junto com a onda é **sistólico**. O que vem depois dela é **diastólico**.

  No leito 12 ele bate junto: é **sistólico**.
:::

::: compara
titulo: O que faz o sangue soprar?
texto: "A mancha vermelha é o jato. Na **estenose**, ele vai no sentido certo, espremido. Na **insuficiência**, ele volta."
estados:
  - nome: Estenose aórtica
    figura: jato-estenose-aortica
    texto: "**Sístole.** A valva de saída abre mal, e o jato passa espremido."
  - nome: Insuficiência mitral
    figura: jato-insuficiencia-mitral
    texto: "**Sístole.** A valva de entrada não fecha direito, e o jato volta para o átrio."
  - nome: Insuficiência aórtica
    figura: jato-insuficiencia-aortica
    texto: "**Diástole.** A valva de saída não fecha direito, e o jato volta para o ventrículo."
  - nome: Estenose mitral
    figura: jato-estenose-mitral
    texto: "**Diástole.** A valva de entrada abre mal, e o jato passa espremido."
:::

::: compara
titulo: Dois sopros da sístole
texto: Esqueça a força do sopro. Repare se a B1 aparece limpa.
estados:
  - nome: Ejeção
    ciclos: [{ sopro: ejecao, fases: true }]
    som: sopro-sistolico
    texto: |
      Começa **depois da B1** e acaba **antes da B2**. Sobe e desce, como um diamante.

      Estenose aórtica e estenose pulmonar.
  - nome: Regurgitação
    ciclos: [{ sopro: regurgitacao, fases: true }]
    som: sopro-regurgitacao
    texto: |
      **Cobre a B1** e vai igual até a B2.

      Insuficiência mitral, insuficiência tricúspide e comunicação interventricular.
:::

::: pergunta
titulo: "Às cegas: o sopro do leito 12"
texto: Ouça duas ou três vezes. Qual desenho combina?
som: sopro-regurgitacao
opcoes:
  - texto: "Ejeção: B1 limpa, sobe e desce"
    ciclo: { sopro: ejecao }
    retorno: Procure a B1. Na ejeção ela soa limpa, antes do sopro. Aqui o sopro começa junto com ela.
  - texto: "Regurgitação: cobre a B1 e vai igual"
    ciclo: { sopro: regurgitacao }
    certa: true
    retorno: Ele nasce colado na B1 e não muda de força.
  - texto: "Contínuo: atravessa tudo"
    ciclo: { sopro: continuo }
    retorno: O contínuo passa por cima da B2 e não para. Aqui a diástole fica em silêncio.
explica: >-
  Na regurgitação há diferença de pressão desde o começo da sístole, então o sangue vaza desde a B1.
  A lista do leito 12 ficou curta: **mitral**, **tricúspide** ou **comunicação interventricular**.
:::

::: compara
titulo: E os que não são da sístole?
texto: Agora repare no espaço logo depois da B2.
estados:
  - nome: Aspirativo
    ciclos: [{ sopro: aspirativo, fases: true }]
    som: sopro-diastolico
    texto: |
      **Cola na B2**, é agudo e vai sumindo. Insuficiência aórtica ou pulmonar.

      Diafragma, com o paciente sentado e inclinado para a frente.
  - nome: Ruflar
    ciclos: [{ sopro: ruflar, fases: true }]
    som: ruflar-pre-sistolico
    texto: |
      **Guarda distância da B2**, é grave e cresce antes da B1. Estenose mitral.

      Campânula só encostada, com o paciente sobre o lado esquerdo.
  - nome: Contínuo
    ciclos: [{ sopro: continuo, fases: true }]
    som: sopro-continuo
    texto: |
      **Atravessa a B2 e não para.** Persistência do canal arterial ou fístula arteriovenosa.

      No pescoço pode ser só o rumor venoso, que não é doença.
:::

::: pergunta
titulo: Às cegas, de novo
texto: Outro paciente, outro sopro. Qual desenho combina?
som: sopro-diastolico
opcoes:
  - texto: "Aspirativo: cola na B2 e vai sumindo"
    ciclo: { sopro: aspirativo }
    certa: true
    retorno: Começa colado na B2 e vai sumindo.
  - texto: "Ruflar: pausa, grave, cresce no fim"
    ciclo: { sopro: ruflar }
    retorno: O ruflar deixa uma pausa depois da B2 e é grave. Este começa colado nela.
  - texto: "Ejeção: entre a B1 e a B2"
    ciclo: { sopro: ejecao }
    retorno: A ejeção acaba antes da B2. Este começa justamente nela.
explica: >-
  É o sopro das **insuficiências aórtica e pulmonar**. Quando a B2 soa, a pressão no vaso já é maior
  que a do ventrículo, e o sangue volta na hora.
:::

::: compara
titulo: O som segue o sangue
texto: Achou o ponto mais alto? Siga o sopro. O caminho aponta a origem.
estados:
  - nome: Estenose aórtica
    figura: irradia-estenose-aortica
    texto: "Sobe com o sangue que sai do coração: **pescoço**."
  - nome: Insuficiência mitral
    figura: irradia-insuficiencia-mitral
    texto: "O átrio esquerdo fica atrás, e o jato vai para lá: **axila**."
  - nome: Insuficiência aórtica
    figura: irradia-insuficiencia-aortica
    texto: "O sangue volta para baixo: **beira esquerda do esterno, até a ponta**."
:::

::: pergunta
titulo: Sopro 4/6 é pior que 2/6?
opcoes:
  - texto: Sim, quanto mais alto, mais grave
    retorno: É a conclusão mais natural, e engana. Uma comunicação interventricular pequena sopra alto. Uma grande, quase nada.
  - texto: Só se for diastólico
    retorno: A fase do ciclo aponta o mecanismo. A força do som não mede a gravidade em nenhuma das duas.
  - texto: Não, intensidade não é gravidade
    certa: true
    retorno: Força do som não mede o tamanho da lesão.
explica: >-
  A escala vai de 1 a 6, e o corte que importa está entre 3 e 4:
  **a partir do grau 4, a mão sente frêmito**.
:::

::: pergunta
titulo: "Leito 12: peça para inspirar fundo"
texto: Estetoscópio na área tricúspide, respiração regular. Na inspiração, o sopro aumenta. De onde ele vem?
opcoes:
  - texto: Da valva mitral
    retorno: Sopro do lado esquerdo não cresce na inspiração. Ele fica igual ou diminui.
  - texto: Da valva tricúspide
    certa: true
    retorno: Cresceu na inspiração, vem do lado direito.
  - texto: Não dá para saber
    retorno: Seria verdade se ele respirasse mal. Com respiração regular, a resposta vale.
explica: |
  Inspirar traz mais sangue para o coração direito, e o sopro de lá cresce. É a **manobra de Rivero-Carvallo**.

  Sopro de regurgitação que cresce na inspiração: **insuficiência tricúspide**.
:::

::: compara
titulo: Três manobras, três perguntas
texto: O estetoscópio não sai do lugar. Muda o sangue que chega, ou a resistência que ele encontra.
estados:
  - nome: Agachar
    figura: manobra-agachar
    texto: "Chega **mais sangue** ao coração. O sopro que **diminui** sugere cardiomiopatia hipertrófica."
  - nome: Levantar
    figura: manobra-levantar
    texto: "Chega **menos sangue**, como na manobra de Valsalva. O sopro que **aumenta** sugere cardiomiopatia hipertrófica."
  - nome: Apertar as mãos
    figura: manobra-apertar
    texto: "A **resistência sobe**. O sopro que **aumenta** sugere insuficiência mitral ou comunicação interventricular."
:::

::: pergunta
titulo: '"Tem alguma coisa no coração dele?"'
texto: Menino de 7 anos, consulta de rotina. Sopro sistólico 2/6, curto, sem irradiar, que some quando ele senta. A mãe percebeu a sua demora. O que você diz?
opcoes:
  - texto: Explico o achado com clareza, sem alarme
    certa: true
    retorno: Falar com clareza, sem criar medo.
  - texto: Não falo do sopro, para não preocupar
    retorno: Outro médico vai achar o sopro depois, e o silêncio de hoje vira desconfiança.
  - texto: Suspendo o esporte até o ecocardiograma
    retorno: O quadro aponta para sopro inocente. Restringir agora cria medo e uma limitação sem motivo.
explica: |
  Sistólico, fraco, sem irradiar, sem frêmito e que muda com a posição: tudo aponta para **sopro inocente**.

  Antes de fechar, afaste febre e anemia. Inocente é uma **conclusão**, depois do exame completo.
:::

::: fim
titulo: Dois minutos, três respostas
desfecho: >-
  Leito 12: sopro **sistólico**, de **regurgitação**, que **cresce na inspiração**. A hipótese é insuficiência tricúspide.
  Agora o pedido do ecocardiograma leva a pergunta certa.
linhas:
  - "**Carótida na mão:** bateu junto, é sistólico. Veio depois, é diastólico."
  - "**Ouça as bulhas:** a ejeção deixa a B1 limpa, a regurgitação cobre a B1."
  - "**Intensidade não é gravidade.** Irradiação e manobras apontam a origem."
:::

::: resumo
linhas:
  - "**Fase primeiro:** junto com a carótida é sistólico. Depois dela, diastólico."
  - "**Ejeção** deixa a B1 limpa. **Regurgitação** cobre a B1. **Aspirativo** cola na B2. **Ruflar** guarda distância dela."
  - "**Cresceu na inspiração,** vem do lado direito. **Intensidade não é gravidade.**"
imagem: sopros-cardiacos-1
:::

::: gaveta
titulo: Como descrever um sopro
resumo: Sete características, nesta ordem
passos:
  - Fase do ciclo, com a carótida na mão.
  - Local em que ele é mais alto.
  - "Irradiação: pescoço, axila e dorso."
  - Intensidade, de 1 a 6.
  - "Timbre: suave, rude, aspirativo ou em ruflar."
  - "Desenho: diamante, platô ou decrescente."
  - O que muda com a respiração, a posição e as manobras.
blocos:
  - "conceito:Sete características a descrever"
  - "manobra:Caracterização de um sopro à beira do leito"
  - "checklist:Descrição completa de um sopro"
:::

::: gaveta
titulo: Sopros da sístole
resumo: Ejeção ou regurgitação
pontos:
  - "**Ejeção:** começa depois da B1 e acaba antes da B2, em diamante. Estenoses aórtica e pulmonar."
  - "**Regurgitação:** cobre a B1 e vai igual até a B2. Insuficiências mitral e tricúspide, comunicação interventricular."
sons:
  - { arquivo: sopro-sistolico, nome: Ejeção }
  - { arquivo: sopro-regurgitacao, nome: Regurgitação }
blocos:
  - "conceito:Sistólicos - ejeção × regurgitação"
  - "som:bulhas-normais"
  - "som:sopro-sistolico"
  - "som:sopro-regurgitacao"
  - "entendimento:Duas regurgitações que não são a mesma coisa"
:::

::: gaveta
titulo: Sopros da diástole e contínuos
resumo: Aspirativo, ruflar e em maquinaria
pontos:
  - "**Aspirativo:** cola na B2, agudo, vai sumindo. Insuficiências aórtica e pulmonar."
  - "**Ruflar:** pausa depois da B2, grave, com reforço antes da B1. Estenose mitral."
  - "**Contínuo:** atravessa a B2 sem parar. Persistência do canal arterial, fístula arteriovenosa, rumor venoso."
sons:
  - { arquivo: sopro-diastolico, nome: Aspirativo }
  - { arquivo: ruflar-pre-sistolico, nome: Ruflar }
  - { arquivo: sopro-continuo, nome: Contínuo }
blocos:
  - "conceito:Diastólicos e contínuos"
  - "ilustracao:sopros-cardiacos-1"
  - "som:sopro-diastolico"
  - "som:ruflar-pre-sistolico"
  - "som:sopro-continuo"
:::

::: gaveta
titulo: As quatro valvopatias
resumo: O sopro, o lugar e o que vem junto
pontos:
  - "**Estenose aórtica:** ejeção, rude, no foco aórtico, irradia para o pescoço. Pulso pequeno e lento, B2 fraca."
  - "**Insuficiência aórtica:** aspirativo, no foco aórtico acessório, com o paciente sentado e inclinado. Pulso em martelo d'água."
  - "**Estenose mitral:** ruflar na ponta, com a campânula, sobre o lado esquerdo. B1 forte e estalido de abertura."
  - "**Insuficiência mitral:** regurgitação na ponta, irradia para a axila. B1 coberta e B3."
imagem: fig-18-1
blocos:
  - "tabela:Estenose aórtica, insuficiência aórtica, estenose mitral e insuficiência mitral"
  - "conceito:1"
  - "ilustracao:fig-18-1"
:::

::: gaveta
titulo: Para onde irradia
resumo: O som segue o sangue
pontos:
  - "**Estenose aórtica:** pescoço."
  - "**Insuficiência mitral:** axila."
  - "**Insuficiência aórtica:** beira esquerda do esterno, até a ponta."
  - "**Persistência do canal arterial:** entre a escápula e a coluna, à esquerda."
  - O foco mais alto não é, necessariamente, a origem.
imagem: fig-18-2
blocos:
  - "conceito:Irradiação: a direção da corrente"
  - "ilustracao:fig-18-2"
:::

::: gaveta
titulo: Intensidade de 1 a 6
resumo: A partir do grau 4, há frêmito
pontos:
  - "**1/6:** só com esforço e silêncio."
  - "**2/6:** fraco, mas reconhecido logo."
  - "**3/6:** alto, sem frêmito."
  - "**4/6:** alto, **com frêmito**."
  - "**5/6:** audível com só a borda do receptor na pele."
  - "**6/6:** audível com o receptor afastado."
texto: "**Intensidade não é gravidade.**"
blocos:
  - "tabela:Intensidade dos sopros: graduação de Levine (1 a 6)"
  - "pense:1"
:::

::: gaveta
titulo: Manobras
resumo: O que cada uma responde
pontos:
  - "**Inspiração funda (Rivero-Carvallo):** aumentou, vem do lado direito."
  - "**Levantar ou Valsalva:** aumentou, pense em cardiomiopatia hipertrófica."
  - "**Agachar ou elevar as pernas:** diminuiu, pense em cardiomiopatia hipertrófica."
  - "**Apertar as mãos:** aumentou, pense em insuficiência mitral ou comunicação interventricular."
  - "**Sentado, inclinado e sem ar no peito:** destaca as lesões aórticas."
  - "**Sobre o lado esquerdo:** destaca o ruflar da estenose mitral."
imagem: fig-18-3
blocos:
  - "tabela:O que cada manobra faz e o que ela responde"
  - "ilustracao:fig-18-3"
  - "sinal:Sinal de Carvallo (manobra de Rivero-Carvallo)"
:::

::: gaveta
titulo: Sopro inocente
resumo: Uma conclusão, não um tipo de som
pontos:
  - "**Como é:** sistólico, 1 a 2 em 6, suave, sem irradiar, muda com a posição."
  - "**O que não tem:** frêmito, bulha alterada, sopro que ocupe toda a sístole nem sinal de coração aumentado."
  - "**Antes de fechar:** afaste febre e anemia e complete a investigação indicada."
  - "**Com a família:** conte o achado com clareza, sem restringir sem motivo."
blocos:
  - "conceito:Uma conclusão, não um tipo de sopro"
  - "perola:1"
  - "relampago:1"
:::

::: gaveta
titulo: Erros comuns
resumo: Cinco jeitos de errar o diagnóstico
passos:
  - Deduzir gravidade pela força do sopro.
  - Batizar o sopro pelo foco em que ele é mais alto.
  - Interpretar a manobra respiratória com o paciente respirando mal.
  - Chamar de contínuo um sopro sistólico somado a um diastólico.
  - Dizer "inocente" antes de completar a investigação.
blocos:
  - "conceito:Cinco erros que mudam o diagnóstico"
:::

::: gaveta
titulo: Por que o sopro nasce
resumo: Cinco jeitos de criar turbilhão
nivel: completo
pontos:
  - "**Sangue mais rápido:** exercício, febre, anemia, hipertireoidismo."
  - "**Sangue menos viscoso:** anemia."
  - "**Passagem estreita:** estenoses, comunicação interventricular, canal arterial."
  - "**Passagem para um lugar largo:** aneurisma."
  - "**Borda solta:** cúspide que não coapta."
blocos:
  - "conceito:Sopro é fluxo que deixou de ser laminar"
:::

::: gaveta
titulo: Quanto vale cada manobra
resumo: Quais respostas mais mudam a hipótese
nivel: completo
pontos:
  - "**Respiração:** aumento na inspiração é argumento forte para o lado direito."
  - "**Valsalva:** o aumento do sopro é o achado que mais aponta para cardiomiopatia hipertrófica."
  - "**Manguitos nos dois braços, acima da sistólica:** o aumento é a resposta mais forte para insuficiência mitral ou comunicação interventricular."
blocos:
  - "conceito:O peso das manobras"
:::

::: gaveta
titulo: Sinais de gravidade
resumo: O que gradua, além de identificar
nivel: completo
pontos:
  - "**Estenose aórtica:** pulso carotídeo lento, B2 fraca, ictus sustentado e sopro de pico tardio."
  - "**Insuficiência aórtica:** diastólica de 50 mmHg ou menos e pressão diferencial de 80 mmHg ou mais."
  - "**Estenose mitral:** ictus hipercinético denuncia uma segunda lesão."
  - "**Insuficiência mitral:** o aumento ao apertar as mãos ajuda a confirmar."
blocos:
  - "conceito:Sinais que graduam, não apenas identificam"
:::

::: gaveta
titulo: Escalas e nomes antigos
resumo: Cruzes, orgânico e funcional
nivel: completo
pontos:
  - '"3/6" e "+++" não são a mesma coisa. Diga qual escala usou.'
  - '"Orgânico ou funcional" falha no meio do caminho: lesão grave pode soar fraca.'
blocos:
  - "conceito:Sobre a graduação e as cruzes"
  - "conceito:Orgânico × funcional: uma divisão que envelheceu mal"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as três frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
