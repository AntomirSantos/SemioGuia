---
topico: anamnese/entrevista-clinica/interrogatorio-sintomatologico
revisao: pendente
minutos: 7
caso:
  titulo: Ele veio porque a ereção falha
  texto: "Seu Renato, 47 anos, conta que a ereção falha há seis meses. Diz que o resto está ótimo. A consulta já ia terminando quando você resolve perguntar do corpo inteiro."
  figura: homem-de-oculos
---

::: examina
titulo: Pergunte do corpo inteiro
texto: Toque em cada parte e ouça o que ele responde. Uma das respostas não combina com “o resto está ótimo”.
figura: corpo-orgaos
gesto: perguntar
minimo: 6
botao: Esta porta se abriu
pontos:
  - { nome: Cabeça, x: 0.5, y: 0.05, resposta: "“Dor de cabeça, só quando durmo mal.”" }
  - { nome: Boca e garganta, x: 0.5, y: 0.17, resposta: "“Vivo com sede. Ando com uma garrafa no carro.”", certa: true }
  - { nome: Pescoço, x: 0.5, y: 0.29, resposta: "“Nenhum caroço, não. Engulo bem.”" }
  - { nome: Pulmões, x: 0.41, y: 0.42, resposta: "“Respiro bem. Não tenho tosse.”" }
  - { nome: Coração, x: 0.552, y: 0.42, resposta: "“Nunca senti nada no peito.”" }
  - { nome: Digestão, x: 0.5, y: 0.63, resposta: "“Como de tudo. O intestino funciona todo dia.”" }
  - { nome: Urina, x: 0.5, y: 0.815, resposta: "“Levanto umas quatro vezes toda noite para urinar.”", certa: true }
  - { nome: Ossos e juntas, x: 0.27, y: 0.52, resposta: "“Nada. Jogo bola aos sábados.”" }
  - { nome: Músculos, x: 0.75, y: 0.52, resposta: "“Força eu tenho, graças a Deus.”" }
perto: "Aqui ele respondeu como quem está bem. Procure a resposta que chama atenção."
explica: "**Sede e urina.** Ele não contou porque achava que era calor e café. Quem só segue a queixa nunca pergunta isso. Esta varredura do corpo inteiro é o **interrogatório sintomatológico**."
depois:
  - { forma: ponto, x: 0.5, y: 0.17, cor: ok, rotulo: Sede }
  - { forma: ponto, x: 0.5, y: 0.815, cor: ok, rotulo: Urina }
:::

::: conversa
titulo: A porta se abriu. Entre
paciente: Seu Renato
abre: "Levanto umas quatro vezes toda noite para urinar."
turnos:
  - opcoes:
      - voce: "Na sua idade, isso costuma ser a próstata."
        paciente: "Meu pai operou a dele. Deve ser."
        retorno: "Você deu o diagnóstico antes da segunda pergunta. Ele aceitou, e a porta se fechou."
      - voce: "E de cada vez, sai pouco ou sai muito?"
        paciente: "Muito. Parece que eu bebi um balde."
        retorno: "**Achou? Descreva.** Muito volume não é problema de próstata: é urina demais."
        certa: true
      - voce: "Certo. E o intestino, funciona bem?"
        paciente: "Funciona."
        retorno: "Você achou um sintoma e passou direto. Sem detalhe, “urina muito” não diz nada a ninguém."
  - opcoes:
      - voce: "E o peso, mudou?"
        paciente: "Mudou. Perdi oito quilos, e olha que eu como bem."
        retorno: "**Sem empurrar** para o sim nem para o não. Por isso a resposta vale."
        certa: true
      - voce: "O senhor emagreceu, não é?"
        paciente: "É... acho que sim."
        retorno: "Agora você não sabe se ele emagreceu ou se só concordou."
      - voce: "E o peso, tudo normal?"
        paciente: "Tudo."
        retorno: "Esta empurra para o não. Ele respondeu o que a pergunta pedia."
explica: "Muita urina, muita sede, emagrecer comendo bem. Para ele, eram três bobagens sem relação com a ereção. Juntas, contam **uma história só**."
:::

::: pergunta
titulo: Qual exame responde a essa história?
opcoes:
  - texto: PSA, da próstata
    retorno: "Quem tem próstata grande urina pouco e muitas vezes. Ele urina **muito** de cada vez."
  - texto: Testosterona
    retorno: "Pode entrar depois, por causa da ereção. Mas não explica a sede nem o peso."
  - texto: Glicose no sangue
    retorno: "Isso. Pense em **diabetes**."
    certa: true
explica: "O açúcar que sobra no sangue sai na urina e leva a água junto. Daí a sede. Com os anos, ele machuca vasos e nervos, e a ereção falha. **A queixa era a consequência.** Com esses sintomas, glicose de 200 mg/dL ou mais, a qualquer hora do dia, já dá o diagnóstico."
:::

::: mostra
titulo: Faça como o vigia da noite
texto: "Ele empurra **todas** as portas do corredor, uma vez cada, sempre na mesma ordem. Só entra na que se abre. Faça uma pergunta geral para cada parte. Veio um sim? Aí você para e detalha."
figura: corpo-orgaos
marcas:
  - { forma: letra, texto: "1", x: 0.5, y: 0.08, rotulo: Cabeça e pescoço }
  - { forma: letra, texto: "2", x: 0.5, y: 0.4, rotulo: Tórax }
  - { forma: letra, texto: "3", x: 0.5, y: 0.62, rotulo: Abdome }
  - { forma: letra, texto: "4", x: 0.5, y: 0.815, rotulo: Urina e genitais }
  - { forma: letra, texto: "5", x: 0.27, y: 0.52, rotulo: Ossos e juntas }
  - { forma: letra, texto: "6", x: 0.75, y: 0.52, rotulo: "Músculos, nervos e vasos" }
:::

::: conversa
titulo: Agora é você quem faz a ronda
texto: "Dona Lúcia, 52 anos, veio por dor no joelho e já contou a história toda. Falta a revisão do corpo."
paciente: Dona Lúcia
turnos:
  - opcoes:
      - voce: "A senhora enxerga bem?"
        paciente: "Enxergo. Por quê? Tem alguma coisa nos meus olhos?"
        retorno: "Ela veio pelo joelho. Sem aviso, procura um motivo escondido na pergunta."
      - voce: "Agora vou perguntar do corpo inteiro, não só do joelho."
        paciente: "Ah, sim. Pode perguntar."
        retorno: "**Avise antes.** Resolve metade do incômodo."
        certa: true
      - voce: "Agora são umas perguntas de rotina, coisa rápida, está bem?"
        paciente: "Está bem. Não tenho nada."
        retorno: "Você deu a entender que a resposta certa é “nada”. Foi o que ela entregou."
  - opcoes:
      - voce: "Azia, gases, diarreia, prisão de ventre, sangue nas fezes?"
        paciente: "Não... não."
        retorno: "Cinco perguntas de uma vez. Ela nega tudo para acabar logo."
      - voce: "Nada de intestino, né?"
        paciente: "Nada."
        retorno: "A resposta já veio pronta. Ela nem teve tempo de pensar."
      - voce: "Como anda a sua digestão?"
        paciente: "Boa. O que me pega mesmo é o reumatismo."
        retorno: "**Uma pergunta geral por vez**, e uma pausa. De quebra, outra porta se abriu."
        certa: true
  - opcoes:
      - voce: "O que a senhora chama de reumatismo?"
        paciente: "As mãos. Amanhecem duras. Levo mais de uma hora para abrir."
        retorno: "**Traduza a palavra popular** antes de escrever. Reumatismo, para cada pessoa, é uma dor diferente."
        certa: true
      - voce: "(Anota: reumatismo.)"
        paciente: "(Espera a próxima pergunta.)"
        retorno: "Isso não é um dado, é um apelido. Ninguém sabe o que ela sente."
      - voce: "Reumatismo é da idade mesmo, não tem muito jeito."
        paciente: "Pois é. Fazer o quê?"
        retorno: "Você fechou a porta que ela acabou de abrir."
explica: "Mãos duras por mais de uma hora, de manhã, falam de **junta inflamada**. O joelho dela acaba de ganhar outra história. E ninguém tinha perguntado das mãos."
:::

::: pergunta
titulo: "Ela respondeu “não” para tudo do pulmão. O que você escreve?"
opcoes:
  - texto: "Nada: só anoto o que ela tem"
    retorno: "Se ela voltar com tosse em dois meses, ninguém vai saber se é novidade."
  - texto: "“Nega tosse, catarro, chiado e falta de ar”"
    retorno: "Isso. **O “não” de hoje é a régua de amanhã.**"
    certa: true
  - texto: "“Sem alterações”"
    retorno: "Sem alterações em quê? Escrito assim, parece que ninguém perguntou."
explica: "Escreva o que a pessoa tem **e o que ela nega**. Meses depois, é o que mostra se uma queixa nova é mesmo nova."
:::

::: ordena
titulo: Ponha a revisão em ordem
itens:
  - texto: Ouvir a história dela até o fim
  - texto: "Avisar: “vou perguntar do corpo inteiro”"
    cedo: "Se a revisão vem primeiro, ela toma o lugar da história."
  - texto: Fazer uma pergunta geral para cada parte
    cedo: "Falta o aviso. Sem ele, a pessoa estranha a pergunta."
  - texto: "Veio um sim? Descer aos detalhes"
    cedo: "Detalhe do quê? Nenhuma porta se abriu ainda."
  - texto: Escrever o que ela tem e o que ela nega
    cedo: "Ainda falta a resposta inteira para escrever."
explica: "Escolha uma ordem do corpo e **não mude mais**. Quem improvisa esquece um pedaço por consulta. E o que a história já contou não precisa voltar aqui."
:::

::: examina
titulo: "Seu Jorge, 62 anos, veio por cansaço"
texto: "Faça a ronda. Desta vez, várias portas se abrem. Só uma leva à causa."
figura: corpo-orgaos
gesto: perguntar
minimo: 5
botao: A causa está aqui
pontos:
  - { nome: Cabeça, x: 0.5, y: 0.05, resposta: "“Fico tonto quando me levanto depressa.”", retorno: "Combina com o cansaço: é mais um efeito. Continue até achar de onde ele vem." }
  - { nome: Boca e garganta, x: 0.5, y: 0.17, resposta: "“Tudo bem. Uso dentadura e me dou com ela.”" }
  - { nome: Pescoço, x: 0.5, y: 0.29, resposta: "“Nada. Colarinho do mesmo tamanho.”" }
  - { nome: Pulmões, x: 0.41, y: 0.42, resposta: "“Falta o ar na ladeira. Parado, não.”", retorno: "Ele cansa porque falta alguma coisa ao corpo. O pulmão só sente a falta." }
  - { nome: Coração, x: 0.552, y: 0.42, resposta: "“Dispara quando subo a escada.”", retorno: "O coração corre para compensar. Compensar o quê? Siga perguntando." }
  - { nome: Digestão, x: 0.5, y: 0.63, resposta: "“As fezes andam pretas, feito piche. Deve ser o feijão.”", certa: true }
  - { nome: Urina, x: 0.5, y: 0.815, resposta: "“Normal. Levanto uma vez por noite.”" }
  - { nome: Ossos e juntas, x: 0.27, y: 0.52, resposta: "“O joelho. Tomo um anti-inflamatório por conta própria.”", retorno: "Boa pista: esse remédio pode ter começado tudo. Mas onde ele fez o estrago?" }
  - { nome: Músculos, x: 0.75, y: 0.52, resposta: "“Fraqueza no corpo todo, não em um lugar.”", retorno: "É o próprio cansaço, com outro nome. Falta a causa." }
perto: "Aqui não há novidade. Procure uma resposta que explique o cansaço."
explica: "**Fezes pretas como piche** são sangue digerido, vindo do alto do tubo digestivo. O cansaço era falta de sangue. E ele tomava anti-inflamatório para o joelho. Se você não pergunta, ele leva o feijão como culpado."
depois:
  - { forma: ponto, x: 0.5, y: 0.63, cor: alerta, rotulo: O sangue vem daqui }
:::

::: pergunta
titulo: "Fezes pretas há duas semanas, tontura e coração acelerado. E agora?"
opcoes:
  - texto: Receito ferro e reavalio em um mês
    retorno: "O ferro repõe, mas ele continua sangrando. E o ferro também escurece as fezes: a pista some."
  - texto: "Peço sangue oculto nas fezes e marco retorno"
    retorno: "Esse sangue não está oculto: ele já contou. O resultado não mudaria o que fazer."
  - texto: "Pressão e pulso agora, e pronto-socorro hoje"
    retorno: "Isso. É sangramento até provar o contrário."
    certa: true
explica: "**Melena** é hemorragia digestiva: hemograma, endoscopia e observação, no mesmo dia. Suspenda o anti-inflamatório e pergunte por anticoagulante e bebida."
:::

::: pergunta
titulo: "A sua revisão achou seis sintomas novos. O que isso quer dizer?"
opcoes:
  - texto: Que a revisão foi muito boa
    retorno: "Achar é ótimo. Mas tanta novidade no fim mostra que a história parou cedo demais."
  - texto: Que a história da doença ficou pela metade
    retorno: "Isso. Volte a ela e ligue os achados."
    certa: true
  - texto: Que a pessoa tem seis doenças
    retorno: "Pode até ter. O mais comum é um fio só ligando vários deles."
explica: "Um homem tratava uma gastrite. Só na revisão ele contou das **pernas inchadas**. As duas coisas juntas eram **cirrose**. História bem feita deixa pouco para a revisão achar."
:::

::: fim
titulo: A queixa era a consequência
desfecho: "A glicose do Seu Renato veio em 312 mg/dL. Em poucas semanas de tratamento, a sede e as noites no banheiro sumiram. A ereção, que trouxe ele até aqui, passou a ser tratada pela causa."
linhas:
  - "**Empurre todas as portas**, sempre na mesma ordem. Entre só na que se abrir."
  - "**Pergunte sem empurrar:** “o senhor sente falta de ar?”."
  - "**Escreva também o que ele nega.** É a régua da próxima consulta."
:::

::: resumo
linhas:
  - "**Avise** e siga sempre a mesma ordem, da cabeça aos pés."
  - "**Uma pergunta geral** por sistema. Veio um sim? Detalhe."
  - "**Escreva os sins e os nãos.**"
imagem: fig-03-1
:::

::: gaveta
titulo: Como fazer a revisão
resumo: Duas velocidades
passos:
  - "Avise: “vou perguntar do corpo inteiro”."
  - "Siga uma ordem fixa."
  - "**Rápida:** uma pergunta geral por sistema. “Como anda a sua digestão?”"
  - "Veio um não? Escreva e siga."
  - "**Lenta:** veio um sim? Descreva por inteiro, como na história."
  - "Veja se o achado se liga à doença de agora ou aponta outra."
blocos:
  - "manobra:Interrogatório sintomatológico"
  - "conceito:A pergunta que abre cada sistema"
  - "checklist:Interrogatório sintomatológico em 10 passos"
:::

::: gaveta
titulo: Roteiro da cabeça aos pés
resumo: O que perguntar em cada parte
pontos:
  - "**Geral:** febre, peso, cansaço, suor, calafrio."
  - "**Pele:** mancha, coceira, ferida, cabelo, unha."
  - "**Cabeça e pescoço:** visão, audição, garganta, rouquidão, caroço."
  - "**Tórax:** tosse, falta de ar, dor, palpitação, mama."
  - "**Abdome:** engolir, azia, dor, intestino, sangue."
  - "**Urina e genitais:** volume, cor, dor, corrimento, menstruação, ereção."
  - "**Sangue e hormônios:** palidez, roxos, sede, calor ou frio demais."
  - "**Juntas, músculos e vasos:** rigidez, inchaço, fraqueza, dor ao andar."
  - "**Nervos e emoções:** desmaio, memória, força, sono, tristeza."
blocos:
  - "tabela:Roteiro de varredura por segmento e sistema"
  - "conceito:Segmentos e sistemas, conciliados"
  - "ilustracao:fig-03-1"
:::

::: gaveta
titulo: O que escrever
resumo: "O que a pessoa tem e o que ela nega"
pontos:
  - "**Tem:** com lugar, tempo, intensidade, o que muda."
  - "**Nega:** pelo nome. “Nega tosse, catarro e falta de ar.”"
  - "“Sem alterações” não informa nada."
blocos:
  - "perola:1"
  - "pense:1"
:::

::: gaveta
titulo: Por que vale a pena
resumo: "A gastrite que era cirrose, a impotência que era diabetes"
pontos:
  - "A pessoa esquece, tem medo ou acha que não importa."
  - "Uma doença de um sistema aparece em outro."
  - "Se a história foi bem feita, a revisão acha pouco. E o pouco pode ser o principal."
blocos:
  - "conceito:O que a HDA não contou"
  - "entendimento:Por que a varredura vale a pena"
:::

::: gaveta
titulo: Aproveite para prevenir
resumo: Uma pergunta de prevenção por sistema
pontos:
  - "**Pele:** sol e protetor."
  - "**Olhos, boca:** último exame de vista, último dentista."
  - "**Mamas e colo do útero:** última mamografia, último preventivo."
  - "**Sexo:** preservativo."
  - "**Coluna e juntas:** peso, postura, movimento repetido."
blocos:
  - "conceito:Promoção da saúde dentro do interrogatório"
:::

::: gaveta
titulo: O que costuma enganar
resumo: Recitar em vez de perguntar
pontos:
  - "**Lista em voz corrida.** A pessoa nega tudo para acabar."
  - "**“Nada de intestino, né?”** já traz a resposta."
  - "**Achado sem detalhe:** “refere tontura”."
  - "**Palavra popular sem tradução:** gastura, reumatismo, fraqueza."
  - "**Repetir a história** que já foi contada."
blocos:
  - "conceito:A armadilha do interrogatório mecânico"
  - "conceito:Cinco erros que esvaziam a revisão"
  - "perola:2"
  - "relampago:1"
:::

::: gaveta
titulo: Quando a hipótese guia
resumo: O que muda com a experiência
nivel: completo
pontos:
  - "A primeira hipótese surge por volta de **28 segundos**. A certa leva uns **6 minutos**."
  - "Aprofunde onde as hipóteses se separam."
  - "**Muda a profundidade, nunca a cobertura.**"
blocos:
  - "conceito:Quando a hipótese passa a guiar a varredura"
:::

::: gaveta
titulo: "Completa ou dirigida?"
resumo: Um ponto em que os autores discordam
nivel: completo
pontos:
  - "**Aprendendo:** percorra tudo. É assim que se forma o repertório."
  - "**Com experiência:** passe por tudo, por cima, e aprofunde onde precisa."
blocos:
  - "conceito:Uma divergência que vale conhecer"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
