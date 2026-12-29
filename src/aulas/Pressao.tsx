import { useEffect, useRef, useState } from 'react';
import { Animated, Text, View } from 'react-native';
import { Hand, Stethoscope, type LucideIcon } from 'lucide-react-native';
import Svg, { Circle, G, Line, Path, Rect, Text as TextoSvg } from 'react-native-svg';
import { useAusculta } from '../audio/useAusculta';
import { AVISO_SOM_SINTETIZADO } from '../config/sons';
import type { PassoDe } from '../content/aulaSchema';
import { PAPEL } from '../blocos/Ilustracao';
import { hapticaAcerto, hapticaBatida, hapticaErro } from '../design/feedbackTatil';
import { useReducedMotion } from '../design/useReducedMotion';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte, tipo } from '../design/tokens';
import { useMedidas } from './medidas';
import { BotaoGrande, LinkDeTexto, Prosa, Retorno, TituloDoPasso } from './pecas';

// Medir a pressão de verdade: segurar para insuflar, soltar devagar, ouvir e
// marcar os dois números. Todo som também acende na tela e vira risco no
// traçado: quem está sem áudio mede do mesmo jeito.
type Medida = PassoDe<'pressao'>;

const SOBE = 46; // mmHg por segundo, com o botão apertado
const DESCE = 4; // um pouco mais depressa que na vida real, para caber na aula
const BATIDA_MS = 800;
const TOLERANCIA = 8; // o próprio método erra isso
const TETO = 230;
const FUNDO = 50;

const TINTA = '#1B2A30';
const AZUL = '#0F4C5C';
const VERDE = '#1D6E37';
const VERMELHO = '#B3261E';

export function temSom(p: number, { sistolica, diastolica, hiato }: Pick<Medida, 'sistolica' | 'diastolica' | 'hiato'>): boolean {
  return p <= sistolica && p >= diastolica && !(hiato && p < hiato.de && p > hiato.ate);
}

export type Veredito = 'certa' | 'curta' | 'hiato' | 'maxima' | 'minima';

/** O que deu errado na medida, na ordem em que a técnica falha. */
export function avaliarMedida(m: Pick<Medida, 'sistolica' | 'diastolica' | 'hiato'>, pico: number, maxima: number, minima: number): Veredito {
  const maximaCerta = Math.abs(maxima - m.sistolica) <= TOLERANCIA;
  const minimaCerta = Math.abs(minima - m.diastolica) <= TOLERANCIA;
  if (maximaCerta && minimaCerta) return 'certa';
  if (pico < m.sistolica) return 'curta';
  if (m.hiato && minima >= m.hiato.ate) return 'hiato';
  return maximaCerta ? 'minima' : 'maxima';
}

function oQueHouve(m: Medida, v: Exclude<Veredito, 'certa'>, pico: number, maxima: number, minima: number): string {
  if (v === 'curta') {
    return `Você insuflou até ${pico}, abaixo da máxima dele. ${m.hiato ? 'O primeiro som que ouviu já era o fim de um trecho mudo.' : 'Quando começou a soltar, o som já estava lá.'}`;
  }
  if (v === 'hiato') return `O som sumiu em ${m.hiato!.de}, mas voltou em ${m.hiato!.ate}. Era um trecho mudo no meio do caminho. Continue ouvindo até o fim.`;
  if (v === 'maxima') return `Você marcou a máxima em ${maxima}. O primeiro som veio em ${m.sistolica}. Marque logo que ouvir a primeira batida.`;
  return `Você marcou a mínima em ${minima}. O último som veio em ${m.diastolica}. Espere o silêncio completo.`;
}

const par = (n: number) => Math.round(n / 2) * 2;

function Manometro({ p, lado }: { p: number; lado: number }) {
  // De 0 a 240, em três quartos de volta.
  const angulo = (v: number) => ((v / 240) * 270 - 225) * (Math.PI / 180);
  const em = (v: number, r: number) => [100 + r * Math.cos(angulo(v)), 100 + r * Math.sin(angulo(v))] as const;
  const [px, py] = em(Math.min(240, p), 68);
  return (
    <View accessible accessibilityRole="image" accessibilityLabel={`Manômetro em ${par(p)} milímetros de mercúrio`} style={{ width: lado, height: lado }}>
      <Svg width={lado} height={lado} viewBox="0 0 200 200">
        <Circle cx={100} cy={100} r={97} fill={PAPEL} stroke={AZUL} strokeWidth={5} />
        {Array.from({ length: 25 }, (_, i) => i * 10).map((v) => {
          const grande = v % 40 === 0;
          const [a, b] = em(v, 88);
          const [c, d] = em(v, grande ? 77 : 82);
          const [e, f] = em(v, 63);
          return (
            <G key={v}>
              <Line x1={a} y1={b} x2={c} y2={d} stroke={TINTA} strokeWidth={grande ? 2.6 : 1.3} />
              {grande ? (
                <TextoSvg x={e} y={f + 4.5} textAnchor="middle" fontFamily={fonte.corpoBold} fontSize={13} fill={TINTA}>
                  {v}
                </TextoSvg>
              ) : null}
            </G>
          );
        })}
        <Line x1={100} y1={100} x2={px} y2={py} stroke={VERMELHO} strokeWidth={3.6} strokeLinecap="round" />
        <Circle cx={100} cy={100} r={7} fill={TINTA} />
        <TextoSvg x={100} y={152} textAnchor="middle" fontFamily={fonte.corpoForte} fontSize={30} fill={TINTA}>
          {par(p)}
        </TextoSvg>
        <TextoSvg x={100} y={168} textAnchor="middle" fontFamily={fonte.corpoMedio} fontSize={11.5} fill={TINTA}>
          mmHg
        </TextoSvg>
      </Svg>
    </View>
  );
}

/** Acende a cada batida que chega. `vez` muda quando uma nova batida vem. */
function Sinal({ Icone, nome, vez, cor }: { Icone: LucideIcon; nome: string; vez: number; cor: string }) {
  const { paleta, escala } = useTema();
  const reduzido = useReducedMotion();
  const brilho = useRef(new Animated.Value(0)).current;
  useEffect(() => {
    if (vez === 0) return;
    brilho.setValue(1);
    Animated.timing(brilho, { toValue: 0, duration: reduzido === false ? 520 : 700, useNativeDriver: false }).start();
  }, [vez, brilho, reduzido]);
  return (
    <View style={{ alignItems: 'center', gap: 4 }}>
      <View style={{ width: 52, height: 52, borderRadius: 26, borderWidth: 2, borderColor: paleta.linha, alignItems: 'center', justifyContent: 'center' }}>
        <Animated.View style={{ position: 'absolute', width: 52, height: 52, borderRadius: 26, backgroundColor: cor, opacity: brilho }} />
        <Icone size={25} color={paleta.tinta} />
      </View>
      <Text style={{ fontFamily: fonte.corpoMedio, fontSize: Math.round(13 * escala), color: paleta.tinta2, textAlign: 'center' }}>{nome}</Text>
    </View>
  );
}

const X = (p: number) => 14 + ((210 - Math.max(FUNDO, Math.min(210, p))) / (210 - FUNDO)) * 312;

/** O caminho da pressão, da esquerda (alta) para a direita (baixa), com um risco por som ouvido. */
function Caminho({ sons, p, largura }: { sons: readonly number[]; p: number | null; largura: number }) {
  return (
    <View accessible accessibilityRole="image" accessibilityLabel={sons.length ? `Sons ouvidos de ${par(sons[0])} até ${par(sons[sons.length - 1])}` : 'Nenhum som ainda'}>
      <Svg width={largura} height={(largura * 46) / 340} viewBox="0 0 340 46">
        <Line x1={X(210)} y1={30} x2={X(FUNDO)} y2={30} stroke="#C9D8DB" strokeWidth={2} />
        {[200, 160, 120, 80].map((v) => (
          <TextoSvg key={v} x={X(v)} y={44} textAnchor="middle" fontFamily={fonte.corpoMedio} fontSize={11} fill={TINTA}>
            {v}
          </TextoSvg>
        ))}
        {sons.map((v) => (
          <Line key={v} x1={X(v)} y1={29} x2={X(v)} y2={8} stroke={AZUL} strokeWidth={3.4} strokeLinecap="round" />
        ))}
        {p !== null ? <Path d={`M${X(p)} 31 l5 8 h-10 Z`} fill={VERMELHO} /> : null}
      </Svg>
    </View>
  );
}

/** O que havia para ouvir, e onde o aluno marcou. */
function Resultado({ m, maxima, minima, largura }: { m: Medida; maxima: number | null; minima: number | null; largura: number }) {
  const { sistolica: s, diastolica: d, hiato } = m;
  const trechos: (readonly [number, number])[] = hiato ? [[s, hiato.de], [hiato.ate, d]] : [[s, d]];
  const seta = (v: number, k: string) => (
    <G key={k}>
      <Path d={`M${X(v)} 30 l6 -9 h-12 Z`} fill={VERMELHO} />
      <TextoSvg x={X(v)} y={16} textAnchor="middle" fontFamily={fonte.corpoForte} fontSize={13} fill={VERMELHO}>
        {v}
      </TextoSvg>
    </G>
  );
  const nome = (v: number, t: string) => (
    <G key={t}>
      <TextoSvg x={X(v)} y={67} textAnchor="middle" fontFamily={fonte.corpoForte} fontSize={14} fill={VERDE}>
        {v}
      </TextoSvg>
      <TextoSvg x={X(v)} y={81} textAnchor="middle" fontFamily={fonte.corpoMedio} fontSize={11.5} fill={VERDE}>
        {t}
      </TextoSvg>
    </G>
  );
  return (
    <View
      accessible
      accessibilityRole="image"
      accessibilityLabel={`Havia som de ${s} a ${d}${hiato ? `, com silêncio de ${hiato.de} a ${hiato.ate}` : ''}.${maxima !== null ? ` Você marcou ${maxima} por ${minima}.` : ''}`}
      style={{ alignSelf: 'center', backgroundColor: PAPEL, borderRadius: 14, padding: 10 }}
    >
      <Svg width={largura} height={(largura * 86) / 340} viewBox="0 0 340 86">
        <Line x1={X(210)} y1={42} x2={X(FUNDO)} y2={42} stroke="#C9D8DB" strokeWidth={2} />
        {trechos.map(([a, b]) => (
          <Rect key={a} x={X(a)} y={33} width={X(b) - X(a)} height={18} rx={4} fill="#CBE5D0" stroke={VERDE} strokeWidth={1.6} />
        ))}
        {hiato ? (
          <>
            <Line x1={X(hiato.de)} y1={42} x2={X(hiato.ate)} y2={42} stroke={VERMELHO} strokeWidth={3} strokeDasharray="3 6" strokeLinecap="round" />
            <TextoSvg x={X((hiato.de + hiato.ate) / 2)} y={67} textAnchor="middle" fontFamily={fonte.corpoBold} fontSize={11.5} fill={VERMELHO}>
              silêncio
            </TextoSvg>
          </>
        ) : null}
        {nome(s, 'máxima')}
        {nome(d, 'mínima')}
        {maxima !== null ? seta(maxima, 'x') : null}
        {minima !== null ? seta(minima, 'n') : null}
      </Svg>
      {maxima !== null ? <Text style={{ fontFamily: fonte.corpoMedio, fontSize: 13, color: VERMELHO, textAlign: 'center' }}>Em vermelho, o que você marcou</Text> : null}
    </View>
  );
}

export function Pressao({ passo, aoResponder }: { passo: Medida; aoResponder: (certoDePrimeira: boolean, tentativas: number) => void }) {
  const { paleta } = useTema();
  const { largura, alturaDaFigura } = useMedidas();
  const nitido = useAusculta('korotkoff');
  const abafado = useAusculta('korotkoff-abafado');
  const [fase, setFase] = useState<'encher' | 'soltar' | 'lida'>('encher');
  const [p, setP] = useState(0);
  const [apertado, setApertado] = useState(false);
  const [pico, setPico] = useState(0);
  const [sons, setSons] = useState<readonly number[]>([]);
  const [punho, setPunho] = useState(0);
  const [maxima, setMaxima] = useState<number | null>(null);
  const [minima, setMinima] = useState<number | null>(null);
  const [erros, setErros] = useState(0);
  const [resolvido, setResolvido] = useState(false);
  const [acabou, setAcabou] = useState(false); // o ar acabou sem marcar
  const agora = useRef({ p: 0, som: 0, ultimo: 0, primeiro: 0, primeiroEm: 0, aperto: 0 });
  agora.current.p = p;
  const teto = passo.para ?? TETO;
  const cheio = p >= teto;
  const largo = Math.min(largura, 440) - 20;

  // Enche enquanto o botão está apertado; esvazia sozinho depois de solto.
  useEffect(() => {
    if (!apertado && fase !== 'soltar') return;
    const passoMs = 40;
    const id = setInterval(() => {
      setP((v) => (fase === 'soltar' ? Math.max(FUNDO, v - (DESCE * passoMs) / 1000) : Math.min(teto, v + (SOBE * passoMs) / 1000)));
    }, passoMs);
    return () => clearInterval(id);
  }, [apertado, fase, teto]);

  // O coração bate o tempo todo; quem chega ao dedo e ao ouvido depende da pressão.
  const ouvindo = fase === 'soltar';
  const comAr = p > 0 && fase !== 'lida';
  useEffect(() => {
    if (!comAr) return;
    const id = setInterval(() => {
      const v = agora.current.p;
      if (passo.palpar && v < passo.sistolica) {
        setPunho((n) => n + 1);
        if (!ouvindo) hapticaBatida(0.4);
      }
      if (ouvindo && temSom(v, passo)) {
        (v - passo.diastolica < 12 ? abafado : nitido).tocarDoInicio(false);
        setSons((q) => [...q, v]);
        const t = Date.now();
        if (!agora.current.primeiro) Object.assign(agora.current, { primeiro: v, primeiroEm: t });
        Object.assign(agora.current, { som: t, ultimo: v });
      }
    }, BATIDA_MS);
    return () => clearInterval(id);
    // Os tocadores são estáveis; a pressão entra pela ref.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [comAr, ouvindo]);

  useEffect(() => {
    if (fase !== 'soltar' || p > FUNDO) return;
    setAcabou(true);
    recomecar();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [fase, p]);

  function recomecar() {
    setFase('encher');
    setP(0);
    setSons([]);
    setMaxima(null);
    setMinima(null);
    Object.assign(agora.current, { som: 0, ultimo: 0, primeiro: 0, primeiroEm: 0 });
  }

  function soltarOAr() {
    // Dentro do toque: o navegador do celular só libera os sons assim.
    nitido.destravar();
    abafado.destravar();
    setAcabou(false);
    setPico(par(p));
    setFase('soltar');
  }

  function resolver(dePrimeira: boolean, tentativas: number) {
    setFase('lida');
    setResolvido(true);
    aoResponder(dePrimeira, tentativas);
  }

  function marcar() {
    const { primeiro, primeiroEm, som, ultimo } = agora.current;
    const t = Date.now();
    if (maxima === null) {
      // Quem marca logo depois da batida quis dizer o valor da batida.
      setMaxima(par(primeiro && t - primeiroEm < 2200 ? primeiro : p));
      return;
    }
    const fim = par(som && t - som < 3000 ? ultimo : p);
    setMinima(fim);
    setFase('lida');
    if (passo.para !== undefined) {
      resolver(true, 1);
      return;
    }
    if (avaliarMedida(passo, pico, maxima, fim) === 'certa') {
      hapticaAcerto();
      resolver(erros === 0, erros + 1);
      return;
    }
    hapticaErro();
    setErros(erros + 1);
  }

  const veredito = maxima !== null && minima !== null ? avaliarMedida(passo, pico, maxima, minima) : null;
  const valor = `${passo.sistolica} por ${passo.diastolica}`;
  return (
    <>
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      <Prosa>{passo.texto}</Prosa>
      {fase === 'lida' ? (
        <Resultado m={passo} maxima={maxima} minima={minima} largura={largo} />
      ) : (
        <>
          <View style={{ flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: espaco.l }}>
            <Manometro p={p} lado={Math.min(200, alturaDaFigura * 0.68)} />
            <View style={{ gap: espaco.m, width: 96 }}>
              {passo.palpar ? <Sinal Icone={Hand} nome="Pulso no punho" vez={punho} cor="#E9A59C" /> : null}
              <Sinal Icone={Stethoscope} nome="Som na artéria" vez={sons.length} cor="#8FC3CF" />
            </View>
          </View>
          <View style={{ alignSelf: 'center', backgroundColor: PAPEL, borderRadius: 14, paddingHorizontal: 10, paddingVertical: 6 }}>
            <Caminho sons={sons} p={fase === 'soltar' ? p : null} largura={largo} />
          </View>
        </>
      )}

      {fase === 'encher' ? (
        <View style={{ gap: espaco.s }}>
          {acabou ? (
            <Prosa tamanho={16} cor={paleta.tinta2}>
              O ar acabou antes de você marcar os dois números. Insufle de novo.
            </Prosa>
          ) : null}
          <BotaoGrande
            secundario={cheio || p >= 100}
            desligado={cheio}
            rotulo={cheio ? 'Pare de insuflar' : 'Segure para insuflar'}
            onPressIn={() => {
              agora.current.aperto = Date.now();
              setApertado(true);
            }}
            onPressOut={() => setApertado(false)}
            // Toque curto, ou leitor de tela: sobe de 20 em 20.
            onPress={() => {
              if (Date.now() - agora.current.aperto < 250 || agora.current.aperto === 0) setP((v) => Math.min(teto, v + 20));
              agora.current.aperto = 0;
              setApertado(false);
            }}
          />
          <BotaoGrande desligado={p < 100 || apertado} rotulo="Soltar o ar devagar" onPress={soltarOAr} />
        </View>
      ) : fase === 'soltar' ? (
        <BotaoGrande rotulo={maxima === null ? 'Ouvi o primeiro som' : `Máxima ${maxima}. Agora: o som sumiu`} onPress={marcar} />
      ) : null}

      {fase === 'lida' && resolvido ? (
        <Retorno certo titulo={passo.para !== undefined && maxima !== null ? `Você anotou ${maxima} por ${minima}. O certo é ${valor}.` : veredito === 'certa' ? `Isso: ${valor}.` : `A medida certa é ${valor}.`}>
          <Prosa tamanho={16}>{passo.explica}</Prosa>
        </Retorno>
      ) : fase === 'lida' && veredito !== null && veredito !== 'certa' ? (
        <>
          <Retorno key={erros} certo={false}>
            <Prosa tamanho={16}>{oQueHouve(passo, veredito, pico, maxima!, minima!)}</Prosa>
          </Retorno>
          <BotaoGrande rotulo="Medir de novo" onPress={recomecar} />
        </>
      ) : null}

      {!resolvido ? (
        <>
          {/* Quem não consegue segurar o botão ou acompanhar o tempo também precisa avançar. */}
          <LinkDeTexto rotulo="Mostrar a medida certa" onPress={() => resolver(false, erros)} />
          <Text style={{ fontFamily: fonte.corpo, fontSize: tipo.tag + 1, lineHeight: 17, color: paleta.tinta2 }}>{AVISO_SOM_SINTETIZADO}</Text>
        </>
      ) : null}
    </>
  );
}
