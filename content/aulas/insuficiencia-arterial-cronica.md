---
topico: sistema-vascular-periferico/exame-vascular-periferico/insuficiencia-arterial-cronica
revisao: pendente
minutos: 10
caso:
  titulo: Ele para a cada duas quadras
  texto: >-
    Seu Jair, 61 anos, fuma desde os 20. Há um ano, a perna direita trava quando ele anda. Ele para, a dor passa, e ele
    segue. Duas quadras depois, trava de novo.
  figura: arterias-das-pernas
---

::: conversa
titulo: Três perguntas antes de tocar na perna
paciente: Seu Jair
abre: "Dou umas duas quadras e a perna trava. Paro um pouco, passa, e sigo."
turnos:
  - opcoes:
      - voce: "Deve ser a idade, não é?"
        paciente: "É, já são 61."
        retorno: "Você respondeu no lugar dele. Dor que volta sempre na mesma distância não é idade."
      - voce: "Onde dói, exatamente?"
        paciente: "Aqui, na batata da perna direita."
        retorno: "**O músculo que dói é uma pista.** O problema fica acima dele."
        certa: true
      - voce: "O senhor tem dor nas costas também?"
        paciente: "Às vezes. Quem não tem?"
        retorno: "Pode importar, mas você ainda não sabe onde a perna dói. Comece pelo lugar."
  - opcoes:
      - voce: "Para passar, o senhor precisa sentar?"
        paciente: "Não. Fico em pé mesmo, olhando uma vitrine, e passa."
        retorno: "**Parar em pé basta.** Guarde isso: daqui a pouco, vai separar a artéria do nervo."
        certa: true
      - voce: "O senhor toma algum remédio para a dor?"
        paciente: "Não precisa. Ela passa sozinha."
        retorno: "Sozinha como? Em pé, sentado ou com as pernas para cima? É isso que muda o diagnóstico."
  - opcoes:
      - voce: "De zero a dez, quanto dói?"
        paciente: "Uns sete, na hora que trava."
        retorno: "A nota não diz se a doença avança. Falta comparar com o ano passado."
      - voce: "Já pensou em andar menos?"
        paciente: "Já. Quase não saio mais de casa."
        retorno: "Nesta doença, caminhar faz parte do tratamento. E você ainda não sabe se ela piorou."
      - voce: "E no ano passado, quantas quadras o senhor andava?"
        paciente: "Umas seis. Hoje, só duas."
        retorno: "**A distância encurtou:** a doença está avançando."
        certa: true
explica: "Dor que vem **com os passos**, na mesma distância, e passa parado é **claudicação**. Mas metade das pessoas com a doença não sente nada. Por isso, o exame vale também para quem não se queixa."
:::

::: pergunta
titulo: Ela também para a cada duas quadras
texto: >-
  Uma vizinha conta quase a mesma história. Só que ela precisa **sentar** para melhorar. Apoiada no carrinho do mercado,
  anda bem mais. De onde vem a dor dela?
opcoes:
  - texto: Da artéria da perna
    retorno: Na artéria, parar em pé já basta, e o carrinho não muda nada.
  - texto: Das veias da perna
    retorno: Na veia, o alívio vem com as pernas para cima. E a dor raramente obriga a parar.
  - texto: Dos nervos, apertados na coluna
    certa: true
    retorno: Dobrar o corpo para a frente abre espaço para eles.
explica: >-
  O que alivia diz quem dói. **Parar em pé:** artéria. **Sentar:** nervo. **Pernas para cima:** veia.
:::

::: compara
titulo: A artéria por dentro
texto: Por que só dói andando?
estados:
  - nome: Livre
    figura: arteria-livre
    texto: O músculo pede mais sangue no esforço, e a artéria entrega.
  - nome: Com placa
    figura: arteria-placa
    texto: >-
      Parado, o pouco que passa basta. Andando, o músculo pede mais e **não recebe**. Dói. É o caso de Seu Jair.
  - nome: Fechada
    figura: arteria-tampada
    texto: >-
      Um coágulo fechou o que restava. Falta sangue **até em repouso**. Só os caminhos finos em volta ainda ajudam.
:::

::: toque
titulo: Onde está o aperto?
texto: >-
  A panturrilha direita dói. O pulso da **virilha** está cheio, e o de **trás do joelho** sumiu. Toque no trecho doente.
figura: arterias-das-pernas
marcas:
  - { forma: letra, x: 0.39, y: 0.25, texto: "2+", cor: ok, rotulo: Cheio }
  - { forma: letra, x: 0.31, y: 0.58, texto: "0", cor: alerta, rotulo: Ausente }
alvo: { x0: 0.17, y0: 0.29, x1: 0.49, y1: 0.54 }
zonas:
  - { x0: 0.17, y0: 0.62, x1: 0.49, y1: 1, texto: "É aqui que dói, mas o pulso já faltava antes, no joelho. O aperto está mais acima." }
  - { x0: 0.17, y0: 0, x1: 0.49, y1: 0.21, texto: "Até aqui o sangue passa bem: logo abaixo, o pulso da virilha está cheio." }
  - { x0: 0.52, y0: 0, x1: 0.95, y1: 1, texto: "Esta é a perna esquerda dele, a que não dói." }
perto: Fica entre o último pulso cheio e o primeiro que falta.
explica: >-
  O aperto está na **coxa**, e a dor aparece no músculo **abaixo** dele. Se doessem também a nádega e a coxa, e o pulso da
  virilha faltasse, o aperto estaria mais em cima: na **aorta ou nas ilíacas**.
depois:
  - { forma: letra, x: 0.35, y: 0.42, texto: "!", cor: alerta, rotulo: Trecho doente }
:::

::: compara
titulo: A gravidade mostra o que falta
texto: Deitada, a perna de Seu Jair parece normal. Mude a altura dela.
estados:
  - nome: Para cima
    figura: perna-erguida-1
    filme: { quadros: [perna-erguida-1, perna-erguida-2, perna-erguida-3, perna-erguida-3, perna-erguida-3], ms: 700, pausa: 1200 }
    texto: >-
      Um minuto assim. A direita **empalidece**: o pouco sangue que chega não consegue subir. A outra quase não muda.
  - nome: Pendurada
    figura: perna-pendente-1
    filme: { quadros: [perna-pendente-1, perna-pendente-2, perna-pendente-3, perna-pendente-3, perna-pendente-3], ms: 700, pausa: 1200 }
    texto: >-
      Agora, sentado. A direita fica **vermelho-escura**: os vasos, com falta de sangue, se abriram ao máximo, e a gravidade
      os enche de uma vez.
:::

::: pergunta
titulo: O truque para dormir
texto: >-
  Um amigo dele tem a mesma doença, mais avançada. Acorda toda noite com dor no pé, e descobriu sozinho um jeito de
  dormir. Qual?
opcoes:
  - texto: Com dois travesseiros embaixo das pernas
    retorno: Isso alivia a veia. Na artéria doente, erguer o pé tira o pouco sangue que chega.
  - texto: Com a perna para fora da cama
    certa: true
    retorno: A gravidade leva o sangue até o pé.
  - texto: De lado, com os joelhos dobrados
    retorno: Pode ser confortável, mas não muda a altura do pé. Pense no que você acabou de ver.
explica: >-
  É a **dor de repouso**, sinal de extrema gravidade. O truque tem um preço: o pé pendurado **incha**, e o inchaço piora a
  falta de sangue.
:::

::: pergunta
titulo: Qual ferida é da artéria?
texto: Duas feridas que não fecham. Olhe o endereço de cada uma.
opcoes:
  - texto: Acima do tornozelo, por dentro
    figura: ferida-venosa
    retorno: Este é o endereço da **veia**, com a pele castanha em volta. É rasa e melhora com a perna para cima.
  - texto: No calcanhar, na borda e no dedo
    figura: ferida-arterial
    certa: true
    retorno: Nas pontas e nos apoios, onde o sangue chega por último.
explica: >-
  A da artéria tem fundo **preto**, dói muito e piora deitado. A da veia dói menos e piora com a perna pendurada. Na dúvida,
  **sinta os pulsos**.
:::

::: pergunta
titulo: A ferida que não dói
texto: >-
  Um furo redondo na sola, cercado de calo grosso. A pessoa **não sente nada**, e nem sabia dele. O que falta neste pé?
figura: planta-ferida
opcoes:
  - texto: Sensibilidade
    certa: true
    retorno: O pé não avisou.
  - texto: Sangue
    retorno: Ferida por falta de sangue dói muito. Esta não dói nada, e é isso que chama a atenção.
  - texto: Veias que funcionem
    retorno: A ferida da veia fica acima do tornozelo, e não no apoio da sola.
explica: >-
  É o **mal perfurante plantar**. O nervo não avisa, e a pessoa pisa na ferida. Pense em **diabetes** e em hanseníase. E
  sinta os pulsos mesmo assim: no diabético, os dois problemas andam juntos.
:::

::: pergunta
titulo: Uma garrafa gelada
texto: >-
  Ela pega uma garrafa gelada, e quatro dedos mudam de cor, três vezes seguidas. Qual destas mãos vem **primeiro**?
opcoes:
  - texto: Azul
    figura: raynaud-azul
    retorno: O azul é o sangue parado, já sem oxigênio. Antes, algo fechou a entrada.
  - texto: Vermelha
    figura: raynaud-vermelho
    retorno: O vermelho é o fim da crise, quando o sangue volta de uma vez.
  - texto: Branca
    figura: raynaud-branco
    certa: true
    retorno: O frio fecha a artéria, e o sangue não entra.
explica: >-
  **Fechou, parou, voltou:** branco, azul, vermelho. É o **fenômeno de Raynaud**. Vem com frio ou emoção, e nem sempre
  mostra as três cores.
:::

::: pergunta
titulo: Roxas o ano todo
texto: >-
  Moça de 20 anos, com as mãos roxas e suadas **o tempo todo**, há anos. Não há dor nem ferida, e os pulsos estão
  cheios. O que você diz a ela?
figura: acrocianose
opcoes:
  - texto: “É falta de sangue, vamos ao cirurgião”
    retorno: Falta de sangue dói, e o pulso some. Os dela estão cheios.
  - texto: “É Raynaud, fuja do frio”
    retorno: O Raynaud vem em crises, e as cores mudam. A dela não vai embora.
  - texto: “Não é artéria fechada, e é benigno”
    certa: true
    retorno: É a **acrocianose**.
explica: >-
  Três cores sem artéria entupida. **Constante** e só até o punho: acrocianose. Em **crises**: Raynaud. Em **rede**, com
  centros pálidos: livedo.
:::

::: pergunta
titulo: Qual destes pés é a emergência?
texto: Nos dois, parte do tecido morreu. Um deles pode matar a pessoa.
opcoes:
  - texto: Dois dedos pretos e murchos
    figura: gangrena-seca
    retorno: É grave. Mas aqui há uma fronteira nítida entre o morto e o vivo. Compare com o outro.
  - texto: Pé inchado, com bolhas
    figura: gangrena-umida
    certa: true
    retorno: Sem fronteira, e a vermelhidão já sobe.
explica: >-
  Na gangrena **úmida** há infecção: inchaço, secreção e mau cheiro. Ela se espalha e **pode matar**. Na **seca**, o
  tecido ficou duro e preto, com limite nítido.
:::

::: pergunta
titulo: 84 no tornozelo, 140 no braço
texto: >-
  O **índice tornozelo-braço** é uma divisão: a pressão do tornozelo sobre a do braço. Seu Jair tem 84 e 140. O que o
  número diz?
opcoes:
  - texto: 0,6. A artéria está estreita
    certa: true
    retorno: 84 dividido por 140 dá 0,6. Abaixo de **0,9** já é doença.
  - texto: 1,7. A artéria está dura
    retorno: A conta saiu ao contrário. O tornozelo vai em cima, e o braço embaixo.
  - texto: 56 de diferença. Está normal
    retorno: O índice é uma divisão, e não uma subtração. No normal, o tornozelo iguala o braço ou passa dele.
explica: >-
  De **0,5 a 0,8**, a pessoa costuma ter dor ao andar, como Seu Jair. Abaixo de **0,5**, a perna está ameaçada.
:::

::: pergunta
titulo: E se o índice der 1,4?
texto: Mulher com diabetes há vinte anos. O índice dá **1,4**, mas o pé está frio e sem pulso. Em quem você acredita?
opcoes:
  - texto: No número, que é exato
    retorno: Ele é exato, e está medindo outra coisa. Pense no que o diabetes faz com a parede da artéria.
  - texto: No pé frio e sem pulso
    certa: true
    retorno: A artéria endureceu, e o aparelho não consegue fechá-la.
  - texto: Em nenhum dos dois, e repete em um ano
    retorno: Pé frio e sem pulso em quem tem diabetes não espera um ano.
explica: >-
  Com cálcio na parede, a pressão do tornozelo sai **falsa e alta**. É comum no **diabetes** e na **doença dos rins**.
  Índice alto demais não tranquiliza. Nesse caso, mede-se a pressão do **dedo do pé**.
:::

::: fim
titulo: Duas quadras contam a história
desfecho: >-
  Seu Jair parou de fumar e entrou num programa de caminhada. Toma uma estatina e um antiagregante. Três meses depois,
  já anda cinco quadras.
linhas:
  - "**Pergunte:** onde dói, o que alivia e quantas quadras."
  - "**O aperto fica acima do músculo que dói.** Os pulsos dizem em que trecho."
  - "**Dor de repouso, ferida ou gangrena:** cirurgia vascular sem demora."
:::

::: resumo
linhas:
  - "**Dói andando e passa em pé, parado:** artéria estreita."
  - "**Pálida erguida, vermelho-escura pendurada:** falta sangue nesta perna."
  - "**Dor de repouso, ferida ou índice abaixo de 0,5:** a perna está ameaçada."
imagem: fig-29-3
:::

::: gaveta
titulo: O que perguntar
resumo: Quatro perguntas que fazem o diagnóstico
passos:
  - Onde dói? O aperto fica acima do músculo que dói.
  - "O que alivia: parar em pé, sentar ou erguer as pernas?"
  - Quantas quadras hoje? E há um ano?
  - Onde a pessoa põe a perna para dormir?
blocos:
  - "conceito:A doença que se diagnostica pela história e se localiza pelo exame"
  - "ilustracao:fig-29-3"
  - "conceito:A dor que anda com o paciente"
  - "perola:2"
:::

::: gaveta
titulo: Artéria, nervo ou veia?
resumo: O que alivia responde
pontos:
  - "**Artéria:** parar em pé já basta."
  - "**Nervo:** precisa sentar ou dobrar o corpo para a frente."
  - "**Veia:** melhora com as pernas para cima, e raramente obriga a parar."
blocos:
  - "tabela:Três claudicações que se separam pela pergunta certa"
  - "entendimento:Por que a diferença entre parar de pé e precisar sentar"
:::

::: gaveta
titulo: Como examinar a perna
resumo: Olhar, tocar, erguer e pendurar
passos:
  - As duas pernas à mostra, lado a lado.
  - Olhe a pele, as unhas, os calos, a sola e o espaço entre os dedos.
  - Compare a temperatura com o dorso dos seus dedos.
  - Sinta todos os pulsos e procure sopros.
  - "**Erga as duas a 90 graus por 1 minuto:** a doente empalidece."
  - "**Volte a deitar:** a cor retorna em 5 a 12 segundos no normal."
  - "**Pendure:** a doente fica vermelho-escura."
imagem: insuficiencia-arterial-cronica-1
blocos:
  - "manobra:Exame do membro na suspeita de insuficiência arterial"
  - "checklist:Membro isquêmico em 10 passos"
  - "ilustracao:insuficiencia-arterial-cronica-1"
  - "sinal:Palidez à elevação e rubor pendente"
:::

::: gaveta
titulo: Dor de repouso
resumo: Extrema gravidade
pontos:
  - Dói deitado, à noite, sobretudo no pé.
  - A pessoa dorme com a perna para fora da cama.
  - O pé pendurado incha, e o inchaço piora a dor.
  - "**Sem demora:** cirurgia vascular."
blocos:
  - "perola:1"
:::

::: gaveta
titulo: O que a pele mostra
resumo: Vale comparar, e não olhar um lado só
pontos:
  - "**Não servem sozinhos:** pele fina, perna sem pelos e demora da cor no dedo apertado."
  - "**Serve:** um pé mais frio que o **outro**."
  - "**É normal:** pé mais frio que a panturrilha do mesmo lado."
blocos:
  - "conceito:O que a inspeção do membro isquêmico mostra"
  - "conceito:Uma divergência que muda o que se escreve no prontuário"
:::

::: gaveta
titulo: "Feridas: de quem são?"
resumo: O endereço, a dor e os pulsos
pontos:
  - "**Da artéria:** pontas, bordas e calcanhar. Fundo preto, dói muito, pior deitado, sem pulso."
  - "**Da veia:** acima do tornozelo, por dentro. Rasa, dói menos, pele castanha em volta, com pulso."
  - "**Do nervo:** no apoio da sola, com calo em volta. Não dói."
  - "**Da pressão alta antiga:** por fora da perna, perto do tornozelo. Dói muito."
  - "**Acima do meio da perna:** raramente é da veia."
imagem: insuficiencia-arterial-cronica-2
blocos:
  - "ilustracao:insuficiencia-arterial-cronica-2"
  - "tabela:Úlcera arterial × úlcera venosa"
  - "conceito:Duas úlceras que não são nem uma nem outra"
:::

::: gaveta
titulo: Gangrena seca e úmida
resumo: Procure a fronteira
pontos:
  - "**Seca:** dura, preta, murcha, com limite nítido."
  - "**Úmida:** inchada, com secreção e mau cheiro, sem limite. Emergência."
imagem: fig-29-5
blocos:
  - "sinal:Gangrena seca e gangrena úmida"
  - "ilustracao:fig-29-5"
:::

::: gaveta
titulo: Cores sem artéria entupida
resumo: Raynaud, acrocianose e livedo
pontos:
  - "**Raynaud:** em crises, com frio ou emoção. Branco, azul e vermelho."
  - "**Acrocianose:** roxo constante, até o punho ou o tornozelo. Benigna."
  - "**Livedo:** rede arroxeada com centros pálidos. Se não some no calor, procure uma doença."
imagem: fig-29-4
blocos:
  - "conceito:Mudanças de cor que não são isquemia: Raynaud, acrocianose e livedo"
  - "sinal:Fenômeno de Raynaud"
  - "ilustracao:fig-29-4"
  - "sinal:Acrocianose"
  - "sinal:Livedo reticular"
  - "ilustracao:fig-29-6"
:::

::: gaveta
titulo: O pé do diabético
resumo: Vaso, nervo e osso no mesmo exame
pontos:
  - Sinta os pulsos, teste a sensibilidade e olhe a forma do pé.
  - Abra os dedos. Micose entre eles é porta de entrada.
  - "**Ferida sem dor** é falta de sensibilidade, e não sinal de bom estado."
blocos:
  - "conceito:O pé em risco"
:::

::: gaveta
titulo: Índice tornozelo-braço
resumo: Pressão do tornozelo dividida pela do braço
pontos:
  - "**Abaixo de 0,9:** doença."
  - "**De 0,5 a 0,8:** costuma doer ao andar."
  - "**Abaixo de 0,5:** perna ameaçada."
  - "**Acima de 1,2 a 1,3:** artéria dura. Não tranquiliza."
imagem: insuficiencia-arterial-cronica-3
blocos:
  - "pense:1"
  - "entendimento:O número que fecha o raciocínio, e por que ele não é o exame"
  - "ilustracao:insuficiencia-arterial-cronica-3"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos na perna sem sangue
passos:
  - Afastar a doença porque há pulso no pé.
  - Confiar em pele fina e falta de pelos.
  - Anotar “pés frios” sem comparar os lados.
  - Achar que toda ferida é de artéria ou de veia.
  - Medir o enchimento das veias em quem tem varizes.
  - Relaxar com um índice alto.
blocos:
  - "conceito:Seis erros na avaliação do membro isquêmico"
  - "relampago:1"
:::

::: gaveta
titulo: O que pesa e o que engana
resumo: Os achados, com números
nivel: completo
pontos:
  - "**Pesam muito:** os dois pulsos do pé ausentes, ferida no pé, femoral ausente, um pé mais frio que o outro e sopro."
  - "**Quase não pesam:** pele fina, perna sem pelos e demora da cor no dedo apertado."
  - "**Um pulso do pé presente** diminui a chance de doença, mas não a afasta."
blocos:
  - "tabela:Achados físicos na doença vascular periférica"
  - "conceito:Lendo a tabela: os cinco que rendem e os quatro que não"
:::

::: gaveta
titulo: Em que trecho está o aperto?
resumo: A dor e os pulsos dão o endereço
nivel: completo
pontos:
  - "**Aorta e ilíacas:** dói a nádega, a coxa e a panturrilha. Femoral ausente. Pode haver impotência."
  - "**Coxa:** dói a panturrilha. Femoral presente, poplíteo ausente."
  - "**Abaixo do joelho:** quase sempre diabetes ou tromboangiite. Costuma não doer ao andar."
  - "**Mais de um trecho:** dor de repouso e perna ameaçada."
blocos:
  - "conceito:Localizar a doença: os três segmentos"
:::

::: gaveta
titulo: Teste de Buerger
resumo: Pálida em cima, vermelha embaixo
nivel: completo
pontos:
  - Positivo aponta doença mais extensa, com mais dor de repouso e mais gangrena.
  - Há versões com 1 e com 2 minutos. Anote a que você usou.
blocos:
  - "conceito:O teste de Buerger e o que ele mede além do diagnóstico"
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
