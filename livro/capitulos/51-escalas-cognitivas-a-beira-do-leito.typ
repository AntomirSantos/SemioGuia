#import "../modelo.typ": *

#capitulo("Escalas cognitivas à beira do leito", id: "escalas-cognitivas-a-beira-do-leito",
  pergunta: "“É Alzheimer, doutor?” Você tem dez minutos. Por onde começa?")

#dino("apontando", "Antes, a escola")[“Até que ano o senhor estudou?” Sem essa resposta, a nota de qualquer teste não quer dizer nada.]

=== Uma peneira, e não um laudo

Uma escala é uma *peneira*. Ela separa quem precisa ser olhado de perto. *Não diz o que a pessoa tem.* Guarde três coisas sobre peneiras:

- *A malha é o ponto de corte.* A malha certa para quem fez faculdade segura, por engano, quem nunca foi à escola.
- *Areia molhada gruda toda.* O delirium molha a areia: no paciente confuso, *todos os testes de demência dão positivo*. Seque antes.
- *O que ficou na peneira ainda será examinado.* Teste positivo abre a investigação. Não a encerra.
#idx("rastreio cognitivo")

E por que peneirar? Porque a demência atinge de *9% a 13%* das pessoas com mais de 65 anos que vivem em casa. E a queixa costuma chegar pequena: “está só um pouco esquecido”.

=== Que pergunta você quer responder?

Escolha o teste pela pergunta, e não pelo costume.

#tabela("Uma pergunta, um teste", (2.3fr, 1.6fr, .95fr),
  [Você quer saber], [Use], [Tempo],
  [*Ele está confuso agora?*], [*CAM.* Sempre o primeiro], [Minutos],
  [*Posso afastar demência hoje?*], [Mini-Cog], [3 minutos],
  [*Preciso de uma nota para acompanhar?*], [Miniexame (MEEM)], [5 a 10 minutos],
  [*Ele está sedado. Quanto?*], [RASS ou Ramsay], [Minutos],
  [*Será tristeza?*], [PHQ-2], [2 perguntas],
)

=== Primeiro a areia seca: o CAM

O *CAM* (sigla em inglês para método de avaliação da confusão) procura *delirium*. São quatro perguntas, e a primeira só a família responde. #idx("CAM", "delirium")

#fazer("CAM: quatro perguntas")[
+ *Mudou de repente, e vai e volta?* Pergunte a quem convive.
+ *Está desatento?* Ele não acompanha o que você diz.
+ *Fala sem ordem?* Pula de assunto, sem lógica.
+ *A consciência não está normal?* Sonolento demais *ou* agitado demais.
+ *É positivo com* a 1 *e* a 2, mais a 3 *ou* a 4.
]

#sinal("Método de avaliação de confusão (CAM) positivo",
  [Início agudo que oscila *e* desatenção, junto de fala desorganizada *ou* consciência alterada.],
  [É delirium com grande probabilidade: aumenta muito (RV 12,7). Se for negativo, diminui bastante (RV 0,2).],
  [infecção, remédio, metabolismo. As causas estão no #ver("delirium-demencia-e-depressao").])

#alarme("CAM positivo: guarde os outros testes")[
Delirium é urgência. *Procure a causa agora.* Nada de miniexame, nada de relógio, nada de “parece demência”. A memória se mede *depois* que a confusão passar.
]

=== Três minutos: o Mini-Cog

Com a areia seca, este é o melhor começo. Ele junta duas tarefas pequenas: lembrar e desenhar. #idx("Mini-Cog")

#fazer("Mini-Cog")[
+ *Três palavras* sem relação: *carro, vaso, tijolo*. Ele repete e guarda.
+ *Papel e caneta:* “Desenhe um relógio redondo, com todos os números, marcando 8h20.” Até 3 minutos.
+ *Ele pediu ajuda?* Repita a mesma frase. *Nada além disso.*
+ *Agora peça as três palavras.*
+ *Dê a nota:* 1 ponto por palavra, 2 pontos se o relógio está certo. Vai de 0 a 5.
]

#figura("fig-51-1", largura: 100%)[Ela parou no meio, e dá vontade de ajudar. *Repita a mesma frase*, e nada além disso. Repare nas mãos do examinador: elas ficam longe do papel.]

#tabela("Mini-Cog: demência?", (2fr, .6fr, 1.6fr),
  [Nota], [RV], [Em português],
  [*0 a 2*], [4,5], [Aumenta um pouco],
  [*3 a 5*], [0,1], [Diminui bastante],
)

Leia de novo a segunda linha. *O Mini-Cog brilha quando dá bom.* É para isso que ele serve: tranquilizar com fundamento.

E o relógio, no meio, tem uma segunda função. Ocupado em desenhar, ninguém fica repetindo as palavras em silêncio. *Quem lembrou depois dele lembrou de verdade.*

=== O relógio conta mais do que as horas

Desenhar um relógio exige entender a ordem, planejar o espaço, lembrar da forma e mover a mão. Muita coisa em um papel só. #idx("teste do relógio")

#figura("escalas-cognitivas-a-beira-do-leito-1", largura: 100%)[Olhe *a ordem e a borda*. À esquerda, os números seguem o sentido certo. À direita, giram ao contrário.]

No método mais simples (Wolf-Klein), basta que *a maioria dos 12 números esteja na ordem e perto da borda*. Espaço mal dividido ainda é normal. *Faltou ponteiro? Ainda é normal.* Anormal é outra coisa: números em coluna, no sentido contrário, ausentes, ou um desenho que não é relógio.

#tabela("Relógio anormal: demência?", (2fr, .6fr, 1.6fr),
  [Desenho], [RV], [Em português],
  [*Anormal*], [5,3], [Aumenta bastante],
  [*Normal*], [0,5], [Diminui um pouco],
)

*É o oposto do Mini-Cog.* O relógio sozinho acusa bem e absolve mal. Muita gente com demência ainda desenha um relógio bonito.

#pegadinha[“Relógio sem ponteiros é anormal.” Depende de qual teste você aplicou. No método simples, os ponteiros não contam. No Mini-Cog, contam, e marcam *8h20*. Escreva o nome do método ao lado da nota.]

=== O miniexame: trinta pontos

O *miniexame do estado mental* (MEEM) dá uma *nota que se acompanha* ao longo do tempo. Leva de 5 a 10 minutos. #idx("miniexame do estado mental (MEEM)")

#tabela("De onde vêm os 30 pontos", (1.35fr, 2.6fr, .7fr),
  [Parte], [O que você pede], [Pontos],
  [*Orientação*], [Ano, mês, dia, dia da semana, hora; e o lugar, do estado até a sala], [10],
  [*Guardar*], [Repetir três palavras], [3],
  [*Atenção e cálculo*], [100 menos 7, cinco vezes; ou “mundo” de trás para a frente], [5],
  [*Lembrar*], [As três palavras de antes], [3],
  [*Linguagem*], [Dar nome a dois objetos, repetir uma frase, cumprir ordens, ler, escrever], [8],
  [*Desenho*], [Copiar dois pentágonos que se cruzam], [1],
)

Três cuidados antes da nota:

- *Repetir a ordem pode. Dar dica, não.* A dica estraga a régua, e a dificuldade era a informação.
- *Confira óculos e audição.* Quem não ouviu a palavra não vai lembrar dela.
- *Olhe os itens, e não só o total.* Errar as três palavras e acertar o resto *não é normal*, mesmo com 27 pontos.

=== A malha muda com a escola

Aqui mora o erro mais comum. *Não existe um corte único.* E as próprias tabelas discordam:

#tabela("A menor nota ainda normal", (1.5fr, 1.25fr, 1.6fr),
  [Estudou], [Tabela mais tolerante], [Validação brasileira mais usada (Brucki)],
  [*Não estudou*], [14], [20],
  [*Até 4 anos*], [18], [25],
  [*5 a 8 anos*], [20 (21 com os 8 completos)], [26],
  [*9 a 11 anos*], [23 (com os 11 completos)], [28],
  [*Mais de 11 anos*], [26 (superior completo)], [29],
)

Uma mulher que nunca estudou faz 17 pontos. Em uma tabela ela está normal. Na outra, não. *As duas estão nos livros.* Por isso não escreva “MEEM 17”. Escreva *“MEEM 17, sem escolaridade, abaixo do corte de Brucki (20)”*. Quem ler daqui a um ano vai entender.

E quanto pesa a nota, se a pessoa estudou?

#tabela("Miniexame: demência?", (2fr, .6fr, 1.6fr),
  [Nota], [RV], [Em português],
  [*20 ou menos*], [14,4], [Aumenta muito],
  [*21 a 25*], [2,1], [Aumenta um pouco],
  [*26 ou mais*], [0,1], [Diminui bastante],
)

O corte antigo, um só, era de *23 pontos ou menos* (RV 7,7: aumenta bastante). Ele acusa gente demais entre os saudáveis. As três faixas deixam a dúvida no meio, que é o lugar dela.

*Ao repetir o teste, só uma mudança de 4 pontos ou mais é real.* Menos que isso pode ser o dia, o barulho ou o examinador.

=== Quem está sedado

Peneira de memória exige pessoa *acordada e colaborando*. Na UTI, o que se mede é a *sedação*, com a *RASS* ou a *Ramsay*. Os itens delas estão no protocolo do seu serviço. #idx("RASS", "Ramsay")

E o delirium do paciente no ventilador tem teste próprio: o *CAM-ICU*, que não depende da fala, com acerto parecido. #idx("CAM-ICU")

=== Reflexos de bebê em um adulto

O bebê agarra o dedo que encosta na mão dele. O cérebro cresce e *freia* esse reflexo. Quando uma doença solta o freio, ele volta. #idx("reflexos primitivos", "preensão palmar", "reflexo palmomentual", "reflexo glabelar")

#fazer("Três reflexos primitivos")[
+ *Preensão:* passe dois dedos na palma, do punho para o vão entre o polegar e o indicador. *Positivo:* ele agarra, e *aperta mais* quando você puxa.
+ *Glabelar:* toque de leve entre as sobrancelhas, duas vezes por segundo. O normal pisca e *para*. *Positivo:* segue piscando depois do quarto toque.
+ *Palmomentual:* risque a base do polegar com algo rombo. *Positivo:* o queixo se contrai do mesmo lado.
]

#tabela("Quanto vale cada um", (1.15fr, 1.6fr, 1.7fr),
  [Reflexo], [Em gente saudável], [O que quer dizer],
  [*Preensão*], [*Não aparece*], [Lesão frontal ou profunda: aumenta muito (RV 19,1)],
  [*Glabelar*], [3% a 33%], [Pouco, sozinho],
  [*Palmomentual*], [3% a 70%], [Pouco, sozinho. Não diz o lado],
)

Nos saudáveis, o reflexo é *fraco, cansa logo e vem só*. Três juntos aparecem em menos de 2% deles. *Um reflexo que não cansa, ou vários juntos, em quem tem queixa de memória:* isso conta.

#procurar(titulo: "Enquanto ele faz o teste")[
- Olha para a família antes de responder.
- Diz “isso eu nunca fui bom”.
- Segura a caneta e não sabe começar.
- Escreve todos os números de um lado só.
- Esquece a ordem no meio da tarefa.
- Desiste depressa, triste ou irritado.
- Não ouviu a pergunta.
]

#alem("Quando ele quase não foi à escola")[
Abaixo de 8 anos de estudo, o miniexame informa menos. Prefira o Mini-Cog, o relógio simples ou a *fluência verbal*: animais ditos em *1 minuto*. O mínimo é *9* para quem estudou menos de 8 anos, e *13* para os demais.

As fontes divergem sobre o relógio. Uma diz que a escola não o afeta. Outra pede cautela abaixo de 4 anos de estudo. *Acima de todos os testes está a vida:* o que ele fazia, e deixou de fazer. Isso não depende de saber ler.
]
#idx("fluência verbal")

#alem("Dez perguntas sem papel")[
O *questionário de Pfeiffer* tem dez perguntas de orientação, vida pessoal e conta simples. Você soma os *erros*: de 0 a 2, intacto; de 8 a 10, dano grave. Também sofre com a baixa escolaridade.
]

#alem("Duas perguntas para a tristeza")[
O *PHQ-2* pergunta se, na maior parte das duas últimas semanas, houve *humor deprimido* ou *falta de interesse e prazer*. Se sim, investigue a depressão. O *PHQ-9* a aprofunda. Para ansiedade, o *GAD-7* vai de 0 a 21, com corte em 10. No idoso, há a *escala de Yesavage*, de 15 questões. *Todas rastreiam. Nenhuma dá o diagnóstico.*
]
#idx("PHQ-2 e PHQ-9", "GAD-7", "Yesavage, escala de")

#alem("O teste deu bom, e a família insiste")[
Acredite na família. No começo da demência, o miniexame pode ser *normal*. A queda está na vida: a conta paga duas vezes, a panela esquecida, o caminho errado. *Nota boa com família assustada pede avaliação mais funda*, e não alta.
]

#passos(
  [Mudou de repente?], [CAM. Se positivo, pare aqui e trate.],
  [Ele ouve e enxerga?], [Aparelho e óculos antes do teste.],
  [Quantos anos estudou?], [Anote ao lado da nota.],
  [Tenho três minutos?], [Mini-Cog.],
  [Quero acompanhar?], [Miniexame, sempre a mesma versão.],
  [Qual tabela usei?], [Escreva o nome.],
  [Um item foi muito mal?], [Investigue aquela função.],
  [E a vida dele?], [É ela que decide, e não a nota.],
)

#dica[Guarde o relógio desenhado, com nome e data. Daqui a seis meses, dois desenhos lado a lado contam uma história que nenhuma nota conta.]

#must[
- *CAM antes de tudo.* Delirium falseia os outros testes.
- *CAM:* agudo e oscilante, desatento, mais um dos dois.
- *Mini-Cog bom* quase afasta demência.
- *Relógio ruim* levanta a suspeita. Relógio bom afasta pouco.
- *Sem escolaridade, sem nota.*
- *Escreva qual corte você usou.*
- *4 pontos ou mais* é mudança real no miniexame.
- *Não dê dicas.* Repita a ordem.
- *Sedado:* escala de sedação.
- *Preensão* pesa. Palmomentual sozinho, não.
- *Rastreio positivo não é diagnóstico.*
]

#gravar[Seque a areia, escolha a malha, só então peneire.][lembra a ordem: delirium, escolaridade, teste. Não diz o que fazer com quem ficou na peneira: isso é a investigação.]

#caso("“Fez 27, está ótimo”")[
Homem de 71 anos, engenheiro aposentado. A esposa conta que, em um ano, ele pagou a mesma conta duas vezes e se perdeu voltando do mercado. O colega aplicou o miniexame: *27 de 30*. “Está ótimo, é da idade.”
][Está?][
+ *A areia está seca?* Um ano de história, sem altos e baixos, atenção boa. CAM negativo. Pode peneirar.
+ *Qual é a malha dele?* Curso superior. Na tabela tolerante o mínimo é 26, e ele passa. Na de Brucki é 29, e *ele não passa*.
+ *Onde ele perdeu pontos?* Peça a folha. Os três foram nas *três palavras*: não lembrou nenhuma. Todo o resto está perfeito.
+ *O total tranquilizava. O item denuncia.* Ele não guarda o que é novo (#ver("funcoes-psiquicas-e-seus-disturbios")).
+ *E a vida?* Contas e caminho de casa. Ele *perdeu coisas que fazia*. Isso pesa mais do que qualquer nota.
+ *O que fica:* suspeita forte de demência em começo. *Ainda não é o diagnóstico.*
+ *O que falta:* outro teste para confirmar, humor, lista de remédios e causas que têm volta. #conferir[Entre elas, vitamina B12 e tireoide, com exame de imagem. Converse também sobre dirigir.]
+ *A lição:* 27 é uma nota boa para quem? Sem a escola e sem os itens, o número mentiu.
]

#treino("escalas-cognitivas-a-beira-do-leito")
