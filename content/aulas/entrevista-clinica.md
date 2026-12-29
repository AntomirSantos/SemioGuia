---
topico: anamnese/entrevista-clinica/a-entrevista-clinica
revisao: pendente
minutos: 8
caso:
  titulo: "“Tem uma coisa, mas nem sei se é daqui”"
  texto: "Dona Cecília, 66 anos, veio renovar a receita da pressão. Se você conduzir bem a conversa, ela vai dizer essa frase no fim. Se não, ela pega a receita e vai embora."
  figura: senhora-olhos-baixos
---

::: conversa
titulo: Ela entrou e sentou. Como você começa?
texto: Escolha o que dizer e veja o que ela responde.
paciente: Dona Cecília
turnos:
  - opcoes:
      - voce: "A senhora veio por causa da pressão, não é?"
        paciente: "É, foi isso."
        retorno: "Você perguntou e respondeu. Ela só concordou, por educação, e o motivo dela ficou de fora."
      - voce: "O que trouxe a senhora aqui hoje?"
        paciente: "Vim renovar a receita. E, já que estou aqui, queria contar umas coisas."
        retorno: "**Pergunta aberta:** ela escolhe por onde começar."
        certa: true
      - voce: "Dor no peito? Falta de ar? Tontura?"
        paciente: "Não. Não. Não."
        retorno: "Três perguntas, três nãos. Assim você só fica sabendo do que pensou em perguntar."
explica: "Comece por uma pergunta **larga**, que não aponta para nenhuma resposta. As perguntas certeiras vêm depois, quando a história dela acabar."
:::

::: escuta
titulo: Agora ela vai contar
texto: Interrompa quando achar que já dá para perguntar.
figura: senhora-olhos-baixos
paciente: Dona Cecília
segundos: 30
falas:
  - aos: 0
    texto: "A receita acabou na sexta. Vim de carona com a vizinha."
  - aos: 5
    texto: "Ela faz fisioterapia aqui do lado, coitada, por causa do joelho."
  - aos: 10
    texto: "O remédio eu tomo certinho, todo dia, depois do café."
  - aos: 15
    texto: "(Ela para de falar e olha para as mãos.)"
  - aos: 21
    texto: "É que eu não durmo mais. Fico pensando na minha irmã."
    chave: true
  - aos: 26
    texto: "Faz um ano que ela morreu."
media: { nome: "Média medida em 74 consultas", segundos: 18 }
interrompeu: "Ela ainda ia dizer o mais importante. Veio **depois do silêncio**, quando a fala parecia ter acabado."
esperou: "Você segurou o silêncio. Foi ele que trouxe o mais importante."
explica: "A vizinha, o joelho, o café: parecia conversa à toa. Na primeira pausa, dá vontade de falar. **Espere.** Os 18 segundos são o tempo medido, não o recomendado."
:::

::: pergunta
titulo: "Só com a conversa, antes de encostar no paciente: quantos diagnósticos já estão prontos?"
opcoes:
  - texto: Cerca de 1 em cada 10
    retorno: "Isso é mais ou menos o que o exame físico acrescenta, depois da conversa."
  - texto: Cerca de 1 em cada 3
    retorno: "É mais do que isso, até no estudo mais exigente."
  - texto: Mais da metade
    retorno: "Isso. De 56% a 85%, conforme o estudo."
    certa: true
explica: "Nenhum aparelho do hospital rende tanto. Quem conduz mal a conversa perde a maior parte do que a consulta tinha a oferecer."
barras:
  - { nome: "Prontos só com a história", de: 56, ate: 85 }
  - { nome: "O que o exame físico acrescenta", de: 8, ate: 17 }
:::

::: pergunta
titulo: Qual destas perguntas já traz a resposta dentro?
opcoes:
  - texto: "“Como é essa dor?”"
    retorno: "Esta é **aberta**. Ela responde com as palavras dela e mostra o que acha importante."
  - texto: "“A dor aparece quando a senhora caminha?”"
    retorno: "Esta é **dirigida**. Pede um dado que faltou e aceita um sim ou um não."
  - texto: "“Como está a sua falta de ar hoje?”"
    retorno: "Isso. Ela nunca falou em falta de ar."
    certa: true
explica: "É uma pergunta **indutora** disfarçada: já parte do princípio de que a falta de ar existe. O certo é o mais simples: “a senhora sente falta de ar?”. **Aberta primeiro, dirigida depois, indutora nunca.**"
:::

::: conversa
titulo: Ela falou da irmã. Continue
paciente: Dona Cecília
abre: "Desde que ela morreu, eu ando com uma gastura."
turnos:
  - opcoes:
      - voce: "Gastura? Deve ser gastrite."
        paciente: "Será? Eu nem sinto dor."
        retorno: "Você traduziu antes de entender. Gastura pode ser azia, enjoo, fraqueza ou aflição."
      - voce: "É uma queimação depois de comer, que sobe até a garganta?"
        paciente: "É... pode ser."
        retorno: "Ela aceitou a sua palavra para não discordar. “Pode ser” quase nunca é um dado."
      - voce: "Como é essa gastura? Me conte do seu jeito."
        paciente: "É um nó na garganta. Vem quando eu deito e penso nela. (Os olhos enchem de lágrimas.)"
        retorno: "**Esclarecimento:** antes de traduzir a palavra, peça que ela explique."
        certa: true
  - opcoes:
      - voce: "(Espera em silêncio, sem mexer no papel.)"
        paciente: "Ela descobriu tarde. Escondeu de todo mundo até o fim."
        retorno: "**Silêncio:** quem se emociona precisa de tempo, não de pergunta."
        certa: true
      - voce: "Não chore, isso passa."
        paciente: "(Enxuga o rosto.) Desculpe. E a receita?"
        retorno: "Você quis consolar e fechou a porta. Ela entendeu que ali não era lugar de chorar."
      - voce: "E a pressão, a senhora tem medido em casa direitinho?"
        paciente: "Tenho. Está boa."
        retorno: "Mudar de assunto alivia você, não ela. O que ela ia contar ficou para trás."
  - opcoes:
      - voce: "Por que ela não procurou um médico?"
        paciente: "Não sei. Isso não era comigo."
        retorno: "“Por que não” soa como cobrança. Ela se defendeu, e a conversa esfriou."
      - voce: "Escondeu de todo mundo..."
        paciente: "É. E hoje eu entendo por que ela fez isso."
        retorno: "**Reafirmação:** devolver as palavras dela mostra que você ouviu e puxa o resto."
        certa: true
      - voce: "Qual era a doença?"
        paciente: "Câncer."
        retorno: "Você vai precisar desse dado. Mas ela estava contando, e a pergunta fechada cortou o fio."
explica: "Repare: você quase não falou. Outras três técnicas completam o conjunto. **Facilitação:** “e depois?”, um aceno. **Apoio:** “eu imagino o quanto foi difícil”. **Confronto:** “a senhora diz que está bem, mas parece triste”."
:::

::: pergunta
titulo: "Duas consultas com as mesmas perguntas. Em qual delas o paciente conta mais?"
opcoes:
  - texto: Com a tela no meio
    figura: consulta-com-tela
    retorno: "Ninguém saiu do lugar, mas o olhar do médico saiu. Repare no paciente: ele já desistiu de contar."
  - texto: Sem nada no meio
    figura: consulta-sem-barreira
    retorno: "Isso. Cadeiras iguais e olhos na mesma altura."
    certa: true
explica: "O seu corpo fala antes da primeira pergunta. Anote pouco e volte a olhar. No leito, sente-se: na altura dos olhos, quem está deitado se sente menos vulnerável."
:::

::: conversa
titulo: A filha entra no meio da consulta
texto: "Você pergunta à Dona Cecília como ela tem dormido. A filha responde na frente: “Dorme a noite inteira, sim”."
paciente: Dona Cecília
turnos:
  - opcoes:
      - voce: "(Anota: dorme bem.)"
        paciente: "(Olha para a filha e não diz nada.)"
        retorno: "Você registrou a versão da filha com o nome da mãe. E ela acabou de contar que não dorme."
      - voce: "Entendi. E para a senhora, como têm sido as noites?"
        paciente: "Deitar, eu deito cedo. Dormir, eu não durmo."
        retorno: "**A pergunta volta para quem é dela.** Primeiro a paciente, depois a filha, as duas na sala."
        certa: true
      - voce: "Filha, preciso que a senhora espere lá fora enquanto conversamos."
        paciente: "Não precisa, deixa ela ficar."
        retorno: "A filha também sabe coisas que ajudam. Ouça as duas agora e garanta um momento a sós depois."
  - opcoes:
      - voce: "Dona Cecília, a senhora prefere que a sua filha espere lá fora?"
        paciente: "Não, imagine. Pode ficar."
        retorno: "Com a filha ouvindo, quase ninguém diz que sim. Não deixe esse pedido nas costas dela."
      - voce: "Eu sempre converso uns minutos a sós com cada paciente."
        paciente: "(A filha sai. Dona Cecília solta os ombros.)"
        retorno: "**Um momento a sós**, como rotina sua, sem acusar ninguém."
        certa: true
explica: "O acompanhante é ouvido e levado a sério, mas não ocupa o lugar do paciente. Violência, sexo e drogas não aparecem na frente dele. Para o exame, ela escolhe se quer a filha por perto. E anote sempre **quem contou a história**."
:::

::: ordena
titulo: Ponha a entrevista em ordem
texto: Toque no que vem primeiro.
itens:
  - texto: Cumprimentar pelo nome e dizer o seu
  - texto: Fazer uma pergunta larga e deixar contar
    cedo: "Antes disso, ela precisa saber quem você é."
  - texto: Perguntar só o que faltou
    cedo: "Se você afunila agora, nunca descobre o que ela contaria sem ajuda."
  - texto: "Devolver a história: “entendi bem?”"
    cedo: "Ainda falta história para devolver. Primeiro, complete o que ficou vago."
  - texto: Perguntar se ficou algo de fora
    cedo: "Esta é a última porta. Ela só se abre para quem já se sentiu ouvido."
explica: "**Abra, ouça, afunile, devolva.** Doença aguda com poucos sintomas pede cerca de 10 minutos. Doença longa e variada pede de 30 a 60."
:::

::: pergunta
titulo: "Outro paciente: homem de 50 anos, dor no peito agora, suando frio. A conversa muda?"
opcoes:
  - texto: "Não: pergunta larga, e deixo contar"
    retorno: "Serve para quase todos. Aqui, porém, cada minuto a mais custa músculo do coração."
  - texto: "Sim: perguntas curtas e diretas, enquanto já trato"
    retorno: "Isso. Na emergência, a ordem se inverte."
    certa: true
  - texto: "Sim: trato primeiro e só pergunto quando ele melhorar"
    retorno: "Faltariam dados que mudam o tratamento: a hora em que começou, as alergias, os remédios em uso."
explica: "Quando a vida está em jogo, a pergunta **dirigida** vem primeiro. A história completa espera o paciente estabilizar. Ela espera, mas não some: volte a ela depois."
:::

::: conversa
titulo: Fim da consulta. A sala de espera está cheia
texto: Você acabou de contar à Dona Cecília a história que entendeu. Faltam três frases suas.
paciente: Dona Cecília
turnos:
  - opcoes:
      - voce: "A senhora entendeu tudo?"
        paciente: "Entendi, entendi. (Pega a bolsa.)"
        retorno: "Assim, quem está em prova é ela. Quase todo mundo responde que sim."
      - voce: "Então é isso. Aqui está a sua receita, até a próxima."
        paciente: "Fique com Deus. (Vai embora.)"
        retorno: "A consulta acabou, e você nunca vai saber que faltava uma frase."
      - voce: "Eu entendi bem? Ficou faltando alguma coisa?"
        paciente: "(Baixa os olhos.) Tem uma coisa. Mas nem sei se é daqui."
        retorno: "**Resumo de checagem:** a dúvida é sua, e a porta continua aberta."
        certa: true
  - opcoes:
      - voce: "(Solta a caneta e se vira para ela.) Pode falar. É daqui, sim."
        paciente: "Achei um caroço no seio. Faz quatro meses."
        retorno: "**Agenda oculta:** o motivo real da consulta, que só aparece quando há confiança."
        certa: true
      - voce: "Traga esse assunto na próxima consulta."
        paciente: "(Guarda a receita na bolsa.) Está bem."
        retorno: "Assuntos assim raramente sobrevivem a um “traga na próxima”. Ela usou toda a coragem que tinha."
      - voce: "É sobre dinheiro? Problema em casa?"
        paciente: "Não, não. Deixa para lá."
        retorno: "Adivinhar tira dela a vez de falar. Diga só que ela pode, e espere."
  - opcoes:
      - voce: "Fique tranquila, na maioria das vezes não é nada."
        paciente: "Tomara. Então eu já vou."
        retorno: "Você prometeu o que ainda não sabe. E deu a ela um motivo para não examinar."
      - voce: "Que bom que a senhora me contou. Vamos examinar agora."
        paciente: "(Respira fundo.) Eu estava com tanto medo."
        retorno: "**Apoio:** acolhe o medo sem prometer resultado."
        certa: true
      - voce: "Quatro meses? Por que a senhora esperou tanto?"
        paciente: "(Chora.) Eu sabia que não devia ter falado."
        retorno: "Ela já se culpa. A pergunta virou bronca, e a porta se fechou."
explica: "O motivo real costuma chegar na despedida. Os mais comuns são sexualidade, drogas, violência em casa, dinheiro, medo da morte e saúde mental. **Não adie.**"
:::

::: fim
titulo: O motivo da consulta chegou na saída
desfecho: "Havia um nódulo duro na mama esquerda. Dona Cecília saiu com mamografia e ultrassom marcados com prioridade, e voltou com a filha para saber o resultado. A receita da pressão era só o bilhete de entrada."
linhas:
  - "**Abra largo e espere.** O importante costuma vir depois do silêncio."
  - "**Aberta** primeiro, **dirigida** depois, **indutora** nunca."
  - "**Devolva a história** e pergunte o que faltou. É ali que o motivo real aparece."
:::

::: resumo
linhas:
  - "**Abra largo** e deixe contar, por mais de 18 segundos."
  - "**Aberta** primeiro, **dirigida** depois, **indutora** nunca."
  - "**Feche devolvendo a história:** “entendi bem? falta alguma coisa?”"
imagem: a-entrevista-clinica-1
:::

::: gaveta
titulo: Do começo ao fim
resumo: Os passos da entrevista
passos:
  - "Chame pelo nome, diga o seu e pergunte sobre o acompanhante."
  - "Abra largo: “o que trouxe a senhora aqui hoje?”"
  - "Deixe contar. Sustente com um aceno, um “e depois?”."
  - "Só no fim da fala, pergunte o que faltou."
  - "Confirme o sentido de cada palavra popular."
  - "Resuma em voz alta e peça correção."
  - "Pergunte se ficou algo de fora."
blocos:
  - "manobra:Condução da entrevista clínica"
  - "ilustracao:a-entrevista-clinica-1"
  - "checklist:Entrevista clínica em 10 passos"
:::

::: gaveta
titulo: Como perguntar
resumo: "Aberta, dirigida e indutora"
pontos:
  - "**Aberta:** “como é essa dor?”. Para começar."
  - "**Dirigida:** “ela aparece quando o senhor caminha?”. Para completar."
  - "**Indutora:** “ela aperta, não é?”. Não use."
  - "**Disfarçada:** “como está a sua falta de ar?”. Também induz."
blocos:
  - "conceito:Abertas primeiro, dirigidas depois"
  - "tabela:A mesma informação, três formas de pedir"
:::

::: gaveta
titulo: As seis técnicas
resumo: Qual usar em cada hora
pontos:
  - "**Silêncio:** ele se emocionou ou organiza as ideias. Ruim com quem fala demais."
  - "**Facilitação:** “continue”, um aceno. A fala perdeu o fio."
  - "**Esclarecimento:** “como é essa tontura?”. A palavra tem vários sentidos."
  - "**Reafirmação:** repita as palavras importantes dele."
  - "**Apoio:** “eu compreendo”. Sem prometer resultado."
  - "**Confronto:** “o senhor parece irritado”. Pouco e com cuidado."
blocos:
  - "conceito:As técnicas da entrevista"
  - "tabela:As manobras da entrevista, uma a uma"
  - "perola:2"
  - "pense:1"
:::

::: gaveta
titulo: Como fechar
resumo: Resumo de checagem e agenda oculta
pontos:
  - "Conte a história que você entendeu: “entendi bem?”."
  - "Pergunte: “falta alguma coisa?”. E espere."
  - "“Será que eu fui claro?” é melhor do que “o senhor entendeu?”."
  - "**Se vier um assunto difícil na saída, não adie.**"
blocos:
  - "conceito:O resumo de checagem"
  - "relampago:1"
:::

::: gaveta
titulo: Antes da primeira pergunta
resumo: Acolher também é técnica
pontos:
  - "Chame pelo **nome**. Se a pessoa usa nome social, é esse o nome."
  - "**Senhor ou senhora**, nunca “vovô” ou “vozinha”."
  - "Receba de pé. No leito, sente-se."
  - "Nada entre vocês: nem mesa, nem tela."
imagem: fig-01-1
blocos:
  - "conceito:Acolhimento: o que acontece antes da primeira pergunta"
  - "ilustracao:fig-01-1"
  - "ilustracao:fig-01-2"
:::

::: gaveta
titulo: Identificação
resumo: O perfil que muda a probabilidade
pontos:
  - "**Idade:** cada faixa tem as suas doenças."
  - "**Onde nasceu, mora e viajou:** Chagas, esquistossomose, malária."
  - "**O que faz e como faz.** “Pedreiro” não basta."
  - "**Quem contou a história**, e o quanto confiar."
blocos:
  - "conceito:Identificação: o perfil que muda probabilidades"
  - "entendimento:Quem contou a história, e quanto ela vale"
:::

::: gaveta
titulo: O que escrever
resumo: A história não é a transcrição da conversa
pontos:
  - "**Nas palavras dele:** o motivo da consulta."
  - "**Em linguagem clínica:** o resto, depois de confirmar o sentido."
  - "**Em ordem de tempo.**"
  - "**Rótulo não é queixa.** Sangue nas fezes não é “hemorroida” antes do exame."
blocos:
  - "conceito:A história não é a transcrição da conversa"
  - "entendimento:O rótulo que o paciente traz pronto"
:::

::: gaveta
titulo: Por que a conversa vale tanto
resumo: De 56% a 85% dos diagnósticos
pontos:
  - "**A história sozinha** fecha de 56% a 85% dos diagnósticos, conforme o estudo."
  - "**18 segundos:** o tempo médio até a primeira interrupção."
  - "Enquanto ouve, você também cria vínculo e já raciocina."
blocos:
  - "conceito:O instrumento de maior rendimento diagnóstico"
  - "perola:1"
  - "conceito:Três coisas acontecem ao mesmo tempo"
:::

::: gaveta
titulo: O que costuma enganar
resumo: Cinco erros que custam a história
pontos:
  - "**Pressa.** Doença aguda pede uns 10 minutos. Doença longa, de 30 a 60."
  - "**Entrar com a hipótese pronta** e só perguntar o que a confirma."
  - "**Interromper cedo.**"
  - "**Olhar para a tela.**"
blocos:
  - "conceito:Cinco erros que custam a história"
  - "perola:3"
:::

::: gaveta
titulo: Entrevistas difíceis
resumo: "Quem fala demais, quem fala pouco e quem responde pelo outro"
nivel: completo
pontos:
  - "**Fala demais:** perguntas dirigidas, resumo no meio e pauta combinada."
  - "**Quase não fala:** diga que quer ouvir. “Como foi o dia de ontem?”. E veja se ele ouve bem."
  - "**O acompanhante responde:** devolva a pergunta ao paciente. Garanta um momento a sós."
blocos:
  - "conceito:O paciente prolixo"
  - "conceito:O paciente lacônico"
  - "conceito:O acompanhante que responde"
:::

::: gaveta
titulo: Dá para confiar na história?
resumo: Sinais de alerta no relato
nivel: completo
pontos:
  - "**“Não bebo”**, sem mais nada."
  - "**Datas que não fecham**, mais de uma vez."
  - "**Conclusão no lugar do fato:** “foi da comida”."
  - "**Concorda com tudo.** Pode ser só educação."
blocos:
  - "conceito:Sinais de alerta para informações não confiáveis"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
