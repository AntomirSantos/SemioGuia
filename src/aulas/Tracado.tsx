import type { ReactNode } from 'react';
import { Text, View } from 'react-native';
import Svg, { G, Line, Path, Text as TextoSvg } from 'react-native-svg';
import type { TracadoDesenho } from '../content/aulaSchema';
import { TRACADOS, pontosDaNota, type Fase, type Folego, type NomeDoTracado, type Nota } from '../content/tracados';
import { PAPEL } from '../blocos/Ilustracao';
import { fonte } from '../design/tokens';

// Cores fixas sobre o papel claro, as mesmas da prancha dos sons normais:
// inspiração azul-petróleo, expiração coral. O que se soma vai em tinta escura.
const L = 340;
const TINTA = '#0F4C5C';
const CORAL = '#E4604F';
const CORAL_TEXTO = '#A83A2C';
const ESCURO = '#1B2A30';
const BASE = 48;
const TETO = 42;

const descrever = (curva: NomeDoTracado, rotulo?: string) => `${rotulo ? `${rotulo}: ` : ''}${TRACADOS[curva].descricao}`;

function DesenhoDaNota({ nota }: { nota: Nota }) {
  const x0 = 26;
  const d = pontosDaNota(nota)
    .map(([x, y], i) => `${i ? 'L' : 'M'}${(x0 + x * (L - x0 - 14)).toFixed(1)} ${(30 - y * 26).toFixed(1)}`)
    .join(' ');
  return (
    <G>
      <Line x1={8} y1={30} x2={L - 8} y2={30} stroke="#C9D8DB" strokeWidth={1.4} />
      {/* O golpe: é dele que a vibração nasce. */}
      <Path d={`M${x0} 6 L${x0 + 5} 15 L${x0 - 5} 15 Z`} fill={ESCURO} transform={`rotate(180 ${x0} 10.5)`} />
      <Path d={d} fill="none" stroke={TINTA} strokeWidth={2} strokeLinejoin="round" />
    </G>
  );
}

const px = (t: number) => t * L;
/** Altura da corcova no ponto `t` da fase: elipse, como na prancha do guia. */
const alturaEm = ([de, ate, h]: Fase, t: number) => h * TETO * Math.sqrt(Math.max(0, 1 - ((2 * (t - de)) / (ate - de) - 1) ** 2));

function Corcova({ fase, cor, fundo }: { fase: Fase; cor: string; fundo: string }) {
  const [de, ate, h] = fase;
  if (h === 0) return <Line x1={px(de)} y1={BASE} x2={px(ate)} y2={BASE} stroke={cor} strokeWidth={2.6} strokeDasharray="2 6" strokeLinecap="round" />;
  const rx = px(ate - de) / 2;
  return <Path d={`M${px(de)} ${BASE} A${rx} ${h * TETO} 0 0 1 ${px(ate)} ${BASE} Z`} fill={fundo} stroke={cor} strokeWidth={2.4} strokeLinejoin="round" />;
}

function ondulado(de: number, ate: number, meio: (t: number) => number, passo: number, altura: number): string {
  let d = `M${px(de).toFixed(1)} ${meio(de).toFixed(1)}`;
  let lado = -1;
  for (let x = px(de); x + passo <= px(ate); x += passo) {
    const y = meio((x + passo) / L);
    d += ` Q${(x + passo / 2).toFixed(1)} ${(meio((x + passo / 2) / L) + lado * altura).toFixed(1)} ${(x + passo).toFixed(1)} ${y.toFixed(1)}`;
    lado = -lado;
  }
  return d;
}

function DesenhoDoFolego({ f, fases }: { f: Folego; fases: boolean }) {
  const faseDe = (t: number): Fase => (t < f.insp[1] ? f.insp : f.exp);
  // O que se soma ao som fica na metade da altura da corcova.
  const meio = (t: number) => BASE - alturaEm(faseDe(t), t) * 0.55;
  const rotulo = (fase: Fase, nome: string, cor: string) => (
    <TextoSvg x={px((fase[0] + fase[1]) / 2)} y={BASE + 15} textAnchor="middle" fontFamily={fonte.corpoBold} fontSize={12} fill={cor}>
      {nome}
    </TextoSvg>
  );
  return (
    <G>
      <Line x1={8} y1={BASE} x2={L - 8} y2={BASE} stroke="#C9D8DB" strokeWidth={1.4} />
      <Corcova fase={f.insp} cor={TINTA} fundo="#DCEBEE" />
      <Corcova fase={f.exp} cor={CORAL} fundo="#FFE1DC" />
      {f.estalos?.map((t) => (
        <Line key={t} x1={px(t)} y1={BASE - 3} x2={px(t)} y2={BASE - (f.grossos ? 22 : 17)} stroke={ESCURO} strokeWidth={f.grossos ? 5 : 2.2} strokeLinecap="round" />
      ))}
      {f.canto ? <Path d={ondulado(f.canto.de, f.canto.ate, meio, f.canto.agudo ? 6 : 15, f.canto.agudo ? 7 : 11)} fill="none" stroke={ESCURO} strokeWidth={2.4} strokeLinecap="round" /> : null}
      {f.rangido?.map(([de, ate]) => (
        <Path
          key={de}
          d={Array.from({ length: Math.round((ate - de) * 60) + 1 }, (_, i) => {
            const t = de + (i * (ate - de)) / Math.round((ate - de) * 60);
            return `${i ? 'L' : 'M'}${px(t).toFixed(1)} ${(meio(t) + (i % 2 ? 6 : -6) * (0.6 + 0.4 * ((i * 7) % 3))).toFixed(1)}`;
          }).join(' ')}
          fill="none"
          stroke={ESCURO}
          strokeWidth={2.2}
          strokeLinejoin="bevel"
        />
      ))}
      {fases ? (
        <>
          {rotulo(f.insp, 'Inspira', TINTA)}
          {rotulo(f.exp, 'Expira', CORAL_TEXTO)}
        </>
      ) : null}
    </G>
  );
}

type Sobreposicao = (medida: { w: number; h: number }) => ReactNode;

export function LinhaDoTracado({ tracado, largura, sobre }: { tracado: TracadoDesenho; largura: number; sobre?: Sobreposicao }) {
  const forma = TRACADOS[tracado.curva];
  const altura = forma.tipo === 'nota' ? 60 : tracado.fases ? 68 : 56;
  const h = (altura * largura) / L;
  return (
    <View>
      {tracado.rotulo ? <Text style={{ fontFamily: fonte.corpoBold, fontSize: 13, color: TINTA, marginBottom: 2 }}>{tracado.rotulo}</Text> : null}
      <View accessible={!sobre} accessibilityRole="image" accessibilityLabel={descrever(tracado.curva, tracado.rotulo)} style={{ width: largura, height: h }}>
        <Svg width={largura} height={h} viewBox={`0 0 ${L} ${altura}`}>
          {forma.tipo === 'nota' ? <DesenhoDaNota nota={forma} /> : <DesenhoDoFolego f={forma} fases={tracado.fases} />}
        </Svg>
        {sobre?.({ w: largura, h })}
      </View>
    </View>
  );
}

export function Tracados({ tracados, largura, sobre }: { tracados: readonly TracadoDesenho[]; largura: number; sobre?: Sobreposicao }) {
  if (tracados.length === 0) return null;
  const dentro = Math.min(largura, 440) - 24;
  return (
    <View style={{ alignSelf: 'center', backgroundColor: PAPEL, borderRadius: 14, padding: 12, gap: 10 }}>
      {tracados.map((t, i) => (
        <LinhaDoTracado key={i} tracado={t} largura={dentro} sobre={sobre} />
      ))}
    </View>
  );
}
