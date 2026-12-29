import { useEffect, useRef, useState, type RefObject } from 'react';
import { Animated, Text, View } from 'react-native';
import { useAusculta } from '../audio/useAusculta';
import { avisoDoSom, type ChaveDeSom } from '../config/sons';
import type { PassoDe } from '../content/aulaSchema';
import { TRACADO_DO_SOM } from '../content/tracados';
import { PAPEL } from '../blocos/Ilustracao';
import { hapticaAcerto, hapticaBatida, hapticaErro } from '../design/feedbackTatil';
import { Pressionavel } from '../design/movimento';
import { useReducedMotion } from '../design/useReducedMotion';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte, tipo } from '../design/tokens';
import { COR_DA_MARCA, FiguraAula } from './FiguraAula';
import { LinhaDoTracado } from './Tracado';
import { useMedidas } from './medidas';
import { BotaoGrande, LinkDeTexto, Prosa, Retorno, TituloDoPasso } from './pecas';

// Exame com o dedo: o aluno toca nos pontos da figura, ouve ou sente cada um,
// compara com o anterior e só então diz onde está a alteração.
type Exame = PassoDe<'examina'>;
type Ponto = Exame['pontos'][number];

const GESTO: Record<Exame['gesto'], { nome: string; dica: string }> = {
  percutir: { nome: 'Percutir', dica: 'Toque em um ponto para percutir.' },
  sentir: { nome: 'Sentir', dica: 'Toque em um ponto para pôr a mão.' },
  auscultar: { nome: 'Auscultar', dica: 'Toque em um ponto para auscultar.' },
  apertar: { nome: 'Apertar', dica: 'Toque em um ponto para apertar.' },
  tocar: { nome: 'Testar', dica: 'Toque em um ponto para testar.' },
  olhar: { nome: 'Olhar', dica: 'Toque em um ponto para olhar de perto.' },
  perguntar: { nome: 'Perguntar', dica: 'Toque em um ponto para perguntar.' },
};

const AREA = 48; // área de toque: maior que o desenho do ponto

function PontoDeExame({ ponto, x, y, gesto, atual, visto, vez, aoTocar }: { ponto: Ponto; x: number; y: number; gesto: string; atual: boolean; visto: boolean; vez: number; aoTocar: () => void }) {
  const reduzido = useReducedMotion();
  const onda = useRef(new Animated.Value(0)).current;
  const forca = ponto.forca ?? 0.6;

  useEffect(() => {
    if (!atual || reduzido !== false) return;
    onda.setValue(1);
    Animated.timing(onda, { toValue: 0, duration: 520, useNativeDriver: false }).start();
    // Cada toque (`vez`) refaz a onda.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vez, atual]);

  const cor = atual ? COR_DA_MARCA.azul : COR_DA_MARCA.neutra;
  return (
    <Pressionavel
      accessibilityRole="button"
      accessibilityLabel={`${gesto}: ${ponto.nome}${visto ? '. Já examinado.' : ''}`}
      onPress={aoTocar}
      containerStyle={{ position: 'absolute', left: x - AREA / 2, top: y - AREA / 2, width: AREA, height: AREA }}
      style={{ width: AREA, height: AREA, alignItems: 'center', justifyContent: 'center' }}
    >
      {atual ? (
        <Animated.View
          style={{
            pointerEvents: 'none',
            position: 'absolute',
            width: 30,
            height: 30,
            borderRadius: 15,
            borderWidth: 3,
            borderColor: COR_DA_MARCA.azul,
            opacity: onda,
            transform: [{ scale: onda.interpolate({ inputRange: [0, 1], outputRange: [1 + 1.6 * forca, 0.9] }) }],
          }}
        />
      ) : null}
      <View
        style={{
          width: atual ? 28 : 22,
          height: atual ? 28 : 22,
          borderRadius: 14,
          borderWidth: atual ? 3.5 : 2,
          borderColor: cor,
          backgroundColor: 'rgba(255,255,255,0.86)',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        {visto ? <View style={{ width: 8, height: 8, borderRadius: 4, backgroundColor: cor }} /> : null}
      </View>
    </Pressionavel>
  );
}

/** Prepara um som antes do toque e entrega a função que o toca. */
function Tocador({ arquivo, emCiclos, registro }: { arquivo: ChaveDeSom; emCiclos: boolean; registro: RefObject<Map<string, () => void>> }) {
  const { tocarDoInicio } = useAusculta(arquivo);
  registro.current.set(arquivo, () => tocarDoInicio(emCiclos));
  return null;
}

function Leitura({ ponto, atual, largura }: { ponto: Ponto | null; atual: boolean; largura: number }) {
  const { paleta, escala } = useTema();
  const curva = ponto?.som ? TRACADO_DO_SOM[ponto.som] : undefined;
  const pequeno = Math.round(14 * escala);
  return (
    <View
      accessibilityLiveRegion={atual ? 'polite' : 'none'}
      style={{
        flex: 1,
        minHeight: 104,
        borderRadius: 12,
        borderWidth: atual ? 2 : 1,
        borderColor: atual ? paleta.tinta : paleta.linha,
        borderStyle: ponto ? 'solid' : 'dashed',
        padding: espaco.s + 2,
        gap: 6,
      }}
    >
      {ponto ? (
        <>
          <Text style={{ fontFamily: fonte.corpoBold, fontSize: pequeno, color: atual ? paleta.tinta : paleta.tinta2 }}>{ponto.nome}</Text>
          {curva ? (
            <View style={{ backgroundColor: PAPEL, borderRadius: 8, paddingVertical: 4, paddingHorizontal: 4, alignSelf: 'flex-start' }}>
              <LinhaDoTracado tracado={{ curva, fases: false }} largura={largura - 2 * espaco.s - 14} />
            </View>
          ) : null}
          {ponto.forca !== undefined ? (
            <View style={{ height: 12, borderRadius: 6, backgroundColor: paleta.superficie2, overflow: 'hidden', marginVertical: 4 }}>
              <View style={{ height: 12, borderRadius: 6, width: `${Math.round(ponto.forca * 100)}%`, backgroundColor: atual ? paleta.acento : paleta.tinta2 }} />
            </View>
          ) : null}
          <Prosa tamanho={15} cor={atual ? paleta.tinta : paleta.tinta2}>
            {ponto.resposta}
          </Prosa>
        </>
      ) : (
        <Text style={{ fontFamily: fonte.corpo, fontSize: pequeno, lineHeight: Math.round(pequeno * 1.4), color: paleta.tinta2 }}>Compare com outro ponto</Text>
      )}
    </View>
  );
}

export function Examina({ passo, aoResponder }: { passo: Exame; aoResponder: (certoDePrimeira: boolean, tentativas: number) => void }) {
  const { paleta } = useTema();
  const { largura, alturaDaFigura } = useMedidas();
  const [toques, setToques] = useState<readonly number[]>([]); // em ordem; o último é o atual
  const [erros, setErros] = useState<readonly number[]>([]);
  const [resolvido, setResolvido] = useState(false);
  const tocadores = useRef(new Map<string, () => void>());
  const pulsos = useRef<ReturnType<typeof setTimeout>[]>([]);
  useEffect(() => () => pulsos.current.forEach(clearTimeout), []);

  const atual = toques.length > 0 ? toques[toques.length - 1] : null;
  const anterior = [...toques].reverse().find((i) => i !== atual) ?? null;
  const vistos = new Set(toques);
  const falta = passo.minimo - vistos.size;
  const gesto = GESTO[passo.gesto];
  const sons = [...new Set(passo.pontos.flatMap((p) => p.som ?? []))];
  const jaTentou = atual !== null && erros.includes(atual);

  function tocar(i: number) {
    const { som, forca } = passo.pontos[i];
    setToques((t) => [...t, i]);
    // O som sai direto do toque: o navegador do celular só o libera assim.
    if (som) tocadores.current.get(som)?.();
    pulsos.current.forEach(clearTimeout);
    // "Trinta e três": três pulsos na mão, do tamanho da vibração.
    pulsos.current = forca !== undefined && forca > 0.05 ? [0, 150, 300].map((ms) => setTimeout(() => hapticaBatida(forca), ms)) : [];
  }

  function resolver(dePrimeira: boolean, tentativas: number) {
    setResolvido(true);
    aoResponder(dePrimeira, tentativas);
  }

  function responder() {
    if (atual === null) return;
    if (passo.pontos[atual].certa) {
      hapticaAcerto();
      resolver(erros.length === 0, erros.length + 1);
      return;
    }
    hapticaErro();
    setErros([...erros, atual]);
  }

  const coluna = (largura - espaco.s) / 2;
  return (
    <>
      {sons.map((s) => (
        <Tocador key={s} arquivo={s} emCiclos={passo.gesto === 'auscultar'} registro={tocadores} />
      ))}
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      <Prosa>{passo.texto}</Prosa>
      <FiguraAula figura={(resolvido && passo.figuraDepois) || passo.figura} marcas={resolvido ? passo.depois : []} largura={largura} alturaMax={alturaDaFigura}>
        {({ w, h }) =>
          resolvido
            ? null
            : passo.pontos.map((p, i) => (
                <PontoDeExame
                  key={p.nome}
                  ponto={p}
                  x={p.x * w}
                  y={p.y * h}
                  gesto={gesto.nome}
                  atual={i === atual}
                  visto={vistos.has(i)}
                  vez={toques.length}
                  aoTocar={() => tocar(i)}
                />
              ))
        }
      </FiguraAula>
      {resolvido ? (
        <Retorno certo titulo={erros.length === 0 ? 'Isso, de primeira.' : 'É aqui.'}>
          <Prosa tamanho={16}>{passo.explica}</Prosa>
        </Retorno>
      ) : (
        <>
          {atual === null ? (
            <Prosa tamanho={16} cor={paleta.tinta2}>
              {gesto.dica}
            </Prosa>
          ) : (
            <View style={{ flexDirection: 'row', gap: espaco.s }}>
              {anterior !== null ? <Leitura key={`antes-${anterior}`} ponto={passo.pontos[anterior]} atual={false} largura={coluna} /> : null}
              <Leitura key={`agora-${atual}`} ponto={passo.pontos[atual]} atual largura={coluna} />
              {anterior === null ? <Leitura ponto={null} atual={false} largura={coluna} /> : null}
            </View>
          )}
          <BotaoGrande
            desligado={falta > 0 || jaTentou}
            rotulo={falta > 0 ? `Examine mais ${falta} ${falta === 1 ? 'ponto' : 'pontos'}` : jaTentou ? 'Toque em outro ponto' : passo.botao}
            onPress={responder}
          />
          {jaTentou ? (
            <Retorno key={erros.length} certo={false}>
              <Prosa tamanho={16}>{passo.pontos[atual].retorno ?? passo.perto}</Prosa>
            </Retorno>
          ) : null}
          {erros.length > 0 ? <LinkDeTexto rotulo="Mostrar onde fica" onPress={() => resolver(false, erros.length)} /> : null}
          {sons.length > 0 ? (
            <Text style={{ fontFamily: fonte.corpo, fontSize: tipo.tag + 1, lineHeight: 17, color: paleta.tinta2 }}>{[...new Set(sons.map(avisoDoSom))].join(' ')}</Text>
          ) : null}
        </>
      )}
    </>
  );
}
