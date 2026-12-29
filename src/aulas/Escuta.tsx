import { useEffect, useRef, useState } from 'react';
import { Text, View } from 'react-native';
import type { PassoDe } from '../content/aulaSchema';
import { hapticaAcerto, hapticaErro } from '../design/feedbackTatil';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte } from '../design/tokens';
import { Balao, TextoDaFala, partesDaFala } from './Conversa';
import { FiguraAula } from './FiguraAula';
import { useMedidas } from './medidas';
import { BotaoGrande, LinkDeTexto, Prosa, Retorno, TituloDoPasso } from './pecas';

// O paciente fala, e o aluno decide quando interromper. O relógio só aparece
// no fim: na consulta ninguém o vê, e é essa a experiência.
type Escuta = PassoDe<'escuta'>;
type Fala = Escuta['falas'][number];

const TIQUE_MS = 200;
const JANELA = 268; // altura fixa: o botão não sai do lugar enquanto a conversa cresce

/** O que já foi dito até o instante `s`. */
export function ditasAte(falas: readonly Fala[], s: number): Fala[] {
  return falas.filter((f) => f.aos <= s);
}

const soGesto = (f: Fala) => partesDaFala(f.texto).every((p) => p.gesto);

function Tempos({ linhas, total }: { linhas: { nome: string; s: number; cor: string }[]; total: number }) {
  const { paleta, escala } = useTema();
  const corpo = Math.round(14 * escala);
  return (
    <View style={{ gap: espaco.s }}>
      {linhas.map((l) => (
        <View key={l.nome} accessible accessibilityLabel={`${l.nome}: ${l.s} segundos`}>
          <View style={{ flexDirection: 'row', justifyContent: 'space-between', gap: espaco.s, marginBottom: 3 }}>
            <Text style={{ flex: 1, fontFamily: fonte.corpoMedio, fontSize: corpo, color: paleta.tinta }}>{l.nome}</Text>
            <Text style={{ fontFamily: fonte.corpoBold, fontSize: corpo, color: paleta.tinta }}>{`${l.s} s`}</Text>
          </View>
          <View style={{ height: 10, borderRadius: 5, backgroundColor: paleta.superficie, overflow: 'hidden' }}>
            <View style={{ width: `${Math.min(100, (l.s / total) * 100)}%`, height: 10, borderRadius: 5, backgroundColor: l.cor }} />
          </View>
        </View>
      ))}
    </View>
  );
}

export function Escuta({ passo, aoResponder }: { passo: Escuta; aoResponder: (certoDePrimeira: boolean, tentativas: number) => void }) {
  const { paleta, escala } = useTema();
  const { largura, alturaDaFigura } = useMedidas();
  const [ouvindo, setOuvindo] = useState(false);
  const [s, setS] = useState(0);
  const [parou, setParou] = useState<number | null>(null);
  const comeco = useRef(0);

  function terminar(aos: number) {
    setOuvindo(false);
    setParou(aos);
    if (aos >= chave.aos) hapticaAcerto();
    else hapticaErro();
    aoResponder(true, 1);
  }

  useEffect(() => {
    if (!ouvindo) return;
    comeco.current = Date.now();
    const relogio = setInterval(() => {
      const agora = (Date.now() - comeco.current) / 1000;
      if (agora >= passo.segundos) terminar(passo.segundos);
      else setS(agora);
    }, TIQUE_MS);
    return () => clearInterval(relogio);
    // O relógio começa quando a escuta começa.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [ouvindo]);

  const { falas, paciente, segundos } = passo;
  const chave = falas.find((f) => f.chave)!;
  const ditas = ditasAte(falas, s);
  const ultima = ditas[ditas.length - 1];
  const ouviu = parou !== null && parou >= chave.aos;

  return (
    <>
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      <Prosa>{passo.texto}</Prosa>
      {passo.figura && !ouvindo && parou === null ? <FiguraAula figura={passo.figura} marcas={[]} largura={largura} alturaMax={Math.round(alturaDaFigura * 0.8)} /> : null}
      {parou === null ? (
        <>
          {ouvindo ? (
            <View accessibilityLiveRegion="polite" style={{ height: Math.round(JANELA * escala), overflow: 'hidden', justifyContent: 'flex-end', gap: espaco.s }}>
              {ditas.map((f, i) => (
                <Balao key={f.aos} de={paciente} texto={f.texto} rotulo={i === 0} />
              ))}
              {/* Enquanto ela fala, os pontos correm. No silêncio, param. */}
              {ultima && !soGesto(ultima) ? (
                <Text aria-hidden importantForAccessibility="no" style={{ fontFamily: fonte.corpoForte, fontSize: 22, lineHeight: 24, height: 24, marginLeft: 14, color: paleta.tinta2 }}>
                  {'.'.repeat(1 + (Math.floor(s * 2.5) % 3))}
                </Text>
              ) : (
                <View style={{ height: 24 }} />
              )}
            </View>
          ) : null}
          <BotaoGrande
            rotulo={ouvindo ? 'Interromper e perguntar' : `Ouvir ${paciente}`}
            onPress={() => {
              if (ouvindo) return terminar(Math.max(1, Math.floor((Date.now() - comeco.current) / 1000)));
              setS(0);
              setOuvindo(true);
            }}
          />
        </>
      ) : (
        <>
          <View style={{ gap: espaco.s }}>
            {falas.map((f) => {
              const perdida = f.aos > parou;
              return (
                <View
                  key={f.aos}
                  style={{
                    borderRadius: 14,
                    borderWidth: f.chave ? 2 : 0,
                    borderColor: paleta.ok,
                    paddingVertical: f.chave ? 9 : 3,
                    paddingHorizontal: f.chave ? 12 : 4,
                    backgroundColor: f.chave ? paleta.okFundo : 'transparent',
                  }}
                >
                  <TextoDaFala texto={f.texto} cor={perdida && !f.chave ? paleta.tinta2 : paleta.tinta} forte={f.chave} />
                </View>
              );
            })}
          </View>
          <Retorno certo={ouviu} titulo={parou >= segundos ? 'Você ouviu até o fim.' : `Você interrompeu aos ${parou} segundos.`}>
            <Tempos
              total={segundos}
              linhas={[
                { nome: 'Você', s: parou, cor: ouviu ? paleta.ok : paleta.acento },
                ...(passo.media ? [{ nome: passo.media.nome, s: passo.media.segundos, cor: paleta.tinta2 }] : []),
                { nome: 'A frase que importava', s: chave.aos, cor: paleta.ok },
              ]}
            />
            <Prosa tamanho={16}>{ouviu ? passo.esperou : passo.interrompeu}</Prosa>
            <Prosa tamanho={16}>{passo.explica}</Prosa>
            <LinkDeTexto
              cor={paleta.tinta}
              rotulo="Ouvir de novo"
              onPress={() => {
                setParou(null);
                setS(0);
                setOuvindo(true);
              }}
            />
          </Retorno>
        </>
      )}
    </>
  );
}
