---
topico: sistema-nervoso/exame-neurologico/pares-cranianos-vii-a-xii
revisao: pendente
minutos: 13
caso:
  titulo: “É só labirintite, né?”
  texto: >-
    Dona Ivone, 63 anos, hipertensa. Há seis horas, o quarto roda sem parar. Ela vomitou quatro vezes e só fica em pé com ajuda.
    Mexe bem os braços e as pernas. O remédio de tontura já está na bandeja.
  figura: impulso-frente
---

::: pergunta
titulo: O que separa labirinto de AVC?
texto: Antes de aplicar o remédio, você quer ter certeza.
figura: impulso-frente
opcoes:
  - texto: A força da tontura
    retorno: O labirinto derruba tanto quanto o cérebro. A intensidade não separa um do outro.
  - texto: Uma tomografia normal
    retorno: Ela deixa passar muitos AVC do cerebelo e do tronco. Normal, aqui, não dá sossego.
  - texto: O que os olhos dela fazem
    certa: true
    retorno: Eles mostram quem está mandando errado.
explica: >-
  Comece pelo que salta à vista: fala enrolada, rosto torto, visão dupla, braço fraco ou desajeitado. **Qualquer um já é AVC.**
  Nela, nada disso apareceu. Então, olhe os olhos.
:::

::: pergunta
titulo: Para que lado eles batem?
texto: Ela olha para a frente, e os olhos não param.
figura: nistagmo-1
filme: { quadros: [nistagmo-2, nistagmo-3, nistagmo-4], ms: 130 }
opcoes:
  - texto: Para a direita dela
    retorno: Para a direita eles **escorregam**, devagar. O nome vem da volta, que é rápida.
  - texto: Para a esquerda dela
    certa: true
    retorno: O salto é para lá.
  - texto: Para os dois lados, igual
    retorno: Eles vão e voltam, mas não do mesmo jeito. Uma ida é lenta, e a outra é um salto.
explica: >-
  É o **nistagmo**, e o nome vem da parte **rápida**. Na doença do labirinto, ele bate sempre para o **mesmo** lado, e enfraquece
  quando ela olha para o outro. O dela é assim.
:::

::: pergunta
titulo: E neste homem?
texto: Ele também está tonto. Olha para a direita dele, e depois para a esquerda. Siga o **salto**.
figura: nistagmo-direita-1
filme: { quadros: [nistagmo-direita-2, nistagmo-direita-3, nistagmo-direita-1, nistagmo-esquerda-1, nistagmo-esquerda-2, nistagmo-esquerda-3, nistagmo-esquerda-1], ms: 240 }
opcoes:
  - texto: Salta para o lado em que ele olha
    certa: true
    retorno: O salto troca de lado junto com o olhar.
  - texto: Salta sempre para o mesmo lado
    retorno: Olhe de novo. Com o olhar à direita, salta à direita. Com o olhar à esquerda, salta à esquerda.
  - texto: Não salta, só acompanha o dedo
    retorno: Quem acompanha o dedo anda liso. Estes escorregam e voltam de um tranco.
explica: >-
  **Nistagmo que troca de lado vem do cérebro.** O labirinto doente não faz isso. Um cuidado: não leve o olhar até o canto. Ali,
  um abalo pequeno é normal.
:::

::: compara
titulo: Gire a cabeça, curto e rápido
texto: Ela olha para o seu nariz. Você vira a cabeça dela uns 20 graus, de surpresa. Olhe só os **olhos**.
estados:
  - nome: Ficam
    texto: >-
      Os olhos **não largam** o seu nariz. O labirinto avisou na hora que a cabeça mexeu.
    figura: impulso-frente
    filme: { quadros: [impulso-fica, impulso-fica, impulso-fica], ms: 260, pausa: 900 }
  - nome: Escapam
    texto: >-
      Os olhos **vão com a cabeça**, e voltam de um salto. O labirinto daquele lado não avisou.
    figura: impulso-frente
    filme: { quadros: [impulso-escapa, impulso-fica, impulso-fica, impulso-fica], ms: 260, pausa: 900 }
:::

::: pergunta
titulo: Qual resultado assusta?
texto: Nela, os olhos **ficaram** no seu nariz, para os dois lados. E o quarto continua rodando.
figura: impulso-frente
filme: { quadros: [impulso-fica, impulso-fica, impulso-fica], ms: 260, pausa: 900 }
opcoes:
  - texto: Alívio, porque o teste deu normal
    retorno: O **labirinto** está normal. Então, de onde vem tanta tontura?
  - texto: Susto, porque o labirinto está bom
    certa: true
    retorno: Se não é ele, sobra o cérebro.
  - texto: Nada, porque não se testa quem está tonto
    retorno: É o contrário. Este teste **só** vale em quem está tonto agora, e com nistagmo.
explica: >-
  Neste teste, o **normal** é que preocupa. Labirinto bom em quem roda há horas, **sem parar**, é AVC do cerebelo ou do tronco até
  prova em contrário. Na tontura que vem e vai, ele não ajuda.
:::

::: pergunta
titulo: Tape um olho, e destape
texto: O que o olho faz quando você tira a placa?
figura: placa-1
filme: { quadros: [placa-2, placa-3, placa-3], ms: 620, pausa: 1100 }
opcoes:
  - texto: Desce, porque estava mais alto
    certa: true
    retorno: Tapado, ele subiu sozinho. Destapado, voltou ao lugar.
  - texto: Abre a pupila, por causa da luz
    retorno: A pupila até muda um pouco. Aqui, foi o olho inteiro que mudou de lugar.
  - texto: Continua parado, olhando para você
    retorno: Compare a altura dos dois olhos assim que a placa sai. Um deles desce.
explica: >-
  É o **desvio oblíquo**, e vem do **tronco**. Junte os três: impulso normal, nistagmo que troca de lado, desvio oblíquo. **Um só já
  basta** para tratar como AVC. Nenhum dos três quase afasta, se quem examina tem treino.
:::

::: pergunta
titulo: “Diga aaa”
texto: A voz dela está rouca desde cedo. Que lado do céu da boca está fraco?
figura: boca-uvula
opcoes:
  - texto: O esquerdo dela, para onde a úvula foi
    retorno: Foi para lá que ela foi **puxada**. Quem puxa é o lado forte.
  - texto: Nenhum, a úvula dela é assim
    retorno: Há úvula torta de nascença. Mas esta sai do meio **quando** ela diz “aaa”.
  - texto: O direito dela
    certa: true
    retorno: Ele não subiu, e a úvula fugiu dele.
explica: >-
  São o **IX** e o **X**. Cada lado do cérebro manda nos dois lados do palato. Se só um lado caiu, a lesão não está lá em cima: está no
  **tronco**, ou no próprio nervo.
:::

::: pergunta
titulo: Ela pede um copo de água
texto: São seis horas de vômito, e a boca está seca.
opcoes:
  - texto: Dou, porque água não faz mal
    retorno: Ela pode descer para o pulmão, e sem uma tosse para avisar.
  - texto: Testo o vômito, e dou se ela tiver ânsia
    retorno: Ter ânsia não prova que ela engole bem. E muita gente saudável não tem.
  - texto: Nada pela boca, até o teste de engolir
    certa: true
    retorno: Nem água, nem comida, nem comprimido.
explica: >-
  Encoste um cotonete no fundo da garganta, de cada lado. Quem **sente** dos dois lados raramente aspira. Depois vem o teste com goles de
  água, sentada, com alguém treinado. O reflexo do vômito fica por último.
:::

::: pergunta
titulo: A língua faz o contrário
texto: Outro paciente põe a língua para fora. Que lado está fraco?
figura: boca-lingua
opcoes:
  - texto: O direito dele, para onde ela foi
    certa: true
    retorno: O lado bom empurrou, e ninguém empurrou de volta.
  - texto: O esquerdo dele, como na úvula
    retorno: A úvula é **puxada**. A língua é **empurrada**. Por isso a regra vira ao avesso.
  - texto: Os dois, porque ela saiu torta
    retorno: Com os dois fracos, ela mal sairia da boca, e sairia reta.
explica: >-
  É o **XII**. Guarde o par: **a úvula foge do lado fraco, a língua aponta para ele**. Língua fina e tremendo de um lado: é o nervo. Com braço e
  perna fracos: é mais acima.
:::

::: pergunta
titulo: Que músculo você está testando?
texto: Ele vira o rosto para a **esquerda** dele, contra a sua mão.
figura: pescoco-gira
opcoes:
  - texto: O do lado esquerdo, para onde ele vira
    retorno: Olhe o pescoço. A corda que saltou está do **outro** lado.
  - texto: O do lado direito, que saltou no pescoço
    certa: true
    retorno: Ele puxa a orelha direita para a frente, e o rosto vira para a esquerda.
  - texto: O trapézio, que segura a cabeça
    retorno: O trapézio **levanta o ombro**. É a outra metade do teste.
explica: >-
  É o **XI**. Rosto para um lado testa o músculo do **lado oposto**. Depois, peça que ele erga os ombros contra as suas mãos. Cirurgia no
  pescoço é causa comum de ombro caído.
:::

::: pergunta
titulo: O sorriso a pedido e o de verdade
texto: >-
  “Sorria.” O canto direito da boca não sobe. Você conta uma piada, e ele ri **igual** dos dois lados. De onde vem?
figura: rosto-central
opcoes:
  - texto: Do cérebro
    certa: true
    retorno: O riso de verdade desce por outro caminho.
  - texto: Do nervo da face, o VII
    retorno: O nervo serve ao pedido **e** ao riso. Se fosse ele, a risada também sairia torta.
  - texto: De lugar nenhum, ele está fingindo
    retorno: Ninguém finge metade de um sorriso e ri direito logo depois. São dois caminhos diferentes.
explica: >-
  É o mesmo recado da **testa que enruga**, da aula de crânio e face. Peça um movimento por vez e anote os três andares: **testa, olho e
  boca**.
:::

::: pergunta
titulo: Junte as peças da Dona Ivone
texto: >-
  A pupila direita é menor, com a pálpebra um pouco caída. Ela não sente dor no **rosto direito**, nem no **corpo esquerdo**. A força é
  normal. Onde está a lesão?
figura: olhos-horner-direita
opcoes:
  - texto: No labirinto direito
    retorno: Ele faz rodar e vomitar. Mas não mexe na voz, na pupila, nem na pele.
  - texto: No lado esquerdo do cérebro
    retorno: Ele tiraria a dor do rosto e do corpo do **mesmo** lado, o direito. E quase sempre com fraqueza.
  - texto: No tronco, à direita
    certa: true
    retorno: Rosto de um lado, corpo do outro. Só o tronco faz isso.
explica: >-
  É o **AVC do bulbo lateral** (Wallenberg). Ele derruba, rouba a voz e embaralha a pele, mas **poupa a força**. Por isso passa por
  labirintite.
:::

::: fim
titulo: O remédio de tontura esperou
desfecho: >-
  Você acionou o protocolo de **AVC**, com ressonância e Dona Ivone em jejum. O infarto estava no bulbo, do lado direito. Ela ia para
  casa com um comprimido que talvez nem conseguisse engolir.
linhas:
  - "**Tontura sem parar há horas:** impulso, nistagmo e a placa."
  - "**Impulso normal** em quem está rodando: pense no cérebro."
  - "**AVC:** nada pela boca antes do teste de engolir."
:::

::: resumo
linhas:
  - "**VII:** testa, olho e boca. Um pedido de cada vez."
  - "**VIII:** em quem roda sem parar, o impulso normal é o que preocupa."
  - "**IX a XII:** a úvula foge do lado fraco, e a língua aponta para ele."
imagem: fig-45-2
:::

::: gaveta
titulo: Como examinar
resumo: Do rosto à língua, na ordem dos números
passos:
  - "**VII:** enrugar a testa, fechar os olhos com força, mostrar os dentes."
  - "**VIII:** esfregar os dedos em cada ouvido. Procurar nistagmo, sem ir ao canto do olhar."
  - "**IX e X:** ouvir a voz. Pedir um “aaa” comprido."
  - "**IX e X:** cotonete no fundo da garganta, de cada lado. O vômito, só no fim."
  - "**XI:** virar o rosto e erguer os ombros contra a sua mão."
  - "**XII:** olhar a língua parada, e depois para fora."
blocos:
  - "manobra:Exame dos pares cranianos de VII a XII"
  - "checklist:Pares cranianos VII a XII em 10 passos"
  - "conceito:Os seis pares que sobram, e onde eles já apareceram"
  - "perola:1"
:::

::: gaveta
titulo: "Rosto: o VII nervo"
resumo: Testa, olho e boca
pontos:
  - "**Os três andares parados:** nervo. Proteja o olho que não fecha."
  - "**Só a boca:** cérebro. Veja a hora em que começou, e acione o protocolo de AVC."
  - "**Torto a pedido, igual no riso:** cérebro."
  - O VII não faz a pálpebra cair. Pálpebra caída é III ou Horner.
imagem: pares-cranianos-vii-a-xii-1
blocos:
  - "ilustracao:pares-cranianos-vii-a-xii-1"
  - "conceito:A mímica por andares"
  - "sinal:Sinal de Bell"
  - "conceito:Central × periférica: o que este tópico acrescenta"
  - "conceito:Graduar a paralisia facial: o que as fontes oferecem"
  - "conceito:O que acompanha o VII, e por que a gustação fica de fora"
:::

::: gaveta
titulo: "Ouvido e equilíbrio: o VIII nervo"
resumo: Quatro observações, sem aparelho
pontos:
  - "**Surdez de um lado só** é do ouvido ou do nervo, quase nunca do cérebro."
  - "**Braços à frente, olhos fechados:** os dois desviam, labirinto. Um só desvia, cerebelo."
  - "**Marchar no lugar, olhos fechados:** gira para o lado do labirinto fraco."
blocos:
  - "conceito:A raiz coclear: o enquadramento neurológico"
  - "conceito:A raiz vestibular sem aparelho nenhum"
  - "sinal:Manobra de Fukuda"
  - "pense:1"
:::

::: gaveta
titulo: O teste de girar a cabeça
resumo: Impulso cefálico
passos:
  - Pergunte antes sobre dor ou problema no pescoço. Se houver, não faça.
  - Ela olha para o seu nariz. Segure a cabeça dos dois lados.
  - Mexa devagar, até ela relaxar.
  - Gire uns 20 graus, rápido e sem avisar o lado. Repita várias vezes.
  - Olhe os olhos. Ficaram no seu nariz, ou escaparam e voltaram?
imagem: fig-45-4
blocos:
  - "sinal:Teste do impulso cefálico (manobra de Halmagyi)"
  - "ilustracao:fig-45-4"
:::

::: gaveta
titulo: Tontura que não passa
resumo: Labirinto ou AVC?
pontos:
  - "**Achado fora dos olhos** (fala, força, visão): AVC."
  - "**Um destes três:** impulso normal, nistagmo que troca de lado, desvio oblíquo. Trate como AVC."
  - "**Nenhum dos três,** em mãos treinadas: AVC é muito pouco provável."
  - Só vale para tontura **contínua**, com nistagmo.
blocos:
  - "tabela:Vertigem aguda: achados que apontam para acidente vascular"
  - "conceito:Lendo a tabela, e a inversão que ela ensina"
:::

::: gaveta
titulo: "Garganta e voz: IX e X"
resumo: Céu da boca, cotonete e voz
pontos:
  - "**Diga “aaa”:** o palato sobe igual? A úvula foge do lado fraco."
  - "**Cotonete:** sente dos dois lados?"
  - "**Voz rouca ou fanhosa,** água que volta pelo nariz: pense nestes nervos."
  - Palato caído de um lado é **tronco ou nervo**, e não um lado do cérebro.
blocos:
  - "conceito:Dois nervos que se examinam juntos"
  - "sinal:Sinal da cortina"
:::

::: gaveta
titulo: Antes de liberar água e comida
resumo: Quem teve AVC pode aspirar sem tossir
pontos:
  - Nada pela boca antes do teste de engolir.
  - "**Sente o cotonete dos dois lados:** aspirar é muito pouco provável."
  - "**Tosse, engasgo ou voz molhada** depois do gole: pare, e chame a fonoaudiologia."
  - Reflexo do vômito não serve para liberar.
blocos:
  - "tabela:Risco de aspiração após acidente vascular cerebral"
  - "conceito:Lendo a tabela, e por que o reflexo do vômito decepciona"
:::

::: gaveta
titulo: "Pescoço e língua: XI e XII"
resumo: Um gira o rosto, o outro empurra a língua
pontos:
  - "**Rosto para a esquerda:** testa o músculo direito do pescoço."
  - "**Ombro que não sobe:** trapézio do mesmo lado."
  - "**Língua:** aponta para o lado fraco."
  - "**Fina e tremendo:** lesão do nervo, e não do cérebro."
imagem: fig-45-3
blocos:
  - "conceito:Trapézio, esternocleidomastóideo e a língua que desvia"
  - "ilustracao:fig-45-3"
  - "sinal:Desvio da língua na protrusão"
  - "ilustracao:fig-45-2"
:::

::: gaveta
titulo: Fala enrolada e engasgo
resumo: Bulbar ou pseudobulbar
pontos:
  - "**Bulbar:** nervos. Língua fina, que treme. Reflexos apagados."
  - "**Pseudobulbar:** os dois lados do cérebro. Mandíbula com reflexo vivo, riso e choro sem freio."
blocos:
  - "conceito:Bulbar × pseudobulbar"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos do rosto à garganta
passos:
  - Liberar a comida porque houve ânsia.
  - Julgar o rosto só pelo riso.
  - Escrever “paralisia facial” sem dizer os andares.
  - Achar que o impulso normal tranquiliza.
  - Procurar nistagmo no canto do olhar.
  - Culpar um lado do cérebro pelo palato caído.
blocos:
  - "conceito:Seis erros no exame dos pares VII a XII"
  - "perola:2"
  - "relampago:1"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as frases finais
nivel: completo
blocos:
  - "cena:1"
  - "conceito:Quanto os examinadores concordam, nervo a nervo"
  - "conceito:Onde este tópico encontra os outros"
  - "resumo:1"
:::
