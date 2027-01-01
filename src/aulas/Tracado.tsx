import type { ReactNode } from 'react';
import { Text, View } from 'react-native';
import Svg, { Circle, G, Line, Path, Rect, Text as TextoSvg } from 'react-native-svg';
import type { TracadoDesenho } from '../content/aulaSchema';
import { TRACADOS, enchimento, pontosDaNota, pontosDoPulso, type Fase, type Febre, type Folego, type NomeDoTracado, type Nota, type Pulso, type Respiracao, type Ruidos } from '../content/tracados';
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
const LINHA = '#C9D8DB';
const VERMELHO = '#B3261E';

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

/** Desenho vivo: pinta até `ate`. O resto fica claro, ou escondido enquanto ninguém o sentiu. */
export interface Momento {
  ate: number;
  resto: boolean;
}

const caminho = (ps: readonly (readonly [number, number])[]) => ps.map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)} ${y.toFixed(1)}`).join(' ');

function LinhaViva({ pontos, cor, momento }: { pontos: readonly (readonly [number, number])[]; cor: string; momento?: Momento }) {
  const traco = { fill: 'none', stroke: cor, strokeWidth: 2.4, strokeLinejoin: 'round' as const, strokeLinecap: 'round' as const };
  if (!momento) return <Path d={caminho(pontos)} {...traco} />;
  const feitos = pontos.slice(0, Math.max(1, Math.ceil(momento.ate * pontos.length)));
  const [x, y] = feitos[feitos.length - 1];
  return (
    <G>
      {momento.resto ? <Path d={caminho(pontos)} {...traco} strokeOpacity={0.25} /> : null}
      <Path d={caminho(feitos)} {...traco} />
      <Circle cx={x} cy={y} r={4.5} fill={cor} />
    </G>
  );
}

const CHAO = 50;

function DesenhoDoPulso({ p, momento }: { p: Pulso; momento?: Momento }) {
  const x0 = 12;
  const px = (t: number) => x0 + t * (L - 2 * x0);
  const visto = (t: number) => !momento || momento.resto || t <= momento.ate;
  return (
    <G>
      {p.inspira?.filter(([de]) => visto(de)).map(([de, ate]) => (
        <G key={de}>
          <Rect x={px(de)} y={4} width={px(ate) - px(de)} height={CHAO - 4} fill="#DCEBEE" />
          <TextoSvg x={px((de + ate) / 2)} y={CHAO + 17} textAnchor="middle" fontFamily={fonte.corpoBold} fontSize={12} fill={TINTA}>
            Inspira
          </TextoSvg>
        </G>
      ))}
      <Line x1={8} y1={CHAO} x2={L - 8} y2={CHAO} stroke={LINHA} strokeWidth={1.4} />
      {p.forma === 'bulha' ? (
        p.ondas.map(([t, h]) => <Line key={t} x1={px(t) + 3} y1={CHAO - 2} x2={px(t) + 3} y2={CHAO - h * 38} stroke={ESCURO} strokeWidth={4.5} strokeLinecap="round" />)
      ) : (
        <LinhaViva pontos={pontosDoPulso(p).map(([t, y]) => [px(t), CHAO - y * 42] as const)} cor={VERMELHO} momento={momento} />
      )}
      {/* O compasso: um ponto por batida; vazado, a que não chegou. */}
      {p.inspira
        ? null
        : p.ondas.map(([t, h]) =>
            visto(t) ? (
              h > 0 ? (
                <Circle key={t} cx={px(t) + 3} cy={CHAO + 10} r={3} fill={ESCURO} />
              ) : (
                <Circle key={t} cx={px(t) + 3} cy={CHAO + 10} r={4} fill="none" stroke={VERMELHO} strokeWidth={2} />
              )
            ) : null,
          )}
    </G>
  );
}

function DesenhoDaRespiracao({ r, momento }: { r: Respiracao; momento?: Momento }) {
  const x0 = 12;
  const px = (t: number) => x0 + t * (L - 2 * x0);
  const pontos = Array.from({ length: 361 }, (_, i) => [px(i / 360), CHAO - enchimento(r, i / 360) * 42] as const);
  // Pausa de mais de 3 segundos é apneia: vai em vermelho, como na prancha do guia.
  const bordas = [0, ...r.incursoes.flatMap(([de, ate]) => [de, ate]), 1];
  const pausas = Array.from({ length: bordas.length / 2 }, (_, i) => [bordas[2 * i], bordas[2 * i + 1]] as const).filter(([de, ate]) => (ate - de) * r.segundos > 3);
  return (
    <G>
      <Line x1={8} y1={CHAO} x2={L - 8} y2={CHAO} stroke={LINHA} strokeWidth={1.4} />
      <LinhaViva pontos={pontos} cor={TINTA} momento={momento} />
      {pausas.map(([de, ate]) =>
        !momento || momento.resto || momento.ate >= ate ? (
          <G key={de}>
            <Line x1={px(de) + 2} y1={CHAO} x2={px(ate) - 2} y2={CHAO} stroke={VERMELHO} strokeWidth={4} strokeLinecap="round" />
            {px(ate) - px(de) > 48 ? (
              <TextoSvg x={px((de + ate) / 2)} y={CHAO + 16} textAnchor="middle" fontFamily={fonte.corpoBold} fontSize={12} fill={VERMELHO}>
                Apneia
              </TextoSvg>
            ) : null}
          </G>
        ) : null,
      )}
    </G>
  );
}

function DesenhoDaFebre({ f }: { f: Febre }) {
  const [x0, x1] = [40, L - 10];
  const px = (t: number) => x0 + t * (x1 - x0);
  const py = (grau: number) => 10 + ((40.2 - grau) / (40.2 - 36)) * 84;
  const pontos = f.graus.map((g, i) => [px(i / (f.graus.length - 1)), py(g)] as const);
  return (
    <G>
      {Array.from({ length: f.dias }, (_, d) => (
        <G key={d}>
          <Line x1={px(d / f.dias)} y1={6} x2={px(d / f.dias)} y2={96} stroke={LINHA} strokeWidth={1.2} />
          <TextoSvg x={px((d + 0.5) / f.dias)} y={112} textAnchor="middle" fontFamily={fonte.corpoMedio} fontSize={12} fill={ESCURO}>
            {`Dia ${d + 1}`}
          </TextoSvg>
        </G>
      ))}
      <Line x1={x0} y1={py(37)} x2={x1} y2={py(37)} stroke={TINTA} strokeWidth={1.8} strokeDasharray="6 5" />
      {[37, 38, 39, 40].map((g) => (
        <TextoSvg key={g} x={x0 - 7} y={py(g) + 4} textAnchor="end" fontFamily={g === 37 ? fonte.corpoForte : fonte.corpoMedio} fontSize={12} fill={g === 37 ? TINTA : ESCURO}>
          {`${g}°`}
        </TextoSvg>
      ))}
      <Path d={caminho(pontos)} fill="none" stroke={CORAL} strokeWidth={2.6} strokeLinejoin="round" />
      {pontos.map(([x, y]) => (
        <Circle key={x} cx={x} cy={y} r={3} fill={CORAL_TEXTO} />
      ))}
    </G>
  );
}

/** Cada ronco é um feixe de riscos; o pingo é um risco fino com uma gota. O chão marca os segundos. */
function DesenhoDosRuidos({ r, fases }: { r: Ruidos; fases: boolean }) {
  const x0 = 10;
  const px = (s: number) => x0 + (s / r.segundos) * (L - 2 * x0);
  return (
    <G>
      <Line x1={8} y1={BASE} x2={L - 8} y2={BASE} stroke={r.surtos.length === 0 ? TINTA : LINHA} strokeWidth={r.surtos.length === 0 ? 2.4 : 1.4} />
      {r.surtos.flatMap(([inicio, duracao, forca]) => {
        const n = Math.max(6, Math.round((px(inicio + duracao) - px(inicio)) / 5));
        return Array.from({ length: n + 1 }, (_, i) => {
          const u = i / n;
          const corpo = r.cresce ? 0.18 + 0.82 * u : Math.sin(Math.PI * (0.12 + 0.76 * u));
          const h = 4 + forca * 38 * corpo * (0.62 + 0.38 * ((i * 5) % 7) * (1 / 6));
          const x = px(inicio + u * duracao);
          return <Line key={`${inicio}-${i}`} x1={x} y1={BASE} x2={x} y2={BASE - h} stroke={TINTA} strokeWidth={2.4} strokeLinecap="round" />;
        });
      })}
      {r.pingos?.map((s) => (
        <G key={s}>
          <Line x1={px(s)} y1={BASE} x2={px(s)} y2={BASE - 30} stroke={CORAL} strokeWidth={2} strokeLinecap="round" />
          <Circle cx={px(s)} cy={BASE - 33} r={3.6} fill={CORAL} />
        </G>
      ))}
      {fases
        ? Array.from({ length: Math.floor(r.segundos / 5) }, (_, i) => (i + 1) * 5).map((s) => (
            <G key={s}>
              <Line x1={px(s)} y1={BASE} x2={px(s)} y2={BASE + 5} stroke={ESCURO} strokeWidth={1.4} />
              <TextoSvg x={px(s)} y={BASE + 17} textAnchor="middle" fontFamily={fonte.corpoMedio} fontSize={12} fill={ESCURO}>
                {`${s} s`}
              </TextoSvg>
            </G>
          ))
        : null}
    </G>
  );
}

const ALTURA = { nota: 60, folego: 68, pulso: 70, respiracao: 70, febre: 118, ruidos: 68 } as const;

type Sobreposicao = (medida: { w: number; h: number }) => ReactNode;

export function LinhaDoTracado({ tracado, largura, sobre, momento }: { tracado: TracadoDesenho; largura: number; sobre?: Sobreposicao; momento?: Momento }) {
  const forma: Nota | Folego | Pulso | Respiracao | Febre | Ruidos = TRACADOS[tracado.curva];
  const altura = (forma.tipo === 'folego' || forma.tipo === 'ruidos') && !tracado.fases ? 56 : ALTURA[forma.tipo];
  const h = (altura * largura) / L;
  // Antes de o dedo encostar não há o que ver, nem o que ler.
  const escondido = momento !== undefined && !momento.resto && momento.ate === 0;
  return (
    <View>
      {tracado.rotulo ? <Text style={{ fontFamily: fonte.corpoBold, fontSize: 13, color: TINTA, marginBottom: 2 }}>{tracado.rotulo}</Text> : null}
      <View accessible={!sobre && !escondido} accessibilityRole="image" accessibilityLabel={escondido ? undefined : descrever(tracado.curva, tracado.rotulo)} style={{ width: largura, height: h }}>
        <Svg width={largura} height={h} viewBox={`0 0 ${L} ${altura}`}>
          {forma.tipo === 'nota' ? <DesenhoDaNota nota={forma} /> : null}
          {forma.tipo === 'folego' ? <DesenhoDoFolego f={forma} fases={tracado.fases} /> : null}
          {forma.tipo === 'pulso' ? <DesenhoDoPulso p={forma} momento={momento} /> : null}
          {forma.tipo === 'respiracao' ? <DesenhoDaRespiracao r={forma} momento={momento} /> : null}
          {forma.tipo === 'febre' ? <DesenhoDaFebre f={forma} /> : null}
          {forma.tipo === 'ruidos' ? <DesenhoDosRuidos r={forma} fases={tracado.fases} /> : null}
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
