import { useMemo, useState } from 'react';
import { Text, View } from 'react-native';
import type { PassoDe } from '../content/aulaSchema';
import { hapticaAcerto, hapticaBatida, hapticaErro } from '../design/feedbackTatil';
import { Pressionavel } from '../design/movimento';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte } from '../design/tokens';
import { useMedidas } from './medidas';
import { LinkDeTexto, Prosa, Retorno, TituloDoPasso } from './pecas';
import { VisualDoPasso } from './Visual';

/**
 * Ordem em que os itens aparecem: embaralhada, mas sempre a mesma para a mesma
 * lista, e nunca com o primeiro no lugar dele.
 */
export function ordemDaTela(itens: readonly { texto: string }[]): number[] {
  let semente = itens.reduce((n, i) => [...i.texto].reduce((m, c) => (m * 31 + c.charCodeAt(0)) >>> 0, n), 7);
  const ordem = itens.map((_, i) => i);
  for (let i = ordem.length - 1; i > 0; i--) {
    semente = (semente * 1103515245 + 12345) >>> 0;
    const j = (semente >>> 8) % (i + 1);
    [ordem[i], ordem[j]] = [ordem[j], ordem[i]];
  }
  return ordem[0] === 0 ? [...ordem.slice(1), 0] : ordem;
}

function Item({ numero, texto, estado, aoTocar }: { numero?: number; texto: string; estado: 'feito' | 'livre' | 'errado'; aoTocar?: () => void }) {
  const { paleta, escala } = useTema();
  const corpo = Math.round(16 * escala);
  const feito = estado === 'feito';
  return (
    <Pressionavel
      accessibilityRole="button"
      accessibilityLabel={feito ? `${numero}. ${texto}` : texto}
      disabled={feito}
      onPress={aoTocar}
      style={{
        minHeight: 50,
        flexDirection: 'row',
        alignItems: 'center',
        gap: espaco.m,
        borderWidth: 2,
        borderRadius: 14,
        paddingVertical: 10,
        paddingHorizontal: espaco.m,
        borderColor: feito ? paleta.ok : paleta.linha,
        backgroundColor: feito ? paleta.okFundo : estado === 'errado' ? paleta.superficie2 : paleta.superficie,
      }}
    >
      <View
        style={{
          width: 28,
          height: 28,
          borderRadius: 14,
          alignItems: 'center',
          justifyContent: 'center',
          borderWidth: feito ? 0 : 2,
          borderColor: paleta.linha,
          backgroundColor: feito ? paleta.ok : 'transparent',
        }}
      >
        {feito ? <Text style={{ fontFamily: fonte.corpoForte, fontSize: 15, color: paleta.okFundo }}>{numero}</Text> : null}
      </View>
      <Text style={{ flex: 1, fontFamily: feito ? fonte.corpoBold : fonte.corpoMedio, fontSize: corpo, lineHeight: Math.round(corpo * 1.35), color: paleta.tinta }}>{texto}</Text>
    </Pressionavel>
  );
}

/** Técnica em ordem: tocar no que vem primeiro, depois no seguinte. */
export function Ordena({ passo, aoResponder }: { passo: PassoDe<'ordena'>; aoResponder: (certoDePrimeira: boolean, tentativas: number) => void }) {
  const { paleta } = useTema();
  const { largura, alturaDaFigura } = useMedidas();
  const { itens } = passo;
  const ordem = useMemo(() => ordemDaTela(itens), [itens]);
  const [feitos, setFeitos] = useState(0);
  const [erros, setErros] = useState<readonly number[]>([]);
  const [errado, setErrado] = useState<number | null>(null);
  const resolvido = feitos === itens.length;

  function terminar(tentativas: number) {
    setErrado(null);
    setFeitos(itens.length);
    aoResponder(tentativas === 0, tentativas + 1);
  }

  function tocar(i: number) {
    if (i !== feitos) {
      hapticaErro();
      setErrado(i);
      setErros([...erros, i]);
      return;
    }
    setErrado(null);
    // O último entra sozinho: já não há o que escolher.
    if (i >= itens.length - 2) {
      hapticaAcerto();
      terminar(erros.length);
      return;
    }
    hapticaBatida(0.5);
    setFeitos(i + 1);
  }

  return (
    <>
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      {passo.texto ? <Prosa>{passo.texto}</Prosa> : null}
      <VisualDoPasso visual={passo} largura={largura} alturaMax={Math.round(alturaDaFigura * 0.7)} />
      <View style={{ gap: espaco.s }}>
        {itens.slice(0, feitos).map((item, i) => (
          <Item key={item.texto} numero={i + 1} texto={item.texto} estado="feito" />
        ))}
        {ordem
          .filter((i) => i >= feitos)
          .map((i) => (
            <View key={itens[i].texto} style={{ gap: espaco.s }}>
              <Item texto={itens[i].texto} estado={errado === i ? 'errado' : 'livre'} aoTocar={() => tocar(i)} />
              {errado === i ? (
                <Retorno key={erros.length} certo={false}>
                  <Prosa tamanho={16}>{itens[i].cedo ?? ''}</Prosa>
                  <LinkDeTexto cor={paleta.tinta} rotulo="Mostrar a ordem" onPress={() => terminar(erros.length)} />
                </Retorno>
              ) : null}
            </View>
          ))}
      </View>
      {resolvido ? (
        <Retorno certo titulo={erros.length === 0 ? 'Na ordem, de primeira.' : 'Esta é a ordem.'}>
          <Prosa tamanho={16}>{passo.explica}</Prosa>
        </Retorno>
      ) : null}
    </>
  );
}
