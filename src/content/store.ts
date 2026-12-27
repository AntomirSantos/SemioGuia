import { conteudoSchema, type Conteudo, type Sistema, type Topico } from './schema';
import type { Caso } from './casoSchema';
import type { Aula } from './aulaSchema';

export function carregarConteudo(dados: unknown): Conteudo {
  return conteudoSchema.parse(dados);
}

export function listarSistemas(c: Conteudo): Sistema[] {
  return [...c.sistemas].sort((a, b) => a.ordem - b.ordem);
}

export function obterSistema(c: Conteudo, sistemaId: string): Sistema | undefined {
  return c.sistemas.find((s) => s.id === sistemaId);
}

export function listarTodosTopicos(c: Conteudo): Topico[] {
  return c.sistemas.flatMap((s) => s.capitulos.flatMap((k) => k.topicos));
}

export function obterTopico(c: Conteudo, topicoId: string): Topico | undefined {
  return listarTodosTopicos(c).find((t) => t.id === topicoId);
}

export function listarCasos(c: Conteudo): Caso[] {
  return c.casos;
}

export function obterCaso(c: Conteudo, casoId: string): Caso | undefined {
  return c.casos.find((caso) => caso.id === casoId);
}

export function obterAula(c: Conteudo, topicoId: string): Aula | undefined {
  return c.aulas.find((a) => a.topicoId === topicoId);
}

/** O tópico com aula que vem depois deste, na ordem do guia. */
export function proximaAula(c: Conteudo, topicoId: string): Topico | undefined {
  const comAula = new Set(c.aulas.map((a) => a.topicoId));
  const ordem = c.sistemas.flatMap((s) =>
    s.capitulos.flatMap((k) => [...k.topicos].sort((a, b) => a.ordem - b.ordem).filter((t) => comAula.has(t.id))),
  );
  const i = ordem.findIndex((t) => t.id === topicoId);
  return i < 0 ? undefined : ordem[i + 1];
}

/**
 * Um sistema conta como revisado quando TODOS os seus tópicos passaram pela
 * revisão do autor (`revisao: 'aprovada'`; 'ok' no frontmatter é normalizado
 * para 'aprovada' pelo schema). Beta §9.4: a home ordena revisados primeiro
 * com o marcador "Revisado".
 */
export function sistemaRevisado(s: Sistema): boolean {
  const topicos = s.capitulos.flatMap((k) => k.topicos);
  return topicos.length > 0 && topicos.every((t) => t.revisao === 'aprovada');
}
