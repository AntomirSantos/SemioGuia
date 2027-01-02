---
topico: sistema-nervoso/exame-neurologico/sensibilidade-e-coordenacao
revisao: pendente
minutos: 12
caso:
  titulo: “Meus pés formigam”
  texto: >-
    Rubens, 49 anos, diabético há doze. O formigamento piora à noite, e às vezes ele não sabe onde deixou o chinelo. Você
    tem um algodão, um diapasão e dez minutos.
  figura: homem-de-frente
---

::: pergunta
titulo: O que você testa primeiro?
texto: A queixa está nos pés, e em nenhum outro lugar.
opcoes:
  - texto: Tudo, no corpo inteiro, para não esquecer nada
    retorno: Ele cansa antes de você. E quem está cansado responde qualquer coisa. Este exame precisa ser curto.
  - texto: Só a dor, com uma agulha
    retorno: Agulha fura a pele. Use algo que incomode sem ferir. E um teste só não mostra o desenho inteiro.
  - texto: Tato e dor, dos pés para cima
    certa: true
    retorno: Dois testes, e uma pergunta. Onde termina a área ruim?
explica: >-
  Planeje antes de encostar. **Queixa em um pedaço:** tato e dor bastam. **No tronco ou no membro quase todo:**
  acrescente temperatura e vibração. Daqui a pouco você vê por quê.
:::

::: pergunta
titulo: Qual frase estraga o teste?
texto: Ele fechou os olhos. Você encosta o algodão no pé direito e pergunta.
opcoes:
  - texto: “O que você sente, e onde?”
    retorno: Esta é a melhor das três. Ele precisa contar a sensação **e** o lugar.
  - texto: “Está sentindo o algodão no pé direito?”
    certa: true
    retorno: Você entregou a resposta inteira, o que é e onde é.
  - texto: “Você sentiu alguma coisa agora?”
    retorno: Esta deixa a resposta aberta. Só falta perguntar onde.
explica: >-
  Com a resposta na pergunta, todo exame sai normal. **Olhos fechados, pergunta aberta**, e logo depois o mesmo ponto do
  **outro lado**.
:::

::: examina
titulo: Ache a borda
texto: >-
  Suba com o algodão, dos dedos até a coxa. **Em que altura a sensação começa a voltar?**
figura: pernas-de-frente
gesto: tocar
pontos:
  - { nome: Dedos do pé direito, x: 0.335, y: 0.965, resposta: "“Não senti nada.”", retorno: "Aqui não há sensação nenhuma. Suba até ela aparecer." }
  - { nome: Tornozelo direito, x: 0.385, y: 0.855, resposta: "“Não senti nada.”", retorno: "Ainda não há sensação. A borda fica mais para cima." }
  - { nome: Meio da perna direita, x: 0.36, y: 0.67, resposta: "“Senti, mas bem fraco.”", certa: true }
  - { nome: Coxa direita, x: 0.385, y: 0.43, resposta: "“Senti. É um algodão.”", retorno: "Aqui está normal. A borda ficou para trás, um pouco mais abaixo." }
  - { nome: Dedos do pé esquerdo, x: 0.665, y: 0.965, resposta: "“Não senti nada.”", retorno: "Nada por aqui também: os dois pés estão iguais. Continue subindo." }
  - { nome: Tornozelo esquerdo, x: 0.615, y: 0.855, resposta: "“Não senti nada.”", retorno: "Igual ao tornozelo direito. Suba mais um pouco." }
  - { nome: Meio da perna esquerda, x: 0.64, y: 0.67, resposta: "“Senti, mas bem fraco.”", certa: true }
  - { nome: Coxa esquerda, x: 0.615, y: 0.43, resposta: "“Senti. É um algodão.”", retorno: "Esta coxa sente bem. Volte um pouco, até o ponto em que muda." }
minimo: 4
botao: A borda é aqui
perto: A borda é onde o “nada” vira “fraco”.
explica: >-
  Os dois lados mudam na **mesma altura**, e em volta da perna toda. É o desenho de uma **bota**. Uma raiz doente faria uma
  faixa, e de um lado só.
depois:
  - { forma: linha, x1: 0.28, y1: 0.67, x2: 0.72, y2: 0.67, cor: alerta, rotulo: A borda da bota }
:::

::: pergunta
titulo: Por que começa nos pés?
texto: O diabetes está no corpo inteiro. Mesmo assim, os pés reclamam primeiro.
opcoes:
  - texto: Os nervos do pé são os mais compridos
    certa: true
    retorno: Quanto mais longo o fio, mais cedo ele falha na ponta.
  - texto: O sangue chega pior lá embaixo
    retorno: No diabetes isso também acontece, mas costuma pegar um pé mais que o outro. Os dele são iguais.
  - texto: Ele passa o dia em pé
    retorno: O peso machuca a sola. Ele não apaga a sensação em volta da perna inteira.
explica: >-
  É a **polineuropatia**. Depois dos pés, ela chega às **pontas dos dedos das mãos**: a **luva**. Por isso o nome, bota e
  luva. E o reflexo do calcanhar costuma sumir junto.
depois:
  figura: bota-e-luva
:::

::: pergunta
titulo: O dedão subiu ou desceu?
texto: De olhos fechados, ele vai dizer para onde você mexeu o dedão. Por onde você segura?
opcoes:
  - texto: Por cima e por baixo, bem firme
    retorno: A pressão do seu dedo conta a direção, e ele acerta sem sentir a posição.
  - texto: Pelo pé inteiro, para mexer mais
    retorno: O pé inteiro mexe o tornozelo, e dali ele ainda sente bem. Teste a ponta.
  - texto: Pelos lados
    certa: true
    retorno: Assim, a única pista é a posição do dedo.
explica: >-
  É o teste da **posição**. Para a **vibração**, encoste no osso o diapasão de **128 Hz**. O de 512 é o do ouvido, e aqui
  ele engana.
depois:
  figura: segurar-dedao
:::

::: compara
titulo: Duas estradas até o cérebro
texto: Esta é a medula em fatia. As costas ficam em cima. Toque em cada estrada.
estados:
  - nome: Azul
    texto: >-
      Leva a **vibração** e a **posição**. Sobe por trás, do **mesmo** lado do corpo.
    figura: medula-fatia
    marcas:
      - { forma: letra, x: 0.5, y: 0.29, texto: A, cor: azul, rotulo: Vibração e posição }
  - nome: Amarela
    texto: >-
      Leva a **dor** e a **temperatura**. **Cruza** logo que entra, e sobe pela frente. O algodão viaja pelas duas.
    figura: medula-fatia
    marcas:
      - { forma: letra, x: 0.325, y: 0.61, texto: B, cor: alerta, rotulo: Dor e temperatura }
      - { forma: letra, x: 0.68, y: 0.61, texto: B, cor: alerta }
:::

::: pergunta
titulo: Ela se queimou e não sentiu
texto: >-
  Talita, 29 anos, encostou a mão na panela quente. Só soube pela bolha. O algodão, ela sente. A vibração, também. Qual
  estrada falhou?
figura: medula-fatia
marcas:
  - { forma: letra, x: 0.5, y: 0.29, texto: A, cor: azul }
  - { forma: letra, x: 0.325, y: 0.61, texto: B, cor: alerta }
  - { forma: letra, x: 0.68, y: 0.61, texto: B, cor: alerta }
opcoes:
  - texto: A estrada A
    retorno: Pela A sobem a vibração e a posição. A vibração ela sente, então a A está livre.
  - texto: A estrada B
    certa: true
    retorno: Dor e calor sobem por ela, e a outra está livre.
  - texto: Nenhuma, foi distração
    retorno: Distraída, ela ainda puxaria a mão. A bolha mostra que o aviso não chegou.
explica: |
  Perder uma sensação e guardar a outra é **dissociação**. Ela aponta a **medula**, onde as estradas correm separadas. Quem
  só testa o algodão escreve “normal”.

  Se a perda fica em uma **mancha** da pele, pense em **hanseníase**, que costuma apagar primeiro o calor.
:::

::: pergunta
titulo: Uma linha na altura do umbigo
texto: >-
  Homem de 61 anos, com dor nas costas há um mês. Desde ontem, as pernas estão fracas e ele **não consegue urinar**. Do umbigo
  para baixo, não sente nada.
figura: nivel-no-tronco
opcoes:
  - texto: A bota dele subiu até a barriga
    retorno: A bota sobe em meses ou anos, e chega às mãos antes da barriga. Isto levou um dia.
  - texto: Uma hérnia na lombar apertou as raízes
    retorno: As raízes da lombar cuidam das pernas. Elas não chegam ao umbigo.
  - texto: A medula está apertada
    certa: true
    retorno: Só ela desenha uma linha em volta do tronco.
explica: >-
  É o **nível sensitivo**. O umbigo é **T10**, mas a lesão pode estar vários andares **acima**. Peça a ressonância da
  **coluna inteira**, agora. Quanto mais cedo soltar a medula, maior a chance de ele voltar a andar.
:::

::: compara
titulo: O dedo vai até o nariz
texto: Agora, a coordenação. Só vale com a **força** boa. Sem força, não há o que coordenar.
estados:
  - nome: Reto
    texto: Uma linha só, do começo ao fim. O dedo freia na hora certa.
    figura: nariz-reto-1
    filme: { quadros: [nariz-reto-2, nariz-reto-3, nariz-reto-4, nariz-reto-4, nariz-reto-4], ms: 220, pausa: 700 }
  - nome: Em zigue-zague
    texto: >-
      Balança mais **quanto mais perto** do alvo, e passa do ponto. É a **dismetria**. O cerebelo, que mede o movimento, está
      doente.
    figura: nariz-treme-1
    filme: { quadros: [nariz-treme-2, nariz-treme-3, nariz-treme-4, nariz-treme-5, nariz-treme-6, nariz-treme-6, nariz-treme-6], ms: 190, pausa: 500 }
:::

::: pergunta
titulo: Qual lado do cerebelo?
texto: Você pediu que ele virasse as duas mãos, bem depressa. A mão **direita** dele perde o ritmo.
figura: viramaos-1
filme: { quadros: [viramaos-2, viramaos-3, viramaos-4, viramaos-5, viramaos-6, viramaos-7, viramaos-4], ms: 190 }
opcoes:
  - texto: O direito
    certa: true
    retorno: No cerebelo, cada metade cuida do seu lado.
  - texto: O esquerdo
    retorno: Isso vale para o cérebro, que cruza. O cerebelo cuida do lado dele mesmo.
  - texto: Os dois
    retorno: A mão esquerda está no ritmo. A metade que cuida dela está boa.
explica: >-
  Não conseguir alternar tem nome comprido: **disdiadococinesia**. Guarde a regra: sinal de cerebelo fica do **mesmo lado** da
  lesão.
:::

::: pergunta
titulo: Pés juntos, olhos fechados
texto: De olhos abertos, firme. Ao fechar os olhos, cai **na hora**. O que falhou?
figura: romberg-1
filme: { quadros: [romberg-2, romberg-3, romberg-4, romberg-4], ms: 650, pausa: 1300 }
opcoes:
  - texto: O cerebelo, que cuida do equilíbrio
    retorno: Com o cerebelo doente, o balanço já estaria ali de olhos **abertos**.
  - texto: O labirinto, que fez tudo rodar
    retorno: O labirinto demora alguns segundos, e derruba sempre para o **mesmo** lado.
  - texto: Os pés, que não contam onde estão
    certa: true
    retorno: Os olhos estavam fazendo o trabalho dos pés.
explica: >-
  É a prova de **Romberg** positiva. Balançar um pouco é normal. Positiva é **não conseguir ficar 60 segundos**. Fique ao lado,
  com as mãos prontas para segurar.
:::

::: pergunta
titulo: De volta ao Rubens
texto: >-
  Você encosta o **monofilamento** na sola dele, até o fio dobrar. Ele não sente. O que isso muda?
opcoes:
  - texto: Ele pode se ferir sem perceber
    certa: true
    retorno: A dor avisa do sapato apertado e do prego. Ele perdeu esse aviso.
  - texto: Nada, o formigamento já dizia isso
    retorno: O formigamento incomoda. O fio mostra outra coisa, que é o risco de ferida.
  - texto: A glicose dele está alta hoje
    retorno: O nervo adoece ao longo dos anos. O fio não mede a glicose do dia.
explica: |
  Sola que não sente o fio tem **mais risco de ferida**. Oriente a olhar os pés todo dia, a não andar descalço e a usar sapato
  largo.

  E não culpe só o diabetes: pergunte sobre álcool e peça a **vitamina B12**, que a metformina pode baixar.
:::

::: fim
titulo: O desenho conta a história
desfecho: >-
  A borda do Rubens ficou no meio das pernas, igual dos dois lados. A vitamina B12 estava baixa, e isso tem tratamento. Ele saiu
  com um espelho na lista de compras, para olhar a sola do pé.
linhas:
  - "**Bota e luva:** nervos. Começa onde o fio é mais comprido."
  - "**Linha no tronco:** medula. Ressonância agora."
  - "**Some uma sensação e fica a outra:** medula também."
:::

::: resumo
linhas:
  - "**Antes:** decida o que quer saber. Olhos fechados, pergunta aberta."
  - "**Durante:** procure a borda. Na perna, no tronco ou no meio do corpo?"
  - "**Cerebelo** falha do mesmo lado da lesão. **Romberg** testa os pés, e não o cerebelo."
imagem: sensibilidade-e-coordenacao-1
:::

::: gaveta
titulo: Como examinar a sensibilidade
resumo: Exame curto, com um plano
passos:
  - Explique o que vai fazer. Depois, olhos fechados.
  - Encoste o algodão em vários pontos. “O que você sente, e onde?”
  - Repita no mesmo ponto do outro lado.
  - Teste a dor com algo sem ponta, e jogue fora depois.
  - Encoste o diapasão de 128 Hz no osso. “Avise quando parar.”
  - Mexa o dedão, segurando pelos lados.
  - Desenhe a área alterada em um boneco.
blocos:
  - "conceito:O exame que depende inteiramente do paciente"
  - "perola:1"
  - "manobra:Exame da sensibilidade, da coordenação e do equilíbrio estático"
  - "checklist:Sensibilidade e coordenação em 10 passos"
:::

::: gaveta
titulo: "Que desenho é esse?"
resumo: Cada borda aponta um lugar
pontos:
  - "**Bota e luva:** nervos, os mais compridos primeiro."
  - "**Linha no tronco:** medula. Costuma vir com fraqueza e urina presa."
  - "**Dor some, tato fica:** parte da medula."
  - "**Fraqueza de um lado, dor perdida do outro:** metade da medula (Brown-Séquard)."
  - "**Face de um lado, corpo do outro, com vertigem:** bulbo."
  - "**Meio corpo, com a face:** tálamo ou cérebro, do lado oposto."
blocos:
  - "conceito:Cinco perguntas que definem a síndrome"
  - "tabela:Os padrões de perda que se reconhecem à beira do leito"
  - "ilustracao:sensibilidade-e-coordenacao-1"
  - "conceito:Lendo a tabela: três detalhes que decidem"
:::

::: gaveta
titulo: As duas estradas da medula
resumo: Por que uma sensação some e a outra fica
pontos:
  - "**Por trás, sem cruzar na medula:** vibração e posição."
  - "**Pela frente, depois de cruzar:** dor e temperatura."
  - Queixa no tronco ou no membro quase todo pede as **quatro** sensações.
imagem: fig-47-2
blocos:
  - "ilustracao:fig-47-2"
  - "pense:1"
:::

::: gaveta
titulo: Tato, dor e temperatura
resumo: Algodão, palito e dois tubos
pontos:
  - "**Tato:** algodão, de leve, sem esfregar."
  - "**Dor:** objeto sem ponta, descartável. Nunca agulha."
  - "**Temperatura:** um tubo frio e um morno. O cabo frio do diapasão também serve."
  - A dor mostra a área de uma raiz melhor do que o tato.
blocos:
  - "conceito:Tato, dor e temperatura: técnica e material"
:::

::: gaveta
titulo: Vibração e posição
resumo: Diapasão no osso, dedão pelos lados
pontos:
  - "**Diapasão de 128 Hz**, na ponta de um osso. Ele avisa quando parar."
  - Compare os dois lados. A idade diminui o tempo.
  - "**Posição:** segure o dedo pelos lados e mexa devagar, poucos graus."
imagem: fig-47-5
blocos:
  - "conceito:A vibratória e um diapasão diferente do dos ouvidos"
  - "conceito:Posição segmentar, pressão e dor profunda"
  - "ilustracao:fig-47-5"
:::

::: gaveta
titulo: Mapa da pele
resumo: Os pontos que vale saber de cor
pontos:
  - "**Polegar:** C6. **Dedo médio:** C7. **Dedo mínimo:** C8."
  - "**Mamilo:** T4. **Umbigo:** T10."
  - "**Tornozelo por dentro:** L4. **Dorso do pé:** L5. **Calcanhar por fora:** S1."
blocos:
  - "conceito:Dermátomos: referência de consulta, não lista de decorar"
:::

::: gaveta
titulo: Coordenação
resumo: Dedo no nariz, calcanhar no joelho, mãos que viram
pontos:
  - "**Antes, veja a força.** Abaixo do grau 4, o teste não vale."
  - "**Dismetria:** o dedo passa do alvo ou para antes."
  - "**Tremor de intenção:** cresce perto do alvo."
  - "**Disdiadococinesia:** as mãos não alternam no ritmo."
imagem: fig-47-3
blocos:
  - "conceito:As três provas, e o que cada uma pode mostrar"
  - "sinal:Dismetria (prova índex-nariz)"
  - "ilustracao:fig-47-3"
  - "sinal:Disdiadococinesia"
:::

::: gaveta
titulo: Cerebelo
resumo: Do mesmo lado da lesão
pontos:
  - O achado mais comum é a **marcha**, e ela pode ser o único.
  - Procure também nistagmo, fala arrastada e músculo mole.
  - Nos braços e pernas, o sinal fica do **mesmo lado** da lesão.
blocos:
  - "conceito:Os quatro sinais cerebelares e a regra do mesmo lado"
  - "conceito:As quatro síndromes cerebelares"
:::

::: gaveta
titulo: Prova de Romberg
resumo: Quanto a pessoa dependia dos olhos
pontos:
  - Descalço, pés juntos. Alguns segundos de olhos abertos, depois até 60 de olhos fechados.
  - "**Cai na hora, para qualquer lado:** os pés não sentem."
  - "**Demora, e cai sempre para o mesmo lado:** labirinto."
  - "**Já balançava antes:** cerebelo. A prova é negativa."
imagem: fig-47-4
blocos:
  - "conceito:O que Romberg testa, e o que ele não testa"
  - "sinal:Prova de Romberg positiva"
  - "ilustracao:fig-47-4"
  - "conceito:Quando a prova é positiva: o problema da definição"
:::

::: gaveta
titulo: O pé de quem tem diabetes
resumo: O fio que mostra o risco
pontos:
  - Deitado, olhos fechados. Encoste o fio reto na pele até ele dobrar, por 1 segundo.
  - Teste embaixo da base do dedão e do dedo mínimo, fora de ordem.
  - "**Não sentiu:** mais risco de ferida."
  - "**Sentiu sempre:** amputação é bem menos provável."
blocos:
  - "tabela:Sensibilidade, neuropatia e pé diabético"
  - "conceito:O monofilamento: um instrumento, sua origem e seus limites"
:::

::: gaveta
titulo: Objeto na mão
resumo: Quando o problema está no cérebro
pontos:
  - Só faz sentido se o tato, a dor e a posição estiverem bons.
  - "**Chave na mão, olhos fechados:** não reconhecer aponta o lobo parietal do outro lado."
  - "**Dois toques ao mesmo tempo:** quem só percebe um lado ignora o outro."
nivel: completo
blocos:
  - "conceito:As sensações corticais"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis enganos de quem tem pressa
passos:
  - Dar a resposta dentro da pergunta.
  - Testar só o algodão quando a queixa pega o tronco.
  - Chamar de Romberg qualquer balanço.
  - Esperar Romberg positivo no cerebelo.
  - Testar coordenação em braço fraco.
  - Segurar o dedão por cima e por baixo.
blocos:
  - "conceito:Seis erros no exame da sensibilidade e da coordenação"
  - "perola:2"
  - "relampago:1"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as frases finais
nivel: completo
blocos:
  - "cena:1"
  - "conceito:Quanto os examinadores concordam: o exame menos reprodutível do guia"
  - "conceito:Onde este tópico encontra os outros"
  - "resumo:1"
:::
