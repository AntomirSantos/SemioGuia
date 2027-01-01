import { useEffect, useRef, useState } from 'react';
import { Animated, StyleSheet, Text, View, useWindowDimensions } from 'react-native';
import { Image } from 'expo-image';
import { Check } from 'lucide-react-native';
import type { AlvoDeToque, Passo, PassoDe } from '../content/aulaSchema';
import { FIGURAS_DE_AULA } from '../content/figurasDeAula';
import { hapticaAcerto, hapticaBatida, hapticaErro } from '../design/feedbackTatil';
import { Pressionavel } from '../design/movimento';
import { useReducedMotion } from '../design/useReducedMotion';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte } from '../design/tokens';
import { PAPEL } from '../blocos/Ilustracao';
import { LinhaDoCiclo } from './Ciclo';
import { Conversa } from './Conversa';
import { AuscultaLonga } from './AuscultaLonga';
import { Escuta } from './Escuta';
import { Examina } from './Examina';
import { COR_DA_MARCA, DesenhoDaColuna, FiguraAula } from './FiguraAula';
import { nivelEm } from './jugular';
import { Ordena } from './Ordena';
import { Pressao } from './Pressao';
import { LinhaDoTracado } from './Tracado';
import { VisualDoPasso } from './Visual';
import { useMedidas } from './medidas';
import { Abas, AreaDeToque, BotaoGrande, LinkDeTexto, Prosa, Retorno, TituloDoPasso, abasEmLinha } from './pecas';

// Um componente por tipo de passo. Quem pede resposta avisa por `aoResponder`
// (certo de primeira? quantas tentativas?) e só então a aula libera o avanço.
export interface PropsDoPasso<T> {
  passo: T;
  aoResponder: (certoDePrimeira: boolean, tentativas: number) => void;
  /** O passo já foi vencido antes (o aluno voltou a ele). */
  jaVencido?: boolean;
  /** Entrega ao botão do rodapé a ação que dá início ao passo (a simulação). */
  registrarInicio?: (iniciar: () => void) => void;
}

function Mostra({ passo }: PropsDoPasso<PassoDe<'mostra'>>) {
  const { largura, alturaDaFigura } = useMedidas();
  return (
    <>
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      <VisualDoPasso visual={passo} largura={largura} alturaMax={alturaDaFigura} aberto />
      <Prosa>{passo.texto}</Prosa>
    </>
  );
}

function Compara({ passo }: PropsDoPasso<PassoDe<'compara'>>) {
  const { largura, alturaDaFigura } = useMedidas();
  const { paleta, escala } = useTema();
  const [i, setI] = useState(0);
  const estado = passo.estados[i];
  const nomes = passo.estados.map((e) => e.nome);
  // Com as marcas juntas, a aba repete o número da figura e o nome vem no texto.
  const numeros = passo.juntos ? passo.estados.map((e) => (e.marcas[0]?.forma === 'letra' ? e.marcas[0].texto : e.nome)) : nomes;
  // Abas em duas linhas tomam o lugar do texto: a figura cede espaço.
  const pilulas = !abasEmLinha(numeros, useWindowDimensions().width, escala);
  const outras = passo.juntos ? passo.estados.flatMap((e, k) => (k === i ? [] : e.marcas)) : [];

  // Com as marcas juntas, tocar perto de um ponto escolhe o estado dele.
  function escolherPorToque(w: number, h: number) {
    return (x: number, y: number) => {
      let melhor = -1;
      let menor = 0.12;
      passo.estados.forEach((e, k) =>
        e.marcas.forEach((m) => {
          if (m.forma !== 'letra' && m.forma !== 'ponto') return;
          const d = Math.hypot(m.x - x, ((m.y - y) * h) / w);
          if (d < menor) [menor, melhor] = [d, k];
        }),
      );
      if (melhor >= 0) setI(melhor);
    };
  }

  return (
    <>
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      {passo.texto ? <Prosa>{passo.texto}</Prosa> : null}
      <Abas nomes={numeros} lidos={nomes} ativa={i} aoEscolher={setI} rotulo={passo.titulo} />
      <VisualDoPasso
        visual={estado}
        largura={largura}
        alturaMax={pilulas ? Math.round(alturaDaFigura * 0.82) : alturaDaFigura}
        apagadas={outras}
        nomeDoSom={estado.nome}
        aberto
        sobre={passo.juntos ? ({ w, h }) => <AreaDeToque w={w} h={h} rotulo="Toque em um dos pontos da figura" aoTocar={escolherPorToque(w, h)} /> : undefined}
      />
      <View accessibilityLiveRegion="polite" style={{ gap: espaco.xs }}>
        {passo.juntos ? (
          <Text style={{ fontFamily: fonte.corpoForte, fontSize: Math.round(18 * escala), color: paleta.tinta }}>{estado.nome}</Text>
        ) : null}
        <Prosa>{estado.texto}</Prosa>
      </View>
    </>
  );
}

function Barras({ barras }: { barras: PassoDe<'pergunta'>['barras'] }) {
  const { paleta, escala } = useTema();
  if (barras.length === 0) return null;
  return (
    <View style={{ gap: espaco.s }}>
      {barras.map((b) => (
        <View key={b.nome}>
          <View style={{ flexDirection: 'row', justifyContent: 'space-between', marginBottom: 3 }}>
            <Text style={{ fontFamily: fonte.corpoMedio, fontSize: Math.round(14 * escala), color: paleta.tinta }}>{b.nome}</Text>
            <Text style={{ fontFamily: fonte.corpoBold, fontSize: Math.round(14 * escala), color: paleta.tinta }}>{b.de === b.ate ? `${b.ate}%` : `${b.de} a ${b.ate}%`}</Text>
          </View>
          <View style={{ height: 10, borderRadius: 5, backgroundColor: paleta.superficie, overflow: 'hidden' }}>
            <View
              style={{
                position: 'absolute',
                // Valor único enche desde o zero; faixa mostra só o trecho.
                left: b.de === b.ate ? 0 : `${b.de}%`,
                width: b.de === b.ate ? `${b.ate}%` : `${b.ate - b.de}%`,
                height: 10,
                borderRadius: 5,
                backgroundColor: paleta.ok,
              }}
            />
          </View>
        </View>
      ))}
    </View>
  );
}

/**
 * Opções que são imagens: rostos, unhas, manchas. Antes da resposta só a letra;
 * depois, o nome de cada uma. O nome fica embaixo, nunca sobre o desenho.
 */
function OpcoesEmFiguras({ opcoes, certa, tentadas, resolvida, largura, aoEscolher }: { opcoes: PassoDe<'pergunta'>['opcoes']; certa: number; tentadas: readonly number[]; resolvida: boolean; largura: number; aoEscolher: (i: number) => void }) {
  const { paleta, escala } = useTema();
  const lado = Math.floor((Math.min(largura, 440) - espaco.m) / 2);
  const corpo = Math.round(15 * escala);
  const altura = (i: number) => (opcoes[i] ? (lado - 4) / Math.max(0.8, FIGURAS_DE_AULA[opcoes[i].figura!].razao) : 0);
  return (
    <View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: espaco.m, alignSelf: 'center', width: lado * 2 + espaco.m }}>
      {opcoes.map((opcao, i) => {
        const { fonte: arquivo, descricao } = FIGURAS_DE_AULA[opcao.figura!];
        // As duas da mesma fileira têm a mesma altura, a da maior.
        const par = i % 2 === 0 ? i + 1 : i - 1;
        const letra = String.fromCharCode(65 + i);
        const verde = resolvida && i === certa;
        const errada = tentadas.includes(i) && i !== certa;
        const aberta = resolvida || errada;
        return (
          <Pressionavel
            key={i}
            accessibilityRole="button"
            accessibilityLabel={`Figura ${letra}: ${descricao}${aberta ? `. ${opcao.texto}.` : ''}${verde ? ' Resposta certa.' : errada ? ' Você já tentou esta.' : ''}`}
            disabled={aberta}
            onPress={() => aoEscolher(i)}
            style={{ width: lado, borderWidth: 2, borderRadius: 14, overflow: 'hidden', borderColor: verde ? paleta.ok : paleta.linha, backgroundColor: verde ? paleta.okFundo : aberta ? paleta.superficie2 : paleta.superficie }}
          >
            <View style={{ backgroundColor: PAPEL, alignItems: 'center' }}>
              <Image source={arquivo} contentFit="contain" style={{ width: lado - 4, height: Math.max(altura(i), altura(par)) }} />
            </View>
            <View style={{ minHeight: 44, flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 6, paddingVertical: 6, paddingHorizontal: espaco.s }}>
              <Text style={{ flexShrink: 1, textAlign: 'center', fontFamily: aberta ? fonte.corpoBold : fonte.corpoForte, fontSize: aberta ? corpo : corpo + 2, lineHeight: Math.round(corpo * 1.3), color: aberta && !verde ? paleta.tinta2 : paleta.tinta }}>
                {aberta ? opcao.texto : letra}
              </Text>
              {verde ? <Check size={18} color={paleta.ok} strokeWidth={3} /> : null}
            </View>
          </Pressionavel>
        );
      })}
    </View>
  );
}

function Pergunta({ passo, aoResponder }: PropsDoPasso<PassoDe<'pergunta'>>) {
  const { paleta, escala } = useTema();
  const { largura, alturaDaFigura } = useMedidas();
  const [tentadas, setTentadas] = useState<number[]>([]);
  const [resolvida, setResolvida] = useState(false);
  const certa = passo.opcoes.findIndex((o) => o.certa);
  const corpo = Math.round(16 * escala);
  const emFiguras = passo.opcoes[0].figura !== undefined;
  const ultima = tentadas[tentadas.length - 1];

  function resolver(dePrimeira: boolean, tentativas: number) {
    setResolvida(true);
    aoResponder(dePrimeira, tentativas);
  }

  function escolher(i: number) {
    setTentadas((t) => [...t, i]);
    if (i === certa) {
      hapticaAcerto();
      resolver(tentadas.length === 0, tentadas.length + 1);
    } else {
      hapticaErro();
    }
  }

  const retornoDoErro = (opcao: (typeof passo.opcoes)[number]) => (
    <Retorno key={tentadas.length} certo={false}>
      <Prosa tamanho={16}>{opcao.retorno}</Prosa>
      <LinkDeTexto cor={paleta.tinta} rotulo="Mostrar a resposta" onPress={() => resolver(false, tentadas.length)} />
    </Retorno>
  );

  return (
    <>
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      {passo.texto ? <Prosa>{passo.texto}</Prosa> : null}
      <VisualDoPasso visual={resolvida && passo.depois ? passo.depois : passo} largura={largura} alturaMax={alturaDaFigura} aberto={resolvida} />
      {emFiguras ? (
        <>
          <OpcoesEmFiguras opcoes={passo.opcoes} certa={certa} tentadas={tentadas} resolvida={resolvida} largura={largura} aoEscolher={escolher} />
          {!resolvida && ultima !== undefined ? retornoDoErro(passo.opcoes[ultima]) : null}
        </>
      ) : null}
      <View style={{ gap: espaco.s + 2 }}>
        {(emFiguras ? [] : passo.opcoes).map((opcao, i) => {
          const verde = resolvida && i === certa;
          const errada = tentadas.includes(i) && i !== certa;
          const ultimaErrada = !resolvida && errada && ultima === i;
          return (
            <View key={i} style={{ gap: espaco.s }}>
              <Pressionavel
                accessibilityRole="button"
                accessibilityLabel={verde ? `${opcao.texto}. Resposta certa.` : errada ? `${opcao.texto}. Você já tentou esta.` : undefined}
                disabled={resolvida || errada}
                onPress={() => escolher(i)}
                style={{
                  minHeight: 52,
                  borderWidth: 2,
                  borderRadius: 14,
                  paddingVertical: 12,
                  paddingHorizontal: espaco.l,
                  borderColor: verde ? paleta.ok : paleta.linha,
                  backgroundColor: verde ? paleta.okFundo : errada ? paleta.superficie2 : paleta.superficie,
                  gap: espaco.s,
                }}
              >
                <View style={{ flexDirection: 'row', alignItems: 'center', gap: espaco.s }}>
                  <Text
                    style={{
                      flex: 1,
                      fontFamily: verde ? fonte.corpoBold : fonte.corpoMedio,
                      fontSize: corpo,
                      lineHeight: Math.round(corpo * 1.35),
                      color: errada || (resolvida && !verde) ? paleta.tinta2 : paleta.tinta,
                    }}
                  >
                    {opcao.texto}
                  </Text>
                  {verde ? <Check size={20} color={paleta.ok} strokeWidth={3} /> : null}
                </View>
                {opcao.tracado ? (
                  <View style={{ backgroundColor: PAPEL, borderRadius: 10, padding: 8, alignSelf: 'flex-start' }}>
                    <LinhaDoTracado tracado={opcao.tracado} largura={Math.min(largura, 440) - 52} />
                  </View>
                ) : null}
                {opcao.ciclo ? (
                  <View style={{ backgroundColor: PAPEL, borderRadius: 10, padding: 8, alignSelf: 'flex-start' }}>
                    <LinhaDoCiclo ciclo={opcao.ciclo} largura={Math.min(largura, 440) - 52} />
                  </View>
                ) : null}
              </Pressionavel>
              {ultimaErrada ? retornoDoErro(opcao) : null}
            </View>
          );
        })}
      </View>
      {resolvida ? (
        <Retorno certo titulo={passo.opcoes[certa].retorno}>
          <Prosa tamanho={16}>{passo.explica}</Prosa>
          <Barras barras={passo.barras} />
        </Retorno>
      ) : null}
    </>
  );
}

export function acertouOAlvo(alvo: AlvoDeToque, x: number, y: number, razao: number): boolean {
  if ('raio' in alvo) return Math.hypot(x - alvo.x, (y - alvo.y) / razao) <= alvo.raio;
  return x >= alvo.x0 && x <= alvo.x1 && y >= alvo.y0 && y <= alvo.y1;
}

function Toque({ passo, aoResponder }: PropsDoPasso<PassoDe<'toque'>>) {
  const { paleta } = useTema();
  const { largura, alturaDaFigura } = useMedidas();
  const [erros, setErros] = useState<{ x: number; y: number; texto: string }[]>([]);
  const [resolvido, setResolvido] = useState(false);
  const ultimo = erros[erros.length - 1];

  function resolver(dePrimeira: boolean, tentativas: number) {
    setResolvido(true);
    aoResponder(dePrimeira, tentativas);
  }

  function tocar(x: number, y: number, razao: number) {
    if (resolvido) return;
    if (acertouOAlvo(passo.alvo, x, y, razao)) {
      hapticaAcerto();
      resolver(erros.length === 0, erros.length + 1);
      return;
    }
    hapticaErro();
    const zona = passo.zonas.find((z) => x >= z.x0 && x <= z.x1 && y >= z.y0 && y <= z.y1);
    setErros([...erros, { x, y, texto: zona?.texto ?? passo.perto }]);
  }

  const marcas = resolvido ? passo.depois : ultimo && passo.figura ? [...passo.marcas, { forma: 'ponto' as const, x: ultimo.x, y: ultimo.y, cor: 'neutra' as const }] : passo.marcas;
  return (
    <>
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      <Prosa>{passo.texto}</Prosa>
      <VisualDoPasso
        // Só depois da resposta o ciclo ganha a sombra e os nomes das fases.
        sombra={resolvido}
        visual={{ ...passo, figura: (resolvido && passo.figuraDepois) || passo.figura, marcas, ciclos: resolvido ? passo.ciclos.map((c) => ({ ...c, fases: true })) : passo.ciclos }}
        largura={largura}
        alturaMax={alturaDaFigura}
        sobre={({ w, h }) => (resolvido ? null : <AreaDeToque w={w} h={h} rotulo={`${passo.titulo} Toque na figura.`} aoTocar={(x, y) => tocar(x, y, w / h)} />)}
      />
      {!resolvido && ultimo ? (
        <Retorno key={erros.length} certo={false}>
          <Prosa tamanho={16}>{ultimo.texto}</Prosa>
          <LinkDeTexto cor={paleta.tinta} rotulo="Mostrar onde fica" onPress={() => resolver(false, erros.length)} />
        </Retorno>
      ) : null}
      {resolvido ? (
        <Retorno certo titulo={erros.length === 0 ? 'Isso, de primeira.' : 'É aqui.'}>
          <Prosa tamanho={16}>{passo.explica}</Prosa>
        </Retorno>
      ) : (
        // Quem não consegue tocar em um ponto da figura também precisa avançar.
        !ultimo && <LinkDeTexto rotulo="Mostrar onde fica" onPress={() => resolver(false, 0)} />
      )}
    </>
  );
}

const INTERVALO_DA_BATIDA_MS = 860; // cerca de 70 por minuto

/** Quão forte a batida chega ao dedo: 1 sobre o ictus, 0 fora do alcance. */
export function forcaDaBatida(distancia: number, raio: number, alcance: number): number {
  if (distancia <= raio) return 1;
  if (distancia >= alcance) return 0;
  return (1 - (distancia - raio) / (alcance - raio)) ** 1.5 * 0.85;
}

function Procura({ passo, aoResponder }: PropsDoPasso<PassoDe<'procura'>>) {
  const { paleta, escala } = useTema();
  const { largura, alturaDaFigura } = useMedidas();
  const reduzido = useReducedMotion();
  const razao = FIGURAS_DE_AULA[passo.figura].razao;
  const [dedo, setDedo] = useState<{ x: number; y: number } | null>(null);
  const [achou, setAchou] = useState(false);
  const pulso = useRef(new Animated.Value(0)).current;
  const forca = dedo ? forcaDaBatida(Math.hypot(dedo.x - passo.alvo.x, (dedo.y - passo.alvo.y) / razao), passo.alvo.raio, passo.alcance) : 0;
  const forcaRef = useRef(0);
  forcaRef.current = forca;
  const palpando = dedo !== null && !achou;

  function resolver(sozinho: boolean) {
    setAchou(true);
    setDedo(null);
    if (sozinho) hapticaAcerto();
    aoResponder(sozinho, 1);
  }

  useEffect(() => {
    if (!palpando) return;
    let sobreOAlvo = 0;
    const bater = () => {
      const f = forcaRef.current;
      if (f > 0.05) hapticaBatida(f);
      if (reduzido === false) {
        pulso.setValue(1);
        Animated.timing(pulso, { toValue: 0, duration: 420, useNativeDriver: false }).start();
      }
      sobreOAlvo = f === 1 ? sobreOAlvo + 1 : 0;
      if (sobreOAlvo >= 2) resolver(true);
    };
    const id = setInterval(bater, INTERVALO_DA_BATIDA_MS);
    return () => clearInterval(id);
    // `resolver` só usa setters e o retorno da aula, estáveis durante a palpação.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [palpando, reduzido]);

  const mover = (w: number, h: number) => (e: { nativeEvent: { locationX: number; locationY: number } }) =>
    setDedo({ x: Math.min(1, Math.max(0, e.nativeEvent.locationX / w)), y: Math.min(1, Math.max(0, e.nativeEvent.locationY / h)) });

  return (
    <>
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      <Prosa>{passo.texto}</Prosa>
      <FiguraAula figura={(achou && passo.figuraDepois) || passo.figura} marcas={achou ? passo.depois : []} largura={largura} alturaMax={alturaDaFigura}>
        {({ w, h }) =>
          achou ? null : (
            <>
              {dedo ? (
                <Animated.View
                  style={{
                    pointerEvents: 'none',
                    position: 'absolute',
                    left: dedo.x * w - 36,
                    top: dedo.y * h - 36,
                    width: 72,
                    height: 72,
                    borderRadius: 36,
                    borderWidth: 4,
                    borderColor: COR_DA_MARCA.alerta,
                    opacity: 0.2 + forca * 0.8,
                    transform: [{ scale: pulso.interpolate({ inputRange: [0, 1], outputRange: [0.85, 0.85 + 0.5 * forca] }) }],
                  }}
                />
              ) : null}
              <View
                accessible
                accessibilityLabel="Arraste o dedo pelo tórax até sentir a batida mais forte"
                onStartShouldSetResponder={() => true}
                onMoveShouldSetResponder={() => true}
                onResponderTerminationRequest={() => false}
                onResponderGrant={mover(w, h)}
                onResponderMove={mover(w, h)}
                onResponderRelease={() => setDedo(null)}
                onResponderTerminate={() => setDedo(null)}
                // Na web, sem isto o navegador rola a página em vez de palpar.
                style={[StyleSheet.absoluteFill, { cursor: 'pointer', touchAction: 'none' } as object]}
              />
            </>
          )
        }
      </FiguraAula>
      {achou ? (
        <Retorno certo titulo="É aqui.">
          <Prosa tamanho={16}>{passo.explica}</Prosa>
        </Retorno>
      ) : (
        <View>
          <Text style={{ fontFamily: fonte.corpoBold, fontSize: Math.round(14 * escala), color: paleta.tinta, marginBottom: 6 }}>{passo.medidor}</Text>
          <View
            accessible
            accessibilityRole="progressbar"
            accessibilityLabel={passo.medidor}
            aria-valuemin={0}
            aria-valuemax={100}
            aria-valuenow={Math.round(forca * 100)}
            style={{ height: 14, borderRadius: 7, backgroundColor: paleta.superficie2, overflow: 'hidden' }}
          >
            <Animated.View
              style={{
                height: 14,
                borderRadius: 7,
                backgroundColor: paleta.acento,
                width: pulso.interpolate({ inputRange: [0, 1], outputRange: [`${forca * (reduzido === false ? 45 : 100)}%`, `${forca * 100}%`] }),
              }}
            />
          </View>
          <LinkDeTexto rotulo="Mostrar onde bate" onPress={() => resolver(false)} />
        </View>
      )}
    </>
  );
}

function Simula({ passo, aoResponder, jaVencido, registrarInicio }: PropsDoPasso<PassoDe<'simula'>>) {
  const { paleta, escala } = useTema();
  const { largura, alturaDaFigura } = useMedidas();
  const [i, setI] = useState(0);
  const [t, setT] = useState(0);
  const [rodada, setRodada] = useState(0); // cada rodada recomeça o relógio
  const [rodando, setRodando] = useState(false);
  const [vistos, setVistos] = useState<ReadonlySet<number>>(new Set());
  const [voltou] = useState(jaVencido);
  const estado = passo.estados[i];
  const acabou = !rodando && t >= passo.segundos;
  const falta = passo.estados.findIndex((_, k) => !vistos.has(k));

  function rodar(k: number) {
    setI(k);
    setT(0);
    setRodando(true);
    setRodada((n) => n + 1);
    // O aluno pode seguir quando quiser: a simulação não prende.
    aoResponder(true, 1);
  }

  useEffect(() => {
    registrarInicio?.(() => rodar(0));
    // `rodar` só usa setters e o retorno da aula.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    if (rodada === 0) return;
    const inicio = Date.now();
    let quadro = 0;
    const andar = () => {
      const s = (Date.now() - inicio) / 1000;
      if (s >= passo.segundos) {
        setT(passo.segundos);
        setRodando(false);
        setVistos((v) => new Set(v).add(i));
        aoResponder(true, 1);
        return;
      }
      setT(s);
      quadro = requestAnimationFrame(andar);
    };
    quadro = requestAnimationFrame(andar);
    return () => cancelAnimationFrame(quadro);
    // Só a rodada recomeça o relógio.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [rodada]);

  const fase = rodando ? [...passo.fases].reverse().find(([s]) => s <= t)?.[1] : undefined;
  return (
    <>
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      <Prosa>{passo.texto}</Prosa>
      <Abas nomes={passo.estados.map((e) => e.nome)} ativa={i} rotulo={passo.titulo} aoEscolher={rodar} />
      <FiguraAula
        figura={passo.figura}
        largura={largura}
        alturaMax={alturaDaFigura}
        desenho={({ w, h }) => <DesenhoDaColuna nivel={nivelEm(estado.niveis, t)} w={w} h={h} />}
      />
      <View style={{ height: 8, borderRadius: 4, backgroundColor: paleta.superficie2, overflow: 'hidden' }}>
        <View style={{ height: 8, width: `${(t / passo.segundos) * 100}%`, backgroundColor: paleta.acento }} />
      </View>
      {acabou ? (
        <>
          <Retorno certo titulo={estado.nome}>
            <Prosa tamanho={16}>{estado.texto}</Prosa>
          </Retorno>
          <BotaoGrande
            secundario
            rotulo={falta >= 0 ? `Ver também: ${passo.estados[falta].nome}` : 'Ver de novo'}
            onPress={() => rodar(falta >= 0 ? falta : i)}
          />
        </>
      ) : rodando || !voltou ? (
        <Text accessibilityLiveRegion="polite" style={{ minHeight: 24, fontFamily: fonte.corpoBold, fontSize: Math.round(16 * escala), color: paleta.tinta }}>
          {fase ?? ''}
        </Text>
      ) : (
        <BotaoGrande secundario rotulo={passo.botao} onPress={() => rodar(i)} />
      )}
    </>
  );
}

export function PassoView({ passo, aoResponder, jaVencido, registrarInicio }: PropsDoPasso<Passo>) {
  switch (passo.tipo) {
    case 'mostra':
      return <Mostra passo={passo} aoResponder={aoResponder} />;
    case 'compara':
      return <Compara passo={passo} aoResponder={aoResponder} />;
    case 'pergunta':
      return <Pergunta passo={passo} aoResponder={aoResponder} />;
    case 'toque':
      return <Toque passo={passo} aoResponder={aoResponder} />;
    case 'procura':
      return <Procura passo={passo} aoResponder={aoResponder} />;
    case 'examina':
      return <Examina passo={passo} aoResponder={aoResponder} />;
    case 'ordena':
      return <Ordena passo={passo} aoResponder={aoResponder} />;
    case 'pressao':
      return <Pressao passo={passo} aoResponder={aoResponder} />;
    case 'conversa':
      return <Conversa passo={passo} aoResponder={aoResponder} />;
    case 'escuta':
      return passo.ausculta ? <AuscultaLonga passo={passo} ausculta={passo.ausculta} aoResponder={aoResponder} /> : <Escuta passo={passo} aoResponder={aoResponder} />;
    case 'simula':
      return <Simula passo={passo} aoResponder={aoResponder} jaVencido={jaVencido} registrarInicio={registrarInicio} />;
    case 'fim':
      return null; // a tela da aula monta o fecho, que tem placar e saídas
  }
}
