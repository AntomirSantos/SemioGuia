import { useEffect, useMemo, useRef, useState, type RefObject } from 'react';
import { Text, View, type ScrollView } from 'react-native';
import { router } from 'expo-router';
import { ChevronDown, ChevronUp } from 'lucide-react-native';
import { track } from '../analytics/analytics';
import { ConteudoDoBloco } from '../blocos/Bloco';
import { FiguraQueAmplia } from '../blocos/Ilustracao';
import { LeituraDeFicha } from '../blocos/leitura';
import { avisoDoSom } from '../config/sons';
import { chavesDosBlocos, type Aula, type Gaveta } from '../content/aulaSchema';
import type { Bloco, Topico } from '../content/schema';
import { EntradaAnimada } from '../design/EntradaAnimada';
import { Pressionavel } from '../design/movimento';
import { rolarPara } from '../design/rolarPara';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte } from '../design/tokens';
import { useReducedMotion } from '../design/useReducedMotion';
import { useProgresso } from '../progress/ProgressContext';
import { useSync } from '../sync/orquestrador';
import { PREF_FICHA_COMPLETA } from './estado';
import { Abas, BotaoDeSom, BotaoGrande, LinkDeTexto, Prosa } from './pecas';

function Itens({ itens, numerados }: { itens: string[]; numerados: boolean }) {
  const { paleta, escala } = useTema();
  const n = Math.round(16 * escala);
  return (
    <View style={{ gap: espaco.s }}>
      {itens.map((item, i) => (
        <View key={i} style={{ flexDirection: 'row' }}>
          <Text style={{ width: 24, fontFamily: fonte.corpoForte, fontSize: n, lineHeight: Math.round(n * 1.45), color: paleta.acentoTinta }}>{numerados ? i + 1 : '•'}</Text>
          <View style={{ flex: 1 }}>
            <Prosa tamanho={16}>{item}</Prosa>
          </View>
        </View>
      ))}
    </View>
  );
}

function GavetaView({
  gaveta,
  blocos,
  topicoId,
  completa,
  aberta,
  abrirTexto,
  aoAlternar,
  legendas,
}: {
  gaveta: Gaveta;
  blocos: Bloco[];
  topicoId: string;
  completa: boolean;
  aberta: boolean;
  /** A gaveta veio de um link direto: já mostra o texto do guia. */
  abrirTexto: boolean;
  aoAlternar: () => void;
  legendas: Map<string, string>;
}) {
  const { paleta, escala } = useTema();
  const [texto, setTexto] = useState(false);
  const mostraTexto = completa || texto || abrirTexto;
  const Seta = aberta ? ChevronUp : ChevronDown;
  return (
    <View style={{ borderTopWidth: 1, borderTopColor: paleta.linha }}>
      <Pressionavel
        accessibilityRole="button"
        aria-expanded={aberta}
        onPress={aoAlternar}
        style={{ flexDirection: 'row', alignItems: 'center', gap: espaco.m, minHeight: 60, paddingVertical: espaco.m }}
      >
        <View style={{ flex: 1 }}>
          <Text style={{ fontFamily: fonte.corpoBold, fontSize: Math.round(17 * escala), color: paleta.tinta }}>{gaveta.titulo}</Text>
          {aberta ? null : (
            <Text style={{ fontFamily: fonte.corpo, fontSize: Math.round(14 * escala), lineHeight: Math.round(20 * escala), color: paleta.tinta2, marginTop: 2 }}>{gaveta.resumo}</Text>
          )}
        </View>
        <Seta size={20} color={paleta.acentoTinta} />
      </Pressionavel>
      {aberta ? (
        <EntradaAnimada>
          <View style={{ paddingBottom: espaco.xl, gap: espaco.m }}>
            {gaveta.texto ? <Prosa tamanho={16}>{gaveta.texto}</Prosa> : null}
            {gaveta.passos.length > 0 ? <Itens itens={gaveta.passos} numerados /> : null}
            {gaveta.pontos.length > 0 ? <Itens itens={gaveta.pontos} numerados={false} /> : null}
            {/* No texto completo a figura já vem no lugar dela, com a legenda. */}
            {gaveta.imagem && !mostraTexto ? <FiguraQueAmplia imagem={gaveta.imagem} legenda={legendas.get(gaveta.imagem) ?? gaveta.titulo} /> : null}
            {mostraTexto ? null : gaveta.sons.map((s, i, todos) => (
              <BotaoDeSom key={s.arquivo} arquivo={s.arquivo} nome={s.nome} aviso={!todos[i + 1] || avisoDoSom(todos[i + 1].arquivo) !== avisoDoSom(s.arquivo)} />
            ))}
            {mostraTexto ? (
              <LeituraDeFicha>
                <View style={{ borderTopWidth: 1, borderTopColor: paleta.linha, paddingTop: espaco.m }}>
                  <Text style={{ fontFamily: fonte.corpoForte, fontSize: Math.round(13 * escala), color: paleta.tinta2 }}>Texto do guia</Text>
                  {blocos.map((b, i) => (
                    <ConteudoDoBloco key={i} bloco={b} topicoId={topicoId} />
                  ))}
                </View>
              </LeituraDeFicha>
            ) : (
              <LinkDeTexto rotulo="Ler o texto completo" onPress={() => setTexto(true)} />
            )}
          </View>
        </EntradaAnimada>
      ) : null}
    </View>
  );
}

// Ficha de consulta: o essencial em três linhas e uma figura, e o resto do
// tópico em gavetas com nome. O interruptor "Completo" abre o texto do guia
// inteiro dentro delas: nada do que foi revisado sai do app.
export function Ficha({ aula, topico, ancora, scrollRef }: { aula: Aula; topico: Topico; ancora?: string; scrollRef: RefObject<ScrollView | null> }) {
  const { paleta, escala } = useTema();
  const progresso = useProgresso();
  const { notificarEscrita } = useSync();
  const reduzido = useReducedMotion();
  const { ficha } = aula;

  const porChave = useMemo(() => {
    const chaves = chavesDosBlocos(topico.blocos);
    return new Map(chaves.map((c, i) => [c, topico.blocos[i]]));
  }, [topico]);
  const legendas = useMemo(
    () => new Map(topico.blocos.flatMap((b) => (b.tipo === 'ilustracao' ? [[b.imagem, b.legenda] as const] : []))),
    [topico],
  );
  const daAncora = ancora ? ficha.gavetas.findIndex((g) => g.blocos.includes(ancora)) : -1;

  const [completa, setCompleta] = useState(false);
  const [abertas, setAbertas] = useState<ReadonlySet<number>>(() => new Set(daAncora >= 0 ? [daAncora] : []));
  const alvo = useRef<View>(null);
  const jaRolou = useRef(false);

  useEffect(() => {
    let ativo = true;
    progresso
      .obterPreferencia(PREF_FICHA_COMPLETA)
      .then((v) => {
        if (ativo && v === 'sim') setCompleta(true);
      })
      .catch(() => {});
    return () => {
      ativo = false;
    };
  }, [progresso]);

  function escolherModo(i: number) {
    setCompleta(i === 1);
    progresso.definirPreferencia(PREF_FICHA_COMPLETA, i === 1 ? 'sim' : 'nao').catch(() => {}).finally(() => notificarEscrita());
  }

  function alternar(i: number) {
    const abrindo = !abertas.has(i);
    setAbertas((a) => {
      const novo = new Set(a);
      if (!novo.delete(i)) novo.add(i);
      return novo;
    });
    if (abrindo) track('ficha_gaveta_aberta', { topicoId: topico.id, gaveta: ficha.gavetas[i].titulo, completa });
  }

  const quiz = topico.blocos.find((b) => b.tipo === 'quiz');
  const visiveis = ficha.gavetas.map((g, i) => ({ g, i })).filter(({ g, i }) => completa || g.nivel === 'essencial' || i === daAncora);
  const escondidas = ficha.gavetas.length - visiveis.length;

  return (
    <View style={{ gap: espaco.l }}>
      <View style={{ gap: espaco.s }}>
        {ficha.linhas.map((l, i) => (
          <View key={i} style={{ flexDirection: 'row', gap: espaco.m }}>
            <View style={{ width: 4, borderRadius: 2, backgroundColor: paleta.acento }} />
            <View style={{ flex: 1, paddingVertical: 2 }}>
              <Prosa>{l}</Prosa>
            </View>
          </View>
        ))}
      </View>
      <View>
        <FiguraQueAmplia imagem={ficha.imagem} legenda={legendas.get(ficha.imagem) ?? topico.titulo} />
        <Text style={{ fontFamily: fonte.corpo, fontSize: Math.round(13 * escala), color: paleta.tinta2, marginTop: 6 }}>Toque na figura para ampliar.</Text>
      </View>
      <Abas nomes={['Essencial', 'Completo']} ativa={completa ? 1 : 0} aoEscolher={escolherModo} rotulo="Quanto mostrar" />
      <View style={{ borderBottomWidth: 1, borderBottomColor: paleta.linha }}>
        {visiveis.map(({ g, i }) => (
          <View
            key={g.titulo}
            ref={i === daAncora ? alvo : undefined}
            onLayout={
              i === daAncora
                ? () => {
                    if (jaRolou.current) return;
                    jaRolou.current = true;
                    setTimeout(() => rolarPara(scrollRef.current, alvo.current, reduzido === false), 300);
                  }
                : undefined
            }
          >
            <GavetaView
              gaveta={g}
              blocos={g.blocos.flatMap((c) => porChave.get(c) ?? [])}
              topicoId={topico.id}
              completa={completa}
              aberta={abertas.has(i)}
              abrirTexto={i === daAncora}
              aoAlternar={() => alternar(i)}
              legendas={legendas}
            />
          </View>
        ))}
      </View>
      {escondidas > 0 ? (
        <LinkDeTexto rotulo={escondidas === 1 ? 'Mostrar mais 1 gaveta' : `Mostrar mais ${escondidas} gavetas`} onPress={() => escolherModo(1)} />
      ) : null}
      {quiz?.tipo === 'quiz' ? <BotaoGrande rotulo={`Praticar: ${quiz.perguntas.length} questões`} onPress={() => router.push(`/quiz/${topico.id}`)} /> : null}
    </View>
  );
}
