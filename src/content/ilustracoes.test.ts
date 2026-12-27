import { existsSync } from 'fs';
import { join } from 'path';
import { ILUSTRACOES } from './ilustracoes';

const conteudo = require('../../assets/generated/content.json') as {
  sistemas: { capitulos: { topicos: { id: string; blocos: { tipo: string; imagem?: string }[] }[] }[] }[];
};
const topicos = conteudo.sistemas.flatMap((s) => s.capitulos.flatMap((c) => c.topicos));
const usadas = topicos.flatMap((t) => t.blocos.filter((b) => b.tipo === 'ilustracao').map((b) => b.imagem as string));

test('toda figura citada no conteúdo existe no mapa e em assets/ilustracoes', () => {
  const faltam = usadas.filter(
    (n) => !ILUSTRACOES[n] || !existsSync(join(__dirname, `../../assets/ilustracoes/${n}.webp`)),
  );
  expect(faltam).toEqual([]);
});

test('nenhuma figura se repete, e nenhuma fica sem uso', () => {
  expect(new Set(usadas).size).toBe(usadas.length);
  // A das posições do exame aparece na tela Exame completo, fora dos tópicos.
  expect(Object.keys(ILUSTRACOES).filter((n) => !usadas.includes(n))).toEqual(['o-exame-completo-1']);
});

test('todo tópico tem ao menos uma figura', () => {
  expect(topicos.filter((t) => !t.blocos.some((b) => b.tipo === 'ilustracao')).map((t) => t.id)).toEqual([]);
});
