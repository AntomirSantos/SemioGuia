---
topico: abdome/exame-do-abdome/inspecao-e-ausculta-do-abdome
revisao: pendente
minutos: 8
caso:
  titulo: '"Virose forte"'
  texto: >-
    Mulher de 58 anos, cólicas e vômitos desde ontem. "Comi alguma coisa estragada." Já tomou soro e
    remédio para enjoo, e está para ter alta. Ninguém levantou a blusa.
  figura: barriga-globosa
---

::: ordena
titulo: Você descobre a barriga dela
texto: Quatro etapas. Toque nelas na ordem em que você faria.
itens:
  - { texto: Olhar }
  - { texto: Ouvir, cedo: "O estetoscópio vem logo. Antes, os olhos: a barriga inteira, sem encostar." }
  - { texto: Percutir, cedo: "Bater mexe no intestino e acorda ruídos que não existiam. Falta uma etapa antes." }
  - { texto: Palpar, cedo: "No resto do corpo, a mão vem cedo. Aqui ela é a última: apertar muda os ruídos e contrai a barriga." }
explica: |
  Para saber se um bebê dorme, você olha da porta e escuta. Se mexer no berço, ele acorda.

  **O intestino é esse bebê.** Um intestino parado pode roncar embaixo da mão. Por isso, no abdome, ela
  é a última.
:::

::: toque
titulo: Dê o endereço
texto: Antes de seguir, treine o mapa. Ache a **fossa ilíaca direita** dela, a casa do apêndice.
figura: barriga-visceras
alvo: { x0: 0.13, y0: 0.59, x1: 0.39, y1: 0.86 }
zonas:
  - { x0: 0.61, y0: 0.58, x1: 0.9, y1: 0.87, texto: "Altura certa, lado trocado. A barriga olha para você: a direita dela fica à sua esquerda." }
  - { x0: 0.08, y0: 0.05, x1: 0.36, y1: 0.43, texto: "Lado certo, alto demais. Atrás dessas costelas fica o hipocôndrio direito, do fígado e da vesícula." }
  - { x0: 0.64, y0: 0.05, x1: 0.92, y1: 0.43, texto: "Esse é o hipocôndrio esquerdo, do baço. Desça até o osso da bacia e troque de lado." }
  - { x0: 0.36, y0: 0.05, x1: 0.64, y1: 0.36, texto: "Esse é o epigástrio, do estômago e do pâncreas. A fossa ilíaca fica bem embaixo, junto do osso da bacia." }
  - { x0: 0.36, y0: 0.36, x1: 0.64, y1: 0.6, texto: "Aí é o meio, em volta do umbigo. Vá para baixo e para o lado, até o osso da bacia." }
  - { x0: 0.39, y0: 0.62, x1: 0.61, y1: 1, texto: "Esse é o hipogástrio, da bexiga e do útero. A fossa ilíaca fica ao lado, sobre o osso da bacia." }
  - { x0: 0.08, y0: 0.43, x1: 0.36, y1: 0.58, texto: "Quase: esse é o flanco direito. Desça mais um pouco." }
  - { x0: 0.64, y0: 0.43, x1: 0.92, y1: 0.58, texto: "Esse é o flanco esquerdo. Desça até o osso da bacia e troque de lado." }
perto: Procure o osso da bacia, do lado direito dela.
explica: >-
  Para falar rápido, use quatro quadrantes. Para raciocinar, use **nove regiões**: cada uma guarda
  poucos órgãos.
depois:
  - { forma: letra, x: 0.24, y: 0.25, texto: A, rotulo: "Hipocôndrio direito: fígado e vesícula" }
  - { forma: letra, x: 0.56, y: 0.29, texto: B, rotulo: "Epigástrio: estômago" }
  - { forma: letra, x: 0.25, y: 0.71, texto: C, cor: ok, rotulo: "Fossa ilíaca direita: ceco e apêndice" }
  - { forma: letra, x: 0.5, y: 0.94, texto: D, rotulo: "Hipogástrio: bexiga" }
:::

::: pergunta
titulo: Qual barriga tem líquido solto?
texto: Três pessoas estão deitadas, e uma, em pé. Olhe para onde cada barriga foi.
opcoes:
  - texto: Globosa
    figura: barriga-globosa
    retorno: "Esta foi toda para a frente. É uma pergunta, e não uma resposta: ar, líquido, gordura, bebê, fezes ou massa."
  - texto: Escavada
    figura: barriga-escavada
    retorno: Esta afundou abaixo das costelas. É a barriga de quem emagreceu muito.
  - texto: Em avental
    figura: barriga-avental
    retorno: Esta é a de quem está em pé. A dobra que pende sobre a coxa é gordura, e gordura não escorre.
  - texto: De batráquio
    figura: barriga-batraquio
    certa: true
    retorno: Achata no meio e escorre para os lados.
explica: >-
  Líquido solto obedece à gravidade: com a pessoa deitada, desce para os flancos. A barriga da nossa
  paciente é a **globosa**. Falta descobrir o que a encheu.
:::

::: pergunta
titulo: Uma cicatriz que ela não contou
texto: >-
  No meio da barriga há um corte antigo. "Ah, foi há vinte anos, nem lembrei." Ela tem cólica e vômitos.
  O que isso muda?
opcoes:
  - texto: Nada, depois de tanto tempo
    retorno: Por fora está tudo quieto. Por dentro, a cicatriz pode prender o intestino décadas depois.
  - texto: O intestino pode estar preso por dentro
    certa: true
    retorno: Cicatriz, cólica e vômitos, juntos.
  - texto: Uma hérnia pode ter saído pelo corte antigo
    retorno: Pode, e você veria um caroço ali quando ela tossisse. Nada saltou. Pense no lado de dentro.
explica: >-
  São as **bridas**: cordões de cicatriz que grudam e dobram o intestino. Por isso, descubra do **xifoide
  ao púbis**. Cicatrizes e hérnias ficam justamente onde a roupa cobre.
:::

::: pergunta
titulo: Abaixe os olhos até a altura da barriga
texto: Olhe a parede por alguns segundos. Ela faz careta a cada onda. O que está andando ali?
figura: onda-1
filme: { quadros: [onda-2, onda-3, onda-4, onda-5, onda-6, onda-7, onda-8], ms: 230 }
opcoes:
  - texto: O intestino, forçando passagem
    certa: true
    retorno: O relevo caminha, e dói.
  - texto: A respiração, que levanta a parede
    retorno: A respiração sobe e desce a parte de cima inteira, de uma vez. Aqui o relevo anda de um lado para o outro.
  - texto: A aorta, que bate embaixo da pele
    retorno: Em gente magra ela aparece, sempre no mesmo ponto e no ritmo do pulso. Aqui o relevo caminha.
explica: |
  São **ondas peristálticas**. Com cólica, elas aumentam **muito** a probabilidade de obstrução do
  intestino (RV 18,8).

  Só 6 em cada 100 obstruídos têm ondas. **Não ver onda não tranquiliza.**
:::

::: pergunta
titulo: Falta olhar um lugar
texto: >-
  Barriga grande, cólica e ondas. Existe um lugar que quase todo mundo deixa coberto. Qual?
opcoes:
  - texto: O umbigo, atrás de veias tortas
    retorno: Veias tortas ali falam de sangue que não passa pelo fígado. Aqui, quem não passa é o conteúdo do intestino.
  - texto: Os flancos, atrás de manchas roxas
    retorno: Vale olhar sempre. Mas mancha no flanco fala de sangramento, e as pistas dela são de intestino entupido.
  - texto: As virilhas, enquanto ela tosse
    certa: true
    retorno: Uma alça presa ali entope o intestino.
explica: >-
  **Hérnia presa** se acha com os olhos, antes de qualquer exame. Nela, nada saltou com a tosse. A
  cicatriz continua sendo a principal suspeita.
:::

::: pergunta
titulo: Agora, o estetoscópio
texto: "Ligue o som: é a barriga dela. Compare os dois desenhos. O que ela está dizendo?"
som: ruidos-metalicos
tracados:
  - { curva: ruidos-normais, rotulo: Barriga normal }
  - { curva: ruidos-metalicos, rotulo: A barriga dela }
opcoes:
  - texto: Que ela está com fome
    retorno: A fome dá roncos graves e soltos, sem hora marcada. Aqui o som é fino, cresce e termina em pingos.
  - texto: Que a passagem está estreita
    certa: true
    retorno: Líquido e gás espremidos contra o obstáculo.
  - texto: Que o intestino parou de trabalhar
    retorno: Parado, ele ficaria calado. Este trabalha demais, e a cólica vem junto.
explica: |
  É o **ruído metálico**: agudo, como pingo em torneira. Ruídos aumentados aumentam bastante a
  probabilidade de obstrução (RV 5,0).

  **A diarreia também os aumenta.** Sozinho, o som não decide.
:::

::: pergunta
titulo: Virose ou obstrução?
texto: A virose também dá cólica, vômito e ruído alto. Que pergunta separa as duas?
opcoes:
  - texto: '"Quando saiu gás pela última vez?"'
    certa: true
    retorno: 'Ela responde: "Ontem de manhã."'
  - texto: '"Quantas vezes vomitou desde ontem?"'
    retorno: Isso mede quanto líquido ela perdeu, e serve para o soro. Só que as duas doenças fazem vomitar.
  - texto: '"Alguém em casa está igual?"'
    retorno: Ajuda a pensar em virose. Mas um parente doente não impede que o intestino dela esteja preso.
explica: >-
  **Virose não prende os gases.** Cólica, vômitos, barriga que cresceu e parada de gases e fezes são
  obstrução **até prova em contrário**.
:::

::: escuta
titulo: Quanto dura o silêncio?
texto: >-
  Outro leito: homem de 40 anos, sem dor, em jejum para um exame. Ligue o som. **Aqui, 1 segundo vale
  10.** Quando você escreve "ruídos ausentes"?
figura: cintura
paciente: o homem do outro leito
segundos: 30
falas:
  - { aos: 0, texto: "Nenhum ruído." }
  - { aos: 8, texto: "Nada ainda." }
  - { aos: 15, texto: "Continua calado." }
  - { aos: 21, texto: "**Um ronco.**", chave: true }
ausculta:
  som: ruidos-normais
  x: 0.5
  y: 0.78
  comecar: Encostar o estetoscópio
  antes: Escrever "ausentes"
  depois: Escrever "presentes"
  desistiu: 'Você escreveu "ausentes" com'
  chave: O primeiro ronco
interrompeu: >-
  O estetoscópio saiu antes do primeiro ronco. No prontuário, ficou um intestino parado que não existe.
esperou: >-
  Você esperou. Quem escreve depois de dez segundos teria anotado um intestino parado que não existe.
explica: >-
  Ele não tem nada. Uma pessoa saudável pode ficar até **4 minutos** sem nenhum ruído, e fazer mais de
  30 por minuto pouco depois. "Ausentes" é palavra forte: pede escuta longa.
:::

::: pergunta
titulo: Operada há 36 horas
texto: >-
  Mulher operada da barriga. Está um pouco estufada, sem dor forte e sem febre. Você escuta por muito
  tempo, e nada. O que fazer?
tracados:
  - { curva: ruidos-ausentes }
opcoes:
  - texto: Avisar que ela obstruiu
    retorno: A obstrução costuma doer em cólica e fazer barulho, pelo menos no começo. Aqui o intestino está quieto, e tem motivo.
  - texto: Dar um laxante para o intestino pegar
    retorno: Empurrar um intestino recém-operado e parado pode machucar. Ele costuma acordar sozinho.
  - texto: Reexaminar mais tarde
    certa: true
    retorno: O intestino mexido na cirurgia demora a voltar.
explica: >-
  Depois de cirurgia no abdome, **24 a 72 horas** de silêncio são esperadas: é o **íleo paralítico**.
  Passou disso, procure a causa: infecção, potássio baixo ou falta de sangue no intestino.
:::

::: pergunta
titulo: Uma mancha sem pancada
texto: >-
  Homem de 50 anos, dor forte no alto da barriga há dois dias. Ninguém bateu nele. O que a mancha conta?
figura: mancha-flanco
opcoes:
  - texto: Que ele tem pancreatite, com certeza
    retorno: É a causa mais lembrada. Só que aneurisma roto e baço rompido deixam a mesma mancha.
  - texto: Que ele sangrou por dentro
    certa: true
    retorno: O sangue escorreu até a pele.
  - texto: Que ele caiu e não se lembra
    retorno: Pergunte, é claro. Mas dor forte e mancha no flanco não esperam pela lembrança da queda.
explica: >-
  No flanco, é o **sinal de Grey-Turner**. Em volta do umbigo, o **sinal de Cullen**. Aparecem em menos
  de 3 em cada 100 pancreatites: **a falta da mancha não afasta nada**.
:::

::: pergunta
titulo: Um sopro na barriga
texto: >-
  Moça de 24 anos, sem queixas. Entre o xifoide e o umbigo há um sopro curto, só na sístole. O que fazer?
ciclos:
  - { rotulo: O sopro dela, sopro: ejecao, fases: true }
opcoes:
  - texto: Nada, é comum na idade dela
    certa: true
    retorno: Curto, no meio e em gente jovem.
  - texto: Pedir exame das artérias dos rins
    retorno: Seria a conduta se o sopro durasse até a diástole, em quem tem pressão alta difícil de controlar.
  - texto: Investigar aneurisma da aorta
    retorno: O aneurisma se procura com as mãos, e não com o ouvido. O sopro ajuda pouco nessa pergunta.
explica: >-
  De 4 a 20 em cada 100 pessoas saudáveis têm um sopro assim. O que muda tudo é o sopro que **entra na
  diástole**: com pressão alta grave, ele aumenta muito a probabilidade de estreitamento da artéria do
  rim (RV 38,9).
:::

::: pergunta
titulo: Ela pode ir para casa?
texto: >-
  Volte à mulher da "virose". Barriga grande, cicatriz, ondas com cólica, ruído metálico, nenhum gás
  desde ontem.
opcoes:
  - texto: Sim, com orientação de voltar se piorar
    retorno: Era o que ia acontecer. Mas remédio para enjoo não solta um intestino preso, e "piorar" aqui pode ser ficar sem sangue.
  - texto: Sim, se parar de vomitar com o soro
    retorno: O vômito pode até diminuir. O obstáculo continua no mesmo lugar.
  - texto: "Não: jejum, soro, imagem e cirurgião"
    certa: true
    retorno: Tudo no mesmo turno.
explica: >-
  Se ela vomita, ponha também a sonda no estômago. **O que muda tudo:** a dor deixa de ir e vir, fica
  contínua, e a barriga se cala. O intestino pode estar sem sangue.
:::

::: fim
titulo: Bastou levantar a blusa
desfecho: >-
  Ela não foi para casa. A imagem mostrou o intestino dobrado por uma brida, e o cirurgião chegou antes
  que faltasse sangue.
linhas:
  - "**Olhe, ouça, percuta, palpe.** A mão vem por último."
  - "**Cicatriz, cólica e vômitos:** pense em bridas. E olhe as virilhas."
  - "**Silêncio só vale** depois de escuta longa."
:::

::: resumo
linhas:
  - "**Olhar:** do xifoide ao púbis, com os olhos na altura da barriga."
  - "**Ouvir:** antes da mão. O normal é um ruído a cada 5 a 10 segundos, com pausas de até 4 minutos."
  - "**Cólica, vômitos e gases presos:** obstrução até prova em contrário."
imagem: inspecao-e-ausculta-do-abdome-1
:::

::: gaveta
titulo: Como olhar e ouvir
resumo: Dez passos antes de encostar a mão
passos:
  - Bexiga vazia, sempre que possível.
  - Paciente deitado de costas, braços ao longo do corpo.
  - "Peça licença e descubra do xifoide ao púbis, com a genitália coberta."
  - Fique à direita dele, com as mãos e o estetoscópio aquecidos.
  - "Olhe de frente. Depois, abaixe-se até a altura da barriga."
  - "Leia a pele: cicatrizes, estrias, manchas, veias, umbigo."
  - "Espere de 15 a 20 segundos sem tocar: a parede respira, pulsa ou ondula?"
  - "Peça que levante a cabeça e, depois, que tussa. Olhe também as virilhas."
  - Ausculte, com pressão leve, antes de percutir.
  - Procure sopros na aorta, dos lados do umbigo e logo abaixo dele.
blocos:
  - "conceito:O abdome inverte a ordem"
  - "perola:1"
  - "manobra:Inspeção e ausculta do abdome"
  - "checklist:Inspeção e ausculta do abdome em 10 passos"
:::

::: gaveta
titulo: O mapa da barriga
resumo: Nove regiões, e o que mora em cada uma
pontos:
  - "**Em cima:** fígado e vesícula à direita, estômago e pâncreas no meio, baço à esquerda."
  - "**No meio:** cólon e rim de cada lado, intestino delgado e aorta no centro."
  - "**Embaixo:** ceco e apêndice à direita, bexiga e útero no meio, sigmoide à esquerda."
  - "**Cuidado:** os órgãos mudam de lugar com a idade, a posição e a respiração."
blocos:
  - "conceito:Nove regiões, quatro quadrantes"
  - "ilustracao:inspecao-e-ausculta-do-abdome-1"
  - "tabela:O que se projeta em cada região"
  - "entendimento:Por que a projeção varia tanto"
:::

::: gaveta
titulo: Formas do abdome
resumo: Para onde a barriga foi
pontos:
  - "**Globoso:** todo para a frente. Ar, líquido, gordura, gravidez, fezes ou massa."
  - "**De batráquio:** deitado, escorre para os lados. Líquido que está diminuindo."
  - "**Pendular ou em avental:** cai com a pessoa em pé. Parede flácida ou obesidade."
  - "**Escavado:** afundado. Emagrecimento acentuado."
  - "**Só um lado cresceu:** volte ao mapa e pense no órgão dali."
imagem: fig-24-2
blocos:
  - "tabela:Tipos de abdome"
  - "ilustracao:fig-24-2"
  - "perola:2"
  - "conceito:Abaulamentos e retrações"
:::

::: gaveta
titulo: Pele e hérnias
resumo: Cicatrizes, umbigo e o que salta com a tosse
pontos:
  - "**Cicatriz no meio:** laparotomia. **Fossa ilíaca direita:** apêndice ou hérnia. **Flanco direito:** vesícula."
  - "**Umbigo saltado:** hérnia ou muito líquido."
  - "**Faixa no meio ao levantar a cabeça:** diástase, sem buraco."
  - "**Caroço que sai por um anel:** hérnia."
blocos:
  - "conceito:O que ler na superfície"
  - "manobra:Manobra de esforço para diástase e hérnias"
:::

::: gaveta
titulo: O que se move
resumo: Respiração, pulsações e ondas
pontos:
  - "**Barriga que não sobe com a respiração:** pense em peritônio inflamado."
  - "**Pulsação no alto, em magros:** costuma ser a aorta normal. Para aneurisma, palpe."
  - "**Ondas com cólica e ruído alto:** obstrução."
blocos:
  - "conceito:Respiração, pulsações e ondas"
  - "pense:1"
:::

::: gaveta
titulo: Ruídos
resumo: Normais, aumentados, diminuídos ou ausentes
pontos:
  - "**Normal:** um a cada 5 a 10 segundos, em lugar imprevisível. Escute 15 a 20 segundos em cada quadrante."
  - "**Borborigmo:** o ronco da fome. É normal."
  - "**Metálico:** agudo, de pingo em torneira. Obstrução incompleta."
  - "**Patinhação:** palmada na água. O estômago não esvazia."
  - "**Silêncio:** só depois de escuta longa. Íleo paralítico."
sons:
  - { arquivo: ruidos-normais, nome: Ruídos normais }
  - { arquivo: ruidos-metalicos, nome: Ruído metálico }
blocos:
  - "conceito:Ruídos hidroaéreos"
  - "sinal:Silêncio abdominal"
  - "perola:3"
:::

::: gaveta
titulo: Parou ou entupiu?
resumo: Íleo paralítico e obstrução, lado a lado
pontos:
  - "**Dor:** contínua no íleo, em cólica na obstrução."
  - "**Ruídos:** poucos ou nenhum no íleo, altos e agudos na obstrução."
  - "**Contexto do íleo:** pós-operatório, peritonite, potássio baixo, falta de sangue."
  - "**Contexto da obstrução:** bridas, hérnia, vólvulo, tumor, fezes endurecidas."
blocos:
  - "tabela:Íleo × obstrução mecânica na beira do leito"
:::

::: gaveta
titulo: Sopros
resumo: O curto e no meio costuma ser normal
pontos:
  - "**Normal:** curto, na sístole, entre o xifoide e o umbigo, antes dos 40 anos."
  - "**Investigue:** o que dura até a diástole, ou é mais forte longe do meio."
blocos:
  - "conceito:Sopros abdominais"
:::

::: gaveta
titulo: Erros comuns
resumo: Cinco jeitos de perder um achado
passos:
  - Palpar antes de auscultar.
  - Examinar com a barriga meio coberta.
  - Chamar toda veia visível de circulação colateral.
  - Ver doença em um sopro curto de gente jovem.
  - 'Escrever "ruídos presentes" sem ter escutado.'
blocos:
  - "conceito:Cinco erros que custam achados"
  - "perola:4"
:::

::: gaveta
titulo: Quanto vale cada achado
resumo: Os números da obstrução e do sopro
nivel: completo
pontos:
  - "**Ondas visíveis:** aumentam muito a probabilidade de obstrução (RV 18,8), mas são raras."
  - "**Barriga distendida:** aumenta bastante (RV 9,6). Sem distensão, diminui um pouco (RV 0,4)."
  - "**Ruídos aumentados:** aumentam bastante (RV 5,0). Normais, diminuem um pouco (RV 0,4)."
blocos:
  - "conceito:O que os números dizem da ausculta e da inspeção"
  - "conceito:O ceticismo sobre os ruídos hidroaéreos"
:::

::: gaveta
titulo: Veias tortas na barriga
resumo: Para onde corre o sangue
nivel: completo
pontos:
  - "**Esvazie a veia com dois dedos** e solte um. Se encheu na hora, o sangue vem daquele lado."
  - "**Tipo porta:** em volta do umbigo e para cima. O sangue sobe. Pense no fígado."
  - "**Tipo cava inferior:** embaixo e nos flancos. O sangue sobe."
  - "**Tipo cava superior:** no alto do tórax. O sangue desce, com rosto e pescoço inchados."
imagem: fig-24-4
blocos:
  - "conceito:Tipos de circulação colateral"
  - "ilustracao:fig-24-4"
  - "relampago:1"
:::

::: gaveta
titulo: Mancha roxa sem pancada
resumo: Cullen no umbigo, Grey-Turner no flanco
nivel: completo
pontos:
  - "**O que diz:** houve sangramento dentro ou atrás do abdome."
  - "**Causas:** pancreatite grave, gravidez ectópica rota, aneurisma roto, baço rompido."
  - "**A ausência** não afasta nada."
imagem: fig-24-3
blocos:
  - "sinal:Sinais de Cullen e de Grey-Turner"
  - "ilustracao:fig-24-3"
  - "conceito:Por onde o sangue chega à pele"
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
