---
topico: abdome/exame-do-abdome/percussao-do-abdome
revisao: pendente
minutos: 8
caso:
  titulo: '"É barriga de chope"'
  texto: >-
    Homem de 52 anos. A calça não fecha há um mês. Bebe todos os dias, há muitos anos. "Engordei nove
    quilos, é chope." Os amigos riem.
  figura: deitado-costas
---

::: pergunta
titulo: O que não combina com gordura?
texto: Olhe o corpo inteiro dele, e não só a barriga.
figura: deitado-costas
opcoes:
  - texto: Os braços finos
    certa: true
    retorno: Quem engorda, engorda por inteiro.
  - texto: A bebida todos os dias
    retorno: Ela aponta uma causa, e você vai voltar a isso. Mas quem bebe também pode só engordar.
  - texto: Os nove quilos em um mês
    retorno: É rápido, e já incomoda. Só que o peso não conta de que é feito. Procure no corpo o que a gordura não faria.
explica: >-
  Barriga grande com braços finos pede outra explicação: ar, massa ou **líquido**. É a percussão que
  começa a separar.
:::

::: examina
titulo: Primeiro, uma barriga saudável
texto: Ligue o som e bata nos pontos. Quase tudo soa igual. Onde o som fica surdo?
figura: cintura
figuraDepois: barriga-visceras
gesto: percutir
minimo: 4
pontos:
  - { nome: "Costelas direitas, embaixo", x: 0.2, y: 0.33, som: percussao-macica, certa: true, resposta: "Som seco e curto. O dedo sente a parede dura." }
  - { nome: "Boca do estômago", x: 0.5, y: 0.28, som: percussao-timpanica, resposta: "Som de tambor, com nota." }
  - { nome: "Costelas esquerdas, embaixo", x: 0.8, y: 0.33, som: percussao-timpanica, resposta: "Som de tambor, com nota." }
  - { nome: "Em volta do umbigo", x: 0.49, y: 0.6, som: percussao-timpanica, resposta: "Som de tambor, com nota." }
  - { nome: "Embaixo, à direita", x: 0.24, y: 0.79, som: percussao-timpanica, resposta: "Som de tambor, com nota." }
  - { nome: "Embaixo, à esquerda", x: 0.76, y: 0.79, som: percussao-timpanica, resposta: "Som de tambor, com nota." }
  - { nome: "Acima do púbis", x: 0.5, y: 0.9, som: percussao-timpanica, resposta: "Som de tambor, com nota." }
botao: É aqui que fica surdo
perto: Aqui há nota de tambor. Procure um som seco, que morre logo.
explica: >-
  **Tambor é ar, e o intestino está cheio de ar.** Surdo é tudo o que não é ar: aqui, o fígado. A cada
  batida, pergunte: este som está no lugar certo?
depois:
  - { forma: letra, x: 0.24, y: 0.25, texto: A, rotulo: "Fígado: surdo" }
  - { forma: letra, x: 0.56, y: 0.29, texto: B, rotulo: "Estômago: tambor" }
  - { forma: letra, x: 0.48, y: 0.62, texto: C, rotulo: "Intestino: tambor" }
:::

::: examina
titulo: Agora, a barriga dele
texto: Comece no umbigo e ande para os lados. Onde o tambor acaba?
figura: barriga-batraquio
gesto: percutir
minimo: 3
pontos:
  - { nome: "Umbigo", x: 0.44, y: 0.58, som: percussao-timpanica, resposta: "Som de tambor, com nota." }
  - { nome: "Um palmo à direita dele", x: 0.26, y: 0.58, som: percussao-timpanica, resposta: "Ainda há nota de tambor." }
  - { nome: "Um palmo à esquerda dele", x: 0.62, y: 0.58, som: percussao-timpanica, resposta: "Ainda há nota de tambor." }
  - { nome: "Flanco direito", x: 0.08, y: 0.6, som: percussao-macica, certa: true, resposta: "Seco. O dedo sente a parede dura." }
  - { nome: "Flanco esquerdo", x: 0.82, y: 0.6, som: percussao-macica, certa: true, resposta: "Seco. O dedo sente a parede dura." }
  - { nome: "Boca do estômago", x: 0.44, y: 0.3, som: percussao-timpanica, resposta: "Som de tambor, com nota." }
botao: O tambor acaba aqui
perto: Aqui ainda há nota de tambor. Continue andando para o lado.
explica: |
  Tambor no meio, surdo dos **dois** lados. É o desenho do líquido.

  Mas surdo no flanco não confirma nada: muita gente sem líquido também o tem. Quem ajuda é o contrário.
  **Tambor nos flancos** diminui um pouco a probabilidade de ascite (RV 0,3).
depois:
  - { forma: ponto, x: 0.08, y: 0.6, cor: alerta, rotulo: Surdo }
  - { forma: ponto, x: 0.82, y: 0.6, cor: alerta }
  - { forma: ponto, x: 0.44, y: 0.58, cor: azul, rotulo: Tambor }
:::

::: pergunta
titulo: Por que o meio soa como tambor?
texto: Esta é a barriga dele, cortada e vista dos pés. Ele está deitado de costas.
figura: corte-deitado
opcoes:
  - texto: O líquido do meio é mais fino
    retorno: O líquido é igual em toda parte. Procure no desenho o que está logo abaixo do umbigo.
  - texto: As alças com ar boiam
    certa: true
    retorno: Boias em uma piscina.
  - texto: O estômago ocupa o centro
    retorno: Ele fica mais alto, perto das costelas. No umbigo moram as alças do intestino, com ar dentro.
explica: >-
  **O ar sobe, a água desce.** Com ele de costas, o ponto mais alto é o umbigo. O líquido livre na
  barriga se chama **ascite**.
:::

::: pergunta
titulo: Você vira o paciente
texto: >-
  Ele deita sobre o lado direito. O flanco **esquerdo**, que estava surdo, agora ficou em cima. Que som
  você espera ali?
figura: deitado-lado
opcoes:
  - texto: Surdo, como estava antes
    retorno: Assim faria um cisto ou um tumor, que não saem do lugar. Líquido solto escorre.
  - texto: Tambor
    certa: true
    retorno: As alças subiram, e a água desceu.
  - texto: Metade surdo, metade tambor
    retorno: Isso acontece na fronteira, que fica na horizontal. O flanco de cima é o ponto mais alto de todos.
explica: >-
  A fronteira andou: é a **macicez móvel**. Líquido que muda de lugar é líquido **livre**. Se o surdo
  não anda, pense em cisto de ovário ou em líquido preso.
depois:
  figura: corte-de-lado
  marcas:
    - { forma: letra, x: 0.41, y: 0.25, texto: A, rotulo: "Alças com ar: tambor" }
    - { forma: letra, x: 0.46, y: 0.72, texto: B, cor: azul, rotulo: "Líquido: surdo" }
:::

::: pergunta
titulo: Ache o erro do colega
texto: >-
  Ele virou o paciente, bateu na mesma hora e ouviu surdo no flanco de cima. Anotou: "macicez não móvel".
opcoes:
  - texto: Bateu fraco demais
    retorno: No abdome se bate leve mesmo, porque a parede é macia. O problema foi outro, e envolve o relógio.
  - texto: Virou para o lado errado
    retorno: Vale virar para qualquer lado, e depois para o outro. Falta uma coisa entre virar e bater.
  - texto: Não esperou a água descer
    certa: true
    retorno: O líquido não é rápido.
explica: >-
  **Vire, espere alguns segundos e só então bata.** Uma dica: marque a fronteira com caneta antes de
  virar. Assim você vê a linha mudar de lugar.
:::

::: pergunta
titulo: São três mãos. Para que serve a do meio?
texto: >-
  Uma mão dá um peteleco no flanco. A outra espera a onda do lado oposto. A terceira é de um auxiliar.
figura: piparote
opcoes:
  - texto: Segurar a gordura da parede
    certa: true
    retorno: Senão, é ela que leva a onda.
  - texto: Empurrar o líquido para o lado
    retorno: A borda da mão não move litros de líquido. Ela aperta só a parede, e é isso que interessa.
  - texto: Sentir a onda passar pelo meio
    retorno: Quem sente é a mão espalmada, do outro lado. A do meio está ali para impedir um engano.
explica: >-
  É o **piparote**. Com a mão no meio, a onda sentida aumenta bastante a probabilidade de ascite
  (RV 5,0). Ele só aparece com **muito** líquido, em geral mais de 3 litros.
:::

::: pergunta
titulo: Agora, olhe para longe da barriga
texto: Um achado simples, quando falta, torna a ascite bem menos provável. Qual?
opcoes:
  - texto: Flancos saltados
    retorno: Ajudam um pouco quando faltam. Mas gordura também salta nos flancos. Procure mais embaixo no corpo.
  - texto: Umbigo para fora
    retorno: Ele aparece com muito líquido, ou em uma hérnia. A falta dele diz pouco. Procure mais embaixo no corpo.
  - texto: Pernas inchadas
    certa: true
    retorno: A maioria das pessoas com ascite tem.
explica: >-
  Pernas **sem** inchaço diminuem bastante a probabilidade de ascite (RV 0,2). As dele estão inchadas até
  o joelho, e isso aumenta um pouco a probabilidade (RV 3,8).
:::

::: pergunta
titulo: Surdo só no meio, embaixo
texto: >-
  Outro paciente: idoso, sonolento, não urina desde ontem. A barriga soa surda **abaixo do umbigo**, e
  os flancos são tambor. O primeiro passo?
opcoes:
  - texto: Esvaziar a bexiga e bater de novo
    certa: true
    retorno: Se o surdo sumir, era urina presa.
  - texto: Puncionar para colher o líquido
    retorno: Cuidado. Líquido livre desceria para os flancos. Uma agulha ali pode furar a bexiga.
  - texto: Pedir uma tomografia por suspeita de tumor
    retorno: Uma massa também soa surda ali. Mas existe um teste mais simples, feito agora mesmo, ao lado da cama.
explica: >-
  Três coisas imitam ascite: **bexiga cheia**, **alças cheias de líquido** e **cisto de ovário**. A
  primeira some quando a pessoa urina. O cisto não muda com a posição.
:::

::: pergunta
titulo: O teto do fígado está baixo
texto: >-
  Você desce batendo pelo tórax direito dele. O som claro só vira surdo no **7º espaço**. O normal é no
  5º ou no 6º. O que isso diz do fígado?
figura: figado-costelas
marcas:
  - { forma: linha, x1: 0.2, y1: 0.32, x2: 0.62, y2: 0.32, cor: ok, rotulo: "Limite normal" }
  - { forma: linha, x1: 0.2, y1: 0.5, x2: 0.62, y2: 0.5, cor: alerta, rotulo: "Limite dele" }
opcoes:
  - texto: Cresceu para baixo
    retorno: É a ideia mais tentadora. Mas o que desceu foi o teto. Fígado que cresce empurra a borda de baixo.
  - texto: Encolheu
    certa: true
    retorno: Ou caiu, em gente muito magra.
  - texto: Está normal, só mais fundo
    retorno: Um fígado fundo soaria mais fraco, na mesma altura de sempre. O que mudou foi onde o surdo começa.
explica: >-
  Na cirrose, isso pesa muito. A mão pode sentir uma borda dura, e só a percussão descobre que o fígado
  **encolheu**. O limite de cima se acha batendo, e o de baixo, palpando.
:::

::: pergunta
titulo: O tambor que sumiu à esquerda
texto: >-
  Na pessoa saudável, este ponto é tambor: a bolha de ar do estômago. Nele, soa **surdo**. Quem ocupou
  o lugar?
figura: traube-livre
marcas:
  - { forma: ponto, x: 0.64, y: 0.44, cor: alerta, rotulo: Surdo nele }
opcoes:
  - texto: O fígado, que aumentou
    retorno: O dele encolheu, você acabou de ver. E o fígado mora do outro lado.
  - texto: O líquido da barriga
    retorno: Deitado, o líquido desce para o fundo, e o ar do estômago fica em cima. Algo sólido chegou ali.
  - texto: O baço, que cresceu
    certa: true
    retorno: Ele cresce nessa direção.
explica: >-
  É o **Traube ocupado**. Aumenta um pouco a probabilidade de baço grande (RV 2,1). Confirme com a mão:
  estômago cheio e excesso de peso também calam esse tambor.
depois:
  figura: traube-baco
:::

::: pergunta
titulo: Um tambor onde deveria ser surdo
texto: >-
  Pronto-socorro. Homem com dor súbita, "uma facada", e a barriga dura. Você bate **sobre o fígado** dele
  e ouve isto.
som: percussao-timpanica
tracados:
  - { curva: nota-macica, rotulo: O esperado sobre o fígado }
  - { curva: nota-timpanica, rotulo: O que você ouviu }
opcoes:
  - texto: Os gases da dor subiram até ali
    retorno: Uma alça pode se meter na frente do fígado, é verdade. Mas ela não dá facada nem deixa a barriga dura.
  - texto: Há ar solto na barriga
    certa: true
    retorno: Uma víscera furou.
  - texto: O fígado dele encolheu
    retorno: Fígado muito pequeno também pode soar assim, sem dor nenhuma. A facada conta outra história.
explica: >-
  É o **sinal de Jobert**: ar entre o fígado e o diafragma. **É emergência:** jejum, acesso na veia,
  analgesia, antibiótico, imagem e cirurgião, agora.
:::

::: pergunta
titulo: Então, engordou de quê?
texto: >-
  Volte ao homem do chope. Álcool há anos, líquido livre, fígado pequeno, baço grande, pernas inchadas.
  O que fazer?
opcoes:
  - texto: Ultrassom, sangue e punção do líquido
    certa: true
    retorno: Primeira ascite se analisa.
  - texto: Diurético, e voltar daqui a um mês
    retorno: Ele pode até precisar de diurético. Só que antes é preciso saber que líquido é esse, e por que ele está ali.
  - texto: Dieta, exercício e menos chope
    retorno: Parar de beber é essencial. Mas os nove quilos são água, e dieta não a tira de lá.
explica: |
  Pense em **cirrose com hipertensão na veia porta**.

  **O que não pode esperar:** febre, dor na barriga ou confusão. O líquido pode estar infectado, e a
  punção é no mesmo dia.
:::

::: fim
titulo: Eram nove quilos de água
desfecho: >-
  O ultrassom mostrou o fígado encolhido e o líquido. Ele começou o tratamento, parou de beber e a calça
  voltou a fechar.
linhas:
  - "**Tambor é ar.** Surdo é tudo o que não é ar."
  - "**Vire, espere e bata.** Líquido livre muda de lugar."
  - "**Tambor sobre o fígado, com dor súbita:** perfuração."
:::

::: resumo
linhas:
  - "**Bata leve,** nas nove regiões, e pergunte se o som está no lugar certo."
  - "**Flancos surdos?** Vire, espere e bata de novo. Olhe as pernas."
  - "**Surdo embaixo do umbigo?** Peça que urine e repita."
imagem: percussao-do-abdome-1
:::

::: gaveta
titulo: Como percutir a barriga
resumo: Mais leve que no tórax, e sempre na mesma ordem
passos:
  - Só depois de auscultar. Paciente deitado, você à direita.
  - "Bata leve: a parede é macia, e os órgãos estão perto."
  - Olhe o rosto dele. Dor com a batida leve já é um sinal.
  - Percorra as nove regiões, sempre na mesma ordem.
  - "Fígado: desça pelo tórax direito até o som ficar surdo."
  - "Baço: percuta o espaço de Traube, na base esquerda."
  - Barriga grande? Procure líquido.
  - Surdo embaixo do umbigo? Peça que urine e repita.
  - O que dói fica por último.
blocos:
  - "conceito:Dois sons e uma pergunta"
  - "perola:1"
  - "manobra:Percussão sistemática do abdome"
  - "checklist:Percussão do abdome em 10 passos"
:::

::: gaveta
titulo: A barriga cresceu de quê?
resumo: Gás, líquido, massa ou gordura
pontos:
  - "**Gás:** tambor por toda parte, alto demais."
  - "**Líquido:** surdo dos lados, tambor no centro. Muda com a posição."
  - "**Massa, útero, bexiga:** surdo em uma área com limites. Não muda com a posição."
  - "**Gordura:** tambor abafado, sem fronteira que ande."
sons:
  - { arquivo: percussao-timpanica, nome: Tambor }
  - { arquivo: percussao-macica, nome: Surdo }
blocos:
  - "pense:1"
:::

::: gaveta
titulo: Macicez móvel
resumo: A fronteira que anda quando ele vira
passos:
  - "De costas, percuta do ponto mais alto até um flanco. Marque onde o tambor vira surdo."
  - Vire o paciente sobre o lado direito.
  - Espere alguns segundos.
  - Percuta de novo, do lado de cima até o de baixo.
  - "Repita para o outro lado: o resultado deve se inverter."
imagem: fig-25-2
blocos:
  - "conceito:O que a percussão procura na ascite"
  - "manobra:Pesquisa de macicez móvel"
  - "sinal:Macicez móvel"
  - "ilustracao:fig-25-2"
  - "relampago:1"
:::

::: gaveta
titulo: Piparote
resumo: Três mãos, para muito líquido
pontos:
  - "**Uma mão** dá o peteleco. **Outra** espera a onda, espalmada no flanco oposto."
  - "**A do auxiliar** aperta a linha do meio com a borda, para segurar a gordura."
  - "**Vale para grandes ascites,** em geral mais de 3 litros."
imagem: fig-25-3
blocos:
  - "manobra:Sinal do piparote e semicírculo de Skoda"
  - "sinal:Sinal do piparote"
  - "ilustracao:fig-25-3"
  - "perola:2"
:::

::: gaveta
titulo: O que imita ascite
resumo: Bexiga, alças e cisto de ovário
pontos:
  - "**Bexiga cheia:** surdo no meio, embaixo. Some quando a pessoa urina."
  - "**Alças cheias de líquido:** na diarreia, imitam até a macicez móvel."
  - "**Cisto de ovário:** surdo no meio, tambor nos lados. Não muda com a posição."
blocos:
  - "perola:3"
:::

::: gaveta
titulo: Limites do fígado
resumo: O de cima se percute, o de baixo se palpa
pontos:
  - "**Limite de cima:** 5º ou 6º espaço, à direita. Mais baixo é fígado pequeno ou caído."
  - "**Medida normal:** 6 a 12 cm na linha hemiclavicular, 4 a 8 cm na linha do esterno."
  - "**No epigástrio,** a borda normal já fica 3 a 5 cm abaixo das costelas."
  - "**É estimativa:** examinadores experientes diferem, em média, 8 cm."
blocos:
  - "ilustracao:percussao-do-abdome-1"
  - "conceito:O limite superior"
  - "conceito:A borda inferior e a medida"
  - "entendimento:Por que a hepatimetria é um índice, e não uma medida"
:::

::: gaveta
titulo: Espaço de Traube e baço
resumo: O tambor da base esquerda, e quem o cala
pontos:
  - "**Traube livre:** tambor. É o normal."
  - "**Traube ocupado:** surdo. Pense no baço, e também em estômago cheio, derrame e coração grande."
  - "**Castell e Nixon:** outros pontos de percussão do baço. Ajudam pouco (RV 1,7 e 2,0, quase não mudam a probabilidade)."
  - "**A palpação vale muito mais:** aumenta bastante a probabilidade (RV 8,5)."
imagem: fig-25-4
blocos:
  - "conceito:Traube livre, Traube ocupado"
  - "sinal:Traube ocupado"
  - "ilustracao:fig-25-4"
  - "conceito:Percussão do baço, e até onde ela chega"
:::

::: gaveta
titulo: Tambor sobre o fígado
resumo: Sinal de Jobert e os imitadores
pontos:
  - "**Com dor súbita e barriga dura:** víscera perfurada. Emergência."
  - "**Sem dor:** uma alça na frente do fígado, ou fígado muito pequeno."
blocos:
  - "conceito:Timpanismo onde deveria haver macicez"
  - "sinal:Sinal de Jobert"
:::

::: gaveta
titulo: Erros comuns
resumo: Seis jeitos de se enganar
passos:
  - Bater com a força do tórax.
  - Diagnosticar fígado grande só pela medida.
  - Sentir a borda no epigástrio e chamar de fígado aumentado.
  - Percutir assim que o paciente vira.
  - Fazer o piparote sem a mão do meio.
  - Esquecer a bexiga.
blocos:
  - "conceito:Seis erros que estragam a percussão do abdome"
:::

::: gaveta
titulo: Quanto vale cada achado
resumo: Os números da ascite
nivel: completo
pontos:
  - "**Piparote:** aumenta bastante a probabilidade (RV 5,0). A ausência diminui um pouco (RV 0,5)."
  - "**Edema nas pernas:** aumenta um pouco (RV 3,8). A ausência diminui bastante (RV 0,2)."
  - "**Macicez móvel:** aumenta um pouco (RV 2,3). A ausência diminui um pouco (RV 0,4)."
  - "**Flancos surdos:** não ajudam. A ausência diminui um pouco (RV 0,3)."
blocos:
  - "tabela:O que cada achado vale na ascite"
  - "conceito:Lendo a tabela da ascite"
:::

::: gaveta
titulo: Quanto líquido é preciso
resumo: O exame não enxerga pouco
nivel: completo
pontos:
  - "**Menos de 500 mL:** o exame falha. Peça ultrassom."
  - "**De 500 a 1.100 mL:** a macicez móvel começa a aparecer."
  - "**Mais de 3 litros:** o piparote aparece."
  - "**Para acompanhar:** circunferência no umbigo, peso e urina de 24 horas, todo dia na mesma hora."
blocos:
  - "conceito:Quanto líquido é preciso para que a percussão perceba"
:::

::: gaveta
titulo: Caso e resumo do guia
resumo: A cena de abertura e as frases finais
nivel: completo
blocos:
  - "cena:1"
  - "conceito:Onde este tópico encontra os outros"
  - "resumo:1"
:::
