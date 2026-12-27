import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import { compilarConteudo } from './build-content';

const ok = path.join(__dirname, '__fixtures__', 'content-ok');
const ruim = path.join(__dirname, '__fixtures__', 'content-ruim');
const dup = path.join(__dirname, '__fixtures__', 'content-dup');
const sort = path.join(__dirname, '__fixtures__', 'content-sort');
const casosOk = path.join(__dirname, '__fixtures__', 'content-casos-ok');
const casosInvalido = path.join(__dirname, '__fixtures__', 'content-casos-invalido');
const casosTopicoInexistente = path.join(__dirname, '__fixtures__', 'content-casos-topico-inexistente');
const casosIdDuplicado = path.join(__dirname, '__fixtures__', 'content-casos-id-duplicado');

test('compila diretório válido', () => {
  const c = compilarConteudo(ok);
  expect(c.sistemas).toHaveLength(1);
  const t = c.sistemas[0].capitulos[0].topicos[0];
  expect(t.id).toBe('exame-fisico-geral/sinais-vitais/pressao-arterial');
});

test('agrega erros de diretório inválido', () => {
  expect(() => compilarConteudo(ruim)).toThrow(/corretaIndex/);
  expect(() => compilarConteudo(ruim)).toThrow(/capítulo não declarado/);
});

test('rejeita id de pergunta de quiz duplicado entre tópicos', () => {
  expect(() => compilarConteudo(dup)).toThrow(/p-duplicado/);
});

test('ordena capítulos e sistemas por ordem', () => {
  const c = compilarConteudo(sort);
  const capitulos = c.sistemas[0].capitulos;
  expect(capitulos.map((cap) => cap.id)).toEqual(['capitulo-a', 'capitulo-b']);
});

test('diretório sem content/casos compila com casos vazio', () => {
  const c = compilarConteudo(ok);
  expect(c.casos).toEqual([]);
});

test('inclui caso válido no JSON final', () => {
  const c = compilarConteudo(casosOk);
  expect(c.casos).toHaveLength(1);
  expect(c.casos[0].id).toBe('caso-hipertensao');
});

test('caso com grafo inválido derruba o build com a mensagem', () => {
  expect(() => compilarConteudo(casosInvalido)).toThrow(/caso-quebrado\.md/);
  expect(() => compilarConteudo(casosInvalido)).toThrow(/nó inexistente "nao-existe"/);
});

test('topicosDeApoio referenciando tópico inexistente derruba o build', () => {
  expect(() => compilarConteudo(casosTopicoInexistente)).toThrow(/tópico inexistente/);
});

test('id de caso duplicado derruba o build', () => {
  expect(() => compilarConteudo(casosIdDuplicado)).toThrow(/id de caso duplicado "caso-dup"/);
});

// Aulas em passos: montadas numa pasta temporária, porque o build confere
// também se os arquivos das figuras existem.
describe('aulas', () => {
  const TOPICO = `---
titulo: Pressão arterial
ordem: 1
tags: [vitais]
referencias: ["Referência de teste"]
revisao: pendente
---

::: conceito
texto: Um conceito.
:::

::: sinal
nome: Um sinal
descricao: D.
significado: S.
causas: [Uma causa]
:::

::: perola
texto: Uma pérola.
:::
`;
  const AULA = `---
topico: exame-fisico-geral/sinais-vitais/pressao-arterial
revisao: pendente
minutos: 5
caso: { titulo: Caso, texto: Um caso., figura: figura }
---

::: mostra
titulo: Um
texto: T.
:::

::: mostra
titulo: Dois
texto: T.
:::

::: mostra
titulo: Três
texto: T.
:::

::: fim
titulo: Fim
desfecho: D.
linhas: [Um., Dois., Três.]
:::

::: resumo
linhas: [Um., Dois., Três.]
imagem: prancha
:::

::: gaveta
titulo: A
resumo: R.
blocos: ["conceito:1"]
:::

::: gaveta
titulo: B
resumo: R.
blocos: ["sinal:Um sinal"]
:::

::: gaveta
titulo: C
resumo: R.
blocos: ["perola:1"]
:::
`;
  let raiz: string;

  beforeEach(() => {
    raiz = fs.mkdtempSync(path.join(os.tmpdir(), 'semioguia-aulas-'));
    for (const d of ['content/aulas', 'content/exame-fisico-geral/sinais-vitais', 'assets/aulas', 'assets/ilustracoes']) {
      fs.mkdirSync(path.join(raiz, d), { recursive: true });
    }
    fs.copyFileSync(path.join(ok, 'sistemas.yaml'), path.join(raiz, 'content', 'sistemas.yaml'));
    fs.writeFileSync(path.join(raiz, 'content/exame-fisico-geral/sinais-vitais/pressao-arterial.md'), TOPICO);
    fs.writeFileSync(path.join(raiz, 'assets/aulas/figura.webp'), '');
    fs.writeFileSync(path.join(raiz, 'assets/ilustracoes/prancha.webp'), '');
  });

  afterEach(() => fs.rmSync(raiz, { recursive: true, force: true }));

  function compilar(aula: string) {
    fs.writeFileSync(path.join(raiz, 'content/aulas/pa.md'), aula);
    return () => compilarConteudo(path.join(raiz, 'content'));
  }

  test('inclui a aula válida no JSON final; sem a pasta, a lista é vazia', () => {
    const c = compilar(AULA)();
    expect(c.aulas).toHaveLength(1);
    expect(c.aulas[0].passos).toHaveLength(4);
    expect(compilarConteudo(ok).aulas).toEqual([]);
  });

  test('bloco do tópico fora das gavetas derruba o build: o texto revisado não some da ficha', () => {
    expect(compilar(AULA.replace('blocos: ["perola:1"]', 'blocos: ["conceito:1"]'))).toThrow(/"perola:1" não está em nenhuma gaveta/);
  });

  test('figura, ilustração e tópico inexistentes derrubam o build', () => {
    expect(compilar(AULA.replace('figura: figura', 'figura: outra'))).toThrow(/figura de aula inexistente "outra"/);
    expect(compilar(AULA.replace('imagem: prancha', 'imagem: outra'))).toThrow(/ilustração inexistente "outra"/);
    expect(compilar(AULA.replace('sinais-vitais/pressao-arterial', 'sinais-vitais/nada'))).toThrow(/tópico inexistente/);
  });
});
