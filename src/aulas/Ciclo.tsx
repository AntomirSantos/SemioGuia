import type { ReactNode } from 'react';
import { Text, View } from 'react-native';
import Svg, { G, Line, Path, Rect, Text as TextoSvg } from 'react-native-svg';
import type { CicloDesenho } from '../content/aulaSchema';
import { PAPEL } from '../blocos/Ilustracao';
import { fonte } from '../design/tokens';

// O ciclo cardíaco desenhado: B1, o pequeno silêncio, B2, o grande silêncio.
// Cada linha mostra o que entra entre as bulhas (sopro, B3, B4, estalido).
// Cores fixas sobre o papel claro, como nas figuras.
const L = 340;
const B1 = 58;
const B2 = 152;
const FIM = 300;
const TINTA = '#0F4C5C';
const DESTAQUE = '#B3261E';

type Sopro = NonNullable<CicloDesenho['sopro']>;
// Onde cada sopro começa e acaba, e a altura (metade) em cada ponto do trecho.
const SOPROS: Record<Sopro, { de: number; ate: number; altura: (t: number) => number; nome: string }> = {
  ejecao: { de: 68, ate: 142, altura: (t) => 2 + 14 * (1 - Math.abs(2 * t - 1)), nome: 'sopro que sobe e desce, separado de B1 e de B2' },
  regurgitacao: { de: B1, ate: B2, altura: () => 10, nome: 'sopro igual do começo ao fim da sístole, colado em B1 e em B2' },
  aspirativo: { de: B2, ate: 246, altura: (t) => 1 + 14 * (1 - t), nome: 'sopro colado em B2, que vai sumindo na diástole' },
  ruflar: { de: 190, ate: FIM, altura: (t) => (t < 0.6 ? 8 - 5 * (t / 0.6) : 3 + 12 * ((t - 0.6) / 0.4)), nome: 'pausa depois de B2, depois um ruflar com reforço antes de B1' },
  continuo: { de: B1, ate: FIM, altura: (t) => (t < 0.39 ? 5 + 10 * (t / 0.39) : 15 - 10 * ((t - 0.39) / 0.61)), nome: 'sopro que atravessa B2 e não para' },
};

export function descreverCiclo(c: CicloDesenho): string {
  const partes = ['B1'];
  if (c.sopro && c.sopro !== 'aspirativo' && c.sopro !== 'ruflar') partes.push(SOPROS[c.sopro].nome);
  partes.push(c.extras.includes('b2-dividida') ? 'B2 dividida em duas' : 'B2');
  if (c.sopro === 'aspirativo' || c.sopro === 'ruflar') partes.push(SOPROS[c.sopro].nome);
  if (c.extras.includes('estalido')) partes.push('estalido logo depois de B2');
  if (c.extras.includes('b3')) partes.push('B3 no começo da diástole');
  if (c.extras.includes('b4')) partes.push('B4 logo antes de B1');
  return `${c.rotulo ? `${c.rotulo}: ` : ''}${partes.join(', ')}`;
}

function vibracao(de: number, ate: number, meio: number, altura: (t: number) => number): string {
  let d = `M${de} ${meio}`;
  let lado = 1;
  for (let x = de; x <= ate; x += 2.4) {
    d += ` L${x.toFixed(1)} ${(meio + lado * altura((x - de) / (ate - de))).toFixed(1)}`;
    lado = -lado;
  }
  return `${d} L${ate} ${meio}`;
}

function Bulha({ x, meio, altura, cor, nome, largura = 6 }: { x: number; meio: number; altura: number; cor: string; nome?: string; largura?: number }) {
  return (
    <G>
      <Rect x={x - largura / 2} y={meio - altura / 2} width={largura} height={altura} rx={largura / 2} fill={cor} />
      {nome ? (
        <TextoSvg x={x} y={meio + 37} textAnchor="middle" fontFamily={fonte.corpoForte} fontSize={12} fill={cor}>
          {nome}
        </TextoSvg>
      ) : null}
    </G>
  );
}

type Sobreposicao = (medida: { w: number; h: number }) => ReactNode;

/** `sombra` pinta a sístole. A aula tira a sombra enquanto pergunta onde a sístole fica. */
export function LinhaDoCiclo({ ciclo, largura, sobre, sombra = true }: { ciclo: CicloDesenho; largura: number; sobre?: Sobreposicao; sombra?: boolean }) {
  const topo = ciclo.fases ? 18 : 0;
  const altura = topo + 66;
  const meio = topo + 25;
  const dividida = ciclo.extras.includes('b2-dividida');
  const sopro = ciclo.sopro ? SOPROS[ciclo.sopro] : null;
  const h = (altura * largura) / L;
  const desenho = (
    <View accessible accessibilityRole="image" accessibilityLabel={descreverCiclo(ciclo)}>
      {ciclo.rotulo ? (
        <Text style={{ fontFamily: fonte.corpoBold, fontSize: 13, color: TINTA, marginBottom: 2 }}>{ciclo.rotulo}</Text>
      ) : null}
      <Svg width={largura} height={h} viewBox={`0 0 ${L} ${altura}`}>
        {sombra ? <Rect x={B1} y={topo} width={B2 - B1} height={50} rx={6} fill="#E0EDEF" /> : null}
        {ciclo.fases ? (
          <>
            <TextoSvg x={(B1 + B2) / 2} y={12} textAnchor="middle" fontFamily={fonte.corpoBold} fontSize={12} fill={TINTA}>
              Sístole
            </TextoSvg>
            <TextoSvg x={(B2 + FIM) / 2} y={12} textAnchor="middle" fontFamily={fonte.corpoBold} fontSize={12} fill="#54646A">
              Diástole
            </TextoSvg>
          </>
        ) : null}
        <Line x1={6} y1={meio} x2={L - 6} y2={meio} stroke="#B4CBD1" strokeWidth={1.6} />
        {sopro ? <Path d={vibracao(sopro.de, sopro.ate, meio, sopro.altura)} fill="none" stroke="#D8432F" strokeWidth={1.5} strokeLinejoin="round" /> : null}
        {ciclo.sopro === 'continuo' ? (
          <>
            <Path d={vibracao(10, B1, meio, () => 5.5)} fill="none" stroke="#D8432F" strokeWidth={1.5} />
            <Path d={vibracao(FIM, L - 8, meio, (t) => 5 + 4 * t)} fill="none" stroke="#D8432F" strokeWidth={1.5} />
          </>
        ) : null}
        <Bulha x={B1} meio={meio} altura={40} cor={TINTA} nome="B1" />
        {dividida ? (
          <>
            <Bulha x={B2 - 6} meio={meio} altura={34} cor={DESTAQUE} largura={5} />
            <Bulha x={B2 + 8} meio={meio} altura={34} cor={DESTAQUE} largura={5} />
            <TextoSvg x={B2 + 1} y={meio + 37} textAnchor="middle" fontFamily={fonte.corpoForte} fontSize={12} fill={DESTAQUE}>
              B2
            </TextoSvg>
          </>
        ) : (
          <Bulha x={B2} meio={meio} altura={34} cor={TINTA} nome="B2" />
        )}
        <Bulha x={FIM} meio={meio} altura={40} cor={TINTA} nome="B1" />
        {ciclo.extras.includes('estalido') ? <Bulha x={174} meio={meio} altura={24} cor={DESTAQUE} largura={3.5} /> : null}
        {ciclo.extras.includes('b3') ? <Bulha x={190} meio={meio} altura={20} cor={DESTAQUE} nome="B3" /> : null}
        {ciclo.extras.includes('b4') ? (
          <>
            <Bulha x={33} meio={meio} altura={18} cor={DESTAQUE} nome="B4" />
            <Bulha x={274} meio={meio} altura={18} cor={DESTAQUE} nome="B4" />
          </>
        ) : null}
      </Svg>
    </View>
  );
  if (!sobre) return desenho;
  return (
    <View style={{ width: largura, height: h }}>
      {desenho}
      {sobre({ w: largura, h })}
    </View>
  );
}

export function Ciclos({ ciclos, largura, sobre, sombra }: { ciclos: readonly CicloDesenho[]; largura: number; sobre?: Sobreposicao; sombra?: boolean }) {
  if (ciclos.length === 0) return null;
  const dentro = Math.min(largura, 440) - 24;
  return (
    <View style={{ alignSelf: 'center', backgroundColor: PAPEL, borderRadius: 14, padding: 12, gap: 8 }}>
      {ciclos.map((c, i) => (
        <LinhaDoCiclo key={i} ciclo={c} largura={dentro} sobre={sobre} sombra={sombra} />
      ))}
    </View>
  );
}
