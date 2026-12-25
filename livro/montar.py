"""Monta o livro (PDF) a partir dos capítulos e do conteúdo compilado do app.

Uso:
  python3 livro/montar.py                 gera tudo e compila o livro inteiro
  python3 livro/montar.py --so 17 18      compila só esses capítulos (rascunho)
  python3 livro/montar.py --etapa 1       um volume com as partes daquela etapa
  python3 livro/montar.py --png ...       além do PDF, exporta as páginas em PNG
  python3 livro/montar.py --lista         só a lista de conferência do autor, com as páginas do livro

Requer: pip install typst pyyaml pypdf numpy pillow pikepdf. As fontes (Nunito, Source Serif 4), os
ícones e as poses oficiais do Dino ficam fora do Git; ver livro/LEIAME.md.
"""
import base64, glob, io, json, os, re, shutil, sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import typst
import yaml
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
GER = os.path.join(AQUI, 'gerado')
NOME = 'Diagno-Guia-de-Semiologia'
NITIDEZ = float(os.environ.get('NITIDEZ', 1.9))  # pontos da pintura por unidade do desenho; 0 = pintura original, sem reduzir
PAPEL = np.array([255, 251, 247])
QUALIDADE = int(os.environ.get('QUALIDADE', 80))
C = json.load(open(os.path.join(RAIZ, 'assets/generated/content.json'), encoding='utf-8'))
PROPRIOS = ['o-exame-completo', 'da-queixa-ao-exame']  # capítulos 56 e 57, escritos só para o livro


def topicos():
    for s in C['sistemas']:
        for cap in s['capitulos']:
            for t in cap['topicos']:
                yield s, cap, t


# ------------------------------------------------------------ texto do app
def mk(s: str) -> str:
    """Markdown do conteúdo (negrito, itálico, listas) em marcação do Typst."""
    s = re.sub(r'\s+\n', '\n', s.strip())
    s = s.replace('\\', '\\\\')
    s = re.sub(r'([#$@`~<\[\]_])', r'\\\1', s)
    s = re.sub(r'\*\*(.+?)\*\*', '\x01\\1\x02', s, flags=re.S)
    s = re.sub(r'(?<!\w)\*(?!\s)(.+?)(?<!\s)\*(?!\w)', '\x03\\1\x04', s, flags=re.S)
    s = s.replace('*', '\\*').replace('//', '\\/\\/')
    s = s.replace('\x01', '#strong[').replace('\x02', ']').replace('\x03', '#emph[').replace('\x04', ']')
    s = re.sub(r'(?m)^(\s*)([=+/])', r'\1\\\2', s)
    s = re.sub(r'(?m)^(\d+)\. ', r'\1\\. ', s)
    return s


# ----------------------------------------------------------------- figuras
CORES = {}  # preenchido por livro/cores-das-figuras.yaml
arq_cores = os.path.join(AQUI, 'cores-das-figuras.yaml')
if os.path.exists(arq_cores):
    CORES = yaml.safe_load(open(arq_cores, encoding='utf-8')) or {}
PETROLEO, CORAL = '#0F4C5C', '#E4553F'


def colorir(nome: str, v: str) -> str:
    v = v.replace('currentColor', PETROLEO)
    v = re.sub(r'font-family="[^"]*"', 'font-family="Nunito" font-weight="600"', v)
    regras = CORES.get(nome) or {}
    for trecho in regras.get('destaque', []):
        # o elemento (ou grupo) logo depois do comentário vira coral
        def troca(m):
            alvo = m.group(3)
            alvo = re.sub(r'stroke="(?!none)[^"]*"', f'stroke="{CORAL}"', alvo)
            alvo = re.sub(r'fill="(?!none)[^"]*"', f'fill="{CORAL}"', alvo)
            if 'stroke=' not in alvo:
                alvo = re.sub(r'^<(\w+)', rf'<\1 stroke="{CORAL}"', alvo)
            return m.group(1) + m.group(2) + alvo
        v = re.sub(r'(<!--[^>]*' + re.escape(trecho) + r'[^>]*-->)(\s*)(<(\w+)[^>]*>)', troca, v, count=1)
    for de, para in (regras.get('troca') or {}).items():
        v = v.replace(de, para)
    return v


def exportar_figuras():
    """Figura k do tópico vira gerado/fig/<slug-do-topico>-<k>.svg."""
    os.makedirs(os.path.join(GER, 'fig'), exist_ok=True)
    nomes = set()
    for _, _, t in topicos():
        slug, k = t['id'].split('/')[-1], 0
        for b in t['blocos']:
            if b['tipo'] != 'ilustracao':
                continue
            k += 1
            nome = f'{slug}-{k}'
            open(os.path.join(GER, 'fig', nome + '.svg'), 'w', encoding='utf-8').write(colorir(nome, b['svg']))
            nomes.add(nome)
    fs = glob.glob(os.path.join(AQUI, 'figuras/*.svg'))  # as do livro, já coloridas, tomam o lugar das do app
    with ProcessPoolExecutor(4) as ex:
        list(ex.map(poe_figura, fs, chunksize=8))
    nomes |= {os.path.basename(f)[:-4] for f in fs}
    return len(nomes)


def poe_figura(orig):
    """Copia a figura. As pinturas vão com a nitidez do papel (cerca de 250 pontos por polegada), para o PDF abrir bem no celular."""
    dest = os.path.join(GER, 'fig', os.path.basename(orig))
    if NITIDEZ <= 0:
        return shutil.copyfile(orig, dest)
    marca = f'<!-- 2 {NITIDEZ} {QUALIDADE} {os.path.getmtime(orig):.0f} -->'
    if os.path.exists(dest):
        with open(dest, 'rb') as g:
            g.seek(max(0, os.path.getsize(dest) - 80))
            if marca.encode() in g.read():
                return dest

    def troca(m):
        im = Image.open(io.BytesIO(base64.b64decode(m.group(3))))
        w = min(im.width, round(float(m.group(1)) * NITIDEZ))
        im = im.convert('RGB').resize((w, max(1, round(im.height * w / im.width))), Image.LANCZOS)
        a = np.asarray(im).astype(np.int16)  # o papel da pintura vira o papel da página, sem retângulo em volta
        k = np.clip((8 - np.abs(a - PAPEL).max(-1, keepdims=True)) / 5, 0, 1)
        im = Image.fromarray(np.round(a + (PAPEL - a) * k).astype(np.uint8))
        b = io.BytesIO()
        im.save(b, 'JPEG', quality=QUALIDADE, optimize=True, progressive=False)
        return f'width="{m.group(1)}" height="{m.group(2)}" href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"'

    s = open(orig, encoding='utf-8').read()
    s = re.sub(r'xlink:href="data:image/[^"]*"\s*', '', s)
    s = re.sub(r'width="([\d.]+)" height="([\d.]+)" href="data:image/\w+;base64,([^"]+)"', troca, s)
    open(dest, 'w', encoding='utf-8').write(s + marca)
    return dest


def enxugar(pdf):
    """Guarda os objetos do PDF comprimidos: o arquivo encolhe sem perder nada (texto, links e etiquetas de leitura ficam)."""
    try:
        import pikepdf
    except ImportError:
        return
    with pikepdf.open(pdf) as d:
        d.save(pdf + '.tmp', object_stream_mode=pikepdf.ObjectStreamMode.generate, compress_streams=True)
    os.replace(pdf + '.tmp', pdf)


# ---------------------------------------------------------- hora do treino
def exportar_treino():
    por_id = {t['id'].split('/')[-1]: t for _, _, t in topicos()}
    saida, faltas = {}, []
    for id_, t in por_id.items():
        arqs = glob.glob(os.path.join(AQUI, 'treino', f'*-{id_}.yaml'))
        y = yaml.safe_load(open(arqs[0], encoding='utf-8')) if arqs else {}
        porque = y.get('porque') or {}
        questoes = []
        for b in t['blocos']:
            if b['tipo'] != 'quiz':
                continue
            for q in b['perguntas']:
                com = porque.get(q['id']) or {}
                alts = []
                for k, a in enumerate(q['alternativas']):
                    letra = 'ABCDE'[k]
                    pq = str(com.get(letra) or '')
                    if arqs and k != q['corretaIndex'] and not pq:
                        faltas.append(f"{q['id']} {letra}")
                    alts.append({'texto': mk(a), 'porque': mk(pq) if pq else ''})
                questoes.append({'id': q['id'], 'enunciado': mk(q['enunciado']), 'alternativas': alts,
                                 'correta': q['corretaIndex'], 'explicacao': mk(str(com.get('ok') or q['explicacao']))})
        abertas = [{'pergunta': mk(b['pergunta']), 'resposta': mk(b['resposta'])} for b in t['blocos'] if b['tipo'] == 'pense']
        abertas += [{'pergunta': mk(a['p']), 'resposta': mk(a['r'])} for a in (y.get('abertas') or [])]
        saida[id_] = {'pose': y.get('pose', 'pensando'), 'questoes': questoes, 'abertas': abertas}
    for id_ in PROPRIOS:  # capítulos que só existem no livro: as questões estão inteiras no YAML
        arqs = glob.glob(os.path.join(AQUI, 'treino', f'*-{id_}.yaml'))
        if not arqs:
            continue
        y = yaml.safe_load(open(arqs[0], encoding='utf-8'))
        questoes = []
        for q in y['questoes']:
            alts = [{'texto': mk(a), 'porque': mk(pq) if pq else ''} for a, pq in q['alternativas'].values()]
            correta = 'ABCDE'.index(q['correta'])
            faltas += [f"{q['id']} {'ABCDE'[k]}" for k, a in enumerate(alts) if k != correta and not a['porque']]
            questoes.append({'id': q['id'], 'enunciado': mk(q['enunciado']), 'alternativas': alts, 'correta': correta, 'explicacao': mk(q['explicacao'])})
        saida[id_] = {'pose': y['pose'], 'questoes': questoes, 'abertas': [{'pergunta': mk(a['p']), 'resposta': mk(a['r'])} for a in y['abertas']]}
    json.dump(saida, open(os.path.join(GER, 'treino.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    return sum(len(v['questoes']) for v in saida.values()), faltas


def exportar_apoio():
    """Número de cada capítulo e trechos a conferir."""
    slugs = [t['id'].split('/')[-1] for _, _, t in topicos()] + PROPRIOS
    json.dump({s: i for i, s in enumerate(slugs, 1)}, open(os.path.join(GER, 'ordem.json'), 'w', encoding='utf-8'))
    arq = os.path.join(AQUI, 'a-conferir.yaml')
    json.dump(yaml.safe_load(open(arq, encoding='utf-8')) or [], open(os.path.join(GER, 'a-conferir.json'), 'w', encoding='utf-8'), ensure_ascii=False)


def compilar(entrada, saida, png=False, partes=None, lista=False):
    fontes = [os.path.join(AQUI, 'fontes')]
    entradas = {**({'partes': partes} if partes else {}), **({'lista': '1'} if lista else {})}
    typst.compile(entrada, output=saida, root=AQUI, font_paths=fontes, ignore_system_fonts=True, sys_inputs=entradas)
    enxugar(saida)
    if png:
        pasta = os.path.join(GER, os.path.basename(saida)[:-4] + '-png')
        os.makedirs(pasta, exist_ok=True)
        for f in glob.glob(pasta + '/*.png'):
            os.remove(f)
        typst.compile(entrada, output=pasta + '/p{0p}.png', root=AQUI, font_paths=fontes, ignore_system_fonts=True, sys_inputs=entradas, format='png', ppi=float(os.environ.get('PPI', 80)))


if __name__ == '__main__':
    os.makedirs(GER, exist_ok=True)
    nf = exportar_figuras()
    nq, faltas = exportar_treino()
    exportar_apoio()
    try:
        from casos import exportar_casos
        nc = exportar_casos(mk)
    except ImportError:
        nc = 0
    print(f'figuras {nf} | questões {nq} | alternativas sem comentário {len(faltas)} | casos {nc}')
    if faltas:
        print('  ', ', '.join(faltas[:12]))
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    etapas = {'1': '1,2', '2': '3,4,5,6', '3': '7,8,9,10,11,12', '4': '13'}
    png = '--png' in sys.argv
    if '--etapa' in sys.argv:
        # um volume por etapa, com a abertura, o gabarito e os índices dele
        for a in args:
            out = os.path.join(RAIZ, f'{NOME}-etapa-{a}.pdf')
            compilar(os.path.join(AQUI, 'livro.typ'), out, png, etapas[a])
            print('gerado', out)
    elif '--so' in sys.argv:
        partes_de = {}
        i = 0
        for s, _, t in topicos():
            i += 1
            partes_de[i] = s['ordem']
        corpo = '#import "../modelo.typ": *\n#show: livro\n'
        for a in args:
            f = sorted(glob.glob(os.path.join(AQUI, 'capitulos', f'{int(a):02d}-*.typ')))[0]
            corpo += f'#cap-n.update({int(a) - 1})\n#parte-st.update("{partes_de.get(int(a), 13)}")\n#[#metadata((n: {partes_de.get(int(a), 13)}, titulo: ""))<parte>]\n#include "../capitulos/{os.path.basename(f)}"\n'
        corpo += '#pagebreak()\n= Gabarito\n#gabarito()\n'
        tmp = os.path.join(GER, '_rascunho.typ')
        open(tmp, 'w', encoding='utf-8').write(corpo)
        compilar(tmp, os.path.join(GER, 'rascunho.pdf'), png)
        print('gerado', os.path.join(GER, 'rascunho.pdf'))
    elif '--lista' in sys.argv:
        # a lista fica no fim de uma cópia do livro, para citar as páginas certas; depois sai sozinha
        from pypdf import PdfReader, PdfWriter
        tmp, out = os.path.join(GER, '_lista.pdf'), os.path.join(RAIZ, NOME + '-lista-de-conferencia.pdf')
        compilar(os.path.join(AQUI, 'livro.typ'), tmp, lista=True)
        pg = PdfReader(tmp).pages
        ini = max(i for i, x in enumerate(pg) if (x.extract_text() or '').strip().startswith('Lista de conferência'))
        w = PdfWriter()
        for x in pg[ini:]:
            w.add_page(x)
        w.write(out)
        print('gerado', out, len(pg) - ini, 'páginas')
    else:
        out = os.path.join(RAIZ, NOME + '.pdf')
        compilar(os.path.join(AQUI, 'livro.typ'), out, png)
        print('gerado', out)
