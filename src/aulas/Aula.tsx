import { useCallback, useEffect, useRef, useState } from 'react';
import { AccessibilityInfo, ScrollView, Text, View } from 'react-native';
import { router } from 'expo-router';
import { ChevronLeft, X } from 'lucide-react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { track } from '../analytics/analytics';
import { ehPassoDeResposta, type Aula, type PassoDe } from '../content/aulaSchema';
import { useAula, useProximaAula, useTopico } from '../content/ContentContext';
import type { Topico } from '../content/schema';
import { EntradaAnimada } from '../design/EntradaAnimada';
import { hapticaConclusao } from '../design/feedbackTatil';
import { Pressionavel } from '../design/movimento';
import { revelar } from '../design/rolarPara';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte } from '../design/tokens';
import { useReducedMotion } from '../design/useReducedMotion';
import { FolhaFeedback } from '../feedback/FolhaFeedback';
import { useProgresso } from '../progress/ProgressContext';
import { useAcoesDoTopico } from '../progress/useAcoesDoTopico';
import { agoraIso } from '../revisao/hoje';
import { useSync } from '../sync/orquestrador';
import { ESTADO_INICIAL, chaveDaAula, escreverEstado, lerEstado, type EstadoDaAula } from './estado';
import { LARGURA_DA_AULA } from './medidas';
import { PassoView } from './passos';
import { BotaoGrande, LinkDeTexto, Prosa, RevelarContext, TituloDoPasso } from './pecas';

const O_QUE_FALTA: Partial<Record<Aula['passos'][number]['tipo'], string>> = {
  pergunta: 'Escolha uma opção',
  toque: 'Toque na figura',
  procura: 'Procure a batida',
  examina: 'Examine e responda',
  ordena: 'Complete a ordem',
  pressao: 'Meça a pressão',
  conversa: 'Escolha o que dizer',
  escuta: 'Ouça primeiro',
};

function sairParaOTopico(topicoId: string) {
  if (router.canGoBack?.() ?? true) router.back();
  else router.replace(`/topico/${topicoId}`);
}

function BotaoRedondo({ rotulo, onPress, children }: { rotulo: string; onPress: () => void; children: React.ReactNode }) {
  const { paleta } = useTema();
  return (
    <Pressionavel
      accessibilityRole="button"
      accessibilityLabel={rotulo}
      onPress={onPress}
      hitSlop={6}
      style={{ width: 44, height: 44, borderRadius: 22, alignItems: 'center', justifyContent: 'center', backgroundColor: paleta.superficie2 }}
    >
      {children}
    </Pressionavel>
  );
}

function Fecho({
  passo,
  acertos,
  total,
  erros,
  revisando,
  aoRever,
  aoContar,
}: {
  passo: PassoDe<'fim'>;
  acertos: number;
  total: number;
  erros: number;
  /** A volta só pelos passos que travaram: aí o placar já não é "de primeira". */
  revisando: boolean;
  aoRever: () => void;
  aoContar: () => void;
}) {
  const { paleta, escala } = useTema();
  const n = Math.round(17 * escala);
  return (
    <>
      <TituloDoPasso>{passo.titulo}</TituloDoPasso>
      <Prosa>{passo.desfecho}</Prosa>
      <View style={{ borderTopWidth: 2.5, borderTopColor: paleta.tinta, paddingTop: espaco.m, gap: espaco.m }}>
        <Text style={{ fontFamily: fonte.corpoForte, fontSize: n, color: paleta.tinta }}>Três frases para levar</Text>
        {passo.linhas.map((l, i) => (
          <View key={i} style={{ flexDirection: 'row', gap: espaco.m }}>
            <Text style={{ width: 20, fontFamily: fonte.corpoForte, fontSize: n, lineHeight: Math.round(n * 1.45), color: paleta.acentoTinta }}>{i + 1}</Text>
            <View style={{ flex: 1 }}>
              <Prosa>{l}</Prosa>
            </View>
          </View>
        ))}
      </View>
      <View style={{ borderRadius: 14, backgroundColor: paleta.superficie2, padding: espaco.l, gap: espaco.s }}>
        <Text style={{ fontFamily: fonte.corpoBold, fontSize: n, color: paleta.tinta }}>
          {revisando ? `${acertos} de ${total} perguntas resolvidas` : `${acertos} de ${total} de primeira`}
        </Text>
        <Prosa tamanho={15} cor={paleta.tinta2}>
          {erros > 0 ? 'Rever agora só o que travou fixa mais do que refazer tudo.' : 'O tópico entrou na sua revisão espaçada: as perguntas voltam a partir de amanhã.'}
        </Prosa>
        {erros > 0 ? <BotaoGrande secundario rotulo={erros === 1 ? 'Rever o que travou' : `Rever os ${erros} que travaram`} onPress={aoRever} /> : null}
      </View>
      <LinkDeTexto rotulo="Contar onde esta aula travou" onPress={aoContar} />
    </>
  );
}

function AulaAberta({ aula, topico, rever }: { aula: Aula; topico: Topico; rever: boolean }) {
  const { paleta, escala } = useTema();
  const insets = useSafeAreaInsets();
  const reduzido = useReducedMotion();
  const progresso = useProgresso();
  const { notificarEscrita } = useSync();
  const { definirEstudado } = useAcoesDoTopico(topico.id, topico);
  const proxima = useProximaAula(topico.id);
  const scroll = useRef<ScrollView>(null);
  const iniciar = useRef<(() => void) | null>(null);
  const janela = useRef({ y: 0, altura: 0 });
  const trazerParaATela = useCallback(
    (no: View | null) => {
      setTimeout(() => revelar(scroll.current, no, janela.current, reduzido === false), 120);
    },
    [reduzido],
  );

  const todos = aula.passos.map((_, i) => i);
  const ultimo = todos.length - 1;
  const [estado, setEstado] = useState<EstadoDaAula | null>(null);
  const [fila, setFila] = useState(todos);
  const [pos, setPos] = useState(0);
  const [resolvidos, setResolvidos] = useState<ReadonlySet<number>>(new Set());
  const [contando, setContando] = useState(false);

  // Retoma de onde parou. Aula já terminada recomeça, ou abre só o que travou.
  useEffect(() => {
    let ativo = true;
    progresso
      .obterPreferencia(chaveDaAula(topico.id))
      .catch(() => null)
      .then((valor) => {
        if (!ativo) return;
        const lido = lerEstado(valor, aula);
        if (rever && lido.erros.length > 0) {
          setEstado(lido);
          setFila([...lido.erros, ultimo]);
          return;
        }
        const inicio = lido.concluidaEm ? ESTADO_INICIAL : lido;
        setEstado(inicio);
        setPos(inicio.passo);
        // O que ficou para trás já foi respondido: voltar não prende o aluno.
        setResolvidos(new Set(todos.slice(0, inicio.passo)));
        track('aula_iniciada', { topicoId: topico.id, passo: inicio.passo + 1 });
      });
    return () => {
      ativo = false;
    };
    // Só na abertura: `todos` e `ultimo` derivam da aula, que não muda.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [aula, topico.id]);

  const indice = fila[pos];
  const passo = aula.passos[indice];

  useEffect(() => {
    if (!estado) return;
    scroll.current?.scrollTo({ y: 0, animated: false });
    AccessibilityInfo.announceForAccessibility?.(`Passo ${pos + 1} de ${fila.length}`);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [pos, fila]);

  if (!estado) return <View style={{ flex: 1, backgroundColor: paleta.fundo }} />;
  const atual = estado;

  function guardar(novo: EstadoDaAula) {
    setEstado(novo);
    progresso.definirPreferencia(chaveDaAula(topico.id), escreverEstado(novo)).catch(() => {}).finally(() => notificarEscrita());
  }

  function responder(certoDePrimeira: boolean, tentativas: number) {
    setResolvidos((r) => new Set(r).add(indice));
    if (ehPassoDeResposta(passo)) {
      track('aula_respondida', { topicoId: topico.id, passo: indice + 1, certo: certoDePrimeira, tentativas });
      const outros = atual.erros.filter((i) => i !== indice);
      // Voltar e acertar um passo que travou não apaga o registro: só a revisão apaga.
      const revisando = fila.length !== todos.length;
      const erros = certoDePrimeira ? (revisando ? outros : atual.erros) : [...outros, indice].sort((a, b) => a - b);
      guardar({ ...atual, erros });
    }
    // O que a mão faz a cada segundo aparece abaixo da figura. Nos outros
    // passos, o próprio retorno se traz para a tela.
    if (passo.tipo === 'simula') setTimeout(() => scroll.current?.scrollToEnd({ animated: reduzido === false }), 120);
  }

  function irPara(novaPos: number) {
    setPos(novaPos);
    const destino = fila[novaPos];
    if (fila.length !== todos.length) return;
    if (destino !== ultimo) {
      guardar({ ...atual, passo: destino });
      return;
    }
    guardar({ passo: 0, erros: atual.erros, concluidaEm: agoraIso() });
    definirEstudado(true);
    hapticaConclusao();
    track('aula_concluida', { topicoId: topico.id, acertos: total - atual.erros.length, total });
  }

  const total = aula.passos.filter(ehPassoDeResposta).length;
  const noFim = passo.tipo === 'fim';
  const falta = resolvidos.has(indice) ? undefined : O_QUE_FALTA[passo.tipo];

  return (
    <View style={{ flex: 1, backgroundColor: paleta.fundo, paddingTop: insets.top + espaco.s }}>
      <View style={{ width: '100%', maxWidth: LARGURA_DA_AULA + espaco.xl * 2, alignSelf: 'center', flexDirection: 'row', alignItems: 'center', gap: espaco.m, paddingHorizontal: espaco.xl, paddingBottom: espaco.s }}>
        <BotaoRedondo rotulo="Fechar a aula" onPress={() => sairParaOTopico(topico.id)}>
          <X size={21} color={paleta.tinta} />
        </BotaoRedondo>
        <View
          accessible
          accessibilityRole="progressbar"
          accessibilityLabel={`Passo ${pos + 1} de ${fila.length}`}
          aria-valuemin={1}
          aria-valuemax={fila.length}
          aria-valuenow={pos + 1}
          style={{ flex: 1, flexDirection: 'row', gap: 3 }}
        >
          {fila.map((_, i) => (
            <View key={i} style={{ flex: 1, height: 6, borderRadius: 3, backgroundColor: i <= pos ? paleta.acento : paleta.linha }} />
          ))}
        </View>
        <Text style={{ fontFamily: fonte.corpoBold, fontSize: Math.round(14 * escala), color: paleta.tinta2 }}>{`${pos + 1} de ${fila.length}`}</Text>
      </View>

      <ScrollView
        ref={scroll}
        style={{ flex: 1 }}
        onLayout={(e) => {
          janela.current.altura = e.nativeEvent.layout.height;
        }}
        onScroll={(e) => {
          janela.current.y = e.nativeEvent.contentOffset.y;
        }}
        scrollEventThrottle={32}
        contentContainerStyle={{ width: '100%', maxWidth: LARGURA_DA_AULA + espaco.xl * 2, alignSelf: 'center', paddingHorizontal: espaco.xl, paddingTop: espaco.m, paddingBottom: espaco.xxl }}
      >
        <EntradaAnimada key={`${fila.length}-${pos}`} eixo="x">
          <View style={{ gap: espaco.l }}>
            {passo.tipo === 'fim' ? (
              <Fecho
                passo={passo}
                acertos={total - atual.erros.length}
                total={total}
                erros={atual.erros.length}
                revisando={fila.length !== todos.length}
                aoContar={() => setContando(true)}
                aoRever={() => {
                  setFila([...atual.erros, ultimo]);
                  setResolvidos(new Set());
                  setPos(0);
                }}
              />
            ) : (
              <RevelarContext.Provider value={trazerParaATela}>
                <PassoView
                  passo={passo}
                  aoResponder={responder}
                  jaVencido={resolvidos.has(indice)}
                  registrarInicio={(f) => {
                    iniciar.current = f;
                  }}
                />
              </RevelarContext.Provider>
            )}
          </View>
        </EntradaAnimada>
      </ScrollView>

      <View style={{ borderTopWidth: 1, borderTopColor: paleta.linha, paddingTop: espaco.m, paddingBottom: insets.bottom + espaco.m }}>
        <View style={{ width: '100%', maxWidth: LARGURA_DA_AULA + espaco.xl * 2, alignSelf: 'center', paddingHorizontal: espaco.xl, flexDirection: 'row', alignItems: 'center', gap: espaco.m }}>
          {pos > 0 && !noFim ? (
            <BotaoRedondo rotulo="Passo anterior" onPress={() => irPara(pos - 1)}>
              <ChevronLeft size={22} color={paleta.tinta} />
            </BotaoRedondo>
          ) : null}
          <View style={{ flex: 1, gap: espaco.s }}>
            {noFim && proxima ? <BotaoGrande rotulo={`Próxima aula: ${proxima.titulo}`} onPress={() => router.replace(`/topico/${proxima.id}`)} /> : null}
            {noFim ? (
              <BotaoGrande secundario={!!proxima} rotulo="Ver a ficha de consulta" onPress={() => sairParaOTopico(topico.id)} />
            ) : passo.tipo === 'simula' && !resolvidos.has(indice) ? (
              <BotaoGrande rotulo={passo.botao} onPress={() => iniciar.current?.()} />
            ) : (
              <BotaoGrande rotulo={falta ?? 'Continuar'} desligado={!!falta} onPress={() => irPara(pos + 1)} />
            )}
          </View>
        </View>
      </View>
      <FolhaFeedback visivel={contando} aoFechar={() => setContando(false)} topicoId={topico.id} />
    </View>
  );
}

export function TelaAula({ topicoId, rever = false }: { topicoId: string; rever?: boolean }) {
  const { paleta } = useTema();
  const insets = useSafeAreaInsets();
  const aula = useAula(topicoId);
  const topico = useTopico(topicoId);
  if (!aula || !topico) {
    return (
      <View style={{ flex: 1, backgroundColor: paleta.fundo, padding: espaco.xl, paddingTop: insets.top + espaco.xl, gap: espaco.l }}>
        <TituloDoPasso>Aula não encontrada</TituloDoPasso>
        <BotaoGrande rotulo="Voltar" onPress={() => sairParaOTopico(topicoId)} />
      </View>
    );
  }
  return <AulaAberta key={topicoId} aula={aula} topico={topico} rever={rever} />;
}
