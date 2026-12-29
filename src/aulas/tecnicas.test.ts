import conteudo from '../../assets/generated/content.json';
import { aulaSchema } from '../content/aulaSchema';
import { ordemDaTela } from './Ordena';
import { avaliarMedida, temSom } from './Pressao';

const passos = (conteudo as unknown as { aulas: unknown[] }).aulas.flatMap((a) => aulaSchema.parse(a).passos);

test('a ordem da tela embaralha tudo, é sempre a mesma e nunca começa pelo primeiro', () => {
  const listas = passos.flatMap((p) => (p.tipo === 'ordena' ? [p.itens] : []));
  expect(listas.length).toBeGreaterThan(1);
  for (const itens of listas) {
    const ordem = ordemDaTela(itens);
    expect([...ordem].sort()).toEqual(itens.map((_, i) => i));
    expect(ordem[0]).not.toBe(0);
    expect(ordemDaTela(itens)).toEqual(ordem);
  }
});

const COM_HIATO = { sistolica: 172, diastolica: 94, hiato: { de: 148, ate: 118 } };

test('o som existe entre a máxima e a mínima, menos no hiato', () => {
  expect([180, 172, 150, 130, 118, 94, 90].map((p) => temSom(p, COM_HIATO))).toEqual([false, true, true, false, true, true, false]);
});

test('cada medida ruim tem o seu motivo', () => {
  expect(avaliarMedida(COM_HIATO, 200, 170, 96)).toBe('certa');
  // Insuflou só até o trecho mudo: a máxima achada é a volta do som.
  expect(avaliarMedida(COM_HIATO, 140, 118, 94)).toBe('curta');
  expect(avaliarMedida(COM_HIATO, 200, 172, 146)).toBe('hiato');
  expect(avaliarMedida(COM_HIATO, 200, 172, 110)).toBe('minima');
  expect(avaliarMedida(COM_HIATO, 200, 150, 94)).toBe('maxima');
});

test('a medida mandada pela técnica errada nunca dá certo: insuflar até ali perde a máxima', () => {
  for (const p of passos) if (p.tipo === 'pressao' && p.para !== undefined) expect(p.para).toBeLessThan(p.sistolica);
});
