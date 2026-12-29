---
topico: anamnese/entrevista-clinica/antecedentes-e-habitos
revisao: pendente
minutos: 9
caso:
  titulo: "“Fuma?” “Não.”"
  texto: "Seu Geraldo, 64 anos, tem uma falta de ar que piora há meses. Você pergunta se ele fuma. Ele diz que não, e é verdade. A caneta já ia riscar o item."
  figura: esforco-sentado
---

::: conversa
titulo: Ele disse que não fuma. E agora?
paciente: Seu Geraldo
abre: "Não, não fumo."
turnos:
  - opcoes:
      - voce: "Que bom! E bebida?"
        paciente: "Só socialmente."
        retorno: "Ele disse a verdade sobre hoje. Você riscou o item sem perguntar sobre ontem."
      - voce: "E antes, já fumou?"
        paciente: "Já. Parei faz seis meses."
        retorno: "**Pergunte o passado junto com o presente.** Quase ninguém conta que já fumou se você não pedir."
        certa: true
      - voce: "Tem certeza?"
        paciente: "Estou dizendo que não fumo."
        retorno: "Virou interrogatório. Ele não mentiu: a pergunta é que só valia para hoje."
  - opcoes:
      - voce: "O senhor fumava muito ou fumava pouco?"
        paciente: "Normal."
        retorno: "“Normal”, para ele, pode ser um maço. Adjetivo não entra em conta nenhuma."
      - voce: "E por que não parou antes?"
        paciente: "Eu tentei. Não é fácil, não."
        retorno: "Soou como bronca. Dependência é doença, e ele vai medir as próximas respostas."
      - voce: "Quantos por dia, e por quantos anos?"
        paciente: "Um maço por dia. Uns trinta anos."
        retorno: "**Quanto e por quanto tempo.** Sem os dois números, o hábito não vira dado."
        certa: true
  - opcoes:
      - voce: "O que fez o senhor parar?"
        paciente: "A falta de ar. Eu já não subia a ladeira."
        retorno: "**O motivo de parar é uma pista.** A doença é mais velha do que ele contou."
        certa: true
      - voce: "Parabéns por ter parado! Foi a melhor decisão."
        paciente: "Obrigado."
        retorno: "Vale dizer, e ele merece. Mas a pista está no motivo, e essa pergunta ficou de fora."
explica: "Trinta anos de cigarro estavam a **uma pergunta** de distância. O “não” dele valia só para hoje."
:::

::: pergunta
titulo: "Um maço por dia, durante 30 anos. Qual é a carga de cigarro dele?"
opcoes:
  - texto: 600 anos-maço
    retorno: "Aqui você contou cigarros. A unidade é o **maço**: 20 cigarros valem 1."
  - texto: 30 anos-maço
    retorno: "Isso. **Maços por dia vezes anos.**"
    certa: true
  - texto: "1,5 ano-maço"
    retorno: "Você dividiu por 20 uma conta que já estava em maços."
explica: "Se a pessoa contar em cigarros, divida por 20 antes: 10 cigarros são meio maço. Escreva o número **com a unidade**."
:::

::: pergunta
titulo: Quem fumou mais?
opcoes:
  - texto: "10 cigarros por dia, por 40 anos"
    retorno: "Meio maço vezes 40: **20**. O tempo longo engana."
  - texto: "6 cigarros de palha por dia, por 25 anos"
    retorno: "Seis de palha valem um maço: **25**. Muita gente esquece de contar a palha."
  - texto: "30 cigarros por dia, por 20 anos"
    retorno: "Isso. Um maço e meio vezes 20: **30**."
    certa: true
explica: "O número muda a suspeita. Quase todo mundo com **DPOC** por cigarro fumou **20 anos-maço ou mais**. Com 5, procure outra causa para a falta de ar."
:::

::: conversa
titulo: E a bebida?
paciente: Seu Geraldo
abre: "Bebo socialmente."
turnos:
  - opcoes:
      - voce: "Ah, então é só socialmente. Isso não faz mal."
        paciente: "É, só com os amigos."
        retorno: "Cada pessoa tem o seu “socialmente”. Você aprovou um número que ninguém disse."
      - voce: "O senhor é alcoólatra?"
        paciente: "Que é isso? Claro que não."
        retorno: "Rótulo assusta. Daqui para a frente, ele vai diminuir tudo."
      - voce: "O que o senhor bebe, e em quantos dias?"
        paciente: "Cerveja. Sexta e sábado."
        retorno: "**O quê e com que frequência.** “Socialmente” virou dois dias por semana."
        certa: true
  - opcoes:
      - voce: "E no dia em que bebe mais, são quantas?"
        paciente: "No sábado, umas oito latas."
        retorno: "**O máximo em um dia.** É a pergunta que traz o número que faltava."
        certa: true
      - voce: "E são poucas, umas duas latinhas por dia?"
        paciente: "É, por aí."
        retorno: "Você ofereceu um número bonito, e ele aceitou."
  - opcoes:
      - voce: "O senhor precisa parar com isso, ainda mais com falta de ar."
        paciente: "(Cruza os braços.) Eu vim pela falta de ar."
        retorno: "O conselho chegou antes da história. Ele escuta melhor quando sente que foi ouvido."
      - voce: "Alguém já criticou o senhor por beber?"
        paciente: "Minha filha. Fico bravo na hora. Depois me sinto culpado."
        retorno: "**Sem julgar.** E ele respondeu a duas perguntas do **CAGE**: a crítica que irrita e a culpa."
        certa: true
explica: "Pergunte **quanto**, não se bebe. Cinco doses ou mais em uma mesma ocasião, para homens, já é beber demais. Para mulheres, quatro."
:::

::: pergunta
titulo: "Dois “sim” nas quatro perguntas do CAGE. O que isso quer dizer?"
texto: "As quatro: já quis **diminuir**? Ficou **bravo** com críticas? Sentiu **culpa**? Bebeu **ao acordar**?"
opcoes:
  - texto: "Nada ainda: só preocupa com quatro"
    retorno: "O corte é **dois**. Esperar os quatro deixa muita gente para trás."
  - texto: Dependência confirmada
    retorno: "O CAGE levanta a suspeita, não fecha o diagnóstico. Falta saber o que a bebida faz na vida dele."
  - texto: "Suspeita forte: aprofunde a conversa"
    retorno: "Isso. Dois já acendem a luz."
    certa: true
explica: "Dois “sim” acham cerca de **3 em cada 4** pessoas com dependência. Mas zero não afasta: quem esconde responde não para tudo."
:::

::: toque
titulo: "Peça a sacola, não a lista"
texto: "Ele trouxe tudo o que tem em casa. Toque no que mostra se ele **toma mesmo** o que foi receitado."
figura: sacola-de-remedios
alvo: { x0: 0.41, y0: 0.44, x1: 0.585, y1: 0.645 }
zonas:
  - { x0: 0.54, y0: 0.6, x1: 0.64, y1: 0.71, texto: "O colírio quase ninguém chama de remédio, e alguns fecham os brônquios. Anote. Mas ele não mostra quantas gotas foram usadas." }
  - { x0: 0.59, y0: 0.41, x1: 0.66, y1: 0.56, texto: "Gotas também contam. Pergunte o que é e para quê. Só que o vidro não diz se ele toma todo dia." }
  - { x0: 0.71, y0: 0.52, x1: 0.785, y1: 0.68, texto: "Uma bombinha! Quem receitou, e como ele usa? Vale perguntar. Mas daqui não dá para contar as doses." }
  - { x0: 0.7, y0: 0.39, x1: 0.86, y1: 0.58, texto: "Chá também entra na ficha: pode atrapalhar o que você vai receitar. Mas procure o que dá para contar." }
  - { x0: 0.18, y0: 0.37, x1: 0.4, y1: 0.62, texto: "A caixa mostra o que foi receitado. Se ele toma, é outra história." }
  - { x0: 0.63, y0: 0.23, x1: 0.77, y1: 0.46, texto: "A caixa mostra o que foi receitado. Se ele toma, é outra história." }
  - { x0: 0.26, y0: 0.02, x1: 0.64, y1: 0.46, texto: "Pedir a sacola já foi uma ótima ideia. Agora olhe o que saiu de dentro dela." }
perto: "Procure alguma coisa em que dê para **contar** o que já foi usado."
explica: "**As cartelas.** Veja quando foram compradas e conte o que sobrou. Sobrou muito? Pergunte sem bronca: “em quantos dias da semana o senhor esquece?”. O que ele toma de verdade também é um dado."
:::

::: conversa
titulo: "“Sou alérgico a dipirona”"
paciente: Seu Geraldo
abre: "Ah, e eu sou alérgico a dipirona."
turnos:
  - opcoes:
      - voce: "(Anota em vermelho: alérgico a dipirona.)"
        paciente: "Isso. Está anotado em todo lugar."
        retorno: "É um carimbo sem história. Ele pode passar décadas sem um remédio que talvez possa tomar."
      - voce: "O que aconteceu quando o senhor tomou?"
        paciente: "Não sei direito. Foi numa internação, faz vinte anos."
        retorno: "**Procure a ligação:** o que sentiu e quanto tempo depois de tomar."
        certa: true
      - voce: "Isso é muito raro. Pode tomar."
        paciente: "Eu, hein. Não tomo, não."
        retorno: "Pode ser rara, e pode ser grave. Descartar sem perguntar é tão arriscado quanto aceitar."
  - opcoes:
      - voce: "Se o senhor não lembra, então não foi alergia."
        paciente: "Se você diz..."
        retorno: "Não lembrar não é prova de nada. O risco pode ser real."
      - voce: "Teve mancha na pele, inchaço, falta de ar?"
        paciente: "Não lembro. Só sei que ficou anotado."
        retorno: "Você procurou os sinais de uma alergia de verdade. “Não lembro” também é resposta."
        certa: true
explica: "Escreva assim: **“relato de alergia a dipirona há 20 anos, reação desconhecida, inconclusivo”**. Protege hoje e deixa a porta aberta para esclarecer."
:::

::: ordena
titulo: Falar de sexo sem constranger
texto: "Qual assunto vem primeiro?"
itens:
  - texto: "Outros assuntos, até a pessoa ficar à vontade"
  - texto: Infância e adolescência
    cedo: "Ainda não. Vocês mal começaram a conversar."
  - texto: Idade da primeira relação
    cedo: "Assim, de repente, assusta. Chegue pela linha da vida."
  - texto: "“Com quem você mora?”"
    cedo: "Quase. Falta terminar a parte que ficou no passado."
  - texto: Parceiros e proteção
    cedo: "É a parte mais íntima. Ela vem por último."
explica: "“Com quem você mora?” deixa a pessoa contar quem ela ama, **sem você presumir**. Pergunta feita com naturalidade recebe resposta tranquila."
:::

::: toque
titulo: "Outro paciente: 46 anos, sem queixa. Olhe a família dele"
texto: "Quadrado é homem, círculo é mulher, risco é quem já morreu. Toque no lado que preocupa."
figura: heredograma
figuraDepois: heredograma-coracao
alvo: { x0: 0, y0: 0, x1: 0.335, y1: 0.63 }
zonas:
  - { x0: 0.335, y0: 0, x1: 0.5, y1: 0.3, texto: "Esta avó tem 88 anos e está bem. Procure quem morreu cedo." }
  - { x0: 0.53, y0: 0, x1: 0.74, y1: 0.3, texto: "Morreu cedo, mas em um acidente. Isso não passa de pai para filho." }
  - { x0: 0.74, y0: 0, x1: 1, y1: 0.3, texto: "AVC aos 84 anos. Nessa idade, pesa bem menos na conta dele." }
  - { x0: 0.6, y0: 0.32, x1: 0.92, y1: 0.63, texto: "A pressão alta da mãe conta. Mas existe um lado da família que assusta mais." }
  - { x0: 0.08, y0: 0.67, x1: 0.37, y1: 1, texto: "A irmã está bem aos 50. Suba uma geração." }
  - { x0: 0.37, y0: 0.67, x1: 0.62, y1: 1, texto: "Este é ele, sem sentir nada. A pista está em quem veio antes." }
  - { x0: 0.62, y0: 0.67, x1: 0.95, y1: 1, texto: "O colesterol do irmão é mais uma pista. De que lado ele vem?" }
perto: "Compare a **causa** e a **idade** de cada morte."
explica: "**O lado do pai:** morte súbita aos 49, infarto aos 52. “Meu pai morreu do coração” não contaria isso. Pergunte **de quê** e **com que idade**. Infarto antes dos 55 no pai ou no irmão, ou antes dos 65 na mãe ou na irmã, já conta como precoce. Este homem precisa medir pressão, colesterol e glicose agora."
:::

::: conversa
titulo: De volta ao Seu Geraldo. Em que ele trabalha?
paciente: Seu Geraldo
abre: "Sou motorista."
turnos:
  - opcoes:
      - voce: "Motorista? Então o senhor passa o dia sentado."
        paciente: "É, passo."
        retorno: "Você imaginou o trabalho em vez de perguntar."
      - voce: "Motorista de quê? O que o senhor carrega?"
        paciente: "Entulho de demolição. Vivo branco de pó."
        retorno: "**Profissão é rótulo.** O que adoece é o que ele respira, carrega e faz."
        certa: true
      - voce: "(Anota: motorista.)"
        paciente: "(Espera a próxima pergunta.)"
        retorno: "“Motorista” não fala do pó. Falta perguntar o que vai dentro do caminhão."
  - opcoes:
      - voce: "E antes disso, trabalhou em quê?"
        paciente: "Em pedreira, quebrando pedra. Doze anos."
        retorno: "**Os trabalhos antigos também.** O pó de pedra aparece no pulmão décadas depois."
        certa: true
      - voce: "E há quanto tempo o senhor dirige caminhão?"
        paciente: "Vinte e dois anos."
        retorno: "Dado bom, mas ainda do trabalho atual. A exposição que importa costuma estar no passado."
  - opcoes:
      - voce: "A empresa dava máscara? E vocês usavam?"
        paciente: "Dava. Ninguém usava."
        retorno: "Vale para prevenir. Mas outra pergunta mostra se o pó já fez estrago."
      - voce: "Algum colega ficou com a mesma falta de ar?"
        paciente: "Dois. Um deles já usa oxigênio."
        retorno: "Às vezes, só esta pergunta já dá o diagnóstico."
        certa: true
explica: "Cigarro e pó de pedra se somam no mesmo pulmão. Quem para em “motorista” perde metade da causa."
:::

::: pergunta
titulo: "Junte tudo: 30 anos-maço, pó de pedra e falta de ar que só piora. O que você faz?"
opcoes:
  - texto: Começo uma bombinha e revejo em seis meses
    retorno: "Pode até aliviar. Mas você trataria o provável sem olhar para o perigoso."
  - texto: Peço espirometria e imagem do tórax
    retorno: "Isso. Uma mede o ar que sai. A outra procura o que não pode passar."
    certa: true
  - texto: Peço que volte se piorar
    retorno: "Ele já piorou. Foi por isso que largou o cigarro."
explica: "**DPOC, silicose e câncer de pulmão** cabem na mesma história. A espirometria mostra a obstrução. A imagem procura o resto. E falta perguntar: tossiu sangue? Emagreceu?"
:::

::: pergunta
titulo: "Você vai receitar uma bombinha de uso diário. O que pergunta antes?"
opcoes:
  - texto: "“O senhor entendeu a receita?”"
    retorno: "Vale perguntar. Mas ele pode entender tudo e não ter como comprar."
  - texto: "“O senhor consegue comprar ou retirar no posto?”"
    retorno: "Isso. É pergunta de anamnese, não é indelicadeza."
    certa: true
  - texto: "Nada: o posto dá todos os remédios"
    retorno: "Nem todos, nem sempre. Pergunte e mostre onde ele retira."
explica: "**Plano que a pessoa não pode cumprir não é plano.** Não ter como comprar está entre as causas mais comuns de abandono. Por isso casa, renda, estudo e quem ajuda também entram na história."
:::

::: fim
titulo: Uma pergunta valeu trinta anos
desfecho: "A espirometria mostrou DPOC. A tomografia não achou tumor, mas mostrou marcas antigas do pó de pedra. Seu Geraldo segue sem fumar, faz reabilitação e retira a bombinha no posto."
linhas:
  - "**O “não” é sobre hoje.** Pergunte: “e antes?”."
  - "**Hábito precisa de número:** quanto, por quanto tempo."
  - "**Família:** de quê e com que idade. **Trabalho:** o que respirou, desde o primeiro."
:::

::: resumo
linhas:
  - "**Cigarro:** maços por dia vezes anos. De 20 para cima, pense em DPOC."
  - "**Bebida:** o quê, quantos dias, e o máximo em um dia."
  - "**Família:** de quê e com que idade. **Trabalho:** o que respirou."
imagem: antecedentes-e-habitos-1
:::

::: gaveta
titulo: Roteiro completo
resumo: "O que perguntar, em ordem"
passos:
  - "**Vida:** nascimento, desenvolvimento, puberdade, vida sexual, menopausa."
  - "**Doenças:** infância e vida adulta."
  - "**Alergias, cirurgias, traumas, transfusões.**"
  - "**Gestações e vacinas.**"
  - "**Remédios em uso**, até os que ele não chama de remédio."
  - "**Família:** quem, de quê, com que idade."
  - "**Hábitos:** comida, exercício, cigarro, bebida, drogas."
  - "**Trabalho:** o de hoje e os antigos."
  - "**Casa, renda, estudo e apoio.**"
blocos:
  - "conceito:O contexto em que a doença aconteceu"
  - "manobra:Antecedentes, hábitos e história social"
  - "checklist:Antecedentes e hábitos em 10 passos"
:::

::: gaveta
titulo: Cigarro
resumo: "A conta, a palha e o limite de 20"
pontos:
  - "**Conta:** cigarros por dia, divididos por 20, vezes os anos."
  - "**Palha:** 6 valem 1 maço."
  - "**20 anos-maço ou mais:** pense em DPOC."
  - "**Pergunte também:** quando parou, por quê e quem fuma em casa."
blocos:
  - "conceito:Tabagismo: a carga tabágica"
  - "pense:1"
:::

::: gaveta
titulo: Bebida
resumo: "Quantidade, ocasião única e CAGE"
pontos:
  - "**O quê, quanto, em quantos dias, há quantos anos.**"
  - "**Em uma ocasião:** 5 doses para homens, 4 para mulheres."
  - "**CAGE:** quis diminuir, irritou-se com críticas, sentiu culpa, bebeu ao acordar."
  - "**Dois “sim”:** suspeita forte. **Zero** não afasta."
blocos:
  - "conceito:Álcool: quantificar sem julgar"
:::

::: gaveta
titulo: O que anotar de cada hábito
resumo: E quando o “não” não é toda a verdade
pontos:
  - "Pergunte **quanto**, não **se**."
  - "Pergunte o **passado** junto com o presente."
  - "Resposta curta demais? Anote como veio e **volte ao assunto** em outra consulta."
blocos:
  - "tabela:O que registrar em cada hábito"
  - "conceito:Quando a resposta não é a verdade"
:::

::: gaveta
titulo: Remédios em uso
resumo: "Peça a sacola, não a lista"
pontos:
  - "“Me mostra o que a senhora tomou hoje?”"
  - "**O que quase ninguém conta:** colírio, bombinha, chá, anticoncepcional, analgésico."
  - "**Cartela pela metade:** ele não está tomando."
  - "Anote para quê, desde quando e quem receitou."
imagem: fig-04-1
blocos:
  - "conceito:Medicamentos em uso: um item de registro"
  - "ilustracao:fig-04-1"
:::

::: gaveta
titulo: "Doenças, cirurgias e alergias"
resumo: O que levantar e como escrever
pontos:
  - "**Não sabe o nome da doença?** Pergunte o que sentiu: ficou amarelo? teve febre longa?"
  - "**Alergia:** a quê, o que sentiu, quanto tempo depois."
  - "Não lembra? Escreva **inconclusivo**."
  - "**Cirurgia:** motivo, data e lugar."
blocos:
  - "conceito:O que se levanta, e como"
  - "relampago:1"
:::

::: gaveta
titulo: Família
resumo: De quê e com que idade
pontos:
  - "Pais, irmãos e filhos primeiro. Depois avós, tios e primos."
  - "**Quem morreu:** de quê e com que idade."
  - "**Pergunte pelo nome:** pressão, diabetes, câncer, infarto, AVC, colesterol, tuberculose."
  - "**Desenhe:** quadrado homem, círculo mulher, risco quem morreu."
blocos:
  - "conceito:A carga que veio de casa"
  - "ilustracao:antecedentes-e-habitos-1"
:::

::: gaveta
titulo: Trabalho
resumo: O que a pessoa faz e respira
pontos:
  - "**O que faz de verdade?** Com que produto, em que lugar, por quantas horas."
  - "**E antes disso?** O pó de pedra aparece décadas depois."
  - "**Algum colega tem a mesma coisa?**"
  - "**Melhora nas férias?** O ambiente pode piorar uma asma que já existia."
blocos:
  - "conceito:História ocupacional dirigida"
:::

::: gaveta
titulo: "Casa, renda e apoio"
resumo: O que decide se o tratamento acontece
pontos:
  - "**Casa:** água, esgoto, animais, parede de barro."
  - "**Dinheiro:** consegue comprar o que você receitou?"
  - "**Estudo:** escolha as palavras que ele entende."
  - "**Apoio:** quem ajuda, com quem mora, se há violência."
blocos:
  - "conceito:Onde a pessoa mora, com quem e com o quê"
  - "perola:2"
:::

::: gaveta
titulo: Vida sexual e desenvolvimento
resumo: Como perguntar sem constranger
passos:
  - "Converse antes sobre outros assuntos."
  - "Comece pela infância e pela adolescência."
  - "Pergunte a idade da primeira relação."
  - "“Com quem você mora?”"
  - "Só então, parceiros e proteção."
blocos:
  - "entendimento:Como abordar a sexualidade sem constranger ninguém"
  - "conceito:Gestação, desenvolvimento e vida sexual"
:::

::: gaveta
titulo: O que costuma enganar
resumo: Cinco erros comuns
pontos:
  - "**“Tabagista”**, sem número."
  - "**Parar no nome da profissão.**"
  - "**Achar que a lista de remédios está completa.**"
  - "**Alergia sem história.**"
  - "**Tom de delegacia.** Quem se sente julgado esconde."
blocos:
  - "conceito:Cinco erros que empobrecem esta parte da anamnese"
  - "perola:1"
:::

::: gaveta
titulo: Comida e exercício
resumo: "Tipo, frequência e há quanto tempo"
nivel: completo
pontos:
  - "**Comida:** o que come em um dia comum, quantas refeições, quanta água, quanto ultraprocessado."
  - "**Exercício:** qual, quantas vezes, quanto dura, há quanto tempo."
  - "**Sentado:** quantas horas por dia."
blocos:
  - "conceito:Alimentação e atividade física"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
