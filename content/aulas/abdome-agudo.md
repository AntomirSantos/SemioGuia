---
topico: abdome/exame-do-abdome/abdome-agudo-e-sinais-peritoneais
revisao: pendente
minutos: 9
caso:
  titulo: Duas macas, duas barrigas
  texto: >-
    Duas pessoas chegam juntas, com dor forte na barriga. Bia, 22 anos, não se mexe. Seu Anselmo, 74,
    não para quieto. Você fica com ela. Um colega fica com ele.
  figura: moca-deitada
---

::: pergunta
titulo: Olhe da porta, antes de tocar
texto: >-
  A maca de Bia passa pelo degrau, e ela segura a barriga. Seu Anselmo rola de um lado para o outro.
  Quem tem o **peritônio** inflamado, a pele que forra a barriga por dentro?
opcoes:
  - texto: Seu Anselmo, que não para
    retorno: "Ele rola porque nenhuma posição alivia. Com o peritônio inflamado, cada volta doeria mais, e ele ficaria quieto."
  - texto: Bia, que não se mexe
    certa: true
    retorno: Para ela, cada movimento dói.
  - texto: Os dois, porque a dor é forte
    retorno: A força da dor é parecida. O corpo, não. Um deles foge do movimento, e o outro procura por ele.
explica: >-
  Peritônio inflamado é uma **queimadura de sol por dentro**. Tosse, solavanco, batida leve: tudo o que
  mexe nele dói. Quem não acha posição tem outra dor. **Guarde Seu Anselmo: ele vai voltar.**
:::

::: conversa
titulo: Agora, a história dela
paciente: Bia
abre: "Não aperta, por favor. Dói muito."
turnos:
  - opcoes:
      - voce: "Dói aqui embaixo, do lado direito?"
        paciente: "Dói."
        retorno: "Você ganhou um lugar e perdeu a história. Falta saber onde a dor **começou**."
      - voce: "Onde começou, e para onde foi?"
        paciente: "Ontem era em volta do umbigo. Hoje desceu para cá. E eu nem consigo pensar em comida."
        retorno: "Dor que **começa no meio e desce para a direita**, sem fome: é o roteiro clássico da apendicite."
        certa: true
      - voce: "De zero a dez, quanto dói?"
        paciente: "Nove."
        retorno: "O número ajuda a tratar a dor. Mas não diz de onde ela vem."
  - opcoes:
      - voce: "Você não está grávida, está?"
        paciente: "Não... acho que não."
        retorno: "A pergunta já veio com a resposta pronta. E um “acho que não” não afasta gravidez."
      - voce: "Nem vou perguntar de gravidez, fique tranquila."
        paciente: "Está bem."
        retorno: "Você quis poupar Bia. Só que gravidez fora do útero, quando rompe, mata e parece apendicite."
      - voce: "Posso pedir um teste de gravidez? Peço sempre."
        paciente: "Pode. Minha menstruação atrasou uns dias."
        retorno: "**Quem pode engravidar faz o teste, sempre.** O dela veio negativo."
        certa: true
explica: "A dor migrou, a fome sumiu, e o teste veio negativo. Agora, a barriga."
:::

::: pergunta
titulo: Como provocar o peritônio com pouca dor?
texto: Você quer saber se ele está inflamado. Qual é o primeiro teste?
opcoes:
  - texto: Apertar fundo e soltar de uma vez
    retorno: É o mais famoso e o que mais dói. Há dois jeitos mais gentis de fazer a mesma pergunta.
  - texto: Esperar o exame de sangue
    retorno: Ele ajuda depois. Mas não diz onde está a inflamação, e você pode descobrir isso agora.
  - texto: Pedir que ela tussa
    certa: true
    retorno: É o degrau da porta, sem a maca.
explica: >-
  Careta, mão na barriga ou tosse pela metade contam como resposta. Depois, **bata de leve** com o dedo.
  Aqui você procura **dor**, e não som. Se doer, aumenta um pouco a probabilidade de peritonite (RV 2,4).
:::

::: examina
titulo: Agora, a sua mão
texto: >-
  Ela tossiu e fez careta. Comece **longe** do lugar que dói e escute Bia em cada ponto. Onde a parede se
  defende?
figura: cintura
figuraDepois: barriga-sinais
gesto: apertar
minimo: 4
pontos:
  - { nome: "Embaixo, à esquerda", x: 0.76, y: 0.8, resposta: "Parede macia, mas ela faz careta: “Dói do outro lado!”", retorno: "Você apertou aqui, e doeu lá. Guarde isso, porque tem nome. Só que a parede deste lado continua macia." }
  - { nome: "Costelas direitas, embaixo", x: 0.24, y: 0.4, resposta: "Parede macia. Ela puxa o ar fundo, sem careta." }
  - { nome: "Boca do estômago", x: 0.5, y: 0.28, resposta: "Parede macia. “Aí não dói.”" }
  - { nome: "Em volta do umbigo", x: 0.49, y: 0.58, resposta: "Parede macia. “Foi aí que começou.”" }
  - { nome: "Embaixo, à direita", x: 0.25, y: 0.8, certa: true, resposta: "A parede endurece e não cede, nem com conversa." }
botao: A parede se defende aqui
perto: Aqui a parede está macia. Continue.
explica: |
  Parede dura que **não cede** é defesa. É o sinal que mais pesa, e mesmo assim aumenta só um pouco a
  probabilidade de peritonite (RV 3,6).

  E a esquerda? Apertar ali dói na **direita**: é o **sinal de Rovsing**. Aumenta um pouco a probabilidade
  de apendicite (RV 2,3).
depois:
  - { forma: letra, x: 0.749, y: 0.771, texto: A, cor: azul, rotulo: Você aperta aqui }
  - { forma: letra, x: 0.251, y: 0.771, texto: B, cor: alerta, rotulo: E dói aqui }
:::

::: toque
titulo: Dê o endereço da dor
texto: >-
  A linha vai da ponta do osso da bacia ao umbigo. O ponto clássico fica a **um terço** dela, do lado do
  osso. Toque nele.
figura: barriga-sinais
marcas:
  - { forma: linha, x1: 0.127, y1: 0.838, x2: 0.5, y2: 0.638, cor: azul }
  - { forma: ponto, x: 0.127, y: 0.838, cor: azul, rotulo: Ponta do osso da bacia }
  - { forma: ponto, x: 0.5, y: 0.638, cor: azul, rotulo: Umbigo }
alvo: { x: 0.251, y: 0.771, raio: 0.08 }
zonas:
  - { x0: 0.34, y0: 0.6, x1: 0.54, y1: 0.77, texto: "Este terço é o do umbigo. Conte a partir do osso." }
  - { x0: 0.02, y0: 0.77, x1: 0.17, y1: 0.95, texto: "Aqui ainda é o osso. Ande um terço da linha, na direção do umbigo." }
  - { x0: 0.24, y0: 0.86, x1: 0.47, y1: 0.97, texto: "Você tocou no próprio apêndice, e ele muda de lugar em cada pessoa. O ponto clássico fica em cima da linha." }
perto: Siga a linha e conte um terço, a partir do osso.
explica: >-
  É o **ponto de McBurney**. Dor máxima ali aumenta um pouco a probabilidade de apendicite (RV 3,4). Mas
  olhe o desenho: a ponta do apêndice está mais embaixo. **Não doeu no ponto? Procure em volta.**
depois:
  - { forma: letra, x: 0.251, y: 0.771, texto: M, cor: alerta, rotulo: Ponto de McBurney }
:::

::: pergunta
titulo: Em que momento dói mais?
texto: A mão afunda devagar e depois sai de uma vez. Embaixo dela, a alça inflamada.
figura: mao-encosta
filme: { quadros: [mao-meio, mao-afunda, mao-solta], ms: 750 }
opcoes:
  - texto: Enquanto a mão afunda
    retorno: Incomoda. Mas, devagar, o peritônio desce junto com a mão e quase não é puxado.
  - texto: Quando a mão sai de repente
    certa: true
    retorno: O que dói é a volta.
  - texto: Enquanto a mão fica parada
    retorno: Parada, ela não mexe em nada. O peritônio inflamado reclama é do movimento.
explica: >-
  É o **sinal de Blumberg**. Tem mais fama do que força: aumenta um pouco a probabilidade de peritonite
  (RV 2,0), e machuca. Se a tosse e a batida leve já responderam, **você não precisa dele**.
:::

::: pergunta
titulo: Por que só o joelho direito fica dobrado?
texto: Bia não quer esticar a perna direita. O que ela está poupando?
opcoes:
  - texto: Um músculo atrás do apêndice
    certa: true
    retorno: O músculo psoas.
  - texto: A parede da barriga
    retorno: Para soltar a parede, ela dobraria as duas pernas. Repare que é só a direita.
  - texto: A articulação do quadril
    retorno: Quadril doente também faz isso, e vale examinar. Mas a dor dela começou em volta do umbigo.
explica: >-
  O apêndice inflamado encosta no **psoas**, o músculo que dobra o quadril. Esticar o músculo dói. Para
  testar, puxe a coxa direita **para trás**. Se doer, aumenta um pouco a probabilidade de apendicite
  (RV 2,0).
depois:
  figura: psoas
:::

::: pergunta
titulo: Ela pede algo para a dor
texto: O cirurgião chega em uma hora. O que você faz?
opcoes:
  - texto: Espero, para não esconder o exame
    retorno: Muita gente aprendeu assim. Os estudos mostraram que o remédio não atrapalha o diagnóstico.
  - texto: Dou o remédio agora
    certa: true
    retorno: A dor já deu o recado dela.
  - texto: Dou se o exame de sangue vier normal
    retorno: Normal ou alterado, a dor é a mesma, e o remédio também. O resultado não muda esta decisão.
explica: >-
  **Trate a dor.** O exame continua valendo depois do remédio, e Bia ainda vai ser examinada outras vezes.
:::

::: pergunta
titulo: Outro plantão, outra barriga
texto: >-
  Mulher de 45 anos, dor embaixo das costelas direitas. Seu polegar afunda ali e **fica parado**. Ela puxa
  o ar fundo. O que torna o sinal positivo?
figura: murphy
opcoes:
  - texto: Ela diz que o ponto dói
    retorno: Muita coisa dói naquele canto. Este sinal pede algo que você vê acontecer.
  - texto: Você sente uma bola lisa
    retorno: Bola lisa que não dói é o sinal de Courvoisier, da bile entupida. Aqui a vesícula está inflamada.
  - texto: O ar para no meio do caminho
    certa: true
    retorno: Ela trava a inspiração.
explica: >-
  O fígado desce e empurra a vesícula inflamada contra o seu dedo. É o **sinal de Murphy**, e ele está no
  **fôlego**. Aumenta um pouco a probabilidade de colecistite (RV 3,2).
depois:
  figura: murphy-perto
:::

::: pergunta
titulo: A barriga virou uma tábua
texto: >-
  Homem de 50 anos. Uma **punhalada** na boca do estômago, de repente, há uma hora. A barriga inteira está
  dura. Você bate sobre o fígado e ouve isto.
tracados:
  - { curva: nota-timpanica, rotulo: O som sobre o fígado dele }
som: percussao-timpanica
opcoes:
  - texto: Cólica de vesícula
    retorno: Ela dói muito, mas a barriga não vira uma tábua. E o fígado continuaria surdo.
  - texto: Estômago ou duodeno furado
    certa: true
    retorno: Há ar onde não podia haver.
  - texto: Gastrite forte
    retorno: Gastrite arde no mesmo lugar. Mas não endurece a barriga inteira nem põe ar na frente do fígado.
explica: |
  O ar escapou e cobriu o fígado: o surdo virou **tambor**.

  É cirurgia. **Jejum, acesso na veia, analgésico, antibiótico e cirurgião agora.** Faça também um
  eletrocardiograma: infarto pode doer na boca do estômago.
:::

::: pergunta
titulo: Nem sim, nem não
texto: >-
  Rapaz de 19 anos, dor há cinco horas. Tosse sem careta. Embaixo, à direita, dói só um pouco. E agora?
opcoes:
  - texto: Examino de novo em algumas horas
    certa: true
    retorno: A mudança é o melhor sinal.
  - texto: Alta, porque a tosse não doeu
    retorno: Cinco horas é cedo. A dor da apendicite pode ainda não ter chegado ao lugar dela.
  - texto: Cirurgia, para garantir
    retorno: Operar na dúvida também machuca. Entre a casa e o centro cirúrgico há um caminho do meio.
explica: >-
  O seu exame escolhe um de três destinos. **Casa:** quase nenhuma chance de algo grave. **Centro
  cirúrgico:** muita chance. **Dúvida:** imagem, e o mesmo exame de novo, com a mesma mão.
:::

::: pergunta
titulo: De volta à outra maca
texto: >-
  O colega resume Seu Anselmo. “Pior dor da vida, há três horas. Fibrilação atrial, parou o anticoagulante
  há duas semanas. Mas a barriga está **mole**, com ruídos. Devem ser gases.” Você concorda?
opcoes:
  - texto: "Sim: barriga mole tranquiliza"
    retorno: É o engano mais perigoso daqui. A barriga pode estar mole só porque ainda é cedo. E ruídos não afastam nada.
  - texto: "Em parte: espero a barriga endurecer"
    retorno: Quando a parede endurecer, o intestino já terá morrido. O relógio corre contra ele.
  - texto: "Não: a dor é maior que o exame"
    certa: true
    retorno: Essa diferença **é** o achado.
explica: >-
  Sem o anticoagulante, um coágulo saiu do coração e entupiu a artéria do intestino. O intestino está
  **sem sangue**, e o peritônio ainda não reclamou.
depois:
  figura: corpo-orgaos
  marcas:
    - { forma: letra, x: 0.53, y: 0.43, texto: A, cor: alerta, rotulo: O coágulo nasce aqui }
    - { forma: letra, x: 0.49, y: 0.71, texto: B, cor: alerta, rotulo: E entope a artéria daqui }
:::

::: pergunta
titulo: O que pedir para Seu Anselmo?
opcoes:
  - texto: Exame de sangue, e decidir depois
    retorno: No começo, ele pode vir normal. Cada hora de espera custa um pedaço de intestino.
  - texto: Tomografia das artérias, agora
    certa: true
    retorno: É a **angiotomografia**.
  - texto: Ultrassom da barriga
    retorno: O ar do intestino esconde as artérias dele. Falta um exame que desenhe os vasos.
explica: |
  Ao mesmo tempo: analgésico, anticoagulante e cirurgia avisada. Afaste os outros que matam, com
  eletrocardiograma, palpação da aorta e pulsos nas virilhas.

  No prontuário, troque “abdome normal” por “**dor desproporcional ao exame**”. Quem ler vai entender a
  pressa.
:::

::: fim
titulo: A barriga mole era a mais grave
desfecho: >-
  Bia operou o apêndice e foi para casa dois dias depois. Seu Anselmo teve a artéria aberta a tempo, porque
  alguém desconfiou de uma barriga mole.
linhas:
  - "**Mexeu, doeu:** peritônio."
  - "**Tosse e batida leve** vêm antes de soltar a mão."
  - "**Dor enorme com barriga mole:** intestino sem sangue, até prova em contrário."
:::

::: resumo
linhas:
  - "**Parado:** peritônio. **Inquieto:** cólica, ou intestino sem sangue."
  - "**Parede dura que não cede** é o sinal que mais pesa."
  - "**Na dúvida,** repita o exame em algumas horas. A mudança é o melhor sinal."
imagem: abdome-agudo-e-sinais-peritoneais-1
:::

::: gaveta
titulo: Como examinar a barriga que dói agora
resumo: Da porta até as virilhas
passos:
  - "Olhe da porta. Está imóvel? A barriga sobe com a respiração?"
  - Peça que tussa. Careta ou mão na barriga contam como resposta.
  - Ausculte. É para procurar obstrução.
  - "Bata de leve, atento à dor, e não ao som."
  - Palpe longe da dor. Ela fica por último.
  - "Parede dura? Distraia. Cede ou não cede?"
  - "Procure o que a história sugere: vesícula, apêndice, rim, aorta."
  - Olhe as virilhas. Hérnia presa causa dor e obstrução.
  - Repita tudo em algumas horas. O que mudou?
blocos:
  - "conceito:A pergunta do abdome agudo"
  - "perola:1"
  - "manobra:Exame do abdome com suspeita de irritação peritoneal"
  - "checklist:Abdome agudo em 10 passos"
  - "perola:2"
:::

::: gaveta
titulo: Onde a parede endureceu?
resumo: O lugar aponta o órgão
pontos:
  - "**Embaixo, à direita:** apendicite."
  - "**Embaixo, à esquerda:** diverticulite."
  - "**Sob as costelas direitas:** colecistite."
  - "**A barriga inteira, como uma tábua:** víscera furada ou peritonite espalhada."
blocos:
  - "conceito:Duas contrações, duas tradições de nomes"
:::

::: gaveta
titulo: Barriga em tábua
resumo: "Víscera furada: é cirurgia"
pontos:
  - "**História:** punhalada na boca do estômago, que vai para os ombros e piora ao mexer."
  - "**Exame:** imóvel, respiração curta, barriga dura e tambor sobre o fígado."
  - "**Agora:** jejum, acesso na veia, analgésico, antibiótico, exames e cirurgião."
  - "**Eletrocardiograma:** infarto também dói ali."
blocos:
  - "conceito:O quadro clássico da perfuração"
:::

::: gaveta
titulo: Tosse, batida leve e Blumberg
resumo: Do mais gentil ao que mais dói
passos:
  - Peça que tussa e olhe o rosto.
  - Bata de leve em todas as regiões.
  - "Só se ainda puder mudar a conduta: aperte devagar, avise e solte de uma vez."
  - "Doeu mais na volta? É o sinal de Blumberg."
imagem: fig-27-1
blocos:
  - "conceito:Percussão dolorosa e teste da tosse"
  - "pense:1"
  - "relampago:1"
  - "sinal:Sinal de Blumberg"
  - "manobra:Manobra da descompressão súbita"
  - "ilustracao:fig-27-1"
:::

::: gaveta
titulo: Apêndice
resumo: Um ponto e três manobras
pontos:
  - "**McBurney:** dor máxima a um terço da linha entre a ponta do osso da bacia e o umbigo."
  - "**Rovsing:** aperte embaixo, à esquerda. Dói à direita."
  - "**Psoas:** deitado sobre o lado esquerdo, puxe a coxa direita para trás."
  - "**Obturador:** dobre o quadril e o joelho direitos e gire a coxa para dentro. Nos estudos, não ajudou a decidir."
imagem: fig-27-3
blocos:
  - "ilustracao:abdome-agudo-e-sinais-peritoneais-1"
  - "conceito:McBurney, Rovsing, psoas e obturador"
  - "sinal:Sinal de Rovsing"
  - "sinal:Sinal do psoas"
  - "sinal:Sinal do obturador"
  - "manobra:Sinais do psoas e do obturador"
  - "ilustracao:fig-27-3"
:::

::: gaveta
titulo: Vesícula
resumo: "Sinal de Murphy: o fôlego para no meio"
passos:
  - Ache o encontro das costelas direitas com a borda externa do músculo reto.
  - "Afunde o polegar ali, e não afrouxe."
  - Peça uma inspiração funda.
  - "Parou no meio, pela dor? É positivo."
imagem: fig-27-4
blocos:
  - "sinal:Sinal de Murphy"
  - "ilustracao:fig-27-4"
  - "conceito:Como Murphy descreveu, e o que os dados acrescentaram"
:::

::: gaveta
titulo: Rim
resumo: "Sinal de Giordano: a batida nas costas"
passos:
  - "Paciente sentado, costas à mostra."
  - Ache o ângulo entre a última costela e a coluna.
  - "Bata com a lateral da mão, de leve, e compare os lados."
  - "Dor forte de um lado só? Pense em infecção ou pedra no rim. Músculo contraído também dói."
imagem: fig-27-5
blocos:
  - "manobra:Punho-percussão lombar (sinal de Giordano)"
  - "sinal:Sinal de Giordano"
  - "ilustracao:fig-27-5"
:::

::: gaveta
titulo: Quem engana
resumo: Doença grave com exame quase normal
pontos:
  - "**Idoso:** a parede responde pouco. Depois dos 60 anos, até 1 em cada 4 com colecistite não sente dor ao apertar."
  - "**Intestino sem sangue:** dor enorme, barriga mole. Pense nele em quem tem fibrilação atrial ou doença dos vasos."
  - "**Gravidez fora do útero:** parece apendicite. Quem pode engravidar faz o teste."
  - "**Infarto:** pode doer na boca do estômago. Faça um eletrocardiograma."
blocos:
  - "conceito:Colecistite, diverticulite e o que muda no idoso"
:::

::: gaveta
titulo: Ruídos no abdome agudo
resumo: Servem para obstrução, e não para peritonite
pontos:
  - "**Peritonite:** ruído presente não tranquiliza, e ruído ausente não confirma."
  - "**Obstrução:** ruídos aumentados aumentam bastante a probabilidade (RV 5,0)."
blocos:
  - "conceito:O que o silêncio diz e o que não diz"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos no abdome agudo
passos:
  - Soltar a mão de repente por rotina.
  - Examinar uma vez só.
  - Ficar tranquilo porque há ruídos.
  - Ficar tranquilo porque não há febre.
  - Esperar do idoso a mesma dor do jovem.
  - Esquecer de testar se a dor é da parede.
blocos:
  - "conceito:Seis erros no abdome agudo"
:::

::: gaveta
titulo: Quanto vale cada achado
resumo: Peritonite e apendicite em números
nivel: completo
pontos:
  - "**Parede rígida:** aumenta um pouco a probabilidade de peritonite (RV 3,6)."
  - "**Batida leve que dói:** aumenta um pouco (RV 2,4). Sem dor, diminui um pouco (RV 0,5)."
  - "**Soltar a mão dói:** aumenta um pouco (RV 2,0)."
  - "**Dor que piora ao levantar a cabeça:** diminui bastante (RV 0,1). A dor é da parede."
  - "**Febre:** quase não muda a probabilidade (RV 1,4)."
blocos:
  - "tabela:Sinais de peritonite na dor abdominal aguda"
  - "conceito:Lendo a tabela da peritonite"
  - "tabela:Achados de apendicite na dor abdominal aguda"
:::

::: gaveta
titulo: Escore de Alvarado
resumo: Dez pontos na suspeita de apendicite
nivel: completo
pontos:
  - "**2 pontos cada:** dor embaixo, à direita, e leucócitos acima de 10.000/µL."
  - "**1 ponto cada:** dor que migrou, falta de apetite, enjoo ou vômito, dor ao soltar a mão, temperatura de 37,3 °C ou mais e mais de 75% de neutrófilos."
  - "**7 ou mais:** aumenta um pouco a probabilidade (RV 3,1)."
  - "**4 ou menos:** diminui bastante (RV 0,1)."
blocos:
  - "conceito:O escore de Alvarado e o ponto que não está no ponto"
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
