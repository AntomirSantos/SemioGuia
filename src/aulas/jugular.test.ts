import { ANGULO_ESTERNAL, TRAJETO_DA_JUGULAR, alturaDoNivel, nivelEm, trechoCheio } from './jugular';

test('zero centímetro fica na altura do ângulo esternal, e subir diminui o y', () => {
  expect(alturaDoNivel(0)).toBe(ANGULO_ESTERNAL.y);
  expect(alturaDoNivel(5)).toBeLessThan(alturaDoNivel(2));
});

test('a coluna enche do átrio até o nível pedido, e nem um ponto acima', () => {
  for (const cm of [0, 1, 2, 3, 4.5]) {
    const y = alturaDoNivel(cm);
    const cheio = trechoCheio(y);
    expect(cheio[0]).toEqual([...TRAJETO_DA_JUGULAR[0]]);
    expect(cheio[cheio.length - 1][1]).toBeCloseTo(y, 5);
    expect(Math.min(...cheio.map((p) => p[1]))).toBeGreaterThanOrEqual(y - 1e-9);
  }
});

test('nível acima do trajeto enche a veia inteira', () => {
  expect(trechoCheio(0)).toHaveLength(TRAJETO_DA_JUGULAR.length);
});

test('o nível caminha em linha reta entre os pontos da simulação', () => {
  const niveis = [[0, 2], [2, 6], [4, 6], [5, 2]] as const;
  expect(nivelEm(niveis, -1)).toBe(2);
  expect(nivelEm(niveis, 1)).toBe(4);
  expect(nivelEm(niveis, 3)).toBe(6);
  expect(nivelEm(niveis, 4.5)).toBe(4);
  expect(nivelEm(niveis, 99)).toBe(2);
});
