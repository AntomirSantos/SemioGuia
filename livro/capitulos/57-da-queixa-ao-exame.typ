#import "../modelo.typ": *

#capitulo("Da queixa ao exame", id: "da-queixa-ao-exame",
  pergunta: "“Estou com uma dor aqui.” E agora, o que eu examino?")

#dino("lupa", "Primeiro, o freio")[“Meu carro está fazendo um barulho.” O bom mecânico não desmonta o motor. Ele testa o *freio*, e só depois procura o parafuso solto.]

=== O barulho do carro

O barulho pode ser uma bobagem. Quase sempre é. Mesmo assim, o mecânico começa pelo freio. Não porque ele seja o mais provável, e sim porque *errar nele custa mais caro*.

Com a queixa é igual. Existem duas listas na sua cabeça. Uma é a do que é *mais comum*. A outra é a do que *não pode passar*. Elas quase nunca são a mesma. #idx("raciocínio clínico, a partir da queixa")

O exame completo do #ver("o-exame-completo") é para quando há tempo. No plantão, você tem uma queixa, poucos minutos e outra pessoa na fila. Aí vale o exame *dirigido*. Quem escolhe o que examinar é a pergunta que você quer responder.

=== Três perguntas para qualquer queixa

+ *Parece grave?* Responda da porta, com os sinais vitais na mão.
+ *O que não pode esperar?* Esse é o freio. Procure primeiro, mesmo achando improvável.
+ *O que muda a conduta?* Examine o que muda o próximo passo. O resto pode ficar para depois.

#alarme("Cinco sinais que valem para qualquer queixa")[
- Respiração de *25 por minuto ou mais*, que não cede~#cp(7)
- *Confusão ou sonolência* que não existia ontem~#cp(43, 52)
- *Pressão caindo* com pulso rápido~#cp(5, 6)
- *Língua azul*~#cp(20)
- *Manchas roxas* que não somem ao apertar, em quem tem febre~#cp(10)

Achou um? A queixa espera. #conferir[Monitor, acesso venoso, oxigênio se faltar, e ajuda agora.]
]

=== A queixa pode morar longe da doença

Dentro do corpo, vários fios entram na mesma altura da medula. O cérebro conhece bem o endereço da pele, e mal o dos órgãos. Na dúvida, *ele culpa o lugar que conhece*. É a dor referida (#ver("queixa-principal-e-hda")). #idx("dor referida")

#figura("da-queixa-ao-exame-1", largura: 92%, onde: "aqui")[Em coral, o lugar que dói, com o nome técnico. Logo abaixo, o que você também precisa examinar. *O local que dói e parece normal* é a melhor pista de que a doença mora em outro lugar.]

=== Como usar as fichas

São 30 queixas. Cada ficha tem quatro partes, sempre na mesma ordem: *o que não pode esperar, o que perguntar, o que examinar* e *o que muda a conduta*. O número entre parênteses é o capítulo que ensina o gesto. No canto de cima, os casos para treinar.

#block(sticky: true)[As fichas são um mapa, e não uma lista completa. *O mapa não anda por você.* Achou algo fora dele? Siga o achado.]

#mapas-indice()

#alem("Por que o raro vem primeiro")[
Imagine duas doenças. A primeira explica 95 de cada 100 casos e passa sozinha. A segunda explica 1 em cada 100 e mata em horas. Quem procura só a primeira acerta quase sempre. *E perde justamente quem poderia salvar.*

Por isso, a ordem do exame não segue só a frequência. Segue também o tamanho do estrago. Um gesto de dez segundos, como olhar a jugular ou apertar uma mancha, custa pouco e protege muito.
]

=== Peito, ar e pressão

#mapa("Dor no peito", "dor-no-peito", casos: ("peso-no-peito-que-ela-chamou-de-azia", "dor-que-mudou-de-lugar", "pressao-que-sumia-na-inspiracao", "pulmao-que-sumiu-do-lado-direito"),
  perigo: [infarto, aorta que rasga, embolia do pulmão, pneumotórax, tamponamento.],
  pergunte: [
    - Começou de uma vez, já no máximo? Ou cresceu?
    - Vai para o braço, o queixo, as costas?
    - Piora com esforço? Ao respirar fundo?
    - Suor frio, falta de ar, desmaio?
    - #conferir[Mulher, idoso e diabético podem ter só enjoo, cansaço ou queimação.]
  ],
  examine: [
    - Pressão *nos dois braços* e pulsos dos quatro membros~#cp(5, 28)
    - Jugular~#cp(19)
    - Sopro novo, terceira bulha, atrito~#cp(17, 18)
    - Os dois lados do tórax: movimento, som, murmúrio~#cp(20, 22, 23)
    - Uma perna inchada~#cp(30)
  ],
  muda: [
    - #conferir[*Eletrocardiograma em até 10 minutos,* em todos.]
    - *Braços com pressões diferentes e sopro novo:* pense na aorta. #conferir[Nada que afine o sangue antes da imagem.]
    - *Um lado com som de tambor e sem murmúrio:* pneumotórax.
    - *Jugular cheia e pressão caindo:* tamponamento ou pneumotórax. É agora.
    - *Doer ao apertar* não encerra a investigação.
  ])

#mapa("Falta de ar", "falta-de-ar", casos: ("noite-sentado-na-cadeira", "falta-de-ar-que-o-torax-nao-explicava", "sibilo-que-parou-de-tocar", "dispneia-e-base-muda", "falta-de-ar-que-cresceu-devagar", "adolescente-que-respirava-fundo"),
  perigo: [garganta fechando, asma grave, pneumotórax, pulmão encharcado, embolia.],
  pergunte: [
    - De repente ou aos poucos?
    - Piora deitado? Acorda à noite sem ar?
    - Febre, catarro, chiado?
    - Quanto fumou na vida?
    - Viagem, cirurgia, perna inchada?
  ],
  examine: [
    - Respiração em 60 segundos. Ele termina a frase?~#cp(7, 8)
    - Esforço e cor da língua~#cp(20)
    - Ruído no pescoço ao *inspirar*~#cp(23)
    - Jugular, terceira bulha, inchaço~#cp(17, 19)
    - Os dois lados do tórax~#cp(21, 22, 23)
  ],
  muda: [
    - *Asma que parou de chiar,* com sonolência: exaustão, e não melhora.
    - *Terceira bulha com jugular cheia:* é o coração.
    - *Surdo sem frêmito:* derrame ou pulmão murcho. *Surdo com frêmito forte:* pneumonia.
    - *Pulmão limpo e respiração funda e rápida:* pense em acidose, anemia e embolia.
  ])

#mapa("Tosse e sangue no catarro", "tosse", casos: ("tosse-de-oito-semanas",),
  perigo: [sangue em quantidade, tuberculose, câncer, corpo estranho.],
  pergunte: [
    - Há quantas semanas?
    - Catarro: quanto, de que cor, com sangue?
    - Febre no fim do dia, suor à noite, perda de peso?
    - Quanto fuma? Com o que trabalha?
    - Engasgou? #conferir[Começou remédio para a pressão?]
  ],
  examine: [
    - Ausculte, peça uma tosse, ausculte de novo~#cp(23)
    - Percuta os dois lados~#cp(22)
    - Ponta dos dedos: baqueteamento~#cp(20)
    - Linfonodos, atrás da clavícula~#cp(11)
    - Garganta e seios da face~#cp(12, 14)
  ],
  muda: [
    - #conferir[*Três semanas ou mais:* pesquise tuberculose.]
    - *Chiado em um ponto só:* corpo estranho ou tumor.
    - *Baqueteamento* ou *linfonodo atrás da clavícula:* imagem do tórax sem demora.
    - *Voz rouca que não volta:* laringe e tireoide.
  ])

#mapa("Coração disparado ou desmaio", "palpitacao-e-desmaio", casos: ("sincope-pulso-irregular", "coracao-disparado-e-pescoco-quente", "sopro-que-ninguem-tinha-ouvido"),
  perigo: [arritmia, estenose aórtica, embolia, hemorragia, açúcar baixo no sangue.],
  pergunte: [
    - Fazia o quê na hora? Esforço, em pé, sentado?
    - O coração disparou antes?
    - Voltou logo, ou ficou confuso?
    - Remédios? Fezes pretas? Menstruação atrasada?
    - #conferir[Alguém da família morreu de repente, ainda jovem?]
  ],
  examine: [
    - Pulso por 60 segundos, comparado com o coração~#cp(6)
    - Pressão deitado e *em pé, aos 3 minutos*~#cp(5)
    - Sopro. Cresce com a força?~#cp(18)
    - Tireoide, tremor, pele quente~#cp(15)
    - Palidez e, na dúvida, toque~#cp(10, 42)
    - Glicemia~#cp(43)
  ],
  muda: [
    - #conferir[*Desmaio no esforço, com sopro:* ecocardiograma antes da alta.]
    - *Pulso todo irregular, com déficit:* fibrilação atrial até prova em contrário.
    - *Queda de mais de 20 na máxima, ou de mais de 10 na mínima, em pé:* procure remédio, sangue e água que faltam.
    - #conferir[*Febre, agitação e bócio:* crise da tireoide. É emergência.]
  ])

#mapa("Pressão muito alta", "pressao-alta", casos: ("crise-hipertensiva", "dor-no-alto-da-barriga-na-gestacao"),
  perigo: [cérebro, coração, pulmão, rim, olho ou aorta sofrendo *agora*. Na grávida, pré-eclâmpsia.],
  pergunte: [
    - Dor no peito ou falta de ar?
    - Dor de cabeça nova, visão turva, fraqueza?
    - Está urinando menos?
    - Parou o remédio? Sente dor?
    - Pode estar grávida?
  ],
  examine: [
    - Meça de novo, com calma, manguito certo, *nos dois braços*~#cp(5)
    - Consciência, fala e força~#cp(43, 46)
    - Fundo de olho~#cp(44)
    - Jugular, terceira bulha, estertores~#cp(17, 19, 23)
    - No jovem: pulso do punho com o da virilha~#cp(28)
  ],
  muda: [
    - *Órgão sofrendo:* emergência. O número, sozinho, não decide.
    - #conferir[*Número alto, pessoa bem e exame normal:* não é emergência. Ajuste o remédio e marque o retorno. Baixar depressa pode fazer mal.]
    - #conferir[*Grávida com dor de cabeça, luzes na visão ou dor no alto da barriga:* hospital agora.]
  ])

#mapa("Pressão caindo", "choque", casos: ("pressao-que-nao-subia-com-nada", "placas-que-subiram-em-dez-minutos", "pressao-que-sumia-na-inspiracao", "idoso-que-nao-teve-febre"),
  perigo: [hemorragia, infecção, tamponamento, pneumotórax, alergia grave, infarto.],
  pergunte: [
    - Febre, tosse, dor ao urinar?
    - Sangue, vômito, diarreia?
    - Comida, picada ou remédio há pouco?
    - Toma corticoide? Parou de repente?
    - Dor no peito, nas costas, na barriga?
  ],
  examine: [
    - *Jugular: cheia ou vazia?*~#cp(19)
    - Mãos frias ou quentes. Cor da pele~#cp(10)
    - Respiração e consciência~#cp(7, 43)
    - Pulso paradoxal~#cp(6)
    - Os dois lados do tórax~#cp(23)
    - Barriga. Pode estar grávida?~#cp(27, 41)
  ],
  muda: [
    - *Jugular cheia:* a bomba falhou ou algo a aperta. Tamponamento, pneumotórax, infarto, embolia.
    - *Jugular vazia:* falta volume, ou os vasos abriram. Hemorragia, infecção, alergia.
    - #conferir[*Placas que coçam com pressão baixa:* anafilaxia. Adrenalina no músculo da coxa, já.]
    - #conferir[*Não sobe com soro, e a pele escureceu:* pense na suprarrenal.]
  ])

=== Barriga, urina e pelve

#mapa("Dor de barriga", "dor-de-barriga", casos: ("dor-que-caminhou", "barriga-de-tabua", "barriga-que-parou", "dor-desproporcional-ao-exame", "dor-que-atravessou-para-as-costas", "atraso-que-ninguem-perguntou"),
  perigo: [perfuração, aneurisma, gestação fora do útero, intestino sem sangue, obstrução. E o infarto.],
  pergunte: [
    - Começou de repente? Mudou de lugar?
    - Parou de soltar gases? Vomita?
    - Quando foi a última menstruação?
    - Cirurgia antiga, hérnia, pedra na vesícula, álcool?
    - Fica imóvel ou se contorce?
  ],
  examine: [
    - Pressão, pulso, temperatura~#cp(5, 6, 7)
    - *Virilhas e bolsa,* sempre~#cp(40)
    - Cicatrizes, ondas, ruídos~#cp(24)
    - Tosse e batida leve~#cp(27)
    - Tambor sobre o fígado~#cp(25)
    - Massa que se expande~#cp(26)
  ],
  muda: [
    - *Parede que não cede:* cirurgião agora.
    - *Dor enorme com barriga mole:* pense no intestino sem sangue.
    - *Pode engravidar?* Faça o teste.
    - *Idoso:* exame fraco não tranquiliza. Baixe o limiar para a imagem.
    - *Dúvida?* Reexamine em poucas horas. A mudança é o melhor sinal.
  ])

#mapa("Sangue no vômito ou nas fezes", "sangramento-digestivo", casos: ("vomito-que-veio-preto",),
  perigo: [hemorragia grande, varizes do esôfago.],
  pergunte: [
    - Que cor? Vivo, borra de café, piche?
    - Quanto e quantas vezes?
    - Anti-inflamatório? Remédio que afina o sangue?
    - Álcool, doença do fígado?
    - O intestino mudou? Perdeu peso?
  ],
  examine: [
    - Pulso e pressão, deitado e em pé~#cp(5, 6)
    - Palidez~#cp(10)
    - Aranhas vasculares, baço, barriga d'água~#cp(10, 25, 26)
    - *Toque. E a luva*~#cp(42)
  ],
  muda: [
    - *Fezes pretas como piche:* sangrou lá em cima.
    - #conferir[*Pulso rápido com pressão ainda normal:* a perda já pode ser grande. Dois acessos e sangue reservado.]
    - *Sangue vivo em quem tem hemorroida:* a hemorroida não exclui o tumor.
  ])

#mapa("Pele e olhos amarelos", "ictericia", casos: ("febre-ictericia-e-calafrio",),
  perigo: [infecção das vias da bile, fígado que parou de funcionar.],
  pergunte: [
    - Urina escura, fezes claras, coceira?
    - Dor? Febre com calafrio?
    - Remédio novo, chá, álcool?
    - Transfusão, seringa, viagem?
    - Perdeu peso?
  ],
  examine: [
    - Olho, freio da língua e palato, com luz natural~#cp(10)
    - Vesícula lisa, que se palpa~#cp(26)
    - Borda do fígado e baço~#cp(26)
    - Barriga d'água~#cp(25)
    - Está confuso?~#cp(43)
  ],
  muda: [
    - #conferir[*Amarelo com febre e dor:* infecção da bile. Hospital hoje, antibiótico e drenagem.]
    - *Vesícula lisa e sem dor:* a bile está entupida.
    - #conferir[*Amarelo e confuso:* falência do fígado. Hospital agora.]
    - *Só a pele amarela,* com olho e boca poupados: não é icterícia.
  ])

#mapa("Problemas para urinar", "urina", casos: ("jato-que-ficou-fraco",),
  perigo: [urina presa, infecção com calafrio, nervos da coluna apertados.],
  pergunte: [
    - Arde? O jato enfraqueceu? Levanta à noite?
    - Sangue na urina?
    - Febre, calafrio, dor nas costas?
    - Começou algum remédio?
    - Perna fraca? Períneo dormente?
  ],
  examine: [
    - Bexiga: som surdo embaixo, no meio~#cp(25)
    - Batida leve nas costas~#cp(27)
    - Próstata: tamanho, sulco, nó, dor~#cp(42)
    - Genital~#cp(40)
    - Sensibilidade em sela, reflexos~#cp(33, 46)
  ],
  muda: [
    - *Próstata dura, com nó:* câncer até a biópsia.
    - *Próstata que dói muito, com febre:* não massageie.
    - *Urina presa com pernas fracas:* coluna, hoje.
    - *Idoso confuso:* procure a bexiga cheia.
    - *Muita urina, sede e perda de peso:* diabetes.
  ])

#mapa("Dor ou caroço na virilha e na bolsa", "virilha-e-bolsa", casos: ("dor-que-acordou-o-menino",),
  perigo: [torção do testículo, hérnia presa.],
  pergunte: [
    - De repente? *Há quantas horas?*
    - Já aconteceu antes e passou sozinho?
    - Vomitou?
    - O caroço some ao deitar?
    - Ardor, secreção, febre?
  ],
  examine: [
    - De pé, em repouso e tossindo~#cp(40)
    - Altura e posição dos testículos, reflexo cremastérico~#cp(40)
    - O dedo passa por cima do caroço?~#cp(40)
    - A luz atravessa?~#cp(40)
    - Barriga e linfonodos~#cp(11, 27)
  ],
  muda: [
    - *Dor súbita na bolsa:* torção até o Doppler. #conferir[Suspeita forte não espera a imagem.]
    - *Hérnia que não volta e dói:* cirurgia.
    - *Testículo duro e sem dor:* câncer até prova em contrário.
    - *Varicocele à direita,* ou que não esvazia ao deitar: procure um tumor.
  ])

#mapa("Sangramento, corrimento ou dor na pelve", "pelve", casos: ("atraso-que-ninguem-perguntou", "dor-no-alto-da-barriga-na-gestacao"),
  perigo: [gestação fora do útero, infecção da pelve, hemorragia.],
  pergunte: [
    - *Data da última menstruação.* Pode estar grávida?
    - Quantos absorventes por dia?
    - Dor de um lado? Febre? Desmaio?
    - Secreção: cor, cheiro, coceira?
    - Já faz mais de 1 ano sem menstruar?
  ],
  examine: [
    - Pulso, pressão, palidez~#cp(5, 6, 10)
    - Barriga~#cp(27)
    - Espéculo: de onde vem o sangue?~#cp(41)
    - O colo dói ao mexer? Há algo ao lado do útero?~#cp(41)
  ],
  muda: [
    - *Teste de gravidez* em toda mulher que pode engravidar.
    - *Colo que dói:* infecção ou gestação fora do útero.
    - *Sangrou depois da menopausa:* câncer até prova em contrário.
    - *Toque normal* não afasta tumor de ovário. A queixa continua? Peça o ultrassom.
  ])

=== Febre e pele

#mapa("Febre", "febre", casos: ("febre-e-nuca-dura", "dor-que-nao-cabia-na-mancha", "idoso-que-nao-teve-febre", "febre-arrastada-e-sopro-novo", "febre-na-crianca"),
  perigo: [infecção no sangue, meningite, infecção profunda da pele, endocardite.],
  pergunte: [
    - Há quantos dias? Como sobe e desce?
    - Calafrio de tremer a cama?
    - O que dói?
    - Viagem, animal, contato com doente?
    - Remédio novo? Válvula, cateter, defesa baixa?
  ],
  examine: [
    - Respiração, pressão, consciência~#cp(5, 7, 43)
    - *A pele inteira*~#cp(10)
    - Nuca~#cp(48)
    - Garganta, ouvidos, linfonodos~#cp(11, 14)
    - Sopro novo e pulmão~#cp(18, 23)
    - Barriga, batida nas costas, juntas~#cp(27, 32)
  ],
  muda: [
    - *Manchas que não somem ao apertar:* emergência.
    - #conferir[*Sopro novo:* hemoculturas antes do antibiótico.]
    - #conferir[*Dor muito maior que a mancha:* infecção profunda. Cirurgião agora.]
    - *Idoso sem febre* também pode ter infecção grave.
    - *Mais de 1 semana:* muda a lista de causas~#cp(7)
  ])

#mapa("Manchas na pele", "pele", casos: ("placas-que-subiram-em-dez-minutos", "dor-que-nao-cabia-na-mancha"),
  perigo: [petéquias com febre, alergia grave, pele que se solta, infecção profunda.],
  pergunte: [
    - Há quanto tempo? Muda de lugar em horas?
    - Coça ou dói?
    - Remédio novo nas últimas semanas?
    - Febre?
    - Sol, planta, animal, viagem, contato?
  ],
  examine: [
    - *Aperte: some ou não some?*~#cp(10)
    - Tire toda a roupa~#cp(10)
    - Boca, olhos e genital~#cp(13, 14, 40)
    - Dor além da borda da mancha
    - Pressão e respiração~#cp(5, 7)
  ],
  muda: [
    - *Não some, e há febre:* emergência.
    - #conferir[*Placas com falta de ar, vômito ou pressão baixa:* anafilaxia. Adrenalina já.]
    - #conferir[*Boca em carne viva depois de um remédio:* suspenda o remédio e encaminhe à emergência.]
    - #conferir[*Pinta que mudou de cor, borda ou tamanho:* dermatologista sem demora.]
  ])

=== Cabeça e mente

#mapa("Dor de cabeça", "dor-de-cabeca", casos: ("pior-dor-de-cabeca-da-vida", "febre-e-nuca-dura", "consulta-dos-dezoito-segundos", "olho-vermelho-que-doia"),
  perigo: [hemorragia, meningite, pressão alta dentro do crânio, carótida que se abriu, glaucoma.],
  pergunte: [
    - É a pior da vida? Em quanto tempo chegou ao máximo?
    - Mudou de jeito?
    - Pior de manhã, com vômito sem enjoo?
    - Febre? Trauma? Gravidez?
    - #conferir[Mais de 50 anos, com dor ao mastigar?]
  ],
  examine: [
    - Consciência e nuca~#cp(43, 48)
    - Pupilas e fundo de olho~#cp(13, 44)
    - Campo visual, um olho de cada vez~#cp(44)
    - Força e marcha~#cp(46, 48)
    - Artéria temporal, seios da face, mandíbula~#cp(12)
    - Pressão~#cp(5)
  ],
  muda: [
    - #conferir[*Forte e de repente:* tomografia hoje, com a nuca livre ou rígida.]
    - *Febre e confusão:* meningite. Nuca livre não afasta.
    - #conferir[*Papila borrada:* imagem hoje, antes da punção.]
    - *Pupila pequena e pálpebra caída, com dor no pescoço:* carótida.
    - #conferir[*Artéria temporal dura e dolorida:* arterite. Há risco de perder a visão.]
  ])

#mapa("Fraqueza, boca torta ou fala enrolada", "fraqueza", casos: ("braco-que-caiu-as-sete-da-manha", "dor-nas-costas-que-molhou-a-cama"),
  perigo: [AVC, medula apertada, açúcar baixo, fraqueza que chega à respiração.],
  pergunte: [
    - *A que horas foi visto bem pela última vez?*
    - Um lado ou os dois?
    - Dormência? Urina presa?
    - Dor nas costas ou no pescoço?
    - Começou nos pés e subiu?
  ],
  examine: [
    - Glicemia, já~#cp(43)
    - Boca torta: *olhe a testa*~#cp(12, 45)
    - Braços estendidos, olhos fechados~#cp(46)
    - Fala: entende, repete, dá nome?~#cp(43)
    - Reflexos e planta do pé~#cp(46)
    - Linha de dormência no tronco~#cp(47)
  ],
  muda: [
    - *De repente, de um lado:* AVC até prova em contrário. #conferir[Acione o protocolo de AVC na hora.]
    - *Testa lisa junto com a boca torta:* nervo da face. Proteja o olho.
    - *Duas pernas fracas, com dormência ou urina presa:* medula. #conferir[Ressonância da coluna hoje.]
    - #conferir[*Fraqueza que sobe, sem reflexos:* vigie a respiração.]
  ])

#mapa("Tontura", "tontura", casos: ("tontura-que-vinha-em-crises",),
  perigo: [AVC do cerebelo, hemorragia, arritmia.],
  pergunte: [
    - *Roda, escurece ou desequilibra?*
    - Sem parar ou em crises? De quanto tempo?
    - O que provoca: virar na cama, levantar?
    - Zumbido, ouvido tapado?
    - Que remédios toma?
  ],
  examine: [
    - *Roda sem parar:* impulso da cabeça, nistagmo, altura dos olhos~#cp(45)
    - *Escurece ao levantar:* pressão em pé, pulso, palidez~#cp(5, 6, 10)
    - *Desequilibra:* Romberg, marcha, pés~#cp(47, 48)
    - Ouvido e audição~#cp(14, 45)
  ],
  muda: [
    - *Roda sem parar, e o olho fica firme no impulso:* AVC até prova em contrário.
    - *Cai mesmo sentado:* cerebelo ou tronco. É agora.
    - #conferir[*Crises curtas ao virar na cama:* vertigem posicional. A manobra confirma, e outra trata.]
    - *Audição que piora a cada crise, com zumbido:* síndrome de Ménière.
  ])

#mapa("Não responde, ou convulsiona", "coma-e-convulsao", casos: ("convulsao-que-nao-parava", "lavoura-pupila-e-saliva"),
  perigo: [açúcar baixo, crise que não para, hemorragia, meningite, veneno.],
  pergunte: [
    _A quem viu:_
    - Como começou? De um lado só?
    - Quanto durou? Acordou entre as crises?
    - Pancada? Febre?
    - Diabetes, epilepsia, remédio que acabou?
    - Álcool que faltou? Comprimidos? Veneno?
  ],
  examine: [
    - *Glicemia, já*~#cp(43)
    - Glasgow: olhos, fala, movimento~#cp(43)
    - Pupilas~#cp(13, 44)
    - Ritmo da respiração~#cp(7)
    - Um lado mexe menos?~#cp(46)
    - Nuca, *só se não houve trauma*~#cp(48)
    - Pele: petéquias, picadas, suor~#cp(10)
  ],
  muda: [
    - #conferir[*Crise que passa de 5 minutos:* não vai parar sozinha. Trate agora.]
    - *Pupila diferente ou um lado parado:* imagem sem demora.
    - *Pupila pequena e respiração lenta:* opioide.
    - #conferir[*Pupila pequena com muita saliva e suor:* veneno de lavoura.]
    - #conferir[*8 pontos ou menos:* a via aérea está em risco.]
  ])

#mapa("Confusão ou esquecimento", "confusao", casos: ("quieta-demais-no-leito-8", "memoria-que-a-familia-notou"),
  perigo: [açúcar baixo, infecção, AVC, falta de álcool ou de remédio.],
  pergunte: [
    _À família:_
    - *Desde quando?* Vai e volta no mesmo dia?
    - Que remédio começou ou parou?
    - Caiu? Bebe?
    - Ainda paga contas, cozinha, acha o caminho?
    - Anda triste, sem gosto pelas coisas?
  ],
  examine: [
    - Glicemia, temperatura, respiração~#cp(7, 43)
    - *Atenção:* meses de trás para a frente~#cp(43)
    - Pulmão, bexiga e reto~#cp(23, 25, 42)
    - CAM antes. Mini-Cog só sem delirium~#cp(51)
    - Ouve? Enxerga?~#cp(14, 44)
  ],
  muda: [
    - *Horas ou dias, oscila, desatento:* delirium. Procure a causa hoje.
    - *Meses ou anos, e atrapalha a vida:* demência. Procure as causas que têm volta.
    - *Queixa muito e acerta os testes:* depressão.
    - *Fala sem nexo de uma hora para outra:* AVC até prova em contrário.
  ])

#mapa("Tristeza, medo ou vontade de morrer", "tristeza", casos: ("pergunta-que-faltava-fazer", "duas-cervejas-que-eram-oito"),
  perigo: [plano de suicídio, falta de álcool, psicose nova, violência em casa.],
  pergunte: [
    _A sós:_
    - *Já pensou em tirar a própria vida?* Há plano, meio, data?
    - Perdeu o gosto pelas coisas? Come, dorme?
    - Já teve fase de energia demais?
    - Quanto bebe?~#cp(4)
    - Alguém o machuca?
  ],
  examine: [
    - Rosto, roupa, movimentos~#cp(49)
    - Humor, afeto, pensamento~#cp(50)
    - Vozes, visões, ideias fixas~#cp(50)
    - Tireoide~#cp(15)
    - Tremor e suor~#cp(47, 50)
  ],
  muda: [
    - #conferir[*Plano, meio ou data:* não o deixe sozinho. Afaste os meios e chame a psiquiatria.]
    - *Vê bichos, treme e transpira:* falta de álcool. É o corpo, e é urgente.
    - *Dor que anda pelo corpo, com exames normais:* pergunte pelo humor.
    - #conferir[*Fase de energia demais no passado:* pense em transtorno bipolar antes de prescrever antidepressivo.]
  ])

=== Cansaço, caroço e inchaço

#mapa("Cansaço ou perda de peso", "cansaco-e-peso", casos: ("cansaco-que-a-palidez-explicava", "quilos-que-sumiram-sem-explicacao"),
  perigo: [sangramento escondido, diabetes descontrolado, tuberculose, câncer, depressão grave.],
  pergunte: [
    - Quantos quilos, em quanto tempo? Queria emagrecer?
    - Come menos, ou come igual?
    - Sede e muita urina?
    - Febre, suor à noite, tosse?
    - Fezes pretas? Menstruação forte?
    - Sono, humor, gosto pelas coisas?
  ],
  examine: [
    - Peso de hoje e o antigo~#cp(9)
    - Palidez na pálpebra~#cp(10)
    - Boca, *sem a prótese*~#cp(14)
    - Linfonodos, atrás da clavícula~#cp(11)
    - Tireoide e pulso~#cp(6, 15)
    - Mamas, barriga e toque~#cp(26, 38, 42)
    - Coração e jugular~#cp(17, 19)
  ],
  muda: [
    - *Olho corado* não afasta anemia. Peça o hemograma.
    - *Linfonodo atrás da clavícula:* não observe, investigue.
    - *Perda de peso com sede e muita urina:* diabetes.
    - *Exame todo normal:* volte à história e ao humor.
  ])

#mapa("Um caroço", "caroco", casos: ("caroco-no-pescoco", "carocinho-que-ela-achou-no-banho"),
  perigo: [caroço que aperta a garganta, hérnia presa, câncer.],
  pergunte: [
    - Há quanto tempo? Está crescendo?
    - Dói? Some às vezes?
    - Febre, suor, perda de peso?
    - Rouquidão, dificuldade para engolir?
    - Fuma, bebe? Câncer na família?
  ],
  examine: [
    - *Sete linhas:* onde, tamanho, toque, borda, mexe, dói, pele~#cp(39)
    - *Pescoço:* sobe com o gole? Com a língua?~#cp(15)
    - Boca inteira~#cp(14)
    - A região que o linfonodo drena~#cp(11)
    - *Mama:* sentada e deitada~#cp(38)
  ],
  muda: [
    - *Duro, preso ou irregular:* não espere.
    - *Atrás da clavícula:* investigue sempre.
    - *No pescoço, há mais de 4 semanas:* punção com agulha fina.
    - *Na mama:* todo nódulo é suspeito até prova em contrário.
    - *Não doer* não tranquiliza.
  ])

#mapa("Inchaço", "inchaco", casos: ("panturrilha-que-inchou-na-viagem", "noite-sentado-na-cadeira"),
  perigo: [lábios e língua inchando, coágulo na perna, perna azul e enorme.],
  pergunte: [
    - Uma perna ou as duas?
    - Pior de manhã, no rosto? À tarde, nas pernas?
    - Falta de ar? Dorme com quantos travesseiros?
    - Urina pouca ou com espuma?
    - Remédio novo? Viagem, cirurgia?
  ],
  examine: [
    - *Jugular:* é ela que divide as causas~#cp(19)
    - Cacifo: perna, sacro, pálpebra~#cp(19)
    - Fita métrica nas duas panturrilhas~#cp(30)
    - Barriga d'água e fígado~#cp(25, 26)
    - Pulsos, antes de comprimir~#cp(28)
  ],
  muda: [
    - *Jugular cheia:* coração ou pulmão.
    - *Jugular normal com barriga d'água:* fígado.
    - *Rosto inchado ao acordar:* rim.
    - *Uma perna só, há dias:* ultrassom das veias hoje.
    - #conferir[*Lábios ou língua:* a via aérea vem primeiro.]
  ])

=== Pernas, juntas e costas

#mapa("Dor ou ferida na perna", "perna", casos: ("perna-que-esfriou", "perna-engessada-que-doia-demais", "dor-que-obriga-a-parar-na-esquina", "ferida-no-pe-que-nao-doia"),
  perigo: [artéria fechada, músculo inchado dentro do gesso, coágulo, gangrena úmida.],
  pergunte: [
    - De repente? *A que horas?*
    - Dói ao andar e passa ao parar?
    - Dói deitado e alivia com a perna pendurada?
    - Gesso, pancada?
    - Diabetes, cigarro?
  ],
  examine: [
    - Pulsos, dos dois lados~#cp(28)
    - Temperatura e cor, comparando~#cp(29, 31)
    - Sensibilidade e movimento dos dedos~#cp(31, 47)
    - De pé: varizes~#cp(30)
    - Sola e entre os dedos~#cp(29, 37)
    - Ferida: onde, que borda, dói?~#cp(29, 30)
  ],
  muda: [
    - *Pálida, fria e sem pulso, de repente:* 4 a 6 horas. Cirurgião vascular agora.
    - #conferir[*Dor que cresce dentro do gesso:* abra agora. Pulso presente não tranquiliza.]
    - *Dor deitado, que alivia com a perna pendente:* a perna está em risco.
    - *Ferida redonda que não dói:* nervo doente. Examine o outro pé.
  ])

#mapa("Dor nas juntas", "juntas", casos: ("ombro-que-nao-deixa-tocar", "joelho-do-sabado", "maos-que-amanhecem-duras", "braco-que-nao-alcanca-o-varal"),
  perigo: [junta infectada, fratura.],
  pergunte: [
    - Uma, poucas ou muitas?
    - *Quantos minutos* até soltar de manhã?
    - Somou uma à outra, ou pulou?
    - Trauma? Inchou na hora?
    - Febre, secreção, diarreia, olho vermelho?
  ],
  examine: [
    - Calor e líquido, comparando os lados~#cp(32)
    - Você move, ele move: o que prende?~#cp(32)
    - Mão: ponta, meio ou base~#cp(35)
    - Dor no joelho: *gire o quadril*~#cp(36)
    - Ombro, tornozelo e pé~#cp(34, 37)
  ],
  muda: [
    - *Uma junta só, quente e inchada:* punção com urgência, mesmo que pareça gota.
    - *Só o movimento dele prende:* tendão. *Os dois presos:* junta.
    - *Rigidez longa que poupa a ponta dos dedos:* pense em artrite reumatoide.
    - *Ombro que se move bem e dói:* procure no peito e na barriga.
  ])

#mapa("Dor nas costas", "costas", casos: ("dor-nas-costas-que-molhou-a-cama",),
  perigo: [raízes da bacia apertadas, aorta, infecção, câncer, fratura.],
  pergunte: [
    - *“Você sente o papel higiênico? O xixi mudou?”*
    - A dor desce pela perna?
    - Piora no repouso ou no esforço?
    - Febre, câncer no passado, perda de peso?
    - Queda? Corticoide por muito tempo?
  ],
  examine: [
    - De pé, com as costas descobertas~#cp(33)
    - Batida leve sobre os rins~#cp(27, 33)
    - Levante a perna esticada~#cp(33, 48)
    - Ponta dos pés e calcanhares~#cp(33)
    - Reflexos e sensibilidade em sela~#cp(33, 46)
    - *Mão na barriga:* a aorta~#cp(26)
  ],
  muda: [
    - #conferir[*Períneo dormente ou urina alterada:* ressonância e neurocirurgia hoje.]
    - *Massa que pulsa, com dor:* aorta. #conferir[Cirurgia vascular agora.]
    - *Piora no repouso, em jovem:* inflamação.
    - *Nenhuma bandeira vermelha:* a maioria passa em cerca de 8 semanas.
  ])

=== Olho, ouvido e garganta

#mapa("Olho vermelho ou visão que caiu", "olho", casos: ("olho-vermelho-que-doia", "olho-que-nao-se-mexia-direito"),
  perigo: [glaucoma agudo, irite, ferida da córnea, infecção da órbita.],
  pergunte: [
    - Dói de verdade, ou arranha?
    - A visão caiu? De repente?
    - A luz incomoda? #conferir[Vê arco-íris em volta das lâmpadas?]
    - Lente de contato, cisco, pancada?
    - Um olho ou os dois? Secreção?
  ],
  examine: [
    - *Visão, um olho de cada vez,* antes de tudo~#cp(44)
    - Onde está o vermelho~#cp(13)
    - Pupila: tamanho, forma, reação~#cp(13)
    - Ilumine o olho são: dói no outro?~#cp(13)
    - O olho se move para todos os lados? Está saltado?~#cp(13, 44)
  ],
  muda: [
    - *Vermelho em volta da córnea, dor ou pupila menor:* oftalmologista hoje.
    - *Enxergar bem* não afasta doença grave.
    - #conferir[*Olho saltado, que dói e não se mexe direito:* infecção da órbita. Hospital e imagem.]
    - #conferir[*Colírio com corticoide ou anestésico:* não prescreva por conta própria.]
  ])

#mapa("Garganta, ouvido, nariz e voz", "garganta-e-ouvido", casos: ("voz-que-nao-voltou", "crianca-que-babava-sentada"),
  perigo: [garganta fechando, difteria, mastoidite, câncer.],
  pergunte: [
    - Consegue engolir a própria saliva?
    - Febre? Há quantos dias?
    - A voz mudou há quantas semanas?
    - É de um lado só?
    - Fuma e bebe?
  ],
  examine: [
    - Placa: passa da amígdala?~#cp(14)
    - Puxe a orelha e palpe a mastoide~#cp(14)
    - Sussurro, Rinne e Weber~#cp(14)
    - Boca, sem a prótese~#cp(14)
    - Linfonodos e tireoide~#cp(11, 15)
  ],
  muda: [
    - #conferir[*Baba, senta inclinado e faz ruído ao inspirar:* não abaixe a língua. Chame quem abre a via aérea.]
    - *Ferida na boca há 4 a 6 semanas:* biópsia.
    - *Rouquidão que não passa:* laringe e tireoide.
    - *Ouvido normal que dói:* dentes, mandíbula e garganta.
    - *Secreção fétida de um lado só, em criança:* corpo estranho.
  ])

=== A criança e a conversa difícil

#mapa("Criança que não está bem", "crianca", casos: ("bebe-que-parou-de-mamar", "crianca-que-babava-sentada", "febre-na-crianca", "adolescente-que-respirava-fundo", "bebe-que-nao-ganha-peso"),
  perigo: [esforço para respirar, desidratação grave, meningite, açúcar baixo, violência.],
  pergunte: [
    - Mama ou bebe? Brinca? Dorme demais?
    - Quantas fraldas molhadas hoje?
    - Há quantos dias? Vacinas?
    - Quanto pesava antes?
    - Quem cuida dela?
  ],
  examine: [
    - Respiração, esforço e cor, *antes do choro*~#cp(53, 54)
    - Moleira, olhos, turgor~#cp(9, 12, 54)
    - *A pele inteira*~#cp(10)
    - Barriga, virilhas e bolsa~#cp(27, 40)
    - Ouvidos e garganta *por último*~#cp(53)
    - Peso na curva~#cp(54)
  ],
  muda: [
    - *Quieta demais* é pior do que chorando.
    - *Moleira tensa com febre:* pense em meningite, mesmo sem nuca dura.
    - #conferir[*A história não explica a lesão:* pense em violência. Proteja e notifique.]
    - *Peso que cruzou a curva para baixo:* investigue.
    - *Febre com manchas que não somem:* emergência.
  ])

#mapa("Queixa demais, ou queixa nenhuma", "queixa-demais", casos: ("consulta-dos-dezoito-segundos", "queixa-que-veio-na-porta", "lista-de-nove-queixas", "filha-que-respondia-por-ele", "duas-cervejas-que-eram-oito"),
  perigo: [ideia de morte, violência, doença grave dita na porta de saída.],
  pergunte: [
    - “O que mais o preocupa?”
    - “O que o senhor acha que é?”
    - “O que mudou para vir hoje?”
    - “Tem mais alguma coisa?” *Antes* de examinar
    - Um momento a sós
  ],
  examine: [
    - Estado geral e sinais vitais, *sempre*~#cp(5, 6, 7, 8)
    - O rosto, enquanto ele fala de cada queixa~#cp(49)
    - Humor e pensamento~#cp(50)
    - A região da queixa principal, de verdade
  ],
  muda: [
    - *Muitas queixas:* escolham juntos o que resolver hoje, e marque a volta para o resto.
    - *Queixa antiga que mudou de jeito:* é um evento novo~#cp(2)
    - *Frase dita na porta:* sente-se de novo.
    - *A família responde por ele:* faça a pergunta a ele.
  ])

=== O erro mais comum

#pegadinha[*Parar no primeiro diagnóstico que serve.* A dor passou com antiácido? O infarto também pode aliviar por um tempo. O dedo encontrou hemorroida? O tumor pode estar logo acima. Quando tudo encaixar depressa, faça uma pergunta a mais: “O que eu não olhei?”]

#procurar(titulo: "Quatro pistas de que você está no lugar errado")[
- O lugar que dói parece normal.
- A dor é maior do que o exame.
- É a segunda ou a terceira volta pela mesma queixa.
- Um sinal vital não combina com o diagnóstico.
]

#passos(
  [Parece grave?], [Aja antes de terminar a história.],
  [O que não pode esperar?], [Diga duas ou três doenças em voz alta.],
  [Que pergunta separa essas doenças?], [Começo, hora, o que piora, o que vem junto.],
  [Que gesto muda a conduta?], [Faça esse primeiro.],
  [O lugar que dói está normal?], [Procure longe dele.],
  [Combina com os sinais vitais?], [Não combina? Volte ao começo.],
  [Expliquei quando voltar?], [Diga os sinais de alarme com palavras simples.],
)

#dica[Escolha uma ficha por dia. Leia só o nome da queixa e feche o livro. Diga o que não pode esperar, três perguntas e três gestos. Depois, abra e confira.]

#must[
- *Comum e grave são duas listas.* A grave vem primeiro.
- *Sinais vitais* antes da hipótese.
- *Jugular* em toda falta de ar, todo choque e todo inchaço.
- *Glicemia* em todo confuso, desmaiado ou fraco.
- *Teste de gravidez* em toda dor de barriga de quem pode engravidar.
- *Virilhas e bolsa* em toda dor de barriga.
- *A pele inteira* em toda febre.
- *Hora do começo* em toda fraqueza, perna fria e dor no testículo.
- *Lugar que dói e parece normal:* procure longe.
- *Segunda volta pela mesma queixa:* recomece do zero.
]

#gravar[Parece grave? O que mata? O que muda?][são três perguntas para começar, e não para terminar. Elas não substituem a história nem o exame completo.]

#caso("“Já é o terceiro remédio para o ouvido”")[
Homem de 61 anos, dor no ouvido direito há dois meses. Usou três frascos de gotas, de três consultas. “Alivia um dia e volta.” Fuma um maço por dia desde os 20 anos.
][O ouvido está normal. O que você examina agora?][
+ *Ouça o tempo.* Dois meses e três consultas. A segunda volta já pedia recomeçar do zero.
+ *Toque antes de olhar.* Puxar a orelha não dói. Apertar o trago também não. A mastoide é livre. O tímpano é normal.
+ *O lugar que dói está normal.* Então a dor mora em outro lugar: dentes, mandíbula, garganta.
+ *Conte os cigarros.* Um maço por dia, por 41 anos: *41 anos-maço*.
+ *Examine a boca inteira,* sem a prótese. No lado direito da língua, bem atrás, há uma ferida de 2 cm, dura, que ele não sentia.
+ *Desça ao pescoço.* Um linfonodo de 3 cm, à direita, duro, que não se move.
+ *O que fica:* ferida que não cicatriza, em quem fuma, com linfonodo duro do mesmo lado. É câncer até a biópsia dizer que não.
+ *Conduta:* #conferir[encaminhamento urgente para o especialista em cabeça e pescoço, com biópsia da ferida. O quarto frasco de gotas não entra na receita.]
]

#treino("da-queixa-ao-exame")
