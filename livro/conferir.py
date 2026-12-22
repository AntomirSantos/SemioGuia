"""Confere os capítulos do livro contra o conteúdo revisado do app.

Uso: python3 livro/conferir.py            todos os capítulos escritos
     python3 livro/conferir.py 17 18      só esses

Erros (saem com código 1): sinal do tópico que não virou cartão, bloco
obrigatório ausente, travessão, obra citada no corpo, RV sem tradução.
Avisos: número que não está no tópico de origem, frase ou parágrafo longo.
"""
import glob, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(AQUI, '../assets/generated/content.json'), encoding='utf-8'))
TOP, ORDEM = {}, []
for s in C['sistemas']:
    for cap in s['capitulos']:
        for t in cap['topicos']:
            TOP[t['id'].split('/')[-1]] = t
            ORDEM.append(t['id'].split('/')[-1])

NUM = re.compile(r'\d+(?:[.,]\d+)?')
MARC = ['probabilidade', 'sobe', 'cai', 'eleva', 'reduz', 'aumenta', 'diminui', 'afasta', 'confirma', 'exclui', 'argumenta contra', 'pesa', 'peso',
        'praticamente', 'quase não muda', 'pouco valor', 'discrimina', 'decide', 'aponta', 'sugere', 'prediz', 'sensibilidade', 'especificidade', 'diagnóstic', 'suspeita', 'modest', 'informa']


def texto_origem(t):
    return json.dumps(t['blocos'], ensure_ascii=False)


def limpar(s):
    s = re.sub(r'(?m)^\s*//.*$', '', s)
    s = re.sub(r'#import[^\n]*', '', s)
    s = re.sub(r'#figura\("[^"]*"(?:,\s*\w+:\s*[\d.]+\w*%?)*\)', '#figura()', s)
    s = re.sub(r'#(ver|ouca|treino|include)\("[^"]*"\)?', '', s)
    s = re.sub(r'\bid:\s*"[^"]*"', '', s)
    s = re.sub(r'\((?:\s*[\d.]+fr\s*,?|\s*auto\s*,?|\s*[\d.]+(?:cm|pt)\s*,?)+\)', '', s)
    s = re.sub(r'#idx\([^)]*\)', '', s)
    s = re.sub(r'#v\([^)]*\)|#h\([^)]*\)', '', s)
    return s


def frases(s):
    s = re.sub(r'#\w+(\([^()]*\))?', ' ', s)
    for par in re.split(r'\n\s*\n', s):
        p = re.sub(r'\s+', ' ', par).strip()
        if not p or p.startswith(('=', '-', '+', '[', ']', '#')):
            continue
        fr = [x for x in re.split(r'(?<=[.!?])\s+', p) if x]
        yield p, fr


def main():
    alvo = [int(a) for a in sys.argv[1:]] or None
    erros = 0
    sinais_ok = 0
    for f in sorted(glob.glob(os.path.join(AQUI, 'capitulos', '*.typ'))):
        n = int(os.path.basename(f)[:2])
        if n > 55 or (alvo and n not in alvo):
            continue
        slug = os.path.basename(f)[3:-4]
        t = TOP[slug]
        bruto = open(f, encoding='utf-8').read()
        s = limpar(bruto)
        probs, avisos = [], []
        if ORDEM[n - 1] != slug:
            probs.append(f'ordem: capítulo {n} deveria ser {ORDEM[n-1]}')
        sinais = [b['nome'] for b in t['blocos'] if b['tipo'] == 'sinal']
        for nome in sinais:
            if f'#sinal("{nome}"' in bruto or f'#sinal("{nome}",' in bruto.replace('\\"', '"'):
                sinais_ok += 1
            else:
                probs.append(f'sinal ausente: {nome}')
        for x in re.findall(r'#sinal\("((?:[^"\\]|\\.)*)"', bruto):
            if x.replace('\\"', '"') not in sinais:
                probs.append(f'sinal com nome que não existe no app: {x}')
        for b in ('#capitulo(', '#dino(', '#procurar', '#pegadinha', '#passos(', '#dica[', '#must[', '#gravar', '#caso(', '#treino('):
            if b not in bruto:
                probs.append(f'falta o bloco {b}')
        k = sum(b['tipo'] == 'ilustracao' for b in t['blocos'])
        for i in range(1, k + 1):
            if f'"{slug}-{i}"' not in bruto:
                probs.append(f'figura não usada: {slug}-{i}')
        if any(b['tipo'] == 'som' for b in t['blocos']) and '#ouca(' not in bruto:
            probs.append('tópico com áudio e sem o quadro Ouça')
        if re.search('[\u2013\u2014]', bruto):
            probs.append('travessão ou meia-risca')
        if re.search(r'McGee|Bates|Porto,|Celeno|Dalgalarrondo|Harrison', bruto):
            probs.append('obra citada no corpo')
        for par in re.split(r'\n\s*\n', s):
            if re.search(r'(raz(ão|ões) de verossimilhança|\bRV\b)[^.\n]{0,40}?\d', par) and '#tabela' not in par and not any(m in par.lower() for m in MARC):
                probs.append('RV sem tradução: ' + par.strip()[:80])
        orig = texto_origem(t)
        nums_o = set(NUM.findall(orig)) | {x.replace('.', '') for x in NUM.findall(orig)}
        soltos = []
        for m in NUM.finditer(s):
            x = m.group(0)
            if x in nums_o or x.rstrip('0').rstrip(',.') in nums_o:
                continue
            soltos.append((x, re.sub(r'\s+', ' ', s[max(0, m.start() - 38):m.end() + 26])))
        for x, ctx in soltos:
            onde = [z for z, tt in TOP.items() if re.search(r'(?<![\d,.])' + re.escape(x) + r'(?![\d])', texto_origem(tt))] if len(x) > 1 else []
            avisos.append(f'número {x}: ...{ctx}...' + (f'  [em {", ".join(onde[:3])}]' if onde else ''))
        longas = 0
        for p, fr in frases(s):
            if len(fr) > 5:
                avisos.append(f'parágrafo com {len(fr)} frases: {p[:70]}')
            for x in fr:
                if len(x.split()) > 26:
                    longas += 1
                    avisos.append(f'frase com {len(x.split())} palavras: {x[:90]}')
        palavras = len(re.sub(r'[#\[\]()*"=+-]', ' ', s).split())
        print(f'{n:02d} {slug}: {palavras} palavras, {len(sinais)} sinais, {len(probs)} erros, {len(avisos)} avisos')
        for x in probs:
            print('   ERRO', x)
        for x in avisos:
            print('   aviso', x)
        erros += len(probs)
    if not alvo:
        total = sum(b['tipo'] == 'sinal' for t in TOP.values() for b in t['blocos'])
        print(f'sinais: {sinais_ok} de {total}')
    sys.exit(1 if erros else 0)


if __name__ == '__main__':
    main()
