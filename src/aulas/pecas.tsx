import { createContext, useContext, useEffect, useRef, type ReactNode } from 'react';
import { StyleSheet, Text, View, useWindowDimensions, type GestureResponderEvent } from 'react-native';
import { Pause, Play } from 'lucide-react-native';
import { useAusculta } from '../audio/useAusculta';
import { Fonocardiograma } from '../blocos/Som';
import { avisoDoSom, type ChaveDeSom } from '../config/sons';
import type { Marca, Visual } from '../content/aulaSchema';
import { EntradaAnimada } from '../design/EntradaAnimada';
import { Pressionavel } from '../design/movimento';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte, tipo } from '../design/tokens';
import { Ciclos } from './Ciclo';
import { Tracados } from './Tracado';
import { FiguraAula } from './FiguraAula';

// Peças das aulas em passos. Voz de interface (Public Sans), corpo maior que
// o do texto corrido: a tela tem uma ideia só.
const CORPO = 17;

/** Texto da aula: parágrafos separados por linha em branco e **negrito**. */
export function Prosa({ children, cor, tamanho = CORPO }: { children: string; cor?: string; tamanho?: number }) {
  const { paleta, escala } = useTema();
  const corpo = Math.round(tamanho * escala);
  return (
    <View style={{ gap: espaco.s }}>
      {children
        .trim()
        .split(/\n{2,}/)
        .map((p, i) => (
          <Text key={i} style={{ fontFamily: fonte.corpo, fontSize: corpo, lineHeight: Math.round(corpo * 1.45), color: cor ?? paleta.tinta }}>
            {p.split(/(\*\*[^*]+\*\*)/).map((seg, j) =>
              seg.startsWith('**') && seg.endsWith('**') && seg.length > 4 ? (
                <Text key={j} style={{ fontFamily: fonte.corpoBold }}>
                  {seg.slice(2, -2)}
                </Text>
              ) : (
                seg
              ),
            )}
          </Text>
        ))}
    </View>
  );
}

export function TituloDoPasso({ children }: { children: string }) {
  const { paleta, escala } = useTema();
  const t = Math.round(23 * escala);
  return (
    <Text accessibilityRole="header" style={{ fontFamily: fonte.corpoForte, fontSize: t, lineHeight: Math.round(t * 1.22), color: paleta.tinta }}>
      {children}
    </Text>
  );
}

export function BotaoGrande({
  rotulo,
  onPress,
  desligado = false,
  secundario = false,
}: {
  rotulo: string;
  onPress: () => void;
  desligado?: boolean;
  secundario?: boolean;
}) {
  const { paleta, escala } = useTema();
  const fundo = desligado ? paleta.superficie2 : secundario ? 'transparent' : paleta.acento;
  return (
    <Pressionavel
      accessibilityRole="button"
      disabled={desligado}
      onPress={onPress}
      style={{
        minHeight: 50,
        borderRadius: 14,
        paddingHorizontal: espaco.l,
        paddingVertical: espaco.s,
        alignItems: 'center',
        justifyContent: 'center',
        backgroundColor: fundo,
        borderWidth: secundario ? 1.5 : 0,
        borderColor: paleta.linha,
      }}
    >
      <Text
        style={{
          fontFamily: fonte.corpoBold,
          fontSize: Math.round(16 * escala),
          textAlign: 'center',
          color: desligado ? paleta.tinta2 : secundario ? paleta.tinta : paleta.superficie,
        }}
      >
        {rotulo}
      </Text>
    </Pressionavel>
  );
}

/** `cor`: sobre a caixa cinza do retorno, o acento não tem contraste no tema escuro. */
export function LinkDeTexto({ rotulo, onPress, cor }: { rotulo: string; onPress: () => void; cor?: string }) {
  const { paleta, escala } = useTema();
  return (
    <Pressionavel accessibilityRole="button" onPress={onPress} style={{ minHeight: 44, justifyContent: 'center', alignSelf: 'flex-start' }}>
      <Text style={{ fontFamily: fonte.corpoBold, fontSize: Math.round(15 * escala), color: cor ?? paleta.acentoTinta, textDecorationLine: 'underline' }}>{rotulo}</Text>
    </Pressionavel>
  );
}

/** A aula entrega aqui a função que traz um elemento para dentro da tela. */
export const RevelarContext = createContext<(no: View | null) => void>(() => {});

/** Retorno da resposta. "Ainda não" é neutro de propósito: erro é informação. */
export function Retorno({ certo, titulo, children }: { certo: boolean; titulo?: string; children: ReactNode }) {
  const { paleta, escala } = useTema();
  const revelar = useContext(RevelarContext);
  const caixa = useRef<View>(null);
  // O retorno pode nascer abaixo da dobra: a tela vai até ele.
  useEffect(() => revelar(caixa.current), [revelar]);
  return (
    <EntradaAnimada>
      <View
        ref={caixa}
        accessibilityLiveRegion="polite"
        style={{
          borderRadius: 14,
          padding: espaco.l,
          gap: espaco.s,
          backgroundColor: certo ? paleta.okFundo : paleta.superficie2,
          borderLeftWidth: 4,
          borderLeftColor: certo ? paleta.ok : paleta.tinta2,
        }}
      >
        <Text style={{ fontFamily: fonte.corpoForte, fontSize: Math.round(16 * escala), color: certo ? paleta.ok : paleta.tinta }}>
          {titulo ?? (certo ? 'Isso.' : 'Ainda não')}
        </Text>
        {children}
      </View>
    </EntradaAnimada>
  );
}

/** As abas dividem uma linha só quando são poucas (ou só números) e os nomes cabem. */
export function abasEmLinha(nomes: readonly string[], larguraDaTela: number, escala: number): boolean {
  const letras = nomes.reduce((n, s) => n + s.length, 0);
  return (nomes.length <= 3 || nomes.every((n) => n.length <= 2)) && letras * 9.4 * escala + nomes.length * 22 < Math.min(larguraDaTela - 40, 540);
}

/** Abas do passo e da tela: em uma linha, se couberem; senão, em pílulas. */
export function Abas({
  nomes,
  ativa,
  aoEscolher,
  rotulo,
  lidos,
}: {
  nomes: readonly string[];
  ativa: number;
  aoEscolher: (i: number) => void;
  rotulo?: string;
  /** Nome lido em voz alta, quando a aba mostra só um número. */
  lidos?: readonly string[];
}) {
  const { paleta, escala } = useTema();
  const { width } = useWindowDimensions();
  const emLinha = abasEmLinha(nomes, width, escala);
  return (
    <View
      accessibilityRole="tablist"
      accessibilityLabel={rotulo}
      style={
        emLinha
          ? { flexDirection: 'row', backgroundColor: paleta.superficie2, borderRadius: 13, padding: 4 }
          : { flexDirection: 'row', flexWrap: 'wrap', gap: espaco.s }
      }
    >
      {nomes.map((nome, i) => {
        const sim = i === ativa;
        return (
          <Pressionavel
            key={nome}
            accessibilityRole="tab"
            accessibilityLabel={lidos?.[i]}
            aria-selected={sim}
            onPress={() => aoEscolher(i)}
            containerStyle={emLinha ? { flex: 1 } : undefined}
            style={{
              minHeight: 44,
              paddingHorizontal: emLinha ? 6 : 14,
              borderRadius: emLinha ? 10 : 22,
              alignItems: 'center',
              justifyContent: 'center',
              backgroundColor: sim ? (emLinha ? paleta.superficie : paleta.tinta) : emLinha ? 'transparent' : paleta.superficie2,
              borderWidth: emLinha && sim ? 1 : 0,
              borderColor: paleta.linha,
            }}
          >
            <Text
              style={{
                fontFamily: sim ? fonte.corpoBold : fonte.corpoMedio,
                fontSize: Math.round(15 * escala),
                textAlign: 'center',
                color: sim ? (emLinha ? paleta.tinta : paleta.superficie) : paleta.tinta2,
              }}
            >
              {nome}
            </Text>
          </Pressionavel>
        );
      })}
    </View>
  );
}

/** `aviso` desligado: a origem do som sai uma vez só, embaixo do último da lista. */
export function BotaoDeSom({ arquivo, nome, aviso = true }: { arquivo: ChaveDeSom; nome?: string; aviso?: boolean }) {
  const { paleta, escala } = useTema();
  const { tocando, fracao, alternar } = useAusculta(arquivo);
  return (
    <View style={{ borderWidth: 1.5, borderColor: paleta.linha, borderRadius: 14, padding: espaco.m }}>
      <View style={{ flexDirection: 'row', alignItems: 'center', gap: espaco.m }}>
        <Pressionavel
          accessibilityRole="button"
          accessibilityLabel={`${tocando ? 'Pausar' : 'Ouvir'} ${nome ?? 'o som'}`}
          onPress={alternar}
          style={{ width: 48, height: 48, borderRadius: 24, alignItems: 'center', justifyContent: 'center', backgroundColor: paleta.acento }}
        >
          {tocando ? (
            <Pause size={21} color={paleta.superficie} fill={paleta.superficie} />
          ) : (
            <Play size={21} color={paleta.superficie} fill={paleta.superficie} style={{ marginLeft: 3 }} />
          )}
        </Pressionavel>
        <View style={{ flex: 1 }}>
          {nome ? <Text style={{ fontFamily: fonte.corpoBold, fontSize: Math.round(15 * escala), color: paleta.tinta }}>{nome}</Text> : null}
          <View style={{ marginTop: nome ? -4 : -espaco.m }}>
            <Fonocardiograma arquivo={arquivo} fracao={fracao} tocando={tocando} />
          </View>
        </View>
      </View>
      {aviso ? (
        <Text style={{ fontFamily: fonte.corpo, fontSize: tipo.tag + 1, lineHeight: 17, color: paleta.tinta2, marginTop: espaco.s }}>{avisoDoSom(arquivo)}</Text>
      ) : null}
    </View>
  );
}

const DESLIZE_MAXIMO = 10;

/** Toque em um ponto da figura, em frações. Quem estava rolando a tela não conta como toque. */
export function AreaDeToque({ w, h, rotulo, aoTocar }: { w: number; h: number; rotulo: string; aoTocar: (x: number, y: number) => void }) {
  const inicio = useRef({ x: 0, y: 0 });
  const ponto = (e: GestureResponderEvent) => ({ x: e.nativeEvent.locationX, y: e.nativeEvent.locationY });
  return (
    <View
      accessible
      accessibilityLabel={rotulo}
      onStartShouldSetResponder={() => true}
      onResponderGrant={(e) => {
        inicio.current = ponto(e);
      }}
      onResponderRelease={(e) => {
        const p = ponto(e);
        if (Math.hypot(p.x - inicio.current.x, p.y - inicio.current.y) > DESLIZE_MAXIMO) return;
        aoTocar(p.x / w, p.y / h);
      }}
      style={[StyleSheet.absoluteFill, { cursor: 'pointer' }]}
    />
  );
}

/** Figura, ciclo, traçado e som de um passo, na mesma ordem em toda a aula. */
export function VisualDoPasso({
  visual,
  largura,
  alturaMax,
  apagadas,
  sobre,
  nomeDoSom,
  sombra,
}: {
  visual: Visual;
  largura: number;
  alturaMax: number;
  apagadas?: readonly Marca[];
  sobre?: (medida: { w: number; h: number }) => ReactNode;
  nomeDoSom?: string;
  /** Pinta a sístole nos ciclos (padrão: sim). */
  sombra?: boolean;
}) {
  if (!visual.figura && visual.ciclos.length === 0 && visual.tracados.length === 0 && !visual.som) return null;
  // Figura, desenho e som juntos: a figura cede altura para o texto caber na tela.
  const cheio = visual.som !== undefined && visual.ciclos.length + visual.tracados.length > 0;
  return (
    <View style={{ gap: espaco.m }}>
      {visual.figura ? (
        <FiguraAula figura={visual.figura} marcas={visual.marcas} apagadas={apagadas} largura={largura} alturaMax={cheio ? alturaMax * 0.7 : alturaMax}>
          {sobre}
        </FiguraAula>
      ) : null}
      <Ciclos ciclos={visual.ciclos} largura={largura} sobre={visual.figura ? undefined : sobre} sombra={sombra} />
      <Tracados tracados={visual.tracados} largura={largura} sobre={visual.figura ? undefined : sobre} />
      {visual.som ? <BotaoDeSom key={visual.som} arquivo={visual.som} nome={nomeDoSom} /> : null}
    </View>
  );
}
