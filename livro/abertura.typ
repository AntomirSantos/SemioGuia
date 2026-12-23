#import "modelo.typ": *

// ------------------------------------------------------ sobre este livro
#secao("Sobre este livro", id: "sobre")

Este livro ensina semiologia do zero ao plantão. Ele nasceu do conteúdo revisado do SemioGuia, reescrito capítulo a capítulo, com a voz de quem ensina à beira do leito.

A ideia que guia tudo é simples: *primeiro o porquê, depois o critério*. Quem entende por que um sinal aparece não precisa decorar a lista. E lembra dela às três da manhã.

Foi escrito para estudantes, internos, residentes, médicos e enfermeiros que atendem de verdade. Por isso há repetição de propósito. Quando uma informação decide a conduta em dois capítulos, ela está nos dois.

=== O que este livro não é

É um material de estudo. Ele não substitui a supervisão, o protocolo do seu serviço nem o julgamento clínico diante do paciente.

O conteúdo passa por revisão médica antes de ser publicado. O que ainda não foi confirmado aparece com o selo #conferir[deste jeito]. A lista completa está no fim, em "O que falta conferir". Os casos clínicos integrados também estão em revisão.

=== O livro e o aplicativo

#grid(columns: (1fr, 2.1cm), column-gutter: 14pt, align: horizon,
  [Som não se imprime. Sempre que um capítulo depender do ouvido, você vai encontrar um quadro com um código. Aponte a câmera e ouça no SemioGuia. O aplicativo tem ainda as manobras em sequência e os casos que mudam conforme a sua decisão.],
  link("https://antomirsantos.github.io/SemioGuia/", image("gerado/qr/app.svg", width: 2.1cm)))

#v(1fr)
#block({
  set text(font: "Nunito", size: 8.4pt, fill: cinza, hyphenate: false); set par(justify: false, leading: .56em)
  [*Edição de estudo, em revisão. Dezembro de 2026.* \ SemioGuia · Diagno. O personagem Dino pertence à Diagno. Ícones Lucide (licença ISC). Fontes Nunito e Source Serif 4 (licença OFL).]
})

// ---------------------------------------------------------------- sumário
#secao("Sumário", id: "sumario")
#sumario()

// ------------------------------------------------------------ como estudar
#secao("Como estudar com este livro", id: "como-estudar",
  pergunta: "Vinte minutos bem usados valem mais do que duas horas relendo.")

#dino("jaleco", "Tente antes de ver")[Lembrar cansa mais do que reler. É por isso que funciona. Responda primeiro, mesmo errando, e só depois confira.]

=== O que cada caixa faz

Todo capítulo tem o mesmo desenho: por que acontece, como aparece no exame, o que muda na conduta. As caixas marcam os momentos.

#explica("search", verde-esc, "O que procurar")[Os achados que você busca naquele exame, em lista curta.]
#explica("hand", petroleo, "Como fazer")[A manobra, passo a passo, para treinar com as mãos.]
#explica("triangle-alert", coral-esc, "Pegadinha")[O erro mais comum, e como não cair nele.]
#explica("siren", coral-esc, "Ação imediata")[O que não pode esperar. Se só ler uma caixa, leia esta.]
#explica("footprints", petroleo, "Passo a passo")[As perguntas certas, na ordem em que você decide.]
#explica("lightbulb", petroleo, "Dica do Dino")[Um hábito pequeno que muda a sua prática.]
#explica("star", amarelo-esc, "Must know")[O que você precisa saber sem consultar.]
#explica("bookmark", petroleo, "Para gravar")[Uma frase para lembrar, com o aviso do limite dela.]
#explica("stethoscope", petroleo, "Caso do plantão")[Uma cena, uma pergunta e o raciocínio comentado.]
#explica("telescope", cinza, "Indo além")[Aprofundamento. Pode pular na primeira leitura.]
#explica("pencil", petroleo, "Hora do treino")[Questões. O gabarito, no fim, explica também por que as outras alternativas estão erradas.]

=== Um capítulo em uma sessão

+ Leia a pergunta do título e *tente responder antes de ler*. Errar aqui ajuda a fixar.
+ Leia até a primeira caixa "Como fazer".
+ Faça a manobra em você, ou em alguém que aceite ser examinado.
+ Feche o livro e explique o mecanismo em voz alta, com as suas palavras.
+ No "Caso do plantão", *pare na pergunta*. Só depois leia o raciocínio.
+ Faça a "Hora do treino" sem consultar. No gabarito, leia também as erradas.

=== Revisar é o que fixa

Volte ao "Must know" e ao treino depois de *1, 3, 7 e 21 dias*. O que você errou recomeça a contagem. No fim de cada "Hora do treino" há uma tira para anotar as datas e os acertos.

#tabela("Um plano para as férias: 2 capítulos por dia, 5 dias por semana", (.9fr, 1.1fr, 3fr),
  [Semana], [Capítulos], [O que você passa a conseguir],
  [*1*], [1 a 11], [Conduzir uma conversa, medir sinais vitais e descrever um paciente da porta do quarto],
  [*2*], [12 a 19], [Examinar cabeça, pescoço e coração, e colocar cada som no lugar],
  [*3*], [20 a 27], [Examinar pulmão e abdome, e reconhecer um abdome que não espera],
  [*4*], [28 a 37], [Decidir se a perna tem um problema de artéria ou de veia, e examinar articulações],
  [*5*], [38 a 48], [Examinar mamas e geniturinário, e localizar uma lesão no sistema nervoso],
  [*6*], [49 a 57], [Avaliar a mente e a criança, juntar tudo em um exame completo e partir da queixa],
)

Cada semana tem também os seus *casos clínicos*, um ou dois por dia. São 67, na parte 13. Uma tabela, logo antes do primeiro, diz quais já dá para fazer.

Se você só tem quatro semanas, faça as três primeiras no ritmo da tabela. Na quarta, estude os capítulos 43 a 48, do sistema nervoso. O resto acompanha você no semestre.

// -------------------------------------------------------- antes de começar
#secao("Antes de começar", id: "antes-de-comecar",
  pergunta: "Que base você precisa para o primeiro capítulo fazer sentido?")

#dino("apontando", "Pouca base, muito treino")[Estas páginas dão o mínimo. O resto o livro ensina na ordem, sem pular degrau.]

=== Sintoma, sinal, síndrome, doença

Imagine um prédio. Alguém desce correndo e diz que sentiu cheiro de queimado. Da rua, você vê fumaça saindo de uma janela. Juntando as duas coisas, você conclui: é fogo. Falta descobrir onde começou.

- *Sintoma* é o que a pessoa sente e conta. É o cheiro de queimado: dor, enjoo, tontura. #idx("sintoma")
- *Sinal* é o que você vê, ouve, toca ou mede. É a fumaça: febre, sopro, inchaço. #idx("sinal")
- *Síndrome* é o conjunto que aparece junto, por um mecanismo em comum. É o incêndio: insuficiência cardíaca, síndrome febril. #idx("síndrome")
- *Doença* é a causa. É onde o fogo começou: uma válvula doente, uma bactéria.

A *semiologia* ensina a procurar, descrever e interpretar sinais e sintomas. O raciocínio anda sempre nessa direção: do achado para a síndrome, da síndrome para a causa. Quem pula da fumaça direto para o culpado erra mais. #idx("semiologia")

=== Quatro jeitos de examinar

#tabela("As quatro técnicas", (.95fr, 1.75fr, 1.75fr, 1.6fr),
  [Técnica], [Com o quê], [O que ela mostra], [Erro mais comum],
  [*Inspeção*], [Os olhos, com boa luz], [Cor, forma, simetria, movimento], [Ir logo com a mão],
  [*Palpação*], [Polpas dos dedos para detalhe, dorso da mão para temperatura], [Textura, tamanho, dor, vibração], [Começar com força, ou pelo ponto que dói],
  [*Percussão*], [Um dedo bate no outro], [O que há embaixo: ar, líquido ou sólido], [Bater mais forte de um lado],
  [*Ausculta*], [Diafragma para sons agudos, campânula para graves], [Coração, pulmão, intestino e vasos], [Escutar por cima da roupa],
)

A percussão parece mágica, mas você já fez isso: é bater na parede para descobrir onde ela é oca. O ar soa, o líquido e o sólido abafam. #idx("percussão")

A ordem é a da tabela, com uma exceção. *No abdome, a ausculta vem antes da mão*, porque palpar acorda o intestino e muda o que você ouviria.

#fazer("Antes de encostar no paciente")[
+ Lave as mãos à vista dele.
+ Diga o seu nome e o que você faz. Pergunte como ele prefere ser chamado.
+ Explique o que vai examinar e por quê. Peça licença.
+ Feche a porta. Descubra só o que vai examinar, uma região por vez.
+ Aqueça as mãos e o estetoscópio.
+ Fique à direita dele, a posição habitual de quem examina.
+ Combine: "se doer, me avise que eu paro".
]

*No bolso e na maleta:* estetoscópio, aparelho de pressão com mais de um tamanho de manguito, termômetro, relógio que marque segundos, lanterna, fita métrica, abaixador de língua, martelo de reflexos, diapasão de 128 Hz, algodão e uma lâmina de vidro.

*Um aviso sobre as figuras.* O lado é sempre o do paciente. Como ele está de frente para você, *o lado esquerdo dele fica à direita da página*.

=== Quanto vale um sinal?

Nenhum sinal acerta sempre. Para saber quanto confiar, pense no alarme de um carro.

Um alarme *sensível* dispara com qualquer esbarrão. Ele toca à toa. Mas, se está em silêncio, ninguém mexeu no carro. Um alarme *específico* só dispara quando o vidro quebra. Ele deixa passar coisas. Mas, se tocou, corra.

- *Sensibilidade:* de cada 100 pessoas *com* a doença, em quantas o sinal aparece. Quando é alta, a *ausência* do sinal ajuda a afastar. #idx("sensibilidade, de um sinal")
- *Especificidade:* de cada 100 pessoas *sem* a doença, em quantas o sinal não aparece. Quando é alta, a *presença* do sinal ajuda a confirmar. #idx("especificidade, de um sinal")

A *razão de verossimilhança (RV)* junta as duas em um número. Ela diz quanto o achado muda a probabilidade da doença. Cada sinal tem duas: uma para quando está presente e outra para quando está ausente. #idx("razão de verossimilhança")

#tabela("Como ler uma RV neste livro", (1.25fr, 1.6fr, 1.35fr, 1.6fr),
  [RV acima de 1], [A probabilidade], [RV abaixo de 1], [A probabilidade],
  [*acima de 10*], [Aumenta muito], [*abaixo de 0,1*], [Diminui muito],
  [*5 a 10*], [Aumenta bastante], [*0,1 a 0,2*], [Diminui bastante],
  [*2 a 5*], [Aumenta um pouco], [*0,2 a 0,5*], [Diminui um pouco],
  [*1 a 2*], [Quase não muda], [*0,5 a 1*], [Quase não muda],
)

=== O mesmo sinal, em dois lugares

A borda da pálpebra pálida tem RV de 16,7 para anemia. É muito. Agora veja o que ela faz em duas pessoas. As chances de partida são só um exemplo.

#tabela("O ponto de partida muda a chegada", (2.4fr, 1.3fr, 1.5fr),
  [Quem você examinou], [Chance antes], [Chance depois do sinal],
  [Mulher com sangramento menstrual intenso e cansaço], [20%], [*cerca de 80%*],
  [Jovem sem queixa nenhuma], [2%], [*cerca de 25%*],
)

O sinal é o mesmo. A conclusão, não. O que mudou foi a *probabilidade antes do exame*, e quem dá essa probabilidade é a história do paciente. É por isso que este livro começa pela conversa. #idx("probabilidade pré-teste")

=== O mapa do livro

#tabela("Quatro etapas", (1.35fr, 1.5fr, 2.6fr),
  [Etapa], [Partes], [O que muda em você],
  [*1. Compreender*], [1 e 2: anamnese e exame geral], [Sabe conversar, medir e olhar o paciente inteiro],
  [*2. Interpretar*], [3 a 6: cabeça e pescoço, coração, pulmão, abdome], [Entende o que cada som e cada achado significa],
  [*3. Reconhecer alterações*], [7 a 12: vasos, articulações, mamas e geniturinário, nervoso, psiquismo, criança], [Aplica o mesmo método em terrenos novos],
  [*4. Aplicar clinicamente*], [13: roteiro completo, queixas e casos], [Junta todas as peças diante de um paciente],
)

O roteiro completo do exame só aparece na etapa 4, de propósito. Antes disso, ele seria uma lista para decorar. Depois, é uma sequência de coisas que você já sabe fazer.
