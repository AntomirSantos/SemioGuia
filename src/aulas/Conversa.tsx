import { useContext, useEffect, useRef, useState } from 'react';
import { Text, View } from 'react-native';
import { Check } from 'lucide-react-native';
import type { PassoDe } from '../content/aulaSchema';
import { EntradaAnimada } from '../design/EntradaAnimada';
import { hapticaAcerto, hapticaBatida, hapticaErro } from '../design/feedbackTatil';
import { Pressionavel } from '../design/movimento';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte } from '../design/tokens';
import { FiguraAula } from './FiguraAula';
import { useMedidas } from './medidas';
import { LinkDeTexto, Prosa, Retorno, RevelarContext, TituloDoPasso } from './pecas';

// A conversa com o paciente: o aluno escolhe o que dizer, e o paciente
// responde. A fala ruim mostra a consequência e a conversa volta um passo.
type Conversa = PassoDe<'conversa'>;
type Fala = Conversa['turnos'][number]['opcoes'][number];

/** Separa a fala do gesto: o que está entre parênteses é o que a pessoa faz, não o que diz. */
export function partesDaFala(texto: string): { gesto: boolean; texto: string }[] {
  return texto
    .split(/(\([^)]*\))/)
    .map((p) => p.trim())
    .filter(Boolean)
    .map((p) => (p.startsWith('(') ? { gesto: true, texto: p.slice(1, -1) } : { gesto: false, texto: p }));
}

/** O texto de uma fala, com o gesto na voz narrativa (serifa itálica). */
export function TextoDaFala({ texto, cor, corDoGesto, forte = false }: { texto: string; cor: string; corDoGesto?: string; forte?: boolean }) {
  const { escala } = useTema();
  const corpo = Math.round(16 * escala);
  return (
    <Text style={{ fontFamily: forte ? fonte.corpoBold : fonte.corpo, fontSize: corpo, lineHeight: Math.round(corpo * 1.4), color: cor }}>
      {partesDaFala(texto).map((p, i) => (
        <Text key={i} style={p.gesto ? { fontFamily: fonte.leituraItalico, color: corDoGesto ?? cor } : undefined}>
          {`${i > 0 ? ' ' : ''}${p.texto}`}
        </Text>
      ))}
    </Text>
  );
}

/** Balão da conversa: o paciente à esquerda, você à direita. `desfeita`: fala que vai voltar atrás. `parado`: já estava na tela. */
export function Balao({ de, texto, rotulo, desfeita = false, parado = false }: { de: 'voce' | string; texto: string; rotulo?: boolean; desfeita?: boolean; parado?: boolean }) {
  const { paleta, escala } = useTema();
  const voce = de === 'voce';
  const nome = voce ? 'Você' : de;
  const Entrada = parado ? View : EntradaAnimada;
  return (
    <Entrada>
      <View accessible accessibilityLabel={`${nome}: ${partesDaFala(texto).map((p) => p.texto).join(' ')}`} style={{ alignSelf: voce ? 'flex-end' : 'flex-start', maxWidth: '88%', gap: 3 }}>
        {rotulo ? (
          <Text style={{ alignSelf: voce ? 'flex-end' : 'flex-start', fontFamily: fonte.corpoMedio, fontSize: Math.round(13 * escala), color: paleta.tinta2, marginHorizontal: 6 }}>{nome}</Text>
        ) : null}
        <View
          style={{
            borderRadius: 18,
            borderBottomRightRadius: voce ? 5 : 18,
            borderBottomLeftRadius: voce ? 18 : 5,
            paddingVertical: 9,
            paddingHorizontal: 14,
            borderWidth: 1.5,
            borderStyle: voce && desfeita ? 'dashed' : 'solid',
            borderColor: voce ? (desfeita ? paleta.tinta2 : paleta.acento) : paleta.superficie2,
            backgroundColor: voce ? (desfeita ? 'transparent' : paleta.acento) : paleta.superficie2,
          }}
        >
          <TextoDaFala texto={texto} cor={voce ? (desfeita ? paleta.tinta2 : paleta.superficie) : paleta.tinta} />
        </View>
      </View>
    </Entrada>
  );
}

/** O que a fala certa rendeu: o nome da técnica e o motivo, em uma linha. */
function PorQueFuncionou({ children }: { children: string }) {
  const { paleta } = useTema();
  return (
    <View style={{ flexDirection: 'row', gap: 6, maxWidth: '92%' }}>
      <Check size={17} color={paleta.ok} strokeWidth={3} style={{ marginTop: 2 }} />
      <View style={{ flex: 1 }}>
        <Prosa tamanho={14} cor={paleta.ok}>
          {children}
        </Prosa>
      </View>
    </View>
  );
}

function OpcaoDeFala({ fala, tentada, aoEscolher }: { fala: Fala; tentada: boolean; aoEscolher: () => void }) {
  const { paleta } = useTema();
  const soTexto = partesDaFala(fala.voce).map((p) => p.texto).join(' ');
  return (
    <Pressionavel
      accessibilityRole="button"
      accessibilityLabel={tentada ? `${soTexto} Você já tentou esta.` : soTexto}
      disabled={tentada}
      onPress={aoEscolher}
      style={{
        minHeight: 50,
        justifyContent: 'center',
        borderWidth: 2,
        borderRadius: 14,
        paddingVertical: 11,
        paddingHorizontal: espaco.l,
        borderColor: paleta.linha,
        backgroundColor: tentada ? paleta.superficie2 : paleta.superficie,
      }}
    >
      <TextoDaFala texto={fala.voce} cor={tentada ? paleta.tinta2 : paleta.tinta} />
    </Pressionavel>
  );
}

export function Conversa({ passo, aoResponder }: { passo: Conversa; aoResponder: (certoDePrimeira: boolean, tentativas: number) => void }) {
  const { paleta, escala } = useTema();
  const { largura, alturaDaFigura } = useMedidas();
  const revelar = useContext(RevelarContext);
  const [turno, setTurno] = useState(0);
  const [erradas, setErradas] = useState<readonly number[]>([]); // só as do turno atual
  const [erros, setErros] = useState(0);
  const trechoVivo = useRef<View>(null);
  const andou = turno + erradas.length > 0;
  useEffect(() => {
    if (andou) revelar(trechoVivo.current);
  }, [revelar, andou, turno, erradas.length]);

  const { turnos, paciente } = passo;
  const acabou = turno === turnos.length;
  const opcoes = acabou ? [] : turnos[turno].opcoes;
  const ultimaErrada = erradas.length > 0 ? opcoes[erradas[erradas.length - 1]] : null;
  const certaDo = (t: number) => turnos[t].opcoes.find((o) => o.certa)!;

  function avancar(totalDeErros: number) {
    setErradas([]);
    setTurno(turno + 1);
    if (turno + 1 < turnos.length) hapticaBatida(0.5);
    else {
      hapticaAcerto();
      aoResponder(totalDeErros === 0, totalDeErros + 1);
    }
  }

  function escolher(i: number) {
    if (opcoes[i].certa) return avancar(erros);
    hapticaErro();
    setErradas([...erradas, i]);
    setErros(erros + 1);
  }

  const troca = (t: number, parada = false) => (
    <View key={t} style={{ gap: espaco.s }}>
      <Balao de="voce" texto={certaDo(t).voce} rotulo={t === 0} parado={parada} />
      <Balao de={paciente} texto={certaDo(t).paciente} rotulo={t === 0 && !passo.abre} parado={parada} />
      <PorQueFuncionou>{certaDo(t).retorno}</PorQueFuncionou>
    </View>
  );

  return (
    <>
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      {passo.texto ? <Prosa>{passo.texto}</Prosa> : null}
      {passo.figura ? <FiguraAula figura={passo.figura} marcas={[]} largura={largura} alturaMax={Math.round(alturaDaFigura * 0.62)} /> : null}
      <View style={{ gap: espaco.m }}>
        {passo.abre ? <Balao de={paciente} texto={passo.abre} rotulo /> : null}
        {turnos.slice(0, Math.max(0, turno - 1)).map((_, t) => troca(t, true))}
        <View ref={trechoVivo} style={{ gap: espaco.m }}>
          {turno > 0 ? troca(turno - 1) : null}
          {ultimaErrada ? (
            <View key={`errada-${erros}`} style={{ gap: espaco.s }}>
              <Balao de="voce" texto={ultimaErrada.voce} desfeita />
              <Balao de={paciente} texto={ultimaErrada.paciente} />
              <Retorno certo={false} titulo="Volte uma fala">
                <Prosa tamanho={16}>{ultimaErrada.retorno}</Prosa>
                <LinkDeTexto
                  cor={paleta.tinta}
                  rotulo="Mostrar o que dizer"
                  onPress={() => avancar(erros)}
                />
              </Retorno>
            </View>
          ) : null}
          {acabou ? (
            <Retorno certo titulo={erros === 0 ? 'Boa conversa, de primeira.' : 'A conversa chegou lá.'}>
              <Prosa tamanho={16}>{passo.explica}</Prosa>
            </Retorno>
          ) : (
            <View style={{ gap: espaco.s }}>
              <Text style={{ fontFamily: fonte.corpoForte, fontSize: Math.round(15 * escala), color: paleta.tinta }}>O que você diz?</Text>
              {opcoes.map((o, i) => (
                <OpcaoDeFala key={o.voce} fala={o} tentada={erradas.includes(i)} aoEscolher={() => escolher(i)} />
              ))}
            </View>
          )}
        </View>
      </View>
    </>
  );
}
