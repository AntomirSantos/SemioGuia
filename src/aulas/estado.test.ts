import { aulaSchema } from '../content/aulaSchema';
import conteudo from '../../assets/generated/content.json';
import { ESTADO_INICIAL, chaveDaAula, escreverEstado, lerEstado } from './estado';

const aulas = (conteudo as unknown as { aulas: unknown[] }).aulas.map((a) => aulaSchema.parse(a));
const aula = aulas[0];

test('ida e volta preserva passo, travas e data', () => {
  const e = { passo: 3, erros: [1, 2], concluidaEm: null };
  expect(lerEstado(escreverEstado(e), aula)).toEqual(e);
  const feita = { passo: 0, erros: [], concluidaEm: '2026-12-27T10:00:00.000Z' };
  expect(lerEstado(escreverEstado(feita), aula)).toEqual(feita);
});

test('valor ausente, corrompido ou de uma aula que encolheu volta ao começo', () => {
  expect(lerEstado(null, aula)).toEqual(ESTADO_INICIAL);
  expect(lerEstado('abc', aula)).toEqual(ESTADO_INICIAL);
  expect(lerEstado('-1||', aula)).toEqual(ESTADO_INICIAL);
  expect(lerEstado(`${aula.passos.length}||`, aula)).toEqual(ESTADO_INICIAL);
  expect(lerEstado('2|1,99,x|', aula)).toEqual({ passo: 2, erros: [1], concluidaEm: null });
});

// Regras do Firestore: chave é nome de documento (sem barra) e valor até 100 caracteres.
test.each(aulas.map((a) => [a.topicoId, a] as const))('a preferência de %s cabe nas regras da nuvem no pior caso', (topicoId, a) => {
  expect(chaveDaAula(topicoId)).not.toContain('/');
  expect(chaveDaAula(topicoId).length).toBeLessThanOrEqual(100);
  const pior = escreverEstado({ passo: a.passos.length - 1, erros: a.passos.map((_, i) => i), concluidaEm: '2026-12-27T10:00:00.000Z' });
  expect(pior.length).toBeLessThanOrEqual(100);
});
