import { createContext, useContext, type ReactNode } from 'react';

// Modo de leitura da ficha de consulta (piloto 2026-12): texto alinhado só à
// esquerda e listas de verdade. Fora da ficha, a prosa segue justificada.
const LeituraDeFichaContext = createContext(false);

export function LeituraDeFicha({ children }: { children: ReactNode }) {
  return <LeituraDeFichaContext.Provider value>{children}</LeituraDeFichaContext.Provider>;
}

export function useLeituraDeFicha(): boolean {
  return useContext(LeituraDeFichaContext);
}

export function useAlinhamento(): 'left' | 'justify' {
  return useLeituraDeFicha() ? 'left' : 'justify';
}

export type TrechoDeTexto = { texto: string } | { itens: { marca: string; texto: string }[] };

const ITEM = /^\s*(-|\d+[.)])\s+(.*)$/;

/** Separa um parágrafo em texto corrido e listas (linhas que começam com "- " ou "1. "). */
export function separarListas(paragrafo: string): TrechoDeTexto[] {
  const trechos: TrechoDeTexto[] = [];
  for (const linha of paragrafo.split('\n')) {
    const item = ITEM.exec(linha);
    const ultimo = trechos[trechos.length - 1];
    if (item) {
      const novo = { marca: item[1] === '-' ? '•' : item[1], texto: item[2] };
      if (ultimo && 'itens' in ultimo) ultimo.itens.push(novo);
      else trechos.push({ itens: [novo] });
    } else if (ultimo && 'itens' in ultimo && /^\s+/.test(linha)) {
      // Linha recuada: continuação do item anterior.
      ultimo.itens[ultimo.itens.length - 1].texto += ` ${linha.trim()}`;
    } else if (ultimo && 'texto' in ultimo) {
      ultimo.texto += `\n${linha}`;
    } else {
      trechos.push({ texto: linha });
    }
  }
  return trechos;
}
