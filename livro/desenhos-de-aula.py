"""Desenha em vetor os quadros que só as aulas têm e guarda em livro/quadros-de-aula/.

Uso: python3 livro/desenhos-de-aula.py [nome ...]   (precisa do node com o Playwright e das fontes em livro/fontes/)
Depois: python3 livro/figuras-de-aula.py <nome ...>, que põe a marca e atualiza o índice.
Letra grande de propósito: no celular a figura aparece com uns 350 pontos de largura.
"""
import base64, math, os, subprocess, sys, tempfile
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
PAPEL, TINTA, LINHA, CORACAO, PACIENTE = '#FFFBF7', '#0F4C5C', '#3E7584', '#FF6B5B', '#FFC93C'


def heredograma(coracao):
    """Três gerações de uma família inventada. `coracao`: pinta quem morreu do coração."""
    # nome: (x, y, forma, morto, do coração, linha 1, linha 2)
    gente = [
        (118, 74, 'h', True, True, 'Morte súbita', '49 anos'),
        (326, 74, 'm', False, False, 'Saudável', '88 anos'),
        (534, 74, 'h', True, False, 'Acidente', '60 anos'),
        (742, 74, 'm', True, False, 'AVC', '84 anos'),
        (222, 300, 'h', True, True, 'Infarto', '52 anos'),
        (638, 300, 'm', False, False, 'Pressão alta', '74 anos'),
        (196, 540, 'm', False, False, 'Saudável', '50 anos'),
        (430, 540, 'h', False, False, 'Paciente', '46 anos'),
        (664, 540, 'h', False, False, 'Colesterol alto', '43 anos'),
    ]
    R = 36
    tracos = [
        (118, 74, 326, 74), (534, 74, 742, 74), (222, 74, 222, 300), (638, 74, 638, 300),
        (222, 300, 638, 300), (430, 300, 430, 448), (196, 448, 664, 448), (196, 448, 196, 540), (430, 448, 430, 540), (664, 448, 664, 540),
    ]
    s = [f'<rect width="860" height="668" fill="{PAPEL}"/>']
    s += [f'<path d="M{a} {b}L{c} {d}" stroke="{LINHA}" stroke-width="5" stroke-linecap="round"/>' for a, b, c, d in tracos]
    for x, y, forma, morto, cor, um, dois in gente:
        fundo = PACIENTE if um == 'Paciente' else CORACAO if cor and coracao else '#FFFFFF'
        if forma == 'h':
            s.append(f'<rect x="{x - R}" y="{y - R}" width="{2 * R}" height="{2 * R}" rx="5" fill="{fundo}" stroke="{TINTA}" stroke-width="5"/>')
        else:
            s.append(f'<circle cx="{x}" cy="{y}" r="{R + 1}" fill="{fundo}" stroke="{TINTA}" stroke-width="5"/>')
        if morto:
            s.append(f'<path d="M{x - 52} {y + 52}L{x + 52} {y - 52}" stroke="{TINTA}" stroke-width="5" stroke-linecap="round"/>')
        # O nome fica sobre um fundo de papel, para a linha da família não passar por trás das letras.
        for k, (t, peso) in enumerate([(um, 800), (dois, 700)]):
            s.append(f'<text x="{x}" y="{y + 78 + 33 * k}" text-anchor="middle" font-family="Nunito" font-weight="{peso}" font-size="30" fill="{TINTA}" stroke="{PAPEL}" stroke-width="9" paint-order="stroke" stroke-linejoin="round">{t}</text>')
    return 860, 668, ''.join(s)


def palavra(x, y, t, tam=34, cor=TINTA, peso=800, ancora='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{ancora}" font-family="Nunito" font-weight="{peso}" font-size="{tam}" fill="{cor}">{t}</text>'


def reflexos(notas):
    """Homem de frente com os cinco reflexos de cada lado. `notas`: o caso da aula de força, já anotado."""
    foto = base64.b64encode(open(f'{AQUI}/quadros-de-aula/homem-bracos-abertos.webp', 'rb').read()).decode()
    s = [f'<image href="data:image/webp;base64,{foto}" width="860" height="800"/>']
    s += [palavra(124, 62, 'Direita dele', 34, LINHA, 800), palavra(724, 62, 'Esquerda dele', 34, LINHA, 800)]
    # Lado direito dele, à esquerda de quem olha: nome, tendão, lugar da nota, nota da direita. O outro lado é o espelho.
    linhas = [
        ('Tríceps', (303, 246), (158, 170), '0'),
        ('Bíceps', (292, 288), (84, 296), '++'),
        ('Punho', (238, 358), (84, 424), '++'),
        ('Joelho', (390, 582), (206, 574), '++++'),
        ('Calcanhar', (380, 716), (206, 706), '++++'),
    ]
    for nome, (tx, ty), (nx, ny), nota in linhas:
        for lado in (0, 1):
            vira = (lambda x: 860 - x) if lado else (lambda x: x)
            n = '++' if lado else nota
            mudou = n != '++'
            cor, fundo = ('#B3261E', '#FFE9E6') if mudou else (TINTA, '#FFFFFF')
            larg = 130 if len(n) > 2 else 76
            # Sem nota, o fio para antes do círculo que o app desenha ali.
            k = 0 if notas else 32 / math.hypot(tx - nx, ty - ny)
            s.append(f'<path d="M{vira(nx + k * (tx - nx)):.1f} {ny + k * (ty - ny):.1f}L{vira(tx)} {ty}" stroke="{cor if notas else LINHA}" stroke-width="3.5"/>')
            s.append(f'<circle cx="{vira(tx)}" cy="{ty}" r="8" fill="{cor if notas else LINHA}" stroke="#FFFFFF" stroke-width="3"/>')
            if notas:
                s.append(f'<rect x="{vira(nx) - larg / 2}" y="{ny - 29}" width="{larg}" height="58" rx="29" fill="{fundo}" stroke="{cor}" stroke-width="4"/>')
                s.append(palavra(vira(nx), ny + 15, n, 44, cor, 900))
            s.append(palavra(vira(nx), ny + 62, nome, 31, TINTA, 700))
    return 860, 800, ''.join(s)


def campo(esquerdo, direito):
    """O campo de cada olho, como o paciente vê. Cada lado: a parte que sumiu ('e', 'd', 'tudo' ou '')."""
    s = [f'<rect width="860" height="470" fill="{PAPEL}"/>']
    R = 165
    for x, some, nome in [(222, esquerdo, 'Olho esquerdo'), (638, direito, 'Olho direito')]:
        s.append(f'<circle cx="{x}" cy="196" r="{R}" fill="#FFFFFF"/>')
        if some == 'tudo':
            s.append(f'<circle cx="{x}" cy="196" r="{R}" fill="#4A5A61"/>')
        elif some:
            s.append(f'<path d="M{x} {196 - R}A{R} {R} 0 0 {0 if some == "e" else 1} {x} {196 + R}Z" fill="#4A5A61"/>')
        s.append(f'<path d="M{x - R} 196H{x + R}M{x} {196 - R}V{196 + R}" stroke="{LINHA}" stroke-width="3" stroke-dasharray="8 8"/>')
        s.append(f'<circle cx="{x}" cy="196" r="{R}" fill="none" stroke="{TINTA}" stroke-width="6"/>')
        s.append(palavra(x, 420, nome, 34))
    return 860, 470, ''.join(s)


def queda(pontos):
    """A nota de Glasgow ao longo da manhã: (hora, nota)."""
    s = [f'<rect width="860" height="520" fill="{PAPEL}"/>']
    px = lambda k: 150 + k * 560 / (len(pontos) - 1)
    py = lambda n: 90 + (15 - n) * 290 / 8
    s.append(f'<path d="M70 430H800" stroke="{LINHA}" stroke-width="5" stroke-linecap="round"/>')
    s.append('<path d="M' + 'L'.join(f'{px(k)} {py(n)}' for k, (_, n) in enumerate(pontos)) + f'" fill="none" stroke="{CORACAO}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    for k, (h, n) in enumerate(pontos):
        s += [f'<circle cx="{px(k)}" cy="{py(n)}" r="46" fill="#FFFFFF" stroke="{TINTA}" stroke-width="6"/>', palavra(px(k), py(n) + 17, n, 48), palavra(px(k), 486, h, 36, TINTA, 700)]
    return 860, 520, ''.join(s)


DESENHOS = {
    'heredograma': lambda: heredograma(False),
    'heredograma-coracao': lambda: heredograma(True),
    'reflexos-em-branco': lambda: reflexos(False),
    'reflexos-anotados': lambda: reflexos(True),
    'campo-inteiro': lambda: campo('', ''),
    'campo-um-olho': lambda: campo('', 'tudo'),
    'campo-lados-de-fora': lambda: campo('e', 'd'),
    'campo-mesmo-lado': lambda: campo('d', 'd'),
    'glasgow-caindo': lambda: queda([('20 h', 13), ('21 h', 11), ('22 h', 9)]),
}
JS = r"""
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const { itens, fontes } = JSON.parse(fs.readFileSync(process.argv[2]));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
  const css = Object.entries(fontes).map(([peso, dado]) => `@font-face{font-family:Nunito;font-weight:${peso};src:url(data:font/ttf;base64,${dado})}`).join('');
  for (const [n, w, h, svg] of itens) {
    await p.setContent(`<style>${css}*{margin:0}svg{display:block}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}">${svg}</svg>`);
    await p.evaluate(() => Promise.all([document.fonts.load('800 30px Nunito'), document.fonts.load('700 30px Nunito')]));
    await p.locator('svg').screenshot({ path: `${process.argv[3]}/${n}.png` });
  }
  await b.close();
})();
"""

if __name__ == '__main__':
    import json
    fonte = lambda f: base64.b64encode(open(f'{AQUI}/fontes/{f}', 'rb').read()).decode()
    with tempfile.TemporaryDirectory() as t:
        nomes = sys.argv[1:] or list(DESENHOS)
        json.dump({'itens': [[n, *DESENHOS[n]()] for n in nomes], 'fontes': {700: fonte('Nunito_700Bold.ttf'), 800: fonte('Nunito_800ExtraBold.ttf')}}, open(t + '/a.json', 'w'))
        open(t + '/a.js', 'w').write(JS)
        subprocess.run(['node', t + '/a.js', t + '/a.json', t], check=True)
        for n in nomes:
            Image.open(f'{t}/{n}.png').convert('RGB').save(f'{AQUI}/quadros-de-aula/{n}.webp', 'WEBP', lossless=True)
    print(len(nomes), 'desenhos em livro/quadros-de-aula/')
