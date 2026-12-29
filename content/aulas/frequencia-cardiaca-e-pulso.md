---
topico: exame-fisico-geral/sinais-vitais/frequencia-cardiaca-e-pulso
revisao: pendente
minutos: 7
caso:
  titulo: "\"FC 78\", diz a prancheta"
  texto: O número veio do oxímetro, no dedo do paciente. A técnica anotou e seguiu para o próximo leito. Você resolve sentir o pulso.
  figura: pulso-radial
---

::: pergunta
titulo: Ponha o dedo no pulso dele. O que você sente?
figura: pulso-radial
ritmo: { curva: pulso-fibrilacao, x: 0.7, y: 0.66 }
opcoes:
  - texto: Um pulso regular
    retorno: "Sinta de novo e tente adivinhar a próxima batida. Ela chega antes ou depois do que você espera."
  - texto: "Um pulso irregular, sem nenhum padrão"
    retorno: "Isso. Os intervalos mudam sempre, e a força também."
    certa: true
  - texto: Um pulso regular com uma falha de vez em quando
    retorno: "Aí haveria um compasso firme entre as falhas. Aqui, não há dois intervalos iguais seguidos."
explica: "O oxímetro deu um número. Seu dedo achou o que ele não mostra: o **ritmo**."
:::

::: compara
titulo: Sinta a diferença entre três ritmos
estados:
  - nome: Regular
    figura: pulso-radial
    ritmo: { curva: pulso-normal, x: 0.7, y: 0.66 }
    texto: "Intervalos iguais, ondas iguais. Você consegue marcar com o pé."
  - nome: Com padrão
    figura: pulso-radial
    ritmo: { curva: pulso-bigeminado, x: 0.7, y: 0.66 }
    texto: "Duas batidas juntas e uma pausa, sempre assim. Pense em **extrassístole**, uma batida que se adianta."
  - nome: Sem padrão
    figura: pulso-radial
    ritmo: { curva: pulso-fibrilacao, x: 0.7, y: 0.66 }
    texto: "Nada se repete. É **fibrilação atrial** até prova em contrário."
:::

::: pergunta
titulo: "No peito você conta 96. No punho, 78. Por quê?"
figura: contar-no-peito
tracados:
  - { curva: peito-fibrilacao, rotulo: O que você ouve no peito }
  - { curva: pulso-fibrilacao, rotulo: O que chega ao punho }
opcoes:
  - texto: O oxímetro está com defeito
    retorno: "O oxímetro contou certo o que chega ao dedo. O seu próprio dedo também conta 78."
  - texto: Algumas batidas não chegam ao punho
    retorno: "Isso. São os círculos vazios: o coração bateu, e a onda morreu no caminho."
    certa: true
  - texto: "No peito, cada batida faz dois sons"
    retorno: "São dois sons, mas contam como uma batida só. E o dobro de 78 seria 156."
explica: "Na batida que vem cedo demais, o coração ainda está quase vazio. O empurrão sai fraco e a onda não chega. A diferença, aqui de **18**, se chama **déficit de pulso**."
:::

::: pergunta
titulo: Como contar direito um pulso irregular?
opcoes:
  - texto: 15 segundos no punho e multiplico por 4
    retorno: "Num pulso irregular, cada trecho de 15 segundos dá um número. Multiplicar por 4 multiplica o erro."
  - texto: 60 segundos no punho
    retorno: "O tempo está certo, mas no punho faltam as batidas que não chegaram."
  - texto: "60 segundos no peito, e depois compare com o punho"
    retorno: "Isso. O peito dá a frequência do coração, e a comparação mostra o déficit."
    certa: true
explica: "Melhor ainda com duas pessoas, no mesmo minuto. O normal em repouso é **60 a 100** por minuto. Atleta pode ter 50 a 60 sem doença."
:::

::: pergunta
titulo: Com quais dedos você sente o pulso?
opcoes:
  - texto: Indicador e médio
    retorno: "Isso. As polpas desses dois dedos sentem bem e não atrapalham."
    certa: true
  - texto: Polegar
    retorno: "O polegar tem pulso próprio. Você pode acabar contando o seu coração."
  - texto: "Polegar e indicador, em pinça"
    retorno: "A pinça aperta demais e pode apagar a onda. E o polegar tem pulso próprio."
explica: "Procure o sulco entre o tendão e o osso, do lado do polegar do paciente. O **seu polegar** só apoia, atrás do punho."
depois:
  figura: pulso-radial
  marcas:
    - { forma: ponto, x: 0.7, y: 0.62, cor: ok, rotulo: "Artéria radial, do lado do polegar" }
:::

::: compara
titulo: A forma da onda também fala
texto: Ponha o dedo em cada uma.
estados:
  - nome: Salta e some
    figura: pulso-radial
    ritmo: { curva: pulso-celere, x: 0.7, y: 0.66 }
    texto: "É o pulso **célere**. Sobe alto e despenca, porque o sangue volta pela valva aórtica que não fecha."
  - nome: Pequena e lenta
    figura: pulso-radial
    ritmo: { curva: pulso-parvus, x: 0.7, y: 0.66 }
    texto: "É o pulso **parvus**. A valva aórtica estreita segura o jato, e a onda sobe devagar."
  - nome: Quase apagada
    figura: pulso-radial
    ritmo: { curva: pulso-filiforme, x: 0.7, y: 0.66 }
    texto: "É o pulso **filiforme**. Rápido, fino e mole: o paciente está em **choque**."
:::

::: pergunta
titulo: "Homem de 74 anos que desmaiou subindo a ladeira. O que este pulso sugere?"
figura: pulso-radial
ritmo: { curva: pulso-parvus, x: 0.7, y: 0.66 }
opcoes:
  - texto: Valva aórtica que não fecha
    retorno: "Essa dá uma onda alta, que salta e some. A dele é pequena e demora a subir."
  - texto: Valva aórtica estreita
    retorno: "Isso. O jato passa espremido, e a onda sobe devagar."
    certa: true
  - texto: Choque
    retorno: "No choque a onda também é fraca, mas é rápida. A dele tem frequência normal."
explica: "Onda pequena e lenta sugere **estenose aórtica grave**. Leve o estetoscópio ao 2º espaço, à direita do esterno, e procure o sopro."
:::

::: compara
titulo: "Forte, fraca, forte, fraca: há dois motivos"
estados:
  - nome: Alternante
    figura: pulso-radial
    ritmo: { curva: pulso-alternante, x: 0.7, y: 0.66 }
    texto: "Os intervalos são **iguais**. Só a força muda. É o ventrículo esquerdo que está falhando."
  - nome: Bigeminado
    figura: pulso-radial
    ritmo: { curva: pulso-bigeminado, x: 0.7, y: 0.66 }
    texto: "A fraca chega **cedo demais**, e depois vem uma pausa. É uma extrassístole."
:::

::: pergunta
titulo: Sinta e decida. Qual é este?
figura: pulso-radial
ritmo: { curva: pulso-alternante, x: 0.7, y: 0.66 }
opcoes:
  - texto: "Bigeminado, por extrassístole"
    retorno: "Marque o compasso com o pé. A onda fraca chega na hora certa, sem se adiantar."
  - texto: "Alternante, por falência do ventrículo esquerdo"
    retorno: "Isso. O compasso é firme, e só a força muda."
    certa: true
  - texto: Fibrilação atrial
    retorno: "Na fibrilação, nada se repete. Aqui, forte e fraca se revezam sem errar."
explica: "Quem decide é o **intervalo**. Igual: alternante. Fraca adiantada: bigeminado. O alternante aparece ainda melhor com o manguito, nos primeiros sons."
:::

::: pergunta
titulo: Este pulso murcha sempre que o paciente inspira. Como confirmar?
ritmo: { curva: pulso-paradoxal }
opcoes:
  - texto: "Com o manguito, soltando o ar bem devagar"
    retorno: "Isso. O manguito mede quanto a pressão cai a cada inspiração."
    certa: true
  - texto: "Com os dedos, sem aparelho"
    retorno: "O dedo só percebe quedas grandes, de 15 a 20. A queda que já importa é a de 10."
  - texto: "Com o oxímetro, contando a frequência"
    retorno: "O oxímetro conta batidas. Aqui a frequência não muda, só a força."
explica: "É o **pulso paradoxal**. Primeiro os sons só aparecem quando ele expira. Depois, o tempo todo. A distância entre os dois momentos, se passar de **10**, é anormal."
:::

::: pergunta
titulo: "A queda foi de 22. A jugular está cheia, e o coração, rápido. E agora?"
opcoes:
  - texto: "É crise de asma: nebulização"
    retorno: "Asma grave também dá pulso paradoxal, mas com chiado e esforço para soltar o ar. A jugular cheia aponta para o coração."
  - texto: "É ansiedade: observar por uma hora"
    retorno: "A ansiedade acelera o coração. Ela não derruba a pressão a cada inspiração."
  - texto: "Pode ser tamponamento: emergência"
    retorno: "Isso. O líquido em volta aperta o coração, e ele não consegue encher."
    certa: true
explica: "O pulso paradoxal aparece em cerca de **98%** dos tamponamentos. Com jugular cheia e coração rápido, chame ajuda e peça o ultrassom do coração **agora**."
:::

::: pergunta
titulo: "Volte ao primeiro paciente: 96 no peito, 78 no punho, sem compasso. O que fazer?"
opcoes:
  - texto: Anotar 78 e reavaliar amanhã
    retorno: "O 78 sozinho encerra o assunto errado. Quem ler a prancheta vai achar que está tudo bem."
  - texto: Fazer um eletrocardiograma e ver se ele está estável
    retorno: "Isso. O dedo levanta a suspeita, e o traçado confirma."
    certa: true
  - texto: Dar um remédio para baixar a frequência
    retorno: "96 em repouso não é urgência. Antes de frear, confirme o ritmo e procure a causa."
explica: "Anote os **dois números**. Pressão baixa, falta de ar, dor no peito ou desmaio mudam a pressa. Na fibrilação, o sangue parado no átrio forma coágulo, e o **risco de AVC** entra na conversa."
:::

::: fim
titulo: O número escondia o ritmo
desfecho: "O eletrocardiograma mostrou fibrilação atrial. A prancheta passou a ter dois números, e ele saiu do hospital com um plano para evitar o AVC."
linhas:
  - "**Conte 60 segundos.** Se for irregular, conte no peito e compare com o punho."
  - "**Sem padrão nenhum** é fibrilação atrial até prova em contrário."
  - "**Murcha na inspiração?** Meça com o manguito. Mais de 10 é paradoxal."
:::

::: resumo
linhas:
  - "**Contar:** 60 segundos. Normal em repouso: 60 a 100."
  - "**Ritmo:** sem padrão nenhum é fibrilação atrial até prova em contrário. Compare peito e punho."
  - "**Onda:** alta que some, pequena e lenta, ou que murcha na inspiração. Cada uma aponta uma causa."
imagem: frequencia-cardiaca-e-pulso-1
:::

::: gaveta
titulo: Como sentir o pulso
resumo: Dois dedos, um minuto
passos:
  - Braço do paciente apoiado e relaxado.
  - "Ache o sulco entre o tendão e o osso, do lado do polegar."
  - "Apoie as polpas do indicador e do médio. O seu polegar fica atrás do punho."
  - "Aperte até a onda ficar mais nítida, sem fechar a artéria."
  - Conte por 60 segundos completos.
  - "Compare com o outro braço e, se for irregular, com o peito."
blocos:
  - "ilustracao:frequencia-cardiaca-e-pulso-1"
  - "manobra:Palpação do pulso radial"
  - "checklist:Avaliação do pulso em 60 segundos"
:::

::: gaveta
titulo: O que observar
resumo: Sete informações no mesmo toque
pontos:
  - "**Parede:** lisa ou dura e tortuosa."
  - "**Frequência:** 60 a 100 em repouso."
  - "**Ritmo:** intervalos iguais ou não."
  - "**Amplitude:** cheia, média ou pequena."
  - "**Tensão:** quanto é preciso apertar para apagar a onda."
  - "**Tipo de onda:** normal, alternante, célere, parvus, filiforme."
  - "**Outro lado:** deve ser igual. Diferente sugere obstrução no caminho."
imagem: fig-06-3
blocos:
  - "conceito:Sete informações, não um número"
  - "ilustracao:fig-06-3"
:::

::: gaveta
titulo: Rápido ou lento
resumo: Procure o motivo antes de tratar o número
pontos:
  - "**Acima de 100:** exercício, dor, febre, pouco volume, tireoide, insuficiência cardíaca, arritmia."
  - "**Abaixo de 60:** treino intenso, bloqueio do coração, pressão alta dentro do crânio."
blocos:
  - "conceito:Quando a frequência sai da faixa"
:::

::: gaveta
titulo: Déficit de pulso
resumo: O peito conta mais que o punho
pontos:
  - "**O que é:** a diferença entre as batidas do peito e as do punho, no mesmo minuto."
  - "**Por que ocorre:** a batida adiantada pega o coração quase vazio, e a onda não chega."
  - "**Pense em:** fibrilação atrial. Também em muitas extrassístoles."
imagem: fig-06-2
blocos:
  - "entendimento:Frequência cardíaca não é frequência de pulso"
  - "sinal:Déficit de pulso"
  - "ilustracao:fig-06-2"
:::

::: gaveta
titulo: Formas da onda
resumo: O que cada uma sugere
pontos:
  - "**Célere (salta e some):** insuficiência aórtica. Também anemia grave e tireoide."
  - "**Parvus (pequena e lenta):** estenose aórtica grave."
  - "**Filiforme (quase apagada):** colapso circulatório."
  - "**Alternante (forte e fraca, na hora certa):** ventrículo esquerdo em falência."
  - "**Bigeminado (a fraca vem cedo):** extrassístole."
imagem: frequencia-cardiaca-e-pulso-2
blocos:
  - "ilustracao:frequencia-cardiaca-e-pulso-2"
  - "sinal:Pulso alternante"
  - "conceito:Alternante ou bigeminado?"
:::

::: gaveta
titulo: Pulso paradoxal
resumo: A pressão que cai na inspiração
passos:
  - Peça que ele respire com calma. Fôlego forçado engana.
  - "Solte o ar bem devagar até ouvir os sons só na expiração. Anote."
  - "Continue até ouvir em toda a respiração. Anote de novo."
  - "Subtraia. Mais de 10 é anormal."
pontos:
  - "**Pense em:** tamponamento cardíaco. Também em asma grave."
  - "**Com jugular cheia e coração rápido:** emergência."
blocos:
  - "sinal:Pulso paradoxal (pulso paradoxal de Kussmaul)"
  - "conceito:Pulso paradoxal, como aferir e quanto vale"
:::

::: gaveta
titulo: Os três Kussmaul
resumo: Pulso, jugular e respiração
nivel: completo
pontos:
  - "**Pulso de Kussmaul:** a pressão cai demais na inspiração."
  - "**Sinal de Kussmaul:** a jugular enche na inspiração, quando deveria esvaziar."
  - "**Respiração de Kussmaul:** funda e rápida, da acidose."
blocos:
  - "conceito:Os três Kussmaul"
:::

::: gaveta
titulo: Artéria endurecida
resumo: O punho que explica uma pressão falsa
nivel: completo
blocos:
  - "conceito:Parede arterial endurecida"
  - "relampago:1"
:::

::: gaveta
titulo: Ondas que escapam aos dedos
resumo: Dois truques para achar as difíceis
nivel: completo
pontos:
  - "**Célere:** levante o braço dele acima da cabeça e envolva o punho com a mão."
  - "**Alternante e paradoxal:** solte o manguito devagar e ouça os primeiros sons."
blocos:
  - "conceito:Ondas que escapam aos dedos"
  - "pense:1"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
