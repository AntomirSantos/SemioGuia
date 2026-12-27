import type { ScrollView, View } from 'react-native';
import { espaco } from './tokens';

type Medir = (no: unknown, ok: (x: number, y: number, largura: number, altura: number) => void, erro?: () => void) => void;

/** Posição e altura de um elemento dentro do conteúdo do ScrollView. */
function medirNoScroll(scroll: ScrollView | null, alvo: View | null, ok: (y: number, altura: number) => void) {
  if (!alvo || !scroll) return;
  const interno = (scroll as unknown as { getInnerViewNode?: () => number }).getInnerViewNode?.() ?? scroll;
  (alvo as unknown as { measureLayout: Medir }).measureLayout(interno, (_x, y, _l, altura) => ok(y, altura), () => {});
}

/** Rola até um elemento de dentro do ScrollView, depois que o layout assenta. */
export function rolarPara(scroll: ScrollView | null, alvo: View | null, animado: boolean) {
  medirNoScroll(scroll, alvo, (y) => scroll?.scrollTo({ y: Math.max(0, y - espaco.m), animated: animado }));
}

/**
 * Onde a janela precisa parar para o elemento aparecer inteiro: `null` quando
 * ele já está visível; o topo dele, quando não cabe na janela.
 */
export function rolagemMinima(janela: { y: number; altura: number }, alvo: { y: number; altura: number }): number | null {
  const fundo = alvo.y + alvo.altura + espaco.l;
  if (alvo.y >= janela.y && fundo <= janela.y + janela.altura) return null;
  return Math.max(0, Math.min(alvo.y - espaco.m, fundo - janela.altura));
}

/** Rola só o necessário para o elemento aparecer. */
export function revelar(scroll: ScrollView | null, alvo: View | null, janela: { y: number; altura: number }, animado: boolean) {
  medirNoScroll(scroll, alvo, (y, altura) => {
    const destino = rolagemMinima(janela, { y, altura });
    if (destino !== null) scroll?.scrollTo({ y: destino, animated: animado });
  });
}
