import { fireEvent, render, waitFor } from '@testing-library/react-native';
import { router } from 'expo-router';
import conteudo from '../../assets/generated/content.json';
import { TelaTopico } from '../app/topico/[...caminho]';
import TelaSistema from '../app/sistema/[sistemaId]';
import { PREF_FICHA_COMPLETA, chaveDaAula } from '../aulas/estado';
import { aulaSchema } from '../content/aulaSchema';
import { carregarConteudo, obterAula, obterTopico, proximaAula } from '../content/store';
import { MemoryProgressStore } from '../progress/memoryStore';
import { Provedores } from '../testes/provedores';

jest.mock('expo-router', () => {
  const { useEffect } = require('react');
  return {
    router: { push: jest.fn(), back: jest.fn(), replace: jest.fn() },
    useLocalSearchParams: () => ({ sistemaId: 'aparelho-cardiovascular' }),
    useFocusEffect: (efeito: () => void | (() => void)) => useEffect(efeito, [efeito]),
  };
});

jest.mock('react-native-safe-area-context', () => ({
  useSafeAreaInsets: () => ({ top: 0, bottom: 0, left: 0, right: 0 }),
}));

jest.mock('../sync/orquestrador', () => ({
  useSync: () => ({ ultimaSync: null, sincronizando: false, erro: null, sincronizarAgora: jest.fn(async () => {}), notificarEscrita: jest.fn() }),
}));

const guia = carregarConteudo(conteudo);
const aula = guia.aulas.map((a) => aulaSchema.parse(a)).find((a) => a.topicoId.endsWith('inspecao-e-palpacao-do-precordio'))!;
const ID = aula.topicoId;
const [primeira] = aula.ficha.gavetas;

async function abrir(store = new MemoryProgressStore(), ancora?: string) {
  const tela = await render(
    <Provedores store={store}>
      <TelaTopico topicoId={ID} ancora={ancora} />
    </Provedores>,
  );
  await waitFor(() => expect(tela.getByText('Consultar')).toBeTruthy());
  return { tela, store };
}

beforeEach(() => jest.clearAllMocks());

test('quem chega pela primeira vez encontra o caso e o botão de começar', async () => {
  const { tela } = await abrir();
  expect(tela.getByText(aula.caso.titulo)).toBeTruthy();
  expect(tela.getByText('12 passos, cerca de 7 minutos')).toBeTruthy();
  expect(tela.getByText('Em revisão pelo autor')).toBeTruthy();
  await fireEvent.press(tela.getByText('Começar'));
  expect(router.push).toHaveBeenCalledWith(`/aula/${ID}`);
});

test('quem parou no meio continua do passo certo', async () => {
  const store = new MemoryProgressStore();
  await store.definirPreferencia(chaveDaAula(ID), '4|0|');
  const { tela } = await abrir(store);
  await waitFor(() => expect(tela.getByText('Continuar do passo 5')).toBeTruthy());
});

test('quem já terminou cai na ficha; em Aprender pode rever o que travou', async () => {
  const store = new MemoryProgressStore();
  await store.definirPreferencia(chaveDaAula(ID), '0|0,7|2026-12-27T10:00:00.000Z');
  const { tela } = await abrir(store);
  await waitFor(() => expect(tela.getByText(primeira.titulo)).toBeTruthy());
  await fireEvent.press(tela.getByText('Aprender'));
  expect(tela.getByText('Aula concluída')).toBeTruthy();
  await fireEvent.press(tela.getByText('Rever os 2 que travaram'));
  expect(router.push).toHaveBeenCalledWith(`/aula/${ID}?rever=1`);
});

test('Consultar mostra o essencial; a gaveta abre o resumo e, a pedido, o texto do guia', async () => {
  const { tela } = await abrir();
  await fireEvent.press(tela.getByText('Só quero consultar'));
  const essenciais = aula.ficha.gavetas.filter((g) => g.nivel === 'essencial');
  for (const g of essenciais) expect(tela.getByText(g.titulo)).toBeTruthy();
  const outras = aula.ficha.gavetas.filter((g) => g.nivel === 'completo');
  expect(tela.queryByText(outras[0].titulo)).toBeNull();
  expect(tela.getByText(`Mostrar mais ${outras.length} gavetas`)).toBeTruthy();

  expect(tela.queryByText('Ler o texto completo')).toBeNull();
  await fireEvent.press(tela.getByText(primeira.titulo));
  await fireEvent.press(tela.getByText('Ler o texto completo'));
  expect(tela.getByText('Texto do guia')).toBeTruthy();
});

test('Completo mostra todas as gavetas e fica guardado para a próxima vez', async () => {
  const store = new MemoryProgressStore();
  const { tela } = await abrir(store);
  await fireEvent.press(tela.getByText('Consultar'));
  await fireEvent.press(tela.getByText('Completo'));
  for (const g of aula.ficha.gavetas) expect(tela.getByText(g.titulo)).toBeTruthy();
  await waitFor(async () => expect(await store.obterPreferencia(PREF_FICHA_COMPLETA)).toBe('sim'));
});

test('o link de um sinal (Plantão, Busca) abre a ficha com a gaveta dele já no texto', async () => {
  const ancora = 'sinal:Frêmito cardiovascular';
  const { tela } = await abrir(new MemoryProgressStore(), ancora);
  await waitFor(() => expect(tela.getByText('Texto do guia')).toBeTruthy());
  expect(tela.getByText('Frêmito cardiovascular')).toBeTruthy();
});

test('praticar leva ao quiz do tópico', async () => {
  const { tela } = await abrir();
  await fireEvent.press(tela.getByText('Consultar'));
  await fireEvent.press(tela.getByText('Praticar: 6 questões'));
  expect(router.push).toHaveBeenCalledWith(`/quiz/${ID}`);
});

test('a lista do sistema avisa quais tópicos têm aula', async () => {
  const tela = await render(
    <Provedores>
      <TelaSistema />
    </Provedores>,
  );
  await waitFor(() => expect(tela.getAllByText(/^Aula em \d+ passos$/)).toHaveLength(guia.aulas.filter((a) => a.topicoId.startsWith('aparelho-cardiovascular/')).length));
});

test('todo sinal e todo checklist dos tópicos com aula têm gaveta: nenhum link direto fica órfão', () => {
  for (const a of guia.aulas) {
    const guardados = new Set(a.ficha.gavetas.flatMap((g) => g.blocos));
    for (const b of obterTopico(guia, a.topicoId)!.blocos) {
      if (b.tipo === 'sinal') expect(guardados).toContain(`sinal:${b.nome}`);
      if (b.tipo === 'checklist') expect(guardados).toContain(`checklist:${b.titulo}`);
    }
  }
});

test('as aulas se encadeiam na ordem do guia, e a última não aponta para lugar nenhum', () => {
  let atual = guia.aulas.map((a) => a.topicoId).find((id) => !guia.aulas.some((o) => proximaAula(guia, o.topicoId)?.id === id));
  const vistos: string[] = [];
  while (atual) {
    vistos.push(atual);
    expect(obterAula(guia, atual)).toBeDefined();
    atual = proximaAula(guia, atual)?.id;
  }
  expect(vistos).toHaveLength(guia.aulas.length);
});
