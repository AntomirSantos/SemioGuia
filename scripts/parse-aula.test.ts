import { parseAula } from './parse-aula';

const doc = `---
topico: a/b/c
revisao: pendente
minutos: 5
caso:
  titulo: Caso
  texto: Um caso.
  figura: figura
---

::: mostra
titulo: Veja
texto: Texto.
:::

::: fim
titulo: Acabou
desfecho: Desfecho.
linhas: [Um., Dois., Três.]
:::

::: resumo
linhas: [Um., Dois., Três.]
imagem: prancha
:::

::: gaveta
titulo: Primeira
resumo: Resumo.
blocos: ["conceito:1"]
:::
`;

test('separa os passos da ficha, na ordem do arquivo', () => {
  const aula = parseAula(doc, 'aulas/x.md') as any;
  expect(aula.topicoId).toBe('a/b/c');
  expect(aula.topico).toBeUndefined();
  expect(aula.passos.map((p: any) => p.tipo)).toEqual(['mostra', 'fim']);
  expect(aula.ficha).toEqual({
    linhas: ['Um.', 'Dois.', 'Três.'],
    imagem: 'prancha',
    gavetas: [{ titulo: 'Primeira', resumo: 'Resumo.', blocos: ['conceito:1'] }],
  });
});

test('sem o bloco resumo não há ficha: erro com o caminho', () => {
  expect(() => parseAula(doc.replace(/::: resumo[\s\S]*?:::\n/, ''), 'aulas/x.md')).toThrow(/aulas\/x\.md.*resumo/);
});

test('texto com vírgula sem aspas dentro de chaves é erro, e não some da tela', () => {
  const ruim = doc.replace('texto: Texto.\n', 'texto: Texto.\nmarcas:\n  - { forma: ponto, x: 0.5, y: 0.5, rotulo: Diferente, e normal }\n');
  expect(() => parseAula(ruim, 'aulas/x.md')).toThrow(/bloco 1 \(mostra\).*"e normal" ficou vazio/);
});

test('a dobra de linha do arquivo vira espaço; a linha em branco separa parágrafos', () => {
  const aula = parseAula(doc.replace('texto: Texto.\n', 'texto: |\n  Uma frase que\n  dobrou.\n\n  Outra.\n'), 'aulas/x.md') as any;
  expect(aula.passos[0].texto).toBe('Uma frase que dobrou.\n\nOutra.');
});
