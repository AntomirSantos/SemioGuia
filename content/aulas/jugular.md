---
topico: aparelho-cardiovascular/exame-cardiaco/pulso-venoso-jugular-e-turgencia
revisao: pendente
minutos: 8
caso:
  titulo: '"É o coração, doutor?"'
  texto: >-
    Homem de 66 anos, com as pernas inchadas há três semanas e falta de ar para subir a escada.
    A resposta pode não estar nas pernas.
  figura: pescoco-perfil
---

::: pergunta
titulo: Pernas inchadas. O que diz se é o coração?
opcoes:
  - texto: Apertar as pernas e ver o cacifo
    retorno: O cacifo confirma o edema. Ele não diz se a causa é o coração, o rim ou o fígado.
  - texto: Olhar o pescoço
    certa: true
    retorno: O pescoço mostra a pressão do coração direito.
  - texto: Só o ecocardiograma
    retorno: Ele pode vir depois. O pescoço responde agora se a pressão venosa está alta.
explica: >-
  A jugular interna direita desce quase reta até o átrio direito. A altura do sangue dentro dela
  mostra a **pressão venosa**. O pescoço é um manômetro.
:::

::: toque
titulo: Ache o topo da coluna
texto: O sangue enche a veia até um ponto e para. Toque onde a parte cheia, em azul, termina.
figura: pescoco-perfil
alvo: { x: 0.47, y: 0.552, raio: 0.065 }
zonas:
  - { x0: 0.54, y0: 0.55, x1: 0.8, y1: 0.95, texto: "Aqui é o começo da veia, perto do átrio direito. Siga o azul para cima, até onde ele acaba." }
  - { x0: 0.28, y0: 0.4, x1: 0.41, y1: 0.56, texto: "Aqui a veia já está vazia. O topo fica mais embaixo, onde o azul cheio termina." }
perto: Siga a veia azul, do tórax para o pescoço, até onde ela deixa de estar cheia.
explica: É daqui que se mede. Acima do topo, a veia está vazia e achatada.
depois:
  - { forma: coluna, nivel: 2, rotulo: Coluna de sangue }
  - { forma: ponto, x: 0.477, y: 0.552, cor: ok, rotulo: Topo da coluna }
:::

::: compara
titulo: Quanto é normal?
texto: "Meça na **vertical**, do ângulo esternal até o topo da coluna. É a linha vermelha."
estados:
  - nome: Normal
    figura: pescoco-perfil
    marcas: [{ forma: coluna, nivel: 2, rotulo: Coluna de sangue }]
    texto: "O topo fica **1 a 2 cm** acima do ângulo esternal."
  - nome: Pressão alta
    figura: pescoco-perfil
    marcas: [{ forma: coluna, nivel: 5, rotulo: Coluna de sangue }]
    texto: "**Mais de 3 cm** acima do ângulo esternal. A pressão no coração direito está represada."
:::

::: pergunta
titulo: A 45 graus, você não vê coluna nenhuma
texto: Você treina antes em um colega saudável, com a cabeceira a 45 graus, como decorou. O que fazer?
opcoes:
  - texto: 'Anoto "jugulares não avaliáveis"'
    retorno: Falta um passo. Com pressão normal, o topo pode estar escondido, abaixo da clavícula.
  - texto: Peço que ele faça força com a barriga
    retorno: A força enche as veias de qualquer pessoa, e a medida deixa de valer.
  - texto: Abaixo a cabeceira até o topo aparecer
    certa: true
    retorno: O ângulo certo é o que mostra o topo.
explica: >-
  Quarenta e cinco graus não é regra. Com pressão normal, o topo só aparece com o paciente **quase deitado**.
  Com pressão alta, só aparece com ele **mais sentado**.
:::

::: pergunta
titulo: Qual lado do pescoço você usa?
opcoes:
  - texto: O direito
    certa: true
    retorno: O caminho é reto até o átrio.
  - texto: O esquerdo, que fica mais perto do coração
    retorno: Parece mais perto, mas o caminho é torto. A veia cruza o mediastino, e a aorta pode apertá-la.
  - texto: Tanto faz
    retorno: A jugular esquerda pode ficar cheia com pressão normal. Por isso a direita é a que vale.
explica: Vire a cabeça dele um pouco para a esquerda e ilumine de lado, para a sombra mostrar a ondulação.
depois:
  figura: pescoco-frente
  marcas:
    - { forma: letra, x: 0.378, y: 0.2, texto: "1", cor: azul, rotulo: Jugular interna direita }
    - { forma: letra, x: 0.43, y: 0.804, texto: "2", cor: azul, rotulo: Átrio direito }
:::

::: pergunta
titulo: Isso que pulsa é veia ou carótida?
texto: Você comprime de leve a base do pescoço, logo acima da clavícula. A pulsação desaparece.
opcoes:
  - texto: Carótida
    retorno: A carótida não se apaga com pressão leve. Ela continua batendo, e o dedo sente.
  - texto: Veia
    certa: true
    retorno: Pressão leve apaga a veia.
  - texto: Ainda não dá para saber
    retorno: "Este teste decide: a pressão leve apaga a veia e não apaga a carótida."
explica: |
  **Veia:** ondulante, mais visível que palpável, muda com a posição e com a respiração.

  **Carótida:** uma batida só, palpável, que não muda com nada disso.
:::

::: simula
titulo: Palma na barriga, olho no pescoço
texto: "É o **teste abdominojugular**: a mão comprime o abdome por 10 segundos, e você olha a coluna."
figura: pescoco-perfil
segundos: 14
botao: Comprimir o abdome
fases:
  - [0, "Palma firme no abdome. Olhe a coluna."]
  - [5, "Ainda comprimindo. Ela ficou ou voltou?"]
  - [10, "Soltou o abdome."]
estados:
  - nome: Negativo
    niveis: [[0, 1.5], [1.6, 3.2], [3.4, 1.7], [4.4, 1.5], [14, 1.5]]
    texto: Subiu por um ou dois batimentos e voltou. É a resposta normal.
  - nome: Positivo
    niveis: [[0, 0.9], [2, 5.3], [10, 5.3], [11.4, 1.1], [14, 0.9]]
    texto: "Subiu **mais de 4 cm** e **ficou** enquanto a mão apertava. Caiu quando ela soltou."
:::

::: pergunta
titulo: No nosso paciente, subiu e ficou
texto: >-
  Em repouso, a coluna dele já está 5 cm acima do ângulo esternal. Com a mão no abdome,
  ela sobe mais de 4 cm e só cai quando você solta. O que isso indica?
figura: abdominojugular
opcoes:
  - texto: O fígado está aumentado
    retorno: O nome antigo, refluxo hepatojugular, engana. Comprimir qualquer parte do abdome serve.
  - texto: A valva tricúspide está doente
    retorno: Já se pensou assim. Depois se viu que o teste é positivo também com a tricúspide normal.
  - texto: As pressões de enchimento estão altas
    certa: true
    retorno: O coração não acomoda o sangue que chega.
explica: >-
  A mão empurra sangue do abdome para o coração. Se há folga, ele acomoda. Se já está cheio, a coluna sobe e fica.
  Com falta de ar, isso aponta para **insuficiência cardíaca**.
:::

::: simula
titulo: E quando ele inspira?
texto: Repare para que lado a coluna vai na inspiração.
figura: pescoco-perfil
segundos: 9
botao: Ver a respiração
fases:
  - [0, "Expira"]
  - [1.5, "Inspira: olhe agora"]
  - [5, "Expira"]
estados:
  - nome: Normal
    niveis: [[0, 2], [1.5, 2], [4, 0.6], [5, 0.6], [7, 2], [9, 2]]
    texto: "A coluna **desce**: a pressão no tórax cai e o sangue entra. Por isso, meça na **expiração**."
  - nome: Sinal de Kussmaul
    niveis: [[0, 3.3], [1.5, 3.3], [4, 5.3], [5, 5.3], [7, 3.3], [9, 3.3]]
    texto: |
      A coluna **sobe**: o ventrículo direito não acomoda o volume a mais.

      Pense em pericardite constritiva, infarto do ventrículo direito e insuficiência cardíaca grave.
:::

::: compara
titulo: Agora, sim, as pernas
texto: Compressão firme e sustentada, contra o osso.
estados:
  - nome: Aperte
    figura: cacifo-aperta
    texto: Polegar contra a tíbia. Em quem está acamado, procure no sacro.
  - nome: Solte
    figura: cacifo-solta
    texto: "O buraco que fica é o **cacifo**, ou sinal de Godet. Gradue de + a ++++. Luz de lado mostra a sombra."
:::

::: pergunta
titulo: Outro paciente, as mesmas pernas
texto: Edema nas duas pernas e barriga crescida por ascite. A 45 graus, as jugulares estão vazias. O que você conclui?
opcoes:
  - texto: É o coração, porque há edema
    retorno: O edema sozinho não escolhe a causa. Se fosse o coração direito, a pressão estaria represada no pescoço.
  - texto: Provavelmente não é o coração
    certa: true
    retorno: Jugular vazia fala contra causa cardíaca.
  - texto: É tamponamento
    retorno: No tamponamento, a jugular está cheia em quase todos os casos. Vazia, ela fala contra.
explica: >-
  Edema e ascite com pressão venosa normal apontam para o **fígado**.
  No edema do **rim**, o inchaço prefere o rosto e é pior de manhã.
:::

::: fim
titulo: A resposta estava no pescoço
desfecho: >-
  Coluna alta, teste abdominojugular positivo e edema mole nas pernas: o conjunto aponta para **insuficiência cardíaca**.
  Leve à equipe hoje, com a medida da coluna anotada. Ela serve para acompanhar o tratamento.
linhas:
  - "**Lado direito, topo visível.** Quem escolhe o ângulo da cama é a coluna, não o número 45."
  - "**Mais de 3 cm acima do ângulo esternal** é pressão venosa alta."
  - "**Jugular vazia** é argumento forte contra coração, tamponamento e constrição."
:::

::: resumo
linhas:
  - "**Lado direito, com o topo da coluna visível.** Meça na vertical, a partir do ângulo esternal."
  - "**Normal: 1 a 2 cm. Alta: mais de 3 cm.** Leia na expiração."
  - "**Edema com jugular cheia:** coração ou pulmão. **Com jugular vazia:** procure outra causa."
imagem: pulso-venoso-jugular-e-turgencia-1
:::

::: gaveta
titulo: Como examinar
resumo: Da cabeceira à respiração, em sete passos
passos:
  - "Ajuste a cabeceira até ver o topo da coluna: quase deitado se a pressão é normal, perto de 45 graus se é alta."
  - Lado direito, cabeça um pouco para a esquerda, luz de lado.
  - "Confirme que é veia: a pressão leve na base do pescoço apaga."
  - Meça na vertical, do ângulo esternal ao topo da coluna.
  - Leia na expiração.
  - Comprima o abdome por 10 segundos e olhe o pescoço.
  - Peça respiração tranquila. A coluna não deve subir na inspiração.
blocos:
  - "manobra:Exame do pulso venoso e da turgência jugular"
  - "checklist:Pescoço e sinais de congestão em 10 passos"
  - "entendimento:Por que 45° não é uma regra"
:::

::: gaveta
titulo: Veia ou carótida?
resumo: Cinco diferenças que decidem na hora
pontos:
  - "**Veia:** ondulante, mais visível que palpável, com movimento marcante para dentro."
  - "**Muda** com a posição e com a respiração."
  - "**Apaga** com pressão leve na base do pescoço."
  - "**Carótida:** uma batida só, palpável, para fora, que não muda com nada disso."
blocos:
  - "conceito:Veia ou carótida"
  - "pense:1"
:::

::: gaveta
titulo: Turgência jugular
resumo: Mais de 3 cm acima do ângulo esternal
pontos:
  - "**O que é:** veia cheia com o dorso a cerca de 45 graus, ou com o paciente sentado."
  - "**Coração direito,** por doença própria, do coração esquerdo ou do pulmão."
  - "**Pericárdio:** tamponamento e pericardite constritiva."
  - "**Veia cava superior** obstruída."
  - "**Edema ou ascite com jugular normal:** pense em fígado."
blocos:
  - "sinal:Turgência jugular"
  - "conceito:Turgência jugular"
  - "ilustracao:pulso-venoso-jugular-e-turgencia-1"
:::

::: gaveta
titulo: Teste abdominojugular
resumo: Dez segundos de palma no abdome
pontos:
  - "**Normal:** sobe por um ou dois batimentos e volta."
  - "**Positivo:** sobe mais de 4 cm e fica durante os 10 segundos."
  - "**Significa:** pressões de enchimento altas. Com falta de ar, aponta para o coração."
  - "**Na prática:** solte o abdome e veja se a coluna cai mais de 4 cm."
imagem: fig-19-2
blocos:
  - "sinal:Refluxo hepatojugular (teste abdominojugular)"
  - "ilustracao:fig-19-2"
:::

::: gaveta
titulo: Sinal de Kussmaul
resumo: A coluna sobe quando devia descer
pontos:
  - "**Normal:** a coluna desce na inspiração."
  - "**Kussmaul:** a coluna sobe na inspiração."
  - "**Pense em:** pericardite constritiva, infarto do ventrículo direito, insuficiência cardíaca grave e embolia pulmonar."
  - "**Jugular normal** é argumento forte contra tamponamento e constrição."
blocos:
  - "sinal:Sinal de Kussmaul"
  - "perola:1"
:::

::: gaveta
titulo: Edema e cacifo
resumo: Onde, a que horas e com que consistência
pontos:
  - "**Como fazer:** polegar firme contra a tíbia ou o sacro. O buraco que fica é o cacifo, de + a ++++."
  - "**Cardíaco:** pernas, pior à tarde, mole. Vem com jugular cheia."
  - "**Renal:** rosto, pior de manhã."
  - "**Hepático:** pernas com ascite, e pressão venosa normal."
  - "**Localizado:** pense em veia, linfático ou inflamação."
  - "**Acamado:** procure na região pré-sacra."
imagem: fig-19-4
blocos:
  - "sinal:Edema com cacifo (sinal de Godet)"
  - "ilustracao:fig-19-4"
  - "tabela:Edema cardíaco × outras causas de edema generalizado (intensidade na escala de cruzes)"
  - "entendimento:Por que o edema cardíaco é vespertino"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis jeitos de errar o pescoço
passos:
  - Examinar o lado esquerdo.
  - Fixar 45 graus e não procurar o topo da coluna.
  - "Ler na inspiração: a coluna desce, e a medida sai baixa."
  - Confundir com a carótida.
  - Descartar tamponamento ou constrição sem olhar o pescoço.
  - Tratar o enchimento capilar como veredito.
blocos:
  - "conceito:Seis erros que falseiam o pescoço"
  - "relampago:1"
:::

::: gaveta
titulo: Por que o pescoço mostra a pressão
resumo: Do átrio ao ângulo esternal
nivel: completo
pontos:
  - A jugular interna direita desce quase reta até o átrio direito.
  - "**Pressão em cmH₂O:** altura acima do ângulo esternal, mais 5."
  - "**2 cm** acima dão cerca de 7 cmH₂O. **Mais de 3 cm** passam de 8."
  - A estimativa fica a até 4 cmH₂O do cateter em cerca de 85% das vezes.
  - "**O erro mais comum** é medir para menos."
imagem: fig-19-3
blocos:
  - "conceito:Uma janela para o coração direito"
  - "conceito:Estimar a pressão pelo método de Lewis"
  - "ilustracao:fig-19-3"
:::

::: gaveta
titulo: As ondas do pulso venoso
resumo: Dois afundamentos por batimento
nivel: completo
pontos:
  - "**O olho vê dois afundamentos:** o x′, maior, na sístole, e o y, menor, na diástole."
  - "**Onda a gigante:** átrio contra obstrução. Estenose tricúspide, hipertensão pulmonar grave."
  - "**Onda a ausente:** fibrilação atrial."
  - "**Onda grande na sístole:** insuficiência tricúspide."
  - "**y profundo:** pericardite constritiva. **y ausente com pressão alta:** tamponamento."
blocos:
  - "tabela:Componentes do flebograma"
  - "conceito:O que o olho realmente vê"
  - "tabela:Alterações do pulso venoso"
:::

::: gaveta
titulo: Descrever um edema
resumo: Seis atributos
nivel: completo
passos:
  - "Intensidade, de + a ++++."
  - "Consistência: mole ou duro."
  - "Elasticidade: a pele volta na hora ou não."
  - Temperatura da pele.
  - Dor à compressão.
  - "Aspecto da pele: palidez, cianose, vermelhidão e brilho."
blocos:
  - "conceito:Como descrever um edema"
:::

::: gaveta
titulo: Perfusão e tópicos vizinhos
resumo: Uma impressão, não um número
nivel: completo
pontos:
  - Temperatura, cor e retorno da cor formam uma impressão de perfusão.
  - Compare os dois lados. Assimetria vale mais que um valor isolado.
blocos:
  - "conceito:Perfusão como moldura, não como número"
  - "conceito:Onde este tópico encontra os outros"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as três frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
