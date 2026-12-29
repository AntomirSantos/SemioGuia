---
topico: anamnese/entrevista-clinica/queixa-principal-e-hda
revisao: pendente
minutos: 8
caso:
  titulo: "“É só a minha gastrite”"
  texto: "Seu Osmar, 58 anos, já entra guardando o cartão do convênio. “Dez anos disso. Só vim renovar o remédio.” O nome da doença está pronto. O que ele sente, ninguém pergunta há dez anos."
  figura: homem-conta
---

::: pergunta
titulo: "“É só a minha gastrite.” O que você escreve como queixa principal?"
opcoes:
  - texto: "“Gastrite há 10 anos”"
    retorno: "Gastrite é um diagnóstico, e quem deu foi ele. Nenhum sintoma entrou na sua ficha."
  - texto: "“Dispepsia crônica”"
    retorno: "Você só trocou o rótulo dele por outro mais bonito. O que ele sente continua de fora."
  - texto: "Ainda nada: falta saber o que ele sente"
    retorno: "Isso. **Rótulo não é queixa.** Atrás do nome existe um sintoma."
    certa: true
explica: "Quem aceita o rótulo para de procurar. Sangue nas fezes que chega como “hemorroida” pode ser câncer. Antes de escrever, transforme o nome da doença em **sintoma**."
:::

::: conversa
titulo: Faça o sintoma aparecer
paciente: Seu Osmar
abre: "É a minha gastrite. Dez anos disso."
turnos:
  - opcoes:
      - voce: "Gastrite nervosa, não é?"
        paciente: "Deve ser. Sou muito nervoso."
        retorno: "Você completou o rótulo. Agora são dois nomes e nenhum sintoma."
      - voce: "Vamos esquecer esse nome. O que o senhor sente?"
        paciente: "Uma queimação aqui, na boca do estômago."
        retorno: "**O rótulo virou sintoma,** com lugar e jeito."
        certa: true
      - voce: "E o remédio que o senhor toma, está fazendo efeito?"
        paciente: "Está. Pode pôr a mesma dose."
        retorno: "Você aceitou o nome da doença e já pulou para o tratamento."
  - opcoes:
      - voce: "Há quanto tempo, exatamente? Preciso do ano certo."
        paciente: "Ah, faz tempo. Põe aí uns dez anos."
        retorno: "Pressionado, ele chuta um número redondo. Parece um dado, mas não é."
      - voce: "O senhor já sentia isso quando mudou de casa?"
        paciente: "Não. Começou logo depois. Meu neto tinha acabado de nascer, e ele fez dez anos."
        retorno: "**Prenda a data a um acontecimento.** A memória guarda a mudança e o nascimento, não o dia."
        certa: true
  - opcoes:
      - voce: "Então a dor está igual há dez anos, certo?"
        paciente: "É, mais ou menos."
        retorno: "A resposta já estava na pergunta. Ele concordou, e a mudança passou sem ninguém ver."
      - voce: "Quando foi a última endoscopia?"
        paciente: "Faz nove anos. Deu gastrite."
        retorno: "Dado útil, na hora errada. Você ainda não sabe o que está diferente agora."
      - voce: "E nos últimos meses, o que mudou?"
        paciente: "Agora dói todo dia. Acordo de noite com ela. E já perdi seis quilos."
        retorno: "**A mudança é a notícia.** É por ela que ele está aqui, mesmo sem saber."
        certa: true
explica: "Quem sente a mesma coisa há anos precisa de **duas histórias**: como era antes e o que mudou, com a data. O prontuário antigo só conta a primeira."
:::

::: pergunta
titulo: "Agora sim. Qual é a queixa principal do Seu Osmar?"
opcoes:
  - texto: "“Dor, queimação, insônia, fraqueza e perda de peso”"
    retorno: "Uma lista esconde o principal. Escolha o que mais incomoda. O resto entra na história."
  - texto: "“Dor na boca do estômago”"
    retorno: "É meia queixa. Sem o tempo, ninguém sabe se começou ontem ou há dez anos."
  - texto: "“Dor na boca do estômago todo dia, há 2 meses”"
    retorno: "Isso. **Um sintoma e o tempo dele.**"
    certa: true
explica: "Pense no **título de um capítulo**: curto, sem contar o final. Pode ser nas palavras dele ou em termo médico. Só não pode ser diagnóstico."
:::

::: ordena
titulo: Ele contou tudo fora de ordem
texto: Estamos em fevereiro. Monte a história, do começo para hoje.
itens:
  - texto: "Mudou de casa. Queimação de vez em quando"
  - texto: "Endoscopia no ano seguinte: “deu gastrite”"
    cedo: "Alguma coisa fez ele procurar esse exame. O sintoma veio antes."
  - texto: "No Natal, a dor passou a vir todo dia"
    cedo: "Isto é recente. Primeiro conte como era antes de mudar."
  - texto: "Há um mês, acorda de noite com dor"
    cedo: "Um mês atrás a dor já era diária. O que abriu essa fase?"
  - texto: "Hoje: seis quilos a menos, dor agora"
    cedo: "Hoje é o fim da história. Ainda falta o caminho até aqui."
explica: "Uma história sem ordem é só uma lista. A dor é o **sintoma-guia**: ela puxa os outros pela linha do tempo. E repare no intervalo: nove anos iguais, dois meses diferentes."
:::

::: pergunta
titulo: "Outro paciente: o joelho dói, mas o exame do joelho é normal. O que você examina agora?"
figura: dor-localizada
opcoes:
  - texto: "O joelho de novo, com mais força"
    retorno: "Ele já mostrou que está bem. Apertar mais só acrescenta dor."
  - texto: O quadril
    retorno: "Isso. A dor aparece em um lugar, e a doença mora em outro."
    certa: true
  - texto: "Nada: deve ser emocional"
    retorno: "É cedo para dizer isso. Falta olhar os vizinhos que mandam dor para o joelho."
explica: "É a **dor referida**. Quem só pergunta “onde dói?” trata o joelho de quem tem o quadril doente."
depois:
  figura: dor-referida
:::

::: compara
titulo: Três dores na mesma perna
texto: Toque em cada nome e compare o desenho.
estados:
  - nome: Localizada
    figura: dor-localizada
    texto: "**Mora onde dói.** Ele cobre o lugar com um dedo."
  - nome: Irradiada
    figura: dor-irradiada
    texto: "**Desce pelo trajeto de um nervo.** Ele risca a perna com o dedo, de cima até o pé."
  - nome: Referida
    figura: dor-referida
    texto: "**Engana.** Dói no joelho, e a doença está no quadril. No meio do caminho, nada dói."
:::

::: pergunta
titulo: "“Dói de madrugada. Eu como um biscoito e passa.” Em que você pensa?"
opcoes:
  - texto: Pedra na vesícula
    retorno: "A dor da vesícula costuma vir **depois** de comer, sobretudo gordura. Aqui a comida alivia."
  - texto: Úlcera do duodeno
    retorno: "Isso. É o ritmo **dói, come, passa**."
    certa: true
  - texto: Dor do coração
    retorno: "Essa costuma vir com o esforço e passar com o repouso, não com biscoito."
explica: "Em geral, a dor **piora quando o órgão trabalha**: respirar piora a dor da pleura, andar piora a do quadril. A úlcera do duodeno é a exceção. A comida segura o ácido, e a dor cede."
:::

::: pergunta
titulo: "Três momentos da mesma mulher, que tem falta de ar. Em qual ela está pior?"
opcoes:
  - texto: Sobe sem parar
    figura: escada-sobe
    retorno: "Ela sobe e segue. Este é o ponto de partida, a melhor fase."
  - texto: Para no meio
    figura: escada-para
    retorno: "Já piorou: a escada que ela vencia agora pede uma parada. Mas existe um degrau abaixo deste."
  - texto: Dorme recostada
    figura: dorme-recostada
    retorno: "Isso. A falta de ar chegou ao repouso."
    certa: true
explica: "Ninguém precisou escrever “muita falta de ar”. Conte **o que ela conseguia fazer e não consegue mais**, com a data de cada degrau. Adjetivo cada um entende de um jeito."
:::

::: conversa
titulo: De volta ao Seu Osmar. Complete a dor
paciente: Seu Osmar
turnos:
  - opcoes:
      - voce: "Então a dor é no estômago mesmo?"
        paciente: "É, no estômago."
        retorno: "Muita gente chama de estômago a barriga inteira. Você confirmou uma palavra, não um lugar."
      - voce: "Aponte com um dedo. Ela anda para algum lado?"
        paciente: "(O dedo para na boca do estômago.) Aqui. Não sai daqui."
        retorno: "**Onde e para onde.** O dedo dele vale mais do que o nome do órgão."
        certa: true
      - voce: "E além do estômago, dói mais alguma coisa no corpo?"
        paciente: "O joelho, às vezes. As costas, de tarde."
        retorno: "Você abriu outras dores antes de terminar esta. Uma por vez, cada uma por inteiro."
  - opcoes:
      - voce: "De zero a dez, sendo dez a pior dor que o senhor já sentiu?"
        paciente: "Seis. De noite, chega a oito."
        retorno: "**Quanto.** Um número com escala dá para comparar na próxima consulta."
        certa: true
      - voce: "Dói muito ou dói pouco?"
        paciente: "Dói bastante."
        retorno: "“Bastante” para quem? Daqui a um mês, ninguém vai saber se melhorou."
  - opcoes:
      - voce: "E essa dor toda atrapalha a sua vida no dia a dia?"
        paciente: "Um pouco."
        retorno: "Pergunta fechada, resposta curta. “Um pouco” não mostra o que ele perdeu."
      - voce: "O senhor ainda trabalha?"
        paciente: "Já me aposentei."
        retorno: "Assim você só mede quem trabalha. A dor pode ter tirado outras coisas dele."
      - voce: "O que o senhor deixou de fazer por causa dela?"
        paciente: "Parei de pescar. E não termino o prato: fico cheio logo."
        retorno: "**O que ela tirou dele.** Mede a gravidade em vida real, e ainda trouxe um dado novo."
        certa: true
explica: "Serve para qualquer sintoma: **onde, como, quanto, desde quando, o que muda, o que vem junto**. E, no fim, como está hoje."
:::

::: pergunta
titulo: "Um colega escreveu esta história. O que falta nela?"
texto: "“Há 10 anos, queimação na boca do estômago, uma vez por mês, que passava com antiácido. Desde o Natal, dor diária, nota 6, pior de noite. Perdeu 6 kg. Endoscopia há 9 anos: gastrite.”"
opcoes:
  - texto: Quando começou
    retorno: "Está lá, e bem escrito: dez anos atrás, com a piora desde o Natal."
  - texto: O diagnóstico provável
    retorno: "Hipótese não mora na história. Ela vem depois, com o exame físico pronto."
  - texto: Como ele está hoje
    retorno: "Isso. A história parou no Natal."
    certa: true
explica: "**A situação atual é o item mais esquecido.** Quem lê precisa saber como ele chegou: com dor agora? Comendo? De pé? Feche sempre com uma frase sobre hoje."
:::

::: pergunta
titulo: "Três pessoas com úlcera conhecida. Qual delas não pode esperar?"
opcoes:
  - texto: "“A queimação voltou, igual às outras vezes.”"
    retorno: "É a dor que ela já conhece. Merece cuidado, mas não corrida."
  - texto: "“Veio de repente, fortíssima, e tomou a barriga toda.”"
    retorno: "Isso. A dor antiga virou outra em minutos."
    certa: true
  - texto: "“Diminuiu desde que comecei o remédio.”"
    retorno: "É a resposta que se espera do tratamento. Siga acompanhando."
explica: "Pense em **úlcera perfurada**: emergência, avaliação da cirurgia agora. Sintoma que muda de jeito é um sintoma **novo** com o nome do antigo."
:::

::: pergunta
titulo: "Seu Osmar: a dor mudou, seis quilos a menos, cheio com pouca comida. E agora?"
opcoes:
  - texto: "Renovo o remédio e dobro a dose"
    retorno: "O remédio pode calar a dor e esconder a causa por mais alguns meses."
  - texto: "Marco um retorno para daqui a seis meses"
    retorno: "Se for o que preocupa, seis meses mudam o que dá para oferecer a ele."
  - texto: "Examino hoje e peço endoscopia com prioridade"
    retorno: "Isso. Quem pediu o exame foi a mudança, não os dez anos."
    certa: true
explica: "**Alarme na dor de estômago:** perda de peso, sangramento, anemia, dificuldade para engolir, vômitos que não param. Com um deles, a endoscopia não espera."
:::

::: fim
titulo: "Dez anos de rótulo, dois meses de doença nova"
desfecho: "A endoscopia mostrou um tumor pequeno no estômago, ainda em fase de operar. Na ficha antiga estava escrito “gastrite”, e bastava renovar. O que salvou tempo foi uma pergunta: o que mudou?"
linhas:
  - "**Queixa principal:** um sintoma e o tempo dele. Nunca um diagnóstico."
  - "**História:** do começo até hoje, com as datas presas a acontecimentos."
  - "**Doença antiga que piorou:** como era antes, o que mudou e quando."
:::

::: resumo
linhas:
  - "**Queixa principal:** um sintoma e o tempo dele, sem diagnóstico."
  - "**História:** sintoma-guia, em ordem, do começo até hoje."
  - "**Mudou de jeito?** Trate como sintoma novo e ponha a data."
imagem: queixa-principal-e-hda-1
:::

::: gaveta
titulo: A queixa principal
resumo: O que escrever e o que não escrever
pontos:
  - "**Com o tempo junto:** “dor de cabeça há 1 dia”."
  - "**Sem diagnóstico:** nada de “enxaqueca há 1 dia”."
  - "**Uma só.** Se forem várias, pergunte qual mais incomoda."
  - "**Sem sintoma também vale:** encaminhamento, exame alterado, vontade de parar de fumar."
blocos:
  - "conceito:Duas peças que se encaixam"
  - "conceito:Como obter, o que registrar"
  - "tabela:Queixa principal: o que escrever e o que não escrever"
:::

::: gaveta
titulo: Como montar a história
resumo: Os passos da HDA
passos:
  - "Deixe contar, sem perguntas."
  - "Escolha o **sintoma-guia**: o mais antigo, o que mais pesa ou a própria queixa."
  - "Ache o começo e prenda a data a um acontecimento."
  - "Descreva o sintoma por inteiro, item por item."
  - "Pergunte o que mudou, quando e em que sentido."
  - "Encaixe as outras queixas, os exames e os tratamentos na linha do tempo."
  - "Termine em **hoje**: como está e o que deixou de fazer."
  - "Leia o resumo para ele corrigir."
blocos:
  - "manobra:Construção da história da doença atual"
  - "checklist:Queixa principal e HDA em 10 passos"
  - "perola:1"
  - "ilustracao:queixa-principal-e-hda-1"
:::

::: gaveta
titulo: Qualquer sintoma
resumo: Os seis itens do esquema
pontos:
  - "**Começo:** quando, de repente ou aos poucos, com que gatilho."
  - "**Como é:** lugar, duração, intensidade, frequência, tipo."
  - "**O que melhora e o que piora.**"
  - "**O que vem junto.**"
  - "**Como evoluiu.**"
  - "**Como está hoje.** É o mais esquecido."
blocos:
  - "conceito:O esquema geral, válido para qualquer sintoma"
  - "tabela:Esquema para análise de um sintoma"
:::

::: gaveta
titulo: Quando é dor
resumo: "Lugar, irradiação, ritmo e o que a muda"
pontos:
  - "**Aponte com um dedo.** “Dor na vesícula” não é um lugar."
  - "**Irradiada:** segue um nervo. **Referida:** dói longe da doença."
  - "**Tipo:** pontada, queimação, aperto, cólica, latejante."
  - "**Regra:** piora quando o órgão trabalha."
  - "**Exceção:** úlcera do duodeno. Dói, come, passa."
imagem: fig-02-1
blocos:
  - "conceito:O conjunto completo, quando o sintoma é dor"
  - "ilustracao:fig-02-1"
  - "pense:1"
:::

::: gaveta
titulo: Quanto dói
resumo: Escala no lugar do adjetivo
pontos:
  - "**Zero a dez:** zero é sem dor, dez é a pior dor possível."
  - "**Rostos:** para crianças, idosos e quem se perde com números."
  - "**O que deixou de fazer?** Sono, trabalho, casa, sexo, lazer."
  - "Escreva sempre **qual escala** você usou."
blocos:
  - "entendimento:Intensidade: o adjetivo não basta"
  - "perola:2"
:::

::: gaveta
titulo: Desde quando
resumo: "Datas, acontecimentos e sintoma-guia"
pontos:
  - "“Já sentia isso quando se mudou?” vale mais do que “há quanto tempo?”."
  - "Casamento, gravidez, mudança, acidente, festa de fim de ano."
  - "Sem data exata, escreva a **época provável**."
  - "**Sintoma-guia:** a mesma doença pode ter guias diferentes em cada pessoa."
blocos:
  - "entendimento:Por que ancorar datas em eventos"
  - "conceito:A espinha dorsal da narrativa"
:::

::: gaveta
titulo: Doença antiga que piorou
resumo: Duas histórias em uma
pontos:
  - "**Como era antes:** frequência, força, o que aliviava."
  - "**O que mudou, e quando.** É a data que importa."
  - "**Dor de úlcera** que fica súbita e toma a barriga: perfuração."
  - "**Dor de vesícula** que vira faixa, com vômitos: pancreatite."
imagem: fig-02-2
blocos:
  - "conceito:O paciente crônico que agudizou"
  - "ilustracao:fig-02-2"
  - "conceito:Quando o sintoma muda de caráter"
:::

::: gaveta
titulo: O que costuma enganar
resumo: Cinco erros que arruínam a história
pontos:
  - "**Escrever o diagnóstico** no lugar do sintoma."
  - "**Descrever pela metade:** só o lugar e o tempo."
  - "**“Dor forte”**, sem escala."
  - "**Escrever fora de ordem.**"
  - "**Esquecer o presente.**"
blocos:
  - "conceito:Cinco erros que arruínam uma boa história"
  - "relampago:1"
:::

::: gaveta
titulo: "Aguda ou crônica?"
resumo: Onde fica a fronteira
nivel: completo
pontos:
  - "**Aguda:** em geral, menos de 1 mês. Há quem estenda a 3."
  - "**Crônica:** na prática, mais de 3 meses."
  - "**Ritmo:** muda ao longo do dia. **Períodos:** semanas ruins, meses bons."
blocos:
  - "conceito:Aguda e crônica, onde fica a fronteira"
:::

::: gaveta
titulo: Várias queixas juntas
resumo: "Uma por vez, e qual veio primeiro"
nivel: completo
pontos:
  - "Descreva **cada uma por inteiro**, como se fosse a única."
  - "Pergunte: **qual apareceu primeiro?**"
  - "Só depois decida se é uma doença ou mais de uma."
blocos:
  - "conceito:Sintomas múltiplos e concomitantes"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
