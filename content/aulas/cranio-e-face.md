---
topico: cabeca-e-pescoco/exame-de-cabeca-e-pescoco/cranio-e-face
revisao: pendente
minutos: 9
caso:
  titulo: Ninguém tocou nele
  texto: >-
    Seu Otávio, 74 anos. Dor de cabeça há três semanas. Já tomou de tudo. A tomografia veio normal, e ele
    volta com o mesmo laudo e a mesma dor.
  figura: senhor-perfil
---

::: pergunta
titulo: O que ainda falta?
texto: Você já ouviu a história inteira. O que vem agora?
opcoes:
  - texto: Repetir a tomografia, agora com contraste
    retorno: Talvez um dia. Antes, há um exame que ninguém fez nele, não custa nada e leva um minuto.
  - texto: Trocar o remédio da dor
    retorno: Ele já tomou de tudo. Outro remédio cala a dor, e você continua sem saber de onde ela vem.
  - texto: Passar as mãos na cabeça dele
    certa: true
    retorno: Em três semanas, ninguém fez isso.
explica: >-
  Caroço, afundamento e ponto que dói **só a mão acha**. Peça para tirar óculos e chapéu. Afaste o cabelo
  por partes e apalpe em círculos, contra o osso.
:::

::: examina
titulo: Agora, os seus dedos
texto: >-
  Ele diz que dói “a cabeça toda”. Aperte cada região, em círculos, e compare. Onde está o achado?
figura: senhor-perfil
gesto: apertar
minimo: 4
pontos:
  - { nome: Testa, x: 0.19, y: 0.27, resposta: "Osso liso. “Aí não dói.”" }
  - { nome: Alto da cabeça, x: 0.55, y: 0.13, resposta: "Osso liso, sem caroço nem afundamento. Não dói." }
  - { nome: Têmpora, x: 0.3, y: 0.38, certa: true, resposta: "Um cordão grosso e duro sob a pele. Ele recua: “Aí! Dói muito.”" }
  - { nome: Nuca, x: 0.8, y: 0.42, resposta: "Osso liso. Não dói." }
  - { nome: À frente da orelha, x: 0.395, y: 0.505, resposta: "Ele abre e fecha a boca. A articulação desliza, sem dor.", retorno: "Aqui está a articulação da mandíbula, e ela se mexe sem dor. Procure onde ele recua." }
  - { nome: Maçã do rosto, x: 0.21, y: 0.53, resposta: "Você aperta de baixo para cima. Não dói." }
botao: O achado está aqui
perto: Aqui está liso, e não dói. Continue.
explica: >-
  Pela têmpora passa a **artéria temporal**. A normal é mole, e mal se sente. A dele está **grossa, dura e
  dolorida**: a parede dela está inflamada.
depois:
  - { forma: letra, x: 0.3, y: 0.38, texto: T, cor: alerta, rotulo: Artéria temporal }
:::

::: pergunta
titulo: O que essa artéria muda hoje?
texto: >-
  Você pergunta mais. A mandíbula cansa quando ele mastiga. E ontem a vista **escureceu por um minuto**.
opcoes:
  - texto: Peço a biópsia e trato quando o resultado chegar
    retorno: A biópsia entra no plano. Mas o resultado demora dias, e a visão dele talvez não espere.
  - texto: Trato hoje, e a biópsia vem logo depois
    certa: true
    retorno: Primeiro, a visão.
  - texto: Encaminho ao dentista, por causa da mastigação
    retorno: A articulação dele não doeu, nem com a boca aberta. Quem cansa é o músculo, que recebe pouco sangue.
explica: >-
  É a **arterite temporal**. A mesma inflamação pode fechar a artéria do olho, e a visão perdida quase nunca
  volta. **Corticoide em dose alta hoje**, exame de sangue e biópsia nas duas semanas seguintes.
:::

::: pergunta
titulo: Na cabeça do bebê, a mão vai mais longe
texto: >-
  Dois bebês de sete meses, com diarreia. Você olha e passa o dedo na **moleira**. Qual deles está ficando sem
  água?
opcoes:
  - texto: A moleira está quase plana
    figura: moleira-normal
    retorno: Moleira quase plana e olhos no lugar. Por enquanto, este está bem hidratado.
  - texto: A moleira está funda
    figura: moleira-funda
    certa: true
    retorno: Ela afundou, e os olhos também.
explica: >-
  O mesmo ponto fala em dois sentidos. **Moleira funda:** falta água. **Moleira alta e tensa:** há pressão demais
  no crânio, como na meningite e na hidrocefalia.
:::

::: compara
titulo: E quando o rosto entorta?
texto: O rosto só se mexe quando a ordem chega. Veja de onde ela vem.
estados:
  - nome: Testa
    texto: >-
      Cada metade recebe ordem dos **dois lados** do cérebro. Se um deles falha, o outro ainda enruga a
      testa.
    figura: rosto-normal
    marcas:
      - { forma: linha, x1: 0.2, y1: 0.01, x2: 0.67, y2: 0.2, cor: azul, rotulo: Ordem do outro lado do cérebro }
      - { forma: linha, x1: 0.84, y1: 0.01, x2: 0.67, y2: 0.2, cor: ok, rotulo: Ordem do mesmo lado }
      - { forma: ponto, x: 0.67, y: 0.2, cor: ok }
  - nome: Boca
    texto: >-
      Cada metade recebe ordem de **um lado só**, o oposto. Se ele falha, esse canto da boca para.
    figura: rosto-normal
    marcas:
      - { forma: linha, x1: 0.2, y1: 0.01, x2: 0.62, y2: 0.7, cor: azul, rotulo: Ordem do outro lado do cérebro }
      - { forma: ponto, x: 0.62, y: 0.7, cor: azul }
  - nome: Nervo
    texto: >-
      O **nervo facial** é o último fio, e leva todas as ordens juntas. Se ele falha, para tudo daquele lado.
    figura: rosto-normal
    marcas:
      - { forma: linha, x1: 0.87, y1: 0.52, x2: 0.67, y2: 0.2, cor: alerta, rotulo: Nervo facial }
      - { forma: linha, x1: 0.87, y1: 0.52, x2: 0.66, y2: 0.42, cor: alerta }
      - { forma: linha, x1: 0.87, y1: 0.52, x2: 0.62, y2: 0.7, cor: alerta }
:::

::: pergunta
titulo: Em quem a lesão é no cérebro?
texto: Os dois fazem força para fechar os olhos. Olhe de cima para baixo.
opcoes:
  - texto: A testa parou junto
    figura: rosto-periferico
    retorno: Aqui parou tudo do mesmo lado, e o olho nem fecha. Quem falhou foi o último fio, o nervo.
  - texto: A testa ainda enruga
    figura: rosto-central
    certa: true
    retorno: Só o andar de baixo caiu.
explica: |
  **Testa que enruga: cérebro.** Pense em AVC, e o relógio já está correndo.

  **Testa lisa: nervo.** Cerca de 8 em cada 10 casos são a forma benigna, atribuída a vírus. Mas o olho que
  não fecha resseca: proteja a córnea.
:::

::: toque
titulo: Benigna? Falta uma coisa
texto: >-
  Neste rosto, o nervo falhou. Antes de chegar aos músculos, ele atravessa uma **glândula**. Toque onde você
  vai apalpar.
figura: rosto-periferico
alvo: { x0: 0.11, y0: 0.48, x1: 0.3, y1: 0.78 }
zonas:
  - { x0: 0.7, y0: 0.48, x1: 0.92, y1: 0.78, texto: "Este é o lado que funciona. O nervo que parou passa pelo outro." }
  - { x0: 0.32, y0: 0.82, x1: 0.68, y1: 0.97, texto: "Aí ficam outras glândulas de saliva, e o nervo facial não passa por dentro delas." }
  - { x0: 0.12, y0: 0.14, x1: 0.5, y1: 0.37, texto: "Aí está o músculo que não enruga. Procure no caminho do nervo, perto da orelha." }
perto: Siga o nervo de trás para a frente. Ele sai de perto da orelha.
explica: >-
  É a **parótida**, na frente e embaixo da orelha. Um tumor ali pode apertar o nervo. **Todo rosto
  paralisado pede a mão na parótida.**
depois:
  - { forma: letra, x: 0.2, y: 0.64, texto: P, cor: ok, rotulo: Parótida }
:::

::: toque
titulo: Quatro seios da face, quatro anos
texto: >-
  Você vai apertar os seios da face de uma criança de 4 anos, com dor no rosto. Só que **dois destes ainda
  não existem** nela. Toque em um deles.
figura: seios-da-face
alvo: { x0: 0.32, y0: 0.29, x1: 0.69, y1: 0.47 }
zonas:
  - { x0: 0.22, y0: 0.52, x1: 0.45, y1: 0.73, texto: "Estes são os maxilares, e o bebê já nasce com eles." }
  - { x0: 0.55, y0: 0.52, x1: 0.78, y1: 0.73, texto: "Estes são os maxilares, e o bebê já nasce com eles." }
perto: Escolha um dos quatro espaços rosados.
explica: >-
  Os **frontais** só se formam depois dos 6 anos. No adulto, aperte os dois pares, de baixo para cima: o osso
  da sobrancelha, sem encostar no olho, e a maçã do rosto.
depois:
  - { forma: letra, x: 0.42, y: 0.4, texto: F, cor: alerta, rotulo: Seios frontais }
  - { forma: letra, x: 0.34, y: 0.62, texto: M, cor: ok, rotulo: Seios maxilares }
:::

::: pergunta
titulo: Doeu. É sinusite?
texto: >-
  Mulher de 30 anos. Dói quando você aperta a maçã do rosto. Sem tosse, sem catarro, sem nada escorrendo
  pela garganta.
opcoes:
  - texto: "Ainda não: falta o resto do quadro"
    certa: true
    retorno: Dor sozinha é só uma suspeita.
  - texto: "Sim: doeu bem em cima do seio da face"
    retorno: A dor ali levanta a suspeita. Sozinha, ela não fecha o diagnóstico.
  - texto: Só dá para saber com uma tomografia
    retorno: O diagnóstico é clínico, e quase sempre dispensa imagem. O que falta aqui é história.
explica: >-
  Sinusite pede dor **e** tosse, catarro ou secreção que escorre pela garganta. Sem isso, procure outra
  origem: dente, articulação da mandíbula ou uma dor de cabeça que se sente no rosto.
:::

::: compara
titulo: O dedo acompanha a mandíbula
estados:
  - nome: Por fora
    texto: Dois dedos, **1 cm à frente da orelha**. Peça que a pessoa abra e feche a boca, devagar.
    figura: atm-dedos-fechada
    filme: { quadros: [atm-dedos-aberta], ms: 1100 }
  - nome: Por dentro
    texto: >-
      A cabeça da mandíbula **desliza para a frente**, e o disco vai junto. É esse passeio que o dedo sente.
    figura: atm-fechada
    filme: { quadros: [atm-meio-1, atm-meio-2, atm-aberta, atm-aberta, atm-aberta, atm-meio-2, atm-meio-1], ms: 190, pausa: 800 }
    marcas:
      - { forma: letra, x: 0.93, y: 0.43, texto: O, cor: azul, rotulo: Canal do ouvido }
:::

::: pergunta
titulo: Estalou. E agora?
texto: Rapaz de 20 anos. A mandíbula estala quando ele abre a boca. Não dói, e a boca abre inteira.
opcoes:
  - texto: A articulação dele está doente
    retorno: "A doença junta três coisas: dor, boca que abre pouco e ruído. Ele só tem uma."
  - texto: Ele precisa de uma ressonância
    retorno: Sem dor e com a boca abrindo bem, o resultado não mudaria nada para ele.
  - texto: É só um ruído
    certa: true
    retorno: Muita gente saudável estala.
explica: >-
  O que preocupa é o trio: **dor, boca que abre pouco e ruído**. E guarde um engano comum: a dor do músculo
  que mastiga **imita dor de dente**.
:::

::: pergunta
titulo: Duas feridas, uma linha
texto: >-
  Duas pessoas, cada uma com uma ferida no rosto que não cicatriza. A linha vai da orelha à narina. Qual
  ferida tem mais chance de **se espalhar**?
figura: senhor-perfil
marcas:
  - { forma: linha, x1: 0.455, y1: 0.5, x2: 0.085, y2: 0.55, cor: azul }
  - { forma: letra, x: 0.27, y: 0.43, texto: A, cor: neutra }
  - { forma: letra, x: 0.24, y: 0.68, texto: B, cor: neutra }
opcoes:
  - texto: A, acima da linha
    retorno: Acima predomina o **basocelular**. Ele cresce devagar e raramente se espalha.
  - texto: B, abaixo da linha
    certa: true
    retorno: Abaixo predomina o **espinocelular**.
  - texto: As duas igualmente
    retorno: O lugar muda a conta. De cada lado da linha, predomina um tumor diferente.
explica: >-
  O espinocelular é mais agressivo: **apalpe também os linfonodos** do pescoço. A linha só mede a pressa.
  Quem dá o nome é a **biópsia**, nas duas.
:::

::: fim
titulo: Um minuto e duas mãos
desfecho: >-
  Seu Otávio começou o corticoide no mesmo dia, e a dor passou em poucos dias. A biópsia confirmou a
  arterite. Ele continua enxergando.
linhas:
  - "**Dor de cabeça?** Toque a cabeça, região por região."
  - "**Testa que enruga:** cérebro. **Testa lisa:** nervo."
  - "**Dor no rosto sozinha** não é sinusite. **Estalo sozinho** não é doença."
:::

::: resumo
linhas:
  - "**Apalpe** testa, têmporas, lados e nuca. Caroço, afundamento e ponto que dói só a mão acha."
  - "**Rosto torto:** olhe a testa. Se ela enruga, o problema é no cérebro."
  - "**Seios da face:** só os frontais e os maxilares se alcançam. Dor ali é suspeita, e não diagnóstico."
imagem: cranio-e-face-1
:::

::: gaveta
titulo: Como examinar a cabeça e o rosto
resumo: Do cabelo à mandíbula
passos:
  - Sente-se de frente, com boa luz. Peça para tirar óculos, chapéu e peruca.
  - Olhe o tamanho e a forma do crânio.
  - Afaste o cabelo por partes e olhe a pele embaixo dele.
  - "Apalpe em círculos: testa, têmporas, lados e nuca."
  - Veja a posição da cabeça e se ela se mexe sozinha.
  - Compare os dois lados do rosto, parado e com força.
  - Aperte de baixo para cima o osso da sobrancelha e a maçã do rosto.
  - Ponha dois dedos 1 cm à frente da orelha, com a boca fechada e depois aberta.
  - Deixe para o fim o lugar que dói.
blocos:
  - "conceito:O primeiro segmento, e o mais exposto"
  - "perola:1"
  - "manobra:Exame do crânio e da face"
  - "checklist:Crânio e face em 10 passos"
:::

::: gaveta
titulo: Tamanho e forma do crânio
resumo: Grande, pequeno, em torre, achatado
pontos:
  - "**Grande em tudo (macrocefalia):** a causa mais comum é a hidrocefalia."
  - "**Pequeno em tudo (microcefalia):** de nascença ou depois de doença do cérebro."
  - "**Cresceu no idoso:** pense em doença de Paget."
  - "**Em torre (acrocefalia):** uma sutura fechou cedo demais. É a forma mais frequente."
  - "**Achatado de um lado (plagiocefalia):** pode ser só a posição de dormir."
blocos:
  - "conceito:Tamanho, forma e o que eles denunciam"
:::

::: gaveta
titulo: O que a mão procura
resumo: Quatro achados e a moleira
pontos:
  - "**Saliência:** caroço, hematoma ou tumor."
  - "**Afundamento:** o olho não vê, o dedo sente."
  - "**Ponto que dói:** é o que costuma explicar a queixa."
  - "**Osso que cede ao dedo:** raquitismo, osteomalacia ou sífilis."
  - "**Moleira:** alta e tensa, pressão no crânio. Funda, falta de água."
blocos:
  - "conceito:O que a mão encontra"
:::

::: gaveta
titulo: Rosto torto, parado
resumo: Três causas para procurar
pontos:
  - "**Volume ou afundamento de um lado:** abscesso de dente, tumor ou defeito de nascença."
  - "**Parótida crescida:** caxumba, megaesôfago ou álcool."
  - "**Paralisia do nervo facial:** aparece melhor com força."
blocos:
  - "conceito:Simetria em repouso"
  - "pense:1"
:::

::: gaveta
titulo: Rosto em movimento
resumo: Peça força, e não educação
passos:
  - Enrugue a testa.
  - Feche os olhos com força.
  - Mostre os dentes.
  - Assobie.
  - Encha as bochechas de ar.
  - "Olho que não fecha e gira para cima, mostrando o branco: é o sinal de Bell."
blocos:
  - "conceito:Mímica, e a assimetria que só aparece em movimento"
  - "relampago:1"
:::

::: gaveta
titulo: "Paralisia: nervo ou cérebro?"
resumo: Quem decide é a testa
pontos:
  - "**Nervo:** para tudo do mesmo lado da lesão. Testa, olho e boca."
  - "**Cérebro:** para só a parte de baixo, do lado oposto à lesão."
  - "**No nervo:** cerca de 80% são a forma benigna. Lembre também de diabetes, otite, zóster, hanseníase, trauma e tumor."
  - "**Sempre:** apalpe a parótida e proteja o olho que não fecha."
blocos:
  - "entendimento:Periférica ou central: a pergunta que muda tudo"
:::

::: gaveta
titulo: Seios da face
resumo: Só dois pares a mão alcança
pontos:
  - "**Frontais:** aperte o osso da sobrancelha, de baixo para cima. Só existem depois dos 6 anos."
  - "**Maxilares:** aperte a maçã do rosto, de baixo para cima."
  - "**Sinusite:** dor, mais tosse, catarro ou secreção que escorre pela garganta."
blocos:
  - "ilustracao:cranio-e-face-1"
  - "conceito:Os pontos sinusais"
:::

::: gaveta
titulo: Articulação da mandíbula (ATM)
resumo: Dois lugares, com a boca fechada e aberta
passos:
  - "Dois dedos, 1 cm à frente da orelha. Dor ali sugere inflamação da cápsula ou do tendão."
  - "Dedo mínimo na entrada do ouvido, com a polpa para a frente. Dor ali sugere inflamação atrás do disco."
  - Repita os dois com a boca aberta.
  - "Veja uma abertura inteira: quanto abre, se desvia, se estala."
imagem: fig-12-2
blocos:
  - "conceito:A articulação temporomandibular"
  - "ilustracao:fig-12-2"
  - "perola:2"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos na cabeça e no rosto
passos:
  - Examinar só com os olhos.
  - Dar o nome de sinusite a qualquer dor no rosto.
  - Procurar seio frontal em criança pequena.
  - Esquecer a testa na paralisia.
  - Pedir o sorriso sem pedir força.
  - Tratar um estalo que não dói.
blocos:
  - "conceito:Seis erros no exame do crânio e da face"
  - "perola:3"
:::

::: gaveta
titulo: Dor no rosto e boca que não abre
resumo: Articulação, músculo, dente ou nervo
nivel: completo
pontos:
  - "**Articulação:** dói na frente da orelha e piora ao mastigar."
  - "**Músculo:** apertar um ponto faz doer longe, até em um dente."
  - "**Boca que não abre (trismo):** abscesso de dente, parotidite, tétano, fratura, articulação travada ou tumor."
blocos:
  - "conceito:Disfunção temporomandibular por dentro"
  - "conceito:Dor na face: um roteiro de origem"
:::

::: gaveta
titulo: Lesões na pele do rosto
resumo: Da asa de borboleta às feridas que não fecham
nivel: completo
pontos:
  - "**Asa de borboleta nas bochechas:** lúpus."
  - "**Bolhinhas de um lado só:** zóster. Elas param na linha do meio."
  - "**Vermelho, quente e inchado em horas, com febre:** celulite."
  - "**Ferida acima da linha da orelha à narina:** em geral, basocelular."
  - "**Ferida abaixo da linha:** em geral, espinocelular. Apalpe os linfonodos."
blocos:
  - "tabela:Sinais na face fora da lista das fácies"
  - "conceito:A linha do trago à narina"
:::

::: gaveta
titulo: Dois examinadores concordam?
resumo: Quanto cada achado se repete
nivel: completo
pontos:
  - "**Atrito dos dedos, para a audição:** concordância alta."
  - "**Bócio e rigidez de nuca:** varia muito entre examinadores."
  - "**Voz sussurrada:** vai de quase nada a perfeita. Depende de fazer sempre igual."
blocos:
  - "conceito:Quanto dois examinadores concordam neste capítulo"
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
