import { useEffect, useState } from 'react';
import { useProgresso } from './ProgressContext';
import { useSync } from '../sync/orquestrador';
import { semearTopico } from '../revisao/fila';
import { agoraIso, hojeLocal } from '../revisao/hoje';
import type { Topico } from '../content/schema';

// Favoritar e marcar como estudado, com a semeadura da revisão espaçada.
// Usado pela tela do tópico e pelo fim da aula em passos.
export function useAcoesDoTopico(topicoId: string, topico: Topico | undefined) {
  const progresso = useProgresso();
  const { notificarEscrita } = useSync();
  const [estudado, setEstudado] = useState(false);
  const [favorito, setFavorito] = useState(false);

  useEffect(() => {
    let cancelado = false;
    Promise.all([progresso.listarEstudados(), progresso.listarFavoritos()]).then(([estudados, favoritos]) => {
      if (cancelado) return;
      setEstudado(estudados.includes(topicoId));
      setFavorito(favoritos.includes(topicoId));
    });
    return () => {
      cancelado = true;
    };
  }, [progresso, topicoId]);

  // Semeadura da revisão espaçada ao marcar o tópico como estudado:
  // fire-and-forget (não bloqueia a UI) com falha silenciosa, se o store
  // falhar, o pior caso é o tópico não ter itens na fila de revisão ainda,
  // não uma tela quebrada.
  async function semearRevisao(alvo: Topico) {
    try {
      const existentes = await progresso.listarItensRevisao();
      const novos = semearTopico(alvo, existentes, hojeLocal(), agoraIso());
      await Promise.all(novos.map((item) => progresso.salvarItemRevisao(item)));
    } catch {
      // silencioso, ver comentário acima.
    }
  }

  function definirEstudado(novo: boolean) {
    setEstudado(novo);
    // Spec §3.2, 4º gatilho: notifica após a escrita de progresso, com debounce.
    progresso.marcarEstudado(topicoId, novo).catch(() => {}).finally(() => notificarEscrita());
    if (novo && topico) semearRevisao(topico);
  }

  function alternarFavorito() {
    const novo = !favorito;
    setFavorito(novo);
    // Spec §3.2, 4º gatilho: notifica após a escrita de progresso, com debounce.
    progresso.favoritar(topicoId, novo).catch(() => {}).finally(() => notificarEscrita());
  }

  return { estudado, favorito, definirEstudado, alternarFavorito };
}
