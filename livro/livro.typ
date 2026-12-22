#import "modelo.typ": *
#show: livro

// Partes do volume: todas, ou só as pedidas em `montar.py --etapa N`.
#let alvo = sys.inputs.at("partes", default: "1,2,3,4,5,6,7,8,9,10,11,12,13").split(",").map(int)
#let inteiro = alvo.len() == 13
#let nomes = ("1": ("Etapa 1: Compreender", "Capítulos 1 a 11"), "3": ("Etapa 2: Interpretar", "Capítulos 12 a 27"), "7": ("Etapa 3: Reconhecer alterações", "Capítulos 28 a 55"), "13": ("Etapa 4: Aplicar clinicamente", "Capítulo 56 e casos"))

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

// ------------------------------------------------------------ fim do livro
#pagebreak(weak: true)
#[#metadata("fim")<fim-capitulos>]

#secao("Gabarito comentado", id: "gabarito", pergunta: "Leia também as alternativas erradas. É nelas que mora o aprendizado.")
#gabarito()

#secao("Índice de sinais", id: "indice-sinais", pergunta: "Todo sinal com nome, na página em que ele é explicado.")
#indice(<sinal>)

#secao("Índice remissivo", id: "indice")
#indice(<idx>)

#secao("O que falta conferir", id: "pendencias", pergunta: "Trechos que ainda dependem de confirmação médica.")

O conteúdo dos capítulos vem do SemioGuia, já revisado. Os pontos abaixo foram escritos ou generalizados para o livro e precisam de uma leitura atenta antes da publicação. Os casos do plantão são cenas criadas para ensino.

#pendencias()

#secao("Referências", id: "referencias")

O conteúdo foi escrito com as palavras do livro, a partir destas obras e documentos. A origem de cada trecho está registrada no projeto SemioGuia.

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
    [HF_Lung_V1, base aberta de sons respiratórios (CC BY 4.0).],
    [CirCor DigiScope Phonocardiogram Dataset, PhysioNet, sons cardíacos (ODC-BY 1.0).],
  )
})
