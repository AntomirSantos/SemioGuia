---
topico: aparelho-cardiovascular/exame-cardiaco/ausculta-cardiaca
revisao: pendente
minutos: 8
caso:
  titulo: Qual é a primeira bulha?
  texto: >-
    Homem de 62 anos, com falta de ar aos esforços. O coração bate a 130 por minuto,
    e no estetoscópio todos os sons parecem iguais. Você precisa saber onde cada um cai.
  figura: posicao-deitado
---

::: pergunta
titulo: Tudo soa igual. Como achar a B1?
texto: A 130 por minuto, o silêncio curto e o longo duram quase o mesmo.
opcoes:
  - texto: A mais forte é a B1
    retorno: Na ponta costuma ser. Na base, a mais forte é a B2. A força muda com o lugar, então não serve de âncora.
  - texto: Dois dedos na carótida
    certa: true
    retorno: A bulha que bate junto com a onda é a B1.
  - texto: Peço para ele prender a respiração
    retorno: Isso limpa o ruído do pulmão, mas não diz qual som é qual.
explica: >-
  A B1 marca o começo da sístole, e a onda da carótida vem logo com ela.
  Ache a B1 e o resto do ciclo se organiza sozinho.
:::

::: toque
titulo: TUM-TA. Onde fica a sístole?
texto: "Ouça as bulhas normais. Depois toque, no desenho, no silêncio que corresponde à sístole."
ciclos:
  - {}
som: bulhas-normais
alvo: { x0: 0.19, y0: 0, x1: 0.43, y1: 1 }
zonas:
  - { x0: 0.43, y0: 0, x1: 0.87, y1: 1, texto: "Este é o silêncio longo, depois da B2: a diástole. A sístole é o silêncio curto." }
perto: "Este trecho vem antes da B1: ainda é a diástole do ciclo anterior. Procure o silêncio curto, entre B1 e B2."
explica: >-
  A sístole é o **pequeno silêncio**, entre **B1 (TUM)** e **B2 (TA)**. A diástole é o grande silêncio.
  Acima de 120 por minuto os dois se igualam, e a carótida vira a pista mais segura.
:::

::: compara
titulo: Quem faz cada som?
texto: Cada bulha é a batida de duas valvas que se fecham quase juntas.
estados:
  - nome: B1, TUM
    figura: valvas-b1
    marcas:
      - { forma: letra, x: 0.8, y: 0.475, texto: M, cor: alerta, rotulo: Mitral }
      - { forma: letra, x: 0.207, y: 0.576, texto: T, cor: alerta, rotulo: Tricúspide }
    texto: "Fecham as valvas de entrada, **mitral e tricúspide**. A sístole começa. Som mais grave e um pouco mais longo."
  - nome: B2, TA
    figura: valvas-b2
    marcas:
      - { forma: letra, x: 0.587, y: 0.375, texto: A, cor: alerta, rotulo: Aórtica }
      - { forma: letra, x: 0.433, y: 0.275, texto: P, cor: alerta, rotulo: Pulmonar }
    texto: "Fecham as valvas de saída, **aórtica e pulmonar**. A diástole começa. Som mais agudo, curto e seco."
:::

::: toque
titulo: Toque no foco aórtico
texto: Você quer ouvir a valva aórtica. Onde encosta o estetoscópio primeiro?
figura: torax-focos
alvo: { x: 0.4447, y: 0.3528, raio: 0.055 }
zonas:
  - { x0: 0.5, y0: 0.28, x1: 0.64, y1: 0.4, texto: "Este é o foco pulmonar: 2º espaço, do lado esquerdo. O aórtico fica na mesma altura, do outro lado do esterno." }
  - { x0: 0.5, y0: 0.4, x1: 0.62, y1: 0.5, texto: "Este é o foco aórtico acessório. Ele é ótimo para a insuficiência aórtica, mas o foco principal fica mais acima, à direita do paciente." }
  - { x0: 0.46, y0: 0.5, x1: 0.6, y1: 0.7, texto: "Aqui se ouve a tricúspide, junto do apêndice xifoide. Suba até o 2º espaço." }
  - { x0: 0.6, y0: 0.5, x1: 0.8, y1: 0.75, texto: "Este é o foco mitral, na ponta. O aórtico fica na base, do lado direito do esterno." }
perto: "Procure o 2º espaço, colado ao esterno, do lado direito do paciente. Na figura, é o lado esquerdo da tela."
explica: "**2º espaço intercostal direito**, junto ao esterno. O sangue que sai pela aorta sobe nessa direção."
depois:
  - { forma: ponto, x: 0.4447, y: 0.3528, cor: ok, rotulo: Foco aórtico }
:::

::: compara
titulo: Os cinco focos
texto: Toque nos números da figura.
juntos: true
estados:
  - nome: Aórtico
    figura: torax-focos
    marcas: [{ forma: letra, x: 0.4447, y: 0.3528, texto: "1", cor: alerta }]
    texto: "**2º espaço direito**, junto ao esterno."
  - nome: Pulmonar
    figura: torax-focos
    marcas: [{ forma: letra, x: 0.5553, y: 0.3528, texto: "2", cor: azul }]
    texto: "**2º espaço esquerdo**, junto ao esterno. É o único lugar para estudar o desdobramento da B2."
  - nome: Aórtico acessório
    figura: torax-focos
    marcas: [{ forma: letra, x: 0.5638, y: 0.4391, texto: "3", cor: alerta }]
    texto: "**Entre o 3º e o 4º espaço esquerdo**, junto ao esterno. É o melhor lugar para a insuficiência aórtica."
  - nome: Tricúspide
    figura: torax-focos
    marcas: [{ forma: letra, x: 0.5319, y: 0.5633, texto: "4", cor: azul }]
    texto: "**Base do apêndice xifoide**, um pouco para a esquerda."
  - nome: Mitral
    figura: torax-focos
    marcas: [{ forma: letra, x: 0.6618, y: 0.6065, texto: "5", cor: alerta }]
    texto: "**No ictus:** 5º espaço esquerdo, na linha hemiclavicular. Se a ponta mudou de lugar, o foco muda junto."
:::

::: pergunta
titulo: O som sumiu quando você apertou
texto: Você ouvia um ruído grave na ponta, com a campânula. Apertou com força e ele desapareceu. O que isso diz?
opcoes:
  - texto: Era ruído do ambiente
    retorno: Ruído do ambiente não obedece à pressão da sua mão. Este obedeceu, e isso é uma pista.
  - texto: Era um som de baixa frequência
    certa: true
    retorno: A pressão apaga os graves.
  - texto: Era um som de alta frequência
    retorno: É o contrário. Os agudos continuam, ou até melhoram, quando você aperta.
explica: |
  Apertar estica a pele. Ela vira uma membrana, e a campânula passa a funcionar como diafragma.

  Este é o jeito de confirmar uma **B3**: ela aparece com a campânula leve e some com a pressão.
depois:
  figura: campanula
:::

::: compara
titulo: A mesma pele, duas forças
estados:
  - nome: Diafragma
    figura: diafragma
    texto: "**Aperte até a pele afundar.** Ele capta os agudos: B1, B2, cliques, estalidos e a maioria dos sopros."
  - nome: Campânula
    figura: campanula
    texto: "**Só encoste.** Ela capta os graves: B3, B4 e o ruflar da estenose mitral. Se a pele estica, eles somem."
:::

::: pergunta
titulo: Há um som a mais. Qual?
texto: "A frequência caiu. Com a campânula leve, na ponta, aparecem três tempos. Ouça e escolha o desenho."
som: galope-b3
opcoes:
  - texto: Vem logo antes da B1
    ciclo: { extras: [b4] }
    retorno: Aí seria a B4, que cola na B1 seguinte. Ouça de novo e repare que o som extra vem depois do TA.
  - texto: Vem logo depois da B2
    ciclo: { extras: [b3] }
    certa: true
    retorno: É a B3. A cadência é PA-TA-TA.
  - texto: A B2 está dividida
    ciclo: { extras: [b2-dividida] }
    retorno: O desdobramento tem dois sons curtos e agudos, colados. Aqui o som extra é grave e vem com uma folga.
explica: >-
  O sangue entra rápido no ventrículo e a parede vibra. Depois dos 40 anos a B3 deixa de ser esperada.
  Aos 62, com falta de ar, ela é **ritmo de galope**: o músculo está em sofrimento.
:::

::: compara
titulo: B3 ou B4?
texto: As duas são graves e pedem a campânula leve. O lugar no ciclo separa.
estados:
  - nome: B3
    ciclos: [{ extras: [b3], fases: true }]
    som: galope-b3
    texto: |
      **Logo depois da B2.** Fala de ventrículo **dilatado**, com pressão de enchimento alta.

      Em criança e adulto jovem pode ser normal.
  - nome: B4
    ciclos: [{ extras: [b4], fases: true }]
    som: galope-b4
    texto: |
      **Logo antes da B1.** Fala de ventrículo **rígido**: hipertensão grave, isquemia, estenose aórtica.

      Depende do átrio. Some na fibrilação atrial.
:::

::: pergunta
titulo: A B2 virou duas. E daí?
texto: Na área pulmonar, a B2 se divide quando o paciente inspira e volta a ser uma só quando ele expira.
ciclos:
  - { rotulo: Inspiração, extras: [b2-dividida] }
  - { rotulo: Expiração }
opcoes:
  - texto: É o desdobramento normal
    certa: true
    retorno: Aparece na inspiração e some na expiração.
  - texto: É uma comunicação interatrial
    retorno: Na comunicação interatrial, a divisão não muda com a respiração. Aqui ela muda.
  - texto: É um bloqueio do ramo esquerdo
    retorno: No bloqueio do ramo esquerdo é ao contrário. A divisão aparece na expiração.
explica: >-
  Inspirar traz mais sangue para o lado direito. O ventrículo direito demora mais para esvaziar,
  e a valva pulmonar fecha um pouco depois da aórtica.
:::

::: compara
titulo: Três jeitos de dividir a B2
texto: Sempre na área pulmonar, comparando inspiração e expiração.
estados:
  - nome: Normal
    ciclos:
      - { rotulo: Inspiração, extras: [b2-dividida] }
      - { rotulo: Expiração }
    som: desdobramento-b2
    texto: "**Aparece na inspiração** e some na expiração. Quase toda criança tem."
  - nome: Fixo
    ciclos:
      - { rotulo: Inspiração, extras: [b2-dividida] }
      - { rotulo: Expiração, extras: [b2-dividida] }
    texto: "**Igual nos dois tempos.** É a marca da comunicação interatrial."
  - nome: Paradoxal
    ciclos:
      - { rotulo: Inspiração }
      - { rotulo: Expiração, extras: [b2-dividida] }
    texto: "**Aparece na expiração.** Pense em bloqueio do ramo esquerdo ou estenose aórtica acentuada."
:::

::: pergunta
titulo: A ausculta dele acabou?
texto: Você ouviu o paciente deitado de costas, nos focos clássicos. O que ainda falta?
opcoes:
  - texto: Nada, os focos cobrem tudo
    retorno: Os focos são pontos de referência. E a posição muda qual parte do coração encosta na parede.
  - texto: Repetir os focos com ele em pé
    retorno: Ficar em pé ajuda em algumas manobras. Mas não aproxima nem a ponta nem a base da parede.
  - texto: De lado, à esquerda, e sentado, inclinado para a frente
    certa: true
    retorno: Três posições, sempre.
explica: |
  **De lado, para a esquerda:** a ponta encosta na parede. É a posição da B3, da B4 e do ruflar mitral, com a campânula.

  **Sentado, inclinado e sem ar no peito:** a base encosta. É a posição dos sopros da aorta e do atrito pericárdico.
depois:
  figura: posicao-de-lado
:::

::: fim
titulo: O som tinha endereço
desfecho: >-
  A B3 apareceu de lado, com a campânula leve, quando a frequência caiu. Em um homem de 62 anos com falta de ar,
  isso aponta para insuficiência cardíaca. Procure jugular cheia, crepitações e edema, e discuta o caso no mesmo dia.
linhas:
  - "**Carótida primeiro:** a bulha que bate com a onda é a B1."
  - "**Aperte o diafragma para os agudos, só encoste a campânula para os graves.**"
  - "**Três posições:** de costas, de lado para a esquerda e sentado, inclinado para a frente."
:::

::: resumo
linhas:
  - "**Ache a B1 com a carótida.** B1 é TUM, B2 é TA, e a sístole fica no silêncio curto."
  - "**Diafragma apertado para agudos. Campânula só encostada para graves** (B3, B4 e ruflar)."
  - "**Três posições:** de costas, de lado para a esquerda e sentado, inclinado para a frente."
imagem: ausculta-cardiaca-1
:::

::: gaveta
titulo: Como auscultar
resumo: Ordem, posições e quatro perguntas por ponto
passos:
  - Silêncio na sala, receptor na pele, olivas bem ajustadas.
  - Ache o ictus antes. Ele diz onde fica o foco mitral.
  - Percorra o precórdio com o diafragma, sem pular a beira esquerda do esterno.
  - "Em cada ponto, pergunte: como está a B1? E a B2? Há algo a mais na sístole? E na diástole?"
  - Volte à ponta com a campânula, só encostada.
  - "Mude a posição: lado esquerdo e, depois, sentado, inclinado e sem ar no peito."
  - Siga para o pescoço, a axila esquerda e o dorso.
imagem: fig-17-2
blocos:
  - "manobra:Ausculta cardíaca sistemática"
  - "ilustracao:fig-17-2"
  - "checklist:Ausculta cardíaca: roteiro de 10 pontos"
:::

::: gaveta
titulo: Os cinco focos
resumo: Onde cada valva se ouve melhor
pontos:
  - "**Aórtico:** 2º espaço direito, junto ao esterno."
  - "**Pulmonar:** 2º espaço esquerdo, junto ao esterno."
  - "**Aórtico acessório:** entre o 3º e o 4º espaço esquerdo, junto ao esterno."
  - "**Tricúspide:** base do apêndice xifoide, um pouco à esquerda."
  - "**Mitral:** no ictus. Normalmente, 5º espaço esquerdo, na linha hemiclavicular."
  - "**B1 se julga na ponta. B2, na base.** O desdobramento, só na área pulmonar."
blocos:
  - "conceito:Os focos e as áreas vizinhas"
  - "ilustracao:ausculta-cardiaca-1"
  - "entendimento:Onde cada bulha se avalia"
:::

::: gaveta
titulo: B1 e B2
resumo: Quem fecha, como soa, como separar
pontos:
  - "**B1 (TUM):** mitral e tricúspide. Bate com a carótida. Mais grave e mais longa."
  - "**B2 (TA):** aórtica e pulmonar. Mais aguda, curta e seca."
  - "**Sístole:** o silêncio curto. Acima de 120 por minuto, os dois silêncios se igualam."
  - "**Na dúvida:** vá ao 2º espaço esquerdo, onde a B2 é mais forte, e volte sem perdê-la."
sons:
  - { arquivo: bulhas-normais, nome: Bulhas normais }
imagem: fig-17-3
blocos:
  - "conceito:A chave é reconhecer B1 e B2"
  - "som:bulhas-normais"
  - "conceito:Como as bulhas se formam"
  - "ilustracao:fig-17-3"
:::

::: gaveta
titulo: Diafragma ou campânula
resumo: Aperte para agudos, só encoste para graves
pontos:
  - "**Diafragma, apertado:** B1, B2, cliques, estalidos e a maioria dos sopros."
  - "**Campânula, só encostada:** B3, B4 e o ruflar da estenose mitral."
  - "**Teste da pressão:** o som sumiu quando você apertou a campânula? Era grave."
imagem: fig-17-4
blocos:
  - "conceito:Diafragma ou campânula"
  - "ilustracao:fig-17-4"
  - "pense:1"
:::

::: gaveta
titulo: B2 desdobrada
resumo: Normal, fixa, constante e paradoxal
pontos:
  - "**Normal:** aparece na inspiração e some na expiração."
  - "**Constante e variável:** nos dois tempos, maior na inspiração. Bloqueio do ramo direito."
  - "**Fixa:** igual nos dois tempos. Comunicação interatrial; também estenose pulmonar."
  - "**Paradoxal:** aparece na expiração. Bloqueio do ramo esquerdo ou estenose aórtica acentuada."
  - "**Onde:** só na área pulmonar."
sons:
  - { arquivo: desdobramento-b2, nome: Desdobramento normal }
blocos:
  - "conceito:O desdobramento fisiológico"
  - "som:desdobramento-b2"
  - "tabela:Desdobramentos patológicos de B2"
  - "sinal:Desdobramento fixo de B2"
:::

::: gaveta
titulo: B3 e B4
resumo: Depois da B2 ou antes da B1
pontos:
  - "**B3:** logo depois da B2. Ventrículo dilatado. Pode ser normal em criança e adulto jovem, mas não é esperada depois dos 40 anos."
  - "**B4:** logo antes da B1. Ventrículo rígido. Some na fibrilação atrial."
  - "**Como ouvir:** campânula leve, na ponta, com o paciente sobre o lado esquerdo."
  - "**De que lado vem?** Galope que aumenta na inspiração é do ventrículo direito."
sons:
  - { arquivo: galope-b3, nome: Galope por B3 }
  - { arquivo: galope-b4, nome: Galope por B4 }
blocos:
  - "conceito:Quando o ritmo passa a ter três tempos"
  - "sinal:Ritmo de galope por B3"
  - "som:galope-b3"
  - "sinal:Galope atrial por B4"
  - "som:galope-b4"
:::

::: gaveta
titulo: Bulha forte, fraca ou que varia
resumo: O que muda a intensidade de B1 e de B2
pontos:
  - "**B1 forte:** taquicardia, hipertireoidismo, PR curto, estenose mitral com valva flexível."
  - "**B1 fraca:** insuficiência cardíaca, PR longo, obesidade, enfisema, derrame pericárdico."
  - "**B1 que varia:** irregular na fibrilação atrial, regular no bloqueio atrioventricular total."
  - "**B2 forte:** hipertensão arterial no foco aórtico, hipertensão pulmonar no foco pulmonar."
  - "**B2 fraca:** estenose aórtica calcificada, estenose pulmonar, obesidade, enfisema."
blocos:
  - "tabela:Intensidade das bulhas: o que altera"
  - "entendimento:Fibrilação atrial × bloqueio atrioventricular total"
:::

::: gaveta
titulo: Estalido e atrito
resumo: Estenose mitral e pericardite
pontos:
  - "**Estalido de abertura mitral:** curto, agudo e seco, no começo da diástole. É o achado que mais aponta para estenose mitral. Some se a valva calcifica."
  - "**Atrito pericárdico:** som raspado, de couro novo, na sístole e na diástole. Procure com o paciente sentado, inclinado e sem ar no peito."
  - "**O atrito não afasta derrame** nem tamponamento."
sons:
  - { arquivo: atrito-pericardico, nome: Atrito pericárdico }
imagem: ausculta-cardiaca-2
blocos:
  - "sinal:Estalido de abertura mitral"
  - "sinal:Atrito pericárdico"
  - "ilustracao:ausculta-cardiaca-2"
  - "som:atrito-pericardico"
:::

::: gaveta
titulo: Erros comuns
resumo: Cinco jeitos de não ouvir
passos:
  - Auscultar sobre a roupa ou com barulho na sala.
  - "Apertar a campânula: some o que você foi procurar."
  - Ficar só nos cinco focos.
  - Procurar desdobramento da B2 na ponta. Ali ela é sempre única.
  - Auscultar em uma posição só.
blocos:
  - "conceito:Cinco erros frequentes"
  - "perola:1"
  - "relampago:1"
:::

::: gaveta
titulo: Por que fixo e por que paradoxal
resumo: O mecanismo dos dois desdobramentos
nivel: completo
pontos:
  - "**Fixo:** na comunicação interatrial, o lado direito recebe volume extra nos dois tempos. A pulmonar atrasa sempre igual."
  - "**Paradoxal:** no bloqueio do ramo esquerdo, a aórtica fecha por último. Inspirar atrasa a pulmonar, e as duas se encontram."
blocos:
  - "conceito:Por que o desdobramento fixo é fixo"
  - "conceito:Por que o desdobramento paradoxal é ao contrário"
:::

::: gaveta
titulo: O que B3 e B4 dizem na prática
resumo: Uma vai e vem, a outra fica
nivel: completo
pontos:
  - "**B3** aumenta a chance de fração de ejeção baixa. Costuma sumir quando a congestão é tratada."
  - "**B4** é durável. Não prevê bem a pressão de enchimento nem a gravidade da estenose aórtica."
blocos:
  - "conceito:O que B3 e B4 significam na prática"
:::

::: gaveta
titulo: Cliques, rumor venoso e constritiva
resumo: Sons que imitam doença, e um que denuncia
nivel: completo
pontos:
  - "**Clique no meio ou no fim da sístole:** muda com a posição e a respiração. Prolapso valvar."
  - "**Ruído de ejeção, no começo da sístole:** aorta ou artéria pulmonar."
  - "**Rumor venoso:** zumbido no pescoço, some ao deitar ou ao comprimir a jugular. Não é doença."
  - "**Pericardite constritiva:** som seco, um pouco antes de onde cairia a B3, preso à ponta e ao xifoide."
blocos:
  - "conceito:Estalidos e cliques sistólicos"
  - "conceito:Rumor venoso e ruído da pericardite constritiva"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as três frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
