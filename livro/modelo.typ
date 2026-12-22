// Modelo do livro: cores, caixas e funções que os capítulos usam.
// Voz e estrutura: jeito de escrever do Mini Guia de ECG da Diagno.

// ------------------------------------------------------------------ cores
#let petroleo = rgb("#0F4C5C")
#let petroleo-cl = rgb("#E8F1F2")
#let tinta = rgb("#1D2B30")
#let creme = rgb("#F6F1E7")
#let verde = rgb("#2BB673")
#let verde-esc = rgb("#0F6B45")
#let verde-cl = rgb("#EAF7F0")
#let coral = rgb("#FF6B5B")
#let coral-esc = rgb("#B93526")
#let coral-cl = rgb("#FFF0ED")
#let amarelo = rgb("#FFC93C")
#let amarelo-esc = rgb("#6E4E00")
#let amarelo-cl = rgb("#FFF7DF")
#let cinza = rgb("#5F6C73")
#let linha = rgb("#D5DDDF")

#let fonte-ui = ("Nunito", "Source Serif 4")
#let fonte-txt = ("Source Serif 4", "Nunito")

// As doze partes têm a cor que o sistema tem no aplicativo (escurecida só
// onde o branco em cima não passaria no contraste).
#let partes = (
  "1": (titulo: "Anamnese", cor: rgb("#6A1DA5")),
  "2": (titulo: "Exame físico geral", cor: rgb("#2F74BC")),
  "3": (titulo: "Cabeça e pescoço", cor: rgb("#A94F73")),
  "4": (titulo: "Aparelho cardiovascular", cor: rgb("#C04040")),
  "5": (titulo: "Aparelho respiratório", cor: rgb("#2C7F61")),
  "6": (titulo: "Abdome", cor: rgb("#A86A12")),
  "7": (titulo: "Sistema vascular periférico", cor: rgb("#4C7A2C")),
  "8": (titulo: "Sistema osteoarticular", cor: rgb("#A83399")),
  "9": (titulo: "Mamas e geniturinário", cor: rgb("#1717E8")),
  "10": (titulo: "Sistema nervoso", cor: rgb("#3D69E1")),
  "11": (titulo: "Exame psíquico", cor: rgb("#77770A")),
  "12": (titulo: "Semiologia da criança", cor: rgb("#117E87")),
  "13": (titulo: "Aplicar clinicamente", cor: petroleo),
)

#let cap-n = counter("cap")
#let parte-st = state("parte", "0")

// ------------------------------------------------------------- utilitários
#let icone(nome, cor, tam: 11pt, base: 20%) = box(
  baseline: base,
  image(bytes(read("icones/" + nome + ".svg").replace("currentColor", cor.to-hex())), format: "svg", height: tam),
)

/// Termo no índice remissivo (não aparece no texto).
#let idx(..termos) = for t in termos.pos() [#metadata(t)<idx>]

/// Referência cruzada a outro capítulo: "capítulo 17".
#let ver(id) = context {
  let l = label("cap-" + id)
  let alvo = query(l)
  if alvo.len() == 0 { text(fill: red)[capítulo ??#id] } else {
    link(l)[capítulo #cap-n.at(alvo.first().location()).first()]
  }
}

/// Critério, número ou conduta que não veio do conteúdo já revisado.
#let conferir(corpo) = [#corpo#h(1pt)#box(baseline: -2.5pt, inset: (x: 2.2pt, y: 1pt), radius: 2pt, fill: coral-cl, text(font: "Nunito", size: 5.6pt, weight: 800, fill: coral-esc)[a conferir])#metadata(corpo)<conferir>]

// ------------------------------------------------------------------ caixas
#let rotulo(txt, cor) = text(font: "Nunito", weight: 900, size: 8.2pt, tracking: .07em, fill: cor, upper(txt))

#let caixa(nome, ico, cor, esc, fundo, titulo: none, inteira: false, traco: none, corpo) = block(
  width: 100%, above: 1.35em, below: 1.35em, breakable: not inteira,
  fill: fundo, radius: (right: 5pt), inset: (left: 11pt, right: 11pt, top: 8.5pt, bottom: 9.5pt),
  stroke: if traco == none { (left: 3.2pt + cor) } else { traco },
  {
    set text(font: "Nunito", size: 9.5pt, fill: tinta, hyphenate: false)
    set par(justify: false, leading: .6em, spacing: .72em)
    block(above: 0pt, below: 6.5pt, sticky: true, {
      icone(ico, esc, tam: 10.5pt); h(4pt); rotulo(nome, esc)
      if titulo != none { h(6pt); text(weight: 800, size: 10.3pt, fill: petroleo, titulo) }
    })
    corpo
  },
)

/// Dino diz: uma vez por capítulo, na abertura.
#let dino(pose, titulo, corpo) = block(width: 100%, above: 1.1em, below: 1.7em, breakable: false, {
  let arte = if pose == none { none } else { image("dino/dino-" + pose + ".png", height: 2.55cm) }
  grid(
    columns: (2.35cm, 1fr), column-gutter: 13pt, align: (center + horizon, left + horizon),
    arte,
    block(width: 100%, fill: creme, radius: 9pt, inset: (x: 14pt, y: 11pt), {
      place(left + horizon, dx: -21pt, polygon(fill: creme, (8pt, 0pt), (8pt, 15pt), (0pt, 7.5pt)))
      set text(font: "Nunito", size: 10.2pt, weight: 600, fill: tinta, hyphenate: false)
      set par(justify: false, leading: .62em, spacing: .6em)
      block(above: 0pt, below: 5pt, text(weight: 900, size: 12.4pt, fill: petroleo, titulo))
      corpo
    }),
  )
})

#let fazer(titulo, corpo) = caixa("Como fazer", "hand", petroleo, petroleo, petroleo-cl, titulo: titulo, corpo)
#let procurar(titulo: none, corpo) = caixa("O que procurar", "search", verde, verde-esc, verde-cl, titulo: titulo, corpo)
#let pegadinha(corpo) = caixa("Pegadinha", "triangle-alert", coral, coral-esc, coral-cl, inteira: true, corpo)
#let alarme(titulo, corpo) = caixa("Ação imediata", "siren", coral-esc, coral-esc, white, titulo: titulo, traco: 1.4pt + coral-esc, corpo)
#let dica(corpo) = caixa("Dica do Dino", "lightbulb", petroleo, petroleo, creme, inteira: true, corpo)
#let must(corpo) = caixa("Must know", "star", amarelo, amarelo-esc, amarelo-cl, corpo)
#let ouca(id, corpo) = context {
  let url = "https://antomirsantos.github.io/SemioGuia/topico/" + id
  let q = "gerado/qr/" + id.replace("/", "_") + ".svg"
  block(width: 100%, above: 1.3em, below: 1.3em, breakable: false, stroke: .8pt + linha, radius: 5pt, inset: 9pt,
    grid(columns: (1fr, 1.65cm), column-gutter: 10pt, align: horizon, {
      set text(font: "Nunito", size: 9.2pt, hyphenate: false); set par(justify: false, leading: .58em)
      icone("headphones", petroleo, tam: 10.5pt); h(4pt); rotulo("Ouça no SemioGuia", petroleo); linebreak(); v(1pt)
      corpo; [ ]; link(url)[#text(fill: petroleo, weight: 800)[Abrir o tópico]]
    }, link(url, image(q, width: 1.65cm))))
}

#let alem(titulo, corpo) = block(
  width: 100%, above: 1.35em, below: 1.35em, inset: (left: 11pt, right: 11pt, top: 8pt, bottom: 9pt), radius: 5pt,
  stroke: (paint: rgb("#9DB4BA"), thickness: .9pt, dash: "dashed"),
  {
    set text(size: 9.35pt, fill: rgb("#2C3A40"))
    set par(leading: .62em, spacing: .95em)
    block(above: 0pt, below: 4pt, sticky: true, {
      icone("telescope", cinza, tam: 10.5pt); h(4pt); rotulo("Indo além", cinza); h(1fr)
      text(font: "Nunito", size: 7.4pt, fill: cinza)[opcional na primeira leitura]
    })
    block(above: 0pt, below: 6pt, sticky: true, { set par(justify: false, leading: .45em); text(font: "Nunito", weight: 800, size: 10.6pt, fill: petroleo, hyphenate: false, titulo) })
    corpo
  },
)

/// Cartão de sinal: entra no índice de sinais com o nome exato do app.
#let sinal(nome, como, quer-dizer, pense) = block(
  width: 100%, above: 1.05em, below: 1.05em, breakable: false,
  stroke: .8pt + linha, radius: 5pt, clip: true,
  {
    set text(font: "Nunito", size: 9.25pt, fill: tinta, hyphenate: false); set par(justify: false, leading: .57em, spacing: .85em)
    context {
      let cor = partes.at(parte-st.get(), default: (cor: petroleo)).cor
      block(width: 100%, above: 0pt, below: 0pt, fill: cor.lighten(88%), inset: (x: 10pt, y: 5.5pt), {
        box(baseline: 15%, circle(radius: 3.1pt, fill: cor)); h(6pt)
        text(weight: 900, size: 10pt, fill: petroleo, nome)
      })
    }
    [#metadata(nome)<sinal>]
    block(above: 0pt, below: 0pt, inset: (x: 10pt, top: 6.5pt, bottom: 7.5pt), {
      [#text(weight: 800, fill: petroleo)[Como aparece.] #como]
      parbreak()
      [#text(weight: 800, fill: petroleo)[O que quer dizer.] #quer-dizer]
      parbreak()
      [#text(weight: 800, fill: petroleo)[Pense em:] #pense]
    })
  },
)

/// Passo a passo: pares pergunta e resposta, na ordem da decisão.
#let passos(titulo: none, ..itens) = caixa("Passo a passo para raciocinar", "footprints", petroleo, petroleo, white, titulo: titulo, traco: 1pt + petroleo, {
  let xs = itens.pos()
  for i in range(0, xs.len(), step: 2) {
    let n = calc.quo(i, 2) + 1
    block(above: if i == 0 { 2pt } else { 6.5pt }, below: 0pt, breakable: false, grid(
      columns: (17pt, 1fr), column-gutter: 7pt,
      box(width: 15.5pt, height: 15.5pt, radius: 50%, fill: petroleo, align(center + horizon, text(fill: white, weight: 900, size: 8.4pt, str(n)))),
      { v(1.6pt); text(weight: 800, fill: petroleo, xs.at(i)); linebreak(); xs.at(i + 1, default: []) },
    ))
  }
})

#let gravar(frase, limite) = block(width: 100%, above: 1.35em, below: 1.35em, breakable: false, fill: petroleo, radius: 6pt, inset: (x: 15pt, y: 12pt), {
  set text(font: "Nunito", fill: white, hyphenate: false); set par(justify: false, leading: .6em)
  show strong: set text(fill: white)
  icone("bookmark", amarelo, tam: 10.5pt); h(4pt); rotulo("Para gravar", amarelo)
  block(above: 7pt, below: 7pt, text(size: 13pt, weight: 800, frase))
  text(size: 8.8pt, fill: rgb("#CFE0E3"))[*Limite:* #limite]
})

/// Caso do plantão: cena, pergunta, e o raciocínio comentado em ordem.
#let caso(titulo, cena, pergunta, raciocinio) = block(width: 100%, above: 1.5em, below: 1.5em, stroke: 1pt + petroleo, radius: 6pt, clip: true, {
  set text(font: "Nunito", size: 9.6pt, fill: tinta, hyphenate: false); set par(justify: false, leading: .61em, spacing: .85em)
  block(width: 100%, above: 0pt, below: 0pt, fill: petroleo, inset: (x: 12pt, y: 7pt), sticky: true, {
    icone("stethoscope", white, tam: 11pt); h(5pt); rotulo("Caso do plantão", white); h(7pt)
    text(fill: white, weight: 800, size: 10.4pt, titulo)
  })
  block(above: 0pt, below: 0pt, inset: (x: 12pt, top: 9pt, bottom: 10pt), {
    cena
    block(above: 9pt, below: 9pt, fill: creme, radius: 4pt, inset: (x: 9pt, y: 7pt), width: 100%, sticky: true,
      [#text(weight: 900, fill: coral-esc)[Leia, pense, depois confira.] #text(weight: 700, pergunta)])
    text(weight: 900, fill: petroleo)[Raciocínio comentado]
    v(-2pt)
    raciocinio
  })
})

// ------------------------------------------------------- tabelas e figuras
#let tabela(titulo, colunas, ..celulas) = {
  let nc = if type(colunas) == array { colunas.len() } else { colunas }
  block(above: 1.35em, below: 1.35em, width: 100%, {
    set text(font: "Nunito", size: 8.75pt, fill: tinta, hyphenate: false); set par(justify: false, leading: .52em, spacing: .5em)
    if titulo != none { block(above: 0pt, below: 5pt, sticky: true, text(weight: 800, size: 9.6pt, fill: petroleo, titulo)) }
    table(
      columns: colunas, inset: (x: 6.5pt, y: 5.2pt), align: left + top,
      stroke: (x, y) => if y == 0 { none } else { (bottom: .6pt + linha) },
      fill: (x, y) => if y == 0 { petroleo } else if calc.even(y) { rgb("#F5F8F8") } else { white },
      table.header(..celulas.pos().slice(0, nc).map(c => text(fill: white, weight: 800, c))),
      ..celulas.pos().slice(nc),
    )
  })
}

#let figura(nome, largura: 82%, legenda) = block(width: 100%, above: 1.5em, below: 1.5em, breakable: false, {
  align(center, block(fill: white, stroke: .8pt + linha, radius: 6pt, inset: 9pt, width: largura, image("gerado/fig/" + nome + ".svg", width: 100%)))
  v(-3pt)
  align(center, block(width: 92%, {
    set text(font: "Nunito", size: 8.7pt, fill: cinza, hyphenate: false); set par(justify: false, leading: .55em)
    [#text(weight: 900, fill: petroleo)[Figura.] #legenda]
  }))
})

// ---------------------------------------------------------------- capítulo
#let capitulo(titulo, id: "", pergunta: "") = {
  pagebreak(weak: true)
  cap-n.step()
  context {
    let n = cap-n.get().first(); let p = parte-st.get(); let cor = partes.at(p).cor
    [#metadata((n: n, titulo: titulo, parte: p, id: id))<cap>]
    block(above: 0pt, below: 0pt, width: 100%, grid(columns: (auto, 1fr), column-gutter: 13pt, align: (left + top, left + top),
      block(fill: cor, radius: 8pt, inset: (x: 11pt, y: 7pt), align(center, {
        set text(font: "Nunito", fill: white); set par(leading: .3em)
        text(size: 6.6pt, weight: 800, tracking: .1em)[CAPÍTULO]; linebreak(); text(size: 27pt, weight: 900, str(n))
      })),
      stack(spacing: 7pt,
        text(font: "Nunito", size: 8.3pt, weight: 800, tracking: .05em, fill: cor, upper(partes.at(p).titulo)),
        [#heading(level: 2, titulo)#label("cap-" + id)],
      )))
  }
  if pergunta != "" { block(above: 13pt, below: 4pt, text(font: "Nunito", size: 12.4pt, weight: 700, fill: coral-esc, pergunta)) }
}

/// Abertura de parte (sistema), com o mapa dos capítulos dela.
#let parte(n, frase, corpo) = {
  pagebreak(weak: true)
  parte-st.update(str(n))
  let dados = partes.at(str(n))
  [#metadata((n: n, titulo: dados.titulo))<parte>]
  page(margin: 0pt, header: none, footer: none, background: none, {
    block(width: 100%, height: 39%, fill: dados.cor, inset: (x: 1.9cm, bottom: 1.1cm), align(bottom, {
      set text(font: "Nunito", fill: white)
      text(size: 11pt, weight: 800, tracking: .12em)[PARTE #n]
      v(-6pt)
      show heading: it => text(size: 31pt, weight: 900, it.body)
      heading(level: 1, dados.titulo)
      v(-2pt); text(size: 13pt, weight: 600, frase)
    }))
    block(inset: (x: 1.9cm, top: .7cm), {
      set text(font: "Nunito", size: 10.3pt); set par(justify: false, leading: .66em, spacing: .9em)
      corpo
      v(6pt)
      context {
        let caps = query(<cap>).filter(c => c.value.parte == str(n))
        for c in caps { block(above: 7pt, below: 0pt, link(c.location(), grid(columns: (26pt, 1fr, auto), align: horizon,
          text(weight: 900, size: 13pt, fill: dados.cor, str(c.value.n)), text(weight: 700, size: 10.8pt, c.value.titulo),
          text(fill: cinza, size: 9.4pt, str(counter(page).at(c.location()).first()))))) }
      }
    })
  })
}

// ---------------------------------------------------------- hora do treino
#let treinos = json("gerado/treino.json")
#let mk(s) = eval(s, mode: "markup")
#let letras = ("A", "B", "C", "D", "E")

#let treino(id) = {
  let t = treinos.at(id)
  block(width: 100%, above: 1.9em, below: 1em, sticky: true, grid(columns: (1fr, 1.5cm), align: (left + horizon, right + bottom), {
    block(above: 0pt, below: 3pt, { icone("pencil", petroleo, tam: 12pt); h(5pt); text(font: "Nunito", weight: 900, size: 14.5pt, fill: petroleo)[Hora do treino] })
    text(font: "Nunito", size: 8.9pt, fill: cinza)[Responda antes de olhar. O gabarito comentado fica no fim do livro: toque no número da questão para ir até ele.]
  }, image("dino/dino-" + t.pose + ".png", height: 1.5cm)))
  line(length: 100%, stroke: .8pt + linha)
  [#metadata(id)#label("treino-" + id)]
  set text(font: "Nunito", size: 9.35pt, fill: tinta, hyphenate: false); set par(justify: false, leading: .57em, spacing: .6em)
  for (i, q) in t.questoes.enumerate() {
    block(above: 11pt, below: 0pt, breakable: false, {
      grid(columns: (15pt, 1fr), column-gutter: 4pt,
        link(label("gab-" + q.id), text(weight: 900, fill: coral-esc, str(i + 1) + ".")),
        [#text(weight: 800, mk(q.enunciado))#label("q-" + q.id)])
      for (k, a) in q.alternativas.enumerate() {
        block(above: 4.6pt, below: 0pt, inset: (left: 19pt), grid(columns: (13pt, 1fr), text(weight: 800, fill: petroleo, letras.at(k) + ")"), mk(a.texto)))
      }
    })
  }
  if t.abertas.len() > 0 {
    block(above: 15pt, below: 0pt, sticky: true, { icone("message-circle", petroleo, tam: 10pt); h(4pt); rotulo("Explique com as suas palavras", petroleo) })
    for (i, q) in t.abertas.enumerate() {
      let n = t.questoes.len() + i + 1
      block(above: 8pt, below: 0pt, breakable: false, grid(columns: (15pt, 1fr), column-gutter: 4pt,
        link(label("gab-" + id + "-a" + str(i)), text(weight: 900, fill: coral-esc, str(n) + ".")),
        [#mk(q.pergunta)#label("q-" + id + "-a" + str(i))]))
    }
  }
}

#let gabarito() = {
  set text(font: "Nunito", size: 8.6pt, fill: tinta, hyphenate: false); set par(justify: false, leading: .52em, spacing: .5em)
  context {
    for c in query(<cap>) {
      let id = c.value.id
      if id not in treinos { continue }
      let t = treinos.at(id); let cor = partes.at(c.value.parte).cor
      block(above: 17pt, below: 7pt, sticky: true, { box(fill: cor, radius: 3pt, inset: (x: 5pt, y: 2.5pt), text(fill: white, weight: 900, size: 9pt, str(c.value.n))); h(6pt); text(weight: 900, size: 11.4pt, fill: petroleo, c.value.titulo) })
      for (i, q) in t.questoes.enumerate() {
        block(above: 8.5pt, below: 0pt, grid(columns: (15pt, 1fr), column-gutter: 3pt,
          [#link(label("q-" + q.id), text(weight: 900, fill: coral-esc, str(i + 1) + "."))#label("gab-" + q.id)],
          {
            [#text(weight: 900, fill: verde-esc)[#letras.at(q.correta).] #mk(q.explicacao)]
            for (k, a) in q.alternativas.enumerate() { if k != q.correta and a.porque != "" {
              block(above: 3.6pt, below: 0pt, text(fill: rgb("#42525A"))[#text(weight: 800)[#letras.at(k):] #mk(a.porque)])
            } }
          }))
      }
      for (i, q) in t.abertas.enumerate() {
        block(above: 8.5pt, below: 0pt, grid(columns: (15pt, 1fr), column-gutter: 3pt,
          [#link(label("q-" + id + "-a" + str(i)), text(weight: 900, fill: coral-esc, str(t.questoes.len() + i + 1) + "."))#label("gab-" + id + "-a" + str(i))],
          mk(q.resposta)))
      }
    }
  }
}

// ------------------------------------------------------------------ índices
#let chave(s) = {
  let r = lower(s)
  for (a, b) in (("á", "a"), ("à", "a"), ("â", "a"), ("ã", "a"), ("é", "e"), ("ê", "e"), ("í", "i"), ("ó", "o"), ("ô", "o"), ("õ", "o"), ("ú", "u"), ("ü", "u"), ("ç", "c")) { r = r.replace(a, b) }
  r
}
#let indice(rot, colunas: 2) = context {
  let m = (:)
  for e in query(rot) {
    let p = counter(page).at(e.location()).first()
    let v = m.at(e.value, default: ())
    if v.len() == 0 or v.last().at(0) != p { v.push((p, e.location())) }
    m.insert(e.value, v)
  }
  let ks = m.keys().sorted(key: chave)
  set text(font: "Nunito", size: 8.7pt); set par(justify: false, leading: .5em, hanging-indent: 9pt)
  columns(colunas, gutter: 16pt, {
    let ant = ""
    for k in ks {
      let ini = upper(chave(k).first())
      if ini != ant { ant = ini; block(above: 11pt, below: 5pt, sticky: true, text(weight: 900, size: 12pt, fill: coral-esc, ini)) }
      block(above: 3.7pt, below: 0pt, breakable: false, [#k#h(3pt)#text(fill: petroleo, weight: 800, m.at(k).map(x => link(x.at(1), str(x.at(0)))).join(", "))])
    }
  })
}

// ------------------------------------------------------------------- página
#let livro(corpo) = {
  set document(title: "Guia de Semiologia: da queixa ao diagnóstico", author: "SemioGuia · Diagno", keywords: ("semiologia", "exame físico", "anamnese"))
  set text(font: fonte-txt, size: 10.35pt, fill: tinta, lang: "pt", region: "BR", hyphenate: true, number-type: "lining")
  set par(justify: true, leading: .69em, spacing: 1.02em)
  set page(
    width: 17cm, height: 24cm, margin: (x: 1.9cm, top: 2.05cm, bottom: 1.9cm),
    background: context {
      let pg = here().page()
      let ps = query(<parte>).filter(e => e.location().page() <= pg)
      if ps.len() > 0 {
        let n = ps.last().value.n; let cor = partes.at(str(n)).cor
        place(top + right, dy: 2.2cm + (n - 1) * 1.5cm, block(width: .62cm, height: 1.3cm, fill: cor, radius: (left: 4pt), align(center + horizon, text(font: "Nunito", fill: white, weight: 900, size: 9pt, str(n)))))
      }
    },
    header: context {
      let pg = here().page()
      let cs = query(<cap>)
      if cs.any(c => c.location().page() == pg) { return }
      let ant = cs.filter(c => c.location().page() < pg)
      if ant.len() == 0 { return }
      let fins = query(<fim-capitulos>); if fins.len() > 0 and fins.first().location().page() <= pg { return }
      let c = ant.last().value
      set text(font: "Nunito", size: 7.9pt, fill: cinza)
      grid(columns: (1fr, auto), text(weight: 700, partes.at(c.parte).titulo), text(weight: 800, fill: petroleo)[#c.n · #c.titulo])
      v(-6pt); line(length: 100%, stroke: .5pt + linha)
    },
    footer: context { set text(font: "Nunito", size: 8.6pt, weight: 800, fill: petroleo); align(center, counter(page).display("1")) },
  )
  show heading.where(level: 1): set block(above: 0pt, below: 0pt)
  show heading.where(level: 2): it => block(above: 0pt, below: 0pt, { set par(leading: .42em, justify: false); text(font: "Nunito", size: 22.5pt, weight: 900, fill: petroleo, hyphenate: false, it.body) })
  show heading.where(level: 3): it => block(above: 1.8em, below: .95em, sticky: true, { set par(justify: false, leading: .45em); text(font: "Nunito", size: 14.2pt, weight: 900, fill: petroleo, hyphenate: false, it.body) })
  show heading.where(level: 4): it => block(above: 1.35em, below: .65em, sticky: true, { set par(justify: false); text(font: "Nunito", size: 11pt, weight: 800, fill: coral-esc, hyphenate: false, it.body) })
  set list(indent: 2pt, body-indent: 6pt, spacing: .72em, marker: (text(fill: coral, size: 1.1em)[•], text(fill: petroleo)[◦]))
  set enum(indent: 2pt, body-indent: 6pt, spacing: .72em, numbering: n => text(font: "Nunito", weight: 900, fill: petroleo, str(n) + "."))
  show strong: set text(fill: rgb("#0B3B48"))
  show link: it => it
  corpo
}
