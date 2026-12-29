---
topico: exame-fisico-geral/sinais-vitais/temperatura-e-frequencia-respiratoria
revisao: pendente
minutos: 7
caso:
  titulo: "\"Afebril, 36,8 °C\""
  texto: "Leito 7. Homem com diabetes, internado há dois dias. A prancheta diz: afebril, respiração 18. Mas a pressão está caindo, e hoje ele está confuso."
  figura: contar-respiracao
---

::: pergunta
titulo: "36,8 °C afasta uma infecção grave?"
opcoes:
  - texto: "Sim. Sem febre, não há infecção"
    retorno: "A febre é uma reação do corpo. Quem está muito doente às vezes não consegue reagir."
  - texto: "Não. Ele pode estar grave e sem febre"
    retorno: "Isso. Num doente grave, a falta de febre é mau sinal, e não alívio."
    certa: true
  - texto: "Sim, se a medida foi feita na axila"
    retorno: "A axila é o local certo no Brasil. O problema aqui não é o termômetro."
explica: "Diabético, idoso, pessoa em choque ou muito fraca pode ter infecção grave **sem febre**. Guarde isso. No fim, você volta ao leito 7."
:::

::: compara
titulo: A pele mostra para onde a febre vai
estados:
  - nome: Subindo
    figura: pele-arrepiada
    texto: "Os vasos da pele fecham e os pelos arrepiam. A pele fica **fria e pálida**, e a pessoa treme."
  - nome: Caindo
    figura: pele-suando
    texto: "Os vasos abrem e vem o suor. A pele fica **quente, vermelha e molhada**."
:::

::: pergunta
titulo: "Ela já está com 38,9 °C, treme e pede cobertor. Por que sente frio?"
figura: pele-arrepiada
opcoes:
  - texto: O quarto está frio demais
    retorno: "Um quarto frio arrepia qualquer pessoa, mas não leva ninguém a 38,9."
  - texto: O corpo está perdendo calor
    retorno: "É o contrário. Com os vasos da pele fechados, ela está guardando calor."
  - texto: O cérebro subiu a temperatura que quer manter
    retorno: "Isso. Para o novo alvo, 38,9 ainda é pouco. O corpo treme para chegar lá."
    certa: true
explica: "A febre é um **termostato regulado para cima**. O calafrio avisa que a temperatura **ainda vai subir**. O suor avisa que ela está caindo."
:::

::: pergunta
titulo: "Trabalhou o dia no sol e chegou confuso, com 40,2 °C. É febre?"
opcoes:
  - texto: "É. Passou de 37,8, é febre"
    retorno: "O número passou do corte, mas o mecanismo é outro. O termostato dele não mudou."
  - texto: "Não. É hipertermia"
    retorno: "Isso. O termostato está no lugar. Foi o calor de fora que venceu."
    certa: true
  - texto: "É, e um antitérmico resolve"
    retorno: "O antitérmico baixa o termostato. O dele nunca subiu, então o remédio não ajuda."
explica: "Na **hipertermia** sobra calor: sol, esforço, roupa demais. Ela se trata **resfriando o corpo**, e rápido. A confusão mostra que é emergência."
:::

::: pergunta
titulo: "37,6 °C na axila. É febre?"
opcoes:
  - texto: "Na criança, sim. No adulto, ainda não"
    retorno: "Isso. O corte da criança é mais baixo."
    certa: true
  - texto: "Sim, nos dois"
    retorno: "No adulto, a febre começa acima de 37,8. Com 37,6 ele está subfebril: repita a medida."
  - texto: "Não, em nenhum dos dois"
    retorno: "Na criança, o corte baixou em 2025. A partir de 37,5 já é febre."
explica: "Na axila, a febre começa em **37,5 na criança** e **acima de 37,8 no adulto**. Anote sempre o local e a hora: o fim da tarde sobe o número."
:::

::: pergunta
titulo: Volte ao leito 7 e conte a respiração dele
texto: "A prancheta diz 18. Toque em começar e conte cada vez que o tórax sobe."
figura: contar-respiracao
ritmo: { curva: respiracao-rapida, conta: true }
opcoes:
  - texto: 14 por minuto
    retorno: "14 foi o que você contou em meio minuto. Falta dobrar."
  - texto: 18 por minuto
    retorno: "18 é o número da prancheta. Conte de novo sem pensar nela: são bem mais."
  - texto: 28 por minuto
    retorno: "Isso. São 14 em meio minuto, então 28 por minuto."
    certa: true
explica: "O normal do adulto é **16 a 20**. De **25 para cima**, sem ceder, pense em doença séria. No leito, conte o **minuto inteiro**: a conta curta acha só 1 de cada 4 pacientes que respiram rápido."
depois:
  figura: contar-respiracao
  tracados:
    - { curva: respiracao-rapida, rotulo: 14 fôlegos em 30 segundos }
:::

::: pergunta
titulo: Por que segurar o punho dele enquanto conta a respiração?
figura: contar-respiracao
opcoes:
  - texto: Para contar o pulso ao mesmo tempo
    retorno: "Contar as duas coisas juntas faz errar as duas. Aqui a mão no punho é um disfarce."
  - texto: Para ele não perceber a contagem
    retorno: "Isso. Quem sabe que está sendo contado respira diferente."
    certa: true
  - texto: Para sentir se a pele está quente
    retorno: "O dorso da mão na testa serviria melhor. A mão no punho serve para distrair."
explica: "A respiração é o único sinal vital que a pessoa controla. Mantenha os dedos no punho e **olhe o tórax**."
:::

::: compara
titulo: Três ritmos que pedem atenção
texto: Olhe cada tórax respirar.
estados:
  - nome: Cheyne-Stokes
    figura: contar-respiracao
    ritmo: { curva: respiracao-cheyne-stokes }
    texto: "Cresce, diminui e **para**. Depois recomeça. Pense em insuficiência cardíaca ou lesão no cérebro."
  - nome: Kussmaul
    figura: contar-respiracao
    ritmo: { curva: respiracao-kussmaul }
    texto: "**Funda e rápida**, sem descanso. O corpo joga gás carbônico fora para corrigir a acidose."
  - nome: Biot
    figura: contar-respiracao
    ritmo: { curva: respiracao-biot }
    texto: "**Sem nenhum padrão**, com pausas soltas. Pense em lesão no tronco do cérebro ou meningite."
:::

::: pergunta
titulo: "Moça com diabetes, vômitos e glicose de 480. O que essa respiração diz?"
ritmo: { curva: respiracao-kussmaul }
opcoes:
  - texto: É ansiedade
    retorno: "A ansiedade acelera, mas o fôlego costuma ser curto. O dela é rápido e fundo."
  - texto: O sangue dela está ácido
    retorno: "Isso. É a respiração de Kussmaul, a resposta do corpo à acidose."
    certa: true
  - texto: O coração dela está falhando
    retorno: "Aí se espera a de Cheyne-Stokes, que tem uma pausa longa a cada ciclo. Aqui quase não há pausa."
explica: "Fôlego fundo e rápido em quem tem diabetes: pense em **cetoacidose**. Peça gasometria e cetonas, e comece o volume."
:::

::: compara
titulo: O desenho da febre ao longo dos dias
texto: "A linha tracejada é a temperatura normal. A curva encosta nela?"
estados:
  - nome: Contínua
    tracados: [{ curva: febre-continua }]
    texto: "Alta o tempo todo. Varia **até 1 grau** no dia. Lembra pneumonia e febre tifoide."
  - nome: Remitente
    tracados: [{ curva: febre-remitente }]
    texto: "Varia **mais de 1 grau**, mas não chega ao normal. Lembra infecção no sangue e abscesso."
  - nome: Intermitente
    tracados: [{ curva: febre-intermitente }]
    texto: "Tem picos e **volta ao normal** entre eles. Lembra malária e infecção urinária."
:::

::: pergunta
titulo: Qual é esta curva?
tracados: [{ curva: febre-remitente }]
opcoes:
  - texto: Contínua
    retorno: "Na contínua, o dia varia até 1 grau. Aqui ela vai de menos de 38 a quase 40."
  - texto: Intermitente
    retorno: "Na intermitente, a curva encosta na linha tracejada. Esta chega perto e não encosta."
  - texto: Remitente
    retorno: "Isso. Varia muito e nunca chega ao normal."
    certa: true
explica: "Duas perguntas resolvem. Ela **encosta no normal**? Varia **mais de 1 grau** no dia? A curva sugere a causa, mas não fecha o diagnóstico."
:::

::: pergunta
titulo: "Leito 7: respiração 28, confuso, pressão caindo, 36,8 °C. O que fazer?"
opcoes:
  - texto: Esperar a febre aparecer para tratar
    retorno: "Ela pode nunca aparecer. E cada hora perdida pesa numa infecção grave."
  - texto: "Dar um calmante, porque ele respira rápido"
    retorno: "Respirar rápido é o pedido de socorro dele. O calmante esconde o sinal e pode piorar tudo."
  - texto: Tratar agora como infecção grave
    retorno: "Isso. O conjunto fala mais alto que o termômetro."
    certa: true
explica: "Garanta oxigênio, acesso e volume. Colha culturas e dê o **antibiótico cedo**. Enquanto isso, procure o foco: pulmão, urina, pele e abdome."
:::

::: fim
titulo: "Grave, e sem febre"
desfecho: "Era uma infecção urinária que tinha chegado ao sangue. Com volume e antibiótico na primeira hora, ele acordou lúcido na manhã seguinte."
linhas:
  - "**Sem febre não é sem infecção.** Desconfie no idoso, no diabético e no paciente em choque."
  - "**Conte a respiração por um minuto**, sem avisar. Normal: 16 a 20."
  - "**Febre na axila:** acima de 37,8 no adulto, a partir de 37,5 na criança."
:::

::: resumo
linhas:
  - "**Febre na axila:** acima de 37,8 no adulto, 37,5 ou mais na criança. Anote local e hora."
  - "**Respiração:** 16 a 20 por minuto. Conte 60 segundos, sem avisar."
  - "**Grave sem febre existe:** idoso, diabético, choque."
imagem: temperatura-e-frequencia-respiratoria-1
:::

::: gaveta
titulo: Medir a temperatura
resumo: Axila seca, termômetro na dobra, valor e hora
passos:
  - Higienize o termômetro e enxugue a axila.
  - Ponha a ponta no fundo da axila e feche o braço contra o corpo.
  - "Espere o aviso do digital, cerca de 1 minuto."
  - "Anote o valor, o local e a hora."
pontos:
  - "**Axila:** 35,5 a 37 °C."
  - "**Boca:** 36 a 37,4 °C."
  - "**Reto:** 36 a 37,5 °C, cerca de meio grau acima da axila."
blocos:
  - "ilustracao:temperatura-e-frequencia-respiratoria-1"
  - "manobra:Aferição da temperatura axilar"
  - "tabela:Valores normais da temperatura corporal por local de aferição"
:::

::: gaveta
titulo: É febre?
resumo: Os cortes na axila
pontos:
  - "**Adulto:** febre acima de 37,8. De 37,3 a 37,7 é subfebril, repita a medida."
  - "**Criança:** febre a partir de 37,5."
  - "**Alta:** acima de 38,5."
  - "**Hipotermia:** abaixo de 35,5. Num paciente grave, é sinal de perigo."
blocos:
  - "tabela:Intensidade da febre pela temperatura axilar"
  - "conceito:Uma escada, um corte"
  - "conceito:Febre na criança: SBP 2025"
  - "pense:1"
:::

::: gaveta
titulo: O paciente com febre
resumo: Primeiro a gravidade, depois o foco
passos:
  - "Confirme com o termômetro e anote."
  - "Procure gravidade: pressão baixa, respiração rápida, confusão, nuca rígida, petéquias."
  - "**Grave?** Estabilize, colha culturas e dê o antimicrobiano cedo."
  - "**Estável?** Procure o foco: tosse, urina, abdome, pele, articulações."
  - "**Mais de 1 semana?** Investigue como febre prolongada."
blocos:
  - "fluxograma:Abordagem inicial do paciente com febre"
  - "entendimento:A febre que não aparece"
:::

::: gaveta
titulo: Contar a respiração
resumo: Dedos no punho, olhos no tórax
passos:
  - "Termine o pulso e deixe os dedos no punho."
  - "Olhe o tórax subir e conte por 60 segundos."
  - "Anote também a profundidade e a regularidade."
pontos:
  - "**Normal:** 16 a 20 por minuto."
  - "**25 ou mais, sem ceder:** separa melhor quem está doente."
imagem: fig-07-2
blocos:
  - "conceito:A faixa normal e os desvios"
  - "manobra:Contagem da frequência respiratória"
  - "ilustracao:fig-07-2"
  - "conceito:Onde fica o limiar que discrimina doença"
  - "perola:1"
:::

::: gaveta
titulo: Ritmos da respiração
resumo: Cheyne-Stokes, Kussmaul e Biot
pontos:
  - "**Cheyne-Stokes:** cresce, diminui e para. Ventrículo esquerdo ou cérebro."
  - "**Kussmaul:** funda e rápida. Acidose."
  - "**Biot:** sem padrão. Tronco do cérebro, meningite."
  - "**Lenta demais:** abaixo de 16. Pense em opioide."
imagem: temperatura-e-frequencia-respiratoria-3
blocos:
  - "tabela:Alterações do ritmo e da frequência respiratórios"
  - "ilustracao:temperatura-e-frequencia-respiratoria-3"
  - "sinal:Respiração de Cheyne-Stokes"
  - "sinal:Respiração de Kussmaul"
  - "sinal:Respiração de Biot"
:::

::: gaveta
titulo: Curvas da febre
resumo: A curva encosta no normal?
pontos:
  - "**Contínua:** varia até 1 grau no dia."
  - "**Remitente:** varia mais de 1 grau e não chega ao normal."
  - "**Intermitente:** volta ao normal entre os picos."
imagem: temperatura-e-frequencia-respiratoria-2
blocos:
  - "ilustracao:temperatura-e-frequencia-respiratoria-2"
  - "tabela:Padrões de curva térmica"
:::

::: gaveta
titulo: Febre ou hipertermia
resumo: O termostato subiu, ou sobrou calor?
pontos:
  - "**Febre:** o termostato subiu. Calafrio na subida, suor na queda."
  - "**Hipertermia:** o termostato não mudou. Sol, esforço, roupa demais."
imagem: fig-07-3
blocos:
  - "conceito:O que o termostato hipotalâmico faz"
  - "ilustracao:fig-07-3"
  - "conceito:Febre não é hipertermia"
:::

::: gaveta
titulo: Boca, reto e ouvido
resumo: Quando usar e o que engana
nivel: completo
pontos:
  - "**Boca:** não serve logo após café, cigarro ou água gelada."
  - "**Reto:** meio grau acima da axila."
  - "**Ouvido:** rápido, e o que mais varia."
blocos:
  - "conceito:Outras vias e o que as distorce"
  - "relampago:1"
:::

::: gaveta
titulo: Curvas mais raras
resumo: Irregular e recorrente
nivel: completo
blocos:
  - "tabela:Padrões menos frequentes"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
