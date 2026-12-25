#import "../modelo.typ": *

#capitulo("Ectoscopia", id: "ectoscopia",
  pergunta: "O que dá para saber de um paciente da porta do quarto, sem encostar nele?")

#dino("lupa", "Dez segundos de porta")["Esse piorou desde ontem." Nenhum aparelho foi usado. Olhar assim não é dom, é treino, e começa agora.]

=== Olhar a casa antes de entrar

Antes de entrar em uma casa, você olha da calçada. Luz acesa? Janela quebrada? Telhado torto? Só depois visita cada cômodo. A *ectoscopia*, também chamada de exame físico geral, é esse olhar da calçada. Ela responde uma pergunta que nenhum estetoscópio responde: *como está esta pessoa, vista inteira?* #idx("ectoscopia", "exame físico geral")

Ela não espera a hora do exame. Começa quando o paciente entra: como anda, como senta, que cara traz, se termina a frase sem parar para respirar.

O exame completo se faz com a pessoa deitada, sentada, em pé e caminhando. Se ela não consegue, você adapta a posição. Não adapta a obrigação de ver o corpo todo, inclusive as costas.

#tabela("O que entra na ectoscopia", (1.1fr, 2.6fr),
  [Bloco], [Itens],
  [*Impressão global*], [Estado geral, consciência, fala],
  [*Forma e postura*], [Fácies, biotipo, postura em pé, posição preferida no leito],
  [*Medidas*], [Peso, altura, cintura, panturrilha (#ver("antropometria-e-hidratacao"))],
  [*Superfície*], [Pele, mucosas, unhas, veias (#ver("pele-mucosas-e-faneros")) e linfonodos (#ver("linfonodos"))],
  [*Movimento*], [Marcha e movimentos involuntários],
)

=== Estado geral: escreva o adjetivo e a prova

O *estado geral* é a soma de tudo o que você percebeu antes de dividir a pessoa em partes. Usa três graus: bom, regular ou mau (BEG, REG, MEG). #idx("estado geral")

Ele serve para três coisas. Mostra o quanto a doença atingiu o corpo todo. Dá o alerta quando os outros sinais são poucos. E ajuda no prognóstico: bom estado geral em uma doença grave indica boa reserva.

O problema é que cada examinador vê de um jeito. Quando dois avaliam a "aparência de doente", a concordância é só moderada, com *kappa* de 0,52 a 0,64. O kappa mede o quanto dois observadores concordam além do acaso, e 1 seria concordância total.

A solução não é abandonar o item. É nunca deixá-lo sozinho. "Mau estado geral: emagrecido, prostrado, suando, não senta sem ajuda." *O adjetivo comunica. A descrição sustenta.*

=== A escada da consciência

Entre acordado e em coma existem degraus. Chamar todos de "sonolento" apaga a informação mais útil: para que lado o paciente está indo.

A técnica é uma só: *aumente o estímulo até ter resposta e registre o menor que funcionou*. Fale. Fale alto e chame pelo nome. Toque. Por último, use um estímulo doloroso leve. #idx("nível de consciência")

#tabela("Os degraus", (1.1fr, 2.8fr),
  [Grau], [Como reconhecer],
  [*Obnubilação*], [Está acordado, mas com o alerta um pouco reduzido],
  [*Sonolência*], [Desperta fácil, responde razoavelmente e volta a dormir],
  [*Confusão mental*], [Desatento, lento, perdido no tempo e no espaço],
  [*Torpor*, ou estupor], [Só desperta com estímulo forte, mas *ainda se move sozinho*],
  [*Coma*], [Não desperta com estímulo forte e *não se move sozinho*],
)

A escala de coma de Glasgow, que transforma isso em número, está no #ver("consciencia-e-estado-mental").

=== A fala entrega sem manobra

Você já está conversando. Aproveite para ouvir *como* a pessoa fala. O defeito muda conforme o lugar da falha. #idx("disartria", "disfasia", "disfonia")

- *Disfonia:* o problema é na garganta. A voz fica rouca ou some.
- *Disartria:* o problema é nos músculos da fala ou no comando deles. Voz arrastada na doença do cerebelo, baixa e monótona no Parkinson.
- *Disfasia:* a garganta e os músculos estão bem. O cérebro é que não monta a linguagem. A pessoa não entende, não consegue se expressar ou as duas coisas. Aponta lesão no hemisfério dominante.
- *Dislalia:* troca de sons, comum na criança.

=== Fácies: quando o rosto adianta o diagnóstico

*Fácies* é o conjunto dos traços e da expressão do rosto. Algumas doenças desenham o rosto de um jeito que se reconhece da porta. #idx("fácies")

Dois cuidados antes da lista. Primeiro: *a maioria das pessoas não tem fácies nenhuma*. Se nada lembra um padrão, escreva "fácies atípica". Não invente. Segundo: mudança lenta passa despercebida por quem convive. Peça uma *foto antiga de documento* e olhe pais e irmãos. Traço de família não é doença.

#sinal("Fácies hipocrática",
  [Olhos fundos, parados, sem expressão. Nariz afilado, lábios finos e asas do nariz batendo.],
  [É o rosto da doença grave em fase avançada. Diante dela, o exame muda de ritmo: procure primeiro a causa da piora.],
  [doença grave avançada; estado agônico.])

#sinal("Fácies renal (nefrótica)",
  [Inchaço ao redor dos olhos, com palidez. *Pior pela manhã:* a pessoa amanhece com os olhos empapuçados. Na glomerulonefrite, o inchaço desce para as pernas ao longo do dia.],
  [O horário é a pista. Inchaço que amanhece no rosto fala de rim, e pode ser o primeiro sinal de um inchaço generalizado.],
  [síndrome nefrótica; glomerulonefrite aguda; outras doenças renais que retêm líquido.])

#sinal("Fácies basedowiana",
  [Olhos salientes e brilhantes, pálpebras muito abertas, rosto magro. Expressão de espanto.],
  [É o rosto do hipertireoidismo. O espanto vem da retração da pálpebra, o sinal físico de maior peso nessa doença.],
  [hipertireoidismo, em geral doença de Graves-Basedow.])

#sinal("Fácies mixedematosa",
  [Rosto arredondado, nariz e lábios grossos, pele seca e espessa, pálpebras infiltradas, ar apático.],
  [É o espelho da anterior. O hipotireoidismo infiltra onde o hipertireoidismo consome.],
  [hipotireoidismo.])

#figura("fig-08-1", largura: 100%)[Nos dois rostos de cima, olhe os *olhos*: fundos na hipocrática, inchados na renal. Os dois de baixo são opostos: hormônio da tireoide de mais e de menos.]

#sinal("Fácies cushingoide (lua cheia)",
  [Rosto redondo com traços apagados, bochechas vermelhas e, às vezes, pelos em excesso.],
  [Aponta excesso de cortisol. A causa mais comum está na caixa de remédios: *pergunte por corticoide antes de pedir qualquer hormônio*.],
  [uso prolongado de corticoide; síndrome de Cushing.])

#sinal("Fácies acromegálica",
  [Sobrancelhas salientes, maçãs do rosto e queixo grandes, nariz e orelhas aumentados.],
  [Excesso de hormônio do crescimento no adulto. Os pacientes se parecem mais entre si do que com a própria família.],
  [acromegalia.])

#sinal("Fácies parkinsoniana",
  [Cabeça inclinada para a frente e parada, olhar fixo, testa enrugada, rosto sem expressão, voz baixa.],
  [O rosto congela antes de o diagnóstico ser dito. Confira o resto: passos curtos, braços sem balanço, rigidez.],
  [doença de Parkinson; outros parkinsonismos.])

#sinal("Fácies adenoidiana",
  [Nariz pequeno e afilado, boca sempre entreaberta.],
  [É o rosto de quem respira pela boca desde criança. Leve o exame para o nariz, a garganta e os ouvidos.],
  [aumento das adenoides, com respiração bucal crônica.])

#sinal("Fácies leonina",
  [Pele espessa, com nódulos que confluem, mais numerosos na testa. Sobrancelhas que caem, nariz alargado, lábios grossos, pouca barba.],
  [É a fácies da hanseníase em sua forma com mais bacilos. A *queda das sobrancelhas* ajuda a separá-la de outros rostos infiltrados.],
  [hanseníase virchowiana.])

#sinal("Fácies esclerodérmica",
  [Rosto imóvel, como de múmia. Pele dura e colada, lábios repuxados, nariz fino, pálpebras presas.],
  [A pele endurecida apaga a expressão.],
  [esclerose sistêmica.])

#figura("fig-08-2", largura: 100%)[Olhe o que aconteceu com os *traços*. Na cushingoide, somem na lua cheia. Na acromegálica, crescem. Na parkinsoniana, param. Na esclerodérmica, ficam presos na pele dura.]

Na lista clássica entra ainda a *fácies de depressão*: cabeça baixa, cantos da boca caídos, olhar sem brilho, preso em um ponto distante.

#figura("fig-08-3", largura: 100%)[Três rostos, três detalhes: as *sobrancelhas que caem* na leonina, a *boca sempre entreaberta* na adenoidiana e os *cantos da boca caídos* na de depressão.]

=== A posição que o paciente escolhe

*Atitude* é a posição que a pessoa adota sozinha. Só tem valor diagnóstico em duas situações: quando é *involuntária* ou quando *alivia um sintoma*. O resto é costume. #idx("atitude e decúbito preferido")

Por isso existe uma pergunta que resolve: *"o senhor fica assim porque é confortável ou porque melhora alguma coisa?"*

#tabela("Posições que contam uma história", (1.2fr, 2fr, 1.8fr),
  [Atitude], [Como a pessoa fica], [Por quê],
  [*Ortopneica*], [Sentada, pés no chão, mãos apoiadas. Ou recostada em vários travesseiros], [Falta de ar deitada: insuficiência cardíaca, asma, ascite volumosa],
  [*Genupeitoral*], [De joelhos, tronco dobrado sobre as coxas], [Derrame pericárdico: ajuda o coração a encher],
  [*De cócoras*], [A criança se agacha no meio do esforço], [Cardiopatia que causa cianose, como a tetralogia de Fallot. Alivia a falta de oxigênio],
  [*Deitada sobre o lado que dói*], [Sobre o hemitórax doente], [Dor da pleura: o peso limita o movimento daquele lado],
  [*De costas, pernas dobradas*], [Coxas dobradas sobre a barriga], [Inflamação na pelve e no peritônio],
  [*De bruços*], [Às vezes com um travesseiro na barriga], [Cólica intestinal],
)

#alarme("Atitudes involuntárias que mudam o plantão")[
- *Passiva:* a pessoa fica exatamente como foi deixada. Inconsciência ou coma.
- *Opistótono:* o corpo arqueia para trás, apoiado na cabeça e nos calcanhares. Tétano ou meningite.
- *Em gatilho:* cabeça para trás, pernas dobradas, tronco encurvado. Irritação das meninges, mais comum na criança.
]

#figura("fig-08-4", largura: 100%)[Quatro posições com motivo. As três primeiras são escolha, porque *aliviam*. No opistótono não há escolha: ele é *involuntário*, e é urgência.]

=== Biotipo: onde procurar o coração

O *biotipo* não é estética nem prognóstico. É anatomia. A forma de fora acompanha a posição dos órgãos por dentro. #idx("biotipo")

- *Brevilíneo:* pescoço curto, tórax largo, membros curtos. Pense em Sancho Pança. O coração fica mais deitado.
- *Longilíneo:* pescoço longo, tórax estreito, membros longos. Pense em Dom Quixote. O coração fica mais em pé.
- *Mediolíneo:* o equilíbrio entre os dois.

Quem define o biotipo antes de procurar o ictus, procura no lugar certo.

#figura("fig-08-5", largura: 100%)[O mesmo coração em três corpos. Siga a inclinação dele: mais deitado no brevilíneo, mais em pé no longilíneo. O *ictus* muda de lugar junto.]

=== Postura e marcha

Com a pessoa em pé, olhe a coluna de lado e por trás. *Cifose* é a curva para trás exagerada, a corcunda. *Lordose* é o encurvamento contrário. *Escoliose* é o desvio para o lado. O hábito postural é a causa mais comum da cifose, mas infecção, tumor e formas congênitas entram na lista. #idx("cifose", "lordose", "escoliose")

Depois peça que caminhe *pelo menos 5 metros*, ida e volta, de preferência descalça. Descreva antes de dar nome: base larga ou estreita, tamanho do passo, altura do pé, balanço dos braços, simetria.

#tabela("Marchas com nome", (1.1fr, 2.3fr, 1.6fr),
  [Marcha], [O que você vê], [Pense em],
  [*Ceifante*], [A perna desenha um semicírculo, e o braço quase não balança], [Acidente vascular cerebral],
  [*Atáxica*], [Cambaleia, base larga, olhos no chão], [Cerebelo, neuropatia, labirinto],
  [*Propulsiva*], [Corpo rígido para a frente, passos curtos que aceleram], [Doença de Parkinson],
  [*Talonante*], [Base larga, calcanhares batem com força], [Perda da sensibilidade profunda],
  [*Em tesoura*], [Pernas duras que se cruzam], [Paralisia cerebral, esclerose múltipla],
  [*Anserina*], [O quadril cai a cada passo], [Fraqueza da cintura pélvica],
  [*Claudicante*], [Uma perna pisa mais leve], [Dor em osso, músculo ou articulação],
  [*Pequenos passos*], [Passada curta, corpo adiante, tendência a cair], [Senilidade, doença de Alzheimer],
)

As marchas voltam com detalhe no #ver("marcha-e-sinais-meningeos").

#pegadinha[Chamar de "marcha senil" qualquer idoso que anda devagar. É diagnóstico de exclusão. Muita gente envelhece sem isso, e a lentidão pode ser Parkinson, artrose ou perda de músculo.]

#fazer("Ectoscopia, em ordem")[
+ Boa luz, porta fechada, mãos lavadas à vista do paciente.
+ Observe desde a chegada: andar, sentar, cumprimentar.
+ Forme a impressão de estado geral e escreva o que a sustenta.
+ Defina o nível de consciência, aumentando o estímulo aos poucos.
+ Ouça a fala: timbre, articulação, conteúdo.
+ Olhe o rosto de frente e de perfil.
+ Defina o biotipo.
+ Repare na posição escolhida e pergunte por quê.
+ Em pé: postura e curvas da coluna.
+ Caminhando: 5 metros, ida e volta.
+ Anote qualquer movimento involuntário e quando ele apareceu.
]

#procurar(titulo: "Os dez segundos da porta")[
- Como a pessoa ocupa a cama ou a cadeira?
- Ela respira com esforço?
- Que cor tem?
- Que expressão traz?
- O que faz com as mãos?
]

#alem("Fácies raras que ninguém esquece")[
- *Miastênica:* as duas pálpebras caem, e a pessoa franze a testa e levanta a cabeça para enxergar.
- *Da paralisia facial periférica:* um lado não fecha o olho, a boca é puxada para o lado são e o sulco do nariz se apaga.
- *Pseudobulbar:* crises de riso ou choro que a pessoa não controla e tenta conter.
- *Da síndrome de Down:* fendas palpebrais oblíquas e olhos afastados.
- *Etílica:* olhos vermelhos, rosto corado, hálito característico, voz pastosa.

Alguns nomes antigos ofendem pessoas por origem ou deficiência. O achado continua útil. O nome se troca pela descrição.
]

#alem("Movimentos involuntários: como descrever")[
Primeiro decida se é mesmo involuntário. Depois veja o grupo. *Hipocinético* é movimento de menos: o Parkinson. *Hipercinético* é movimento a mais, sem fraqueza nem rigidez.

Descreva por eixos: rítmico ou não, contínuo ou em crises, em repouso ou na ação, lento ou rápido, amplo ou curto, acordado ou dormindo.

O último eixo separa os *tiques* de quase todo o resto: a pessoa consegue segurar por um tempo, com desconforto crescente.
]

#passos(
  [Este paciente precisa de ajuda agora?], [Fácies hipocrática, esforço para respirar, torpor ou atitude passiva mudam a ordem do exame. Estabilize antes.],
  [Qual é o estado geral, e o que prova isso?], [Um adjetivo e três achados.],
  [Em que degrau está a consciência?], [Registre o menor estímulo que teve resposta. É isso que o próximo plantão vai comparar.],
  [O rosto lembra um padrão?], [Se não lembra, é fácies atípica. Se lembra, compare com uma foto antiga.],
  [A posição alivia algo?], [Pergunte. Sem alívio e sem ser involuntária, não conta.],
  [Como ele anda?], [Descreva base, passo, braços e simetria. O nome vem depois.],
)

#dica[Antes da primeira pergunta, fique dez segundos em silêncio, só olhando. Nenhum outro momento da consulta devolve tanto por tão pouco.]

#must[
- *Estado geral:* sempre o adjetivo *e* o que o sustenta.
- *Torpor se move sozinho. Coma, não.*
- *Olhos inchados ao acordar:* pense em rim.
- *Rosto em lua cheia:* pergunte por corticoide primeiro.
- *Fácies hipocrática e atitude passiva:* gravidade. Pare e aja.
- *Atitude só conta se alivia ou se é involuntária.*
- *Marcha senil é diagnóstico de exclusão.*
]

#gravar[Olhe inteiro antes de olhar por partes.][a impressão geral orienta, mas engana. Examinadores experientes discordam. O que ela sugere precisa ser confirmado no exame de cada sistema.]

#caso("“Atitude ortopneica, sugere causa cardíaca”")[
Visita da manhã. O paciente do leito 9 está sentado na beira da cama, tronco para a frente, apoiado em um travesseiro dobrado. O interno já escreve: "atitude ortopneica, sugere causa cardíaca".
][O registro está pronto?][
+ *O que se vê:* uma posição que lembra a ortopneica. Lembra, mas ainda não é.
+ *O que falta:* saber se ela alivia um sintoma. Atitude de costume não tem valor diagnóstico.
+ *A pergunta:* "o senhor está assim porque deitado falta ar?". Ele ri: dobrou o travesseiro para mexer no celular.
+ *E se a resposta fosse sim?* Aí o achado valeria muito. O próximo passo seria procurar turgência jugular, B3, estertores e inchaço.
+ *Por que importa:* cinco segundos separam o achado do acaso. O rótulo errado, escrito no prontuário, vira diagnóstico na próxima visita.
]

#treino("ectoscopia")
