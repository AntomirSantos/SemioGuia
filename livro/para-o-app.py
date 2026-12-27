"""Leva as figuras do livro para o aplicativo: cada SVG vira um WebP em assets/ilustracoes/.

Uso: python3 livro/para-o-app.py   [nomes para uma prova]  (precisa do node com o Playwright; as fontes ficam em livro/fontes/)
A figura 57, as da introdução, a capa e as aberturas são só do livro.
"""
import glob, io, os, re, subprocess, sys, json, tempfile
from concurrent.futures import ProcessPoolExecutor
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
SO_DO_LIVRO = re.compile(r'^(capa|abertura-|fig-00-|antes-de|da-queixa|ectoscopia-1)')
# O site é aberto a todos: a figura do app leva a marca por cima. As do livro ficam limpas.
MARCA = '''<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;inset:0;width:100%;height:100%"><defs>
<pattern id="marca" width="370" height="190" patternUnits="userSpaceOnUse" patternTransform="rotate(-28)">
<g font-family="Nunito" font-weight="800" font-size="30" fill="#0F4C5C" fill-opacity=".16" stroke="#fff" stroke-opacity=".22" stroke-width=".8">
<text x="15" y="55">SemioGuia</text><text x="200" y="150">SemioGuia</text></g></pattern></defs>
<rect width="100%" height="100%" fill="url(#marca)"/></svg>'''
JS = r"""
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const { nomes, fontes, sai, de, marca } = JSON.parse(fs.readFileSync(process.argv[2]));
  const b = await chromium.launch();
  const css = fontes.map(f => `@font-face{font-family:"${f.familia}";font-weight:${f.peso};font-style:${f.estilo};src:url(data:font/ttf;base64,${fs.readFileSync(f.arq).toString('base64')})}`).join('');
  await Promise.all([0,1,2,3].map(async k => {
    const p = await b.newPage({ deviceScaleFactor: 1.9, viewport: { width: 700, height: 900 } });
    for (let i = k; i < nomes.length; i += 4) {
      const svg = fs.readFileSync(`${de}/${nomes[i]}.svg`, 'utf8').replace(/^<\?xml.*?\?>/, '');
      await p.setContent(`<style>${css}*{margin:0}#f{position:relative;width:680px}#f>svg:first-child{display:block;width:680px;height:auto}body{background:#FFFBF7}</style><div id="f">${svg}${marca}</div>`);
      // os nomes voltam por cima da marca: nenhuma legenda fica coberta
      await p.evaluate(() => {
        const f = document.getElementById('f'), so = f.firstElementChild.cloneNode(true);
        so.querySelectorAll('image,path,rect,circle,ellipse,line,polyline,polygon,use').forEach(e => { if (!e.closest('defs,clipPath,mask')) e.remove(); });
        so.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;background:none';
        f.appendChild(so);
        return document.fonts.ready;
      });
      await p.locator('#f').screenshot({ path: `${sai}/${nomes[i]}.png` });
    }
  }));
  await b.close();
})();
"""


def encolhe(a):
    orig, dest = a
    im = Image.open(orig).convert('RGB')
    im.save(dest, 'WEBP', quality=80, method=5)
    return os.path.basename(dest)[:-5], im.width, im.height


if __name__ == '__main__':
    from montar import poe_figura
    nomes = [n for n in sorted(os.path.basename(f)[:-4] for f in glob.glob(AQUI + '/figuras/*.svg')) if not SO_DO_LIVRO.match(n)]
    prova = sys.argv[1:]  # nomes soltos: só uma prova, em gerado/prova, sem mexer no app
    nomes = prova or nomes
    os.makedirs(AQUI + '/gerado/fig', exist_ok=True)
    with ProcessPoolExecutor(4) as ex:
        list(ex.map(poe_figura, [f'{AQUI}/figuras/{n}.svg' for n in nomes], chunksize=8))
    fontes = []
    for f in glob.glob(AQUI + '/fontes/*.ttf'):
        m = re.match(r'(Nunito|SourceSerif4)_(\d+)\w*?(_Italic)?\.ttf', os.path.basename(f))
        if m:
            fontes.append({'arq': f, 'familia': {'Nunito': 'Nunito', 'SourceSerif4': 'Source Serif 4'}[m[1]], 'peso': m[2], 'estilo': 'italic' if m[3] else 'normal'})
    assert fontes, 'faltam as fontes em livro/fontes/'
    sai = os.path.join(AQUI, 'gerado/prova') if prova else os.path.join(RAIZ, 'assets/ilustracoes')
    os.makedirs(sai, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        json.dump({'nomes': nomes, 'fontes': fontes, 'sai': t, 'de': AQUI + '/gerado/fig', 'marca': MARCA}, open(t + '/a.json', 'w'))
        open(t + '/a.js', 'w').write(JS)
        subprocess.run(['node', t + '/a.js', t + '/a.json'], check=True)
        with ProcessPoolExecutor(4) as ex:
            r = list(ex.map(encolhe, [(f'{t}/{n}.png', f'{sai}/{n}.webp') for n in nomes]))
    if prova:
        sys.exit(f'prova em {sai}')
    with open(os.path.join(RAIZ, 'src/content/ilustracoes.ts'), 'w', encoding='utf-8') as g:
        g.write('// Gerado por livro/para-o-app.py: não edite à mão.\n// Cada figura do livro que o aplicativo mostra, com a proporção largura/altura.\n')
        g.write('export const ILUSTRACOES: Record<string, { fonte: number; razao: number }> = {\n')
        for n, w, h in r:
            g.write(f"  '{n}': {{ fonte: require('../../assets/ilustracoes/{n}.webp'), razao: {w / h:.4f} }},\n")
        g.write('};\n')
    print(len(r), 'figuras')
