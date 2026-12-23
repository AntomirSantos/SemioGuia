// Modelo do livro: cores, caixas e funções que os capítulos usam.
// Voz e estrutura: jeito de escrever do Mini Guia de ECG da Diagno.

// ------------------------------------------------------------------ cores
#let petroleo = rgb("#0F4C5C")
#let petroleo-cl = rgb("#E8F1F2")
#let tinta = rgb("#1D2B30")
#let creme = rgb("#F6F1E7")
#let papel = rgb("#FFFBF7")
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
  "9": (titulo: "Mamas e geniturinário", cor: rgb("#4A47B0")),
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

/// Referência cruzada a outro capítulo: "capítulo 17". Fora do volume, só o número.
#let ordem = json("gerado/ordem.json")
#let ver(id) = context {
  let l = label("cap-" + id)
  if query(l).len() > 0 { link(l)[capítulo~#ordem.at(id)] } else [capítulo~#ordem.at(id)]
}

/// Números de capítulo, com link quando ele está no mesmo volume: #cs(8, 48).
#let slug-de = ordem.pairs().fold((:), (m, p) => { m.insert(str(p.at(1)), p.at(0)); m })
#let cs(..ns) = context {
  ns.pos().map(n => {
    let l = label("cap-" + slug-de.at(str(n))); let t = text(font: "Nunito", weight: 800, fill: petroleo, str(n))
    if query(l).len() > 0 { link(l, t) } else { t }
  }).join(text(fill: cinza)[, ])
}

/// Os mesmos números, entre parênteses, no fim de um item: texto~#cp(5, 28).
#let cp(..ns) = [#sym.wj#box(text(size: .88em, fill: cinza)[(#cs(..ns))])]

/// Trecho que ainda precisa de confirmação médica.
#let conferir(corpo) = [#corpo#sym.wj#box(width: 1.6pt)#sym.wj#box(baseline: -2.5pt, inset: (x: 2.2pt, y: 1pt), radius: 2pt, fill: coral-cl, text(font: "Nunito", size: 5.6pt, weight: 800, fill: coral-esc)[a conferir])#metadata(corpo)<conferir>]

// ------------------------------------------------------------------ caixas
/// Caixa pequena não se parte entre duas páginas; caixa grande pode.
/// `f` recebe `quebra` e devolve o bloco pronto, sem espaço em volta.
#let junto(f, limite: 6.4cm, acima: 1.35em, abaixo: 1.35em) = block(above: acima, below: abaixo, width: 100%, layout(t => {
  f(measure(width: t.width, f(false)).height > limite)
}))

/// Lista dentro de caixa: os primeiros itens ficam juntos, e os últimos também,
/// para nenhum sobrar sozinho na outra página.
#let lista-firme(numerada, itens) = {
  let n = itens.len()
  let montar(a, b) = if numerada { enum(start: a + 1, ..itens.slice(a, b)) } else { list(..itens.slice(a, b)) }
  if n < 4 { return montar(0, n) }
  let ini = if n >= 8 { 3 } else { 2 }
  let larg = if n >= 10 { 14.5pt } else { 8.6pt }
  set enum(numbering: k => box(width: larg, align(right, text(font: "Nunito", weight: 900, fill: petroleo, str(k) + "."))))
  for (a, b) in ((0, ini), (ini, n - 2), (n - 2, n)) {
    if b > a { block(above: .72em, below: .72em, breakable: a > 0 and b < n, montar(a, b)) }
  }
}
#let firme(corpo) = {
  let cs = if type(corpo) == content and corpo.has("children") { corpo.children } else { (corpo,) }
  let saida = (); let lote = (); let tipo = none
  for c in cs {
    let f = if type(c) == content { c.func() } else { none }
    if f == enum.item or f == list.item {
      if tipo != none and tipo != f { saida.push(lista-firme(tipo == enum.item, lote)); lote = () }
      tipo = f; lote.push(c)
    } else if lote.len() > 0 and (c == [ ] or f == parbreak) {
      continue
    } else {
      if lote.len() > 0 { saida.push(lista-firme(tipo == enum.item, lote)); lote = (); tipo = none }
      saida.push(c)
    }
  }
  if lote.len() > 0 { saida.push(lista-firme(tipo == enum.item, lote)) }
  saida.join()
}

#let rotulo(txt, cor) = text(font: "Nunito", weight: 900, size: 8.2pt, tracking: .07em, fill: cor, upper(txt))

#let caixa(nome, ico, cor, esc, fundo, titulo: none, inteira: false, traco: none, corpo) = junto(quebra => block(
  width: 100%, above: 0pt, below: 0pt, breakable: quebra and not inteira,
  fill: fundo, radius: (right: 5pt), inset: (left: 11pt, right: 11pt, top: 8.5pt, bottom: 9.5pt),
  stroke: if traco == none { (left: 3.2pt + cor) } else { traco },
  {
    set text(font: "Nunito", size: 9.5pt, fill: tinta, hyphenate: false)
    set par(justify: false, leading: .6em, spacing: .72em)
    block(above: 0pt, below: 6.5pt, sticky: true, {
      icone(ico, esc, tam: 10.5pt); h(4pt); rotulo(nome, esc)
      if titulo != none { h(6pt); text(weight: 800, size: 10.3pt, fill: petroleo, titulo) }
    })
    firme(corpo)
  },
))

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
/// Aviso que não é emergência: vale para o livro, e não para um paciente.
#let aviso(titulo, corpo) = caixa("Atenção", "shield-alert", petroleo, petroleo, petroleo-cl, inteira: true, titulo: titulo, corpo)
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

#let alem(titulo, corpo) = junto(limite: 7.4cm, quebra => block(
  width: 100%, above: 0pt, below: 0pt, breakable: quebra, inset: (left: 11pt, right: 11pt, top: 8pt, bottom: 9pt), radius: 5pt,
  stroke: (paint: rgb("#9DB4BA"), thickness: .9pt, dash: "dashed"),
  {
    set text(size: 9.35pt, fill: rgb("#2C3A40"))
    set par(leading: .62em, spacing: .95em)
    block(above: 0pt, below: 4pt, sticky: true, {
      icone("telescope", cinza, tam: 10.5pt); h(4pt); rotulo("Indo além", cinza); h(1fr)
      text(font: "Nunito", size: 7.4pt, fill: cinza)[opcional na primeira leitura]
    })
    block(above: 0pt, below: 6pt, sticky: true, { set par(justify: false, leading: .45em); text(font: "Nunito", weight: 800, size: 10.6pt, fill: petroleo, hyphenate: false, titulo) })
    firme(corpo)
  },
))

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
  let n = calc.quo(xs.len(), 2)
  let um(i) = block(above: if i == 0 { 2pt } else { 6.5pt }, below: 0pt, breakable: false, grid(
    columns: (17pt, 1fr), column-gutter: 7pt,
    box(width: 15.5pt, height: 15.5pt, radius: 50%, fill: petroleo, align(center + horizon, text(fill: white, weight: 900, size: 8.4pt, str(i + 1)))),
    { v(1.6pt); text(weight: 800, fill: petroleo, xs.at(2 * i)); linebreak(); xs.at(2 * i + 1, default: []) },
  ))
  let lote(a, b) = block(above: if a == 0 { 0pt } else { 6.5pt }, below: 0pt, breakable: false, for i in range(a, b) { um(i) })
  if n < 4 { lote(0, n) } else {
    lote(0, 2)
    for i in range(2, n - 2) { um(i) }
    lote(n - 2, n)
  }
})

#let gravar(frase, limite) = block(width: 100%, above: 1.35em, below: 1.35em, breakable: false, fill: petroleo, radius: 6pt, inset: (x: 15pt, y: 12pt), {
  set text(font: "Nunito", fill: white, hyphenate: false); set par(justify: false, leading: .6em)
  show strong: set text(fill: white)
  icone("bookmark", amarelo, tam: 10.5pt); h(4pt); rotulo("Para gravar", amarelo)
  block(above: 7pt, below: 7pt, text(size: 13pt, weight: 800, frase))
  text(size: 8.8pt, fill: rgb("#CFE0E3"))[*Limite:* #limite]
})

/// Uma posição do exame completo: quadrados para marcar, o gesto e os capítulos.
/// `itens` são pares: o que fazer, (capítulos,).
#let posto(n, titulo, onde, ..itens) = junto(limite: 4.6cm, quebra => block(width: 100%, above: 0pt, below: 0pt, breakable: quebra, {
  set text(font: "Nunito", size: 9.4pt, fill: tinta, hyphenate: false); set par(justify: false, leading: .56em)
  let xs = itens.pos().chunks(2)
  block(width: 100%, above: 0pt, below: 0pt, sticky: true, fill: petroleo, radius: 5pt, inset: (x: 9pt, y: 6pt), grid(columns: (auto, 1fr, auto), column-gutter: 7pt, align: horizon,
    box(width: 16pt, height: 16pt, radius: 50%, fill: amarelo, align(center + horizon, text(weight: 900, fill: petroleo, size: 9.4pt, n))),
    text(weight: 900, fill: white, size: 10.8pt, titulo), text(fill: rgb("#CFE0E3"), size: 8.2pt, onde)))
  for (i, x) in xs.enumerate() {
    block(width: 100%, above: 0pt, below: 0pt, breakable: false, sticky: i < 2 or i == xs.len() - 2, stroke: (bottom: .6pt + linha), inset: (x: 9pt, y: 5.2pt), grid(
      columns: (9pt, 1fr, auto), column-gutter: 7pt, align: (left + top, left + top, right + top),
      box(width: 8pt, height: 8pt, radius: 1.5pt, stroke: .9pt + petroleo), x.at(0), text(size: 8.2pt, fill: cinza)[cap. #cs(..x.at(1))]))
  }
}))

/// Convite para uma tela do app, com o código para abrir no celular.
#let noapp(titulo, caminho, corpo) = block(width: 100%, above: 1.3em, below: 1.3em, breakable: false, stroke: .8pt + linha, radius: 5pt, inset: 9pt,
  grid(columns: (1fr, 1.65cm), column-gutter: 10pt, align: horizon, {
    let url = "https://antomirsantos.github.io/SemioGuia/" + caminho
    set text(font: "Nunito", size: 9.2pt, hyphenate: false); set par(justify: false, leading: .58em)
    icone("smartphone", petroleo, tam: 10.5pt); h(4pt); rotulo("No SemioGuia", petroleo); h(6pt); text(weight: 800, size: 10.3pt, fill: petroleo, titulo); linebreak(); v(1pt)
    corpo; [ ]; link(url)[#text(fill: petroleo, weight: 800)[Abrir no app]]
  }, link("https://antomirsantos.github.io/SemioGuia/" + caminho, image("gerado/qr/" + caminho + ".svg", width: 1.65cm))))

/// Caso do plantão: cena, pergunta, e o raciocínio comentado em ordem.
#let caso(titulo, cena, pergunta, raciocinio) = block(width: 100%, above: 1.5em, below: 1.5em, stroke: 1pt + petroleo, radius: 6pt, clip: true, {
  set text(font: "Nunito", size: 9.6pt, fill: tinta, hyphenate: false); set par(justify: false, leading: .61em, spacing: .85em)
  block(width: 100%, above: 0pt, below: 0pt, fill: petroleo, inset: (x: 12pt, y: 7pt), sticky: true, {
    icone("stethoscope", white, tam: 11pt); h(5pt); rotulo("Caso do plantão", white); h(7pt)
    text(fill: white, weight: 800, size: 10.4pt, titulo)
  })
  block(above: 0pt, below: 0pt, inset: (x: 12pt, top: 9pt, bottom: 10pt), {
    block(above: 0pt, below: 0pt, sticky: true, cena) // a cena anda com a pergunta; o raciocínio pode virar a página
    block(above: 9pt, below: 9pt, fill: creme, radius: 4pt, inset: (x: 9pt, y: 7pt), width: 100%,
      [#text(weight: 900, fill: coral-esc)[Leia, pense, depois confira.] #text(weight: 700, pergunta)])
    block(above: 0pt, below: 7pt, sticky: true, text(weight: 900, fill: petroleo)[Raciocínio comentado])
    firme(raciocinio)
  })
})

// ------------------------------------------------------- tabelas e figuras
#let tabela(titulo, colunas, ..celulas) = {
  let nc = if type(colunas) == array { colunas.len() } else { colunas }
  junto(limite: 5.4cm, quebra => block(above: 0pt, below: 0pt, width: 100%, breakable: quebra, {
    set text(font: "Nunito", size: 8.75pt, fill: tinta, hyphenate: false); set par(justify: false, leading: .52em, spacing: .5em)
    if titulo != none { block(above: 0pt, below: 5pt, sticky: true, text(weight: 800, size: 9.6pt, fill: petroleo, titulo)) }
    let cols = if type(colunas) == array { colunas } else { (auto,) * colunas }
    let linhas = celulas.pos().slice(nc).chunks(nc)
    let nl = linhas.len()
    // coluna invisível, de largura zero: segura juntas as 3 primeiras linhas e as 2 últimas
    let presa(k) = table.cell(rowspan: k, breakable: false, inset: 0pt, stroke: none, fill: none)[]
    let corpo = linhas.enumerate().map(((i, l)) => {
      if nl < 6 { if i == 0 { (..l, presa(nl)) } else { l } }
      else if i == 0 { (..l, presa(3)) } else if i < 3 { l }
      else if i == nl - 2 { (..l, presa(2)) } else if i == nl - 1 { l }
      else { (..l, presa(1)) }
    }).flatten()
    table(
      columns: (..cols, 0pt), inset: (x: 6.5pt, y: 5.2pt), align: left + top,
      stroke: (x, y) => if y == 0 { none } else { (bottom: .6pt + linha) },
      fill: (x, y) => if y == 0 { petroleo } else if calc.even(y) { rgb("#F5F8F8") } else { white },
      table.header(..celulas.pos().slice(0, nc).map(c => { show strong: s => text(fill: white, weight: 900, s.body); text(fill: white, weight: 800, c) }), presa(1)),
      ..corpo,
    )
  }))
}

/// Figura no alto ou no pé da página mais próxima; o texto ocupa o espaço que sobra.
/// Na página de abertura do capítulo ela vai sempre para o pé, nunca acima do título.
#let figura(nome, largura: 82%, onde: none, legenda) = {
  let corpo = block(width: 100%, breakable: false, {
    align(center, block(fill: white, stroke: .8pt + linha, radius: 6pt, inset: 9pt, width: largura, image("gerado/fig/" + nome + ".svg", width: 100%)))
    v(-3pt)
    align(center, block(width: 92%, {
      set text(font: "Nunito", size: 8.7pt, fill: cinza, hyphenate: false); set par(justify: false, leading: .55em)
      [#text(weight: 900, fill: petroleo)[Figura.] #legenda]
    }))
  })
  if onde == "aqui" { block(above: 1.3em, below: 1.4em, width: 100%, corpo) } else {
    context {
      let pg = here().page()
      let abertura = query(<cap>).any(c => c.location().page() == pg)
      place(if onde != none { onde } else if abertura { bottom } else { auto }, float: true, clearance: 1.5em, corpo)
    }
  }
}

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
#let etapa-de(n) = if n <= 2 { (1, "Compreender") } else if n <= 6 { (2, "Interpretar") } else if n <= 12 { (3, "Reconhecer alterações") } else { (4, "Aplicar clinicamente") }
/// Quantos capítulos existem antes de cada parte (1 a 13).
#let antes-da-parte = (0, 4, 11, 15, 19, 23, 27, 31, 37, 42, 48, 52, 55)
#let parte(n, frase, corpo) = {
  pagebreak(weak: true)
  parte-st.update(str(n))
  cap-n.update(antes-da-parte.at(n - 1)) // o número do capítulo é o do livro inteiro, também num volume avulso
  let dados = partes.at(str(n))
  [#metadata((n: n, titulo: dados.titulo))<parte>]
  page(margin: 0pt, header: none, footer: none, background: none, {
    block(width: 100%, height: 39%, fill: dados.cor, inset: (x: 1.9cm, bottom: 1.1cm), align(bottom, {
      set text(font: "Nunito", fill: white, hyphenate: false); set par(justify: false)
      let e = etapa-de(n)
      text(size: 9pt, weight: 700, tracking: .1em, fill: white.transparentize(18%), upper("Etapa " + str(e.at(0)) + " · " + e.at(1))); linebreak(); v(-2pt)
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
        if n == 13 { caps += query(<secao>).filter(c => c.value.id == "casos") }
        for c in caps { block(above: 7pt, below: 0pt, link(c.location(), grid(columns: (26pt, 1fr, auto), align: horizon,
          text(weight: 900, size: 13pt, fill: dados.cor, if "n" in c.value { str(c.value.n) }), text(weight: 700, size: 10.8pt, c.value.titulo),
          text(fill: cinza, size: 9.4pt, str(counter(page).at(c.location()).first()))))) }
      }
    })
  })
}

// -------------------------------------------- abertura e fim (sem número)
#let secao(titulo, id: "", pergunta: "") = {
  pagebreak(weak: true)
  [#metadata((titulo: titulo, id: id))<secao>]
  heading(level: 2, titulo)
  if pergunta != "" { block(above: 9pt, below: 12pt, text(font: "Nunito", size: 12.4pt, weight: 700, fill: coral-esc, hyphenate: false, pergunta)) } else { v(13pt) }
}

#let sumario() = context {
  set text(font: "Nunito", size: 10pt); set par(justify: false)
  let itens = query(selector(<secao>).or(<parte>).or(<cap>))
  let denso = itens.len() > 36 // o volume 3 em uma página, o livro inteiro em duas
  let linha-de(num, tit, loc, cor) = block(above: if denso { 3.6pt } else { 5.4pt }, below: 0pt, link(loc, grid(columns: (21pt, 1fr, auto), column-gutter: 3pt,
    text(weight: 900, fill: cor, num), { text(weight: 600, tit); h(5pt); box(width: 1fr, repeat(gap: 3pt, text(fill: linha)[.])) },
    h(5pt) + text(weight: 800, fill: petroleo, str(counter(page).at(loc).first())))))
  let blocos = () // cada parte fica inteira, com os seus capítulos, na mesma página
  let aberta = false
  for e in itens {
    let val = e.value
    if e.label == <parte> {
      aberta = true
      blocos.push((acima: if denso { 8pt } else { 13pt }, corpo: block(above: 0pt, below: 0pt, { box(fill: partes.at(str(val.n)).cor, radius: 3pt, inset: (x: 6pt, y: 3pt), text(fill: white, weight: 900, size: 8.4pt)[PARTE #val.n]); h(7pt); text(weight: 900, size: 11.2pt, fill: petroleo, val.titulo) })))
    } else {
      let fim = e.label == <secao> and val.id == "gabarito"
      if fim { aberta = false }
      let l = if e.label == <cap> { linha-de(str(val.n), val.titulo, e.location(), partes.at(val.parte).cor) } else { linha-de("", val.titulo, e.location(), petroleo) }
      if aberta { blocos.last().corpo += l } else { blocos.push((acima: if fim { 14pt } else if denso { 3.6pt } else { 5.4pt }, corpo: l)) }
    }
  }
  for b in blocos { block(above: b.acima, below: 0pt, breakable: false, width: 100%, b.corpo) }
}

/// Uma linha da legenda das caixas, em "Como estudar com este livro".
#let explica(ico, cor, nome, corpo) = block(above: 7pt, below: 0pt, breakable: false, grid(columns: (17pt, 3.5cm, 1fr), column-gutter: 6pt,
  icone(ico, cor, tam: 11pt), text(font: "Nunito", weight: 900, size: 9.6pt, fill: cor, nome), { set text(font: "Nunito", size: 9.6pt, hyphenate: false); set par(justify: false, leading: .56em); corpo }))

#let capa(volume: none, capitulos: none) = page(margin: 0pt, fill: petroleo, header: none, footer: none, background: none, {
  place(bottom + left, block(width: 100%, height: 7.4cm, fill: rgb("#0B3B48")))
  place(top + left, dx: 1.9cm, dy: 1.9cm, text(font: "Nunito", weight: 800, size: 11pt, tracking: .04em, fill: rgb("#CFE0E3"))[SemioGuia · Diagno])
  place(top + left, dx: 1.9cm, dy: 5.1cm, block(width: 13.2cm, {
    set par(leading: .28em, justify: false)
    text(font: "Nunito", weight: 900, size: 53pt, fill: white, hyphenate: false)[Guia de Semiologia]
    v(9pt)
    text(font: "Nunito", weight: 700, size: 17pt, fill: amarelo)[Da queixa ao diagnóstico.]
  }))
  if volume != none {
    place(bottom + left, dx: 1.9cm, dy: -1.9cm, block(width: 7cm, {
      set par(leading: .5em, justify: false); set text(font: "Nunito", fill: white, hyphenate: false)
      text(weight: 900, size: 15pt, volume); linebreak(); v(1pt); text(weight: 600, size: 11pt, fill: rgb("#CFE0E3"), capitulos)
    }))
  }
  place(bottom + right, dx: -1.4cm, dy: -1.5cm, image("dino/dino-jaleco.png", height: 8.6cm))
})

/// Lista do que ainda depende de confirmação: marcas do texto e a lista à parte.
#let pendencias() = context {
  let marcas = query(<conferir>)
  let caps = query(<cap>)
  let fichas = query(<mapa>)
  // trecho dentro de uma ficha de queixa: o nome da ficha dá o contexto
  let ficha(m) = {
    let (p, y) = (m.location().page(), m.location().position().y)
    let f = fichas.filter(x => x.location().page() == p and x.location().position().y <= y)
    if f.len() > 0 [ (#f.last().value.titulo)]
  }
  set text(font: "Nunito", size: 9.4pt, hyphenate: false); set par(justify: false, leading: .58em)
  let abertura = json("gerado/a-conferir.json").filter(x => x.cap == 0)
  if abertura.len() > 0 {
    block(above: 12pt, below: 5pt, sticky: true, text(weight: 900, size: 10.6pt, fill: petroleo)[Antes de começar])
    for x in abertura { block(above: 4pt, below: 0pt, [• #x.texto]) }
  }
  for c in caps {
    let prox = caps.filter(x => x.value.n > c.value.n)
    let meus = marcas.filter(m => {
      let p = m.location().page()
      p >= c.location().page() and (prox.len() == 0 or p < prox.first().location().page())
    })
    let extra = json("gerado/a-conferir.json").filter(x => x.cap == c.value.n)
    if meus.len() + extra.len() == 0 { continue }
    block(above: 12pt, below: 5pt, sticky: true, text(weight: 900, size: 10.6pt, fill: petroleo)[Capítulo #c.value.n · #c.value.titulo])
    for m in meus { block(above: 4pt, below: 0pt, [• página #link(m.location(), text(weight: 800, fill: coral-esc, str(counter(page).at(m.location()).first())))#ficha(m): “#m.value”]) }
    for x in extra { block(above: 4pt, below: 0pt, [• #x.texto]) }
  }
}

// ---------------------------------------------------------- hora do treino
#let treinos = json("gerado/treino.json")
#let mk(s) = eval(s, mode: "markup")
#let letras = ("A", "B", "C", "D", "E")

#let treino(id) = {
  let t = treinos.at(id)
  block(width: 100%, above: 1.9em, below: 1em, sticky: true, stroke: (bottom: .8pt + linha), inset: (bottom: 6pt), grid(columns: (1fr, 1.5cm), align: (left + horizon, right + bottom), {
    block(above: 0pt, below: 3pt, { icone("pencil", petroleo, tam: 12pt); h(5pt); text(font: "Nunito", weight: 900, size: 14.5pt, fill: petroleo)[Hora do treino] })
    text(font: "Nunito", size: 8.9pt, fill: cinza)[Responda antes de olhar. O gabarito comentado fica no fim do livro: toque no número da questão para ir até ele.]
  }, image("dino/dino-" + t.pose + ".png", height: 1.5cm)))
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
  let abertas = {
    for (i, q) in t.abertas.enumerate() {
      let n = t.questoes.len() + i + 1
      block(above: 8pt, below: 0pt, breakable: false, grid(columns: (15pt, 1fr), column-gutter: 4pt,
        link(label("gab-" + id + "-a" + str(i)), text(weight: 900, fill: coral-esc, str(n) + ".")),
        [#mk(q.pergunta)#label("q-" + id + "-a" + str(i))]))
    }
  }
  let campo(w) = box(width: w, height: 8pt, stroke: (bottom: .7pt + cinza))
  // perguntas abertas e a faixa de revisão andam juntas: a faixa nunca sobra sozinha numa página
  block(above: 15pt, below: 0pt, width: 100%, breakable: false, {
  if t.abertas.len() > 0 {
    block(above: 0pt, below: 0pt, sticky: true, { icone("message-circle", petroleo, tam: 10pt); h(4pt); rotulo("Explique com as suas palavras", petroleo) })
    abertas
  }
  block(above: 17pt, below: 0pt, width: 100%, breakable: false, fill: creme, radius: 5pt, inset: (x: 10pt, y: 8pt), {
    set text(size: 8.6pt, fill: cinza)
    grid(columns: (auto, 1fr, 1fr, 1fr, 1fr, auto), column-gutter: 9pt, align: bottom,
      { icone("calendar-days", petroleo, tam: 10pt); h(3pt); text(weight: 900, fill: petroleo)[Revisei em] },
      ..("1 dia", "3 dias", "7 dias", "21 dias").map(d => [#d #campo(1.05cm)]),
      [acertos #campo(.6cm) de #t.questoes.len()])
  })
  })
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

// ---------------------------------------------------------- casos clínicos
#let casos-todos = json("gerado/casos.json")
#let caso-de = casos-todos.map(g => g.casos.map(c => (c.id, c.n))).flatten().chunks(2).fold((:), (m, p) => { m.insert(p.at(0), p.at(1)); m })

/// Números de casos, com link: #casos-n("dor-que-caminhou", "barriga-que-parou").
#let casos-n(..ids) = context {
  let xs = ids.pos().map(i => (caso-de.at(i), i)).sorted(key: x => x.at(0))
  xs.map(x => {
    let l = label("caso-" + x.at(1)); let t = text(weight: 900, str(x.at(0)))
    if query(l).len() > 0 { link(l, t) } else { t }
  }).join([, ])
}

#let notas = (
  otima: ("check", verde-esc, "melhor escolha"),
  aceitavel: ("circle-help", amarelo-esc, "dá para defender"),
  erro: ("x", coral-esc, "erro"),
)

#let bolinha(n, cor: petroleo) = box(width: 1.75em, height: 1.75em, baseline: .5em, radius: 50%, fill: cor, align(center + horizon, text(fill: white, weight: 900, size: .92em, str(n))))
#let ordinal = ("primeira", "segunda", "terceira", "quarta", "quinta")

/// Página `i` de um caso, com o corpo de letra `t`. Cada página termina em uma pergunta;
/// a resposta abre a página seguinte.
#let caso-pagina(c, g, i, t) = {
  set text(font: "Nunito", size: t, fill: tinta, hyphenate: false); set par(justify: false, leading: .6em, spacing: .8em)
  let ne = c.etapas.len()
  let conta(x) = text(font: fonte-txt, size: 1.03em, mk(x))
  if i == 0 {
    block(above: 0pt, below: 0pt, width: 100%, fill: petroleo, radius: 7pt, inset: (x: 13pt, y: 11pt), grid(columns: (auto, 1fr), column-gutter: 13pt, align: horizon, {
      set text(fill: white); set par(leading: .25em)
      align(center, { text(size: 7pt, weight: 800, tracking: .1em)[CASO]; linebreak(); text(size: 27pt, weight: 900, str(c.n)) })
    }, {
      set text(fill: white); set par(leading: .4em)
      text(size: 8.2pt, weight: 800, tracking: .06em, fill: amarelo, upper(g.titulo + " · " + if c.urgente { "urgência" } else { "ambulatório" })); linebreak()
      text(size: 17pt, weight: 900, mk(c.titulo))
    }))
    block(above: 1.3em, below: 0pt, conta(c.contexto))
  } else {
    let e = c.etapas.at(i - 1)
    block(above: 0pt, below: 0pt, width: 100%, sticky: true, grid(columns: (auto, 1fr), column-gutter: 6pt, align: horizon, bolinha(i, cor: verde-esc), text(size: 1.32em, weight: 900, fill: petroleo)[Confira a #ordinal.at(i - 1) decisão]))
    for (k, o) in e.opcoes.enumerate() {
      let (ico, cor, nome) = notas.at(o.nota); let boa = o.nota == "otima"
      block(above: .85em, below: 0pt, breakable: false, width: 100%, radius: 4pt, inset: (x: 9pt, y: if boa { 7pt } else { 1pt }), fill: if boa { verde-cl } else { none }, {
        block(above: 0pt, below: 0pt, { icone(ico, cor, tam: 1em, base: 14%); h(3pt); text(weight: 900, fill: cor)[#letras.at(k)) #nome.] ; [ ]; text(weight: 700, fill: petroleo, mk(o.texto)) })
        block(above: .5em, below: 0pt, mk(o.porque))
      })
    }
  }
  if i < ne {
    let e = c.etapas.at(i)
    let nova = e.textos.len() + e.dados.len() > 0
    if i > 0 { block(above: 1.5em, below: 0pt, sticky: true, text(weight: 900, size: 1.12em, fill: coral-esc, if nova [A história continua] else [E agora?])) }
    for x in e.textos { block(above: .85em, below: 0pt, conta(x)) }
    if e.dados.len() > 0 {
      block(above: 1em, below: 0pt, width: 100%, fill: white, stroke: .8pt + linha, radius: 5pt, inset: (x: 10pt, y: 7pt), {
        set text(size: .94em)
        grid(columns: (1fr, 1fr), column-gutter: 12pt, row-gutter: .58em, ..e.dados.map(d => grid(columns: (8pt, 1fr), text(fill: coral-esc, weight: 900)[•], mk(d))))
      })
    }
    if i == 0 {
      block(above: 1.35em, below: 0pt, width: 100%, breakable: false, {
        block(above: 0pt, below: 0pt, sticky: true, { icone("pencil", petroleo, tam: 1.05em); h(4pt); text(weight: 900, fill: petroleo)[Pare e escreva três hipóteses.] })
        for r in ("A mais comum:", "A que não pode esperar:", "Mais uma:") { block(above: 1.35em, below: 0pt, grid(columns: (auto, 1fr), column-gutter: 6pt, align: bottom, text(size: .94em, fill: cinza, weight: 700, r), line(length: 100%, stroke: .6pt + rgb("#B9C4C7")))) }
      })
    }
    block(above: if i == 0 { 1.6em } else { 1.15em }, below: 0pt, width: 100%, breakable: false, fill: creme, radius: 6pt, inset: (x: 11pt, y: 9pt), {
      grid(columns: (auto, 1fr), column-gutter: 7pt, align: (left + top, left + horizon), bolinha(i + 1), text(weight: 900, fill: petroleo, size: 1.06em, mk(e.pergunta)))
      for (k, o) in e.opcoes.enumerate() {
        block(above: .75em, below: 0pt, grid(columns: (1.7em, 1fr), text(weight: 900, fill: coral-esc, letras.at(k) + ")"), mk(o.texto)))
      }
    })
    v(1fr)
    block(above: 8pt, below: 0pt, width: 100%, align(right, text(size: 8.6pt, weight: 700, fill: cinza)[Decida e diga por quê. A resposta está na próxima página. #icone("arrow-right", cinza, tam: 8pt, base: 10%)]))
  } else {
    block(above: 1.5em, below: 0pt, { text(weight: 900, size: 1.12em, fill: coral-esc)[Como terminou]; for x in c.fim.antes { block(above: .7em, below: 0pt, conta(x)) }; block(above: .7em, below: 0pt, conta(c.fim.texto)) })
    block(above: 1.2em, below: 0pt, width: 100%, breakable: false, fill: petroleo, radius: 6pt, inset: (x: 12pt, y: 10pt), {
      set text(fill: white); show strong: set text(fill: white)
      block(above: 0pt, below: .6em, { icone("bookmark", amarelo, tam: 1.05em); h(4pt); text(weight: 900, fill: amarelo)[O que fica] })
      mk(c.fim.ensino)
    })
    block(above: 1.1em, below: 0pt, [#text(weight: 900, fill: petroleo)[Para rever:] #c.caps.map(n => ver(slug-de.at(str(n)))).join([, ], last: [ e ]).])
    v(1fr)
    block(above: 9pt, below: 0pt, width: 100%, fill: creme, radius: 5pt, inset: (x: 10pt, y: 7pt), {
      set text(size: 8.6pt, fill: cinza)
      let campo(w) = box(width: w, height: 8pt, stroke: (bottom: .7pt + cinza))
      grid(columns: (auto, 1fr, 1fr, 1fr, 1fr, auto), column-gutter: 9pt, align: bottom,
        { icone("calendar-days", petroleo, tam: 10pt); h(3pt); text(weight: 900, fill: petroleo)[Refiz em] },
        ..("1 dia", "3 dias", "7 dias", "21 dias").map(d => [#d #campo(1.05cm)]), [caso em revisão médica])
    })
  }
}

/// Um caso: uma página por decisão e mais uma para o fim, todas com a mesma letra,
/// a maior que faz cada página caber.
#let caso-clinico(c, g, tamanhos: (10.2pt, 10pt, 9.8pt, 9.6pt, 9.4pt, 9.2pt, 9pt, 8.8pt, 8.6pt, 8.4pt)) = context {
  let (w, h) = (17cm - 3.8cm, 24cm - 3.95cm)
  let ks = range(c.etapas.len() + 1)
  let t = tamanhos.find(t => ks.all(i => measure(block(width: w, caso-pagina(c, g, i, t))).height <= h))
  let t = if t == none { tamanhos.last() } else { t }
  for i in ks {
    if i > 0 { pagebreak() }
    [#metadata((id: c.id, pagina: i, corpo: t.pt()))<caso-pagina>]
    caso-pagina(c, g, i, t)
  }
}

#let casos-clinicos() = for g in casos-todos {
  for c in g.casos {
    pagebreak(weak: true)
    [#metadata((n: c.n, grupo: g.titulo, titulo: c.titulo))<caso>#metadata(c.id)#label("caso-" + c.id)]
    caso-clinico(c, g)
  }
}

/// As três marcas dos casos, explicadas.
#let marcas-dos-casos() = block(width: 100%, above: 1.1em, below: 1.2em, {
  set text(font: "Nunito", size: 9.7pt, hyphenate: false); set par(justify: false, leading: .58em)
  let linha-de(chave, corpo) = { let (ico, cor, nome) = notas.at(chave); (icone(ico, cor, tam: 13pt, base: 0%), [#text(weight: 900, fill: cor)[#upper(nome.first())#nome.slice(1).] #corpo]) }
  grid(columns: (17pt, 1fr), row-gutter: 8pt, align: (center + horizon, left + horizon),
    ..linha-de("otima")[É o que mais protege o paciente naquela hora.],
    ..linha-de("aceitavel")[Tem lógica, mas perde tempo ou deixa algo de fora.],
    ..linha-de("erro")[Atrasa o cuidado, cria um risco ou fecha a porta do diagnóstico.])
})

/// Índice dos casos por queixa, com três círculos para marcar as decisões certas.
/// `colunas`: quantos grupos em cada coluna, página por página.
#let casos-indice(colunas: ((3, 4), (4, 3))) = {
  set text(font: "Nunito", size: 8.9pt, hyphenate: false); set par(justify: false, leading: .46em)
  let bola = box(baseline: 12%, circle(radius: 2.8pt, stroke: .7pt + cinza))
  let grupo(g) = {
    block(above: 11.5pt, below: 5pt, sticky: true, text(weight: 900, size: 10.4pt, fill: coral-esc, g.titulo))
    for (i, c) in g.casos.enumerate() {
      block(above: 5pt, below: 0pt, breakable: false, sticky: i == 0, context {
        let l = label("caso-" + c.id); let ha = query(l).len() > 0
        let corpo = grid(columns: (15pt, 1fr, auto, 19pt), column-gutter: 3pt, align: (left, left, right + horizon, right),
          text(weight: 900, fill: petroleo, str(c.n)), mk(c.titulo) + if c.urgente { sym.wj + box(width: 3pt) + sym.wj + icone("siren", coral-esc, tam: 7pt, base: 8%) }, range(c.etapas.len()).map(_ => bola).join(h(1.6pt)),
          text(weight: 800, fill: petroleo, if ha { str(counter(page).at(l).first()) }))
        if ha { link(l, corpo) } else { corpo }
      })
    }
  }
  let k = 0
  for (p, cols) in colunas.enumerate() {
    if p > 0 { pagebreak(weak: true) }
    let partes = (); for n in cols { partes.push(casos-todos.slice(k, k + n)); k += n }
    grid(columns: (1fr,) * cols.len(), column-gutter: 17pt, ..partes.map(gs => gs.map(grupo).join()))
  }
  assert(k == casos-todos.len(), message: "casos-indice: grupos fora do índice")
}

/// Que casos já dá para fazer depois de cada trecho do livro: vale o maior capítulo que o caso pede.
#let casos-plano(marcos: (11, 19, 27, 37, 48, 57)) = {
  let cs = casos-todos.map(g => g.casos).join()
  tabela("Que casos fazer em cada semana do plano de férias", (.8fr, 1.1fr, 3.4fr),
    [Semana], [Capítulos], [Casos que já dá para fazer],
    ..marcos.enumerate().map(((i, m)) => {
      let de = if i == 0 { 1 } else { marcos.at(i - 1) + 1 }
      ([*#(i + 1)*], [#de a #m], casos-n(..cs.filter(c => { let k = calc.max(..c.caps); k >= de and k <= m }).map(c => c.id)))
    }).join())
}

/// Ficha de uma queixa: o que não pode esperar, o que perguntar, o que examinar e o que muda a conduta.
#let mapa(titulo, id, perigo: [], pergunte: [], examine: [], muda: [], casos: ()) = block(width: 100%, above: 1.15em, below: 1.15em, breakable: false, radius: 6pt, clip: true, stroke: 1pt + petroleo, fill: white, {
  set text(font: "Nunito", size: 8.75pt, fill: tinta, hyphenate: false); set par(justify: false, leading: .52em, spacing: .6em)
  set list(indent: 0pt, body-indent: 4.5pt, spacing: .56em)
  [#metadata((titulo: titulo, id: id))<mapa>#metadata(id)#label("mapa-" + id)]
  block(width: 100%, above: 0pt, below: 0pt, fill: petroleo, inset: (x: 10pt, y: 6.5pt), grid(columns: (1fr, auto), align: horizon,
    text(weight: 900, size: 12pt, fill: white, titulo),
    if casos.len() > 0 { text(size: 8.2pt, weight: 700, fill: rgb("#CFE0E3"))[#if casos.len() == 1 [caso] else [casos] #text(fill: amarelo, casos-n(..casos))] }))
  block(width: 100%, above: 0pt, below: 0pt, fill: coral-cl, inset: (x: 10pt, y: 6pt), { icone("siren", coral-esc, tam: 9pt); h(3.5pt); text(weight: 900, fill: coral-esc)[Não pode esperar: ]; text(weight: 700, perigo) })
  grid(columns: (1fr, 1.12fr), inset: (x: 10pt, top: 7pt, bottom: 8pt), stroke: (x, y) => if x == 1 { (left: .7pt + linha) },
    { block(above: 0pt, below: 5pt, { icone("message-circle", petroleo, tam: 9pt); h(3.5pt); text(weight: 900, fill: petroleo)[Pergunte] }); pergunte },
    { block(above: 0pt, below: 5pt, { icone("hand", petroleo, tam: 9pt); h(3.5pt); text(weight: 900, fill: petroleo)[Examine] }); examine })
  block(width: 100%, above: 0pt, below: 0pt, fill: verde-cl, inset: (x: 10pt, top: 6.5pt, bottom: 7.5pt), { block(above: 0pt, below: 4.5pt, { icone("arrow-right", verde-esc, tam: 9pt); h(3.5pt); text(weight: 900, fill: verde-esc)[Muda a conduta] }); muda })
})

/// Lista das fichas de queixa, por grupo, com a página. Grupo = o título (`===`) acima da ficha.
#let mapas-indice() = context {
  set text(font: "Nunito", size: 9pt, hyphenate: false); set par(justify: false, leading: .4em)
  let grupos = ()
  for m in query(<mapa>) {
    let g = query(heading.where(level: 3).before(m.location())).last()
    if grupos.len() == 0 or grupos.last().at(0) != g.body { grupos.push((g.body, ())) }
    grupos.last().at(1).push(m)
  }
  let um(g) = block(breakable: false, above: 0pt, below: 11pt, width: 100%, {
    block(above: 0pt, below: 5pt, text(weight: 900, size: 9.8pt, fill: coral-esc, g.at(0)))
    for m in g.at(1) {
      block(above: 4.6pt, below: 0pt, link(m.location(), grid(columns: (1fr, auto), column-gutter: 4pt, align: (left, right + bottom), { text(weight: 600, m.value.titulo); h(4pt); box(width: 1fr, repeat(gap: 3pt, text(fill: linha)[.])) }, text(weight: 800, fill: petroleo, str(counter(page).at(m.location()).first())))))
    }
  })
  let total = grupos.map(g => g.at(1).len() + 1.6).sum(default: 0)
  let (a, b, n) = ((), (), 0)
  for g in grupos { let k = g.at(1).len() + 1.6; if n + k / 2 <= total / 2 { a.push(g) } else { b.push(g) }; n += k }
  block(width: 100%, breakable: false, fill: creme, radius: 6pt, inset: (x: 12pt, top: 11pt, bottom: 1pt), grid(columns: (1fr, 1fr), column-gutter: 15pt, a.map(um).join(), b.map(um).join()))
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
    width: 17cm, height: 24cm, margin: (x: 1.9cm, top: 2.05cm, bottom: 1.9cm), fill: papel,
    background: context {
      let pg = here().page()
      let fins = query(<fim-capitulos>)
      if fins.len() > 0 and fins.first().location().page() <= pg { return }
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
      if query(<secao>).any(c => c.location().page() == pg) { return }
      let c = ant.last().value
      let k = query(<caso>).filter(c => c.location().page() <= pg)
      let antes-dos-casos = query(<secao>).any(c => c.value.id == "casos" and c.location().page() < pg)
      set text(font: "Nunito", size: 7.9pt, fill: cinza)
      if k.len() > 0 { grid(columns: (1fr, auto), text(weight: 700)[Casos clínicos], text(weight: 800, fill: petroleo)[Caso #k.last().value.n · #k.last().value.grupo]) }
      else if antes-dos-casos { grid(columns: (1fr, auto), text(weight: 700, partes.at(c.parte).titulo), text(weight: 800, fill: petroleo)[Casos clínicos]) }
      else { grid(columns: (1fr, auto), text(weight: 700, partes.at(c.parte).titulo), text(weight: 800, fill: petroleo)[#c.n · #c.titulo]) }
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
  // "RV 9,9" nunca se separa no fim da linha
  show regex("RV [0-9]+(,[0-9]+)?"): it => box(it)
  show link: it => it
  corpo
}
