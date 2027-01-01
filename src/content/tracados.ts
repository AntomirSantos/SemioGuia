// Traçados das aulas: desenhos de linha que mostram o que só se ouve, se
// sente ou se conta (a nota da percussão, o fôlego, o pulso, a respiração, a
// curva da febre). Aqui fica só a forma; quem desenha é src/aulas/Tracado.tsx.
// Pulso e respiração também andam no tempo (src/aulas/Ritmo.tsx).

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

/** O pulso como o dedo sente: cada onda no seu instante, com a sua força. */
export interface Pulso {
  tipo: 'pulso';
  /** Quanto tempo o desenho inteiro representa. */
  segundos: number;
  /** Instante (0 a 1) e força (0 a 1). Força 0: o coração bateu e a onda não chegou. */
  ondas: readonly (readonly [instante: number, forca: number])[];
  /** `bulha`: o que se ouve no peito, em vez da onda na artéria. */
  forma?: 'celere' | 'lenta' | 'bulha';
  /** Trechos em que a pessoa inspira. */
  inspira?: readonly (readonly [number, number])[];
  descricao: string;
}

/** As incursões de um trecho de respiração: começo, fim e profundidade. */
export interface Respiracao {
  tipo: 'respiracao';
  segundos: number;
  incursoes: readonly Fase[];
  descricao: string;
}

/** Temperatura axilar ao longo dos dias, em medidas igualmente espaçadas. */
export interface Febre {
  tipo: 'febre';
  dias: number;
  graus: readonly number[];
  descricao: string;
}

/** Ruídos da barriga: cada surto é um ronco (começo e duração em segundos, e a força). */
export interface Ruidos {
  tipo: 'ruidos';
  segundos: number;
  surtos: readonly (readonly [inicio: number, duracao: number, forca: number])[];
  /** O surto cresce até o fim, como a corredeira que empurra o obstáculo. */
  cresce?: boolean;
  /** Pingos agudos, em segundos. */
  pingos?: readonly number[];
  descricao: string;
}

/** Ondas em intervalos iguais, repetindo as forças dadas. */
function regular(segundos: number, porMinuto: number, forcas: readonly number[] = [0.75]): [number, number][] {
  const passo = 60 / porMinuto / segundos;
  return Array.from({ length: Math.floor(0.999 / passo) + 1 }, (_, i) => [i * passo, forcas[i % forcas.length]]);
}

// Fibrilação atrial: 16 batimentos em 10 segundos (96 por minuto). Depois de um
// intervalo curto o ventrículo encheu pouco: a onda sai fraca, ou nem chega ao punho.
const INTERVALOS_FA = [0.57, 0.72, 0.46, 0.88, 0.52, 0.38, 0.8, 0.58, 0.95, 0.4, 0.66, 0.5, 0.84, 0.36, 0.9, 0.48];
const FA: [number, number][] = [];
INTERVALOS_FA.reduce((t, intervalo, i) => {
  FA.push([t / 10, intervalo < 0.42 ? 0 : Math.min(1, 0.4 + (intervalo - 0.46) * 1.25)]);
  return t + (INTERVALOS_FA[i + 1] ?? 0);
}, 0);

/** Incursões iguais, com a pausa entre elas em fração do ciclo. */
function incursoes(segundos: number, porMinuto: number, altura: number, pausa: number): Fase[] {
  const ciclo = 60 / porMinuto / segundos;
  return Array.from({ length: Math.round(1 / ciclo) }, (_, i) => [i * ciclo, (i + 1 - pausa) * ciclo, altura] as const);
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

  'pulso-normal': { tipo: 'pulso', segundos: 6, ondas: regular(6, 70), descricao: 'ondas de força igual, em intervalos iguais' },
  'pulso-fibrilacao': { tipo: 'pulso', segundos: 10, ondas: FA, descricao: 'intervalos e forças sempre diferentes; três batidas não chegam ao punho' },
  'peito-fibrilacao': { tipo: 'pulso', segundos: 10, forma: 'bulha', ondas: FA.map(([t]) => [t, 0.8] as const), descricao: 'dezesseis batidas em intervalos sempre diferentes' },
  'pulso-alternante': { tipo: 'pulso', segundos: 6, ondas: regular(6, 80, [0.95, 0.42]), descricao: 'uma onda forte e uma fraca, em intervalos iguais' },
  'pulso-bigeminado': {
    tipo: 'pulso',
    segundos: 6,
    ondas: [0, 1, 2, 3].flatMap((i): [number, number][] => [[i / 4, 0.95], [i / 4 + 0.075, 0.4]]),
    descricao: 'uma onda forte e uma fraca, que chega cedo demais, e depois uma pausa',
  },
  'pulso-celere': { tipo: 'pulso', segundos: 6, forma: 'celere', ondas: regular(6, 80, [1]), descricao: 'onda alta que sobe e some de repente' },
  'pulso-parvus': { tipo: 'pulso', segundos: 6, forma: 'lenta', ondas: regular(6, 70, [0.34]), descricao: 'onda pequena que sobe devagar e demora no pico' },
  'pulso-filiforme': { tipo: 'pulso', segundos: 6, ondas: regular(6, 130, [0.2]), descricao: 'ondas rápidas e quase apagadas' },
  'pulso-paradoxal': {
    tipo: 'pulso',
    segundos: 8,
    ondas: regular(8, 112, [0.85, 0.85, 0.8, 0.5, 0.3, 0.36, 0.7]).slice(0, 14),
    inspira: [[0.17, 0.4], [0.67, 0.9]],
    descricao: 'as ondas enfraquecem a cada inspiração',
  },

  // Retardo radiofemoral: os dois dedos ao mesmo tempo, um no punho e outro na virilha.
  'radial-de-perto': { tipo: 'pulso', segundos: 3, ondas: [[0.03, 0.9], [0.31, 0.9], [0.59, 0.9], [0.87, 0.9]], descricao: 'quatro ondas fortes, em intervalos iguais' },
  'femoral-atrasado': { tipo: 'pulso', segundos: 3, ondas: [[0.075, 0.34], [0.355, 0.34], [0.635, 0.34], [0.915, 0.34]], descricao: 'quatro ondas fracas, cada uma um pouco depois da onda do punho' },

  'respiracao-normal': { tipo: 'respiracao', segundos: 20, incursoes: incursoes(20, 18, 0.45, 0.12), descricao: 'seis incursões iguais em vinte segundos' },
  // 14 incursões em 30 segundos: 28 por minuto.
  'respiracao-rapida': { tipo: 'respiracao', segundos: 30, incursoes: incursoes(30, 28, 0.5, 0.08), descricao: 'catorze incursões em trinta segundos' },
  'respiracao-cheyne-stokes': {
    tipo: 'respiracao',
    segundos: 36,
    incursoes: [0.18, 0.36, 0.56, 0.78, 1, 0.78, 0.56, 0.36, 0.18].map((h, i) => [0.06 + i * 0.068, 0.06 + i * 0.068 + 0.062, h] as const),
    descricao: 'incursões que crescem até um máximo, diminuem e param',
  },
  'respiracao-kussmaul': { tipo: 'respiracao', segundos: 20, incursoes: incursoes(20, 27, 1, 0.16), descricao: 'incursões amplas e rápidas, com pausas curtas' },
  'respiracao-biot': {
    tipo: 'respiracao',
    segundos: 30,
    incursoes: [[0.02, 0.08, 0.7], [0.09, 0.13, 0.35], [0.14, 0.21, 0.9], [0.31, 0.35, 0.4], [0.36, 0.43, 0.75], [0.56, 0.61, 0.95], [0.62, 0.66, 0.3], [0.67, 0.73, 0.6], [0.74, 0.77, 0.25], [0.9, 0.96, 0.8]],
    descricao: 'tamanhos e pausas sem nenhum padrão',
  },

  'febre-continua': { tipo: 'febre', dias: 4, graus: [37.2, 38.6, 39.3, 39.7, 39.2, 39.0, 39.5, 39.8, 39.3, 39.1, 39.6, 39.7, 39.2, 39.0, 39.4, 39.8, 39.3], descricao: 'sempre alta, varia menos de um grau por dia' },
  'febre-remitente': { tipo: 'febre', dias: 4, graus: [37.9, 38.6, 39.6, 39.0, 37.8, 38.4, 39.8, 39.1, 37.9, 38.5, 39.5, 39.0, 37.7, 38.6, 39.9, 39.0, 37.9], descricao: 'sobe e desce mais de um grau por dia, sem chegar ao normal' },
  'febre-intermitente': { tipo: 'febre', dias: 4, graus: [36.5, 37.0, 39.4, 38.2, 36.6, 36.8, 39.7, 38.0, 36.5, 36.9, 39.5, 38.3, 36.6, 36.9, 39.6, 38.1, 36.5], descricao: 'picos altos, e a temperatura volta ao normal entre eles' },

  // Os tempos são os de scripts/gerar-sons.py: o desenho acompanha o som.
  'ruidos-normais': { tipo: 'ruidos', segundos: 11, surtos: [[0.15, 0.85, 0.75], [6, 1.15, 0.65]], descricao: 'dois roncos curtos, com uns cinco segundos de silêncio entre eles' },
  'ruidos-metalicos': { tipo: 'ruidos', segundos: 9, surtos: [[0.3, 3.6, 0.8]], cresce: true, pingos: [2.9, 3.45, 4.05, 4.32, 5, 5.75, 6.05, 7.2], descricao: 'uma corredeira que cresce e termina em pingos agudos' },
  'ruidos-ausentes': { tipo: 'ruidos', segundos: 11, surtos: [], descricao: 'uma linha reta: nenhum ruído' },
} as const satisfies Record<string, Nota | Folego | Pulso | Respiracao | Febre | Ruidos>;

export type NomeDoTracado = keyof typeof TRACADOS;
export const NOMES_DOS_TRACADOS = Object.keys(TRACADOS) as [NomeDoTracado, ...NomeDoTracado[]];

/** Os traçados que também andam no tempo: o dedo no pulso, os olhos no tórax. */
export type NomeDoRitmo = Extract<NomeDoTracado, `pulso-${string}` | `respiracao-${string}`>;
export const NOMES_DOS_RITMOS = NOMES_DOS_TRACADOS.filter((n) => n.startsWith('pulso-') || n.startsWith('respiracao-')) as [NomeDoRitmo, ...NomeDoRitmo[]];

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
  'ruidos-normais': 'ruidos-normais',
  'ruidos-metalicos': 'ruidos-metalicos',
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

/** Altura da onda `s` segundos depois do golpe: sobe de repente e cai; no célere despenca, no parvus se arrasta. */
function ondaDoPulso(s: number, forma: Pulso['forma']): number {
  if (s < 0) return 0;
  if (forma === 'celere') return s < 0.06 ? s / 0.06 : Math.exp(-(s - 0.06) / 0.075);
  if (forma === 'lenta') return s < 0.26 ? Math.sin((Math.PI / 2) * (s / 0.26)) : Math.exp(-(((s - 0.26) / 0.2) ** 2));
  // O segundo ressalto é o fechamento da valva aórtica.
  return s < 0.09 ? Math.sin((Math.PI / 2) * (s / 0.09)) : 0.86 * Math.exp(-(s - 0.09) / 0.15) + 0.2 * Math.exp(-(((s - 0.33) / 0.05) ** 2)) + 0.14 * Math.exp(-(((s - 0.09) / 0.04) ** 2));
}

/** Pontos da linha do pulso, em frações da largura e da altura. */
export function pontosDoPulso(p: Pulso, passos = 300): [number, number][] {
  return Array.from({ length: passos + 1 }, (_, i) => {
    const t = i / passos;
    let y = 0;
    for (const [em, forca] of p.ondas) {
      const s = (t - em) * p.segundos;
      if (s >= 0 && s < 1.4) y = Math.max(y, forca * ondaDoPulso(s, p.forma));
    }
    return [t, y];
  });
}

/** Quanto o tórax está cheio no instante `t` (0 a 1). */
export function enchimento(r: Respiracao, t: number): number {
  const f = r.incursoes.find(([de, ate]) => t >= de && t <= ate);
  return f ? f[2] * Math.sin((Math.PI * (t - f[0])) / (f[1] - f[0])) : 0;
}
