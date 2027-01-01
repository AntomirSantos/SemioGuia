import { aulaSchema, chavesDosBlocos, conferirGavetas, ehPassoDeResposta, figurasDaAula, type Aula } from './aulaSchema';

const gaveta = (titulo: string, blocos: string[]) => ({ titulo, resumo: 'Resumo.', blocos });

const aulaBase = {
  topicoId: 'a/b/c',
  revisao: 'pendente',
  minutos: 5,
  caso: { titulo: 'Caso', texto: 'Um caso.', figura: 'figura-do-caso' },
  passos: [
    { tipo: 'mostra', titulo: 'Veja', texto: 'Texto.', figura: 'figura-um' },
    {
      tipo: 'compara',
      titulo: 'Compare',
      estados: [
        { nome: 'Um', texto: 'T1.', figura: 'figura-dois' },
        { nome: 'Dois', texto: 'T2.' },
      ],
    },
    {
      tipo: 'pergunta',
      titulo: 'E agora?',
      opcoes: [
        { texto: 'Certa', retorno: 'Porque sim.', certa: true },
        { texto: 'Errada', retorno: 'Veja o motivo.' },
      ],
      explica: 'Explicação.',
      depois: { figura: 'figura-tres' },
    },
    { tipo: 'fim', titulo: 'Acabou', desfecho: 'Desfecho.', linhas: ['Um.', 'Dois.', 'Três.'] },
  ],
  ficha: {
    linhas: ['Um.', 'Dois.', 'Três.'],
    imagem: 'prancha',
    gavetas: [gaveta('A', ['conceito:1']), gaveta('B', ['sinal:Um sinal']), gaveta('C', ['perola:1'])],
  },
};

const com = (mudanca: (a: any) => void) => {
  const copia = JSON.parse(JSON.stringify(aulaBase));
  mudanca(copia);
  return aulaSchema.safeParse(copia);
};

test('aceita a aula completa e preenche os padrões', () => {
  const aula = aulaSchema.parse(aulaBase);
  expect(aula.ficha.gavetas[0]).toMatchObject({ nivel: 'essencial', passos: [], pontos: [], sons: [] });
  expect(aula.passos[0]).toMatchObject({ marcas: [], ciclos: [] });
});

test('a pergunta precisa de exatamente uma opção certa', () => {
  expect(com((a) => { a.passos[2].opcoes[1].certa = true; }).success).toBe(false);
  expect(com((a) => { a.passos[2].opcoes[0].certa = false; }).success).toBe(false);
});

test('toda opção precisa de retorno próprio: não existe erro sem explicação', () => {
  expect(com((a) => { delete a.passos[2].opcoes[1].retorno; }).success).toBe(false);
});

test('a aula termina em um único passo fim', () => {
  expect(com((a) => { a.passos.pop(); a.passos.push(a.passos[0]); }).success).toBe(false);
  expect(com((a) => { a.passos.unshift(a.passos[3]); }).success).toBe(false);
});

test('lista as figuras da capa, dos estados e a que aparece depois da resposta', () => {
  expect(figurasDaAula(aulaSchema.parse(aulaBase)).sort()).toEqual(['figura-do-caso', 'figura-dois', 'figura-tres', 'figura-um']);
});

test('lista a figura que a palpação mostra depois de achar', () => {
  const r = com((a) => {
    a.passos[0] = {
      tipo: 'procura', titulo: 'Procure', texto: 'T.', figura: 'antes', figuraDepois: 'depois',
      alvo: { x: 0.5, y: 0.5, raio: 0.1 }, alcance: 0.4, medidor: 'Força', explica: 'E.',
    };
  });
  expect(figurasDaAula(r.data as Aula)).toEqual(expect.arrayContaining(['antes', 'depois']));
});

const conversa = (mudanca: (p: any) => void = () => {}) =>
  com((a) => {
    a.passos[0] = {
      tipo: 'conversa', titulo: 'Fale', paciente: 'Dona Ana', abre: 'Oi.', figura: 'sala', explica: 'E.',
      turnos: [{ opcoes: [{ voce: 'A?', paciente: 'Não.', retorno: 'Fechou.' }, { voce: 'B?', paciente: 'Sim.', retorno: 'Abriu.', certa: true }] }],
    };
    mudanca(a.passos[0]);
  });

test('conversa: uma fala certa em cada turno, e ela conta no placar', () => {
  const r = conversa();
  expect(r.success).toBe(true);
  expect(ehPassoDeResposta(r.data!.passos[0])).toBe(true);
  expect(figurasDaAula(r.data as Aula)).toContain('sala');
  expect(conversa((p) => { p.turnos[0].opcoes[0].certa = true; }).success).toBe(false);
  expect(conversa((p) => { delete p.turnos[0].opcoes[1].certa; }).success).toBe(false);
  expect(conversa((p) => { delete p.turnos[0].opcoes[0].retorno; }).success).toBe(false);
  expect(conversa((p) => { p.turnos = []; }).success).toBe(false);
});

const escuta = (mudanca: (p: any) => void = () => {}) =>
  com((a) => {
    a.passos[0] = {
      tipo: 'escuta', titulo: 'Ouça', texto: 'T.', paciente: 'Dona Ana', segundos: 20, interrompeu: 'I.', esperou: 'E.', explica: 'X.',
      falas: [{ aos: 0, texto: 'Um.' }, { aos: 8, texto: '(Cala.)' }, { aos: 14, texto: 'Três.', chave: true }],
    };
    mudanca(a.passos[0]);
  });

test('escuta: uma frase chave só, falas em ordem e dentro do tempo; não conta no placar', () => {
  const r = escuta();
  expect(r.success).toBe(true);
  expect(ehPassoDeResposta(r.data!.passos[0])).toBe(false);
  expect(escuta((p) => { p.falas[0].chave = true; }).success).toBe(false);
  expect(escuta((p) => { delete p.falas[2].chave; }).success).toBe(false);
  expect(escuta((p) => { p.falas[1].aos = 15; }).success).toBe(false);
  expect(escuta((p) => { p.segundos = 14; }).success).toBe(false);
});

test('escuta no estetoscópio: precisa da figura onde encostar, e de um som que existe', () => {
  const ausculta = { som: 'ruidos-normais', x: 0.5, y: 0.7, comecar: 'Encostar', antes: 'Sem ruídos', depois: 'Com ruídos', desistiu: 'Você escreveu com', chave: 'O ronco' };
  const r = escuta((p) => { p.figura = 'barriga'; p.ausculta = ausculta; });
  expect(r.success).toBe(true);
  expect((r.data!.passos[0] as { ausculta: { fator: number } }).ausculta.fator).toBe(10);
  expect(figurasDaAula(r.data as Aula)).toContain('barriga');
  expect(escuta((p) => { p.ausculta = ausculta; }).success).toBe(false);
  expect(escuta((p) => { p.figura = 'barriga'; p.ausculta = { ...ausculta, som: 'som-que-nao-existe' }; }).success).toBe(false);
});

test('figura em movimento: os quadros entram na lista de figuras, e o ritmo tem limites', () => {
  const filme = (f: unknown) => com((a) => { a.passos[0].filme = f; });
  const r = filme({ quadros: ['quadro-dois', 'quadro-tres'] });
  expect(r.success).toBe(true);
  expect((r.data!.passos[0] as { filme: unknown }).filme).toEqual({ quadros: ['quadro-dois', 'quadro-tres'], ms: 180, vaiEVolta: false });
  expect(figurasDaAula(r.data as Aula)).toEqual(expect.arrayContaining(['figura-um', 'quadro-dois', 'quadro-tres']));
  expect(filme({ quadros: [] }).success).toBe(false);
  expect(filme({ quadros: ['quadro-dois'], ms: 20 }).success).toBe(false);
  // O mesmo quadro pode se repetir, para o movimento parar um instante, e a pausa também tem limites.
  expect(filme({ quadros: ['quadro-dois', 'quadro-dois'], pausa: 900 }).success).toBe(true);
  expect(filme({ quadros: ['quadro-dois'], pausa: 50 }).success).toBe(false);
});

const exame = (mudanca: (p: any) => void = () => {}) =>
  com((a) => {
    a.passos[0] = {
      tipo: 'examina', titulo: 'Bata', texto: 'T.', figura: 'costas', figuraDepois: 'orgaos', gesto: 'percutir',
      pontos: [
        { nome: 'A', x: 0.2, y: 0.2, resposta: 'Cheio.', som: 'percussao-clara' },
        { nome: 'B', x: 0.8, y: 0.2, resposta: 'Seco.', som: 'percussao-macica', certa: true },
      ],
      minimo: 2, botao: 'É aqui', perto: 'Desça.', explica: 'E.',
    };
    mudanca(a.passos[0]);
  });

test('o exame com o dedo precisa de contraste: um ponto certo, um errado e o mínimo possível de cumprir', () => {
  const r = exame();
  expect(r.success).toBe(true);
  expect(figurasDaAula(r.data as Aula)).toEqual(expect.arrayContaining(['costas', 'orgaos']));
  expect(exame((p) => { p.pontos[0].certa = true; }).success).toBe(false);
  expect(exame((p) => { p.pontos[1].certa = false; }).success).toBe(false);
  expect(exame((p) => { p.minimo = 3; }).success).toBe(false);
  expect(exame((p) => { p.pontos[0].som = 'som-que-nao-existe'; }).success).toBe(false);
});

test('opções em figura: todas ou nenhuma, e cada figura entra na lista da aula', () => {
  const r = com((a) => { a.passos[2].opcoes.forEach((o: any, i: number) => { o.figura = `rosto-${i}`; }); });
  expect(figurasDaAula(r.data as Aula)).toEqual(expect.arrayContaining(['rosto-0', 'rosto-1']));
  expect(com((a) => { a.passos[2].opcoes[0].figura = 'rosto-0'; }).success).toBe(false);
});

test('a figura que aparece ao apertar e a que troca depois do toque também entram na lista', () => {
  const r = com((a) => {
    a.passos[0].aperta = { figura: 'com-vidro', texto: 'Aperte.' };
    a.passos.splice(1, 0, { tipo: 'toque', titulo: 'T', texto: 'T.', figura: 'sem-fita', figuraDepois: 'com-fita', alvo: { x: 0.5, y: 0.5, raio: 0.1 }, perto: 'P.', explica: 'E.' });
  });
  expect(figurasDaAula(r.data as Aula)).toEqual(expect.arrayContaining(['com-vidro', 'sem-fita', 'com-fita']));
});

test('em ordem: todo item depois do primeiro explica por que ainda é cedo', () => {
  const ordena = (itens: unknown[]) => com((a) => { a.passos[0] = { tipo: 'ordena', titulo: 'T', itens, explica: 'E.' }; }).success;
  expect(ordena([{ texto: 'A' }, { texto: 'B', cedo: 'Cedo.' }, { texto: 'C', cedo: 'Cedo.' }])).toBe(true);
  expect(ordena([{ texto: 'A' }, { texto: 'B' }, { texto: 'C', cedo: 'Cedo.' }])).toBe(false);
  expect(ordena([{ texto: 'A' }, { texto: 'B', cedo: 'Cedo.' }])).toBe(false);
});

test('a medida da pressão precisa ser possível: máxima acima da mínima e hiato entre as duas', () => {
  const pressao = (extra: object) => com((a) => { a.passos[0] = { tipo: 'pressao', titulo: 'T', texto: 'T.', sistolica: 170, diastolica: 90, explica: 'E.', ...extra }; }).success;
  expect(pressao({})).toBe(true);
  expect(pressao({ hiato: { de: 150, ate: 120 } })).toBe(true);
  expect(pressao({ hiato: { de: 120, ate: 150 } })).toBe(false);
  expect(pressao({ hiato: { de: 180, ate: 150 } })).toBe(false);
  expect(pressao({ diastolica: 130, sistolica: 140 })).toBe(false);
});

const blocos = [
  { tipo: 'secao', titulo: 'Começo' },
  { tipo: 'conceito' },
  { tipo: 'sinal', nome: 'Um sinal' },
  { tipo: 'perola' },
  { tipo: 'perola' },
  { tipo: 'ilustracao', imagem: 'prancha' },
  { tipo: 'quiz' },
];

test('cada bloco ganha um nome estável: pelo nome, pela figura ou pela posição', () => {
  expect(chavesDosBlocos(blocos)).toEqual(['secao:Começo', 'conceito:1', 'sinal:Um sinal', 'perola:1', 'perola:2', 'ilustracao:prancha', 'quiz:1']);
});

test('a ficha que guarda tudo uma vez passa; título de seção e quiz ficam de fora', () => {
  expect(conferirGavetas(blocos, [gaveta('A', ['conceito:1', 'sinal:Um sinal']), gaveta('B', ['perola:1', 'perola:2', 'ilustracao:prancha'])])).toEqual([]);
});

test('a ficha acusa bloco esquecido, repetido e inexistente', () => {
  const erros = conferirGavetas(blocos, [gaveta('A', ['conceito:1', 'sinal:Um sinal', 'sinal:Outro']), gaveta('B', ['conceito:1', 'perola:1', 'ilustracao:prancha'])]);
  expect(erros).toHaveLength(3);
  expect(erros.join('\n')).toMatch(/não existe: "sinal:Outro"/);
  expect(erros.join('\n')).toMatch(/"conceito:1" está em duas gavetas: "A" e "B"/);
  expect(erros.join('\n')).toMatch(/"perola:2" não está em nenhuma gaveta/);
});
