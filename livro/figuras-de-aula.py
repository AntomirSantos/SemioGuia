"""Gera as figuras das aulas em passos: o desenho limpo de cada quadro do livro, sem nomes, com a marca SemioGuia.

Uso: python3 livro/figuras-de-aula.py   (precisa do node com o Playwright e das fontes em livro/fontes/)
Os nomes das estruturas saem na legenda da tela, nunca sobre o desenho. Escreve
assets/aulas/*.webp e src/content/figurasDeAula.ts.
"""
import base64, importlib.util, io, json, os, re, subprocess, tempfile
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
spec = importlib.util.spec_from_file_location('para_o_app', AQUI + '/para-o-app.py')
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

# nome da figura na aula: (figura do livro, número do quadro, texto para o leitor de tela)
FIGURAS = {
    'precordio-normal': ('inspecao-e-palpacao-do-precordio-1', 0, 'Tórax de frente, com as costelas e o coração de tamanho normal'),
    'precordio-dilatado': ('inspecao-e-palpacao-do-precordio-1', 1, 'Tórax de frente, com o ventrículo esquerdo dilatado: a ponta do coração fica mais baixa e mais para fora'),
    'ictus-dedo': ('fig-16-1', 0, 'Mão do examinador com um dedo sobre a ponta do coração'),
    'borda-esternal': ('fig-16-3', 0, 'Borda da mão do examinador apoiada na beira esquerda do esterno'),
    'torax-focos': ('ausculta-cardiaca-1', 0, 'Tórax de frente, com as costelas, o esterno e o coração'),
    'posicao-deitado': ('fig-17-2', 0, 'Paciente deitado de costas, e o médico ausculta o tórax'),
    'posicao-de-lado': ('fig-17-2', 1, 'Paciente virado para o lado esquerdo, e o médico ausculta a ponta do coração'),
    'posicao-sentado': ('fig-17-2', 2, 'Paciente sentado e inclinado para a frente, e o médico ausculta a base do coração'),
    'valvas-b1': ('fig-17-3', 0, 'Coração em corte: as valvas mitral e tricúspide fechadas, a aórtica e a pulmonar abertas'),
    'valvas-b2': ('fig-17-3', 1, 'Coração em corte: as valvas aórtica e pulmonar fechadas, a mitral e a tricúspide abertas'),
    'diafragma': ('fig-17-4', 0, 'Dois dedos apertam o diafragma do estetoscópio, e a pele afunda'),
    'campanula': ('fig-17-4', 1, 'Dois dedos só encostam a campânula na pele, sem afundar'),
    'jato-estenose-aortica': ('fig-18-1', 0, 'Coração em corte: o jato passa espremido pela valva aórtica'),
    'jato-insuficiencia-mitral': ('fig-18-1', 1, 'Coração em corte: o jato volta pela valva mitral para o átrio esquerdo'),
    'jato-insuficiencia-aortica': ('fig-18-1', 2, 'Coração em corte: o jato volta da aorta para o ventrículo esquerdo'),
    'jato-estenose-mitral': ('fig-18-1', 3, 'Coração em corte: o jato passa espremido pela valva mitral'),
    'irradia-estenose-aortica': ('fig-18-2', 0, 'Tórax de frente: a mancha vermelha sobe da base do coração para os dois lados do pescoço'),
    'irradia-insuficiencia-aortica': ('fig-18-2', 1, 'Tórax de frente: a mancha vermelha desce pela beira esquerda do esterno até a ponta'),
    'irradia-insuficiencia-mitral': ('fig-18-2', 2, 'Tórax de frente: a mancha vermelha vai da ponta do coração para a axila esquerda'),
    'manobra-agachar': ('fig-18-3', 0, 'Paciente agachado, com o estetoscópio no tórax'),
    'manobra-levantar': ('fig-18-3', 1, 'Paciente de pé, com o estetoscópio no tórax'),
    'manobra-apertar': ('fig-18-3', 2, 'Paciente sentado, apertando as duas mãos, com o estetoscópio no tórax'),
    'pescoco-perfil': ('pulso-venoso-jugular-e-turgencia-1', 0, 'Paciente deitado, de perfil, com a veia jugular direita subindo do átrio direito pelo pescoço'),
    'abdominojugular': ('fig-19-2', 0, 'O médico comprime o abdome do paciente e olha para o pescoço'),
    'pescoco-frente': ('fig-19-3', 0, 'Pescoço de frente, com a veia jugular interna direita, a carótida e o átrio direito'),
    'cacifo-aperta': ('fig-19-4', 1, 'De perto: o polegar aperta a pele da perna'),
    'cacifo-solta': ('fig-19-4', 3, 'De perto: o buraco que ficou na pele depois de tirar o dedo'),
    # Aparelho respiratório
    'torax-frente': ('inspecao-do-torax-1', 0, 'Tórax de frente, com as costelas, os pulmões e o coração'),
    'torax-costas': ('inspecao-do-torax-1', 1, 'Tórax de costas, com as costelas, as escápulas e os pulmões'),
    'forma-normal': ('fig-20-2', 0, 'Tórax de forma normal, mais largo do que fundo'),
    'forma-tonel': ('fig-20-2', 1, 'Tórax em tonel, quase tão fundo quanto largo, com as costelas na horizontal'),
    'forma-escavada': ('fig-20-2', 2, 'Tórax com a parte de baixo do esterno afundada'),
    'forma-pombo': ('fig-20-2', 3, 'Tórax com o esterno projetado para a frente'),
    'forma-escoliose': ('fig-20-2', 4, 'Tórax de costas, com a coluna curvada para o lado'),
    'esforco-sentado': ('fig-20-3', 0, 'Homem sentado, inclinado para a frente, com as mãos apoiadas nos joelhos e a pele afundando no pescoço e entre as costelas'),
    'tiragem': ('fig-20-3', 1, 'De perto: a pele afunda na fúrcula, acima das clavículas e entre as costelas'),
    'dedo-normal': ('fig-20-4', 0, 'Dedo de perfil, com um degrau entre a pele e a unha'),
    'dedo-baqueta': ('fig-20-4', 1, 'Dedo de perfil com a ponta engrossada, sem degrau entre a pele e a unha'),
    'unhas-janela': ('fig-20-4', 2, 'Duas unhas encostadas, com um losango de luz entre elas'),
    'unhas-sem-janela': ('fig-20-4', 3, 'Duas unhas encostadas de dedos engrossados, sem losango de luz'),
    'diafragma-cupula': ('fig-20-5', 0, 'Mãos nos rebordos costais, com o diafragma em forma de cúpula'),
    'diafragma-achatado': ('fig-20-5', 1, 'Mãos nos rebordos costais, com o diafragma achatado'),
    'abdome-sobe': ('fig-20-6', 0, 'Paciente deitado de costas, com o abdome subindo na inspiração'),
    'abdome-afunda': ('fig-20-6', 1, 'Paciente deitado de costas, com o abdome afundando na inspiração'),
    'costas': ('palpacao-do-torax-1', 0, 'Costas do paciente, com as escápulas e as costelas por transparência'),
    'maos-juntas': ('fig-21-1', 0, 'Mãos do examinador abraçando a base do tórax por trás, com os polegares juntos na linha da coluna'),
    'maos-abertas': ('fig-21-1', 1, 'As mesmas mãos na inspiração: os dois polegares se afastaram da coluna por igual'),
    'maos-desiguais': ('fig-21-1', (1, 0, 0.4925), 'As mesmas mãos na inspiração: o polegar esquerdo se afastou da coluna e o direito ficou parado'),
    'voz-caminho': ('fig-21-2', 0, 'A laringe, os brônquios e o pulmão por transparência, e a mão do examinador nas costas do paciente'),
    'pleura-normal': ('fig-21-3', 0, 'Corte do tórax: o pulmão cheio de ar encosta na parede'),
    'pleura-pneumonia': ('fig-21-3', 1, 'Corte do tórax: a base do pulmão está sólida, com os brônquios abertos'),
    'pleura-derrame': ('fig-21-3', 2, 'Corte do tórax: líquido entre o pulmão e a parede, na base'),
    'pleura-pneumotorax': ('fig-21-3', 3, 'Corte do tórax: ar entre a parede e o pulmão, que murchou'),
    'dedo-percute': ('fig-22-1', 0, 'Um dedo encostado na pele e a ponta de um dedo da outra mão batendo sobre ele'),
    'torax-visceras': ('percussao-do-torax-1', 0, 'Tórax de frente, com os pulmões, o coração, o fígado e o estômago'),
    'ausculta-costas': ('fig-23-1', 0, 'O receptor do estetoscópio nas costas do paciente, logo abaixo da ponta da escápula'),
    'alveolos-colados': ('fig-23-2', 0, 'Alvéolos com um pouco de líquido e vias pequenas fechadas'),
    'bronquio-catarro': ('fig-23-2', 1, 'Brônquio com catarro e bolhas de ar'),
    'bronquio-estreito': ('fig-23-2', 2, 'Brônquio cortado ao meio, com a passagem muito estreita'),
    'pleura-aspera': ('fig-23-2', 3, 'As duas folhas da pleura, ásperas, uma contra a outra'),
    'laringe-estreita': ('fig-23-3', 0, 'Homem de perfil, com a via aérea por transparência e um aperto na laringe'),
    'bronquios-estreitos': ('fig-23-3', 2, 'Homem de perfil, com a via aérea por transparência e os brônquios apertados'),
}
JS = r"""
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const { itens, sai, marca, fonte } = JSON.parse(fs.readFileSync(process.argv[2]));
  const b = await chromium.launch();
  await Promise.all([0, 1, 2, 3].map(async k => {
    const p = await b.newPage({ viewport: { width: 1200, height: 1000 } });
    for (let i = k; i < itens.length; i += 4) {
      const [n, w, h, dado] = itens[i];
      await p.setContent(`<style>@font-face{font-family:Nunito;font-weight:800;src:url(data:font/ttf;base64,${fonte})}*{margin:0}#f{position:relative;width:${w}px;height:${h}px}img{display:block;width:100%}</style><div id="f"><img src="${dado}">${marca}</div>`);
      await p.evaluate(() => document.fonts.load('800 30px Nunito').then(() => document.images[0].decode()));
      await p.locator('#f').screenshot({ path: `${sai}/${n}.png` });
    }
  }));
  await b.close();
})();
"""


def quadro(figura, i, largura=860):
    s = open(f'{AQUI}/figuras/{figura}.svg', encoding='utf-8').read()
    abrir = lambda k: Image.open(io.BytesIO(base64.b64decode(re.findall(r'xlink:href="data:image/\w+;base64,([^"]+)"', s)[k]))).convert('RGB')
    if isinstance(i, tuple):
        # (esquerda, direita, x): metade de cada quadro, emendadas em x (fração da largura).
        esq, dir_, x = i
        im, outra = abrir(esq), abrir(dir_)
        im.paste(outra.crop((round(x * im.width), 0, im.width, im.height)), (round(x * im.width), 0))
    else:
        im = abrir(i)
    if im.width > largura:
        im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
    m = io.BytesIO()
    im.save(m, 'PNG')
    return im.width, im.height, 'data:image/png;base64,' + base64.b64encode(m.getvalue()).decode()


if __name__ == '__main__':
    sai = os.path.join(RAIZ, 'assets/aulas')
    os.makedirs(sai, exist_ok=True)
    nunito = next(f for f in os.listdir(AQUI + '/fontes') if re.match(r'Nunito_800\w*\.ttf', f) and 'Italic' not in f)
    with tempfile.TemporaryDirectory() as t:
        itens = [[n, *quadro(f, i)] for n, (f, i, _) in FIGURAS.items()]
        json.dump({'itens': itens, 'sai': t, 'marca': app.MARCA, 'fonte': base64.b64encode(open(f'{AQUI}/fontes/{nunito}', 'rb').read()).decode()}, open(t + '/a.json', 'w'))
        open(t + '/a.js', 'w').write(JS)
        subprocess.run(['node', t + '/a.js', t + '/a.json'], check=True)
        with open(os.path.join(RAIZ, 'src/content/figurasDeAula.ts'), 'w', encoding='utf-8') as g:
            g.write('// Gerado por livro/figuras-de-aula.py: não edite à mão.\n// Quadros do livro sem nomes, para as aulas em passos, com a proporção largura/altura.\n')
            g.write('export const FIGURAS_DE_AULA: Record<string, { fonte: number; razao: number; descricao: string }> = {\n')
            for n, w, h, _ in itens:
                Image.open(f'{t}/{n}.png').convert('RGB').save(f'{sai}/{n}.webp', 'WEBP', quality=80, method=5)
                g.write(f"  '{n}': {{ fonte: require('../../assets/aulas/{n}.webp'), razao: {w / h:.4f}, descricao: '{FIGURAS[n][2]}' }},\n")
            g.write('};\n')
    print(len(FIGURAS), 'figuras')
