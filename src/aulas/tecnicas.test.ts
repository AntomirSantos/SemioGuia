import conteudo from '../../assets/generated/content.json';
import { aulaSchema } from '../content/aulaSchema';
import { partesDaFala } from './Conversa';
import { ditasAte } from './Escuta';
import { ordemDaTela } from './Ordena';
import { avaliarMedida, temSom } from './Pressao';
import { semQuebra } from './pecas';

const passos = (conteudo as unknown as { aulas: unknown[] }).aulas.flatMap((a) => aulaSchema.parse(a).passos);

test('a ordem da tela embaralha tudo, é sempre a mesma e nunca começa pelo primeiro', () => {
  const listas = passos.flatMap((p) => (p.tipo === 'ordena' ? [p.itens] : []));
  expect(listas.length).toBeGreaterThan(1);
  for (const itens of listas) {
    const ordem = ordemDaTela(itens);
    expect([...ordem].sort()).toEqual(itens.map((_, i) => i));
    expect(ordem[0]).not.toBe(0);
    expect(ordemDaTela(itens)).toEqual(ordem);
  }
});

const COM_HIATO = { sistolica: 172, diastolica: 94, hiato: { de: 148, ate: 118 } };

test('o som existe entre a máxima e a mínima, menos no hiato', () => {
  expect([180, 172, 150, 130, 118, 94, 90].map((p) => temSom(p, COM_HIATO))).toEqual([false, true, true, false, true, true, false]);
});

test('cada medida ruim tem o seu motivo', () => {
  expect(avaliarMedida(COM_HIATO, 200, 170, 96)).toBe('certa');
  // Insuflou só até o trecho mudo: a máxima achada é a volta do som.
  expect(avaliarMedida(COM_HIATO, 140, 118, 94)).toBe('curta');
  expect(avaliarMedida(COM_HIATO, 200, 172, 146)).toBe('hiato');
  expect(avaliarMedida(COM_HIATO, 200, 172, 110)).toBe('minima');
  expect(avaliarMedida(COM_HIATO, 200, 150, 94)).toBe('maxima');
});

test('a medida mandada pela técnica errada nunca dá certo: insuflar até ali perde a máxima', () => {
  for (const p of passos) if (p.tipo === 'pressao' && p.para !== undefined) expect(p.para).toBeLessThan(p.sistolica);
});

test('o que está entre parênteses é gesto, o resto é fala', () => {
  expect(partesDaFala('(Espera em silêncio.)')).toEqual([{ gesto: true, texto: 'Espera em silêncio.' }]);
  expect(partesDaFala('É um aperto. (Os olhos enchem.) Vem de noite.')).toEqual([
    { gesto: false, texto: 'É um aperto.' },
    { gesto: true, texto: 'Os olhos enchem.' },
    { gesto: false, texto: 'Vem de noite.' },
  ]);
});

test('a escuta mostra só o que já foi dito', () => {
  const falas = [0, 5, 21].map((aos) => ({ aos, texto: `${aos}`, chave: aos === 21 }));
  expect(ditasAte(falas, 4.9).map((f) => f.aos)).toEqual([0]);
  expect(ditasAte(falas, 21).map((f) => f.aos)).toEqual([0, 5, 21]);
});

const conversas = passos.flatMap((p) => (p.tipo === 'conversa' ? [p] : []));
const turnos = conversas.flatMap((p) => p.turnos);

test('nas conversas, cada fala ruim tem o seu motivo, e ninguém é chamado de doutor nem de doutora', () => {
  for (const p of conversas) {
    const retornos = p.turnos.flatMap((t) => t.opcoes.map((o) => o.retorno));
    expect(new Set(retornos).size).toBe(retornos.length);
    for (const r of retornos) {
      expect(r.length).toBeGreaterThan(25);
      expect(r).not.toMatch(/^(errad|incorret|parab)/i);
    }
    // O app não sabe se quem estuda é homem ou mulher.
    for (const t of [p.abre ?? '', ...p.turnos.flatMap((x) => x.opcoes.map((o) => o.paciente))]) expect(t).not.toMatch(/doutor/i);
  }
});

test('a fala certa não mora sempre no mesmo lugar nem é sempre a mais comprida', () => {
  expect(turnos.length).toBeGreaterThan(10);
  const lugar = [0, 0, 0];
  let maisLonga = 0;
  for (const t of turnos) {
    const certa = t.opcoes.findIndex((o) => o.certa);
    lugar[certa]++;
    if (t.opcoes.every((o, i) => i === certa || o.voce.length < t.opcoes[certa].voce.length)) maisLonga++;
  }
  for (const n of lugar) expect(n / turnos.length).toBeLessThan(0.55);
  expect(maisLonga / turnos.length).toBeLessThan(0.5);
});

test('na escuta, o mais importante vem depois do silêncio e depois do tempo que se costuma esperar', () => {
  const escutas = passos.flatMap((p) => (p.tipo === 'escuta' && !p.ausculta ? [p] : []));
  expect(escutas.length).toBeGreaterThan(0);
  for (const p of escutas) {
    const i = p.falas.findIndex((f) => f.chave);
    expect(partesDaFala(p.falas[i - 1].texto).every((x) => x.gesto)).toBe(true);
    if (p.media) expect(p.falas[i].aos).toBeGreaterThan(p.media.segundos);
  }
});

test('no estetoscópio, o primeiro ruído só chega depois de mais de um minuto', () => {
  const auscultas = passos.flatMap((p) => (p.tipo === 'escuta' && p.ausculta ? [{ p, a: p.ausculta }] : []));
  expect(auscultas.length).toBeGreaterThan(0);
  for (const { p, a } of auscultas) expect(p.falas.find((f) => f.chave)!.aos * a.fator).toBeGreaterThan(60);
});

test('"RV 3,2" e "30 s" não se separam na virada da linha; palavras, sim', () => {
  expect(semQuebra('aumenta (RV 3,2), em 30 s ou 5 cm')).toBe('aumenta (RV\u00a03,2), em 30\u00a0s ou 5\u00a0cm');
  expect(semQuebra('um a cada 5 a 10 segundos, por 2 minutos')).toBe('um a cada 5 a 10 segundos, por 2 minutos');
});
