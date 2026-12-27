import { parseTopico } from './parse-topico';

// Aula: mesmos blocos `::: tipo` dos tópicos. Os blocos `resumo` e `gaveta`
// formam a ficha; todos os outros são passos, na ordem em que aparecem.
export function parseAula(markdown: string, caminho: string): Record<string, unknown> {
  const { frontmatter, blocos } = parseTopico(markdown, caminho);
  const { topico, ...resto } = frontmatter;
  const lista = blocos as Array<Record<string, unknown> & { tipo: string }>;
  const semTipo = (b: Record<string, unknown>) => Object.fromEntries(Object.entries(b).filter(([k]) => k !== 'tipo'));
  const resumos = lista.filter((b) => b.tipo === 'resumo');
  if (resumos.length !== 1) throw new Error(`${caminho}: a ficha precisa de um bloco "resumo" (achei ${resumos.length})`);
  return {
    ...resto,
    topicoId: topico,
    passos: lista.filter((b) => b.tipo !== 'resumo' && b.tipo !== 'gaveta'),
    ficha: { ...semTipo(resumos[0]), gavetas: lista.filter((b) => b.tipo === 'gaveta').map(semTipo) },
  };
}
