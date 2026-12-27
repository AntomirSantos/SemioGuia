// Geometria da veia jugular interna direita na figura pescoco-perfil, em
// frações da figura. O trajeto sobe do átrio direito até a mandíbula.
export const TRAJETO_DA_JUGULAR: readonly (readonly [number, number])[] = [
  [0.615, 0.69], [0.58, 0.65], [0.555, 0.605], [0.525, 0.565], [0.49, 0.553],
  [0.45, 0.55], [0.425, 0.53], [0.4, 0.505], [0.375, 0.48], [0.35, 0.46],
];
export const ANGULO_ESTERNAL = { x: 0.724, y: 0.604 };
const UM_CENTIMETRO = 0.02596;

/** Altura na figura (fração) de uma coluna com `cm` acima do ângulo esternal. */
export function alturaDoNivel(cm: number): number {
  return ANGULO_ESTERNAL.y - cm * UM_CENTIMETRO;
}

/** O trecho cheio da veia: do átrio até a altura `y`. O último ponto é o topo da coluna. */
export function trechoCheio(y: number): [number, number][] {
  const [primeiro, ...resto] = TRAJETO_DA_JUGULAR;
  const pontos: [number, number][] = [[...primeiro]];
  for (const [x1, y1] of resto) {
    const [x0, y0] = pontos[pontos.length - 1];
    if (y1 <= y) {
      const k = y0 === y1 ? 1 : (y0 - y) / (y0 - y1);
      pontos.push([x0 + (x1 - x0) * k, y]);
      return pontos;
    }
    pontos.push([x1, y1]);
  }
  return pontos;
}

/** Nível da coluna no segundo `t`, por interpolação entre os pontos [segundo, cm]. */
export function nivelEm(niveis: readonly (readonly [number, number])[], t: number): number {
  if (t <= niveis[0][0]) return niveis[0][1];
  for (let i = 1; i < niveis.length; i += 1) {
    const [t0, n0] = niveis[i - 1];
    const [t1, n1] = niveis[i];
    if (t <= t1) return t1 === t0 ? n1 : n0 + ((n1 - n0) * (t - t0)) / (t1 - t0);
  }
  return niveis[niveis.length - 1][1];
}
