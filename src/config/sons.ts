// Registro dos sons do exame. Uns são sintetizados (scripts/gerar-sons.py),
// outros são gravações clínicas de licença aberta (assets/sons/LICENCAS.md):
// ver ORIGEM_DE_SOM. As chaves devem espelhar o enum de src/content/somSchema.ts;
// o teste sons.test.ts vigia esse espelhamento.

export const FONTES_DE_SOM = {
  'bulhas-normais': require('../../assets/sons/bulhas-normais.wav'),
  'galope-b3': require('../../assets/sons/galope-b3.wav'),
  'galope-b4': require('../../assets/sons/galope-b4.wav'),
  'desdobramento-b2': require('../../assets/sons/desdobramento-b2.wav'),
  'sopro-sistolico': require('../../assets/sons/sopro-sistolico.wav'),
  'sopro-regurgitacao': require('../../assets/sons/sopro-regurgitacao.wav'),
  'sopro-diastolico': require('../../assets/sons/sopro-diastolico.wav'),
  'ruflar-pre-sistolico': require('../../assets/sons/ruflar-pre-sistolico.wav'),
  'sopro-continuo': require('../../assets/sons/sopro-continuo.wav'),
  'atrito-pericardico': require('../../assets/sons/atrito-pericardico.wav'),
  'som-traqueal': require('../../assets/sons/som-traqueal.wav'),
  'som-bronquico': require('../../assets/sons/som-bronquico.wav'),
  'som-broncovesicular': require('../../assets/sons/som-broncovesicular.wav'),
  'murmurio-vesicular': require('../../assets/sons/murmurio-vesicular.wav'),
  sibilos: require('../../assets/sons/sibilos.wav'),
  roncos: require('../../assets/sons/roncos.wav'),
  estridor: require('../../assets/sons/estridor.wav'),
  'estertores-finos': require('../../assets/sons/estertores-finos.wav'),
  'estertores-grossos': require('../../assets/sons/estertores-grossos.wav'),
  'atrito-pleural': require('../../assets/sons/atrito-pleural.wav'),
  'percussao-clara': require('../../assets/sons/percussao-clara.wav'),
  'percussao-hipersonora': require('../../assets/sons/percussao-hipersonora.wav'),
  'percussao-timpanica': require('../../assets/sons/percussao-timpanica.wav'),
  'percussao-submacica': require('../../assets/sons/percussao-submacica.wav'),
  'percussao-macica': require('../../assets/sons/percussao-macica.wav'),
  korotkoff: require('../../assets/sons/korotkoff.wav'),
  'korotkoff-abafado': require('../../assets/sons/korotkoff-abafado.wav'),
  'ruidos-normais': require('../../assets/sons/ruidos-normais.wav'),
  'ruidos-metalicos': require('../../assets/sons/ruidos-metalicos.wav'),
  'diapasao-forte': require('../../assets/sons/diapasao-forte.wav'),
  'diapasao-fraco': require('../../assets/sons/diapasao-fraco.wav'),
} as const;

export type ChaveDeSom = keyof typeof FONTES_DE_SOM;

export const AVISO_SOM_SINTETIZADO =
  'Som sintetizado para estudo: uma representação didática, não uma gravação clínica.';

export const AVISO_SOM_GRAVACAO =
  'Gravação clínica real (dataset HF_Lung_V1, CC BY 4.0): Heroic-Faith Medical Science / TSECCM.';

export const AVISO_SOM_GRAVACAO_CARDIACA =
  'Gravação clínica real em criança ou adolescente (CirCor DigiScope, PhysioNet, ODC-BY 1.0).';

// Sons cujo aviso de gravação é o cardíaco (CirCor); os demais 'gravacao'
// usam o aviso do HF_Lung_V1.
export const SONS_DO_CIRCOR: ReadonlySet<string> = new Set([
  'bulhas-normais',
  'sopro-sistolico',
  'sopro-regurgitacao',
  'sopro-diastolico',
]);

// Origem de cada som: 'sintetizado' (scripts/gerar-sons.py) ou 'gravacao'
// (scripts/preparar-sons-reais.py; proveniência completa e licença em
// assets/sons/LICENCAS.md). O aviso do player muda conforme a origem.
export const ORIGEM_DE_SOM: Record<ChaveDeSom, 'sintetizado' | 'gravacao'> = {
  'bulhas-normais': 'gravacao',
  'galope-b3': 'sintetizado',
  'galope-b4': 'sintetizado',
  'desdobramento-b2': 'sintetizado',
  'sopro-sistolico': 'gravacao',
  'sopro-regurgitacao': 'gravacao',
  'sopro-diastolico': 'gravacao',
  'ruflar-pre-sistolico': 'sintetizado',
  'sopro-continuo': 'sintetizado',
  'atrito-pericardico': 'sintetizado',
  'som-traqueal': 'sintetizado',
  'som-bronquico': 'sintetizado',
  'som-broncovesicular': 'sintetizado',
  'murmurio-vesicular': 'gravacao',
  sibilos: 'gravacao',
  roncos: 'gravacao',
  estridor: 'gravacao',
  'estertores-finos': 'gravacao',
  'estertores-grossos': 'gravacao',
  'atrito-pleural': 'sintetizado',
  'percussao-clara': 'sintetizado',
  'percussao-hipersonora': 'sintetizado',
  'percussao-timpanica': 'sintetizado',
  'percussao-submacica': 'sintetizado',
  'percussao-macica': 'sintetizado',
  korotkoff: 'sintetizado',
  'korotkoff-abafado': 'sintetizado',
  'ruidos-normais': 'sintetizado',
  'ruidos-metalicos': 'sintetizado',
  'diapasao-forte': 'sintetizado',
  'diapasao-fraco': 'sintetizado',
};

/** O aviso de origem que acompanha todo som na tela. */
export function avisoDoSom(arquivo: ChaveDeSom): string {
  if (ORIGEM_DE_SOM[arquivo] !== 'gravacao') return AVISO_SOM_SINTETIZADO;
  return SONS_DO_CIRCOR.has(arquivo) ? AVISO_SOM_GRAVACAO_CARDIACA : AVISO_SOM_GRAVACAO;
}
