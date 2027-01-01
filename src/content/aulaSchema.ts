import { z } from 'zod';
import { arquivoDeSomSchema } from './somSchema';
import { NOMES_DOS_RITMOS, NOMES_DOS_TRACADOS } from './tracados';

// Aula em passos + ficha de consulta de um tópico (piloto 2026-12).
// Fonte: content/aulas/*.md, no mesmo formato de blocos dos tópicos.
// A aula ensina uma ideia por tela; a ficha guarda o texto inteiro do
// tópico em gavetas com nome (o build confere que nenhum bloco ficou fora).

const frac = z.number().min(0).max(1);
const nomeDeFigura = z.string().regex(/^[a-z0-9-]+$/);
const frase = z.string().min(1);

const cor = z.enum(['ok', 'alerta', 'azul', 'neutra']);

// Marcas por cima da figura, em frações da largura e da altura. O `rotulo`
// sai na legenda abaixo da figura, nunca sobre o desenho.
export const marcaSchema = z.discriminatedUnion('forma', [
  z.object({ forma: z.literal('ponto'), x: frac, y: frac, cor: cor.default('ok'), rotulo: frase.optional() }),
  z.object({ forma: z.literal('letra'), x: frac, y: frac, texto: z.string().min(1).max(2), cor: cor.default('neutra'), rotulo: frase.optional() }),
  z.object({ forma: z.literal('linha'), x1: frac, y1: frac, x2: frac, y2: frac, cor: cor.default('neutra'), rotulo: frase.optional() }),
  // Coluna da jugular sobre a figura pescoco-perfil: nível em cm acima do ângulo esternal.
  z.object({ forma: z.literal('coluna'), nivel: z.number().min(0).max(6.5), rotulo: frase.optional() }),
]);

// Uma linha do desenho do ciclo cardíaco (B1, B2 e o que houver entre elas).
export const cicloSchema = z.object({
  rotulo: frase.optional(),
  extras: z.array(z.enum(['b3', 'b4', 'b2-dividida', 'estalido'])).default([]),
  sopro: z.enum(['ejecao', 'regurgitacao', 'aspirativo', 'ruflar', 'continuo']).optional(),
  fases: z.boolean().default(false),
});

// Desenho de linha com nome pronto (ver tracados.ts): nota da percussão, fôlego.
export const tracadoSchema = z.object({
  curva: z.enum(NOMES_DOS_TRACADOS),
  rotulo: frase.optional(),
  // Escreve "Inspira" e "Expira" embaixo do fôlego, e os segundos embaixo dos ruídos da barriga.
  fases: z.boolean().default(true),
});

// O que anda no tempo: o pulso que bate no dedo (o ponto x, y da figura) ou o
// tórax que enche e esvazia.
export const ritmoSchema = z.object({
  curva: z.enum(NOMES_DOS_RITMOS),
  x: frac.optional(),
  y: frac.optional(),
  // Contagem: mostra o relógio, esconde o desenho e para no fim do trecho.
  conta: z.boolean().default(false),
});

// Desenho que se mexe: os quadros se sucedem no lugar da figura, que é o primeiro.
export const filmeSchema = z.object({
  quadros: z.array(nomeDeFigura).min(1).max(8),
  ms: z.number().int().min(80).max(1500).default(180),
  // 1, 2, 3, 2, 1... em vez de voltar do último para o primeiro.
  vaiEVolta: z.boolean().default(false),
  // Quanto o primeiro quadro espera antes de tudo recomeçar (sem isso, o mesmo que os outros).
  pausa: z.number().int().min(200).max(3000).optional(),
});

const visual = {
  figura: nomeDeFigura.optional(),
  filme: filmeSchema.optional(),
  // Enquanto o dedo aperta a figura, aparece esta outra: a mancha que some, o reflexo que salta.
  aperta: z.object({ figura: nomeDeFigura, texto: frase }).optional(),
  ritmo: ritmoSchema.optional(),
  marcas: z.array(marcaSchema).default([]),
  ciclos: z.array(cicloSchema).max(3).default([]),
  tracados: z.array(tracadoSchema).max(3).default([]),
  som: arquivoDeSomSchema.optional(),
};

const visualSchema = z.object(visual);
// Raio em frações da LARGURA da figura.
const alvo = z.object({ x: frac, y: frac, raio: z.number().positive().max(0.5) });
const caixa = z.object({ x0: frac, y0: frac, x1: frac, y1: frac });

const mostra = z.object({ tipo: z.literal('mostra'), titulo: frase, texto: frase, ...visual });

const compara = z.object({
  tipo: z.literal('compara'),
  titulo: frase,
  texto: frase.optional(),
  // Mostra juntas as marcas de todos os estados: tocar em uma escolhe o estado.
  juntos: z.boolean().default(false),
  estados: z.array(z.object({ nome: frase, texto: frase, ...visual })).min(2).max(5),
});

const pergunta = z
  .object({
    tipo: z.literal('pergunta'),
    titulo: frase,
    texto: frase.optional(),
    ...visual,
    opcoes: z
      .array(
        z.object({
          texto: frase,
          retorno: frase,
          certa: z.boolean().default(false),
          ciclo: cicloSchema.optional(),
          tracado: tracadoSchema.optional(),
          // Com figura em todas, as opções viram uma grade de imagens.
          figura: nomeDeFigura.optional(),
        }),
      )
      .min(2)
      .max(4),
    explica: frase,
    // Faixas de porcentagem mostradas na explicação.
    barras: z.array(z.object({ nome: frase, de: z.number().min(0).max(100), ate: z.number().min(0).max(100) })).default([]),
    depois: visualSchema.optional(),
  })
  .refine((p) => p.opcoes.filter((o) => o.certa).length === 1, { message: 'a pergunta precisa de exatamente uma opção certa' })
  .refine((p) => p.opcoes.every((o) => o.figura) || p.opcoes.every((o) => !o.figura), { message: 'ou todas as opções têm figura, ou nenhuma' });

// Toque no desenho (figura ou ciclo). As zonas explicam o erro típico; fora
// delas, `perto` serve para qualquer lugar errado.
const toque = z.object({
  tipo: z.literal('toque'),
  titulo: frase,
  texto: frase,
  ...visual,
  // Figura mostrada depois do acerto (ex.: a fita já no lugar).
  figuraDepois: nomeDeFigura.optional(),
  alvo: z.union([alvo, caixa]),
  zonas: z.array(caixa.extend({ texto: frase })).default([]),
  perto: frase,
  explica: frase,
  depois: z.array(marcaSchema).default([]),
});

// Palpação: arrastar o dedo até sentir a batida mais forte.
const procura = z.object({
  tipo: z.literal('procura'),
  titulo: frase,
  texto: frase,
  figura: nomeDeFigura,
  // Figura mostrada depois de achar (ex.: o coração que o paciente tem de fato).
  figuraDepois: nomeDeFigura.optional(),
  alvo,
  alcance: z.number().positive().max(1),
  medidor: frase,
  explica: frase,
  depois: z.array(marcaSchema).default([]),
});

// Exame com o dedo: cada ponto da figura responde quando é tocado (som,
// vibração, fala do paciente). O aluno examina, compara e diz onde está a
// alteração. A `resposta` descreve o que se percebe, nunca o diagnóstico.
const examina = z
  .object({
    tipo: z.literal('examina'),
    titulo: frase,
    texto: frase,
    figura: nomeDeFigura,
    figuraDepois: nomeDeFigura.optional(),
    gesto: z.enum(['percutir', 'sentir', 'auscultar', 'apertar', 'tocar', 'olhar', 'perguntar']),
    pontos: z
      .array(
        z.object({
          nome: frase,
          x: frac,
          y: frac,
          resposta: frase,
          som: arquivoDeSomSchema.optional(),
          // Vibração que chega à mão, de 0 a 1.
          forca: z.number().min(0).max(1).optional(),
          certa: z.boolean().default(false),
          retorno: frase.optional(),
        }),
      )
      .min(2)
      .max(12),
    // Quantos pontos examinar antes de poder responder.
    minimo: z.number().int().min(2).max(12).default(3),
    // O botão que responde com o último ponto tocado.
    botao: frase,
    perto: frase,
    explica: frase,
    depois: z.array(marcaSchema).default([]),
  })
  .refine((p) => p.pontos.some((x) => x.certa) && p.pontos.some((x) => !x.certa), { message: 'o exame precisa de ao menos um ponto certo e um errado' })
  .refine((p) => p.minimo <= p.pontos.length, { message: 'o mínimo de pontos passa do total' });

// Técnica em ordem: o aluno toca no que vem primeiro, depois no seguinte. Os
// itens são escritos na ordem certa; a tela embaralha. `cedo` diz o que dá
// errado quando aquele item é feito antes da hora.
const ordena = z.object({
  tipo: z.literal('ordena'),
  titulo: frase,
  texto: frase.optional(),
  ...visual,
  itens: z
    .array(z.object({ texto: frase, cedo: frase.optional() }))
    .min(3)
    .max(6)
    .refine((is) => is.slice(1).every((i) => i.cedo), { message: 'todo item depois do primeiro precisa do retorno "cedo"' }),
  explica: frase,
});

// Medir a pressão: insuflar, soltar devagar e marcar o primeiro som e o silêncio.
const pressao = z
  .object({
    tipo: z.literal('pressao'),
    titulo: frase,
    texto: frase,
    sistolica: z.number().int().min(80).max(230),
    diastolica: z.number().int().min(40).max(130),
    // Hiato auscultatório: o som some em `de` e volta em `ate`.
    hiato: z.object({ de: z.number().int(), ate: z.number().int() }).optional(),
    // Mostra o pulso no punho enquanto o manguito enche: palpar antes de ouvir.
    palpar: z.boolean().default(false),
    // A insuflação para aqui. O erro é da técnica proposta, não do aluno: não conta no placar.
    para: z.number().int().optional(),
    explica: frase,
  })
  .refine((p) => p.sistolica - p.diastolica >= 20, { message: 'a máxima precisa ficar bem acima da mínima' })
  .refine((p) => !p.hiato || (p.sistolica > p.hiato.de && p.hiato.de > p.hiato.ate && p.hiato.ate > p.diastolica), { message: 'o hiato precisa caber entre a máxima e a mínima' });

// Conversa com o paciente: a cada turno o aluno escolhe o que dizer e vê o que
// o paciente responde. Trecho entre parênteses é gesto, não fala: "(Espera em
// silêncio.)". No turno errado a conversa mostra a consequência e volta.
const conversa = z.object({
  tipo: z.literal('conversa'),
  titulo: frase,
  texto: frase.optional(),
  figura: nomeDeFigura.optional(),
  paciente: frase,
  abre: frase.optional(),
  turnos: z
    .array(
      z.object({
        opcoes: z
          .array(z.object({ voce: frase, paciente: frase, retorno: frase, certa: z.boolean().default(false) }))
          .min(2)
          .max(3)
          .refine((ops) => ops.filter((o) => o.certa).length === 1, { message: 'cada turno da conversa precisa de exatamente uma fala certa' }),
      }),
    )
    .min(1)
    .max(5),
  explica: frase,
});

// O paciente fala e o aluno decide quando interromper. A fala `chave` é a que
// muda a consulta. Não conta no placar: é a experiência que abre a explicação.
const escuta = z
  .object({
    tipo: z.literal('escuta'),
    titulo: frase,
    texto: frase,
    figura: nomeDeFigura.optional(),
    paciente: frase,
    segundos: z.number().int().min(10).max(60),
    falas: z.array(z.object({ aos: z.number().min(0), texto: frase, chave: z.boolean().default(false) })).min(3).max(8),
    // Quanto tempo se espera na vida real, para comparar.
    media: z.object({ nome: frase, segundos: z.number().positive() }).optional(),
    interrompeu: frase,
    esperou: frase,
    explica: frase,
    // Com o estetoscópio, em vez da fala: o relógio corre, e o som entra na fala chave.
    ausculta: z
      .object({
        som: arquivoDeSomSchema,
        x: frac,
        y: frac,
        // Quantos segundos do exame vale cada segundo da tela.
        fator: z.number().int().min(1).max(20).default(10),
        comecar: frase,
        // O que o botão propõe escrever antes e depois do primeiro ruído.
        antes: frase,
        depois: frase,
        // "Você escreveu “ausentes” com": a tela completa com "1 min 10 s."
        desistiu: frase,
        chave: frase,
      })
      .optional(),
  })
  .refine((p) => p.falas.filter((f) => f.chave).length === 1, { message: 'a escuta precisa de exatamente uma fala chave' })
  .refine((p) => !p.ausculta || p.figura !== undefined, { message: 'a escuta com estetoscópio precisa de figura' })
  .refine((p) => p.falas.every((f, i) => f.aos < p.segundos && (i === 0 || f.aos > p.falas[i - 1].aos)), { message: 'as falas da escuta precisam estar em ordem de tempo e antes do fim' });

// Um achado que só aparece com o tempo: a coluna da jugular sobe e desce.
const simula = z.object({
  tipo: z.literal('simula'),
  titulo: frase,
  texto: frase,
  figura: nomeDeFigura,
  segundos: z.number().positive().max(20),
  botao: frase,
  // O que o examinador ou o paciente faz a cada momento: [segundo, texto].
  fases: z.array(z.tuple([z.number().min(0), frase])).default([]),
  estados: z
    .array(z.object({ nome: frase, texto: frase, niveis: z.array(z.tuple([z.number().min(0), z.number().min(0).max(6.5)])).min(2) }))
    .min(2)
    .max(3),
});

const fim = z.object({ tipo: z.literal('fim'), titulo: frase, desfecho: frase, linhas: z.array(frase).length(3) });

export const passoSchema = z.discriminatedUnion('tipo', [mostra, compara, pergunta, toque, procura, examina, ordena, pressao, conversa, escuta, simula, fim]);

export const gavetaSchema = z.object({
  titulo: frase,
  resumo: frase,
  nivel: z.enum(['essencial', 'completo']).default('essencial'),
  texto: frase.optional(),
  passos: z.array(frase).default([]),
  pontos: z.array(frase).default([]),
  imagem: nomeDeFigura.optional(),
  sons: z.array(z.object({ arquivo: arquivoDeSomSchema, nome: frase })).default([]),
  // Referências aos blocos do tópico (ver chavesDosBlocos).
  blocos: z.array(frase).min(1),
});

export const fichaSchema = z.object({
  linhas: z.array(frase).length(3),
  imagem: nomeDeFigura,
  gavetas: z.array(gavetaSchema).min(3),
});

export const aulaSchema = z.object({
  topicoId: z.string().min(1),
  revisao: z.preprocess((v) => (v === 'ok' ? 'aprovada' : v), z.enum(['pendente', 'aprovada'])),
  minutos: z.number().int().positive(),
  caso: z.object({ titulo: frase, texto: frase, figura: nomeDeFigura }),
  passos: z
    .array(passoSchema)
    .min(4)
    .refine((ps) => ps.findIndex((p) => p.tipo === 'fim') === ps.length - 1, {
      message: 'a aula precisa terminar em um único passo "fim"',
    }),
  ficha: fichaSchema,
});

export type AlvoDeToque = z.infer<typeof toque>['alvo'];
export type Marca = z.infer<typeof marcaSchema>;
export type CorDeMarca = z.infer<typeof cor>;
export type CicloDesenho = z.infer<typeof cicloSchema>;
export type TracadoDesenho = z.infer<typeof tracadoSchema>;
export type RitmoDesenho = z.infer<typeof ritmoSchema>;
export type FilmeDesenho = z.infer<typeof filmeSchema>;
export type Visual = z.infer<typeof visualSchema>;
export type Passo = z.infer<typeof passoSchema>;
export type PassoDe<T extends Passo['tipo']> = Extract<Passo, { tipo: T }>;
export type Gaveta = z.infer<typeof gavetaSchema>;
export type Ficha = z.infer<typeof fichaSchema>;
export type Aula = z.infer<typeof aulaSchema>;

/** Os passos em que o aluno responde (contam no placar). */
export function ehPassoDeResposta(p: Passo): boolean {
  return p.tipo === 'pergunta' || p.tipo === 'toque' || p.tipo === 'examina' || p.tipo === 'ordena' || p.tipo === 'conversa' || (p.tipo === 'pressao' && p.para === undefined);
}

/** Nomes de todas as figuras de aula que a aula usa. */
export function figurasDaAula(aula: Aula): string[] {
  const nomes = new Set<string>([aula.caso.figura]);
  const guardar = (v?: Partial<Visual>) => [v?.figura, v?.aperta?.figura, ...(v?.filme?.quadros ?? [])].forEach((n) => n && nomes.add(n));
  for (const p of aula.passos) {
    if (p.tipo === 'fim' || p.tipo === 'pressao') continue;
    if (p.tipo === 'compara') p.estados.forEach(guardar);
    else {
      guardar(p);
      if (p.tipo === 'pergunta') [p.depois, ...p.opcoes].forEach((v) => guardar(v));
      if ((p.tipo === 'toque' || p.tipo === 'procura' || p.tipo === 'examina') && p.figuraDepois) nomes.add(p.figuraDepois);
    }
  }
  return [...nomes];
}

type BlocoComNome = { tipo: string; titulo?: string; nome?: string; imagem?: string; arquivo?: string };

/**
 * Nome estável de cada bloco do tópico, usado pelas gavetas da ficha:
 * `tipo:nome` quando o bloco tem nome (ex.: "sinal:Frêmito cardiovascular"),
 * `tipo:N` quando não tem (ex.: a segunda pérola é "perola:2").
 */
export function chavesDosBlocos(blocos: readonly BlocoComNome[]): string[] {
  const semNome = new Map<string, number>();
  return blocos.map((b) => {
    const nome = b.nome ?? b.imagem ?? b.arquivo ?? b.titulo;
    if (nome) return `${b.tipo}:${nome}`;
    const n = (semNome.get(b.tipo) ?? 0) + 1;
    semNome.set(b.tipo, n);
    return `${b.tipo}:${n}`;
  });
}

/** Blocos que a ficha mostra por conta própria: os títulos de seção e o quiz. */
export const FORA_DAS_GAVETAS: ReadonlySet<string> = new Set(['secao', 'quiz']);

/** Diferenças entre os blocos do tópico e as gavetas: vazio quando a ficha guarda tudo, uma vez só. */
export function conferirGavetas(blocos: readonly BlocoComNome[], gavetas: readonly { titulo: string; blocos: string[] }[]): string[] {
  const erros: string[] = [];
  const chaves = chavesDosBlocos(blocos);
  const validas = new Set(chaves.filter((_, i) => !FORA_DAS_GAVETAS.has(blocos[i].tipo)));
  const dono = new Map<string, string>();
  for (const g of gavetas) {
    for (const ref of g.blocos) {
      if (!validas.has(ref)) erros.push(`a gaveta "${g.titulo}" aponta para um bloco que não existe: "${ref}"`);
      else if (dono.has(ref)) erros.push(`o bloco "${ref}" está em duas gavetas: "${dono.get(ref)}" e "${g.titulo}"`);
      else dono.set(ref, g.titulo);
    }
  }
  for (const c of validas) if (!dono.has(c)) erros.push(`o bloco "${c}" não está em nenhuma gaveta da ficha`);
  return erros;
}
