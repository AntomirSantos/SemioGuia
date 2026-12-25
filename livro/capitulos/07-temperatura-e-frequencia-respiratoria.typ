#import "../modelo.typ": *

#capitulo("Temperatura e frequência respiratória", id: "temperatura-e-frequencia-respiratoria",
  pergunta: "Sem febre é sem infecção? E quem contou essa respiração de verdade?")

#dino("pensando", "Os dois mais mal medidos")[A temperatura engana quando está normal. A respiração engana quando ninguém conta. Os dois podem esconder o paciente mais grave da enfermaria.]

=== O termostato do corpo

O cérebro tem um termostato, no *hipotálamo*. Ele escolhe uma temperatura e manda o corpo mantê-la. Por dentro, ela quase não varia: no máximo cerca de 0,6 °C. A pele acompanha o ambiente. O interior, não. #idx("temperatura corporal")

O valor oscila ao longo do dia. É mais baixo por volta das 6 horas e mais alto no fim da tarde. Comida, exercício intenso, emoção, gravidez e ovulação também sobem um pouco.

Com essa imagem, a diferença mais importante do capítulo fica fácil.

*Na febre, alguém girou o termostato para cima.* Substâncias liberadas na infecção ou na inflamação, os *pirogênios*, mudam o alvo para 39 °C. O corpo, em 37 °C, se sente frio. Por isso treme, se encolhe e pede cobertor: ele está produzindo calor para chegar ao novo alvo. #idx("febre", "hipertermia")

#figura("fig-07-3", largura: 100%)[A pele obedece ao termostato. Quando a febre *sobe*, os vasos se fecham, e a pele fica fria e arrepiada. Quando *cede*, eles se abrem, e vem o suor.]

*Na hipertermia, o termostato está normal, mas a casa pegou sol demais.* Insolação, roupa inadequada, esforço extremo. O alvo não mudou. O calor é que venceu.

=== Quando é febre

#tabela("Temperatura na axila, no adulto", (1.5fr, 1.5fr, 2.2fr),
  [Situação], [Axila], [O que fazer com isso],
  [*Normal*], [35,5 a 37 °C], [Média entre 36 e 36,5 °C],
  [*Subfebril*], [37,3 a 37,7 °C], [Repetir e correlacionar. Lembre que a tarde sobe o valor],
  [*Febre*], [*Acima de 37,8 °C*], [De 37,8 a 38,5 °C é moderada. Acima de 38,5 °C, alta],
  [*Hipotermia*], [Abaixo de 35,5 °C], [Ou abaixo de 35 °C no reto. No paciente infectado, é sinal de gravidade],
)

*Na criança o corte é outro.* A Sociedade Brasileira de Pediatria baixou o limiar em 2025: *37,5 °C ou mais na axila* já é febre. De 37,3 a 37,5 °C é estado febril, uma zona limítrofe que pede observação. Use termômetro digital, na axila. E dê mais peso ao aspecto da criança do que aos décimos de grau. #idx("febre na criança")

#pegadinha[A mesma medida de 37,6 °C na axila é febre em uma criança e ainda não é em um adulto. Pergunte a idade antes de interpretar.]

=== Como medir

#figura("temperatura-e-frequencia-respiratoria-1", largura: 100%)[Os quatro locais. No Brasil, o padrão é a axila. Sempre anote onde mediu: o mesmo paciente tem números diferentes em cada ponto.]

#tabela("Cada local tem a sua faixa normal", (1.2fr, 1.2fr, 2.4fr),
  [Local], [Faixa normal], [Cuidado],
  [*Axila*], [35,5 a 37 °C], [Precisa estar seca],
  [*Boca*], [36 a 37,4 °C], [Muda com comida, bebida, cigarro e respiração rápida],
  [*Reto*], [36 a 37,5 °C], [Cerca de 0,5 °C acima da axila. Termômetro próprio],
  [*Ouvido e testa*], [Próxima da retal], [Rápido, mas o que mais varia],
)

#fazer("Temperatura na axila")[
+ Limpe o termômetro com álcool.
+ Seque a axila, se estiver úmida.
+ Coloque a ponta no fundo da axila e apoie o braço sobre o tórax.
+ Digital: cerca de 1 minuto. Coluna de mercúrio: cerca de 5 minutos.
+ Use esse tempo para contar a respiração.
+ Anote o valor, o local *e a hora*.
]

Por que a hora? Porque um valor isolado diz pouco. *A curva é que conta a história.*

=== A síndrome febril

A febre raramente vem sozinha. O conjunto se chama *síndrome febril*: cansaço, falta de apetite, dor de cabeça, dor no corpo, calafrio, suor, coração e respiração acelerados, pouca urina. Nas crianças pequenas e nos idosos, pode vir com delírio, confusão e convulsão. #idx("síndrome febril")

#alarme("O paciente que não consegue fazer febre")[
Idosos, diabéticos, pacientes em choque ou muito debilitados podem ter infecção grave com temperatura normal, ou até baixa. O termostato não respondeu.

*Ausência de febre, nesse grupo, é sinal de mau prognóstico, não de tranquilidade.* Procure hipotensão, confusão e respiração rápida.
]

=== O desenho da curva

#figura("temperatura-e-frequencia-respiratoria-2", largura: 100%, onde: "aqui")[A linha tracejada é a temperatura normal. Pergunte sempre: a curva encosta nela ou não?]

#tabela("Padrões de febre", (1fr, 2fr, 2fr),
  [Padrão], [O que a temperatura faz], [Exemplos],
  [*Contínua*], [Fica sempre alta e varia até 1 °C no dia], [Pneumonia, endocardite, febre tifoide, erisipela],
  [*Remitente*], [Sobe e desce mais de 1 °C, mas nunca chega ao normal], [Septicemia, pneumonia, tuberculose, abscesso],
  [*Intermitente*], [Volta ao normal entre os picos], [Malária, infecção urinária, septicemia, linfoma],
)

O padrão ajuda, mas não fecha diagnóstico. A mesma doença aparece em mais de uma linha da tabela. O antitérmico também desmancha o desenho.

=== O que fazer diante de uma febre

#procurar(titulo: "Sinais de gravidade em quem tem febre")[
- Pressão baixa.
- Respiração rápida.
- Sonolência ou confusão.
- Rigidez de nuca.
- Petéquias, os pontos vermelhos que não somem quando você aperta.
- Temperatura baixa em quem parece infectado.
]

#passos(titulo: "Febre no adulto",
  [É febre mesmo?], [Meça, anote o local e a hora e comece a curva.],
  [Há sinal de gravidade?], [*Se há, é emergência:* estabilize, colha culturas e comece o antimicrobiano cedo. Não espere fechar o diagnóstico.],
  [Há um foco?], [Tosse, ardor ao urinar, dor abdominal, vermelhidão na pele, articulação inchada. Investigue o que apareceu.],
  [Dura mais de 1 semana?], [Trate como febre prolongada. Procure endocardite, tuberculose, linfoma, doenças do colágeno, pielonefrite, malária, brucelose, esquistossomose e febre tifoide.],
  [Nada disso?], [Reavalie em 24 a 72 horas, com a curva na mão.],
)

=== A respiração: o sinal vital que ninguém conta

O padrão normal chama-se *eupneia*: movimentos regulares, de tamanho parecido. A faixa normal do adulto é de *16 a 20 incursões por minuto (irpm)*. Acima, *taquipneia*. Abaixo, *bradipneia*. #idx("frequência respiratória", "taquipneia", "bradipneia")

Ela tem uma característica única: é o único sinal vital que obedece à vontade. Diga "vou contar a sua respiração" e ela muda na hora.

Por isso o truque clássico: termine de contar o pulso, *mantenha os dedos no punho* e passe a olhar o tórax. A pessoa acha que você ainda está no pulso.

#fazer("Contar a respiração")[
+ Dedos no punho, como se contasse o pulso.
+ Olhe o tórax subir e descer.
+ Conte por *60 segundos completos*.
+ Anote também a amplitude e o ritmo.
]

#figura("fig-07-2", largura: 100%)[O disfarce que dá certo. Os dedos ficam no punho, como se contassem o pulso, e os *olhos* contam o tórax. Quem sabe que está sendo contado respira diferente.]

Contar 15 segundos e multiplicar por quatro identifica só cerca de *23%* dos pacientes com respiração rápida. O minuto inteiro identifica praticamente todos. Em prontuários comparados com a contagem real, quase todo mundo tinha entre 16 e 22 anotado, mesmo quem respirava 10 ou mais de 30.

Um número para o plantão: *25 irpm ou mais, de forma persistente*, separa melhor quem está realmente doente.

#pegadinha["FR 18" em todos os leitos da enfermaria. Esse número quase nunca foi contado. Foi suposto.]

=== O desenho da respiração

#figura("temperatura-e-frequencia-respiratoria-3", largura: 100%, onde: "aqui")[Cada onda é uma incursão. O traço vermelho é a *apneia*, a parada da respiração. Esses desenhos só aparecem para quem observa o minuto inteiro.]

#sinal("Respiração de Cheyne-Stokes",
  [As incursões *crescem até um máximo e depois diminuem*, podendo chegar a uma pausa. Então o ciclo recomeça.],
  [O controle da respiração está atrasado, e o corpo passa do ponto nos dois sentidos.],
  [insuficiência do ventrículo esquerdo; lesões do sistema nervoso central.])

#sinal("Respiração de Kussmaul",
  [Inspirações *amplas e rápidas*, separadas por pausas curtas. É a fome de ar de quem não parece cansado.],
  [O sangue está ácido. O corpo elimina gás carbônico para compensar.],
  [cetoacidose diabética; outras acidoses metabólicas.])

#sinal("Respiração de Biot",
  [Amplitudes e intervalos irregulares, *sem nenhum padrão*.],
  [A falta de desenho é o próprio sinal. O centro da respiração, no tronco do cérebro, está sofrendo.],
  [lesões do bulbo; meningite.])

Dois termos completam o vocabulário. *Apneia* é a parada da respiração. *Ortopneia* é a falta de ar que obriga a pessoa a se sentar, típica da insuficiência do ventrículo esquerdo. Já a bradipneia com sonolência e pupila pequena lembra intoxicação por opioide. #idx("apneia", "ortopneia")

#alem("O que atrapalha a medida na boca")[
A via oral não serve para inconscientes, pacientes graves, crianças pequenas, pessoas com transtorno mental ou lesões na boca. E o número muda com o que passou por ali:

- mastigar: sobe cerca de 0,3 °C por até 20 minutos;
- líquido quente: sobe 0,6 a 0,9 °C;
- cigarro: sobe cerca de 0,2 °C por 30 minutos;
- água gelada: desce 0,2 a 1,2 °C;
- respiração rápida: desce cerca de 0,5 °C a cada 10 irpm a mais.
]

#alem("Dois usos da comparação entre locais")[
*Axila contra reto.* Uma diferença maior que 0,5 °C tem valor na suspeita de abdome agudo ou de inflamação na pelve.

*Direita contra esquerda.* Na fraqueza de um lado do corpo, a axila do lado fraco costuma ser cerca de 0,5 °C mais fria.
]

#alem("Padrões de febre menos comuns")[
*Irregular ou séptica:* picos muito altos alternados com quedas. Septicemia, abscesso, tuberculose, tumores, osteomielite.

*Recorrente ou ondulante:* dias de febre e depois dias ou semanas sem ela. Brucelose e linfoma, na chamada febre de Pel-Ebstein.
]

#dica[Quer descobrir quem vai piorar hoje? Pegue o relógio e conte a respiração de cada paciente por um minuto. É o sinal mais barato e um dos mais esquecidos.]

#must[
- *Febre no adulto:* axila acima de 37,8 °C. *Na criança:* 37,5 °C ou mais.
- *Febre é termostato mudado. Hipertermia é calor de fora.*
- *Idoso, diabético ou em choque sem febre* pode estar com infecção grave.
- *Respiração normal:* 16 a 20 irpm, contada em 60 segundos, sem avisar.
- *25 irpm ou mais, persistente:* leve a sério.
- *Cheyne-Stokes:* cresce e diminui. *Kussmaul:* ampla e rápida, acidose. *Biot:* sem padrão, tronco cerebral.
]

#gravar[Meça onde, anote quando, conte um minuto.][o número certo não substitui o olhar. Um paciente confuso, frio e com 36,8 °C está pior do que um corado com 38,5 °C.]

#caso("“Afebril, 36,8”")[
Plantão noturno. O paciente do leito 7 é idoso e diabético. A prancheta diz "afebril, 36,8 °C". Mas ele está com a pressão baixa, confuso e respira rápido. Você pede culturas, e a enfermagem estranha: "sem febre, doutor?".
][A temperatura normal afasta infecção?][
+ *Quem é o paciente:* idoso e diabético. Os dois perfis que podem não fazer febre.
+ *O que ele mostra:* hipotensão, confusão e respiração rápida. São sinais de gravidade, e nenhum depende do termômetro.
+ *Como ler o 36,8 °C:* não é tranquilidade. É um corpo que não conseguiu responder.
+ *O que você faz:* trata como infecção grave. Estabiliza, colhe culturas, procura o foco e começa o antimicrobiano cedo.
+ *Por que importa:* esperar a febre aparecer é perder a hora em que o tratamento mais muda o desfecho.
]

#treino("temperatura-e-frequencia-respiratoria")
