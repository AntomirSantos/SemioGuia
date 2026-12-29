---
topico: exame-fisico-geral/sinais-vitais/pressao-arterial
revisao: pendente
minutos: 8
caso:
  titulo: "\"Normal, graças a Deus\""
  texto: Dona Irene tem 81 anos e caiu duas vezes neste mês. Foi sempre logo depois de sair da cama. Sentada, a pressão dela é 128 por 76.
  figura: medir-palpando
---

::: pergunta
titulo: A medida pode parar por aqui?
opcoes:
  - texto: "Sim. 128 por 76 afasta a pressão como causa"
    retorno: "Esse número vale só para ela sentada. E ninguém cai sentado: ela cai quando levanta."
  - texto: "Não. Falta medir com ela de pé"
    retorno: "Isso. Ela cai de pé, então a medida também precisa ser de pé."
    certa: true
  - texto: "Não. Falta repetir três vezes, sentada"
    retorno: "Repetir deixa o número mais confiável. Mas continua sem mostrar o que acontece quando ela levanta."
explica: "Nesta aula você mede a pressão com as próprias mãos. No fim, volta à Dona Irene e mede do jeito que faltou."
:::

::: compara
titulo: De onde vem o som?
texto: "O manguito aperta o braço. Veja a artéria por dentro."
estados:
  - nome: Fechada
    figura: arteria-fechada
    texto: "O aperto é maior que a pressão máxima. Nada passa, e você ouve **silêncio**."
  - nome: Meio aberta
    figura: arteria-jato
    som: korotkoff
    texto: "O sangue passa em jatos, um por batida, e a parede treme. **Esse tremor é o som.**"
  - nome: Aberta
    figura: arteria-aberta
    texto: "O aperto ficou menor que a pressão mínima. O sangue corre liso, e volta o **silêncio**."
:::

::: pergunta
titulo: Você solta o ar devagar. Quando está a mínima?
opcoes:
  - texto: Quando o som fica abafado
    retorno: "O som abafou, mas a artéria ainda fecha um pouco a cada batida. Espere mais um instante."
  - texto: Quando o som fica mais forte
    retorno: "O som cresce no meio do caminho, porque os jatos aumentam. Ali a mínima ainda está longe."
  - texto: Quando o som some
    retorno: "Isso. No silêncio, a artéria ficou aberta o tempo todo."
    certa: true
explica: "O primeiro som é a **máxima**. O silêncio é a **mínima**. O que vem no meio só confirma que você está no lugar certo."
:::

::: pressao
titulo: Agora meça você
texto: "Um colega avisa: \"Insufle até 140, já basta\". Segure o botão, solte o ar e marque os dois números."
sistolica: 172
diastolica: 94
hiato: { de: 148, ate: 118 }
para: 140
explica: "Você ouviu bem. Quem errou foi a técnica. Este homem tem um trecho mudo no meio dos sons, o **hiato auscultatório**. O manguito parou dentro dele, e uma pressão alta virou quase normal."
:::

::: pergunta
titulo: Como achar a máxima sem depender do ouvido?
figura: medir-palpando
opcoes:
  - texto: Insuflar sempre até 250
    retorno: "Você passaria do trecho mudo, mas com dor à toa. E a dor também sobe a pressão."
  - texto: Sentir o pulso enquanto insufla
    retorno: "Isso. No trecho mudo o pulso continua batendo. Ele só some quando você passa da máxima."
    certa: true
  - texto: Medir no outro braço
    retorno: "Comparar os braços é útil na primeira consulta. Mas o trecho mudo pode estar nos dois."
explica: "O número em que o pulso some é a **máxima estimada**. Para ouvir, insufle **20 a 30 acima** dele. O trecho mudo aparece em até 1 de cada 5 idosos com hipertensão."
:::

::: ordena
titulo: Ponha a técnica em ordem
texto: Toque no que vem primeiro. Depois, no seguinte.
itens:
  - texto: Paciente sentado, em repouso por 3 a 5 minutos
  - texto: "Braço nu e apoiado na altura do coração, com o manguito certo"
    cedo: "Antes do braço vem o repouso. Quem acabou de andar chega com a pressão mais alta."
  - texto: Sentir o pulso e insuflar até ele sumir
    cedo: "Ainda falta preparar o paciente. Sem isso, o número já nasce errado."
  - texto: Soltar todo o ar e esperar 1 minuto
    cedo: "Essa pausa vem depois da palpação. O manguito ainda não encheu."
  - texto: "Insuflar 20 a 30 acima, soltar devagar e ouvir"
    cedo: "Acima de quanto? Primeiro você precisa da máxima estimada pelo pulso."
  - texto: "Anotar o valor, o braço e a posição"
    cedo: "Ainda não há número para anotar. Isso fecha a medida."
explica: "A pausa de 1 minuto evita medir com o braço cheio de sangue parado. Ao soltar, desça **2 a 3 por segundo**: mais rápido que isso, você perde o primeiro som."
:::

::: pressao
titulo: Meça de novo, agora com os dedos no pulso
texto: "É outro paciente. Insufle até o pulso sumir e suba mais 20 a 30. Depois solte o ar."
sistolica: 164
diastolica: 88
hiato: { de: 142, ate: 116 }
palpar: true
explica: "O pulso avisou onde estava a máxima, e o trecho mudo não enganou você. Um erro de até 8 é do próprio método."
:::

::: pergunta
titulo: "Braço grosso, manguito estreito. O número sai como?"
figura: manguito-estreito
opcoes:
  - texto: Mais baixo que o real
    retorno: "Isso acontece com o manguito largo demais, e o erro costuma ser menor."
  - texto: "Igual, se você ouvir bem"
    retorno: "O ouvido não corrige. O erro nasce no aperto, antes de qualquer som."
  - texto: Mais alto que o real
    retorno: "Isso. A faixa fina aperta mal e precisa de mais ar para fechar a artéria."
    certa: true
explica: "Meça a volta do braço. A bolsa de ar precisa ter **40%** dela de largura e **80%** de comprimento. Um manguito estreito inventa hipertensos."
depois:
  figura: manguito-certo
:::

::: pergunta
titulo: Deu 150 por 82. Qual é a classe?
opcoes:
  - texto: "Pré-hipertensão, por causa do 82"
    retorno: "O 82, sozinho, daria pré-hipertensão. Mas o 150 está uma classe acima, e a mais alta manda."
  - texto: "Hipertensão estágio 1, por causa do 150"
    retorno: "Isso. O 150 cai na faixa de 140 a 159."
    certa: true
  - texto: "Hipertensão estágio 2, juntando os dois"
    retorno: "As classes não se somam. Cada número tem a sua, e vale a mais alta."
explica: "Dê uma classe para cada número e fique com a **mais alta**. No consultório, hipertensão começa em **140** na máxima ou **90** na mínima."
:::

::: pergunta
titulo: "Primeira consulta, 150 por 82. Já é hipertenso?"
texto: "Ele não tem doença do coração, nem lesão nos rins ou nos olhos."
opcoes:
  - texto: "Sim. Passou de 140"
    retorno: "Uma consulta mostra um dia só. Dor, café e nervosismo sobem o número e depois passam."
  - texto: "Ainda não. Falta confirmar"
    retorno: "Isso. Uma medida alta abre a investigação, mas não fecha o diagnóstico."
    certa: true
  - texto: "Não. A mínima está abaixo de 90"
    retorno: "Basta um dos dois números alto. Só a máxima subir é comum no idoso."
explica: "Confirme em **duas consultas ou mais**, ou com medidas em casa: média de **130 por 80** para cima. Com lesão de órgão ou doença do coração, uma medida bem feita já basta."
:::

::: toque
titulo: "De volta à Dona Irene: ela levanta. Onde o sangue fica parado?"
texto: Toque no lugar.
figura: corpo-em-pe
alvo: { x0: 0.31, y0: 0.6, x1: 0.69, y1: 0.99 }
zonas:
  - { x0: 0.34, y0: 0.2, x1: 0.66, y1: 0.36, texto: "Ao coração chega menos sangue, não mais. Pense para onde o peso puxa." }
  - { x0: 0, y0: 0.2, x1: 0.33, y1: 0.66, texto: "Os braços guardam pouco sangue. Procure veias mais compridas e mais baixas." }
  - { x0: 0.67, y0: 0.2, x1: 1, y1: 0.66, texto: "Os braços guardam pouco sangue. Procure veias mais compridas e mais baixas." }
perto: "O peso puxa o sangue para baixo. Siga as veias até o fim."
explica: "As veias das pernas esticam e seguram sangue. Volta menos ao coração, e a pressão cai. O corpo corrige em segundos, apertando os vasos. No idoso, ou com certos remédios, a correção falha."
depois:
  - { forma: linha, x1: 0.43, y1: 0.68, x2: 0.43, y2: 0.92, cor: azul, rotulo: Sangue parado nas veias das pernas }
  - { forma: linha, x1: 0.59, y1: 0.68, x2: 0.59, y2: 0.92, cor: azul }
:::

::: pergunta
titulo: "Deitada, 134 por 78. De pé há 3 minutos, 108 por 70. O que é isso?"
opcoes:
  - texto: Queda normal da idade
    retorno: "Cair um pouco é comum. A máxima dela caiu 26, e isso já explica os tombos."
  - texto: "Nada, porque a mínima caiu só 8"
    retorno: "Basta um dos dois números. A mínima ficou dentro do limite, a máxima não."
  - texto: Hipotensão ortostática
    retorno: "Isso. A máxima caiu 26, e o limite é 20."
    certa: true
explica: "Meça deitada e depois de **3 minutos de pé**. Queda de **mais de 20** na máxima, ou de **mais de 10** na mínima, fecha o achado."
:::

::: pergunta
titulo: O que você faz primeiro?
opcoes:
  - texto: Peço as caixas de remédio e procuro a causa
    retorno: "Isso. A hipotensão ortostática quase sempre tem um motivo, e muitos se corrigem."
    certa: true
  - texto: Suspendo hoje todos os remédios da pressão
    retorno: "Parar tudo de uma vez pode soltar a pressão. Antes, veja qual remédio mudou e quando."
  - texto: Marco retorno em seis meses
    retorno: "Em seis meses ela pode cair de novo, e a próxima queda pode quebrar o quadril."
explica: "Procure **pouco volume** (vômito, diarreia, sangramento, pouca água) e **remédio** novo ou em dose alta. Ensine a sentar na beira da cama antes de levantar."
:::

::: fim
titulo: Ela caía porque a pressão caía
desfecho: "Na sacola havia um diurético com a dose dobrada havia um mês. Com a dose corrigida, a pressão de pé ficou em 126 por 74, e ela não caiu mais."
linhas:
  - "**Antes de ouvir, sinta o pulso.** Ele não se deixa enganar pelo trecho mudo."
  - "**Máxima no primeiro som, mínima no silêncio.** Solte 2 a 3 por segundo."
  - "**Caiu ou é idoso?** Meça deitado e com 3 minutos de pé."
:::

::: resumo
linhas:
  - "**Medir:** repouso, braço na altura do coração, manguito certo e pulso antes do estetoscópio."
  - "**Ler:** máxima no primeiro som, mínima no silêncio. Vale a classe mais alta."
  - "**Idoso ou queda:** deitado e de pé, aos 3 minutos. Mais de 20 ou de 10 é ortostática."
imagem: pressao-arterial-1
:::

::: gaveta
titulo: Como medir
resumo: Do repouso à anotação, em oito passos
passos:
  - "Repouso de 3 a 5 minutos, bexiga vazia. Nada de café, cigarro, álcool ou exercício na última hora."
  - "Sentado, costas e pés apoiados. Braço nu, na altura do 4º espaço intercostal."
  - "Manguito 2 a 3 cm acima da dobra do cotovelo, com a bolsa sobre a artéria braquial."
  - "Sinta o pulso e insufle até ele sumir. Esvazie e espere 1 minuto."
  - "Insufle 20 a 30 acima desse valor e solte 2 a 3 mmHg por segundo."
  - "Primeiro som: máxima. Silêncio: mínima. Ouça mais 20 a 30 mmHg abaixo."
  - "Repita depois de 1 minuto. Na primeira consulta, meça nos dois braços e fique com o maior."
  - "Anote o valor exato, o braço e a posição."
blocos:
  - "ilustracao:pressao-arterial-1"
  - "manobra:Aferição da PA pelo método auscultatório"
:::

::: gaveta
titulo: Classes da pressão
resumo: No consultório, em adultos
pontos:
  - "**Normal:** menos de 120 e menos de 80."
  - "**Pré-hipertensão:** 120 a 139 ou 80 a 89."
  - "**Estágio 1:** 140 a 159 ou 90 a 99."
  - "**Estágio 2:** 160 a 179 ou 100 a 109."
  - "**Estágio 3:** 180 ou mais, ou 110 ou mais."
  - "**Dois números em faixas diferentes?** Vale a mais alta."
blocos:
  - "tabela:Classificação da PA no consultório em adultos: DBHA 2025 (a partir de 18 anos)"
  - "conceito:Como ler a tabela"
:::

::: gaveta
titulo: Quando é hipertensão
resumo: Uma medida alta não basta
pontos:
  - "**No consultório:** 140 por 90 ou mais, em duas consultas ou mais."
  - "**Em casa (MRPA):** média de 130 por 80 ou mais."
  - "**Aparelho de 24 horas (MAPA):** média de 130 por 80 ou mais."
  - "**Uma medida basta** se já existe lesão de órgão ou doença cardiovascular."
blocos:
  - "tabela:Definição de hipertensão conforme o método de aferição: DBHA 2025"
  - "entendimento:Uma medida alta ainda não é hipertensão"
:::

::: gaveta
titulo: Pressão ao levantar
resumo: Hipotensão ortostática, em três medidas
passos:
  - Meça com a pessoa deitada.
  - "Peça que fique de pé, com alguém por perto."
  - "Meça de novo aos 3 minutos. Pergunte se há tontura."
pontos:
  - "**É ortostática** se a máxima cair mais de 20 ou a mínima mais de 10."
  - "**Procure:** pouco volume, remédio novo ou em dose alta, falha do reflexo no idoso."
imagem: fig-05-5
blocos:
  - "conceito:Hipotensão ortostática no idoso"
  - "sinal:Hipotensão ortostática"
  - "ilustracao:fig-05-5"
:::

::: gaveta
titulo: O trecho mudo
resumo: Hiato auscultatório, o som que some e volta
pontos:
  - "**O que é:** os sons somem depois da máxima e voltam 30 a 40 mmHg abaixo."
  - "**Em quem:** até 1 de cada 5 idosos com hipertensão."
  - "**O erro:** parar de insuflar dentro dele e anotar uma máxima baixa."
  - "**A defesa:** o pulso continua batendo durante o trecho mudo. Sinta antes de ouvir."
imagem: fig-05-4
blocos:
  - "perola:1"
  - "conceito:Hiato auscultatório"
  - "ilustracao:fig-05-4"
:::

::: gaveta
titulo: Escolher o manguito
resumo: O tamanho errado muda o diagnóstico
pontos:
  - "**Largura da bolsa:** cerca de 40% da volta do braço."
  - "**Comprimento da bolsa:** cerca de 80% da volta do braço."
  - "**Estreito demais:** o número sai mais alto que o real."
  - "**Largo demais:** sai mais baixo, com erro menor."
imagem: fig-05-3
blocos:
  - "ilustracao:fig-05-3"
:::

::: gaveta
titulo: Os sons
resumo: As cinco fases de Korotkoff
pontos:
  - "**Fase I:** surge a pancada clara. É a máxima."
  - "**Fases II e III:** entra um murmúrio, depois o som fica nítido."
  - "**Fase IV:** o som abafa de repente."
  - "**Fase V:** silêncio. É a mínima."
  - "**Nunca some?** Anote três números: 150 por 70 por 0."
imagem: pressao-arterial-2
sons:
  - { arquivo: korotkoff, nome: "Som nítido, fases I e III" }
  - { arquivo: korotkoff-abafado, nome: "Som abafado, fase IV" }
blocos:
  - "ilustracao:pressao-arterial-2"
  - "conceito:As cinco fases, uma a uma"
  - "ilustracao:fig-05-2"
:::

::: gaveta
titulo: A força dos primeiros sons
resumo: Quando ela muda de batida em batida
nivel: completo
pontos:
  - "**Forte, fraco, forte, fraco:** pulso alternante, do ventrículo esquerdo que falha."
  - "**Some quando a pessoa inspira:** pulso paradoxal."
blocos:
  - "conceito:O que a intensidade dos sons revela"
:::

::: gaveta
titulo: Artéria dura que engana
resumo: Sinal de Osler e pseudo-hipertensão
nivel: completo
pontos:
  - "**Sinal de Osler:** com o manguito acima da máxima, a artéria do punho ainda se sente, como um cordão."
  - "**Suspeite** se a pressão é sempre alta e nenhum órgão sofreu."
  - "**Não decide:** o sinal erra muito, para os dois lados."
blocos:
  - "conceito:Sinal de Osler e pseudo-hipertensão"
  - "sinal:Sinal de Osler"
:::

::: gaveta
titulo: O que o número mostra
resumo: Coração, vasos e a variação do dia
nivel: completo
blocos:
  - "conceito:O que a PA mede"
  - "conceito:A PA não é um número fixo"
  - "pense:1"
  - "relampago:1"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as frases finais
nivel: completo
blocos:
  - "cena:1"
  - "resumo:1"
:::
