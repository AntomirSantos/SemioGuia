import type { Aula } from '../content/aulaSchema';

// Andamento da aula, guardado como preferência (viaja na sincronização).
// A chave vira nome de documento no Firestore: não pode ter barra. O valor
// tem teto de 100 caracteres nas regras: "passo|erros|concluída em".
export interface EstadoDaAula {
  passo: number;
  erros: number[];
  concluidaEm: string | null;
}

export const ESTADO_INICIAL: EstadoDaAula = { passo: 0, erros: [], concluidaEm: null };
export const PREF_FICHA_COMPLETA = 'fichaCompleta';

export function chaveDaAula(topicoId: string): string {
  return `aula.${topicoId.replace(/\//g, '.')}`;
}

export function escreverEstado(e: EstadoDaAula): string {
  return `${e.passo}|${e.erros.join(',')}|${e.concluidaEm ?? ''}`;
}

/** Lê o andamento; valor ausente, corrompido ou de uma aula que encolheu volta ao começo. */
export function lerEstado(valor: string | null | undefined, aula: Aula): EstadoDaAula {
  if (!valor) return ESTADO_INICIAL;
  const [passo, erros, concluidaEm] = valor.split('|');
  const n = Number(passo);
  const total = aula.passos.length;
  if (!Number.isInteger(n) || n < 0 || n >= total) return ESTADO_INICIAL;
  return {
    passo: n,
    erros: (erros ?? '')
      .split(',')
      .filter(Boolean)
      .map(Number)
      .filter((i) => Number.isInteger(i) && i >= 0 && i < total),
    concluidaEm: concluidaEm || null,
  };
}
