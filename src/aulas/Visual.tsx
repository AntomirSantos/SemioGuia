import { useEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { Pressable, StyleSheet, View } from 'react-native';
import { Image } from 'expo-image';
import type { Marca, Visual } from '../content/aulaSchema';
import { FIGURAS_DE_AULA } from '../content/figurasDeAula';
import { hapticaBatida } from '../design/feedbackTatil';
import { useTema } from '../design/ThemeContext';
import { espaco } from '../design/tokens';
import { useReducedMotion } from '../design/useReducedMotion';
import { Ciclos } from './Ciclo';
import { FiguraAula } from './FiguraAula';
import { RitmoVivo } from './Ritmo';
import { Tracados } from './Tracado';
import { BotaoDeSom, LinkDeTexto, Prosa } from './pecas';

const MINIMO_APERTADA_MS = 900;

/** Enquanto o dedo aperta, a figura mostra a resposta: a mancha que some ou que fica. */
function FiguraQueAperta({ figura, aperta, marcas, largura, alturaMax }: { figura: string; aperta: NonNullable<Visual['aperta']>; marcas: readonly Marca[]; largura: number; alturaMax: number }) {
  const { paleta } = useTema();
  const [apertada, setApertada] = useState(false);
  const desde = useRef(0);
  const soltura = useRef<ReturnType<typeof setTimeout> | null>(null);
  const parar = () => {
    if (soltura.current) clearTimeout(soltura.current);
  };
  useEffect(() => parar, []);

  function apertar() {
    parar();
    desde.current = Date.now();
    hapticaBatida(0.5);
    setApertada(true);
  }
  // Toque curto também mostra: a resposta fica na tela por um instante.
  function soltar() {
    parar();
    soltura.current = setTimeout(() => setApertada(false), Math.max(0, MINIMO_APERTADA_MS - (Date.now() - desde.current)));
  }

  return (
    <View style={{ gap: espaco.s }}>
      <FiguraAula figura={figura} marcas={marcas} largura={largura} alturaMax={alturaMax}>
        {({ w, h }) => (
          <>
            <Image source={FIGURAS_DE_AULA[aperta.figura].fonte} contentFit="contain" style={{ position: 'absolute', left: 0, top: 0, width: w, height: h, opacity: apertada ? 1 : 0 }} />
            <Pressable
              accessibilityRole="button"
              accessibilityLabel={aperta.texto}
              accessibilityHint={FIGURAS_DE_AULA[aperta.figura].descricao}
              onPressIn={apertar}
              onPressOut={soltar}
              style={[StyleSheet.absoluteFill, { cursor: 'pointer', touchAction: 'manipulation', userSelect: 'none' } as object]}
            />
          </>
        )}
      </FiguraAula>
      <View style={{ alignItems: 'center' }}>
        <Prosa tamanho={15} cor={paleta.acentoTinta}>
          {`**${aperta.texto}**`}
        </Prosa>
      </View>
    </View>
  );
}

/** O desenho em movimento: os quadros se revezam no mesmo lugar. Com movimento reduzido, começa parado. */
function FiguraQueMexe({
  figura,
  filme,
  marcas,
  apagadas,
  largura,
  alturaMax,
  sobre,
}: {
  figura: string;
  filme: NonNullable<Visual['filme']>;
  marcas: readonly Marca[];
  apagadas?: readonly Marca[];
  largura: number;
  alturaMax: number;
  sobre?: (medida: { w: number; h: number }) => ReactNode;
}) {
  const { paleta } = useTema();
  const reduzido = useReducedMotion();
  const [escolha, setEscolha] = useState<boolean | null>(null);
  const [i, setI] = useState(0);
  const andando = escolha ?? reduzido === false;
  const ordem = useMemo(() => {
    const todos = [figura, ...filme.quadros];
    return filme.vaiEVolta ? [...todos, ...todos.slice(1, -1).reverse()] : todos;
  }, [figura, filme]);

  useEffect(() => {
    if (!andando) return;
    const relogio = setTimeout(() => setI((i + 1) % ordem.length), i === 0 ? (filme.pausa ?? filme.ms) : filme.ms);
    return () => clearTimeout(relogio);
  }, [andando, i, ordem.length, filme.ms, filme.pausa]);

  return (
    <View>
      <FiguraAula
        figura={figura}
        marcas={marcas}
        apagadas={apagadas}
        largura={largura}
        alturaMax={alturaMax}
        camadas={({ w, h }) =>
          [...new Set(filme.quadros)].map((q) => (
            <Image key={q} source={FIGURAS_DE_AULA[q].fonte} contentFit="contain" style={{ position: 'absolute', left: 0, top: 0, width: w, height: h, opacity: ordem[i] === q ? 1 : 0 }} />
          ))
        }
      >
        {sobre}
      </FiguraAula>
      <View style={{ alignItems: 'center' }}>
        <LinkDeTexto cor={paleta.acentoTinta} rotulo={andando ? 'Parar o movimento' : 'Ver o movimento'} onPress={() => setEscolha(!andando)} />
      </View>
    </View>
  );
}

/** Figura, ritmo, ciclo, traçado e som de um passo, na mesma ordem em toda a aula. */
export function VisualDoPasso({
  visual,
  largura,
  alturaMax,
  apagadas,
  sobre,
  nomeDoSom,
  sombra,
  aberto = false,
}: {
  visual: Visual;
  largura: number;
  alturaMax: number;
  apagadas?: readonly Marca[];
  sobre?: (medida: { w: number; h: number }) => ReactNode;
  nomeDoSom?: string;
  /** Pinta a sístole nos ciclos (padrão: sim). */
  sombra?: boolean;
  /** O desenho do ritmo aparece inteiro, sem esperar o aluno sentir. */
  aberto?: boolean;
}) {
  const { figura, filme, aperta, ritmo, marcas, ciclos, tracados, som } = visual;
  if (!figura && !ritmo && ciclos.length === 0 && tracados.length === 0 && !som) return null;
  // Figura, desenho e som (ou o ritmo, que tem desenho e botão): a figura cede altura para o texto caber na tela.
  const altura = ritmo ? alturaMax * 0.62 : som !== undefined && ciclos.length + tracados.length > 0 ? alturaMax * 0.7 : alturaMax;
  return (
    <View style={{ gap: espaco.m }}>
      {ritmo ? (
        <RitmoVivo ritmo={ritmo} figura={figura} marcas={marcas} largura={largura} alturaMax={altura} aberto={aberto} />
      ) : figura && aperta ? (
        <FiguraQueAperta key={figura} figura={figura} aperta={aperta} marcas={marcas} largura={largura} alturaMax={altura} />
      ) : figura && filme ? (
        <FiguraQueMexe key={figura} figura={figura} filme={filme} marcas={marcas} apagadas={apagadas} largura={largura} alturaMax={altura} sobre={sobre} />
      ) : figura ? (
        <FiguraAula figura={figura} marcas={marcas} apagadas={apagadas} largura={largura} alturaMax={altura}>
          {sobre}
        </FiguraAula>
      ) : null}
      <Ciclos ciclos={ciclos} largura={largura} sobre={figura ? undefined : sobre} sombra={sombra} />
      <Tracados tracados={tracados} largura={largura} sobre={figura ? undefined : sobre} />
      {som ? <BotaoDeSom key={som} arquivo={som} nome={nomeDoSom} /> : null}
    </View>
  );
}
