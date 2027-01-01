import { act, fireEvent, render, waitFor } from '@testing-library/react-native';
import { router } from 'expo-router';
import { AccessibilityInfo } from 'react-native';
import conteudo from '../../assets/generated/content.json';
import { TelaAula } from '../aulas/Aula';
import { tempoPorExtenso } from '../aulas/AuscultaLonga';
import { partesDaFala } from '../aulas/Conversa';
import { chaveDaAula, lerEstado } from '../aulas/estado';
import { aulaSchema, ehPassoDeResposta, type Aula, type Passo } from '../content/aulaSchema';
import { _resetReducedMotionCacheParaTeste } from '../design/useReducedMotion';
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
const PRESSAO = achar('pressao-arterial');
const PULSO = achar('frequencia-cardiaca-e-pulso');
const TEMPERATURA = achar('temperatura-e-frequencia-respiratoria');
const PELE = achar('pele-mucosas-e-faneros');
const ECTOSCOPIA = achar('ectoscopia');
const ENTREVISTA = achar('a-entrevista-clinica');
const INTERROGATORIO = achar('interrogatorio-sintomatologico');
const INSPECAO_DO_ABDOME = achar('inspecao-e-ausculta-do-abdome');
const PALPACAO_DO_ABDOME = achar('palpacao-do-abdome');
const TIREOIDE = achar('tireoide-e-pescoco');

const rotuloDoPonto = { percutir: 'Percutir', sentir: 'Sentir', auscultar: 'Auscultar', apertar: 'Apertar', tocar: 'Testar', olhar: 'Olhar', perguntar: 'Perguntar' };
// O botão da fala é lido sem os parênteses do gesto.
const falada = (texto: string) => partesDaFala(texto).map((p) => p.texto).join(' ');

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
    // Opção em figura: o nome só aparece depois da resposta.
    const opcao = (i: number) => (p.opcoes[i].figura ? tela.getByLabelText(new RegExp(`^Figura ${'ABCD'[i]}:`)) : tela.getByText(p.opcoes[i].texto));
    if (errar) await fireEvent.press(opcao(p.opcoes.findIndex((o) => !o.certa)));
    await fireEvent.press(opcao(p.opcoes.findIndex((o) => o.certa)));
  } else if (p.tipo === 'toque') {
    await fireEvent.press(tela.getByText('Mostrar onde fica'));
  } else if (p.tipo === 'ordena') {
    // O último entra sozinho.
    for (const item of p.itens.slice(0, -1)) await fireEvent.press(tela.getByLabelText(item.texto));
  } else if (p.tipo === 'pressao') {
    await fireEvent.press(tela.getByText('Mostrar a medida certa'));
  } else if (p.tipo === 'examina') {
    // Examina os errados primeiro e deixa um ponto certo por último.
    const certo = p.pontos.find((x) => x.certa)!;
    const caminho = [...p.pontos.filter((x) => x !== certo).slice(0, Math.max(1, p.minimo - 1)), certo];
    for (const x of caminho) await fireEvent.press(tela.getByLabelText(`${rotuloDoPonto[p.gesto]}: ${x.nome}`));
    await fireEvent.press(tela.getByText(p.botao));
  } else if (p.tipo === 'conversa') {
    if (errar) await fireEvent.press(tela.getByLabelText(falada(p.turnos[0].opcoes.find((o) => !o.certa)!.voce)));
    for (const t of p.turnos) await fireEvent.press(tela.getByLabelText(falada(t.opcoes.find((o) => o.certa)!.voce)));
  } else if (p.tipo === 'escuta') {
    await fireEvent.press(tela.getByText(p.ausculta?.comecar ?? `Ouvir ${p.paciente}`));
    await fireEvent.press(tela.getByText(p.ausculta?.antes ?? 'Interromper e perguntar'));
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

/** Abre a aula direto em um passo. */
async function abrirEm<T extends Passo['tipo']>(aula: Aula, tipo: T, filtro: (p: Extract<Passo, { tipo: T }>) => boolean = () => true) {
  const i = aula.passos.findIndex((p) => p.tipo === tipo && filtro(p as Extract<Passo, { tipo: T }>));
  const store = new MemoryProgressStore();
  await store.definirPreferencia(chaveDaAula(aula.topicoId), `${i}||`);
  return { ...(await abrir(aula, { store })), p: aula.passos[i] as Extract<Passo, { tipo: T }>, i };
}

test('em ordem: item cedo demais explica por quê, e a lista só avança no certo', async () => {
  const { tela, store, p, i } = await abrirEm(ECTOSCOPIA, 'ordena');
  const ultimo = p.itens[p.itens.length - 1];
  expect(tela.getByText('Complete a ordem')).toBeTruthy();
  await fireEvent.press(tela.getByLabelText(ultimo.texto));
  expect(tela.getByText(ultimo.cedo!)).toBeTruthy();
  for (const item of p.itens.slice(0, -1)) await fireEvent.press(tela.getByLabelText(item.texto));
  expect(tela.getByText('Esta é a ordem.')).toBeTruthy();
  expect(tela.getByText('Continuar')).toBeTruthy();
  await waitFor(async () => expect((await estadoGuardado(store, ECTOSCOPIA)).erros).toEqual([i]));
});

test('opções em figura: o nome fica escondido até o acerto, e o erro diz o que há naquela figura', async () => {
  const { tela, p } = await abrirEm(ECTOSCOPIA, 'pergunta', (x) => Boolean(x.opcoes[0].figura));
  const certa = p.opcoes.findIndex((o) => o.certa);
  const errada = p.opcoes.findIndex((o) => !o.certa);
  expect(tela.queryByText(p.opcoes[certa].texto)).toBeNull();
  await fireEvent.press(tela.getByLabelText(new RegExp(`^Figura ${'ABCD'[errada]}:`)));
  expect(tela.getByText(p.opcoes[errada].retorno)).toBeTruthy();
  await fireEvent.press(tela.getByLabelText(new RegExp(`^Figura ${'ABCD'[certa]}:`)));
  for (const o of p.opcoes) expect(tela.getAllByText(new RegExp(o.texto)).length).toBeGreaterThan(0);
});

test('o pulso: o desenho só aparece depois de pôr o dedo', async () => {
  const { tela } = await abrir(PULSO);
  const desenho = () => tela.queryByLabelText(/intervalos e forças sempre diferentes/);
  expect(desenho()).toBeNull();
  jest.useFakeTimers();
  try {
    await fireEvent.press(tela.getByText('Pôr o dedo no pulso'));
    await act(async () => { jest.advanceTimersByTime(3000); });
    expect(desenho()).toBeTruthy();
    // Tirou o dedo antes de completar: some. Completou uma volta: fica.
    await fireEvent.press(tela.getByText('Tirar o dedo'));
    expect(desenho()).toBeNull();
    await fireEvent.press(tela.getByLabelText('Pôr o dedo na artéria'));
    await act(async () => { jest.advanceTimersByTime(10_500); });
    await fireEvent.press(tela.getByText('Tirar o dedo'));
    expect(desenho()).toBeTruthy();
  } finally {
    jest.useRealTimers();
  }
});

test('contar a respiração: o relógio corre trinta segundos e para', async () => {
  const { tela } = await abrirEm(TEMPERATURA, 'pergunta', (x) => Boolean(x.ritmo?.conta));
  jest.useFakeTimers();
  try {
    await fireEvent.press(tela.getByText('Começar a contar'));
    await act(async () => { jest.advanceTimersByTime(10_200); });
    expect(tela.getByText('10 de 30 segundos')).toBeTruthy();
    await act(async () => { jest.advanceTimersByTime(21_000); });
    expect(tela.getByText('Acabou o tempo. Quantas você contou?')).toBeTruthy();
    await fireEvent.press(tela.getByText('Contar de novo'));
    await act(async () => { jest.advanceTimersByTime(2_100); });
    expect(tela.getByText('2 de 30 segundos')).toBeTruthy();
  } finally {
    jest.useRealTimers();
  }
});

test('apertar a mancha mostra a figura com o vidro, e soltar devolve a primeira', async () => {
  const p = PELE.passos[0];
  if (p.tipo !== 'pergunta' || !p.aperta) throw new Error();
  const { tela } = await abrir(PELE);
  const area = tela.getByLabelText(p.aperta.texto);
  jest.useFakeTimers();
  try {
    const antes = JSON.stringify(tela.toJSON()).split('manchas-escuras-vidro').length;
    await fireEvent(area, 'pressIn');
    const durante = JSON.stringify(tela.toJSON()).split('manchas-escuras-vidro').length;
    await fireEvent(area, 'pressOut');
    await act(async () => { jest.advanceTimersByTime(2000); });
    const depois = JSON.stringify(tela.toJSON()).split('manchas-escuras-vidro').length;
    expect(durante >= antes && depois === antes).toBe(true);
  } finally {
    jest.useRealTimers();
  }
});

test('medir a pressão: insuflar pouco não responde, e a medida marcada depois é conferida', async () => {
  const { tela, p } = await abrirEm(PRESSAO, 'pressao', (x) => x.para === undefined);
  expect(tela.getByText('Meça a pressão')).toBeTruthy();
  jest.useFakeTimers();
  try {
    const mmHg = () => Number(/em (\d+) mil/.exec(tela.getByLabelText(/^Manômetro em/).props.accessibilityLabel)![1]);
    // Longe do alvo o tempo anda em passos largos; perto dele, em passos curtos.
    const descerAte = async (alvo: number) => {
      for (let k = 0; k < 600; k++) {
        const falta = mmHg() - alvo;
        if (falta <= 0) return;
        await act(async () => { jest.advanceTimersByTime(falta > 8 ? 500 : 100); });
      }
    };
    await fireEvent(tela.getByText('Segure para insuflar'), 'pressIn');
    for (let k = 0; k < 80 && mmHg() < p.sistolica + 25; k++) await act(async () => { jest.advanceTimersByTime(100); });
    await fireEvent(tela.getByText(/insuflar$/), 'pressOut');
    expect(mmHg()).toBeGreaterThan(p.sistolica);
    await fireEvent.press(tela.getByText('Soltar o ar devagar'));
    await descerAte(p.sistolica - 2);
    await fireEvent.press(tela.getByText('Ouvi o primeiro som'));
    await descerAte(p.diastolica - 1);
    await fireEvent.press(tela.getByText(/Agora: o som sumiu/));
  } finally {
    jest.useRealTimers();
  }
  expect(tela.getByText(p.explica.replace(/\*\*/g, ''))).toBeTruthy();
  expect(tela.getByText('Continuar')).toBeTruthy();
});

test('conversa: a fala ruim mostra o que o paciente responde e volta; a certa segue, com o nome da técnica', async () => {
  const { tela, store, p, i } = await abrirEm(ENTREVISTA, 'conversa', (x) => x.turnos.length === 3 && Boolean(x.abre));
  const [primeiro, segundo] = p.turnos;
  const ruim = primeiro.opcoes.find((o) => !o.certa)!;
  const boa = primeiro.opcoes.find((o) => o.certa)!;
  expect(tela.getByLabelText(`${p.paciente}: ${falada(p.abre!)}`)).toBeTruthy();
  expect(tela.getByText('Escolha o que dizer')).toBeTruthy();

  await fireEvent.press(tela.getByLabelText(falada(ruim.voce)));
  expect(tela.getByLabelText(`${p.paciente}: ${falada(ruim.paciente)}`)).toBeTruthy();
  expect(tela.getByText('Volte uma fala')).toBeTruthy();
  expect(tela.getByLabelText(`${falada(ruim.voce)} Você já tentou esta.`)).toBeTruthy();
  // Ainda no mesmo turno: a fala seguinte não apareceu.
  expect(tela.queryByLabelText(falada(segundo.opcoes[0].voce))).toBeNull();

  await fireEvent.press(tela.getByLabelText(falada(boa.voce)));
  expect(tela.getByLabelText(`${p.paciente}: ${falada(boa.paciente)}`)).toBeTruthy();
  expect(tela.queryByText('Volte uma fala')).toBeNull();
  expect(tela.getByLabelText(falada(segundo.opcoes[0].voce))).toBeTruthy();

  for (const t of p.turnos.slice(1)) await fireEvent.press(tela.getByLabelText(falada(t.opcoes.find((o) => o.certa)!.voce)));
  expect(tela.getByText('A conversa chegou lá.')).toBeTruthy();
  expect(tela.getByText('Continuar')).toBeTruthy();
  await waitFor(async () => expect((await estadoGuardado(store, ENTREVISTA)).erros).toEqual([i]));
});

test('conversa: "Mostrar o que dizer" leva adiante, e acertar tudo não deixa erro guardado', async () => {
  const { tela, p } = await abrirEm(ENTREVISTA, 'conversa');
  await fireEvent.press(tela.getByLabelText(falada(p.turnos[0].opcoes.find((o) => !o.certa)!.voce)));
  await fireEvent.press(tela.getByText('Mostrar o que dizer'));
  expect(tela.getByText('A conversa chegou lá.')).toBeTruthy();

  const outra = await abrirEm(INTERROGATORIO, 'conversa');
  await vencer(outra.tela, outra.p);
  expect(outra.tela.getByText('Boa conversa, de primeira.')).toBeTruthy();
  expect((await estadoGuardado(outra.store, INTERROGATORIO)).erros).toEqual([]);
});

test('escuta: quem interrompe cedo descobre a frase que perdeu; quem espera ouve até o fim', async () => {
  const { tela, p } = await abrirEm(ENTREVISTA, 'escuta');
  const chave = p.falas.find((f) => f.chave)!;
  const diz = (f: { texto: string }) => tela.queryByLabelText(`${p.paciente}: ${falada(f.texto)}`);
  expect(tela.getByText('Ouça primeiro')).toBeTruthy();
  jest.useFakeTimers();
  try {
    await fireEvent.press(tela.getByText(`Ouvir ${p.paciente}`));
    await act(async () => { jest.advanceTimersByTime(10_400); });
    expect(diz(p.falas[0])).toBeTruthy();
    expect(diz(chave)).toBeNull();
    await fireEvent.press(tela.getByText('Interromper e perguntar'));
    expect(tela.getByText('Você interrompeu aos 10 segundos.')).toBeTruthy();
    expect(tela.getByText(p.interrompeu.replace(/\*\*/g, ''))).toBeTruthy();
    expect(tela.getByText(chave.texto)).toBeTruthy();
    expect(tela.getByLabelText(`${p.media!.nome}: ${p.media!.segundos} segundos`)).toBeTruthy();
    expect(tela.getByText('Continuar')).toBeTruthy();

    await fireEvent.press(tela.getByText('Ouvir de novo'));
    await act(async () => { jest.advanceTimersByTime(chave.aos * 1000 + 400); });
    expect(diz(chave)).toBeTruthy();
    await act(async () => { jest.advanceTimersByTime((p.segundos - chave.aos) * 1000 + 400); });
    expect(tela.getByText('Você ouviu até o fim.')).toBeTruthy();
    expect(tela.getByText(p.esperou.replace(/\*\*/g, ''))).toBeTruthy();
  } finally {
    jest.useRealTimers();
  }
});

test('escuta longa no estetoscópio: desistir cedo mostra o ruído que faltou; esperar traz o som', async () => {
  const { tela, p } = await abrirEm(INSPECAO_DO_ABDOME, 'escuta');
  const a = p.ausculta!;
  const chave = p.falas.find((f) => f.chave)!;
  const limpo = (texto: string) => texto.replace(/\*\*/g, '');
  (__mockPlayer.seekTo as jest.Mock).mockClear();
  jest.useFakeTimers();
  try {
    await fireEvent.press(tela.getByText(a.comecar));
    await act(async () => { jest.advanceTimersByTime(6_400); });
    expect(tela.getByText(tempoPorExtenso(6 * a.fator))).toBeTruthy();
    expect(tela.queryByText(a.depois)).toBeNull();
    await fireEvent.press(tela.getByText(a.antes));
    expect(tela.getByText(`${a.desistiu} ${tempoPorExtenso(6 * a.fator)}.`)).toBeTruthy();
    expect(tela.getByText(limpo(p.interrompeu))).toBeTruthy();
    expect(tela.getByText('Continuar')).toBeTruthy();

    await fireEvent.press(tela.getByText('Escutar de novo'));
    (__mockPlayer.seekTo as jest.Mock).mockClear();
    await act(async () => { jest.advanceTimersByTime(chave.aos * 1000 + 400); });
    // O ruído chegou: toca do começo, e o botão muda.
    expect(__mockPlayer.seekTo).toHaveBeenCalledWith(0);
    expect(tela.queryByText(a.antes)).toBeNull();
    await fireEvent.press(tela.getByText(a.depois));
    expect(tela.getByText(`${a.chave} veio com ${tempoPorExtenso(chave.aos * a.fator)}.`)).toBeTruthy();
    expect(tela.getByText(limpo(p.esperou))).toBeTruthy();
  } finally {
    jest.useRealTimers();
  }
});

/** Os quadros ficam por cima da figura; só o da vez é opaco. */
const quadrosAcesos = (tela: { toJSON: () => unknown }, quantos: number) => {
  const opacidades: number[] = [];
  const andar = (no: unknown): void => {
    if (Array.isArray(no)) return no.forEach(andar);
    if (!no || typeof no !== 'object') return;
    const { type, props, children } = no as { type?: string; props?: { style?: unknown }; children?: unknown };
    const estilo = Object.assign({}, ...[props?.style].flat(4).filter(Boolean)) as { opacity?: number };
    if (type?.includes('ExpoImage') && estilo.opacity !== undefined) opacidades.push(estilo.opacity);
    andar(children);
  };
  andar(tela.toJSON());
  expect(opacidades).toHaveLength(quantos);
  return opacidades.flatMap((o, i) => (o === 1 ? [i] : []));
};

test('figura em movimento: quem pediu menos movimento a vê parada, e o aluno liga e desliga', async () => {
  const pediuMenos = jest.spyOn(AccessibilityInfo, 'isReduceMotionEnabled').mockResolvedValue(true);
  _resetReducedMotionCacheParaTeste();
  const { tela, p } = await abrirEm(PALPACAO_DO_ABDOME, 'pergunta', (x) => Boolean(x.filme));
  const { ms, quadros } = p.filme!;
  const acesos = () => quadrosAcesos(tela, quadros.length);
  jest.useFakeTimers();
  try {
    await act(async () => { jest.advanceTimersByTime(3000); });
    expect(acesos()).toEqual([]);
    await fireEvent.press(tela.getByText('Ver o movimento'));
    await act(async () => { jest.advanceTimersByTime(ms + 20); });
    expect(acesos()).toEqual([0]);
    await act(async () => { jest.advanceTimersByTime(ms); });
    expect(acesos()).toEqual([1]);
    await fireEvent.press(tela.getByText('Parar o movimento'));
    await act(async () => { jest.advanceTimersByTime(3000); });
    expect(acesos()).toEqual([1]);
  } finally {
    jest.useRealTimers();
    // No jest-expo esta função já é um mock: restaurar deixaria os outros testes sem resposta.
    pediuMenos.mockResolvedValue(false);
    _resetReducedMotionCacheParaTeste();
  }
});

test('o gole de água: a figura espera, sobe, para um instante em cima e volta', async () => {
  jest.spyOn(AccessibilityInfo, 'isReduceMotionEnabled').mockResolvedValue(true);
  _resetReducedMotionCacheParaTeste();
  const { tela, p } = await abrirEm(TIREOIDE, 'pergunta', (x) => Boolean(x.filme?.pausa));
  const { ms, pausa, quadros } = p.filme!;
  // Quadro repetido é a mesma imagem por mais tempo: ela entra uma vez só na tela.
  const unicos = [...new Set(quadros)];
  expect(unicos.length).toBeLessThan(quadros.length);
  jest.useFakeTimers();
  try {
    await fireEvent.press(tela.getByText('Ver o movimento'));
    await act(async () => { jest.advanceTimersByTime(pausa! - 20); });
    expect(quadrosAcesos(tela, unicos.length)).toEqual([]);
    await act(async () => { jest.advanceTimersByTime(20); });
    for (const q of quadros) {
      expect(quadrosAcesos(tela, unicos.length)).toEqual([unicos.indexOf(q)]);
      await act(async () => { jest.advanceTimersByTime(ms); });
    }
    expect(quadrosAcesos(tela, unicos.length)).toEqual([]);
  } finally {
    jest.useRealTimers();
    jest.mocked(AccessibilityInfo.isReduceMotionEnabled).mockResolvedValue(false);
    _resetReducedMotionCacheParaTeste();
  }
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
    // O asterisco do negrito nunca chega à tela.
    expect(tela.queryAllByText(/\*\*/)).toHaveLength(0);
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
      <TelaAula topicoId="topico/que/nao-existe" />
    </Provedores>,
  );
  await waitFor(() => expect(tela.getByText('Aula não encontrada')).toBeTruthy());
  expect(tela.getByText('Voltar')).toBeTruthy();
});
