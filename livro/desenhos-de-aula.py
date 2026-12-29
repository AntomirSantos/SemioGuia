"""Desenha em vetor os quadros que só as aulas têm e guarda em livro/quadros-de-aula/.

Uso: python3 livro/desenhos-de-aula.py   (precisa do node com o Playwright e das fontes em livro/fontes/)
Depois: python3 livro/figuras-de-aula.py <nome ...>, que põe a marca e atualiza o índice.
Letra grande de propósito: no celular a figura aparece com uns 350 pontos de largura.
"""
import base64, os, subprocess, tempfile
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


DESENHOS = {'heredograma': lambda: heredograma(False), 'heredograma-coracao': lambda: heredograma(True)}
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
        json.dump({'itens': [[n, *f()] for n, f in DESENHOS.items()], 'fontes': {700: fonte('Nunito_700Bold.ttf'), 800: fonte('Nunito_800ExtraBold.ttf')}}, open(t + '/a.json', 'w'))
        open(t + '/a.js', 'w').write(JS)
        subprocess.run(['node', t + '/a.js', t + '/a.json', t], check=True)
        for n in DESENHOS:
            Image.open(f'{t}/{n}.png').convert('RGB').save(f'{AQUI}/quadros-de-aula/{n}.webp', 'WEBP', lossless=True)
    print(len(DESENHOS), 'desenhos em livro/quadros-de-aula/')
