import { act, fireEvent, render, waitFor } from '@testing-library/react-native';
import { router } from 'expo-router';
import conteudo from '../../assets/generated/content.json';
import { TelaAula } from '../aulas/Aula';
import { chaveDaAula, lerEstado } from '../aulas/estado';
import { aulaSchema, ehPassoDeResposta, type Aula, type Passo } from '../content/aulaSchema';
import { MemoryProgressStore } from '../progress/memoryStore';
import { __mockPlayer } from '../testes/expo-audio-mock';
import { Provedores } from '../testes/provedores';

jest.mock('expo-router', () => {
  const { useEffect } = require('react');
  return {
    router: { push: jest.fn(), back: jest.fn(), replace: jest.fn(), canGoBack: jest.fn(() => true) },
    useFocusEffect: (efeito: () => void | (() => void)) => useEffect(efeito, [efeito]),
  };
});

jest.mock('react-native-safe-area-context', () => ({
  useSafeAreaInsets: () => ({ top: 0, bottom: 0, left: 0, right: 0 }),
}));

jest.mock('../sync/orquestrador', () => ({
  useSync: () => ({ ultimaSync: null, sincronizando: false, erro: null, sincronizarAgora: jest.fn(async () => {}), notificarEscrita: jest.fn() }),
}));

const aulas = (conteudo as unknown as { aulas: unknown[] }).aulas.map((a) => aulaSchema.parse(a));
const achar = (fim: string) => aulas.find((a) => a.topicoId.endsWith(fim))!;
const PRECORDIO = achar('inspecao-e-palpacao-do-precordio');
const JUGULAR = achar('pulso-venoso-jugular-e-turgencia');
const PERCUSSAO = achar('percussao-do-torax');
const PALPACAO = achar('palpacao-do-torax');

const rotuloDoPonto = { percutir: 'Percutir', sentir: 'Sentir', auscultar: 'Auscultar', apertar: 'Apertar', tocar: 'Testar', olhar: 'Olhar' };

async function abrir(aula: Aula, opcoes: { store?: MemoryProgressStore; rever?: boolean } = {}) {
  const store = opcoes.store ?? new MemoryProgressStore();
  const tela = await render(
    <Provedores store={store}>
      <TelaAula topicoId={aula.topicoId} rever={opcoes.rever} />
    </Provedores>,
  );
  await waitFor(() => expect(tela.getByLabelText('Fechar a aula')).toBeTruthy());
  return { tela, store };
}
type Tela = Awaited<ReturnType<typeof abrir>>['tela'];

const estadoGuardado = async (store: MemoryProgressStore, aula: Aula) => lerEstado(await store.obterPreferencia(chaveDaAula(aula.topicoId)), aula);

/** Vence o passo atual pelo caminho mais curto. `errar` escolhe antes uma opção errada. */
async function vencer(tela: Tela, p: Passo, errar = false) {
  if (p.tipo === 'pergunta') {
    if (errar) await fireEvent.press(tela.getByText(p.opcoes.find((o) => !o.certa)!.texto));
    await fireEvent.press(tela.getByText(p.opcoes.find((o) => o.certa)!.texto));
  } else if (p.tipo === 'toque') {
    await fireEvent.press(tela.getByText('Mostrar onde fica'));
  } else if (p.tipo === 'examina') {
    // Examina os errados primeiro e deixa um ponto certo por último.
    const certo = p.pontos.find((x) => x.certa)!;
    const caminho = [...p.pontos.filter((x) => x !== certo).slice(0, Math.max(1, p.minimo - 1)), certo];
    for (const x of caminho) await fireEvent.press(tela.getByLabelText(`${rotuloDoPonto[p.gesto]}: ${x.nome}`));
    await fireEvent.press(tela.getByText(p.botao));
  } else if (p.tipo === 'procura') {
    await fireEvent.press(tela.getByText('Mostrar onde bate'));
  } else if (p.tipo === 'simula') {
    await fireEvent.press(tela.getByText(p.botao));
  }
}

test('errar explica o equívoco, não libera o avanço e fica guardado para rever', async () => {
  const { tela, store } = await abrir(PRECORDIO);
  const p = PRECORDIO.passos[0];
  if (p.tipo !== 'pergunta') throw new Error('o primeiro passo devia ser uma pergunta');
  const errada = p.opcoes.find((o) => !o.certa)!;
  const certa = p.opcoes.find((o) => o.certa)!;
  expect(tela.getByText('1 de 12')).toBeTruthy();
  expect(tela.getByText('Escolha uma opção')).toBeTruthy();

  await fireEvent.press(tela.getByText(errada.texto));
  expect(tela.getByText('Ainda não')).toBeTruthy();
  expect(tela.getByText('Escolha uma opção')).toBeTruthy();

  await fireEvent.press(tela.getByText(certa.texto));
  expect(tela.getByText(certa.retorno)).toBeTruthy();
  expect(tela.queryByText('Ainda não')).toBeNull();
  await waitFor(async () => expect((await estadoGuardado(store, PRECORDIO)).erros).toEqual([0]));

  await fireEvent.press(tela.getByText('Continuar'));
  expect(tela.getByText('2 de 12')).toBeTruthy();
  await waitFor(async () => expect((await estadoGuardado(store, PRECORDIO)).passo).toBe(1));
});

test('"Mostrar a resposta" destrava quem desistiu', async () => {
  const { tela } = await abrir(PRECORDIO);
  const p = PRECORDIO.passos[0];
  if (p.tipo !== 'pergunta') throw new Error();
  await fireEvent.press(tela.getByText(p.opcoes.find((o) => !o.certa)!.texto));
  await fireEvent.press(tela.getByText('Mostrar a resposta'));
  expect(tela.getByText(p.opcoes.find((o) => o.certa)!.retorno)).toBeTruthy();
  expect(tela.getByText('Continuar')).toBeTruthy();
});

test('tocar na figura: fora do alvo diz o que há ali, no alvo libera; arrastar não conta', async () => {
  const store = new MemoryProgressStore();
  await store.definirPreferencia(chaveDaAula(PRECORDIO.topicoId), '1||');
  const { tela } = await abrir(PRECORDIO, { store });
  const p = PRECORDIO.passos[1];
  if (p.tipo !== 'toque' || !('raio' in p.alvo)) throw new Error();
  const area = tela.getByLabelText(`${p.titulo} Toque na figura.`);
  const { width: w, height: h } = Object.assign({}, ...[area.parent!.props.style].flat(3));
  const tocar = async (x: number, y: number, dx = 0) => {
    await fireEvent(area, 'responderGrant', { nativeEvent: { locationX: x * w, locationY: y * h } });
    await fireEvent(area, 'responderRelease', { nativeEvent: { locationX: x * w + dx, locationY: y * h } });
  };

  await tocar(p.alvo.x, p.alvo.y, 40);
  expect(tela.queryByText('Isso, de primeira.')).toBeNull();

  await tocar(0.05, 0.05);
  expect(tela.getByText('Ainda não')).toBeTruthy();
  await tocar(p.alvo.x, p.alvo.y);
  expect(tela.getByText('É aqui.')).toBeTruthy();
  expect(tela.getByText('Continuar')).toBeTruthy();
});

test('a palpação reconhece o dedo parado sobre a batida', async () => {
  const i = PRECORDIO.passos.findIndex((p) => p.tipo === 'procura');
  const p = PRECORDIO.passos[i];
  if (p.tipo !== 'procura') throw new Error();
  const store = new MemoryProgressStore();
  await store.definirPreferencia(chaveDaAula(PRECORDIO.topicoId), `${i}||`);
  const { tela } = await abrir(PRECORDIO, { store });
  const area = tela.getByLabelText('Arraste o dedo pelo tórax até sentir a batida mais forte');
  const { width: w, height: h } = Object.assign({}, ...[area.parent!.props.style].flat(3));
  jest.useFakeTimers();
  try {
    await fireEvent(area, 'responderGrant', { nativeEvent: { locationX: 0.1 * w, locationY: 0.2 * h } });
    await act(async () => { jest.advanceTimersByTime(3000); });
    expect(tela.getByText('Procure a batida')).toBeTruthy();
    await fireEvent(area, 'responderMove', { nativeEvent: { locationX: p.alvo.x * w, locationY: p.alvo.y * h } });
    await act(async () => { jest.advanceTimersByTime(3000); });
  } finally {
    jest.useRealTimers();
  }
  expect(tela.getByText('É aqui.')).toBeTruthy();
  expect(tela.getByText('Continuar')).toBeTruthy();
});

test('percutir: cada ponto toca o próprio som na hora, e só se responde depois de comparar', async () => {
  const p = PERCUSSAO.passos[0];
  if (p.tipo !== 'examina') throw new Error();
  const { tela } = await abrir(PERCUSSAO);
  const ponto = (i: number) => tela.getByLabelText(new RegExp(`^Percutir: ${p.pontos[i].nome}`));
  const certo = p.pontos.findIndex((x) => x.certa);
  const errado = p.pontos.findIndex((x) => !x.certa);
  (__mockPlayer.play as jest.Mock).mockClear();

  expect(tela.getByText(`Examine mais ${p.minimo} pontos`)).toBeTruthy();
  await fireEvent.press(ponto(certo));
  expect(__mockPlayer.seekTo).toHaveBeenCalledWith(0);
  expect(__mockPlayer.play).toHaveBeenCalledTimes(1);
  expect(tela.getByText(p.pontos[certo].resposta)).toBeTruthy();
  // Achar o ponto certo no primeiro toque não basta: falta comparar.
  await fireEvent.press(tela.getByText(`Examine mais ${p.minimo - 1} pontos`));
  expect(tela.queryByText('Isso, de primeira.')).toBeNull();

  const outros = p.pontos.map((_, i) => i).filter((i) => i !== certo && i !== errado).slice(0, p.minimo - 2);
  for (const i of [...outros, errado]) await fireEvent.press(ponto(i));
  await fireEvent.press(tela.getByText(p.botao));
  expect(tela.getByText('Ainda não')).toBeTruthy();
  expect(tela.getByText('Toque em outro ponto')).toBeTruthy();

  await fireEvent.press(ponto(certo));
  await fireEvent.press(tela.getByText(p.botao));
  expect(tela.getByText('É aqui.')).toBeTruthy();
  expect(tela.getByText('Continuar')).toBeTruthy();
});

test('sentir o frêmito: a mão vibra na força do ponto, e "Mostrar onde fica" destrava', async () => {
  const i = PALPACAO.passos.findIndex((p) => p.tipo === 'examina' && p.gesto === 'sentir');
  const p = PALPACAO.passos[i];
  if (p.tipo !== 'examina') throw new Error();
  const store = new MemoryProgressStore();
  await store.definirPreferencia(chaveDaAula(PALPACAO.topicoId), `${i}||`);
  const { tela } = await abrir(PALPACAO, { store });
  for (const x of p.pontos.filter((y) => !y.certa).slice(0, p.minimo)) await fireEvent.press(tela.getByLabelText(`Sentir: ${x.nome}`));
  await fireEvent.press(tela.getByText(p.botao));
  await fireEvent.press(tela.getByText('Mostrar onde fica'));
  expect(tela.getByText('É aqui.')).toBeTruthy();
  await waitFor(async () => expect((await estadoGuardado(store, PALPACAO)).erros).toEqual([i]));
});

test('retoma do passo guardado, e voltar não prende quem já respondeu', async () => {
  const store = new MemoryProgressStore();
  await store.definirPreferencia(chaveDaAula(PRECORDIO.topicoId), '4|0|');
  const { tela } = await abrir(PRECORDIO, { store });
  expect(tela.getByText('5 de 12')).toBeTruthy();
  await fireEvent.press(tela.getByLabelText('Passo anterior'));
  expect(tela.getByText('4 de 12')).toBeTruthy();
  await fireEvent.press(tela.getByLabelText('Passo anterior'));
  await fireEvent.press(tela.getByLabelText('Passo anterior'));
  expect(tela.getByText('2 de 12')).toBeTruthy();
  expect(tela.getByText('Continuar')).toBeTruthy();
});

test('a simulação não prende: começou, o aluno já pode seguir', async () => {
  const i = JUGULAR.passos.findIndex((p) => p.tipo === 'simula');
  const p = JUGULAR.passos[i];
  if (p.tipo !== 'simula') throw new Error();
  const store = new MemoryProgressStore();
  await store.definirPreferencia(chaveDaAula(JUGULAR.topicoId), `${i}||`);
  const { tela } = await abrir(JUGULAR, { store });
  expect(tela.queryByText('Continuar')).toBeNull();
  await fireEvent.press(tela.getByText(p.botao));
  await waitFor(() => expect(tela.getByText('Continuar')).toBeTruthy());
});

test.each(aulas.map((a) => [a.topicoId.split('/').pop()!, a] as const))('%s vai até o fim, conta como estudado e semeia a revisão', async (_nome, aula) => {
  const { tela, store } = await abrir(aula);
  const total = aula.passos.filter(ehPassoDeResposta).length;
  let errou = false;
  for (const p of aula.passos.slice(0, -1)) {
    const errar: boolean = !errou && p.tipo === 'pergunta';
    await vencer(tela, p, errar);
    errou = errou || errar;
    await fireEvent.press(tela.getByText('Continuar'));
  }
  const fim = aula.passos[aula.passos.length - 1];
  expect(tela.getByText(fim.titulo)).toBeTruthy();
  const guardado = await estadoGuardado(store, aula);
  expect(guardado.concluidaEm).not.toBeNull();
  expect(tela.getByText(`${total - guardado.erros.length} de ${total} de primeira`)).toBeTruthy();
  expect(await store.listarEstudados()).toContain(aula.topicoId);
  await waitFor(async () => expect((await store.listarItensRevisao()).length).toBeGreaterThan(0));
});

test('rever mostra só o que travou e limpa o que foi acertado', async () => {
  const store = new MemoryProgressStore();
  await store.definirPreferencia(chaveDaAula(PRECORDIO.topicoId), '0|0,7|2026-12-27T10:00:00.000Z');
  const { tela } = await abrir(PRECORDIO, { store, rever: true });
  expect(tela.getByText('1 de 3')).toBeTruthy();
  await vencer(tela, PRECORDIO.passos[0]);
  await fireEvent.press(tela.getByText('Continuar'));
  await vencer(tela, PRECORDIO.passos[7], true);
  await fireEvent.press(tela.getByText('Continuar'));
  await waitFor(async () => expect((await estadoGuardado(store, PRECORDIO)).erros).toEqual([7]));
  expect(tela.getByText('Rever o que travou')).toBeTruthy();
  expect((await estadoGuardado(store, PRECORDIO)).concluidaEm).toBe('2026-12-27T10:00:00.000Z');

  await fireEvent.press(tela.getByText('Rever o que travou'));
  expect(tela.getByText('1 de 2')).toBeTruthy();
  await vencer(tela, PRECORDIO.passos[7]);
  await fireEvent.press(tela.getByText('Continuar'));
  await waitFor(() => expect(tela.getByText('7 de 7 perguntas resolvidas')).toBeTruthy());
  expect(tela.queryByText('Rever o que travou')).toBeNull();
});

test('fechar volta para o tópico', async () => {
  const { tela } = await abrir(PRECORDIO);
  await fireEvent.press(tela.getByLabelText('Fechar a aula'));
  expect(router.back).toHaveBeenCalled();
});

test('tópico sem aula mostra uma saída', async () => {
  const tela = await render(
    <Provedores>
      <TelaAula topicoId="exame-fisico-geral/sinais-vitais/pressao-arterial" />
    </Provedores>,
  );
  await waitFor(() => expect(tela.getByText('Aula não encontrada')).toBeTruthy());
  expect(tela.getByText('Voltar')).toBeTruthy();
});
