import conteudo from '../../assets/generated/content.json';
import { aulaSchema, ehPassoDeResposta, figurasDaAula } from '../content/aulaSchema';
import { FIGURAS_DE_AULA } from '../content/figurasDeAula';
import { ILUSTRACOES } from '../content/ilustracoes';
import { acertouOAlvo, forcaDaBatida } from './passos';

const aulas = (conteudo as unknown as { aulas: unknown[] }).aulas.map((a) => aulaSchema.parse(a));
const passos = aulas.flatMap((a) => a.passos.map((p) => ({ aula: a.topicoId.split('/').pop()!, p })));

test('alvo redondo: o raio é medido na largura, mesmo em figura que não é quadrada', () => {
  const alvo = { x: 0.5, y: 0.5, raio: 0.1 };
  // Figura duas vezes mais larga do que alta: 0,2 da altura vale 0,1 da largura.
  expect(acertouOAlvo(alvo, 0.5, 0.69, 2)).toBe(true);
  expect(acertouOAlvo(alvo, 0.5, 0.71, 2)).toBe(false);
  expect(acertouOAlvo(alvo, 0.61, 0.5, 2)).toBe(false);
});

test('alvo em caixa: vale dentro das bordas', () => {
  const alvo = { x0: 0.2, y0: 0, x1: 0.4, y1: 1 };
  expect(acertouOAlvo(alvo, 0.3, 0.9, 5)).toBe(true);
  expect(acertouOAlvo(alvo, 0.41, 0.5, 5)).toBe(false);
});

test('a batida cresce até o ictus e some fora do alcance', () => {
  expect(forcaDaBatida(0.02, 0.06, 0.34)).toBe(1);
  expect(forcaDaBatida(0.4, 0.06, 0.34)).toBe(0);
  const [longe, perto] = [forcaDaBatida(0.25, 0.06, 0.34), forcaDaBatida(0.1, 0.06, 0.34)];
  expect(perto).toBeGreaterThan(longe);
  expect(perto).toBeLessThan(1); // só o ictus dá a força máxima
});

// As aulas reais: o que o aluno toca, vê e lê precisa fazer sentido.
test('toda figura das aulas e das fichas existe no app', () => {
  for (const a of aulas) {
    for (const f of figurasDaAula(a)) expect(FIGURAS_DE_AULA[f]?.descricao).toBeTruthy();
    for (const f of [a.ficha.imagem, ...a.ficha.gavetas.flatMap((g) => g.imagem ?? [])]) expect(ILUSTRACOES).toHaveProperty([f]);
  }
});

test('nenhuma zona de erro contém o centro do alvo, e o alvo aceita o próprio centro', () => {
  for (const { p } of passos) {
    if (p.tipo !== 'toque') continue;
    const [x, y] = 'raio' in p.alvo ? [p.alvo.x, p.alvo.y] : [(p.alvo.x0 + p.alvo.x1) / 2, (p.alvo.y0 + p.alvo.y1) / 2];
    const razao = p.figura ? FIGURAS_DE_AULA[p.figura].razao : p.tracados.length > 0 ? 340 / 68 : 340 / 66;
    expect(acertouOAlvo(p.alvo, x, y, razao)).toBe(true);
    for (const z of p.zonas) expect(x >= z.x0 && x <= z.x1 && y >= z.y0 && y <= z.y1).toBe(false);
  }
});

test('exame com o dedo: pontos afastados para o dedo, dentro da figura, e nenhuma resposta entrega o diagnóstico', () => {
  for (const { aula, p } of passos) {
    if (p.tipo !== 'examina') continue;
    // Celular estreito: 320 px de tela, menos as margens.
    const largura = 288;
    const altura = largura / FIGURAS_DE_AULA[p.figura].razao;
    for (const [i, a] of p.pontos.entries()) {
      const onde = `${aula}: ${a.nome}`;
      expect([onde, a.x > 0.03 && a.x < 0.97 && a.y > 0.03 && a.y < 0.97]).toEqual([onde, true]);
      for (const b of p.pontos.slice(i + 1)) {
        const distancia = Math.hypot((a.x - b.x) * largura, (a.y - b.y) * altura);
        expect([onde, b.nome, distancia >= 40]).toEqual([onde, b.nome, true]);
      }
      expect([onde, /pneum|derrame|tumor|enfisema|atelect|líquido|doen/i.test(a.resposta)]).toEqual([onde, false]);
    }
    expect(new Set(p.pontos.map((x) => x.nome)).size).toBe(p.pontos.length);
  }
});

test('cada opção errada explica o próprio equívoco, sem "errado" nem "parabéns"', () => {
  for (const { p } of passos) {
    if (p.tipo === 'examina') {
      const retornos = [p.perto, ...p.pontos.flatMap((x) => x.retorno ?? [])];
      expect(new Set(retornos).size).toBe(retornos.length);
      for (const r of retornos) expect(r).not.toMatch(/^(errad|incorret|parab)/i);
    }
    if (p.tipo !== 'pergunta') continue;
    const erradas = p.opcoes.filter((o) => !o.certa).map((o) => o.retorno);
    expect(new Set(erradas).size).toBe(erradas.length);
    for (const r of p.opcoes.map((o) => o.retorno)) {
      expect(r.length).toBeGreaterThan(15);
      expect(r).not.toMatch(/^(errad|incorret|parab)/i);
    }
  }
});

test('o aluno responde cedo e sempre: a primeira resposta está nos dois primeiros passos e nunca há mais de três telas seguidas sem resposta', () => {
  for (const a of aulas) {
    const responde = a.passos.map((p) => ehPassoDeResposta(p) || p.tipo === 'procura' || p.tipo === 'simula');
    expect(responde.slice(0, 2)).toContain(true);
    let seguidas = 0;
    for (const r of responde.slice(0, -1)) {
      seguidas = r ? 0 : seguidas + 1;
      expect(seguidas).toBeLessThanOrEqual(3);
    }
  }
});
