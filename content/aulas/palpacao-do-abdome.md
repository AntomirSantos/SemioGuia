---
topico: abdome/exame-do-abdome/palpacao-do-abdome
revisao: pendente
minutos: 8
caso:
  titulo: '"É dengue de novo"'
  texto: >-
    Davi, 29 anos, febre alta, calafrios e dor no corpo há seis dias. É a terceira vez que ele vem ao
    pronto-socorro. Nas duas primeiras, foi embora com o diagnóstico de dengue.
  figura: homem-de-oculos
---

::: conversa
titulo: Terceira visita. O que falta?
paciente: Davi
abre: "A febre some, eu acho que sarei, e ela volta."
turnos:
  - opcoes:
      - voce: "Deve ser a dengue ainda. Tem bebido água?"
        paciente: "Tenho. Já me disseram isso duas vezes."
        retorno: "Você herdou o diagnóstico das outras fichas. Terceira visita pede uma pergunta que ninguém fez."
      - voce: "Por onde você andou no último mês?"
        paciente: "Passei duas semanas pescando no Norte. Voltei há doze dias."
        retorno: "**Nenhuma ficha dizia isso.** Febre depois de viagem muda a lista inteira de suspeitas."
        certa: true
      - voce: "Vou repetir os exames, para comparar com os outros."
        paciente: "(Olha para o chão.) Está bem."
        retorno: "Comparar ajuda. Mas repetir o exame repete a resposta. Falta um dado que ninguém anotou."
  - opcoes:
      - voce: "A barriga dói inteira, não dói?"
        paciente: "Dói... acho que dói."
        retorno: "Você pôs a resposta na pergunta, e ele concordou. Assim, a mão não sabe por onde começar."
      - voce: "E a pescaria, rendeu bastante peixe?"
        paciente: "(Ri.) Rendeu!"
        retorno: "Bom para quebrar o gelo. Falta saber o que a sua mão precisa saber antes de tocar nele."
      - voce: "Onde a barriga incomoda?"
        paciente: "É um peso, aqui embaixo das costelas, do lado esquerdo."
        retorno: "**Pergunte antes de palpar.** Agora você já sabe por onde não começar."
        certa: true
explica: "Uma viagem e um peso à esquerda. Nenhum dos dois estava na ficha. Agora, a mão."
:::

::: toque
titulo: Por onde a mão começa?
texto: O peso é embaixo das costelas **esquerdas** dele. Toque no lugar da primeira mão.
figura: cintura
figuraDepois: mao-na-fossa
alvo: { x0: 0.06, y0: 0.66, x1: 0.42, y1: 0.96 }
zonas:
  - { x0: 0.56, y0: 0.04, x1: 0.94, y1: 0.55, texto: "É aí que incomoda. Começando por aí, a parede inteira se contrai, e o resto do exame vira músculo." }
  - { x0: 0.06, y0: 0.04, x1: 0.44, y1: 0.55, texto: "Longe da dor, muito bom. Mas, se o fígado for enorme, você já começa em cima dele. Desça mais." }
  - { x0: 0.58, y0: 0.66, x1: 0.94, y1: 0.96, texto: "Longe das costelas, mas do mesmo lado da dor. Dá para ir ainda mais longe." }
perto: Pense no ponto mais distante da dor.
explica: >-
  A parede da barriga é um **gato desconfiado**: quem vai direto ao que dói assusta o corpo todo. Mão
  quente, começo suave, **dor por último**.
:::

::: pergunta
titulo: A parede ficou dura. É medo ou é defesa?
texto: Davi está tenso, e a barriga endurece embaixo da sua mão. Como descobrir a diferença?
opcoes:
  - texto: Apertar com mais força, até ela ceder
    retorno: Mais força assusta mais, e a parede responde com mais contração. Vá pelo caminho contrário.
  - texto: Apertar outro lugar ao mesmo tempo
    certa: true
    retorno: Ele se distrai, e o medo cede.
  - texto: Mandar que ele relaxe a barriga
    retorno: Quase ninguém relaxa por ordem. Conversar e dobrar as pernas ajudam, mas falta um teste.
explica: >-
  É a **manobra de Galambos**. Contração de medo **cede** com a distração. A **defesa** não cede: é um
  reflexo do peritônio inflamado, e pede pressa. Em Davi, cedeu.
:::

::: pergunta
titulo: A dor é da parede ou é de dentro?
texto: >-
  Outra paciente, dor em um ponto há meses. Você aperta o ponto e **não tira a mão**. Ela levanta a
  cabeça e os ombros, e a dor **aumenta**.
opcoes:
  - texto: É da parede
    certa: true
    retorno: Você apertou o próprio músculo.
  - texto: É do intestino
    retorno: Se fosse de dentro, o músculo contraído viraria um escudo, e a dor diminuiria.
  - texto: É do peritônio
    retorno: O peritônio inflamado dói muito, mas fica atrás do músculo. Contraído, ele o protegeria da sua mão.
explica: >-
  É o **sinal de Carnett**. Piorou ao levantar a cabeça: a dor mora na parede. Melhorou: vem de dentro.
  Uma causa clássica na parede é o nervo doente do diabetes.
:::

::: examina
titulo: Agora, o fígado de Davi
texto: >-
  Suba da bacia até as costelas. Em cada ponto, a mão afunda quando ele solta o ar e **espera** quando
  ele inspira. Onde uma borda toca os dedos?
figura: cintura
gesto: sentir
minimo: 3
pontos:
  - { nome: "Bacia, à direita", x: 0.22, y: 0.86, forca: 0.08, resposta: "Parede macia. Nada desce com a respiração." }
  - { nome: "Um pouco acima", x: 0.22, y: 0.72, forca: 0.08, resposta: "Parede macia. Nada desce com a respiração." }
  - { nome: "Altura do umbigo", x: 0.22, y: 0.58, forca: 0.08, resposta: "Parede macia. Nada desce com a respiração." }
  - { nome: "Logo abaixo das costelas", x: 0.28, y: 0.43, forca: 0.75, certa: true, resposta: "Uma borda macia desce e toca os dedos." }
  - { nome: "Bacia, à esquerda", x: 0.76, y: 0.84, forca: 0.3, resposta: "Uma corda macia rola sob os dedos.", retorno: "Essa corda é o sigmoide, normal em gente magra. A borda que você procura desce com a respiração, do outro lado." }
botao: A borda está aqui
perto: Nada desceu até a mão aqui. Suba mais um pouco pelo lado direito.
explica: >-
  **Você não foi ao fígado: ele veio até você.** Quem começa colado nas costelas pode já estar em cima
  de um fígado enorme, sem perceber.
depois:
  - { forma: ponto, x: 0.28, y: 0.43, cor: ok, rotulo: "Borda do fígado, 2 cm abaixo das costelas" }
:::

::: pergunta
titulo: Então o fígado dele está grande?
texto: A borda é macia e passa 2 cm das costelas.
opcoes:
  - texto: "Sim: fígado normal não se palpa"
    retorno: Parece lógico, e muita gente escreve isso. Mas em pessoas magras a borda normal desce até os dedos.
  - texto: Ainda não dá para dizer
    certa: true
    retorno: Falta saber onde ele começa.
  - texto: "Não: fígado grande seria duro"
    retorno: Fígado grande pode ser bem macio, como na hepatite. Dureza e tamanho são duas perguntas diferentes.
explica: >-
  Sentir a borda **quase não muda** a probabilidade de fígado grande (RV 1,9). Junte com o limite de
  cima, que se acha percutindo.
:::

::: pergunta
titulo: Qual destes três preocupa mais?
texto: Três pessoas com doença do fígado há anos. Você quer saber quem já tem cirrose.
opcoes:
  - texto: Fígado macio, 5 cm abaixo das costelas
    retorno: É o que mais chama a atenção. Mas a mão mede mal o volume. O que ela mede bem é outra coisa.
  - texto: Fígado dolorido, com as pernas inchadas
    retorno: Dói porque cresceu depressa. Pense primeiro no coração, que não dá conta do sangue que volta.
  - texto: Fígado firme, 1 cm abaixo das costelas
    certa: true
    retorno: O que conta é a dureza.
explica: >-
  Em quem já tem doença do fígado, borda **firme** aumenta um pouco a probabilidade de cirrose
  (RV 3,3). O fígado do cirrótico costuma ser **pequeno e duro**. O normal é elástico, como a ponta do
  nariz.
:::

::: pergunta
titulo: Agora, o lado do peso
texto: Davi está de costas. Você procura o baço embaixo das costelas esquerdas, e nada. O que fazer?
opcoes:
  - texto: Virar Davi sobre o lado direito
    certa: true
    retorno: O baço cai na direção da mão.
  - texto: Anotar que o baço é normal
    retorno: É a saída mais rápida. Só que não sentir afasta pouco, ainda mais com uma tentativa só.
  - texto: Repetir, afundando mais a mão
    retorno: Mão funda empurra o baço para longe. Ele precisa vir até os dedos, e não o contrário.
explica: >-
  É a **posição de Schuster**: perna de baixo esticada, coxa de cima dobrada, braço sobre a cabeça. Uma
  mão empurra as costelas, e a outra **espera** embaixo delas.
depois:
  figura: baco-de-lado
:::

::: pergunta
titulo: Uma ponta firme tocou os seus dedos
texto: O que mostra que é o baço, e não a última costela?
figura: baco-maos
opcoes:
  - texto: É dura e fica parada quando ele inspira
    retorno: Essa é a última costela, que é solta e engana muita gente.
  - texto: Tem um entalhe e desce quando ele inspira
    certa: true
    retorno: Duas marcas do baço.
  - texto: Dói bastante quando você aperta com os dedos
    retorno: Costela, rim e intestino também doem. Procure algo que só o baço tem.
explica: >-
  O baço normal mora atrás das costelas. Para passar delas, precisa **dobrar de tamanho**. Baço palpável
  é baço grande: aumenta bastante a probabilidade (RV 8,5).
:::

::: pergunta
titulo: Uma barriga que pulsa
texto: >-
  Homem de 68 anos, fumante. Uma mão de cada lado, acima do umbigo. Olhe as **mãos**, e não a artéria.
figura: aorta-1
filme: { quadros: [aorta-2, aorta-3], ms: 190, vaiEVolta: true }
opcoes:
  - texto: É a aorta normal de um magro
    retorno: Ela também pulsa forte em gente magra. Mas não empurra uma mão para longe da outra.
  - texto: Há um tumor na frente da aorta
    retorno: Um tumor apoiado nela levaria as duas mãos para cima, juntas. Aqui elas se afastam.
  - texto: É um aneurisma da aorta
    certa: true
    retorno: As mãos se afastam a cada batida.
explica: |
  O que importa é a **direção**, e não a força. Mãos que se afastam aumentam bastante a probabilidade
  de aneurisma (RV 8,0). O desenho agora mostra uma massa apoiada na aorta: as duas só sobem.

  **Se dói na barriga ou nas costas,** pare de apertar e chame a cirurgia vascular agora.
depois:
  figura: massa-1
  filme: { quadros: [massa-2, massa-3], ms: 190, vaiEVolta: true }
:::

::: pergunta
titulo: Amarela, sem dor nenhuma
texto: >-
  Mulher de 70 anos, amarela há duas semanas. Embaixo das costelas direitas, uma massa lisa e redonda,
  que **não dói**. O que aconteceu?
opcoes:
  - texto: A vesícula inflamou
    retorno: Vesícula inflamada dói muito, e a pessoa para de respirar quando você aperta. Esta não dói nada.
  - texto: A bile não consegue sair
    certa: true
    retorno: A vesícula esticou, cheia.
  - texto: O fígado cresceu com uma hepatite
    retorno: Na hepatite, você sentiria uma borda dolorida. Aqui há uma bola lisa, e ela não dói.
explica: >-
  É o **sinal de Courvoisier**. Aumenta muito a probabilidade de bile entupida (RV 26). Que seja tumor,
  aumenta só um pouco (RV 2,6): cálculo também faz isso.
depois:
  figura: vesicula-cheia
  marcas:
    - { forma: letra, x: 0.32, y: 0.68, texto: A, rotulo: Vesícula esticada }
    - { forma: letra, x: 0.45, y: 0.7, texto: B, cor: alerta, rotulo: "Tumor, fechando a saída" }
:::

::: pergunta
titulo: Davi pode ir para casa?
texto: Febre que some e volta, viagem ao Norte e baço palpável. O que vem agora?
opcoes:
  - texto: Alta, com retorno se a febre voltar
    retorno: Foi o plano das outras duas vezes. A febre já voltou, e agora ele tem um baço grande.
  - texto: Ultrassom, para medir o baço
    retorno: O ultrassom confirma o que a sua mão já sentiu. Falta descobrir por que ele cresceu.
  - texto: Pesquisa de malária, hoje
    certa: true
    retorno: Antes de ele sair.
explica: |
  Com febre depois de viagem a área tropical, o baço palpável aumenta bastante a probabilidade de
  **malária** (RV 6,5). Se o exame vier negativo e a suspeita continuar, repita.

  **Sinais de gravidade:** confusão, pele amarela, pouca urina.
:::

::: fim
titulo: Não faltava exame caro
desfecho: >-
  O exame confirmou malária, e Davi começou o tratamento no mesmo dia. Faltavam uma pergunta e virar
  o paciente de lado.
linhas:
  - "**Dor por último,** com a mão quente."
  - "**Afunde quando ele solta o ar, espere quando ele inspira.**"
  - "**Fígado palpável** pode ser normal. **Baço palpável** é baço grande."
:::

::: resumo
linhas:
  - "**Parede dura:** distraia. Cedeu, era medo. Não cedeu, é defesa."
  - "**Fígado:** suba da bacia às costelas. Firme fala de cirrose."
  - "**Baço:** não achou de costas? Vire sobre o lado direito."
imagem: palpacao-do-abdome-1
:::

::: gaveta
titulo: Como palpar a barriga
resumo: Superficial, profunda e, por fim, os órgãos
passos:
  - "Mãos quentes. Paciente deitado, braços soltos, você à direita."
  - Pergunte onde dói. Esse lugar é o último.
  - "Superficial: mão espalmada, toques leves, em todas as regiões. Olhe o rosto dele."
  - "Procure falhas na parede: umbigo, cicatrizes, virilhas."
  - "Parede dura? Converse, peça que respire fundo e dobre as pernas."
  - "Profunda: afunde quando ele solta o ar."
  - "Depois, os órgãos: fígado, baço, rins e aorta."
  - "Achou uma massa? Descreva e meça em centímetros, com fita."
blocos:
  - "conceito:A mão pergunta duas coisas"
  - "perola:1"
  - "manobra:Palpação superficial e profunda do abdome"
  - "checklist:Palpação do abdome em 10 passos"
:::

::: gaveta
titulo: O que é normal sentir
resumo: E o que nunca se sente
pontos:
  - "**Normal em magros:** fígado, aorta, polo do rim direito, ceco, cólon transverso e sigmoide."
  - "**Nunca:** estômago, intestino delgado, pâncreas e vias biliares normais."
  - "**Captura do rim:** uma mão atrás e outra na frente. O polo direito escapa de repente. É normal."
blocos:
  - "pense:1"
  - "conceito:As outras estruturas ao alcance da mão"
:::

::: gaveta
titulo: Medo ou defesa?
resumo: Manobra de Galambos
pontos:
  - "**Aperte outra região** com uma mão, enquanto palpa com a outra."
  - "**Cedeu:** era medo, frio ou cócega."
  - "**Não cedeu:** é defesa. Pense em peritônio inflamado."
blocos:
  - "conceito:Tensão normal e defesa"
  - "sinal:Manobra de Galambos"
:::

::: gaveta
titulo: Dor da parede ou de dentro?
resumo: Teste da parede abdominal, o sinal de Carnett
passos:
  - Aperte o ponto até doer de forma moderada.
  - Mantenha a mão ali.
  - Peça que ele cruze os braços e levante a cabeça e os ombros.
  - "Aumentou: a dor é da parede. Diminuiu: é de dentro."
blocos:
  - "manobra:Manobra de elevação da cabeça (teste da parede abdominal)"
:::

::: gaveta
titulo: Fígado
resumo: Da bacia para cima, um palmo por vez
pontos:
  - "**Comece embaixo,** na fossa ilíaca direita, e suba 1 a 2 cm a cada respiração."
  - "**Lemos Torres:** a outra mão, por trás, empurra as últimas costelas para a frente."
  - "**Mathieu:** ao lado do ombro dele, voltado para os pés, dedos em gancho sob as costelas."
  - "**Palpável não é grande.** Confira o limite de cima."
imagem: fig-26-3
blocos:
  - "ilustracao:palpacao-do-abdome-1"
  - "manobra:Palpação da borda hepática"
  - "ilustracao:fig-26-3"
  - "sinal:Borda hepática palpável"
:::

::: gaveta
titulo: Como descrever o que sentiu
resumo: Cinco coisas do fígado e sete de uma massa
pontos:
  - "**Fígado:** borda, superfície, consistência, dor e distância das costelas."
  - "**Firme:** cirrose. **Muitos nódulos:** cirrose. **Poucos e soltos:** metástases. **Dolorido:** cresceu depressa."
  - "**Massa:** local, forma, tamanho, dor, consistência, mobilidade e pulsação."
  - "**Antes de escrever massa:** afaste bexiga cheia, fezes no sigmoide, rim caído e coluna saliente."
blocos:
  - "conceito:Duas técnicas e o que descrever"
  - "tabela:O que descrever da borda e da superfície"
  - "perola:2"
  - "relampago:1"
:::

::: gaveta
titulo: Baço
resumo: De costas primeiro, depois de lado
passos:
  - "De costas: uma mão puxa as costelas esquerdas para a frente, a outra fica embaixo delas."
  - "Aprofunde no fim da expiração e espere a inspiração."
  - Não achou? Vire-o sobre o lado direito, coxa esquerda dobrada, braço sobre a cabeça.
  - Achou? Procure o entalhe.
  - Confira se não é a última costela.
imagem: fig-26-2
blocos:
  - "conceito:Por que só o baço aumentado é palpável"
  - "manobra:Palpação do baço e posição de Schuster"
  - "ilustracao:fig-26-2"
  - "sinal:Baço palpável (esplenomegalia)"
:::

::: gaveta
titulo: Aorta
resumo: As mãos se afastam ou só sobem?
pontos:
  - "**Como:** uma mão de cada lado, acima do umbigo."
  - "**Afastam-se a cada batida:** aumenta bastante a probabilidade de aneurisma (RV 8,0)."
  - "**Com dor na barriga ou nas costas,** depois dos 50 anos: ruptura até prova em contrário. Não repita a palpação."
  - "**Exame normal:** só tranquiliza em quem tem menos de 100 cm de cintura."
imagem: fig-26-4
blocos:
  - "conceito:A aorta sob os dedos"
  - "ilustracao:fig-26-4"
:::

::: gaveta
titulo: Vesícula que não dói
resumo: Sinal de Courvoisier, em quem está amarelo
pontos:
  - "**O que é:** massa lisa, redonda e sem dor sob as costelas direitas."
  - "**O que diz:** a saída da bile está entupida, por tumor ou por cálculo."
imagem: fig-26-5
blocos:
  - "sinal:Sinal de Courvoisier"
  - "ilustracao:fig-26-5"
  - "conceito:A história e a fisiologia por trás de Courvoisier"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis jeitos de estragar a palpação
passos:
  - Começar pelo lugar que dói.
  - Chamar toda borda palpável de fígado grande.
  - Confundir a última costela com o baço.
  - "Medir em dedos, e não em centímetros."
  - Tratar medo e defesa como a mesma coisa.
  - Escrever massa sem percutir e sem esvaziar a bexiga.
blocos:
  - "conceito:Seis erros que comprometem a palpação"
:::

::: gaveta
titulo: Quanto vale cada achado
resumo: Os números do fígado e do baço
nivel: completo
pontos:
  - "**Borda palpável:** quase não muda a probabilidade de fígado grande (RV 1,9)."
  - "**Borda firme, em quem tem doença do fígado:** aumenta um pouco a de cirrose (RV 3,3)."
  - "**Baço palpável e febre depois de viagem tropical:** aumenta bastante a de malária (RV 6,5)."
  - "**Baço palpável em quem está amarelo:** aumenta um pouco a de doença do fígado (RV 2,9)."
blocos:
  - "conceito:O que o fígado palpável realmente informa"
  - "conceito:O baço palpável em cinco contextos"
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
