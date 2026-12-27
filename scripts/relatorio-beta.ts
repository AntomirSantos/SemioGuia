// Relatório do beta (plano de validação §2/§9.1): consome os JSONs que os
// alunos exportam pelo botão "Exportar dados de uso" no Perfil e calcula as
// métricas de decisão: retenção D1/D7, sessões por semana e, nas aulas em
// passos, onde cada uma trava.
//
// Uso: npm run relatorio:beta -- exports/*.json
//
// Definições (documentadas aqui porque o número depende delas):
// - Dia 0 de um aluno = dia UTC do seu primeiro evento.
// - Retido em D(n) = tem ao menos um evento no dia 0 + n (retenção clássica
//   de dia calendário, não "n dias ou mais").
// - Elegível para D(n) = o dia 0 + n não é depois do último dia observado em
//   TODO o conjunto (quem entrou ontem ainda não pode contar contra o D7).
// - Sessão = sequência de eventos do mesmo aluno com intervalos ≤ 30 min;
//   um intervalo maior abre nova sessão. Semana = semana ISO (UTC) do
//   primeiro evento da sessão.
// - Acerto de primeira em um passo da aula = a PRIMEIRA resposta de cada aluno
//   àquele passo; refazer a aula não muda o número.
// - Parou no passo N = começou, não terminou, e N foi o último que respondeu
//   (0 = saiu antes de responder qualquer coisa).

import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import type { RegistroEvento } from '../src/analytics/types';

export interface ExportacaoBeta {
  userId: string;
  eventos: RegistroEvento[];
}

export interface Retencao {
  n: number;
  elegiveis: number;
  retidos: number;
  proporcao: number | null; // null quando não há elegíveis
}

export interface SemanaDeSessoes {
  semana: string; // ex.: 2026-S37
  sessoes: number;
  usuarios: number;
  sessoesPorUsuario: number;
}

export interface UsoDaAula {
  topicoId: string;
  iniciaram: number;
  concluiram: number;
  passos: { passo: number; alunos: number; dePrimeira: number }[];
  pararam: { passo: number; alunos: number }[];
}

export interface RelatorioBeta {
  usuarios: number;
  eventosTotais: number;
  eventosPorTipo: Record<string, number>;
  retencaoD1: Retencao;
  retencaoD7: Retencao;
  sessoesPorSemana: SemanaDeSessoes[];
  aulas: UsoDaAula[];
}

export const INTERVALO_SESSAO_MS = 30 * 60 * 1000;
const DIA_MS = 24 * 60 * 60 * 1000;

/** Aceita o envelope do app ({app, formato, userId, eventos}) ou um array puro. */
export function lerExportacao(json: string): ExportacaoBeta {
  const dado = JSON.parse(json) as
    | { userId?: string; eventos?: RegistroEvento[] }
    | RegistroEvento[];
  if (Array.isArray(dado)) {
    const userId = dado[0]?.userId ?? 'desconhecido';
    return { userId, eventos: dado };
  }
  if (!Array.isArray(dado.eventos)) {
    throw new Error('exportação sem a lista `eventos`');
  }
  return { userId: dado.userId ?? dado.eventos[0]?.userId ?? 'desconhecido', eventos: dado.eventos };
}

/** Dia UTC (YYYY-MM-DD) de um carimbo epoch-ms. */
export function diaUtc(em: number): string {
  return new Date(em).toISOString().slice(0, 10);
}

/** Semana ISO 8601 (UTC) de um carimbo, ex.: "2026-S37". */
export function semanaIso(em: number): string {
  const d = new Date(em);
  const dt = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()));
  const diaSemana = dt.getUTCDay() || 7; // ISO: segunda=1 … domingo=7
  dt.setUTCDate(dt.getUTCDate() + 4 - diaSemana); // quinta-feira da mesma semana
  const ano = dt.getUTCFullYear();
  const inicioDoAno = Date.UTC(ano, 0, 1);
  const semana = Math.ceil(((dt.getTime() - inicioDoAno) / DIA_MS + 1) / 7);
  return `${ano}-S${String(semana).padStart(2, '0')}`;
}

function porUsuario(exportacoes: ExportacaoBeta[]): Map<string, number[]> {
  const mapa = new Map<string, number[]>();
  for (const exp of exportacoes) {
    const carimbos = mapa.get(exp.userId) ?? [];
    for (const e of exp.eventos) carimbos.push(e.em);
    mapa.set(exp.userId, carimbos);
  }
  for (const carimbos of mapa.values()) carimbos.sort((a, b) => a - b);
  return mapa;
}

export function calcularRetencao(exportacoes: ExportacaoBeta[], n: number): Retencao {
  const usuarios = porUsuario(exportacoes);
  let ultimoDiaObservado = '';
  for (const carimbos of usuarios.values()) {
    for (const em of carimbos) {
      const dia = diaUtc(em);
      if (dia > ultimoDiaObservado) ultimoDiaObservado = dia;
    }
  }

  let elegiveis = 0;
  let retidos = 0;
  for (const carimbos of usuarios.values()) {
    if (carimbos.length === 0) continue;
    const dia0Ms = Date.parse(`${diaUtc(carimbos[0])}T00:00:00.000Z`);
    const diaAlvo = diaUtc(dia0Ms + n * DIA_MS);
    if (diaAlvo > ultimoDiaObservado) continue; // janela ainda não fechou
    elegiveis += 1;
    if (carimbos.some((em) => diaUtc(em) === diaAlvo)) retidos += 1;
  }
  return { n, elegiveis, retidos, proporcao: elegiveis > 0 ? retidos / elegiveis : null };
}

/** Divide os carimbos ordenados de um usuário em sessões (gap > 30 min abre nova). */
export function dividirEmSessoes(carimbosOrdenados: number[]): number[][] {
  const sessoes: number[][] = [];
  let atual: number[] = [];
  for (const em of carimbosOrdenados) {
    if (atual.length > 0 && em - atual[atual.length - 1] > INTERVALO_SESSAO_MS) {
      sessoes.push(atual);
      atual = [];
    }
    atual.push(em);
  }
  if (atual.length > 0) sessoes.push(atual);
  return sessoes;
}

export function calcularSessoesPorSemana(exportacoes: ExportacaoBeta[]): SemanaDeSessoes[] {
  const usuarios = porUsuario(exportacoes);
  const porSemana = new Map<string, { sessoes: number; usuarios: Set<string> }>();
  for (const [userId, carimbos] of usuarios) {
    for (const sessao of dividirEmSessoes(carimbos)) {
      const semana = semanaIso(sessao[0]);
      const acc = porSemana.get(semana) ?? { sessoes: 0, usuarios: new Set<string>() };
      acc.sessoes += 1;
      acc.usuarios.add(userId);
      porSemana.set(semana, acc);
    }
  }
  return Array.from(porSemana.entries())
    .sort(([a], [b]) => a.localeCompare(b))
    .map(([semana, acc]) => ({
      semana,
      sessoes: acc.sessoes,
      usuarios: acc.usuarios.size,
      sessoesPorUsuario: acc.sessoes / acc.usuarios.size,
    }));
}

export function calcularAulas(exportacoes: ExportacaoBeta[]): UsoDaAula[] {
  type Aluno = { terminou: boolean; respostas: Map<number, boolean> };
  const porTopico = new Map<string, Map<string, Aluno>>();
  const eventos = exportacoes.flatMap((x) => x.eventos.map((e) => ({ ...e, aluno: x.userId }))).sort((a, b) => a.em - b.em);
  for (const { evento, propriedades: p, aluno } of eventos) {
    if (evento !== 'aula_iniciada' && evento !== 'aula_respondida' && evento !== 'aula_concluida') continue;
    const topicoId = String(p.topicoId);
    const alunos = porTopico.get(topicoId) ?? new Map<string, Aluno>();
    porTopico.set(topicoId, alunos);
    const dele = alunos.get(aluno) ?? { terminou: false, respostas: new Map<number, boolean>() };
    alunos.set(aluno, dele);
    if (evento === 'aula_concluida') dele.terminou = true;
    const passo = Number(p.passo);
    if (evento === 'aula_respondida' && !dele.respostas.has(passo)) dele.respostas.set(passo, p.certo === true);
  }
  const contar = (numeros: number[]) => {
    const mapa = new Map<number, number>();
    for (const n of numeros) mapa.set(n, (mapa.get(n) ?? 0) + 1);
    return [...mapa].sort(([a], [b]) => a - b);
  };
  return [...porTopico]
    .sort(([a], [b]) => a.localeCompare(b))
    .map(([topicoId, mapa]) => {
      const alunos = [...mapa.values()];
      const respostas = alunos.flatMap((a) => [...a.respostas]);
      return {
        topicoId,
        iniciaram: alunos.length,
        concluiram: alunos.filter((a) => a.terminou).length,
        passos: contar(respostas.map(([passo]) => passo)).map(([passo, total]) => ({
          passo,
          alunos: total,
          dePrimeira: respostas.filter(([n, certo]) => n === passo && certo).length,
        })),
        pararam: contar(alunos.filter((a) => !a.terminou).map((a) => Math.max(0, ...a.respostas.keys()))).map(([passo, total]) => ({ passo, alunos: total })),
      };
    });
}

export function calcularRelatorio(exportacoes: ExportacaoBeta[]): RelatorioBeta {
  const eventosPorTipo: Record<string, number> = {};
  let eventosTotais = 0;
  for (const exp of exportacoes) {
    for (const e of exp.eventos) {
      eventosTotais += 1;
      eventosPorTipo[e.evento] = (eventosPorTipo[e.evento] ?? 0) + 1;
    }
  }
  return {
    usuarios: porUsuario(exportacoes).size,
    eventosTotais,
    eventosPorTipo,
    retencaoD1: calcularRetencao(exportacoes, 1),
    retencaoD7: calcularRetencao(exportacoes, 7),
    sessoesPorSemana: calcularSessoesPorSemana(exportacoes),
    aulas: calcularAulas(exportacoes),
  };
}

function formatarRetencao(r: Retencao): string {
  if (r.proporcao === null) return `D${r.n}: sem elegíveis ainda`;
  return `D${r.n}: ${(r.proporcao * 100).toFixed(1)}% (${r.retidos}/${r.elegiveis} elegíveis)`;
}

/** Títulos dos tópicos e dos passos, do conteúdo compilado (o relatório funciona sem ele). */
function titulosDasAulas(): Map<string, { topico: string; passos: string[] }> {
  const caminho = join(__dirname, '..', 'assets', 'generated', 'content.json');
  if (!existsSync(caminho)) return new Map();
  const c = JSON.parse(readFileSync(caminho, 'utf8')) as {
    sistemas: { capitulos: { topicos: { id: string; titulo: string }[] }[] }[];
    aulas?: { topicoId: string; passos: { titulo: string }[] }[];
  };
  const nomes = new Map(c.sistemas.flatMap((s) => s.capitulos.flatMap((k) => k.topicos.map((t) => [t.id, t.titulo] as const))));
  return new Map((c.aulas ?? []).map((a) => [a.topicoId, { topico: nomes.get(a.topicoId) ?? a.topicoId, passos: a.passos.map((p) => p.titulo) }]));
}

function imprimirAulas(aulas: UsoDaAula[]) {
  if (aulas.length === 0) return;
  const titulos = titulosDasAulas();
  console.log('\nAulas em passos (acerto na primeira resposta de cada aluno):');
  for (const a of aulas) {
    const t = titulos.get(a.topicoId);
    console.log(`  ${t?.topico ?? a.topicoId}: ${a.iniciaram} começaram, ${a.concluiram} terminaram`);
    for (const p of a.passos) {
      const aviso = p.dePrimeira * 2 < p.alunos ? '  ← menos da metade: rever este passo' : '';
      console.log(`    passo ${p.passo}: ${p.dePrimeira} de ${p.alunos}  ${t?.passos[p.passo - 1] ?? ''}${aviso}`);
    }
    for (const p of a.pararam) {
      console.log(p.passo === 0 ? `    saíram antes de responder: ${p.alunos}` : `    pararam depois do passo ${p.passo}: ${p.alunos}`);
    }
  }
}

function main() {
  const arquivos = process.argv.slice(2);
  if (arquivos.length === 0) {
    console.error('Uso: npm run relatorio:beta -- <exportacao1.json> [exportacao2.json ...]');
    process.exit(1);
  }
  const exportacoes = arquivos.map((caminho) => lerExportacao(readFileSync(caminho, 'utf8')));
  const r = calcularRelatorio(exportacoes);

  console.log(`Exportações lidas: ${arquivos.length}`);
  console.log(`Alunos (userIds distintos): ${r.usuarios}`);
  console.log(`Eventos totais: ${r.eventosTotais}`);
  console.log('\nEventos por tipo:');
  for (const [evento, n] of Object.entries(r.eventosPorTipo).sort(([, a], [, b]) => b - a)) {
    console.log(`  ${evento}: ${n}`);
  }
  console.log('\nRetenção (dia calendário UTC):');
  console.log(`  ${formatarRetencao(r.retencaoD1)}`);
  console.log(`  ${formatarRetencao(r.retencaoD7)}  ← critério de decisão: ≥ 40%`);
  console.log('\nSessões por semana (gap de 30 min abre nova sessão):');
  for (const s of r.sessoesPorSemana) {
    console.log(
      `  ${s.semana}: ${s.sessoes} sessões · ${s.usuarios} alunos ativos · ${s.sessoesPorUsuario.toFixed(1)} sessões/aluno`,
    );
  }
  imprimirAulas(r.aulas);
}

if (require.main === module) {
  main();
}
