---
topico: cabeca-e-pescoco/exame-de-cabeca-e-pescoco/olhos
revisao: pendente
minutos: 10
caso:
  titulo: O olho dele está caído
  texto: >-
    Seu Valter, 58 anos, fuma há quarenta. Ele veio por causa de uma dor no ombro. Antes de você começar, a
    esposa avisa: “o olho esquerdo dele está caído”.
  figura: olhos-horner
---

::: toque
titulo: Há dois achados neste olho
texto: >-
  Um é a pálpebra, e a esposa já viu. O outro está logo abaixo dela, e aponta a causa. Toque nele.
figura: olhos-horner
alvo: { x: 0.774, y: 0.606, raio: 0.075 }
zonas:
  - { x0: 0.08, y0: 0.4, x1: 0.38, y1: 0.85, texto: "Este é o olho direito dele, e serve de régua. Procure o que mudou no outro." }
  - { x0: 0.62, y0: 0.06, x1: 0.97, y1: 0.48, texto: "A pálpebra a esposa já achou. Olhe dentro da fenda." }
perto: Compare um olho com o outro. O que mais mudou?
explica: >-
  A **pupila** esquerda está menor. Leia sempre as duas coisas juntas: a pálpebra avisa que há um problema, e
  a pupila diz onde ele está.
depois:
  - { forma: linha, x1: 0.226, y1: 0.97, x2: 0.226, y2: 0.74, cor: ok, rotulo: Pupila normal }
  - { forma: linha, x1: 0.774, y1: 0.97, x2: 0.774, y2: 0.72, cor: alerta, rotulo: Pupila pequena }
:::

::: compara
titulo: Três jeitos de a pálpebra cair
texto: Quem falhou foi um nervo, ou o próprio músculo?
estados:
  - nome: Simpático
    texto: >-
      Este nervo **abre a pupila** e dá uma ajuda pequena à pálpebra. Sem ele, ela cai **pouco**, e a pupila
      fica **pequena**.
    figura: olhos-horner
  - nome: Terceiro nervo
    texto: >-
      Este **fecha a pupila** e levanta quase toda a pálpebra. Sem ele, ela cai **muito**, e a pupila costuma
      ficar **grande**.
    figura: olhos-terceiro
    filme: { quadros: [olhos-terceiro-erguida], ms: 1500 }
  - nome: Miastenia
    texto: >-
      Aqui os nervos estão bons, e o **músculo cansa**. Caem os dois lados, mais no fim do dia. As pupilas
      ficam **iguais**.
    figura: olhos-duas-caidas
:::

::: pergunta
titulo: Qual pupila está doente?
texto: Você apaga e acende a luz da sala. Olhe as duas pupilas ao mesmo tempo.
figura: olhos-horner-luz
filme: { quadros: [olhos-horner-escuro], ms: 1500 }
opcoes:
  - texto: A maior, porque abriu demais no escuro
    retorno: Abrir no escuro é o trabalho dela. Esta fez o que toda pupila faz.
  - texto: A menor, porque quase não abriu no escuro
    certa: true
    retorno: No escuro, ela ficou para trás.
  - texto: Nenhuma, porque as duas fecharam na luz
    retorno: As duas fecham, sim. Mas no escuro só uma abriu, e a outra é a do olho caído.
explica: >-
  Falta quem **abre** a pupila: o simpático. Pálpebra um pouco caída e pupila pequena, do mesmo lado, formam
  a **síndrome de Horner**. Às vezes, aquela metade do rosto também para de suar.
:::

::: pergunta
titulo: Agora é outra pessoa
texto: Moça de 24 anos. É o mesmo teste. Qual pupila está doente nela?
figura: olhos-midriase-escuro
filme: { quadros: [olhos-midriase-luz], ms: 1500 }
opcoes:
  - texto: A maior, que não fechou na luz
    certa: true
    retorno: Desta vez, quem ficou para trás foi a grande.
  - texto: A menor, que encolheu na luz
    retorno: Encolher na luz é o certo. A pequena respondeu, e a grande ficou parada.
  - texto: As duas, porque estão diferentes
    retorno: Diferentes, sim. Mas a luz mostra que só uma delas não obedece.
explica: |
  Falta quem **fecha** a pupila: o terceiro nervo. Um colírio que dilata faz o mesmo. Com pálpebra caída ou
  dor de cabeça, pense em aneurisma: **imagem dos vasos agora**.

  A regra serve para as duas: **a doente é a que não acompanha a luz**.
:::

::: toque
titulo: Onde está a causa, no Seu Valter?
texto: >-
  O simpático desce até o tórax, faz uma curva sobre um órgão e só então sobe para o olho, **do mesmo
  lado**. Toque nesse órgão.
figura: torax-visceras
alvo: { x0: 0.52, y0: 0.04, x1: 0.73, y1: 0.25 }
zonas:
  - { x0: 0.27, y0: 0.04, x1: 0.48, y1: 0.25, texto: "Este é o alto do pulmão direito dele. O olho caído é o esquerdo, e o nervo não troca de lado." }
  - { x0: 0.41, y0: 0.27, x1: 0.69, y1: 0.54, texto: "O coração fica abaixo do caminho. Procure mais alto." }
  - { x0: 0.18, y0: 0.56, x1: 0.82, y1: 0.95, texto: "Aí já é o abdome. A curva é no alto do tórax." }
perto: Procure bem no alto, atrás da clavícula, do lado do olho caído.
explica: |
  É o **ápice do pulmão**. Um tumor ali dói no ombro e aperta o simpático. Apalpe acima da clavícula e peça
  a **imagem do tórax**.

  E se o Horner surge **com dor no pescoço ou na cabeça**? A parede da carótida pode ter se aberto: imagem
  dos vasos, na hora.
depois:
  - { forma: letra, x: 0.61, y: 0.115, texto: A, cor: alerta, rotulo: Ápice do pulmão esquerdo }
:::

::: pergunta
titulo: Uma luz, duas pupilas
texto: Sala escura. Você ilumina **só o olho direito**. O que faz a pupila do esquerdo?
figura: olhos-escuro
opcoes:
  - texto: Continua aberta, porque ali não chegou luz
    retorno: A luz não chegou, mas a ordem chegou. O cérebro manda fechar as duas.
  - texto: Fecha um pouco, menos que a outra
    retorno: O cérebro soma a luz dos dois olhos e manda uma ordem só, igual para os dois lados.
  - texto: Fecha junto, na mesma medida
    certa: true
    retorno: As duas recebem a mesma ordem.
depois:
  figura: olhos-lanterna
explica: >-
  É o **reflexo consensual**. Dele sai uma regra: olho que não enxerga **não deixa as pupilas diferentes**.
  Pupilas desiguais são defeito **na saída**, no nervo ou na própria íris.
:::

::: pergunta
titulo: A luz no olho bom
texto: >-
  Mulher com o olho esquerdo vermelho. Você ilumina **o direito**, que está bom, e quem dói é o vermelho. Por
  quê?
figura: olhos-lanterna-vermelho
opcoes:
  - texto: A luz atravessou e chegou ao olho doente
    retorno: A luz ficou de um lado só. O que atravessou foi a ordem de fechar a pupila.
  - texto: A pupila do olho doente fechou junto
    certa: true
    retorno: A íris inflamada se mexeu, e doeu.
  - texto: O olho bom também está inflamado
    retorno: Ele está branco e não dói. Quem doeu foi o vizinho, que recebeu a mesma ordem.
explica: >-
  No olho vermelho, **nenhum teste pesa tanto** a favor de doença grave. Se doer, oftalmologista **hoje**. Se
  não doer, não libere só por isso: muitos casos graves não têm essa dor.
:::

::: pergunta
titulo: Onde o vermelho é mais forte?
texto: Dois olhos vermelhos. Qual deles precisa do oftalmologista hoje?
opcoes:
  - texto: O vermelho forte nos cantos, longe da íris
    figura: olho-vermelho-longe
    retorno: Vermelho espalhado, mais forte longe da íris, é da **conjuntiva**. É a conjuntivite.
  - texto: O vermelho em anel, colado na íris
    figura: olho-vermelho-anel
    certa: true
    retorno: O problema é mais fundo que a conjuntiva.
explica: >-
  O anel é a **congestão ciliar**. Ele aparece na córnea inflamada, na íris inflamada e no glaucoma agudo. E
  cuidado: **enxergar bem não libera**. Até metade das pessoas com a íris inflamada ainda lê bem.
:::

::: ordena
titulo: Um cisco que você não acha
texto: Falta olhar o **avesso da pálpebra de cima**. Ponha os gestos em ordem.
figura: eversao-3
itens:
  - { texto: Peça que a pessoa olhe para baixo }
  - { texto: Segure os cílios, cedo: "Se ela olha para a frente, pisca e a pálpebra foge. O olhar vem antes." }
  - { texto: Puxe a pálpebra para fora e para baixo, cedo: "Puxar por onde? Primeiro, os cílios na mão." }
  - { texto: Apoie a haste 1 cm acima da borda e dobre, cedo: "Sem puxar a pálpebra antes, ela não dobra." }
  - { texto: Peça que ela olhe para cima, cedo: "Olhar para cima desfaz a dobra. Isso fica para o fim." }
explica: >-
  Apoie a haste na pálpebra, **nunca no olho**. E só faça isso quando há suspeita de cisco.
:::

::: toque
titulo: O que sobra neste olho?
texto: >-
  Moça de 28 anos, agitada, com as mãos tremendo. Ela olha para a frente. A pálpebra normal **cobre a beira
  de cima da íris**. Toque no que está diferente.
figura: olho-retracao
alvo: { x0: 0.3, y0: 0.3, x1: 0.62, y1: 0.45 }
zonas:
  - { x0: 0.34, y0: 0.47, x1: 0.59, y1: 0.75, texto: "A íris e a pupila estão normais. Suba até a borda da pálpebra." }
  - { x0: 0.62, y0: 0.47, x1: 0.8, y1: 0.75, texto: "O branco do lado é normal. Procure branco onde a pálpebra devia estar." }
  - { x0: 0.12, y0: 0.47, x1: 0.33, y1: 0.75, texto: "O branco do lado é normal. Procure branco onde a pálpebra devia estar." }
perto: Olhe a beira de cima da íris. A pálpebra devia passar por cima dela.
explica: >-
  Há uma **faixa branca** entre a íris e a pálpebra, que subiu demais. É o sinal de **Dalrymple**. No exame do
  **hipertireoidismo**, nenhum outro achado pesa tanto.
depois:
  - { forma: linha, x1: 0.46, y1: 0.04, x2: 0.46, y2: 0.34, cor: alerta, rotulo: Faixa branca acima da íris }
:::

::: pergunta
titulo: Agora ela olha para baixo
texto: Ela segue o seu dedo. O que está fora do normal?
figura: olho-retracao
filme: { quadros: [olho-graefe], ms: 1300 }
opcoes:
  - texto: O olho não consegue descer
    retorno: Ele desceu bem. Compare onde a íris estava e onde ela parou.
  - texto: A pupila muda de tamanho
    retorno: A pupila é a mesma nos dois momentos. Olhe o que aparece acima da íris.
  - texto: A pálpebra fica para trás
    certa: true
    retorno: O olho desce, ela demora, e a faixa branca cresce.
explica: >-
  É o sinal de **von Graefe**, que também aponta a tireoide. Os dois só funcionam em um sentido. **Quando
  aparecem, decidem. Quando faltam, não liberam ninguém.**
:::

::: pergunta
titulo: Inchou de um lado só
texto: >-
  Menino de 9 anos, da zona rural. Uma pálpebra amanheceu inchada e avermelhada. Não dói. Você apalpa na
  frente da orelha desse lado e acha um caroço.
figura: palpebra-inchada
opcoes:
  - texto: Os rins estão segurando líquido
    retorno: Líquido retido incha **as duas** pálpebras, e a pele não fica vermelha.
  - texto: Chagas, que entrou pelo olho
    certa: true
    retorno: É o **sinal de Romaña**.
  - texto: Alergia a alguma coisa que ele comeu
    retorno: A alergia costuma pegar os dois lados, e não cria caroço na frente da orelha.
explica: >-
  Na **doença de Chagas aguda**, o parasita pode entrar pela conjuntiva. Pergunte se há **barbeiro** na casa e
  procure o parasita no sangue. Se houver dor e febre, pense em infecção da pele em volta do olho.
:::

::: pergunta
titulo: E quando não é nada?
texto: >-
  Homem de 30 anos, sem queixa nenhuma. Uma pupila é **um pouco** maior. As duas obedecem à luz, e as
  pálpebras estão no lugar.
figura: olhos-pouco-diferentes
opcoes:
  - texto: Anoto no prontuário e explico a ele
    certa: true
    retorno: É comum em gente saudável.
  - texto: Peço uma tomografia, para garantir
    retorno: Ele está bem, e as duas pupilas obedecem. O exame não teria o que procurar.
  - texto: Não comento, para ele não se assustar
    retorno: Um dia, outro examinador vai ver a mesma pupila. Sem registro, ela parece nova.
explica: >-
  Até **4 em cada 10** pessoas saudáveis têm uma diferença pequena. O alarme é outro: pupilas diferentes com
  **sonolência, batida na cabeça ou dor súbita**. Aí, é emergência.
:::

::: fim
titulo: Uma lanterna e uma sala escura
desfecho: >-
  A imagem mostrou um tumor no alto do pulmão esquerdo do Seu Valter. A dor no ombro vinha do mesmo lugar. Ele
  já está com a equipe que trata, e foi a pálpebra que mostrou o caminho.
linhas:
  - "**Pálpebra caída?** Olhe a pupila antes de dar um nome."
  - "**Pupilas diferentes?** A doente é a que não acompanha a luz."
  - "**Vermelho em anel**, ou dor com a luz no olho bom: oftalmologista hoje."
:::

::: resumo
linhas:
  - "**Pálpebra caída:** pupila pequena, simpático. Pupila grande, terceiro nervo. Iguais, e pior à noite: miastenia."
  - "**Apague e acenda a luz:** a pupila doente é a que fica para trás."
  - "**Branco acima da íris:** pense na tireoide."
imagem: olhos-1
:::

::: gaveta
titulo: Como examinar os olhos
resumo: Uma lanterna e uma sala que escurece
passos:
  - Compare as duas fendas, de frente e de perfil.
  - Veja onde a pálpebra de cima corta a íris.
  - Peça para fechar os olhos com força. Fecham por completo?
  - Puxe a pálpebra de baixo e olhe a conjuntiva.
  - Diga onde o vermelho é mais forte.
  - Escureça a sala e compare as pupilas.
  - Traga a lanterna de lado, um olho de cada vez. Olhe as duas pupilas.
  - Aproxime o dedo até 10 cm do nariz.
  - Peça para seguir o dedo para os lados, para cima e para baixo.
blocos:
  - "conceito:O que o clínico geral examina nos olhos"
  - "perola:1"
  - "manobra:Exame externo dos olhos e das pupilas"
  - "checklist:Exame externo dos olhos em 10 passos"
:::

::: gaveta
titulo: "Pálpebra: três perguntas"
resumo: Onde está, fecha, está inchada?
pontos:
  - "**Onde está:** a de cima cobre a beira da íris, e nunca a pupila."
  - "**Caída (ptose):** terceiro nervo, Horner ou miastenia."
  - "**Não fecha (lagoftalmia):** a córnea seca e pode ferir."
  - "**Inchada dos dois lados:** líquido retido, alergia ou mixedema. Pior de manhã."
  - "**Inchada de um lado, com inflamação:** blefarite, celulite ou Romaña."
blocos:
  - "conceito:A moldura do olho"
:::

::: gaveta
titulo: Sinal de Romaña
resumo: Um olho inchado que não dói
pontos:
  - Inchaço inflamado das pálpebras, **de um lado só**.
  - "É a porta de entrada da **doença de Chagas aguda**."
  - Ele some sozinho, e a pista vai embora com ele.
imagem: fig-13-5
blocos:
  - "sinal:Sinal de Romaña"
  - "ilustracao:fig-13-5"
:::

::: gaveta
titulo: Olho saltado ou olho fundo
resumo: Um lado ou os dois?
pontos:
  - "**Saltado dos dois lados:** pense na doença de Graves."
  - "**Saltado de um lado só:** tumor, hematoma ou trombose atrás do olho."
  - "**Fundo dos dois lados:** falta água no corpo."
  - Olhe de perfil. Diferença maior que 2 mm entre os olhos é suspeita.
imagem: fig-13-2
blocos:
  - "conceito:A fenda, e o globo por trás dela"
  - "sinal:Exoftalmia"
  - "ilustracao:fig-13-2"
:::

::: gaveta
titulo: Olho vermelho
resumo: Onde o vermelho é mais forte?
pontos:
  - "**Longe da íris, espalhado:** conjuntivite."
  - "**Em anel, colado na íris:** ceratite, irite ou glaucoma agudo. Oftalmologista hoje."
  - "**Mancha vermelha lisa, de borda nítida:** sangue sob a conjuntiva. Some em alguns dias."
  - "**Enxergar bem não libera.**"
imagem: fig-13-4
blocos:
  - "conceito:O que se vê na superfície do olho"
  - "ilustracao:fig-13-4"
:::

::: gaveta
titulo: Como virar a pálpebra
resumo: Só quando há suspeita de cisco
passos:
  - Peça que a pessoa olhe para baixo.
  - Segure os cílios. Puxe para fora e para baixo.
  - Apoie uma haste 1 cm acima da borda, e dobre. Nunca aperte o olho.
  - Para desfazer, peça que ela olhe para cima.
imagem: fig-13-6
blocos:
  - "ilustracao:fig-13-6"
:::

::: gaveta
titulo: "Pupilas: o que observar"
resumo: Forma, lugar, tamanho e reflexos
pontos:
  - "**Forma:** redonda. Torta, pense em cirurgia ou trauma."
  - "**Tamanho:** sem corte fixo. Ela diminui com a idade e com a luz. Compare os dois lados."
  - "**Direto:** a pupila iluminada fecha."
  - "**Consensual:** a outra fecha junto."
  - "**Para perto:** as duas fecham, e os olhos se juntam."
blocos:
  - "conceito:Forma, posição, tamanho e reflexos"
  - "ilustracao:olhos-1"
  - "pense:1"
  - "entendimento:Por que anisocoria é sempre um problema de saída"
:::

::: gaveta
titulo: Pupilas diferentes (anisocoria)
resumo: Claro ou escuro?
pontos:
  - "**As duas reagem, e piora no escuro:** a doente é a pequena. Horner ou variação normal."
  - "**A grande reage mal, e piora na luz:** a doente é a grande. Terceiro nervo, colírio, pupila tônica ou íris."
  - "**Variação normal:** em geral até 1 mm, e as duas reagem bem. Anote."
  - "**Com sonolência, trauma ou dor súbita:** emergência."
blocos:
  - "conceito:A pergunta que ordena a anisocoria: claro ou escuro"
  - "conceito:Anisocoria: quanta gente tem, e o que ela significa"
  - "perola:2"
  - "relampago:1"
:::

::: gaveta
titulo: Síndrome de Horner
resumo: Pálpebra, pupila e suor do mesmo lado
pontos:
  - Pálpebra um pouco caída, pupila pequena, metade do rosto sem suor.
  - O problema quase nunca está no olho. Procure no pescoço e no alto do pulmão.
  - "**Nova e com dor no pescoço ou na cabeça:** imagem dos vasos agora."
blocos:
  - "conceito:Síndrome de Claude Bernard-Horner"
:::

::: gaveta
titulo: Os olhos da tireoide
resumo: Branco acima da íris
pontos:
  - "**Olhando para a frente:** sinal de Dalrymple."
  - "**Olhando para baixo:** sinal de von Graefe."
  - Os dois aparecem em qualquer hipertireoidismo. Quando faltam, não liberam ninguém.
  - Só a doença de Graves incha o que está atrás do olho.
imagem: fig-13-1
blocos:
  - "conceito:Os dois sinais palpebrais do hipertireoidismo"
  - "sinal:Lid lag (sinal de von Graefe)"
  - "sinal:Sinal de Dalrymple (retração palpebral)"
  - "ilustracao:fig-13-1"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos com a lanterna na mão
passos:
  - Ver as pupilas com a sala clara.
  - Apontar a luz bem no meio do olho.
  - Tratar toda pupila desigual como doença.
  - Liberar o olho vermelho porque a pessoa enxerga bem.
  - Apertar o olho ao virar a pálpebra.
  - Chamar bolsa de gordura de inchaço.
blocos:
  - "conceito:Seis erros no exame dos olhos"
  - "perola:3"
:::

::: gaveta
titulo: O peso de cada achado no olho vermelho
resumo: Os números, e como ler cada um
nivel: completo
pontos:
  - "**Dor no olho vermelho com a luz no olho bom:** é o que mais pesa."
  - "**Dor ao olhar o dedo chegar perto do nariz:** vem logo atrás."
  - "**Não ter nenhum deles:** não afasta doença grave."
blocos:
  - "tabela:Olho vermelho: o que aumenta a probabilidade de doença grave"
  - "conceito:Lendo a tabela do olho vermelho"
:::

::: gaveta
titulo: Medir o olho saltado
resumo: Por que os números não batem
nivel: completo
pontos:
  - Mede-se da beira do osso, do lado de fora, até a frente da córnea.
  - Os valores normais mudam de uma fonte para outra.
  - Use a medida para **acompanhar** a pessoa, sempre com o mesmo aparelho.
blocos:
  - "conceito:Medir a exoftalmia, e por que o número não fecha"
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
