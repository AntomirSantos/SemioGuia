import { useCallback, useEffect, useRef, useState } from 'react';
import { ScrollView, Text, View } from 'react-native';
import { router } from 'expo-router';
import { CheckCircle2, Clock, Heart } from 'lucide-react-native';
import { track } from '../analytics/analytics';
import type { Aula } from '../content/aulaSchema';
import type { Topico } from '../content/schema';
import { Cabecalho } from '../design/Cabecalho';
import { EntradaAnimada } from '../design/EntradaAnimada';
import { Pressionavel } from '../design/movimento';
import { Tela } from '../design/Tela';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte, raio, tipo } from '../design/tokens';
import { FolhaFeedback } from '../feedback/FolhaFeedback';
import { useProgresso } from '../progress/ProgressContext';
import { useAcoesDoTopico } from '../progress/useAcoesDoTopico';
import { useDadosAoFocar } from '../progress/useDadosAoFocar';
import { useSync } from '../sync/orquestrador';
import { FiguraAula } from './FiguraAula';
import { Ficha } from './Ficha';
import { ESTADO_INICIAL, chaveDaAula, lerEstado, type EstadoDaAula } from './estado';
import { LARGURA_DA_AULA, useMedidas } from './medidas';
import { Abas, BotaoGrande, LinkDeTexto, Prosa, TituloDoPasso } from './pecas';

function Capa({ aula, estado, aoAbrir, aoConsultar }: { aula: Aula; estado: EstadoDaAula; aoAbrir: (rever: boolean) => void; aoConsultar: () => void }) {
  const { paleta, escala } = useTema();
  const { largura, alturaDaFigura } = useMedidas();
  const pequeno = Math.round(14 * escala);
  const feita = estado.concluidaEm !== null;
  return (
    <View style={{ gap: espaco.l }}>
      <FiguraAula figura={aula.caso.figura} largura={largura} alturaMax={Math.round(alturaDaFigura * 0.8)} />
      <View style={{ gap: espaco.s }}>
        <TituloDoPasso>{aula.caso.titulo}</TituloDoPasso>
        <Prosa>{aula.caso.texto}</Prosa>
      </View>
      {/* O botão vem antes dos detalhes: precisa aparecer sem rolar. */}
      {feita ? (
        <View style={{ gap: espaco.s }}>
          <View style={{ flexDirection: 'row', alignItems: 'center', gap: espaco.s }}>
            <CheckCircle2 size={18} color={paleta.ok} />
            <Text style={{ fontFamily: fonte.corpoBold, fontSize: Math.round(15 * escala), color: paleta.ok }}>Aula concluída</Text>
          </View>
          {estado.erros.length > 0 ? (
            <BotaoGrande rotulo={estado.erros.length === 1 ? 'Rever o que travou' : `Rever os ${estado.erros.length} que travaram`} onPress={() => aoAbrir(true)} />
          ) : null}
          <BotaoGrande secundario={estado.erros.length > 0} rotulo="Fazer de novo" onPress={() => aoAbrir(false)} />
        </View>
      ) : (
        <BotaoGrande rotulo={estado.passo > 0 ? `Continuar do passo ${estado.passo + 1}` : 'Começar'} onPress={() => aoAbrir(false)} />
      )}
      <View style={{ flexDirection: 'row', alignItems: 'center', flexWrap: 'wrap', gap: espaco.s }}>
        <Clock size={16} color={paleta.tinta2} />
        <Text style={{ fontFamily: fonte.corpoMedio, fontSize: pequeno, color: paleta.tinta2 }}>
          {`${aula.passos.length} passos, cerca de ${aula.minutos} minutos`}
        </Text>
        {aula.revisao === 'pendente' ? (
          <View style={{ borderWidth: 1, borderColor: paleta.perolaBorda, borderRadius: raio.s, paddingHorizontal: espaco.s, paddingVertical: 3 }}>
            <Text style={{ fontFamily: fonte.corpoBold, fontSize: tipo.tag + 1, color: paleta.acentoTinta }}>Em revisão pelo autor</Text>
          </View>
        ) : null}
      </View>
      <LinkDeTexto rotulo="Só quero consultar" onPress={aoConsultar} />
    </View>
  );
}

// Tópico do piloto (2026-12): a mesma matéria em dois modos. Aprender abre a
// aula em passos; Consultar abre a ficha com o texto inteiro em gavetas.
export function TopicoComAula({ aula, topico, ancora }: { aula: Aula; topico: Topico; ancora?: string }) {
  const { paleta, escala } = useTema();
  const progresso = useProgresso();
  const { notificarEscrita } = useSync();
  const { estudado, favorito, definirEstudado, alternarFavorito } = useAcoesDoTopico(topico.id, topico);
  const [escolhido, setEscolhido] = useState<number | null>(ancora ? 1 : null);
  const [feedback, setFeedback] = useState(false);
  const scrollRef = useRef<ScrollView>(null);

  const carregar = useCallback(
    async () => lerEstado(await progresso.obterPreferencia(chaveDaAula(topico.id)), aula),
    [progresso, topico.id, aula],
  );
  const estado = useDadosAoFocar(carregar);
  // Quem já fez a aula volta para consultar; quem não fez, começa por ela.
  const modo = escolhido ?? (estado?.concluidaEm ? 1 : 0);

  useEffect(() => {
    track('topico_aberto', { topicoId: topico.id });
    // Teto de 100 caracteres das preferências (firestore.rules).
    if (topico.id.length > 100) return;
    progresso.definirPreferencia('ultimoTopico', topico.id).catch(() => {}).finally(() => notificarEscrita());
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [topico.id]);

  const corDoFavorito = favorito ? paleta.acento : paleta.tinta2;
  return (
    <Tela ref={scrollRef}>
      <View style={{ width: '100%', maxWidth: LARGURA_DA_AULA, alignSelf: 'center' }}>
        <View style={{ flexDirection: 'row' }}>
          <View style={{ flex: 1 }}>
            <Cabecalho titulo="" aoVoltar={() => router.back()} />
          </View>
          <Pressionavel
            accessibilityRole="button"
            accessibilityLabel="Favoritar"
            accessibilityState={{ selected: favorito }}
            onPress={alternarFavorito}
            hitSlop={8}
            style={{ width: 44, height: 44, borderRadius: raio.m, alignItems: 'center', justifyContent: 'center', backgroundColor: paleta.superficie2 }}
          >
            <Heart size={20} color={corDoFavorito} fill={favorito ? corDoFavorito : 'none'} />
          </Pressionavel>
        </View>
        <Text
          accessibilityRole="header"
          style={{ fontFamily: fonte.display, fontSize: Math.round(tipo.h1 * escala), lineHeight: Math.round(tipo.h1 * escala * 1.2), color: paleta.tinta, marginBottom: espaco.m }}
        >
          {topico.titulo}
        </Text>
        <Abas nomes={['Aprender', 'Consultar']} ativa={modo} aoEscolher={setEscolhido} rotulo="Modo" />
        <View style={{ height: espaco.l }} />
        {modo === 0 ? (
          <EntradaAnimada key="aprender">
            <Capa
              aula={aula}
              estado={estado ?? ESTADO_INICIAL}
              aoConsultar={() => setEscolhido(1)}
              aoAbrir={(rever) => {
                // Sem escolha fixa, a volta da aula concluída cai na ficha.
                setEscolhido(null);
                router.push(`/aula/${topico.id}${rever ? '?rever=1' : ''}`);
              }}
            />
          </EntradaAnimada>
        ) : (
          <EntradaAnimada key="consultar">
            <Ficha aula={aula} topico={topico} ancora={ancora} scrollRef={scrollRef} />
            <View style={{ marginTop: espaco.l, gap: espaco.xs }}>
              <BotaoGrande secundario rotulo={estudado ? 'Estudado' : 'Marcar estudado'} onPress={() => definirEstudado(!estudado)} />
              <LinkDeTexto rotulo="Dar feedback" onPress={() => setFeedback(true)} />
            </View>
          </EntradaAnimada>
        )}
      </View>
      <FolhaFeedback visivel={feedback} aoFechar={() => setFeedback(false)} topicoId={topico.id} />
    </Tela>
  );
}
