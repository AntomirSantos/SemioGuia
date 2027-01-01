import { useEffect, useRef, useState } from 'react';
import { Text, View } from 'react-native';
import Svg, { Circle, G, Line, Text as TextoSvg } from 'react-native-svg';
import { useAusculta } from '../audio/useAusculta';
import { avisoDoSom } from '../config/sons';
import type { PassoDe } from '../content/aulaSchema';
import { TRACADOS, TRACADO_DO_SOM, type Ruidos } from '../content/tracados';
import { PAPEL } from '../blocos/Ilustracao';
import { hapticaAcerto, hapticaBatida, hapticaErro } from '../design/feedbackTatil';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte, tipo } from '../design/tokens';
import { ditasAte } from './Escuta';
import { COR_DA_MARCA, FiguraAula } from './FiguraAula';
import { useMedidas } from './medidas';
import { BotaoGrande, LinkDeTexto, Prosa, Retorno, TituloDoPasso } from './pecas';

// O silêncio no estetoscópio: o relógio corre depressa e o aluno decide quando
// escrever "ruídos ausentes". O primeiro ruído demora, como na vida.
type Passo = PassoDe<'escuta'>;
type Ausculta = NonNullable<Passo['ausculta']>;

const TIQUE_MS = 200;
const BASE = 44;
const MARGEM = 14;
/** Alturas dos riscos de um ronco na fita. */
const RISCOS = [12, 26, 20, 28, 15];

/** 100 vira "1 min 40 s". */
export function tempoPorExtenso(segundos: number): string {
  const min = Math.floor(segundos / 60);
  const s = Math.round(segundos % 60);
  if (min === 0) return `${s} s`;
  return s === 0 ? `${min} min` : `${min} min ${s} s`;
}

/** Quando começa cada ronco, contado do começo da escuta. */
function comecosDosRuidos(som: Ausculta['som'], chave: number, fim: number): number[] {
  const curva = TRACADO_DO_SOM[som];
  const forma = curva ? (TRACADOS[curva] as { tipo: string }) : undefined;
  const surtos = forma?.tipo === 'ruidos' ? (forma as Ruidos).surtos.map(([s]) => s) : [0];
  return surtos.map((s) => chave + s).filter((s) => s < fim);
}

/** Uma linha que anda com o relógio: reta no silêncio, riscos no ronco. */
function Fita({ s, fim, fator, ruidos, parou, largura }: { s: number; fim: number; fator: number; ruidos: number[]; parou: number | null; largura: number }) {
  const px = (t: number) => MARGEM + (Math.min(t, fim) / fim) * (largura - 2 * MARGEM);
  const minutos = Array.from({ length: Math.floor((fim * fator) / 60) }, (_, i) => i + 1);
  const xDoAluno = parou === null ? 0 : px(parou);
  return (
    <View style={{ alignSelf: 'center', backgroundColor: PAPEL, borderRadius: 14 }}>
      <Svg width={largura} height={70}>
        <Line x1={MARGEM} y1={BASE} x2={largura - MARGEM} y2={BASE} stroke="#C9D8DB" strokeWidth={1.6} />
        <Line x1={MARGEM} y1={BASE} x2={px(s)} y2={BASE} stroke="#0F4C5C" strokeWidth={2.6} strokeLinecap="round" />
        {ruidos
          .filter((r) => r <= s)
          .flatMap((r) => RISCOS.map((h, i) => <Line key={`${r}-${i}`} x1={px(r) + i * 4} y1={BASE} x2={px(r) + i * 4} y2={BASE - h} stroke="#0F4C5C" strokeWidth={2.4} strokeLinecap="round" />))}
        {minutos.map((m) => (
          <G key={m}>
            <Line x1={px((m * 60) / fator)} y1={BASE} x2={px((m * 60) / fator)} y2={BASE + 6} stroke="#1B2A30" strokeWidth={1.4} />
            <TextoSvg x={Math.min(px((m * 60) / fator), largura - 4)} y={BASE + 19} textAnchor={px((m * 60) / fator) > largura - 26 ? 'end' : 'middle'} fontFamily={fonte.corpoMedio} fontSize={12} fill="#1B2A30">
              {`${m} min`}
            </TextoSvg>
          </G>
        ))}
        {parou !== null ? (
          <G>
            <Line x1={xDoAluno} y1={BASE + 5} x2={xDoAluno} y2={20} stroke={COR_DA_MARCA.alerta} strokeWidth={2.4} />
            <TextoSvg
              x={Math.max(MARGEM, Math.min(largura - MARGEM, xDoAluno))}
              y={14}
              textAnchor={xDoAluno < 40 ? 'start' : xDoAluno > largura - 40 ? 'end' : 'middle'}
              fontFamily={fonte.corpoForte}
              fontSize={13}
              fill={COR_DA_MARCA.alerta}
            >
              Você
            </TextoSvg>
          </G>
        ) : null}
      </Svg>
    </View>
  );
}

export function AuscultaLonga({ passo, ausculta, aoResponder }: { passo: Passo; ausculta: Ausculta; aoResponder: (certoDePrimeira: boolean, tentativas: number) => void }) {
  const { paleta, escala } = useTema();
  const { largura, alturaDaFigura } = useMedidas();
  const { destravar, parar, tocarDoInicio } = useAusculta(ausculta.som);
  const [ouvindo, setOuvindo] = useState(false);
  const [s, setS] = useState(0);
  const [parou, setParou] = useState<number | null>(null);
  const comeco = useRef(0);
  const tocou = useRef(false);

  const { falas, segundos } = passo;
  const { fator } = ausculta;
  const chave = falas.find((f) => f.chave)!;
  const ruidos = comecosDosRuidos(ausculta.som, chave.aos, segundos);

  function terminar(aos: number) {
    parar();
    setOuvindo(false);
    setParou(aos);
    if (aos >= chave.aos) hapticaAcerto();
    else hapticaErro();
    aoResponder(true, 1);
  }

  function comecar() {
    destravar();
    tocou.current = false;
    comeco.current = Date.now();
    setParou(null);
    setS(0);
    setOuvindo(true);
  }

  useEffect(() => {
    if (!ouvindo) return;
    const relogio = setInterval(() => {
      const agora = (Date.now() - comeco.current) / 1000;
      if (agora >= chave.aos && !tocou.current) {
        tocou.current = true;
        hapticaBatida(0.5);
        tocarDoInicio(false);
      }
      if (agora >= segundos) terminar(segundos);
      else setS(agora);
    }, TIQUE_MS);
    return () => clearInterval(relogio);
    // O relógio começa quando a escuta começa.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [ouvindo]);

  const veio = s >= chave.aos;
  const ouviu = parou !== null && parou >= chave.aos;
  const ditas = ditasAte(falas, s);
  const ultima = ditas[ditas.length - 1];

  return (
    <>
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      <Prosa>{passo.texto}</Prosa>
      {parou === null ? (
        <>
          <FiguraAula
            figura={passo.figura!}
            largura={largura}
            alturaMax={Math.round(alturaDaFigura * 0.72)}
            desenho={({ w, h }) => (
              <G>
                <Circle cx={ausculta.x * w} cy={ausculta.y * h} r={17} fill="#33434A" stroke="#FFFFFF" strokeWidth={2.5} />
                <Circle cx={ausculta.x * w} cy={ausculta.y * h} r={11} fill="#B9C6CB" stroke="#7D9099" strokeWidth={1.5} />
              </G>
            )}
          />
          {ouvindo ? (
            <View style={{ gap: espaco.s }}>
              <Fita s={s} fim={segundos} fator={fator} ruidos={ruidos} parou={null} largura={largura} />
              <View style={{ flexDirection: 'row', alignItems: 'baseline', gap: espaco.m }}>
                <Text style={{ minWidth: Math.round(104 * escala), fontFamily: fonte.corpoForte, fontSize: Math.round(20 * escala), color: paleta.tinta }}>{tempoPorExtenso(Math.floor(s) * fator)}</Text>
                <View accessibilityLiveRegion="polite" style={{ flex: 1 }}>
                  <Prosa tamanho={16}>{ultima?.texto ?? ' '}</Prosa>
                </View>
              </View>
            </View>
          ) : null}
          <BotaoGrande
            rotulo={ouvindo ? (veio ? ausculta.depois : ausculta.antes) : ausculta.comecar}
            onPress={() => (ouvindo ? terminar(Math.max(1, Math.floor((Date.now() - comeco.current) / 1000))) : comecar())}
          />
        </>
      ) : (
        <>
          <Fita s={segundos} fim={segundos} fator={fator} ruidos={ruidos} parou={parou} largura={largura} />
          <Retorno certo={ouviu} titulo={ouviu ? `${ausculta.chave} veio com ${tempoPorExtenso(chave.aos * fator)}.` : `${ausculta.desistiu} ${tempoPorExtenso(parou * fator)}.`}>
            <Prosa tamanho={16}>{ouviu ? passo.esperou : passo.interrompeu}</Prosa>
            <Prosa tamanho={16}>{passo.explica}</Prosa>
            <LinkDeTexto cor={paleta.tinta} rotulo="Escutar de novo" onPress={comecar} />
          </Retorno>
          <Text style={{ fontFamily: fonte.corpo, fontSize: Math.round(tipo.small * escala), lineHeight: Math.round(tipo.small * escala * 1.4), color: paleta.tinta2 }}>{avisoDoSom(ausculta.som)}</Text>
        </>
      )}
    </>
  );
}
