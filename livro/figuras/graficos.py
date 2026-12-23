"""Gráficos do livro: curvas no tempo, ritmos, sons e sequências."""
import math

from tracos import *  # noqa: F403


def tira(y, h, nome, dica, x=0, w=196, cor=PET, f=CREME):
    """Etiqueta à esquerda de uma linha de comparação: nome e uma dica curta."""
    ls = dica if isinstance(dica, (list, tuple)) else [dica]
    justo = h < 60 and len(ls) > 1  # caixa baixa com duas linhas de dica: tudo um ponto menor
    alto = 18 + 15.6 * len(ls) if justo else 20 + 17 * len(ls)
    y0 = y + (h - alto) / 2 + (13.6 if justo else 15)
    return (ret(x, y, w, h, f, None, r=8) + ret(x, y, 6, h, cor, None, r=3)
            + txt(x + 18, round(y0, 1), nome, 16 if justo else 17, PET, 900, 'start') + txt(x + 18, round(y0 + (16.4 if justo else 19), 1), ls, 13 if justo else 14.3, CINZA, 600, 'start'))


# ------------------------------------------------------- 1: as cinco etapas
@fig('a-entrevista-clinica-1', 680, 268)
def _():
    o = ''
    et = [('Acolher', 'e se identificar', PETCC), ('Ouvir', 'a história livre', VERDEC), ('Perguntar', 'o que faltou', VERDEC),
          ('Devolver', 'o resumo', AMARC), ('Fechar', 'e tirar dúvidas', PETCC)]
    for i, (a, b, c) in enumerate(et):
        x = 4 + i * 134
        rec = f'L{x + 15} 56' if i else ''
        o += cam(f'M{x} 8 H{x + 116} L{x + 131} 56 L{x + 116} 104 H{x} {rec} Z', AMAR if i == 3 else c, 3, c)
        m = x + (66 if i else 60)
        o += num(m, 32, i + 1, PET, BRANCO, 14, 17) + txt(m, 70, a, 18, PET, 900) + txt(m, 90, '~' + b, 13.8, CINZA, 700)
    o += cam('M142 124 L400 148 L400 176 L142 200 Z', VERDE, 2, '#E8F8EF')
    o += txt(154, 168, 'perguntas abertas', 17, '#17724A', 900, 'start') + txt(390, 167, 'dirigidas', 14.5, '#17724A', 800, 'end')
    o += cam('M470 126 L482 110 L494 126 Z', None, 0, AMARC) + ret(418, 125, 258, 72, AMARC, None, r=10)
    o += txt(547, 154, '“Foi isso? Entendi certo?”', 17, '#7A5600', 900) + txt(547, 177, 'Ele corrige antes de você encerrar.', 14, '#7A5600', 700)
    o += ret(4, 218, 672, 42, PET, None, r=21) + txt(340, 245, 'Escuta ativa e respeito, nas cinco etapas', 17.5, BRANCO, 800)
    return o


# -------------------------------------------- 2: a história é uma curva
@fig('queixa-principal-e-hda-1', 680, 372)
def _():
    o = ''
    for x, w, t, d in ((0, 238, 'Como é', ['Localização, intensidade,', 'caráter, duração, frequência']),
                       (250, 214, 'O que muda', ['Melhora e piora: posição,', 'esforço, alimento, remédio']),
                       (476, 204, 'O que vem junto', ['Sintomas associados,', 'do mesmo período'])):
        o += ret(x, 0, w, 84, CREME, None, r=10) + txt(x + 16, 28, t, 17.5, PET, 900, 'start') + txt(x + 16, 51, d, 14.2, CINZA, 600, 'start')
    # a curva
    f = lambda x: 262 - 92 * (1 / (1 + math.exp(-(x - 170) / 26))) + 40 * math.exp(-((x - 330) / 48) ** 2) - 34 * (1 / (1 + math.exp(-(x - 440) / 24))) + 7 * math.sin(x / 13) * (x > 120)
    p = amostra(f, 60, 616)
    o += area(p, 272, CORALC) + linha(p, CORAL, 4.5)
    o += lin(40, 272, 650, 272, PET, 3) + ponta(664, 272, 0, PET, 13)
    for x in (119, 357, 578):
        o += lin(x, 84, x, 120, PETC, 2.5, '3 6')
    for x, c in ((92, PET), (338, PET), (616, CORALE)):
        y = f(x)
        o += lin(x, y, x, 272, c, 2.2, '4 5') + cir(x, y, 8, c, BRANCO, 2.5)
    for x, w, t, d, c, cf in ((0, 196, 'Início', ['Quando? Súbito,', 'ou aos poucos?'], PET, PETCC), (230, 216, 'Evolução', ['o que mudou, e com', 'que tratamento?'], PET, PETCC),
                              (476, 204, 'Hoje', ['Como está agora?', 'É o mais esquecido'], BRANCO, CORALE)):
        o += ret(x, 290, w, 80, cf, None, r=10)
        o += txt(x + 16, 317, t, 17.5, c, 900, 'start') + txt(x + 16, 339, d, 14.2, BRANCO if c == BRANCO else CINZA, 700 if c == BRANCO else 600, 'start')
    return o


# ------------------------------------------------- 5: os sons de Korotkoff
@fig('pressao-arterial-2', 680, 392)
def _():
    X0, X1 = 62, 672
    Y = lambda p: 26 + (166 - p) * 1.72
    man = lambda x: 158 - 104 * (x - X0) / (X1 - X0)
    xs, xd = X0 + (158 - 120) / 104 * (X1 - X0), X0 + (158 - 80) / 104 * (X1 - X0)
    T = 23.5

    def art(x):
        t = ((x - xs) / T) % 1
        s = math.sin(t / .2 * math.pi / 2) if t < .2 else math.exp(-(t - .2) * 2.6) + .10 * math.exp(-((t - .5) / .06) ** 2)
        return Y(78 + 42 * min(1, s) if t < .2 else 78 + 42 * s * (1 - (t - .2) / .8 * .35))

    o = ret(round(xs, 1), 14, round(xd - xs, 1), 300, '#E4F7EC', None, r=0)
    o += txt((xs + xd) / 2 + 24, 34, ['a artéria abre e fecha:', 'faz barulho'], 15, '#17724A', 800)
    o += lin(X0, 14, X0, 236, PET, 2) + txt(X0 - 8, 30, 'mmHg', 12.5, CINZA, 700, 'end')
    for p in (120, 80):
        o += lin(X0, Y(p), X1, Y(p), PET2, 1.6, '5 6') + txt(X0 - 8, Y(p) + 5.5, str(p), 16, PET, 900, 'end')
    o += linha(amostra(art, X0 + 2, X1, 1400), CORAL, 2.4)
    o += lin(X0, Y(158), X1, Y(54), PET, 5.5)
    o += txt(X0 + 14, Y(158) - 4, 'manguito esvaziando', 15.5, PET, 900, 'start')
    o += txt(X0 + 14, Y(80) + 25, 'pressão dentro da artéria', 15.5, CORALE, 800, 'start')
    # os sons, um por batimento
    b, n = 292, 0
    o += lin(X0, b, X1, b, PETC, 2.5)
    fases = [(3, 'I', 24), (2, 'II', 12), (3, 'III', 30), (2, 'IV', 10)]
    lim = [xs]
    for q, nome, a in fases:
        for _k in range(q):
            x = xs + T * (n + .12) + 4
            n += 1
            if nome == 'II':
                o += ''.join(lin(round(x + d, 1), b - a * k, round(x + d, 1), b + a * k * .5, PET, 2) for d, k in ((-4, .6), (0, 1), (4, .75), (8, .45)))
            elif nome == 'IV':
                o += lin(round(x, 1), b - a, round(x, 1), b + 4, PET2, 7)
            else:
                o += lin(round(x, 1), b - a, round(x, 1), b + 8, PET, 5)
        lim.append(xs + T * n)
    for k in range(4):
        o += txt((lim[k] + lim[k + 1]) / 2, 332, fases[k][1], 16.5, PET, 900)
    o += txt((X0 + xs) / 2, 332, 'silêncio', 15, CINZA, 700) + txt((xd + X1) / 2, 332, 'V: silêncio', 15, CINZA, 700)
    for x, t, d in ((xs, '1º som: sistólica', 'middle'), (xd, 'Fim do som: diastólica', 'middle')):
        o += lin(x, Y(120 if x == xs else 80), x, 344, CORALE, 2.2, '3 5') + cir(x, Y(120 if x == xs else 80), 8, AMAR, PET, 2.5)
        w = 176 if x == xs else 206
        o += cam(f'M{x - 9:.1f} 353 L{x:.1f} 343 L{x + 9:.1f} 353 Z', None, 0, CORALE) + ret(round(min(x - w / 2, 676 - w), 1), 352, w, 34, CORALE, None, r=9)
        o += txt(round(min(x, 676 - w / 2), 1), 375, t, 16.5, BRANCO, 900)
    return o


# --------------------------------------------------- 6: o desenho do pulso
@fig('frequencia-cardiaca-e-pulso-2', 680, 434)
def _():
    o, H, G = '', 56, 7

    def onda(t, a, sub=.16, queda=2.6, no=.12):
        """Uma pulsação: t de 0 a 1, `a` é a altura."""
        if t < 0 or t > 1:
            return 0
        if t < sub:
            return a * math.sin(t / sub * math.pi / 2) ** 1.3
        return a * (math.exp(-(t - sub) * queda) * (1 - (t - sub) / (1 - sub)) + no * math.exp(-((t - sub - .27) / .055) ** 2))

    A, T = 196 + 22, 74
    casos = [('Normal', 'sobe, faz um pico e desce', VERDE), ('Célere', 'sobe alto e despenca', PET), ('Parvus', 'pequeno e lento', PET), ('Filiforme', 'mole, quase some', PET),
             ('Alternante', ['forte e fraca,', 'no tempo certo'], PET), ('Bigeminado', ['a fraca chega cedo,', 'e vem uma pausa'], PET), ('Paradoxal', 'enfraquece ao inspirar', PET)]
    for i, (n, d, c) in enumerate(casos):
        y = i * (H + G)
        o += tira(y, H, n, d, cor=c)
        b = y + H - 9
        o += lin(A - 6, b, 676, b, CINZAC, 1.6)

        def desenha(bat, **k):
            f = lambda x: b - sum(onda((x - x0) / k.get('dur', T), a, k.get('sub', .16), k.get('queda', 2.6), k.get('no', .12)) for x0, a in bat)
            p = amostra(f, A - 4, 674, 700)
            return area(p, b, VERDEC if c == VERDE else PETCC) + linha(p, c, 3)
        xs = [A + 4 + T * k for k in range(6)]
        if n == 'Normal':
            o += desenha([(x, 33) for x in xs])
        elif n == 'Célere':
            o += desenha([(x, 47) for x in xs], sub=.09, queda=9, no=0)
        elif n == 'Parvus':
            o += desenha([(x, 21) for x in xs], sub=.42, queda=2.4, no=0)
        elif n == 'Filiforme':
            o += desenha([(x, 9) for x in xs], sub=.2, no=0)
        elif n == 'Alternante':
            o += desenha([(x, 36 if k % 2 == 0 else 17) for k, x in enumerate(xs)])
            o += ''.join(cir(x + 12, b + 5, 2.6, CORAL, None) for x in xs)
        elif n == 'Bigeminado':
            bat = [z for k in range(3) for z in ((xs[2 * k], 36), (xs[2 * k] + 50, 15))]
            o += desenha(bat, dur=58)
            o += ''.join(cir(x + 9, b + 5, 2.6, CORAL, None) for x, _a in bat)
        else:
            for k in (0, 1):
                o += ret(xs[3 * k] + 62, y + 2, 96, H - 12, AZULC, None, r=6) + txt(xs[3 * k] + 110, y + 15, 'inspiração', 12.5, AZUL, 800)
            o += desenha([(x, (30, 13, 12)[k % 3]) for k, x in enumerate(xs)])
    return o


# --------------------------------------------------- 7: curvas de febre
@fig('temperatura-e-frequencia-respiratoria-2', 680, 398)
def _():
    o, W, H = '', 334, 193
    r = lambda x, a, b: a + (b - a) * (.5 - .5 * math.cos(2 * math.pi * x))
    casos = [('Contínua', 'sempre alta, varia até 1 °C no dia', lambda d: r(d, 39.0, 39.7)),
             ('Remitente', 'varia mais de 1 °C, sem chegar ao normal', lambda d: r(d, 37.9, 39.8)),
             ('Intermitente', 'volta ao normal entre os picos', lambda d: 36.7 + 3.1 * max(0, math.sin(2 * math.pi * (d - .2))) ** .8),
             ('Recorrente', 'dias com febre, dias sem', lambda d: 36.7 + 2.9 / (1 + math.exp(-(d - .35) * 14)) / (1 + math.exp((d - 2.1) * 14)) + 2.9 / (1 + math.exp(-(d - 4.6) * 14)) / (1 + math.exp((d - 6.4) * 14)) + .12 * math.sin(d * 9))]
    for i, (n, s, f) in enumerate(casos):
        x, y = (i % 2) * (W + 12), (i // 2) * (H + 12)
        o += ret(x, y, W, H, CREME, None, r=12) + txt(x + 16, y + 28, n, 19, PET, 900, 'start') + txt(x + 16, y + 48, s, 14, CINZA, 600, 'start')
        ax, bx, base = x + 18, x + W - 18, y + H - 20
        Y = lambda t: base - 14 - (t - 36.5) * 26
        dias = 6
        for d in range(dias + 1):
            q = ax + (bx - ax) * d / dias
            o += lin(q, y + 62, q, base, '#E3DCCB', 1.4)
        p = [(ax + (bx - ax) * k / 360, Y(f(k / 360 * dias))) for k in range(361)]
        nor = Y(37.2)
        o += area([(a, min(b, nor)) for a, b in p], nor, CORALC) + linha(p, CORAL, 3.6)
        o += lin(ax, nor, bx, nor, '#17724A', 2.4, '7 6')
        o += lin(bx - 78, base + 9, bx - 52, base + 9, '#17724A', 2.4, '7 5') + txt(bx, base + 13.5, 'normal', 13.5, '#17724A', 800, 'end') + txt(ax, base + 13, 'dias', 12.5, CINZA, 700, 'start') + seta(ax + 32, base + 9, ax + 66, base + 9, CINZA, 1.8, 8)
    return o


# --------------------------------------------- 7: ritmos da respiração
@fig('temperatura-e-frequencia-respiratoria-3', 680, 300)
def _():
    o, H, G, A = '', 69, 8, 236
    casos = [('Eupneia', 'regular e tranquila', VERDE), ('Cheyne-Stokes', ['cresce, diminui', 'e para'], PET), ('Kussmaul', ['ampla e rápida,', 'com pausas curtas'], PET), ('Biot', ['sem nenhum', 'padrão'], PET)]
    for i, (n, d, c) in enumerate(casos):
        y = i * (H + G)
        o += tira(y, H, n, d, w=214, cor=c)
        b = y + H - 8
        o += lin(A - 6, b, 676, b, CINZAC, 1.6)
        ond = []  # (início, largura, altura)
        if n == 'Eupneia':
            ond = [(A + 48 * k, 46, 34) for k in range(9)]
        elif n == 'Cheyne-Stokes':
            al = [12, 25, 41, 54, 41, 25, 12]
            ond = [(A + 26 * k, 25, a) for k, a in enumerate(al)] + [(A + 256 + 26 * k, 25, a) for k, a in enumerate(al)]
        elif n == 'Kussmaul':
            ond = [(A + 36.5 * k, 31, 55) for k in range(12)]
        else:
            ond = [(A, 24, 30), (A + 26, 34, 52), (A + 62, 20, 16), (A + 128, 30, 40), (A + 160, 18, 22), (A + 232, 36, 55), (A + 268, 20, 30), (A + 290, 22, 12), (A + 352, 24, 44), (A + 400, 32, 25)]

        def f(x):
            for x0, w, a in ond:
                if x0 <= x <= x0 + w:
                    return b - a * math.sin((x - x0) / w * math.pi) ** 1.15
            return b
        p = amostra(f, A - 4, 674, 900)
        o += area(p, b, VERDEC if c == VERDE else PETCC) + linha(p, c, 3)
        if n == 'Cheyne-Stokes':
            o += txt(A + 219, b - 8, 'apneia', 13.5, CORALE, 800) + lin(A + 188, b, A + 250, b, CORAL, 4.5)
        if n == 'Biot':
            o += lin(A + 88, b, A + 122, b, CORAL, 4.5) + lin(A + 184, b, A + 226, b, CORAL, 4.5) + lin(A + 318, b, A + 346, b, CORAL, 4.5)
    return o


# ------------------------------------------------- 17 e 18: sons do coração
BB = '#17724A'


def bulha(x, m, forte=1.0, tipo='B1'):
    """B1 é larga (grave), B2 é fina e alta (aguda), simétricas em torno de `m`."""
    e, a = (10, 17 * forte) if tipo == 'B1' else (5.5, 20 * forte)
    return lin(x, round(m - a, 1), x, round(m + a, 1), PET, e)


def envelope(x0, x1, alt, m, passo=4.6):
    """Sopro: tracinhos cuja altura segue `alt(t)`, com t de 0 a 1."""
    n = max(2, int((x1 - x0) / passo))
    pts = [(x0 + (x1 - x0) * k / n, alt(k / n)) for k in range(n + 1)]
    cima = ' L'.join(f'{x:.1f} {m - a:.1f}' for x, a in pts)
    baixo = ' L'.join(f'{x:.1f} {m + a:.1f}' for x, a in reversed(pts))
    o = cam(f'M{cima} L{baixo} Z', None, 0, CORALC)
    return o + ''.join(lin(round(x, 1), round(m - a, 1), round(x, 1), round(m + a, 1), CORAL, 2.3) for x, a in pts if a > .8)


@fig('ausculta-cardiaca-2', 680, 436)
def _():
    o, H, G, A, C, S, Y0 = '', 50, 7, 222, 232, 84, 40
    b1 = [A + 34, A + 34 + C]
    for x in b1:
        o += ret(x, 0, S, 436, PETCC, None, r=8) + txt(x + S / 2, 24, 'sístole', 15, PET, 900)
        o += txt(min(x + S + 64, 648), 24, 'diástole', 15, CINZA, 800)
    linhas = [('Bulhas normais', 'TUM-TA', VERDE), ('Desdobramento', 'na inspiração: TUM-TLA', PET), ('B3', 'PA-TA-TA, som grave', CORAL), ('B4', 'TA-TUM-TA, som grave', CORAL),
              ('Estalido mitral', 'agudo, seco, após B2', CORAL), ('Estalido de ejeção', 'agudo, colado em B1', CORAL), ('Clique', 'agudo, no meio da sístole', CORAL)]
    for i, (n, d, c) in enumerate(linhas):
        y = Y0 + i * (H + G)
        m = y + H / 2
        o += tira(y, H, n, d, w=206, cor=c) + lin(A - 4, m, 676, m, PETC, 2)
        for x in b1:
            o += bulha(x, m)
            if n == 'Desdobramento':
                o += lin(x + S - 5, m - 19, x + S - 5, m + 19, PET, 4.5) + lin(x + S + 7, m - 15, x + S + 7, m + 15, CORAL, 4.5)
            else:
                o += bulha(x + S, m, tipo='B2')
            if n == 'B3':
                o += lin(x + S + 36, m - 9, x + S + 36, m + 9, CORAL, 12)
            elif n == 'B4':
                o += lin(x - 22, m - 9, x - 22, m + 9, CORAL, 12)
            elif n == 'Estalido mitral':
                o += lin(x + S + 20, m - 17, x + S + 20, m + 17, CORAL, 3.4)
            elif n == 'Estalido de ejeção':
                o += lin(x + 14, m - 17, x + 14, m + 17, CORAL, 3.4)
            elif n == 'Clique':
                o += lin(x + 50, m - 17, x + 50, m + 17, CORAL, 3.4)
    m = Y0 + H / 2
    for x in b1[:1]:
        o += txt(x + 12, m - 9, 'B1', 14, PET, 900, 'start') + txt(x + S + 9, m - 9, 'B2', 14, PET, 900, 'start')
    return o


@fig('sopros-cardiacos-1', 680, 412)
def _():
    o, H, G, A, S, Y0 = '', 68, 8, 250, 142, 38
    b1, b2, b3 = A + 16, A + 16 + S, A + 16 + 396
    o += ret(b1, 0, S, 412, PETCC, None, r=8) + txt(b1 + S / 2, 24, 'sístole', 15.5, PET, 900) + txt((b2 + b3) / 2, 24, 'diástole', 15.5, CINZA, 800)
    linhas = [('Ejeção: diamante', ['B1 limpa, e o sopro', 'sobe e desce'], VERDE), ('Regurgitação: platô', ['cobre B1 e vai igual', 'até B2'], PET), ('Aspirativo', ['cola em B2, agudo,', 'e vai sumindo'], CORAL),
              ('Ruflar', ['uma pausa, um ronco', 'e um reforço no fim'], AMAR), ('Contínuo', ['passa por cima de B2', 'e não para'], AZUL)]
    for i, (n, d, c) in enumerate(linhas):
        y = Y0 + i * (H + G)
        m = y + H / 2
        o += tira(y, H, n, d, w=226, cor=c) + lin(A, m, 676, m, PETC, 2)
        if i == 0:
            o += envelope(b1 + 20, b2 - 12, lambda t: 25 * (1 - abs(2 * t - 1)), m)
        elif i == 1:
            o += envelope(b1, b2, lambda t: 16, m)
        elif i == 2:
            o += envelope(b2, b2 + 150, lambda t: 21 * (1 - t) ** .9, m)
        elif i == 3:
            o += envelope(b2 + 52, b3 - 5, lambda t: 14 * (1 - t) ** .6 + 1.5 if t < .74 else 7 + 15 * (t - .74) / .26, m)
        else:
            o += envelope(b1 + 8, b3 - 14, lambda t: 5 + 18 * math.exp(-((t - .36) / .3) ** 2), m)
        o += bulha(b1, m, 1.15) + bulha(b2, m, 1.15, 'B2') + bulha(b3, m, 1.15)
        if i == 3:
            o += txt(b2 + 27, m - 9, 'pausa', 13.5, CORALE, 800)
    m = Y0 + H / 2
    o += txt(b1 - 9, m - 13, 'B1', 14.5, PET, 900, 'end') + txt(b2 + 9, m - 13, 'B2', 14.5, PET, 900, 'start') + txt(b3 - 10, m - 13, 'B1', 14.5, PET, 900, 'end')
    return o


# --------------------------------------------------- 19: a coluna da jugular
@fig('pulso-venoso-jugular-e-turgencia-1', 680, 352)
def _():
    o = ret(0, 0, 330, 352, CREME, None, r=12) + ret(344, 0, 336, 352, CREME, None, r=12)
    o += txt(18, 30, 'O nível: quanto?', 18.5, PET, 900, 'start') + txt(362, 30, 'O desenho: como?', 18.5, PET, 900, 'start')
    o += txt(18, 50, 'na vertical, 1 cm por risco', 14, CINZA, 700, 'start')
    # paciente recostado, de perfil: 18 unidades valem 1 cm
    pele, corpo, cm = PELE, '#CFE2E6', 18
    o += cam('M14 298 L139 298 L272 165', PETC, 9)
    o += lin(96, 268, 28, 272, corpo, 44) + lin(100, 262, 206, 156, corpo, 92)
    o += lin(206, 152, 240, 108, pele, 38) + eli(254, 82, 33, 36, pele, None, g=20) + cam('M224 74 L213 88 L226 94 Z', None, 0, pele)
    ax, ay = 157, 139
    # a coluna de sangue: do átrio direito até o pescoço
    o += cir(146, ay + 5 * cm, 15, AZUL, None) + cam(f'M150 {ay + 5 * cm - 8} C160 200 190 168 204 144 L226 {ay - 2 * cm}', AZUL, 10)
    o += cam(f'M229 {ay - 2 * cm - 5} L238 {ay - 2 * cm - 21}', AZUL, 2.4, tr='3 5')
    # a régua
    o += lin(106, ay, 106, ay - 3 * cm, PET, 3) + ''.join(lin(99, ay - k * cm, 113, ay - k * cm, PET, 2.6) for k in range(4))
    o += lin(113, ay, ax, ay, PET, 2, '3 5') + lin(113, ay - 2 * cm, 224, ay - 2 * cm, AZUL, 2.4, '6 5') + lin(113, ay - 3 * cm, 310, ay - 3 * cm, CORALE, 2.8, '7 6')
    o += cir(ax, ay, 7, AMAR, PET, 2.2)
    o += txt(93, ay - 3 * cm + 4, 'limite: 3 cm', 14.3, CORALE, 900, 'end') + txt(93, ay - 2 * cm + 6, 'topo: 2 cm', 14.3, AZUL, 800, 'end')
    o += txt(93, ay + 6, ['ângulo', 'esternal'], 14.3, PET, 800, 'end')
    o += ret(14, 309, 302, 32, CORALE, None, r=9) + txt(165, 331, 'mais de 3 cm: pressão alta', 16, BRANCO, 900)
    # a curva
    x0, x1, b = 362, 664, 206
    f = lambda t: b - (52 * math.exp(-((t - .13) / .052) ** 2) + 13 * math.exp(-((t - .275) / .028) ** 2) - 58 * math.exp(-((t - .43) / .085) ** 2) + 30 * math.exp(-((t - .655) / .075) ** 2) - 20 * math.exp(-((t - .81) / .055) ** 2))
    p = [(x0 + (x1 - x0) * k / 300, f(k / 300)) for k in range(301)]
    X = lambda t: x0 + (x1 - x0) * t
    s1, s2 = X(.215), X(.56)
    o += ret(round(s1, 1), 52, round(s2 - s1, 1), 254, PETCC, None, r=6)
    o += area(p, 292, '#D9E2F8') + linha(p, AZUL, 4.5)
    for t, n, dy, c in ((.13, 'a', -12, PET), (.29, 'c', -14, CINZA), (.655, 'v', -12, PET)):
        o += txt(X(t), f(t) + dy, n, 18 if n != 'c' else 14.5, c, 900)
    o += txt(X(.43), f(.43) + 24, 'x′', 18, CORALE, 900) + txt(X(.81), f(.81) + 24, 'y', 18, CORALE, 900)
    o += seta(X(.43), 98, X(.43), f(.43) - 12, CORALE, 4, 13) + seta(X(.81), 134, X(.81), f(.81) - 12, CORALE, 3, 11)
    o += txt(X(.43), 72, ['afunda', 'mais'], 14, CORALE, 800) + txt(X(.835), 108, ['afunda', 'pouco'], 14, CORALE, 800)
    o += lin(x0, 292, x1, 292, PETC, 2) + lin(s1, 281, s1, 303, PET, 10) + lin(s2, 279, s2, 305, PET, 5.5)
    o += txt(s1, 330, 'B1', 15, PET, 900) + txt(s2, 330, 'B2', 15, PET, 900) + txt((s1 + s2) / 2, 330, 'sístole', 14, CINZA, 700)
    return o


# ---------------------------------------------- 23: os quatro sons normais
@fig('ausculta-pulmonar-1', 680, 356)
def _():
    o, H, G, A, Y0 = '', 74, 8, 262, 32
    o += ret(A, 2, 16, 16, PET, None, r=4) + txt(A + 23, 16, 'inspiração', 15, PET, 800, 'start') + ret(A + 122, 2, 16, 16, CORAL, None, r=4) + txt(A + 145, 16, 'expiração', 15, CORALE, 800, 'start')
    linhas = [('Traqueal', ['no pescoço', 'e na fúrcula'], 150, 40, 40, 208, 58, PET), ('Brônquico', ['junto ao esterno'], 168, 46, 40, 186, 50, PET),
              ('Broncovesicular', ['alto do esterno, e entre', 'escápula direita e coluna'], 196, 33, 0, 196, 33, PET), ('Murmúrio vesicular', ['em quase todo', 'o tórax'], 268, 26, 0, 116, 15, VERDE)]
    for i, (n, d, w1, a1, p, w2, a2, c) in enumerate(linhas):
        y = Y0 + i * (H + G)
        b = y + H - 8
        o += tira(y, H, n, d, w=240, cor=c) + lin(A - 6, b, 676, b, CINZAC, 1.8)
        f1 = lambda x: b - a1 * math.sin((x - A) / w1 * math.pi) ** .62
        q1 = amostra(f1, A + .01, A + w1 - .01, 160)
        z = A + w1 + p
        f2 = lambda x: b - a2 * math.sin((x - z) / w2 * math.pi) ** .62
        q2 = amostra(f2, z + .01, z + w2 - .01, 160)
        o += area(q1, b, PETCC) + linha(q1, PET, 3.4) + area(q2, b, CORALC) + linha(q2, CORAL, 3.4)
        if p:
            o += txt(A + w1 + p / 2, b - 9, 'pausa', 13.5, CINZA, 800)
    return o
