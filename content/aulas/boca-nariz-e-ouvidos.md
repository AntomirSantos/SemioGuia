---
topico: cabeca-e-pescoco/exame-de-cabeca-e-pescoco/boca-nariz-e-ouvidos
revisao: pendente
minutos: 9
caso:
  titulo: “Ouço, sim”
  texto: >-
    Seu Nelson, 70 anos. Você pergunta se ele ouve bem. “Ouço, sim”, ele responde, baixinho. A filha balança a
    cabeça: em casa, a televisão grita.
  figura: homem-conta
---

::: pergunta
titulo: Em quem você acredita?
texto: Você tem dois minutos e nenhum aparelho.
opcoes:
  - texto: "Nele: conversou e respondeu a tudo"
    retorno: De frente, ele lê os seus lábios. Só conversando, o examinador deixa passar cerca de metade das perdas.
  - texto: "Em nenhum dos dois: fico atrás dele e sussurro"
    certa: true
    retorno: O teste responde pelos dois.
  - texto: "Na filha: encaminho para a audiometria e espero"
    retorno: A audiometria pode vir depois. Antes, dá para testar aqui, agora.
explica: >-
  Depois dos 65 anos, cerca de **1 em cada 3 pessoas** ouve mal, e muitas não percebem. O **teste do sussurro**
  não pede aparelho. Quem passa nele quase certamente ouve bem.
:::

::: ordena
titulo: Como sussurrar
texto: Ponha os gestos em ordem.
itens:
  - { texto: "Fique atrás dele, a um braço de distância" }
  - { texto: Tape o outro ouvido e esfregue o trago, cedo: "De frente, ele lê os seus lábios. Vá primeiro para trás." }
  - { texto: Solte o ar dos pulmões, cedo: "Falta calar o outro ouvido. Sem isso, ele escuta pelo lado bom." }
  - { texto: Sussurre três letras ou números, cedo: "De peito cheio, o sussurro sai forte demais. Solte o ar antes." }
  - { texto: Peça que ele repita, cedo: "Ele ainda não ouviu nada para repetir." }
explica: >-
  Esfregar o trago faz barulho no ouvido que fica de fora do teste. **Só tapar não basta.** Depois, faça tudo de
  novo do outro lado.
:::

::: pergunta
titulo: Ele errou uma
texto: No ouvido direito, você sussurra “4, K, 2”. Ele repete “4, A, 2”. E agora?
opcoes:
  - texto: "Está normal: ele acertou dois dos três"
    retorno: Para encerrar como normal, ele precisa acertar **os três**.
  - texto: "Ele não ouve deste lado: anoto e encaminho"
    retorno: Um erro só pode ser distração. Falta repetir o teste.
  - texto: "Ainda não sei: sussurro outro trio"
    certa: true
    retorno: Um erro, sozinho, não fecha nada.
explica: >-
  **Acertou os três?** Normal, e acabou. **Errou algum?** Repita com um ou dois trios novos. É anormal quando a
  pessoa erra **metade ou mais**. Seu Nelson errou sete de nove.
:::

::: compara
titulo: Ouça como se você fosse ele
texto: >-
  Você bate o **diapasão de 512 Hz** em algo macio e testa o ouvido direito. O som é o que **ele** ouve.
estados:
  - nome: No osso
    texto: O cabo apoiado atrás da orelha. Ele diz que ouve **forte**.
    figura: diapasao-osso
    som: diapasao-forte
  - nome: No ar
    texto: O diapasão na frente do ouvido, sem encostar. Ele diz que ouve **bem fraquinho**.
    figura: diapasao-ar
    som: diapasao-fraco
:::

::: toque
titulo: Onde o som se perde?
texto: >-
  Pelo osso, o som chega bem. Pelo ar, quase não chega. Toque na parte do ouvido que está falhando.
figura: ouvido-por-dentro
alvo: { x0: 0.33, y0: 0.3, x1: 0.6, y1: 0.68 }
zonas:
  - { x0: 0.61, y0: 0.15, x1: 1, y1: 0.75, texto: "A cóclea e o nervo receberam o som pelo osso, e ele ouviu bem. A falha está antes daqui." }
  - { x0: 0.03, y0: 0.15, x1: 0.32, y1: 0.88, texto: "A orelha só recolhe o som. Siga o caminho para dentro." }
perto: Siga o som que vem do ar. Por onde ele entra?
explica: >-
  O som do ar entra pelo **canal, pelo tímpano e pelos ossinhos**. O do osso pega um atalho até a cóclea. Se o
  osso ganha do ar, a falha está na entrada: é a perda **condutiva**. No ouvido normal, o ar ganha.
depois:
  - { forma: letra, x: 0.42, y: 0.52, texto: E, cor: alerta, rotulo: "Entrada: canal, tímpano e ossinhos" }
  - { forma: letra, x: 0.735, y: 0.57, texto: C, cor: ok, rotulo: "Cóclea, e depois o nervo" }
:::

::: pergunta
titulo: A falha está na entrada
texto: O osso ganhou do ar. Qual é o seu próximo passo?
opcoes:
  - texto: Olhar dentro do canal do ouvido
    certa: true
    retorno: Era uma **rolha de cera**.
  - texto: Indicar um aparelho auditivo
    retorno: O aparelho aumenta o som, mas a porta continua fechada. Veja antes o que há nela.
  - texto: Pedir uma ressonância do nervo da audição
    retorno: O nervo ouviu bem pelo osso. A falha está antes dele.
explica: |
  Se ele ouvisse mal, e mesmo assim o ar ganhasse, a falha estaria na **cóclea ou no nervo**. Aí, sim,
  audiometria.

  A voz dele já era uma pista. Com falha na entrada, a pessoa tende a **falar baixo**. No nervo, a **falar alto**.
:::

::: examina
titulo: Três gestos para a dor de ouvido
texto: >-
  Moça de 22 anos. O ouvido dói há dois dias, depois da piscina. Teste cada lugar. Onde está o achado?
figura: orelha
gesto: apertar
minimo: 3
pontos:
  - { nome: "Orelha, puxando", x: 0.5, y: 0.3, certa: true, resposta: "Você puxa a orelha para cima. “Ai! Aí dói.”" }
  - { nome: Trago, x: 0.355, y: 0.555, certa: true, resposta: "Você aperta, e ela afasta a cabeça: “Aí dói muito!”" }
  - { nome: Osso atrás da orelha, x: 0.585, y: 0.69, resposta: "Osso firme, sem inchaço. “Aí não dói.”" }
  - { nome: Articulação da mandíbula, x: 0.19, y: 0.53, resposta: "Ela abre e fecha a boca. Não dói." }
botao: O achado está aqui
perto: Aqui não dói. Teste os outros lugares.
explica: >-
  Dor ao **puxar a orelha** ou **apertar o trago**: otite externa, no canal. Dor no **osso de trás** pede
  pressa, porque pode ser mastoidite. Nada dói? Lembre da articulação da mandíbula.
depois:
  - { forma: letra, x: 0.5, y: 0.3, texto: "1", cor: ok, rotulo: "Orelha: otite externa" }
  - { forma: letra, x: 0.355, y: 0.555, texto: "2", cor: ok, rotulo: "Trago: otite externa" }
  - { forma: letra, x: 0.585, y: 0.69, texto: "3", cor: alerta, rotulo: "Mastoide: mastoidite" }
:::

::: pergunta
titulo: Até onde vai a placa?
texto: Duas crianças com febre e dor de garganta. Qual delas **não** volta para casa?
opcoes:
  - texto: A placa passa da amígdala
    figura: garganta-placa
    certa: true
    retorno: Ela cobre os arcos e chega à úvula.
  - texto: O pus fica só na amígdala
    figura: garganta-pus
    retorno: Pontos que **não passam da amígdala** são da amigdalite comum, que se trata em casa.
explica: >-
  Placa acinzentada que **avança sobre os arcos e a úvula** pode ser **difteria**. Pergunte das vacinas, isole e
  avise a vigilância. O soro começa no hospital, **sem esperar o exame**.
:::

::: toque
titulo: Puxe a língua para o lado
texto: >-
  Homem de 58 anos, que fuma. Você pede que ele tire a dentadura, segura a ponta da língua com gaze e olha a
  borda. Toque no que não devia estar ali.
figura: lingua-gaze
alvo: { x: 0.294, y: 0.518, raio: 0.075 }
zonas:
  - { x0: 0.66, y0: 0.15, x1: 1, y1: 0.98, texto: "Esta é a gaze, que segura a ponta. Olhe a borda da língua." }
  - { x0: 0.1, y0: 0.14, x1: 0.62, y1: 0.33, texto: "Aqui são os dentes de cima e o céu da boca. Desça para a borda da língua." }
perto: Siga a borda da língua até o fundo.
explica: >-
  É uma **úlcera**: uma ferida funda, de borda elevada. Ela só aparece para quem puxa a língua até ver o
  fundo, **dos dois lados**.
depois:
  - { forma: linha, x1: 0.294, y1: 0.97, x2: 0.294, y2: 0.63, cor: alerta, rotulo: Úlcera na borda da língua }
:::

::: pergunta
titulo: Quase não dói
texto: Ele conta que a ferida apareceu **há dois meses**, e que quase não incomoda. O que você faz?
opcoes:
  - texto: Passo uma pomada e reavalio em um mês
    retorno: Ela já teve dois meses para fechar. Mais um só atrasa a resposta.
  - texto: Peço que volte se começar a doer
    retorno: Ferida de câncer pode não doer no começo. A dor não serve de alarme.
  - texto: Encaminho para biópsia
    certa: true
    retorno: Dois meses já passam do prazo.
explica: >-
  Úlcera na boca que não fecha em **4 a 6 semanas** vai para **biópsia**, doendo ou não. O fumo aumenta o risco.
  E o jovem que não fuma não está livre: o **HPV** também causa câncer na garganta.
:::

::: pergunta
titulo: "Mancha branca: raspe"
texto: >-
  Outra pessoa tem uma placa branca na bochecha, por dentro. Você passa a espátula, e ela **não sai**. O que
  isso muda?
opcoes:
  - texto: É candidíase, e começo o antifúngico
    retorno: A candidíase **sai** com a espátula, e deixa a mucosa vermelha embaixo.
  - texto: Não é candidíase, e precisa de investigação
    certa: true
    retorno: Placa que não sai pode virar câncer.
  - texto: É resto de comida, e oriento a escovação
    retorno: Resto de comida sai com a espátula, ou até com um gole de água.
explica: >-
  Placa que não sai, e que nenhuma outra doença explica, é a **leucoplasia**. Só não confunda com o normal: muita
  gente tem uma **linha branca** na bochecha, bem na altura da mordida.
:::

::: pergunta
titulo: De uma narina só
texto: >-
  Menina de 3 anos. Há dez dias, sai catarro **de um lado só** do nariz, com cheiro ruim. O que você procura?
opcoes:
  - texto: Um objeto dentro do nariz
    certa: true
    retorno: Um feijão, uma conta, um pedaço de espuma.
  - texto: Uma sinusite, para dar antibiótico
    retorno: O antibiótico melhora por uns dias, e o cheiro volta. A causa continua lá dentro.
  - texto: Uma alergia, para lavar com soro
    retorno: A alergia dá catarro claro, dos dois lados, e sem mau cheiro.
explica: >-
  Em criança, catarro **fedido de um lado só** é corpo estranho até prova em contrário. Tape uma narina de cada
  vez e peça para puxar o ar. O lado que não passa mostra onde olhar.
:::

::: fim
titulo: Um sussurro, uma gaze e uma lanterna
desfecho: >-
  Seu Nelson tirou a rolha de cera e acertou o trio seguinte, sem errar nenhum. Em casa, a televisão voltou ao
  volume da família.
linhas:
  - "**Ouve mal?** Sussurre por trás. Osso mais forte que o ar: a falha está na entrada."
  - "**Ferida na boca** que não fecha em 4 a 6 semanas: biópsia."
  - "**Placa que passa da amígdala:** pense em difteria."
:::

::: resumo
linhas:
  - "**Audição:** sussurre três letras ou números, atrás da pessoa. Acertou todos, ouve bem."
  - "**Dor de ouvido:** puxe a orelha, aperte o trago e aperte o osso de trás."
  - "**Boca:** tire a dentadura, puxe a língua com gaze e raspe a placa branca."
imagem: boca-nariz-e-ouvidos-1
:::

::: gaveta
titulo: Como examinar a boca
resumo: Do lábio à garganta, sempre na mesma ordem
passos:
  - Boa luz, luvas, gaze e espátula. **A dentadura sai primeiro.**
  - "Lábios: puxe cada um até o fundo."
  - Bochechas, um lado e depois o outro.
  - "Céu da boca: cabeça para trás."
  - "Garganta: aperte só os **dois terços da frente** da língua."
  - "Língua: segure com gaze. Em cima, dos lados até o fundo, embaixo."
  - "Assoalho: um dedo dentro e a outra mão por fora, sob o queixo."
  - Gengivas e dentes, por fora e por dentro.
blocos:
  - "conceito:Três cavidades, uma lanterna e um abaixador"
  - "perola:1"
  - "manobra:Exame da boca e da orofaringe"
  - "checklist:Boca, nariz e ouvidos em 10 passos"
  - "conceito:A sequência que não deixa nada de fora"
:::

::: gaveta
titulo: Lábios e bochechas
resumo: O que é normal e o que não é
pontos:
  - "**Canto da boca rachado (queilite angular):** dentadura ruim, fungo ou falta de riboflavina."
  - "**Lábio de baixo endurecido e esbranquiçado:** dano do sol. Pode virar câncer."
  - "**Normal:** o carocinho em frente ao segundo molar de cima, por onde sai a saliva."
  - "**Normal:** a linha branca na altura da mordida, e pontinhos amarelados."
blocos:
  - "conceito:Lábios e mucosa jugal"
:::

::: gaveta
titulo: Língua, céu da boca e assoalho
resumo: Três faces, com a gaze na mão
pontos:
  - "**Lisa, com o canto da boca rachado:** falta de nutrientes."
  - "**Grande, com marca dos dentes:** hipotireoidismo, acromegalia ou amiloidose."
  - "**Branca por cima (saburra):** não é doença do estômago nem do fígado."
  - "**Com mapas que mudam de lugar (geográfica):** sem importância."
  - "**Caroço duro no meio do céu da boca (toro):** osso normal."
imagem: fig-14-4
blocos:
  - "conceito:Palatos, língua e assoalho"
  - "ilustracao:fig-14-4"
:::

::: gaveta
titulo: Gengivas, dentes e saliva
resumo: Pistas de doenças que estão longe da boca
pontos:
  - "**Gengiva crescida:** remédios ou leucemia."
  - "**Linha escura na gengiva:** chumbo."
  - "**Dentes de cima gastos por dentro:** ácido do estômago, por refluxo ou vômitos."
  - "**Boca seca:** aperte a parótida e a submandibular, e veja se sai saliva."
blocos:
  - "conceito:Gengivas, dentes e glândulas salivares"
:::

::: gaveta
titulo: Garganta
resumo: Até onde vai a placa?
pontos:
  - "**Pontos de pus só na amígdala:** amigdalite comum."
  - "**Placa que passa para os arcos e a úvula:** difteria, até prova em contrário."
  - "**Pus escorrendo na parede do fundo:** sinusite."
  - "**Uma amígdala bem maior que a outra:** lembre do linfoma."
imagem: fig-14-3
blocos:
  - "conceito:O abaixador, e o que ele revela"
  - "ilustracao:fig-14-3"
:::

::: gaveta
titulo: Nariz
resumo: Uma narina de cada vez
passos:
  - Olhe a forma, a pele e o risco no dorso de quem coça o nariz (rinite).
  - Tape uma narina e peça para puxar o ar. Repita do outro lado.
  - Levante a ponta com cuidado e ilumine cada narina.
  - "Criança com catarro fedido de um lado só: procure um objeto."
blocos:
  - "conceito:Inspeção externa, narinas e permeabilidade"
:::

::: gaveta
titulo: Dor de ouvido
resumo: Três gestos antes do otoscópio
pontos:
  - "**Puxar a orelha ou apertar o trago dói:** otite externa."
  - "**Apertar o osso de trás dói:** pense em mastoidite."
  - "**Nada disso dói:** teste a articulação da mandíbula."
blocos:
  - "conceito:Pavilhão, trago e mastoide"
  - "ilustracao:boca-nariz-e-ouvidos-1"
  - "pense:1"
  - "perola:2"
:::

::: gaveta
titulo: Teste do sussurro
resumo: Nenhum aparelho, dois minutos
passos:
  - Atrás da pessoa, a um braço de distância.
  - Tape o outro ouvido e esfregue o trago.
  - Solte o ar e sussurre três letras ou números.
  - "Acertou os três: normal."
  - "Errou algum: mais um ou dois trios. Metade ou mais errada é anormal."
blocos:
  - "conceito:Rastrear a audição sem aparelho"
:::

::: gaveta
titulo: Diapasão
resumo: A falha é na entrada ou no nervo?
pontos:
  - "**Rinne, no mesmo ouvido:** osso mais forte que o ar, falha na entrada (condutiva)."
  - "**Ar mais forte que o osso:** normal, ou falha na cóclea e no nervo (neurossensorial)."
  - "**Weber, na testa:** só vale em quem já ouve mal de um lado. O som vai para o lado **ruim** na condutiva, e para o **bom** na do nervo."
  - Use o de 512 Hz, batido em algo macio.
sons:
  - { arquivo: diapasao-forte, nome: Como ele ouve pelo osso }
  - { arquivo: diapasao-fraco, nome: Como ele ouve pelo ar }
imagem: fig-14-2
blocos:
  - "conceito:Os testes com diapasão, e uma divergência de técnica"
  - "ilustracao:fig-14-1"
  - "sinal:Teste de Rinne alterado (via óssea maior que a aérea)"
  - "sinal:Teste de Weber lateralizado"
  - "ilustracao:fig-14-2"
:::

::: gaveta
titulo: Feridas e manchas que mudam a conduta
resumo: O que não pode esperar
pontos:
  - "**Úlcera que não fecha em 4 a 6 semanas:** biópsia."
  - "**Placa branca que não sai:** leucoplasia. Pode virar câncer."
  - "**Placa branca que sai e deixa vermelho:** candidíase."
  - "**Mancha vermelha aveludada:** também pode virar câncer."
  - "**Mancha escura:** lembre do melanoma e do sarcoma de Kaposi."
  - "**Aftas que sempre voltam:** pense em doença de Behçet."
blocos:
  - "tabela:Lesões orais que mudam a conduta"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos com a lanterna na mão
passos:
  - Examinar a boca com a dentadura no lugar.
  - Apertar o fundo da língua.
  - Chamar toda mancha branca de leucoplasia.
  - Fazer o Weber em quem ouve bem.
  - Tapar o outro ouvido sem esfregar.
  - Chamar de resfriado o catarro fedido de um lado só.
blocos:
  - "conceito:Seis erros no exame da boca, do nariz e dos ouvidos"
  - "relampago:1"
:::

::: gaveta
titulo: Quem tem câncer de boca hoje
resumo: O perfil mudou com o HPV
nivel: completo
pontos:
  - O fumo continua sendo o grande risco, em todas as formas.
  - Cresceram os casos ligados ao **HPV 16**, em pessoas mais jovens e que não fumam.
  - Um caroço no pescoço pode ser o primeiro sinal, e pode parecer um cisto.
blocos:
  - "conceito:O câncer de boca está mudando de paciente"
:::

::: gaveta
titulo: Mau hálito
resumo: Quase sempre, a causa está na boca
nivel: completo
pontos:
  - "**Cerca de 9 em cada 10 casos:** a causa é na própria boca."
  - Procure gengiva doente, cárie e língua branca.
blocos:
  - "conceito:Halitose como dado de exame"
:::

::: gaveta
titulo: O que o otoscópio mostra
resumo: Só para saber o que pedir
nivel: completo
pontos:
  - "**Tímpano normal:** cor de pérola, brilhante, um pouco fundo no meio."
  - "**Abaulado:** otite média aguda."
  - "**Furado:** perfuração."
  - A cera pode esconder tudo isso.
blocos:
  - "conceito:A otoscopia como moldura"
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
