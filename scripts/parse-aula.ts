import { parseTopico } from './parse-topico';

/**
 * Confere e arruma o que vem do YAML:
 * - texto com vírgula sem aspas dentro de `{ }` vira uma chave vazia e some da
 *   tela sem avisar; aqui isso é erro, com o trecho apontado;
 * - quebra de linha simples é só a dobra do arquivo e vira espaço (linha em
 *   branco continua separando parágrafos).
 */
function arrumar(valor: unknown, onde: string): unknown {
  if (typeof valor === 'string') return valor.trim().replace(/([^\n])\n(?!\n)[ \t]*/g, '$1 ');
  if (Array.isArray(valor)) return valor.map((v, i) => arrumar(v, `${onde}[${i}]`));
  if (valor === null || typeof valor !== 'object') return valor;
  return Object.fromEntries(
    Object.entries(valor).map(([chave, v]) => {
      if (v === null) throw new Error(`${onde}: "${chave}" ficou vazio. Falta pôr entre aspas um texto com vírgula?`);
      return [chave, arrumar(v, `${onde}.${chave}`)];
    }),
  );
}

// Aula: mesmos blocos `::: tipo` dos tópicos. Os blocos `resumo` e `gaveta`
// formam a ficha; todos os outros são passos, na ordem em que aparecem.
export function parseAula(markdown: string, caminho: string): Record<string, unknown> {
  const { frontmatter, blocos } = parseTopico(markdown, caminho);
  const { topico, ...resto } = arrumar(frontmatter, 'cabeçalho') as Record<string, unknown>;
  const lista = blocos.map((b, i) => arrumar(b, `bloco ${i + 1} (${(b as { tipo: string }).tipo})`)) as Array<Record<string, unknown> & { tipo: string }>;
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
