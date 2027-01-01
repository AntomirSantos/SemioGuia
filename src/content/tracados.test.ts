import conteudo from '../../assets/generated/content.json';
import { aulaSchema } from './aulaSchema';
import { batidasEntre } from '../aulas/Ritmo';
import { enchimento, NOMES_DOS_RITMOS, NOMES_DOS_TRACADOS, pontosDaNota, pontosDoPulso, TRACADO_DO_SOM, TRACADOS } from './tracados';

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

test('fibrilação: 96 batidas por minuto no peito e 78 no punho, sem dois intervalos iguais seguidos', () => {
  const { ondas, segundos } = TRACADOS['pulso-fibrilacao'];
  const porMinuto = 60 / segundos;
  expect(TRACADOS['peito-fibrilacao'].ondas.length * porMinuto).toBe(96);
  expect(ondas.length * porMinuto).toBe(96);
  expect(ondas.filter(([, forca]) => forca > 0).length * porMinuto).toBe(78);
  const intervalos = ondas.slice(1).map(([t], i) => t - ondas[i][0]);
  intervalos.slice(1).forEach((x, i) => expect(Math.abs(x - intervalos[i])).toBeGreaterThan(0.004));
});

test('alternante tem o compasso firme; no bigeminado, a onda fraca chega cedo', () => {
  const intervalos = (nome: 'pulso-alternante' | 'pulso-bigeminado') => TRACADOS[nome].ondas.slice(1).map(([t], i) => Number((t - TRACADOS[nome].ondas[i][0]).toFixed(4)));
  expect(new Set(intervalos('pulso-alternante')).size).toBe(1);
  const [curto, pausa] = intervalos('pulso-bigeminado');
  expect(curto).toBeLessThan(pausa / 2);
});

test('a respiração para contar tem 14 incursões em 30 segundos', () => {
  const r = TRACADOS['respiracao-rapida'];
  expect([r.segundos, r.incursoes.length]).toEqual([30, 14]);
  const [de, ate, altura] = r.incursoes[3];
  expect(enchimento(r, (de + ate) / 2)).toBeCloseTo(altura);
  expect(enchimento(r, (ate + r.incursoes[4][0]) / 2)).toBe(0);
});

test('as curvas da febre obedecem à própria definição', () => {
  const dias = (nome: 'febre-continua' | 'febre-remitente' | 'febre-intermitente') => {
    const g: readonly number[] = TRACADOS[nome].graus;
    return [1, 2, 3].map((d) => g.slice(d * 4, d * 4 + 5)); // o primeiro dia da contínua ainda sobe
  };
  const variacao = (g: readonly number[]) => Math.max(...g) - Math.min(...g);
  for (const d of dias('febre-continua')) expect(variacao(d)).toBeLessThanOrEqual(1);
  for (const d of dias('febre-remitente')) {
    expect(variacao(d)).toBeGreaterThan(1);
    expect(Math.min(...d)).toBeGreaterThan(37);
  }
  for (const d of dias('febre-intermitente')) expect(Math.min(...d)).toBeLessThan(37);
});

test('todo ritmo desenha uma linha dentro da altura, e a onda fraca é mais baixa que a forte', () => {
  for (const nome of NOMES_DOS_RITMOS) {
    const t = TRACADOS[nome];
    if (t.tipo !== 'pulso') continue;
    const ys = pontosDoPulso(t).map(([, y]) => y);
    expect(Math.min(...ys)).toBeGreaterThanOrEqual(0);
    expect(Math.max(...ys)).toBeLessThanOrEqual(1.2);
  }
  const pico = (nome: 'pulso-filiforme' | 'pulso-celere') => Math.max(...pontosDoPulso(TRACADOS[nome]).map(([, y]) => y));
  expect(pico('pulso-filiforme')).toBeLessThan(pico('pulso-celere') / 2);
});

test('o dedo sente cada batida uma vez, também na volta do fim para o começo', () => {
  const p = TRACADOS['pulso-bigeminado'];
  for (const quadro of [1 / 30, 1 / 60, 0.0417]) {
    const sentidas: number[] = [];
    // Duas voltas quase inteiras, de um quadro da tela por vez.
    let antes = -1e-6;
    for (let k = 1; k * quadro < 2 * p.segundos - 0.1; k++) {
      sentidas.push(...batidasEntre(p, antes, k * quadro));
      antes = k * quadro;
    }
    expect(sentidas).toEqual([...p.ondas, ...p.ondas].map(([, forca]) => forca));
  }
});

test('os ruídos da barriga: o normal vem espaçado, o da obstrução vem cheio e termina em pingos, o ausente é reto', () => {
  const normal = TRACADOS['ruidos-normais'];
  const metalico = TRACADOS['ruidos-metalicos'];
  for (const r of [normal, metalico]) {
    expect(r.surtos.length).toBeGreaterThan(0);
    for (const [inicio, duracao] of r.surtos) expect(inicio + duracao).toBeLessThanOrEqual(r.segundos);
  }
  const ocupado = (r: { segundos: number; surtos: readonly (readonly number[])[] }) => r.surtos.reduce((a, [, d]) => a + d, 0) / r.segundos;
  expect(ocupado(metalico)).toBeGreaterThan(ocupado(normal));
  expect('pingos' in metalico).toBe(true);
  expect(TRACADOS['ruidos-ausentes'].surtos).toEqual([]);
  expect(TRACADO_DO_SOM['ruidos-normais']).toBe('ruidos-normais');
  expect(TRACADO_DO_SOM['ruidos-metalicos']).toBe('ruidos-metalicos');
});
