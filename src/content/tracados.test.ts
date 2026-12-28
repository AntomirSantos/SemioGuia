import conteudo from '../../assets/generated/content.json';
import { aulaSchema } from './aulaSchema';
import { NOMES_DOS_TRACADOS, pontosDaNota, TRACADO_DO_SOM, TRACADOS } from './tracados';

const aulas = (conteudo as unknown as { aulas: unknown[] }).aulas.map((a) => aulaSchema.parse(a));

test('toda curva tem descrição para o leitor de tela', () => {
  for (const nome of NOMES_DOS_TRACADOS) expect(TRACADOS[nome].descricao.length).toBeGreaterThan(15);
});

test('as notas da percussão se ordenam pelo ar: a maciça é a mais baixa e a mais curta', () => {
  const altura = (nome: 'nota-macica' | 'nota-submacica' | 'nota-clara' | 'nota-hipersonora') => {
    const t = TRACADOS[nome];
    if (t.tipo !== 'nota') throw new Error(nome);
    return Math.max(...pontosDaNota(t).map(([, y]) => Math.abs(y)));
  };
  expect(altura('nota-macica')).toBeLessThan(altura('nota-submacica'));
  expect(altura('nota-submacica')).toBeLessThan(altura('nota-clara'));
  expect(altura('nota-clara')).toBeLessThan(altura('nota-hipersonora'));
});

test('todo som usado no exame com o dedo tem desenho: quem está sem som também responde', () => {
  for (const a of aulas) {
    for (const p of a.passos) {
      if (p.tipo !== 'examina') continue;
      for (const x of p.pontos) if (x.som) expect(TRACADO_DO_SOM).toHaveProperty([x.som]);
    }
  }
});
