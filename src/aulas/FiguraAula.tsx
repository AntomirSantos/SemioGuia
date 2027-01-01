import type { ReactNode } from 'react';
import { StyleSheet, Text, View } from 'react-native';
import { Image } from 'expo-image';
import Svg, { Circle, G, Line, Polyline, Text as TextoSvg } from 'react-native-svg';
import type { CorDeMarca, Marca } from '../content/aulaSchema';
import { FIGURAS_DE_AULA } from '../content/figurasDeAula';
import { PAPEL } from '../blocos/Ilustracao';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte, tipo } from '../design/tokens';
import { ANGULO_ESTERNAL, TRAJETO_DA_JUGULAR, alturaDoNivel, trechoCheio } from './jugular';
import { caber, useTransicao } from './medidas';

// Cores das marcas: fixas, porque a figura fica no papel claro nos dois temas.
export const COR_DA_MARCA: Record<CorDeMarca, string> = {
  ok: '#1D6E37',
  alerta: '#B3261E',
  azul: '#1F5F99',
  neutra: '#33434A',
};

function Ponto({ marca, w, h }: { marca: Extract<Marca, { forma: 'ponto' }>; w: number; h: number }) {
  const [x, y] = useTransicao([marca.x, marca.y]);
  const cor = COR_DA_MARCA[marca.cor];
  return (
    <G>
      <Circle cx={x * w} cy={y * h} r={12} fill="#FFFFFF" fillOpacity={0.9} />
      <Circle cx={x * w} cy={y * h} r={11} fill="none" stroke={cor} strokeWidth={3} />
      <Circle cx={x * w} cy={y * h} r={4.5} fill={cor} />
    </G>
  );
}

function Letra({ marca, w, h, apagada }: { marca: Extract<Marca, { forma: 'letra' }>; w: number; h: number; apagada?: boolean }) {
  const [x, y] = useTransicao([marca.x, marca.y]);
  const cor = COR_DA_MARCA[marca.cor];
  return (
    <G>
      <Circle cx={x * w} cy={y * h} r={apagada ? 11 : 14} fill={apagada ? '#FFFFFF' : cor} stroke={apagada ? cor : '#FFFFFF'} strokeWidth={2} />
      <TextoSvg
        x={x * w}
        y={y * h + (apagada ? 4.5 : 5)}
        textAnchor="middle"
        fontFamily={fonte.corpoForte}
        fontSize={apagada ? 12.5 : 14}
        fill={apagada ? cor : '#FFFFFF'}
      >
        {marca.texto}
      </TextoSvg>
    </G>
  );
}

function Linha({ marca, w, h }: { marca: Extract<Marca, { forma: 'linha' }>; w: number; h: number }) {
  const reta = { x1: marca.x1 * w, y1: marca.y1 * h, x2: marca.x2 * w, y2: marca.y2 * h };
  return (
    <G>
      <Line {...reta} stroke="#FFFFFF" strokeOpacity={0.85} strokeWidth={5} />
      <Line {...reta} stroke={COR_DA_MARCA[marca.cor]} strokeWidth={2.4} strokeDasharray="7 5" />
    </G>
  );
}

const VEIA_CHEIA = '#2B66A3';
const VEIA_VAZIA = '#EBC3B6';

/** A coluna de sangue na jugular: enche até `nivel` centímetros acima do ângulo esternal. */
export function DesenhoDaColuna({ nivel, w, h }: { nivel: number; w: number; h: number }) {
  const y = alturaDoNivel(nivel);
  const cheio = trechoCheio(y);
  const [topoX] = cheio[cheio.length - 1];
  const pontos = (ps: readonly (readonly [number, number])[]) => ps.map(([a, b]) => `${a * w},${b * h}`).join(' ');
  const regua = (ANGULO_ESTERNAL.x + 0.03) * w;
  const angulo = ANGULO_ESTERNAL.y * h;
  return (
    <G>
      <Polyline points={pontos(TRAJETO_DA_JUGULAR)} fill="none" stroke={VEIA_VAZIA} strokeWidth={w * 0.021} strokeLinecap="round" strokeLinejoin="round" />
      <Polyline points={pontos(cheio)} fill="none" stroke={VEIA_CHEIA} strokeWidth={w * 0.021} strokeLinecap="round" strokeLinejoin="round" />
      <Line x1={topoX * w} y1={y * h} x2={regua + 6} y2={y * h} stroke="#FFFFFF" strokeOpacity={0.85} strokeWidth={4.5} />
      <Line x1={topoX * w} y1={y * h} x2={regua + 6} y2={y * h} stroke={VEIA_CHEIA} strokeWidth={2} strokeDasharray="6 4" />
      <Line x1={regua} y1={y * h} x2={regua} y2={angulo} stroke="#FFFFFF" strokeOpacity={0.9} strokeWidth={6} />
      <Line x1={regua} y1={y * h} x2={regua} y2={angulo} stroke={COR_DA_MARCA.alerta} strokeWidth={3} />
      <Line x1={ANGULO_ESTERNAL.x * w} y1={angulo} x2={regua + 6} y2={angulo} stroke={COR_DA_MARCA.alerta} strokeWidth={2} />
      <Circle cx={ANGULO_ESTERNAL.x * w} cy={angulo} r={4} fill={COR_DA_MARCA.alerta} stroke="#FFFFFF" strokeWidth={1.5} />
    </G>
  );
}

function Coluna({ marca, w, h }: { marca: Extract<Marca, { forma: 'coluna' }>; w: number; h: number }) {
  const [nivel] = useTransicao([marca.nivel], 600);
  return <DesenhoDaColuna nivel={nivel} w={w} h={h} />;
}

function Simbolo({ marca }: { marca: Marca }) {
  if (marca.forma === 'coluna') return <View style={{ width: 18, height: 7, borderRadius: 4, backgroundColor: VEIA_CHEIA }} />;
  const cor = COR_DA_MARCA[marca.cor];
  if (marca.forma === 'linha') return <View style={{ width: 20, borderTopWidth: 2.5, borderStyle: 'dashed', borderColor: cor }} />;
  if (marca.forma === 'ponto') {
    return (
      <View style={{ width: 16, height: 16, borderRadius: 8, borderWidth: 2.5, borderColor: cor, alignItems: 'center', justifyContent: 'center' }}>
        <View style={{ width: 5, height: 5, borderRadius: 3, backgroundColor: cor }} />
      </View>
    );
  }
  return (
    <View style={{ minWidth: 20, height: 20, borderRadius: 10, backgroundColor: cor, alignItems: 'center', justifyContent: 'center' }}>
      <Text style={{ fontFamily: fonte.corpoForte, fontSize: 11.5, color: '#FFFFFF' }}>{marca.texto}</Text>
    </View>
  );
}

/** Os nomes ficam aqui, embaixo da figura, para nunca tapar o desenho. */
export function LegendaDasMarcas({ marcas }: { marcas: readonly Marca[] }) {
  const { escala } = useTema();
  const comNome = marcas.filter((m) => m.rotulo);
  if (comNome.length === 0) return null;
  return (
    <View style={{ flexDirection: 'row', flexWrap: 'wrap', justifyContent: 'center', columnGap: espaco.l, rowGap: 6, marginTop: espaco.s }}>
      {comNome.map((m, i) => (
        <View key={i} style={{ flexDirection: 'row', alignItems: 'center', gap: 6, flexShrink: 1, backgroundColor: PAPEL, borderRadius: 999, paddingVertical: 3, paddingLeft: 6, paddingRight: 10 }}>
          <Simbolo marca={m} />
          <Text style={{ flexShrink: 1, fontFamily: fonte.corpoMedio, fontSize: Math.round(tipo.small * escala), color: COR_DA_MARCA.neutra }}>{m.rotulo}</Text>
        </View>
      ))}
    </View>
  );
}

export function FiguraAula({
  figura,
  marcas = [],
  apagadas = [],
  largura,
  alturaMax,
  desenho,
  camadas,
  children,
}: {
  figura: string;
  marcas?: readonly Marca[];
  /** Marcas de outros estados, desenhadas mais claras. */
  apagadas?: readonly Marca[];
  largura: number;
  alturaMax: number;
  /** Desenho próprio por cima da figura (a coluna que se move, o dedo que palpa). */
  desenho?: (medida: { w: number; h: number }) => ReactNode;
  /** Outras imagens no mesmo lugar, por baixo das marcas (os quadros de um filme). */
  camadas?: (medida: { w: number; h: number }) => ReactNode;
  /** Área de toque, por cima de tudo. */
  children?: (medida: { w: number; h: number }) => ReactNode;
}) {
  const { fonte: origem, razao, descricao } = FIGURAS_DE_AULA[figura];
  const { w, h } = caber(razao, largura, alturaMax);
  return (
    <View style={{ alignItems: 'center' }}>
      <View style={{ width: w, height: h, backgroundColor: PAPEL, borderRadius: 14, overflow: 'hidden' }}>
        <Image source={origem} contentFit="contain" accessible accessibilityLabel={descricao} style={{ width: w, height: h }} />
        {camadas?.({ w, h })}
        <View style={[StyleSheet.absoluteFill, { pointerEvents: 'none' }]}>
          <Svg width={w} height={h}>
            {apagadas.map((m, i) => (m.forma === 'letra' ? <Letra key={`a${i}`} marca={m} w={w} h={h} apagada /> : null))}
            {marcas.map((m, i) => {
              if (m.forma === 'coluna') return <Coluna key={i} marca={m} w={w} h={h} />;
              if (m.forma === 'linha') return <Linha key={i} marca={m} w={w} h={h} />;
              if (m.forma === 'letra') return <Letra key={i} marca={m} w={w} h={h} />;
              return <Ponto key={i} marca={m} w={w} h={h} />;
            })}
            {desenho?.({ w, h })}
          </Svg>
        </View>
        {children?.({ w, h })}
      </View>
      <LegendaDasMarcas marcas={marcas} />
    </View>
  );
}
