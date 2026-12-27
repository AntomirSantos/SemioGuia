import { Platform } from 'react-native';
import * as Haptics from 'expo-haptics';

// Micro-recompensa tátil (didática 2026-09): um toque físico curto no
// acerto, no erro e no fecho da revisão, só no aparelho, nunca na web.
// Fire-and-forget: háptica indisponível (aparelho sem motor, permissão,
// simulador) jamais pode derrubar o fluxo do quiz.
function disparar(tipo: Haptics.NotificationFeedbackType) {
  if (Platform.OS === 'web') return;
  Haptics.notificationAsync(tipo).catch(() => {});
}

export function hapticaAcerto() {
  disparar(Haptics.NotificationFeedbackType.Success);
}

export function hapticaErro() {
  disparar(Haptics.NotificationFeedbackType.Error);
}

export function hapticaConclusao() {
  disparar(Haptics.NotificationFeedbackType.Success);
}

// Batida do ictus na palpação simulada: aqui o toque é o conteúdo, então
// também tenta na web, onde o expo-haptics usa a vibração do navegador.
export function hapticaBatida(forca: number) {
  const estilo =
    forca > 0.8
      ? Haptics.ImpactFeedbackStyle.Heavy
      : forca > 0.45
        ? Haptics.ImpactFeedbackStyle.Medium
        : Haptics.ImpactFeedbackStyle.Light;
  try {
    Haptics.impactAsync(estilo)?.catch?.(() => {});
  } catch {
    // Aparelho sem motor: a barra na tela mostra a mesma força.
  }
}
