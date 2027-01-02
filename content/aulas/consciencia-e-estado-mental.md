---
topico: sistema-nervoso/exame-neurologico/consciencia-e-estado-mental
revisao: pendente
minutos: 12
caso:
  titulo: “Ele só está com sono”
  texto: >-
    Caio, 26 anos, caiu da bicicleta no fim da tarde. Desmaiou, acordou e veio andando ao pronto-socorro. Ficou em
    observação. São 21 h, e a mãe acha que ele dorme pesado demais.
  figura: acordar-olhar
---

::: pergunta
titulo: Ele piorou?
texto: Às 20 h, um colega anotou **sonolento**. Às 21 h, outro anotou **torporoso**.
figura: acordar-olhar
opcoes:
  - texto: Sim, torporoso é pior do que sonolento
    retorno: No livro, é. Mas cada pessoa usa essas palavras de um jeito, e os dois podem ter visto a mesma coisa.
  - texto: Não, são dois nomes para o mesmo sono
    retorno: Pode ser, e pode não ser. Se ele piorou, a dúvida atrasa o socorro.
  - texto: Não dá para saber
    certa: true
    retorno: Os dois escreveram o que acharam, e não o que viram.
explica: >-
  Escreva o que ele **faz**, e o que **você** precisou fazer para conseguir. É o que a escala de **Glasgow** organiza. Hoje
  você monta uma, com o Caio.
:::

::: ordena
titulo: Como se acorda alguém?
texto: Ponha em ordem, do mais leve ao mais forte.
itens:
  - { texto: "Olhar, sem falar nada" }
  - { texto: "Falar em tom normal", cedo: "Antes de falar, olhe. Ele pode já estar de olhos abertos, ou mexer um lado só." }
  - { texto: "Chamar alto, pelo nome", cedo: "Fale em tom normal primeiro. Se ele acordar com isso, você já tem a resposta." }
  - { texto: "Tocar e sacudir o ombro", cedo: "Ainda falta a voz alta. O toque vem depois dela." }
  - { texto: "Apertar a unha com uma caneta", cedo: "A dor é o último degrau. Ainda há um mais leve antes dela." }
explica: >-
  Pare no primeiro que funcionar. **É ele que vai para o papel**: “abre os olhos quando chamo alto”. Assim, o próximo colega
  repete igual.
:::

::: pergunta
titulo: Onde você aperta?
texto: Em outro paciente, nem a voz nem o ombro funcionaram. Chegou a vez da dor.
opcoes:
  - texto: No osso, acima do olho
    retorno: Dói, mas pode fazer a pessoa **fechar** os olhos. E você quer justamente ver se eles abrem.
  - texto: Na unha, com uma caneta
    certa: true
    retorno: Ela dói sem ferir, e dá para repetir igual nas duas mãos.
  - texto: Na sola do pé, com um risco
    retorno: O pé pode fugir por um reflexo da medula, sem o cérebro saber.
explica: >-
  Aumente a pressão aos poucos, e solte assim que houver resposta. Depois, repita na **outra mão**. Um lado pode responder, e o
  outro não.
depois:
  figura: acordar-apertar
:::

::: compara
titulo: O que a mão faz com a dor
texto: >-
  Agora aperte o **músculo do ombro**, perto do pescoço. Quanto mais certeiro o movimento, mais cérebro está no comando.
estados:
  - nome: Acha a dor
    texto: "Nota **5**. A outra mão **vai até lá** e tenta tirar a sua. Ele sabe onde dói."
    figura: dor-repouso
    filme: { quadros: [dor-localiza, dor-localiza], ms: 900 }
  - nome: Foge
    texto: "Nota **4**. O braço só **se afasta**. Ele sente, mas não acha o lugar."
    figura: dor-repouso
    filme: { quadros: [dor-retira, dor-retira], ms: 900 }
  - nome: Fecha
    texto: "Nota **3**. Os dois braços **se dobram** sobre o peito. É a **decorticação**."
    figura: dor-repouso
    filme: { quadros: [dor-flexao, dor-flexao], ms: 900 }
  - nome: Estica
    texto: "Nota **2**. Os braços **se esticam** e giram para dentro. É a **descerebração**."
    figura: dor-repouso
    filme: { quadros: [dor-extensao, dor-extensao], ms: 900 }
:::

::: compara
titulo: Três perguntas, três notas
texto: "O movimento tem mais duas notas: **6**, quando obedece ao seu pedido, e **1**, quando nada se mexe."
estados:
  - nome: Olhos
    texto: "**4** já estavam abertos. **3** abrem com a voz. **2** abrem com a dor. **1** não abrem."
    figura: acordar-falar
  - nome: Fala
    texto: "**5** sabe quem é, onde está e que dia é. **4** conversa, mas confuso. **3** solta palavras. **2** só geme. **1** nada."
    figura: acordar-falar
  - nome: Movimento
    texto: "**6** obedece. **5** acha a dor. **4** foge dela. **3** fecha os braços. **2** estica. **1** nada."
    figura: acordar-apertar
:::

::: pergunta
titulo: Dê as três notas ao Caio
texto: >-
  Você chama alto, e ele abre os olhos. Pergunta onde está, e ele diz “bola... casa...”. Você aperta o ombro, e a mão vem tirar
  a sua.
figura: acordar-falar
opcoes:
  - texto: Olhos 4, fala 3, movimento 5
    retorno: O 4 é de quem já está com os olhos abertos quando você chega. Ele precisou da sua voz.
  - texto: Olhos 3, fala 4, movimento 5
    retorno: O 4 é de quem monta frases, mesmo errando o dia ou o lugar. Ele só soltou palavras.
  - texto: Olhos 3, fala 3, movimento 5
    certa: true
    retorno: Voz, palavras soltas e a mão que acha a dor.
explica: >-
  Escreva as **três notas**, e só depois a soma: O3 V3 M5, total **11**, às 21 h. Duas pessoas com o mesmo total podem estar muito
  diferentes.
:::

::: pergunta
titulo: Uma mão vem, a outra não
texto: >-
  Você aperta o ombro direito, e a mão **esquerda** vem tirar a sua. Aperta o esquerdo, e a mão direita **nem se mexe**. Que nota
  vai para o movimento?
figura: dor-localiza
opcoes:
  - texto: 5, a do melhor lado
    certa: true
    retorno: A escala pergunta quanto o cérebro ainda consegue.
  - texto: 1, a do pior lado
    retorno: O 1 diria que ele não mexe nada. Uma das mãos acabou de provar o contrário.
  - texto: 3, a média dos dois
    retorno: O 3 é o nome de uma postura, com os dois braços dobrados. Ele não fez isso.
explica: >-
  O braço parado é **outra notícia**, e vai escrita ao lado: “não mexe a mão direita”. Um lado que falha aponta para um **lado do
  cérebro**.
:::

::: pergunta
titulo: São 22 h, e você voltou
texto: Estes são os totais do Caio, de hora em hora.
figura: glasgow-caindo
opcoes:
  - texto: É tarde, e ele está dormindo mais fundo
    retorno: Quem só dorme acorda com a voz e volta a conversar. Sono não tira pontos.
  - texto: Ele está piorando, e chamo ajuda já
    certa: true
    retorno: Perdeu 4 pontos em duas horas.
  - texto: Ainda espero, porque coma é 8 ou menos
    retorno: Ele ainda não chegou lá, mas está **descendo**. Você quer agir antes do 8, e não depois.
explica: >-
  Um total sozinho diz pouco. **A queda** diz muito. Por isso, repita sempre do mesmo jeito, e anote a hora.
:::

::: pergunta
titulo: Você abre os olhos dele
texto: A pupila grande não fecha com a luz. O que está acontecendo?
figura: olhos-midriase-luz
opcoes:
  - texto: Algo empurra o cérebro de um lado
    certa: true
    retorno: Um lado do corpo parou, e uma pupila abriu.
  - texto: Ele bebeu, ou tomou algum remédio
    retorno: Bebida e remédio pegam os **dois** olhos por igual. Aqui, um está diferente do outro.
  - texto: O olho bateu no chão na queda
    retorno: Uma pancada no olho pode abrir a pupila. Mas não faz ninguém parar de conversar.
explica: |
  É sangue entre o osso e o cérebro, o **hematoma epidural**. Ele desmaiou, acordou e apagou de novo: é o **intervalo lúcido**,
  que aparece em até metade dos casos.

  **Agora, tudo junto:** cuidar da respiração, pedir a tomografia e chamar a neurocirurgia.
:::

::: pergunta
titulo: O que vem primeiro?
texto: >-
  Dona Nair, 66 anos, usa insulina. A filha a encontrou **suada** e sem acordar. O braço direito está fraco.
opcoes:
  - texto: A tomografia, porque um lado fraco é AVC
    retorno: Parece mesmo. Mas existe um exame de um minuto que vem antes, e pode resolver tudo.
  - texto: Anotar o Glasgow, e repetir em uma hora
    retorno: Anotar é preciso, mas vigiar não trata. Sem açúcar, o cérebro dela não pode esperar.
  - texto: A glicemia, na ponta do dedo
    certa: true
    retorno: Falta de açúcar imita um AVC, até com um lado fraco.
explica: >-
  **Todo mundo que não acorda** faz glicemia capilar na chegada. Baixa: glicose na veia, já. Normal: siga para a tomografia, sem
  parar no caminho.
:::

::: pergunta
titulo: Acordado, e pensando direito?
texto: >-
  Seu Ari, 81 anos, trata uma pneumonia. Está de olhos abertos, quieto, e responde “sim” para tudo. A filha diz: “ele não é assim”.
  Por onde você começa?
opcoes:
  - texto: Por nada, porque ele está acordado e calmo
    retorno: Acordado é uma coisa. Pensar direito é outra. Quieto demais também é sinal.
  - texto: Pela memória, perguntando o almoço
    retorno: Sem atenção, ele erra a memória mesmo que ela esteja boa.
  - texto: Pela atenção, com os dias da semana de trás para a frente
    certa: true
    retorno: Se a atenção falha, nenhum outro teste vale.
explica: >-
  **Nível** é estar acordado. **Conteúdo** é pensar direito. Confusão que chega em dias, com a atenção ruim, é **delirium**.
  Procure a causa: a infecção, um remédio novo, a glicose.
:::

::: pergunta
titulo: Confusa, ou sem palavras?
texto: >-
  Dona Ester, 70 anos, fala estranho há uma hora. “Levante a mão esquerda.” Ela levanta. “Como se chama isto?” Ela olha a caneta: “é
  a... a coisa... de escrever”.
opcoes:
  - texto: Ela está confusa
    retorno: Quem está confuso se perde na ordem. Ela entendeu, e cumpriu.
  - texto: Ela perdeu as palavras
    certa: true
    retorno: A ideia está lá. O que não sai é o nome.
  - texto: Ela não está ouvindo bem
    retorno: Ela cumpriu uma ordem que só ouviu. O ouvido está bom.
explica: >-
  É **afasia**. Ela aponta o lado do cérebro que cuida da fala, quase sempre o **esquerdo**. Começou há uma hora: protocolo de
  **AVC** agora.
:::

::: pergunta
titulo: A soma deu 6. É coma?
texto: >-
  Homem de 52 anos. Olhos abertos sozinho, nenhuma palavra, nenhum movimento, nem com dor. O que você faz antes de escrever “coma”?
opcoes:
  - texto: Peço que ele olhe para cima
    certa: true
    retorno: Ele olhou. Estava ouvindo tudo.
  - texto: Aperto a unha com mais força
    retorno: A dor já foi testada. Se ele estiver acordado, você só o machuca.
  - texto: Nada, porque 6 já é coma
    retorno: Quem está em coma não abre os olhos sozinho. A soma esconde isso.
explica: >-
  É a **síndrome do cativeiro**. A lesão corta os fios do corpo inteiro, e quase só sobra o olhar para cima. Cuide do que fala perto
  dele, e combine um sinal para o “sim”.
:::

::: fim
titulo: A queda falou mais do que o número
desfecho: >-
  A tomografia mostrou o sangue, do mesmo lado da pupila grande. O Caio foi operado naquela noite, e acordou perguntando da
  bicicleta. Três notas, com a hora ao lado, mostraram o que “torporoso” escondia.
linhas:
  - "**Escreva o que ele faz**, e o que você fez para conseguir."
  - "**Três notas, com a hora.** O que assusta é a queda."
  - "**Um lado diferente do outro:** imagem agora. Glicemia, sempre."
:::

::: resumo
linhas:
  - "**Acordar:** olhar, falar, chamar alto, sacudir, apertar a unha. Pare no que funcionar."
  - "**Glasgow:** olhos até 4, fala até 5, movimento até 6, sempre do melhor lado."
  - "**Acordado não é lúcido.** Teste a atenção antes de qualquer outra coisa."
imagem: fig-43-2
:::

::: gaveta
titulo: Como examinar
resumo: Do olhar à unha, sem pular degrau
passos:
  - Olhe antes de tocar. Postura, respiração, olhos, e se um lado mexe menos.
  - Fale em tom normal. Depois, chame alto.
  - Toque e sacuda o ombro, com firmeza.
  - Aperte a unha com uma caneta, nas duas mãos.
  - Anote as três notas, o que você usou e a hora.
  - Compare pupilas, face, braços e pernas.
  - Faça a glicemia na ponta do dedo.
  - Se ele responde, teste a atenção, a orientação e a fala.
blocos:
  - "manobra:Nível de consciência e triagem do estado mental"
  - "checklist:Consciência e estado mental em 10 passos"
  - "ilustracao:fig-43-2"
:::

::: gaveta
titulo: Escala de Glasgow
resumo: Olhos 4, fala 5, movimento 6
pontos:
  - "**Olhos:** 4 abertos, 3 com a voz, 2 com a dor, 1 não abrem."
  - "**Fala:** 5 orientada, 4 confusa, 3 palavras soltas, 2 sons, 1 nada."
  - "**Movimento:** 6 obedece, 5 acha a dor, 4 foge, 3 dobra, 2 estica, 1 nada."
  - O total vai de **3 a 15**. Perto de **8 ou menos**, é coma.
blocos:
  - "tabela:Escala de coma de Glasgow: os três componentes"
  - "conceito:Lendo a tabela, e as pequenas discordâncias entre as fontes"
  - "pense:1"
:::

::: gaveta
titulo: Por que não só o total
resumo: A mesma soma, duas pessoas diferentes
pontos:
  - Escreva os **três números** e o estímulo que usou.
  - O total serve para comparar a **mesma pessoa** ao longo do tempo.
  - Se uma nota não pode ser testada, o total perde o sentido. Diga o motivo.
blocos:
  - "conceito:Por que se abandonou o adjetivo"
  - "entendimento:Por que o total sozinho engana"
:::

::: gaveta
titulo: As duas posturas
resumo: Braços que se dobram, braços que se esticam
pontos:
  - "**Dobram sobre o peito:** decorticação, nota 3."
  - "**Esticam e giram para dentro:** descerebração, nota 2."
  - Passar da primeira para a segunda é piora.
imagem: consciencia-e-estado-mental-1
blocos:
  - "ilustracao:consciencia-e-estado-mental-1"
:::

::: gaveta
titulo: Acordado ou pensando direito?
resumo: Nível e conteúdo são duas perguntas
pontos:
  - "**Nível:** quanto ele está acordado. Depende do tronco do cérebro."
  - "**Conteúdo:** se ele pensa com ordem. Depende do córtex."
  - Um pode falhar sem o outro.
blocos:
  - "conceito:Duas perguntas, não uma"
  - "perola:1"
:::

::: gaveta
titulo: Conversa de três minutos
resumo: Atenção, orientação, memória e fala
passos:
  - "**Atenção,** antes de tudo: os dias da semana, de trás para a frente."
  - "**Orientação:** onde está, e que dia é."
  - "**Memória:** o que aconteceu hoje."
  - "**Fala:** voz rouca, fala arrastada ou falta de palavras?"
blocos:
  - "conceito:A triagem que cabe em três minutos"
  - "perola:2"
:::

::: gaveta
titulo: Um lado diferente do outro
resumo: O achado que tem endereço
pontos:
  - "**Fraqueza, campo de visão perdido ou afasia:** um lado do cérebro."
  - "**Nervo da face ou do olho:** tronco do cérebro."
  - Falta de açúcar e doença do fígado também podem dar um lado fraco.
  - Dois lados iguais **não afastam** doença do cérebro.
blocos:
  - "conceito:O que muda quando o achado tem endereço"
:::

::: gaveta
titulo: A respiração de quem não acorda
resumo: O ritmo também é exame
pontos:
  - "**Muito lenta:** pense em opioide, e olhe as pupilas."
  - "**Funda e rápida, sem parar:** acidose, como no diabetes."
  - "**Sobe, desce e para:** Cheyne-Stokes. Vem do cérebro ou do coração."
blocos:
  - "conceito:O padrão respiratório como dado neurológico"
:::

::: gaveta
titulo: Delirium
resumo: Chega em dias, e a atenção falha
pontos:
  - Pode ser agitado, ou **quieto demais**.
  - As causas comuns têm tratamento. Infecção, remédio, glicose, coração e pulmão.
  - "**Demência** chega em meses ou anos, e no começo a atenção se mantém."
blocos:
  - "conceito:Rebaixamento não é delirium, e os dois convivem"
:::

::: gaveta
titulo: Pressão alta dentro da cabeça
resumo: Pressão sobe, pulso desce
pontos:
  - Dor de cabeça que só cresce, vômito pela manhã, sono demais.
  - "**Pressão que sobe com pulso que desce:** reflexo de Cushing. É urgência."
  - Olhe o fundo do olho, mas não espere por ele.
blocos:
  - "conceito:O que a hipertensão intracraniana acrescenta ao exame"
  - "sinal:Reflexo de Cushing"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos ao lado da cama
passos:
  - Anotar só o total.
  - Dar a nota do lado fraco.
  - Chamar de sonolento quem está confuso, ou sem palavras.
  - Apertar acima do olho para ver se ele abre.
  - Esquecer que a respiração em ciclos muda o exame.
  - Terminar sem comparar os dois lados.
blocos:
  - "conceito:Seis erros na avaliação da consciência"
  - "perola:3"
  - "relampago:1"
:::

::: gaveta
titulo: O peso de cada achado
resumo: Os números, e como ler cada um
nivel: completo
pontos:
  - "**Uma pupila maior que a outra, em coma:** aponta lesão dentro do crânio."
  - "**As duas reagem à luz:** pesa a favor de glicose, sódio, fígado ou remédio."
  - "**Pressão de 160 ou mais, sem pancada:** também aponta lesão."
blocos:
  - "tabela:Três achados que separam lesão estrutural de causa metabólica"
  - "conceito:Lendo a tabela: a pressão arterial e as pupilas como sinais neurológicos"
  - "conceito:Quanto os examinadores concordam"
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
