#import "../modelo.typ": *

#capitulo("A entrevista clínica", id: "a-entrevista-clinica",
  pergunta: "O que perguntar primeiro, e quando ficar calado?")

#dino("apontando", "Comece ouvindo")[O diagnóstico quase sempre já está na história. Seu primeiro trabalho não é perguntar, é deixar o paciente contar.]

=== Por que a conversa vale tanto

Imagine que você precisa desenhar o mapa de um lugar onde nunca esteve. O paciente esteve lá. Ele tem a memória, e você tem o papel e o lápis. A *anamnese* é esse mapa, desenhado a quatro mãos. O nome diz isso: vem do grego e significa trazer a memória de volta. #idx("anamnese")

Nenhum aparelho do hospital rende tanto quanto essa conversa. Os estudos mudam de número conforme o serviço e os pacientes, mas apontam na mesma direção.

#tabela("De onde sai o diagnóstico", (2.1fr, 1fr, 1fr, 1fr),
  [O que foi estudado], [Só com a história], [O exame físico soma], [Os exames somam],
  [Síntese da literatura clássica], [*80 a 85%*], [8 a 10%], [O restante],
  [Estudo inglês clássico], [*82%*], [9%], [9%],
  [Ambulatório brasileiro de clínica médica], [*78,1%*], [11,9%], [10,0%],
  [Estudo inglês mais rigoroso], [*56%*], [Sobe para 73%], [O restante],
)

Mesmo no estudo mais modesto, mais da metade dos diagnósticos estava pronta antes de o médico encostar no paciente. A consequência é prática: quem conduz mal a entrevista perde a maior parte do que a consulta tinha a oferecer. Exame nenhum conserta isso depois.

=== O que acontece enquanto o paciente fala

A entrevista não é só coleta de dados. Três processos correm juntos, e você responde pelos três.

- *Você reconstrói os fatos.* O que aconteceu, em que ordem, com que palavras.
- *Você constrói o vínculo.* A relação começa no primeiro contato. Perdida essa hora, é difícil recuperar depois.
- *Você já está raciocinando.* As hipóteses aparecem nos primeiros segundos. Isso é normal e útil. O risco é deixar a primeira hipótese escolher as perguntas.

A anamnese completa tem sete partes: identificação, queixa principal, história da doença atual, interrogatório sintomatológico, antecedentes, hábitos de vida e condições sociais. Não se preocupe em decorar a lista agora. Este capítulo cuida da moldura. Os próximos três preenchem o quadro.

=== Antes da primeira pergunta

A consulta começa antes da consulta. O jeito de chamar, a sala arrumada, você de pé para receber: tudo isso já comunica. O nome disso é *acolhimento*. #idx("acolhimento")

- Chame a pessoa pelo nome. Se ela usa nome social, é esse o nome.
- Use "senhor" ou "senhora" até ela dizer como prefere. Nunca "vovô" ou "vozinha".
- Levante-se, apresente-se e diga o seu nome.
- Pergunte se ela quer o acompanhante na sala.
- No leito, sente-se. Falar na altura dos olhos diminui a sensação de vulnerabilidade de quem está deitado.

E lembre: consulta de corredor é incompleta por construção. Tirar diagnóstico dali é adivinhação.

#figura("fig-01-1", largura: 100%)[Cadeiras iguais, olhos na mesma altura e nada no meio. Antes da primeira pergunta, o corpo do médico já disse que há tempo para ouvir.]

#figura("fig-01-2", largura: 100%)[Agora, com a tela no meio. Ninguém saiu do lugar, mas o olhar saiu, e a conversa para. Anote pouco e volte a olhar.]

=== Identificação não é burocracia

Ela parece preenchimento de ficha. Na prática, muda as probabilidades de tudo o que vem depois. Três itens fazem trabalho pesado: #idx("identificação do paciente")

- *Idade.* Cada faixa tem o seu repertório de doenças.
- *Onde nasceu, onde mora, por onde viajou.* Doença de Chagas, esquistossomose e malária seguem a geografia.
- *O que faz, e como faz.* Escrever "pedreiro" não basta. O detalhe do trabalho está no #ver("antecedentes-e-habitos").

Complete com nome sem abreviações, sexo e gênero, cor ou etnia, estado civil, naturalidade, residência, nome da mãe, responsável quando houver, religião e plano ou instituição de saúde. Anote a data e, se o quadro muda rápido, também a hora.

Registre ainda *quem contou a história* e o quanto ela parece confiável. O paciente confuso, a criança e o idoso com déficit de memória dependem de outra pessoa. "História obtida com o filho, que não mora com a mãe" vale mais do que parece: quem ler depois precisa saber se o relato é de primeira mão. #idx("fonte da história e confiabilidade")

=== Abra largo, afunile depois

Volte ao mapa. Se você começa perguntando pela rua três, nunca descobre que existia um rio. Primeiro o paciente desenha o contorno. Depois você completa os detalhes.

#figura("a-entrevista-clinica-1", largura: 100%)[A entrevista abre larga, com perguntas abertas, e vai se fechando com perguntas dirigidas. Repare na etapa 4: você devolve a história antes de encerrar.]

#fazer("A entrevista, do começo ao fim")[
+ Arrume a sala e o material antes de chamar. Garanta silêncio e privacidade.
+ Receba de pé, cumprimente pelo nome e diga o seu.
+ Pergunte sobre o acompanhante e acomode os dois.
+ Faça a identificação. Ela quebra o gelo e já orienta o raciocínio.
+ Abra com uma pergunta ampla: "o que trouxe o senhor aqui hoje?"
+ Deixe contar, sem interromper. Sustente com um aceno, um "e depois?".
+ Respeite o silêncio. Pode ser emoção, pode ser a memória trabalhando.
+ Só quando a narrativa acabar, passe às perguntas dirigidas.
+ Confirme o sentido de cada termo popular antes de traduzi-lo.
+ Resuma em voz alta e peça correção.
+ Pergunte se falta algo e explique os próximos passos.
]

Quanto tempo o médico costuma aguentar calado? Em 74 consultas cronometradas, a primeira interrupção veio em média aos *18 segundos*. Esse é o tempo medido, não o recomendado. Antes de aprender qualquer técnica, aprenda a esperar mais do que isso.

=== Três jeitos de pedir a mesma informação

#tabela("Pergunta aberta, dirigida e indutora", (0.8fr, 1.7fr, 2.2fr),
  [Tipo], [Exemplo], [O que ela produz],
  [*Aberta*], ["Como é essa dor?"], [Qualidade, intensidade e contexto nas palavras dele. Mostra o que ele acha importante],
  [*Dirigida*], ["Essa dor aparece quando o senhor caminha?"], [Um dado preciso, que a narrativa não trouxe. Boa depois da fala livre],
  [*Indutora*], ["Essa dor aperta quando o senhor caminha, não é?"], [A resposta que você já esperava. Contamina a história],
)

A pergunta indutora é o examinador desenhando no lugar do paciente. Ela tem dois disfarces: "o senhor está com falta de ar, não é?" e "o senhor não está com falta de ar, não é mesmo?". Os dois estão errados. A forma certa é a mais simples: "o senhor sente falta de ar?".

#pegadinha["Como está a sua falta de ar hoje?" também induz. A frase já parte do princípio de que a falta de ar existe.]

=== As seis técnicas que você vai usar

Comunicar-se bem é, antes de tudo, ouvir bem. Esse ouvir atento, que mostra à pessoa que ela está sendo valorizada, chama-se *escuta ativa*. Ela se faz com seis ferramentas. #idx("escuta ativa", "técnicas de entrevista")

#tabela("Qual técnica, e em que hora", (0.95fr, 2fr, 2fr),
  [Técnica], [O que é], [Quando usar],
  [*Silêncio*], [Calar e esperar], [Paciente emocionado ou organizando as ideias. Ruim com quem fala demais],
  [*Facilitação*], [Encorajar sem dar tema: "continue", um aceno de cabeça], [Narrativa que hesita ou perde o fio],
  [*Esclarecimento*], [Pedir que defina melhor o que disse], [Termos com vários sentidos, como "tontura"],
  [*Reafirmação*], [Devolver as palavras importantes dele], [Mostrar que entendeu e reanimar a conversa. Também se chama reflexão],
  [*Apoio*], ["Eu compreendo"], [Insegurança e medo. Não vale prometer diagnóstico ou prognóstico],
  [*Confronto*], [Apontar o que você notou: "o senhor parece irritado"], [Quando a fala diz uma coisa e o corpo diz outra. Com parcimônia],
)

Nenhuma técnica é gratuita. Confronto demais soa como grosseria. Apoio cedo demais vira promessa que você ainda não pode fazer.

=== Feche devolvendo a história

Mostre o mapa pronto e pergunte se está certo. É o *resumo de checagem*: você conta a história que entendeu e termina com "entendi bem?" e "falta alguma coisa?". #idx("resumo de checagem", "agenda oculta")

Esse minuto faz três coisas. Corrige a cronologia, porque só o paciente sabe se a dor veio antes ou depois da viagem. Prova que você escutou. E abre espaço para o que ele ainda não teve coragem de dizer.

Esse conteúdo tardio tem nome: *agenda oculta*. É o motivo real da consulta, que só aparece quando a confiança já existe. Os temas mais comuns são sexualidade, uso de drogas, violência doméstica, dinheiro, medo da morte, distúrbios alimentares e saúde mental.

Uma palavra muda o peso da conversa. "O senhor entendeu?" cobra do paciente. "Será que eu fui claro?" cobra de você. Prefira a segunda.

=== Do que ele disse ao que você escreve

A história clínica não é a transcrição da conversa. É o que sobra depois que você definiu o sentido de cada palavra e conferiu se as ligações entre os fatos se sustentam.

- *Nas palavras dele:* o motivo da consulta, entre aspas quando a frase importa.
- *Em linguagem clínica:* todo o resto, depois de confirmar o sentido.
- *Em ordem de tempo*, com as relações de causa e efeito claras.
- *Sem excesso* de "o paciente refere", "o paciente conta" e "sic".

Cuidado com o rótulo pronto. Um homem vê sangue nas fezes e diz que são hemorroidas. Vindo dele, é compreensível. Vindo de você, sem um exame anorretal, é imperdoável: pode ser um tumor que ainda tem cura. *Rótulo não é queixa.* Se ele diz "pressão alta" ou "menopausa", procure o sintoma escondido embaixo do nome.

A exceção: se o diagnóstico já foi feito ou ele veio encaminhado, registre o motivo do encaminhamento. Esse é um fato que dá para verificar.

#procurar(titulo: "Sinais de que a história pode não ser confiável")[
- *Negativa seca sobre hábitos.* "Não bebo", sem mais nada, não encerra o assunto.
- *Omissão por medo.* Esconder sintomas por receio do tratamento é mais frequente do que inventá-los.
- *Datas que não fecham.* Uma vez é esquecimento. Repetido, é um dado.
- *Conclusão no lugar do fato.* "Foi da comida", "isso é do nervoso".
- *Concordância com tudo.* Um "sim" educado pode ser só educação. Muita gente finge que entendeu.
- *Audição ou memória ruins.* Parte das histórias "confusas" é história mal ouvida.
]

Diante de um desses sinais, não desqualifique o relato. Registre a fonte, procure outra pessoa ou documento e volte ao assunto em outro dia.

#alem("Quando o paciente fala demais")[
O silêncio, que ajuda quase todos, aqui alimenta a digressão. Troque de ferramenta: use perguntas dirigidas. Resuma no meio da conversa, e não só no fim. E combine a pauta em voz alta: "temos três pontos para ver em dez minutos". Assim, interromper vira parte do trato.

Alguns pacientes tomam a direção da entrevista. Interpretam os sintomas e já pedem os exames, muitas vezes depois de pesquisar na internet. Retome a condução com calma, sem hostilidade.
]

#alem("Quando o paciente quase não fala")[
Muita gente tem dificuldade de se expressar. Não é obrigação do paciente saber contar. É obrigação sua saber ajudar.

Diga que quer ouvir. Use perguntas abertas, mas concretas: "como foi o dia de ontem, do começo ao fim?". E não complete a frase por ele.

Antes de concluir que a pessoa é reservada, descarte o que não é personalidade: surdez, visão ruim, desconforto, sala barulhenta, baixa escolaridade, déficit cognitivo e a sua própria pressa. Aos 80 anos, cerca de metade das pessoas já ouve menos.
]

#alem("Quando o acompanhante responde")[
Você pergunta ao paciente e quem responde é o filho. É uma armadilha até para gente experiente. O acompanhante deve ser ouvido e levado a sério, mas não ocupa o lugar do paciente.

Dirija a pergunta sempre ao paciente. Ouça primeiro ele e depois o acompanhante, na presença dele. Se as versões se contradizem, não tome partido.

E garanta um momento a sós. Violência, sexualidade e uso de substâncias não atravessam a presença de um acompanhante.
]

#passos(titulo: "Como saber se a entrevista foi boa",
  [O paciente falou livremente antes das suas perguntas?], [Se você interrompeu cedo, volte: "me conte de novo, desde o início".],
  [Você sabe o que ele quis dizer com cada palavra?], [Tontura, fraqueza e gastura precisam de esclarecimento antes de virar termo clínico.],
  [Alguma pergunta trazia a resposta embutida?], [Se trazia, refaça de forma neutra. A resposta anterior não vale.],
  [Você devolveu a história a ele?], [Sem o resumo de checagem, o erro de cronologia vai para o prontuário.],
  [Você perguntou se faltava algo?], [É aqui que a agenda oculta aparece. Dê tempo para a resposta.],
  [O registro diz quem contou e o quanto confiar?], [Quem ler a história amanhã vai precisar disso.],
)

#pegadinha[Entrar na sala com a hipótese pronta e só fazer perguntas que a confirmam. A história sai coerente, convincente e errada.]

#dica[Só se acha o que se procura, e só se procura o que se conhece. A entrevista melhora junto com o seu estudo: o que muda não é o jeito de perguntar, é o repertório de perguntas.]

#must[
- *A história faz a maior parte dos diagnósticos:* de 56% a 85%, conforme o estudo.
- *Aberta primeiro, dirigida depois, indutora nunca.*
- *Passe dos 18 segundos calado.* É quando a história começa de verdade.
- *Rótulo não é queixa.* Procure o sintoma embaixo do nome.
- *Feche com o resumo de checagem.* É onde o erro se corrige e a agenda oculta aparece.
- *Tempo:* doença aguda com poucos sintomas pede cerca de 10 minutos. Doença longa e variada pede de 30 a 60.
]

#gravar[Abra, ouça, afunile, devolva.][a ordem é um guia, não um trilho. Na emergência, a pergunta dirigida vem primeiro, e a história completa espera o paciente estabilizar.]

#caso("“Tem uma coisa, mas nem sei se é daqui”")[
Fim de uma manhã cheia. Você faz o resumo de checagem com a Dona Cecília e pergunta se ficou algo de fora. Ela baixa os olhos: "tem uma coisa... mas nem sei se é daqui". A sala de espera está lotada. O próximo paciente já foi chamado duas vezes.
][O que você faz com essa frase?][
+ *O que você viu:* uma hesitação, os olhos baixos e uma frase que pede licença. Ela está testando se pode falar.
+ *O que isso costuma ser:* agenda oculta. O motivo real da consulta costuma chegar exatamente no fechamento.
+ *A tentação:* pedir que ela traga o assunto na próxima vez. Temas como violência, sexualidade e saúde mental raramente sobrevivem a esse adiamento.
+ *O que você faz:* solta a caneta, volta o corpo para ela e diz "pode falar, é daqui, sim". Se ela está acompanhada, garante antes um momento a sós.
+ *Por que importa:* a consulta que parecia terminada estava começando. O que ela disser agora pode mudar o diagnóstico, o risco e a conduta.
]

#treino("a-entrevista-clinica")
