#import "modelo.typ": *
#show: livro

// Partes do volume: todas, ou só as pedidas em `montar.py --etapa N`.
#let alvo = sys.inputs.at("partes", default: "1,2,3,4,5,6,7,8,9,10,11,12,13").split(",").map(int)
#let inteiro = alvo.len() == 13
#let nomes = ("1": ("Etapa 1: Compreender", "Capítulos 1 a 11"), "3": ("Etapa 2: Interpretar", "Capítulos 12 a 27"), "7": ("Etapa 3: Reconhecer alterações", "Capítulos 28 a 55"), "13": ("Etapa 4: Aplicar clinicamente", "Capítulos 56 e 57, e 67 casos"))

#if inteiro { capa() } else { let n = nomes.at(str(alvo.first())); capa(volume: n.at(0), capitulos: n.at(1)) }

#include "abertura.typ"

#let objetivos(..xs) = { text(weight: 800, fill: petroleo)[Ao terminar esta parte, você consegue:]; v(-3pt); list(..xs.pos()) }

#if 1 in alvo {
  parte(1, "A parte do exame que ninguém faz por você.")[
    Antes de encostar no paciente, você já pode saber a maior parte do que precisa. Aqui você aprende a conduzir a conversa que rende diagnóstico, e a registrá-la de um jeito que outro profissional consiga usar.

    #objetivos([abrir uma consulta sem interromper a história;], [transformar uma queixa em uma linha do tempo;], [percorrer todos os sistemas sem virar interrogatório;], [registrar antecedentes e hábitos com número e data.])
  ]
  include "capitulos/01-a-entrevista-clinica.typ"
  include "capitulos/02-queixa-principal-e-hda.typ"
  include "capitulos/03-interrogatorio-sintomatologico.typ"
  include "capitulos/04-antecedentes-e-habitos.typ"
}

#if 2 in alvo {
  parte(2, "O que o corpo conta antes do estetoscópio.")[
    Sinais vitais, aparência, medidas, pele e linfonodos. É o exame que se faz em todo paciente, em qualquer lugar. É também o que decide quem não pode esperar.

    #objetivos([medir a pressão sem somar o seu erro ao do método;], [contar pulso e respiração em que dá para confiar;], [dizer se um paciente é grave olhando da porta;], [separar a mancha que some da mancha que fica;], [descrever um linfonodo com medidas, e não com frutas.])
  ]
  include "capitulos/05-pressao-arterial.typ"
  include "capitulos/06-frequencia-cardiaca-e-pulso.typ"
  include "capitulos/07-temperatura-e-frequencia-respiratoria.typ"
  include "capitulos/08-ectoscopia.typ"
  include "capitulos/09-antropometria-e-hidratacao.typ"
  include "capitulos/10-pele-mucosas-e-faneros.typ"
  include "capitulos/11-linfonodos.typ"
}

#if 3 in alvo {
  parte(3, "O que a cabeça e o pescoço entregam antes da pergunta.")[
    Olhos, ouvidos, boca, nariz e tireoide. São áreas pequenas, vistas de perto, e quase todo sinal ali tem um vizinho que o imita. Você vai aprender a olhar com luz, com método e com comparação.

    #objetivos([ler um rosto sem se prender ao que chama a atenção;], [separar o olho vermelho que espera do que não espera;], [examinar boca, nariz e ouvidos na ordem certa;], [achar a tireoide pedindo um gole de água.])
  ]
  include "capitulos/12-cranio-e-face.typ"
  include "capitulos/13-olhos.typ"
  include "capitulos/14-boca-nariz-e-ouvidos.typ"
  include "capitulos/15-tireoide-e-pescoco.typ"
}

#if 4 in alvo {
  parte(4, "Sons curtos, com hora marcada.")[
    O coração se examina com a mão, com o ouvido e com os olhos no pescoço. Quase todo erro aqui é de *tempo*: ouvir certo e colocar no momento errado do ciclo. Por isso esta parte ensina primeiro a achar a sístole.

    #objetivos([localizar o ictus e dizer se ele é normal;], [encontrar a sístole antes de dar nome a qualquer som;], [descrever um sopro em sete palavras;], [estimar a pressão do lado direito olhando a jugular.])
  ]
  include "capitulos/16-inspecao-e-palpacao-do-precordio.typ"
  include "capitulos/17-ausculta-cardiaca.typ"
  include "capitulos/18-sopros-cardiacos.typ"
  include "capitulos/19-pulso-venoso-jugular-e-turgencia.typ"
}

#if 5 in alvo {
  parte(5, "Ar, líquido e pulmão sólido: três jeitos de conduzir som.")[
    Quatro técnicas fazem a mesma pergunta por caminhos diferentes: *o que existe entre a parede e a via aérea?* Quando duas respostas combinam, você tem um diagnóstico. Quando brigam, você tem uma pista.

    #objetivos([reconhecer o esforço respiratório da porta do quarto;], [usar o frêmito para separar pneumonia de derrame;], [percutir com um som que se repete;], [dar o nome certo a cada ruído, e saber o que o silêncio quer dizer.])
  ]
  include "capitulos/20-inspecao-do-torax.typ"
  include "capitulos/21-palpacao-do-torax.typ"
  include "capitulos/22-percussao-do-torax.typ"
  include "capitulos/23-ausculta-pulmonar.typ"
}

#if 6 in alvo {
  parte(6, "Olhar, ouvir, percutir e só então apertar.")[
    No abdome, a ordem muda, porque a mão altera o que o ouvido escuta. Aqui você aprende a olhar uma barriga de lado, a separar gás de líquido e a decidir quem não pode voltar para casa.

    #objetivos([dizer do que é feita uma barriga grande;], [medir o fígado e achar o baço;], [saber se a dor é da parede ou é de dentro;], [escolher entre casa, imagem e centro cirúrgico.])
  ]
  include "capitulos/24-inspecao-e-ausculta-do-abdome.typ"
  include "capitulos/25-percussao-do-abdome.typ"
  include "capitulos/26-palpacao-do-abdome.typ"
  include "capitulos/27-abdome-agudo-e-sinais-peritoneais.typ"
}

#if 7 in alvo {
  parte(7, "A perna é a janela mais barata das artérias.")[
    Até aqui você procurou o coração e o pulmão. Agora siga o sangue até a ponta do pé. A artéria que falha dói ao andar. A veia que falha incha ao ficar em pé. E a artéria que fecha de repente *dá poucas horas* para você agir.

    #objetivos([achar os quatro pulsos da perna, e anotar qual falta;], [separar a perna sem sangue da perna que não esvazia;], [estimar a chance de trombose antes de pedir exame;], [reconhecer a perna fria que não pode esperar.])
  ]
  include "capitulos/28-pulsos-arteriais-perifericos.typ"
  include "capitulos/29-insuficiencia-arterial-cronica.typ"
  include "capitulos/30-doenca-venosa-cronica-e-trombose.typ"
  include "capitulos/31-isquemia-aguda-e-aneurismas.typ"
}

#if 8 in alvo {
  parte(8, "Dói onde? Mas dói mexendo como?")[
    Quase toda queixa de dor do consultório mora aqui. O segredo é um só: *quem move a articulação, você ou o paciente?* Com essa pergunta, você separa a junta do tendão e do nervo, antes de decorar qualquer manobra.

    #objetivos([dizer se a dor vem da junta, do tendão ou de longe;], [reconhecer a dor nas costas que esconde coisa grave;], [examinar ombro, mão, quadril, joelho e pé com poucas manobras boas;], [saber quando a radiografia é necessária, e quando não é;], [nunca deixar para amanhã uma junta quente com febre.])
  ]
  include "capitulos/32-principios-do-exame-osteoarticular.typ"
  include "capitulos/33-coluna-vertebral.typ"
  include "capitulos/34-ombro-e-cotovelo.typ"
  include "capitulos/35-punho-e-mao.typ"
  include "capitulos/36-quadril-e-joelho.typ"
  include "capitulos/37-tornozelo-pe-e-padroes-articulares.typ"
}

#if 9 in alvo {
  parte(9, "O exame que quase ninguém quer fazer.")[
    Mamas, genital e reto. São os exames mais adiados, e os que mais cobram o adiamento. Aqui a técnica começa *antes da luva*: explicar, pedir licença, cobrir, e ter mais alguém na sala.

    #objetivos([conduzir um exame íntimo com respeito e sem pressa;], [examinar a mama inteira, e descrever um nódulo;], [achar a torção de testículo a tempo;], [saber quando o exame ginecológico muda a conduta;], [abrir a gaveta que ninguém abre: o toque retal.])
  ]
  include "capitulos/38-exame-das-mamas.typ"
  include "capitulos/39-nodulo-mamario-e-descarga-papilar.typ"
  include "capitulos/40-genitalia-masculina-e-hernias.typ"
  include "capitulos/41-exame-ginecologico.typ"
  include "capitulos/42-toque-retal.typ"
}

#if 10 in alvo {
  parte(10, "Primeiro onde. Só depois, o quê.")[
    O sistema nervoso assusta pelo tamanho. Mas ele obedece a um mapa, e cada sinal é um endereço. Nesta parte você aprende a perguntar *onde está a lesão*, e deixa o nome da doença para o fim.

    #objetivos([medir a consciência e notar que ela está caindo;], [examinar os doze pares sem se perder;], [separar o cérebro do nervo pela força, pelo tônus e pelo reflexo;], [achar o nível da medula com um palito;], [suspeitar de meningite com o pescoço livre.])
  ]
  include "capitulos/43-consciencia-e-estado-mental.typ"
  include "capitulos/44-pares-cranianos-i-a-vi.typ"
  include "capitulos/45-pares-cranianos-vii-a-xii.typ"
  include "capitulos/46-forca-tonus-e-reflexos.typ"
  include "capitulos/47-sensibilidade-e-coordenacao.typ"
  include "capitulos/48-marcha-e-sinais-meningeos.typ"
}

#if 11 in alvo {
  parte(11, "Aqui, o instrumento é a conversa.")[
    Não há martelo nem estetoscópio para a mente. Há a sua atenção, uma cadeira e um roteiro. Você aprende a *descrever antes de rotular*, a medir a memória em dez minutos e a não perder o corpo doente por trás do comportamento.

    #objetivos([observar um paciente em ordem, sem pular para o diagnóstico;], [dar nome ao que você viu, com as palavras certas;], [aplicar as escalas curtas, e saber o que elas não dizem;], [separar delirium, demência e depressão;], [perguntar sobre suicídio, sem medo e sem rodeio.])
  ]
  include "capitulos/49-fundamentos-do-exame-psiquico.typ"
  include "capitulos/50-funcoes-psiquicas-e-seus-disturbios.typ"
  include "capitulos/51-escalas-cognitivas-a-beira-do-leito.typ"
  include "capitulos/52-delirium-demencia-e-depressao.typ"
}

#if 12 in alvo {
  parte(12, "Os mesmos instrumentos, com outra régua.")[
    A criança não é um adulto pequeno, e este não é um curso de pediatria. É o que *muda no exame que você já sabe*: quem conta a história, em que ordem se examina e quais números são normais em cada idade.

    #objetivos([ouvir a família sem engolir o diagnóstico dela;], [examinar uma criança antes e depois do choro;], [ler uma curva de crescimento pelo trajeto;], [saber o que olhar no primeiro dia de vida;], [reconhecer a puberdade que chegou fora da hora.])
  ]
  include "capitulos/53-abordagem-e-anamnese-da-crianca.typ"
  include "capitulos/54-crescimento-sinais-vitais-e-hidratacao.typ"
  include "capitulos/55-do-recem-nascido-ao-adolescente.typ"
}

#if 13 in alvo {
  parte(13, "Todas as peças, diante de uma pessoa.")[
    Até aqui, você aprendeu gestos. Agora eles viram exame. Primeiro, o roteiro completo, na ordem que poupa o paciente. Depois, o caminho contrário: *da queixa ao gesto que decide*. No fim, 67 pacientes esperam por você.

    #objetivos([fazer o exame completo sem virar o paciente duas vezes;], [escolher o que examinar quando só há cinco minutos;], [procurar primeiro o que não pode esperar;], [tomar uma decisão e dizer por quê;], [explicar por que as outras opções eram piores.])
  ]
  include "capitulos/56-o-exame-completo.typ"
  include "capitulos/57-da-queixa-ao-exame.typ"
  include "casos.typ"
}

// ------------------------------------------------------------ fim do livro
#pagebreak(weak: true)
#[#metadata("fim")<fim-capitulos>]

#secao("Gabarito comentado", id: "gabarito", pergunta: "Leia também as alternativas erradas. É nelas que mora o aprendizado.")
#gabarito()

#if alvo != (13,) { // os capítulos 56 e 57 usam os sinais, e não os apresentam
  secao("Índice de sinais", id: "indice-sinais", pergunta: "Todo sinal com nome, na página em que ele é explicado.")
  indice(<sinal>)
}

#secao("Índice remissivo", id: "indice")
#indice(<idx>)

#secao("Referências", id: "referencias")

O conteúdo foi escrito com as palavras do livro, a partir destas obras e documentos.

#block({
  set text(size: 10pt)
  list(spacing: .95em,
    [McGee S. _Evidence-Based Physical Diagnosis_, 4ª edição.],
    [Porto CC. _Semiologia Médica_, 8ª edição.],
    [Porto CC. _Exame Clínico_, 8ª edição.],
    [_Semiologia Clínica_, 1ª edição.],
    [Diretriz Brasileira de Hipertensão Arterial, 2025 (SBC, SBH e SBN).],
    [Sociedade Brasileira de Pediatria. Documento Científico nº 206: Abordagem da Febre Aguda em Pediatria e Reflexões sobre a Febre nas Arboviroses, 2025.],
    [Ewing JA. Detecting alcoholism: the CAGE questionnaire. _JAMA_, 1984.],
    [American Urological Association. _Evaluation and Treatment of Cryptorchidism_, diretriz.],
    [_Cryptorchidism_. _American Family Physician_, outubro de 2023.],
  )
})

=== Créditos das imagens

As pranchas foram pintadas para este livro. O desenho parte de modelos anatômicos abertos, em medida real, que foram posicionados, recortados e coloridos. Os personagens são desenhos e não retratam pacientes.

#block({
  set text(size: 10pt)
  list(spacing: .95em,
    [Ossos, órgãos, vasos e músculos: _BodyParts3D_, © The Database Center for Life Science, licença Creative Commons Atribuição 4.0 Internacional (creativecommons.org/licenses/by/4.0), com adaptações.],
    [Corpos de adulto: _Human Base Meshes_, Blender Studio, domínio público (CC0). Corpos de bebê e de criança: _MakeHuman_, domínio público (CC0).],
  )
})

#if sys.inputs.at("lista", default: "") == "1" { // só na lista do autor, fora do livro
  secao("Lista de conferência", id: "pendencias", pergunta: "Para o autor: trechos que ainda dependem de confirmação médica.")
  [As páginas são as do livro. Os trechos abaixo foram escritos ou generalizados fora do conteúdo já revisado. Confira cada um antes de publicar.]
  pendencias()
}
