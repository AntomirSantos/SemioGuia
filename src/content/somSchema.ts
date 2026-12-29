import { z } from 'zod';

// Chaves dos sons de ausculta. Espelham FONTES_DE_SOM em src/config/sons.ts
// (o teste sons.test.ts vigia): o build recusa quem apontar para som inexistente.
export const arquivoDeSomSchema = z.enum([
  'bulhas-normais',
  'galope-b3',
  'galope-b4',
  'desdobramento-b2',
  'sopro-sistolico',
  'sopro-regurgitacao',
  'sopro-diastolico',
  'ruflar-pre-sistolico',
  'sopro-continuo',
  'atrito-pericardico',
  'som-traqueal',
  'som-bronquico',
  'som-broncovesicular',
  'murmurio-vesicular',
  'sibilos',
  'roncos',
  'estridor',
  'estertores-finos',
  'estertores-grossos',
  'atrito-pleural',
  'percussao-clara',
  'percussao-hipersonora',
  'percussao-timpanica',
  'percussao-submacica',
  'percussao-macica',
  'korotkoff',
  'korotkoff-abafado',
]);
