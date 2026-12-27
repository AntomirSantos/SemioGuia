import { useEffect, useRef, useState } from 'react';
import { useWindowDimensions } from 'react-native';
import { useReducedMotion } from '../design/useReducedMotion';
import { espaco } from '../design/tokens';

export const LARGURA_DA_AULA = 540;

/**
 * Largura do conteúdo e altura máxima da figura: a pergunta precisa caber na
 * mesma tela. No navegador do celular sobram uns 660 pontos de altura, e a
 * figura cede um pouco mais.
 */
export function useMedidas() {
  const { width, height } = useWindowDimensions();
  return {
    largura: Math.max(240, Math.min(width - espaco.xl * 2, LARGURA_DA_AULA)),
    alturaDaFigura: Math.max(210, Math.min(420, Math.round(height * 0.4 - Math.max(0, 760 - height) * 0.25))),
  };
}

export function caber(razao: number, largura: number, alturaMax: number) {
  const w = Math.min(largura, alturaMax * razao);
  return { w, h: w / razao };
}

/** Leva um grupo de números ao novo valor em uma transição curta (direto, com movimento reduzido). */
export function useTransicao(alvo: number[], ms = 380): number[] {
  const reduzido = useReducedMotion();
  const [valor, setValor] = useState(alvo);
  const atual = useRef(alvo);
  const chave = alvo.join(',');
  useEffect(() => {
    const destino = chave.split(',').map(Number);
    const origem = atual.current;
    if (origem.join(',') === chave) return;
    if (reduzido !== false || origem.length !== destino.length) {
      atual.current = destino;
      setValor(destino);
      return;
    }
    const inicio = Date.now();
    let quadro = 0;
    const andar = () => {
      const t = Math.min(1, (Date.now() - inicio) / ms);
      const k = 1 - (1 - t) ** 3;
      atual.current = destino.map((d, i) => origem[i] + (d - origem[i]) * k);
      setValor(atual.current);
      if (t < 1) quadro = requestAnimationFrame(andar);
    };
    quadro = requestAnimationFrame(andar);
    return () => cancelAnimationFrame(quadro);
  }, [chave, ms, reduzido]);
  return valor;
}
