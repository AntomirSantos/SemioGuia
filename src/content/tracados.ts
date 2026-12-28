// Traçados das aulas: desenhos de linha que mostram o que só se ouve ou se
// sente (a nota da percussão, o fôlego com o que aparece dentro dele).
// Aqui fica só a forma; quem desenha é src/aulas/Tracado.tsx.

/** Nota da percussão: altura (força), queda (quanto dura) e se é musical. */
export interface Nota {
  tipo: 'nota';
  altura: number;
  /** Fração do desenho em que a vibração cai a um terço. */
  queda: number;
  voltas: number;
  musical?: boolean;
  descricao: string;
}

/** Uma fase da respiração: onde começa, onde acaba (0 a 1) e a força do som. */
export type Fase = readonly [de: number, ate: number, altura: number];

export interface Folego {
  tipo: 'folego';
  insp: Fase;
  exp: Fase;
  /** Estalos em frações do desenho; `grossos` são mais largos. */
  estalos?: readonly number[];
  grossos?: boolean;
  /** Som contínuo por cima da fase: agudo (sibilo, estridor) ou grave (ronco). */
  canto?: { de: number; ate: number; agudo: boolean };
  /** Rangido do atrito, nas duas fases. */
  rangido?: readonly (readonly [number, number])[];
  descricao: string;
}

const NORMAL = { insp: [0.06, 0.58, 0.55], exp: [0.58, 0.84, 0.32] } as const;

export const TRACADOS = {
  'nota-clara': { tipo: 'nota', altura: 0.62, queda: 0.17, voltas: 11, descricao: 'vibração média, que dura um pouco' },
  'nota-hipersonora': { tipo: 'nota', altura: 1, queda: 0.3, voltas: 9, descricao: 'vibração alta e longa' },
  'nota-timpanica': { tipo: 'nota', altura: 0.72, queda: 0.52, voltas: 17, musical: true, descricao: 'vibração regular e longa, musical' },
  'nota-submacica': { tipo: 'nota', altura: 0.36, queda: 0.075, voltas: 14, descricao: 'vibração baixa e curta' },
  'nota-macica': { tipo: 'nota', altura: 0.22, queda: 0.03, voltas: 20, descricao: 'um toque curto, quase sem vibração' },

  'folego-normal': { tipo: 'folego', ...NORMAL, descricao: 'inspiração longa e macia, expiração curta e fraca, sem pausa' },
  'folego-bronquico': { tipo: 'folego', insp: [0.06, 0.4, 0.72], exp: [0.48, 0.92, 0.9], descricao: 'inspiração curta, pausa, expiração mais forte e mais longa' },
  'folego-igual': { tipo: 'folego', insp: [0.06, 0.49, 0.6], exp: [0.49, 0.92, 0.6], descricao: 'inspiração e expiração iguais, sem pausa' },
  'folego-fraco': { tipo: 'folego', insp: [0.06, 0.58, 0.2], exp: [0.58, 0.84, 0.12], descricao: 'as duas fases muito fracas' },
  'folego-ausente': { tipo: 'folego', insp: [0.06, 0.58, 0], exp: [0.58, 0.84, 0], descricao: 'silêncio nas duas fases' },
  'folego-longo': { tipo: 'folego', insp: [0.06, 0.36, 0.5], exp: [0.36, 0.95, 0.42], descricao: 'expiração mais longa que a inspiração' },
  'folego-estalos-finos': { tipo: 'folego', ...NORMAL, estalos: [0.4, 0.425, 0.447, 0.468, 0.487, 0.505, 0.522, 0.539, 0.556], descricao: 'estalos curtos e numerosos no fim da inspiração' },
  'folego-estalos-grossos': { tipo: 'folego', ...NORMAL, grossos: true, estalos: [0.1, 0.17, 0.25, 0.63, 0.71, 0.79], descricao: 'poucos estalos largos, no começo da inspiração e na expiração' },
  'folego-sibilo': { tipo: 'folego', insp: [0.06, 0.38, 0.45], exp: [0.38, 0.94, 0.4], canto: { de: 0.42, ate: 0.9, agudo: true }, descricao: 'chiado agudo e contínuo na expiração, que fica longa' },
  'folego-ronco': { tipo: 'folego', insp: [0.06, 0.4, 0.45], exp: [0.4, 0.92, 0.45], canto: { de: 0.44, ate: 0.88, agudo: false }, descricao: 'som grave e contínuo, sobretudo na expiração' },
  'folego-estridor': { tipo: 'folego', insp: [0.06, 0.62, 0.5], exp: [0.62, 0.86, 0.28], canto: { de: 0.1, ate: 0.58, agudo: true }, descricao: 'som agudo e contínuo na inspiração' },
  'folego-atrito': { tipo: 'folego', ...NORMAL, rangido: [[0.16, 0.48], [0.64, 0.76]], descricao: 'rangido irregular na inspiração e, mais fraco, na expiração' },
} as const satisfies Record<string, Nota | Folego>;

export type NomeDoTracado = keyof typeof TRACADOS;
export const NOMES_DOS_TRACADOS = Object.keys(TRACADOS) as [NomeDoTracado, ...NomeDoTracado[]];

/** O traçado que mostra cada som: quem está sem áudio também acompanha. */
export const TRACADO_DO_SOM: Partial<Record<string, NomeDoTracado>> = {
  'percussao-clara': 'nota-clara',
  'percussao-hipersonora': 'nota-hipersonora',
  'percussao-timpanica': 'nota-timpanica',
  'percussao-submacica': 'nota-submacica',
  'percussao-macica': 'nota-macica',
  'murmurio-vesicular': 'folego-normal',
  'som-bronquico': 'folego-bronquico',
  'som-traqueal': 'folego-bronquico',
  'som-broncovesicular': 'folego-igual',
  'estertores-finos': 'folego-estalos-finos',
  'estertores-grossos': 'folego-estalos-grossos',
  sibilos: 'folego-sibilo',
  roncos: 'folego-ronco',
  estridor: 'folego-estridor',
  'atrito-pleural': 'folego-atrito',
};

/** Pontos da vibração, em frações da largura e da meia altura. */
export function pontosDaNota(n: Nota, passos = 170): [number, number][] {
  const pontos: [number, number][] = [];
  for (let i = 0; i <= passos; i++) {
    const t = i / passos;
    const onda = Math.sin(2 * Math.PI * n.voltas * t);
    // Só o timpânico é musical: os outros misturam frequências.
    const y = n.musical ? onda : 0.7 * onda + 0.45 * Math.sin(2 * Math.PI * n.voltas * 1.73 * t + 0.6);
    pontos.push([t, n.altura * y * Math.exp(-t / n.queda) * Math.min(1, t * 60)]);
  }
  return pontos;
}
