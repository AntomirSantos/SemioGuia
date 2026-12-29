import { memo, useEffect, useRef, useState } from 'react';
import { Animated, StyleSheet, Text, View } from 'react-native';
import type { Marca, RitmoDesenho } from '../content/aulaSchema';
import { TRACADOS, enchimento, type Pulso, type Respiracao } from '../content/tracados';
import { PAPEL } from '../blocos/Ilustracao';
import { hapticaBatida } from '../design/feedbackTatil';
import { Pressionavel } from '../design/movimento';
import { useReducedMotion } from '../design/useReducedMotion';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte } from '../design/tokens';
import { COR_DA_MARCA, FiguraAula } from './FiguraAula';
import { LinhaDoTracado } from './Tracado';
import { BotaoGrande } from './pecas';

// O que anda no tempo: o pulso que bate debaixo do dedo (vibração, anel na
// artéria e o desenho que se forma) e o tórax que enche e esvazia.
const QUADRO_S = 1 / 30;
const Figura = memo(FiguraAula);

/** Batidas que caem entre dois instantes (em segundos), com a volta do fim ao começo. */
export function batidasEntre(p: Pulso, de: number, ate: number): number[] {
  return p.ondas.flatMap(([instante, forca]) => {
    // Quantas vezes esta batida já veio até o instante `t`: a diferença não perde nem repete nenhuma.
    const vezes = (t: number) => Math.max(0, Math.floor(t / p.segundos - instante + 1));
    return vezes(ate) > vezes(de) ? [forca] : [];
  });
}

export function RitmoVivo({
  ritmo,
  figura,
  marcas,
  largura,
  alturaMax,
  aberto,
}: {
  ritmo: RitmoDesenho;
  figura?: string;
  marcas: readonly Marca[];
  largura: number;
  alturaMax: number;
  /** Mostra o desenho inteiro antes de o aluno sentir (comparações e respostas). */
  aberto: boolean;
}) {
  const { paleta, escala } = useTema();
  const reduzido = useReducedMotion();
  const forma: Pulso | Respiracao = TRACADOS[ritmo.curva];
  const [vivo, setVivo] = useState(false);
  const [s, setS] = useState(0);
  const [deuAVolta, setDeuAVolta] = useState(false);
  const anel = useRef(new Animated.Value(0)).current;
  const [forca, setForca] = useState(0.6);

  useEffect(() => {
    setS(0);
    setDeuAVolta(false);
  }, [ritmo.curva]);

  useEffect(() => {
    if (!vivo) return;
    setS(0);
    // Cada contagem começa do zero; o desenho já conquistado fica.
    if (ritmo.conta) setDeuAVolta(false);
    const inicio = Date.now();
    let antes = -1e-6;
    let quadro = 0;
    const andar = () => {
      const agora = (Date.now() - inicio) / 1000;
      if (agora - antes < QUADRO_S) {
        quadro = requestAnimationFrame(andar);
        return;
      }
      if (forma.tipo === 'pulso') {
        for (const f of batidasEntre(forma, antes, agora)) {
          if (f === 0) continue;
          hapticaBatida(f);
          setForca(f);
          if (reduzido === false) {
            anel.setValue(1);
            Animated.timing(anel, { toValue: 0, duration: 340, useNativeDriver: false }).start();
          }
        }
      }
      antes = agora;
      if (agora >= forma.segundos) {
        setDeuAVolta(true);
        if (ritmo.conta) {
          setS(forma.segundos);
          setVivo(false);
          return;
        }
      }
      setS(agora);
      quadro = requestAnimationFrame(andar);
    };
    quadro = requestAnimationFrame(andar);
    return () => cancelAnimationFrame(quadro);
    // O relógio recomeça quando o dedo entra ou o paciente muda.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vivo, ritmo.curva]);

  const pulso = forma.tipo === 'pulso';
  const fracao = (s % forma.segundos) / forma.segundos;
  const cheio = forma.tipo === 'respiracao' && vivo && reduzido === false ? enchimento(forma, fracao) : 0;
  const naArteria = pulso && ritmo.x !== undefined && ritmo.y !== undefined;
  const dentro = Math.min(largura, 440) - 24;
  // A contagem termina com o relógio parado, até a resposta.
  const contou = ritmo.conta && !vivo && deuAVolta;

  return (
    <View style={{ gap: espaco.m }}>
      {figura ? (
        <View style={{ borderRadius: 14, overflow: 'hidden' }}>
          <View style={{ transform: [{ scaleX: 1 + 0.055 * cheio }, { scaleY: 1 + 0.03 * cheio }] }}>
            {naArteria ? (
              <FiguraAula figura={figura} marcas={marcas} largura={largura} alturaMax={alturaMax}>
                {({ w, h }) => (
                  <Pressionavel
                    accessibilityRole="button"
                    accessibilityLabel={vivo ? 'Tirar o dedo da artéria' : 'Pôr o dedo na artéria'}
                    onPress={() => setVivo((v) => !v)}
                    containerStyle={{ position: 'absolute', left: ritmo.x! * w - 32, top: ritmo.y! * h - 32, width: 64, height: 64 }}
                    style={{ width: 64, height: 64, alignItems: 'center', justifyContent: 'center' }}
                  >
                    <Animated.View
                      style={{
                        position: 'absolute',
                        width: 34,
                        height: 34,
                        borderRadius: 17,
                        borderWidth: 4,
                        borderColor: COR_DA_MARCA.alerta,
                        opacity: anel,
                        transform: [{ scale: anel.interpolate({ inputRange: [0, 1], outputRange: [1 + 1.1 * forca, 0.8] }) }],
                      }}
                    />
                    <View
                      style={{
                        width: 32,
                        height: 32,
                        borderRadius: 16,
                        borderWidth: 3,
                        borderColor: vivo ? COR_DA_MARCA.alerta : COR_DA_MARCA.azul,
                        backgroundColor: 'rgba(255,255,255,0.72)',
                      }}
                    />
                  </Pressionavel>
                )}
              </FiguraAula>
            ) : (
              <Figura figura={figura} marcas={marcas} largura={largura} alturaMax={alturaMax} />
            )}
          </View>
        </View>
      ) : null}
      {ritmo.conta ? (
        aberto ? null : (
          <View style={{ gap: 6 }}>
            <Text accessibilityLiveRegion={contou ? 'polite' : 'none'} style={{ fontFamily: fonte.corpoForte, fontSize: Math.round(17 * escala), color: paleta.tinta }}>
              {contou ? 'Acabou o tempo. Quantas você contou?' : `${Math.floor(s)} de ${forma.segundos} segundos`}
            </Text>
            <View style={{ height: 8, borderRadius: 4, backgroundColor: paleta.superficie2, overflow: 'hidden' }}>
              <View style={{ height: 8, width: `${Math.min(1, s / forma.segundos) * 100}%`, backgroundColor: paleta.acento }} />
            </View>
          </View>
        )
      ) : (
        <View style={{ alignSelf: 'center', backgroundColor: PAPEL, borderRadius: 14, padding: 12 }}>
          <LinhaDoTracado
            tracado={{ curva: ritmo.curva, fases: false }}
            largura={dentro}
            momento={vivo ? { ate: fracao, resto: aberto || deuAVolta } : aberto || deuAVolta ? undefined : { ate: 0, resto: false }}
          />
          {!vivo && !aberto && !deuAVolta ? (
            <View style={[StyleSheet.absoluteFill, { alignItems: 'center', justifyContent: 'center', pointerEvents: 'none' }]}>
              <Text style={{ fontFamily: fonte.corpoMedio, fontSize: 14, color: COR_DA_MARCA.neutra, backgroundColor: PAPEL, paddingHorizontal: 10 }}>
                {pulso ? 'O desenho aparece quando você sentir' : 'O desenho aparece aos poucos'}
              </Text>
            </View>
          ) : null}
        </View>
      )}
      {ritmo.conta && aberto ? null : (
        <BotaoGrande
          secundario
          rotulo={
            ritmo.conta
              ? vivo
                ? 'Recomeçar a contagem'
                : deuAVolta
                  ? 'Contar de novo'
                  : 'Começar a contar'
              : pulso
                ? vivo
                  ? 'Tirar o dedo'
                  : 'Pôr o dedo no pulso'
                : vivo
                  ? 'Parar'
                  : figura
                    ? 'Olhar o tórax respirar'
                    : 'Ver a respiração'
          }
          onPress={() => {
            if (!ritmo.conta || !vivo) return setVivo((v) => !v);
            setVivo(false);
            requestAnimationFrame(() => setVivo(true));
          }}
        />
      )}
    </View>
  );
}
