import { useEffect, useRef } from 'react';
import { useAudioPlayer, useAudioPlayerStatus } from 'expo-audio';
import { FONTES_DE_SOM, type ChaveDeSom } from '../config/sons';
import { DURACAO_MAX_DE_SOM_MS, assumirReproducao, encerrarReproducao } from './reprodutor-unico';

// Um som de ausculta tocável. O player toca em loop enquanto ativo: ausculta
// se escuta em ciclos, não em takes. Só um som toca por vez em todo o app
// (reprodutor-unico), e cada clique concede no máximo DURACAO_MAX_DE_SOM_MS
// de escuta antes de pausar sozinho.
export function useAusculta(arquivo: ChaveDeSom) {
  const player = useAudioPlayer(FONTES_DE_SOM[arquivo]);
  const status = useAudioPlayerStatus(player);
  const tocando = status.playing;

  const timerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  // Ref estável por instância: identifica quem toca junto ao coordenador
  // mesmo quando o player é recriado entre renders.
  const paradorRef = useRef<() => void>(() => {});
  paradorRef.current = () => {
    if (timerRef.current) {
      clearTimeout(timerRef.current);
      timerRef.current = null;
    }
    try {
      player.pause();
    } catch {
      // O player pode já ter sido liberado no desmonte; pausar vira no-op.
    }
  };

  useEffect(() => {
    return () => {
      paradorRef.current();
      encerrarReproducao(paradorRef);
    };
  }, []);

  function parar() {
    paradorRef.current();
    encerrarReproducao(paradorRef);
  }

  function alternar() {
    if (tocando) return parar();
    assumirReproducao(paradorRef);
    player.loop = true;
    player.play();
    if (timerRef.current) clearTimeout(timerRef.current);
    timerRef.current = setTimeout(() => {
      paradorRef.current();
      encerrarReproducao(paradorRef);
    }, DURACAO_MAX_DE_SOM_MS);
  }

  /** Toca desde o começo, mesmo se já estiver tocando: a percussão responde a cada toque. */
  function tocarDoInicio(emCiclos: boolean) {
    assumirReproducao(paradorRef);
    player.loop = emCiclos;
    try {
      player.muted = false;
      Promise.resolve(player.seekTo(0)).catch(() => {});
      player.play();
    } catch {
      // Sem áudio, o desenho e o texto do ponto dizem o mesmo.
    }
    if (timerRef.current) clearTimeout(timerRef.current);
    timerRef.current = setTimeout(() => {
      paradorRef.current();
      encerrarReproducao(paradorRef);
    }, DURACAO_MAX_DE_SOM_MS);
  }

  /** Dentro de um toque: toca mudo uma vez, e o navegador do celular passa a aceitar este som fora de toques. */
  function destravar() {
    try {
      player.muted = true;
      player.loop = false;
      player.play();
    } catch {
      // Sem áudio, a tela mostra cada batida.
    }
  }

  return { tocando, destravar, parar, fracao: status.duration > 0 ? (status.currentTime ?? 0) / status.duration : 0, alternar, tocarDoInicio };
}
