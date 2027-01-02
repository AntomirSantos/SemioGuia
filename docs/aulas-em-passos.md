# Aulas em passos e ficha de consulta

O formato nasceu em dezembro de 2026, com os 4 tópicos do exame do coração, e
vai sendo levado ao guia inteiro, um sistema por vez. O mesmo tópico abre em
dois modos:

- **Aprender:** uma aula em passos, aberta por um paciente, com uma ideia por
  tela. O aluno responde, toca na figura, ouve e palpa antes de ver a resposta.
- **Consultar:** o essencial em três linhas e uma figura, e o resto em gavetas
  com nome. "Completo" abre o texto revisado do guia inteiro dentro delas.

| Sistema | Aulas |
|---|---|
| Aparelho cardiovascular | 4 de 4 |
| Aparelho respiratório | 4 de 4 |
| Exame físico geral | 7 de 7 |
| Anamnese | 4 de 4 |
| Exame do abdome | 4 de 4 |
| Cabeça e pescoço | 4 de 4 |
| Veias e artérias | 4 de 4 |
| Sistema nervoso | 6 de 6 |
| Os outros quatro | seguem na leitura por seções |

Um tópico passa para o novo formato assim que existe um arquivo dele em
`content/aulas/`.

## Onde fica cada coisa

| Caminho | O que é |
|---|---|
| `content/aulas/*.md` | as aulas e as fichas, no formato de blocos dos tópicos |
| `src/content/aulaSchema.ts` | o formato: tipos de passo, marcas da figura, gavetas |
| `assets/aulas/*.webp` | figuras sem nomes escritos, com a marca SemioGuia |
| `livro/figuras-de-aula.py` | gera as figuras das aulas a partir das pranchas do livro |
| `livro/desenhos-de-aula.py` | desenha os quadros que o livro não tem sem texto (heredograma), em `livro/quadros-de-aula/` |
| `livro/movimento.py` | deforma um desenho parado em alguns quadros, para a figura que se mexe (onda na barriga, aorta que pulsa, mão que afunda) |
| `src/content/tracados.ts` | os desenhos de linha com nome: nota da percussão, fôlego, pulso, ritmo da respiração, curva da febre e ruídos da barriga |
| `src/aulas/` | as telas: capa, passos, ficha |

`npm run build:content` recusa a aula se faltar uma figura, se uma pergunta não
tiver exatamente uma resposta certa ou se **algum bloco do tópico ficar fora das
gavetas**. Assim, nenhum texto revisado some da ficha.

## Tipos de passo

| Tipo | Para quê |
|---|---|
| `pergunta` | três opções; cada opção errada explica o próprio equívoco |
| `toque` | tocar no lugar certo da figura ou do desenho do ciclo cardíaco |
| `examina` | examinar tocando nos pontos da figura: cada um responde com som, vibração ou o que se percebe, e o aluno diz onde está a alteração |
| `ordena` | pôr a técnica em ordem, tocando no que vem primeiro |
| `pressao` | medir a pressão: segurar para insuflar, soltar devagar, ouvir e marcar os dois números |
| `procura` | arrastar o dedo até sentir a batida mais forte |
| `conversa` | escolher o que dizer, fala por fala, e ver o que o paciente responde |
| `escuta` | ouvir o paciente contar, com relógio, e interromper quando achar que já basta; ou, com `ausculta`, esperar um som no estetoscópio |
| `simula` | um achado que só aparece com o tempo (a coluna da jugular) |
| `compara` | alternar entre estados na mesma figura |
| `mostra` | uma figura e duas frases |
| `fim` | o desfecho do caso e três frases para levar |

### O passo `examina`

Serve para tudo o que se faz ponto a ponto: percutir, pôr a mão, auscultar,
apertar, testar a sensibilidade, olhar de perto ou perguntar (`gesto`). Com
`gesto: perguntar`, cada ponto responde com a fala do paciente, entre aspas.

- Cada ponto tem `nome`, lugar (`x`, `y`) e `resposta`: **o que se percebe ali,
  nunca o diagnóstico**. Pode ter `som` e `forca` (0 a 1, vira vibração e barra).
- O aluno só responde depois de examinar `minimo` pontos: achar no primeiro
  toque não basta, porque o exame vive de comparação.
- Ponha pelo menos um ponto **diferente e normal** (frêmito mais forte em cima, à
  direita; som broncovesicular entre as escápulas) com `retorno` próprio.
- Todo som usado aqui precisa de desenho em `TRACADO_DO_SOM`: quem está sem
  áudio acompanha pelo traçado. Som novo pede três coisas: a receita em
  `scripts/gerar-sons.py`, `python3 scripts/gerar-envelopes.py` e a linha em
  `src/config/sons.ts`.

### Os passos `conversa` e `escuta`

São os passos da anamnese: o aluno treina a fala, não só o nome da técnica.

- `conversa` tem de 1 a 5 `turnos`, cada um com 2 ou 3 `opcoes`: `voce` (o que o
  aluno diz), `paciente` (o que ele responde) e `retorno`. Uma opção é a certa.
- A fala errada também recebe resposta: o paciente se fecha, concorda por
  educação ou muda de assunto. É isso que ensina. O `retorno` só explica.
- Texto entre parênteses é gesto, não fala: "(baixa os olhos) Tem uma coisa."
- `escuta` tem de 3 a 8 `falas` com o segundo em que saem (`aos`). Uma é a
  `chave`, sempre depois de uma pausa. `interrompeu` e `esperou` são os dois finais.
- Com `ausculta: { som, x, y, fator, comecar, antes, depois, desistiu, chave }`, a
  escuta vira o silêncio do estetoscópio: o aluno decide quando anotar "ausentes".
  O relógio corre `fator` vezes mais depressa (10, se não disser), e **o texto
  precisa avisar**. A figura é obrigatória, e o som só toca na hora da `chave`.

### A opção certa não pode se entregar

A certa não deve ser sempre a frase mais comprida, nem ficar sempre no mesmo
lugar. Um teste em `src/aulas/tecnicas.test.ts` cobra isso das conversas. Nas
perguntas, confira a olho antes de fechar a aula.

### Peças que entram em qualquer passo com figura

- `ritmo: { curva: pulso-fibrilacao, x: 0.7, y: 0.66 }`: o aluno põe o dedo na
  artéria e sente o pulso (vibração, anel e o desenho que se forma). Com uma
  curva `respiracao-*`, o tórax da figura enche e esvazia. Com `conta: true`,
  aparece um relógio para contar.
- `aperta: { figura: manchas-escuras-vidro, texto: Aperte para encostar o vidro }`:
  enquanto o dedo aperta, entra a segunda figura.
- `opcoes[].figura`: as opções viram figuras com letra. O `texto` é o nome, que só
  aparece depois da resposta. Ou todas têm figura, ou nenhuma.
- `filme: { quadros: [aorta-2, aorta-3], ms: 190, vaiEVolta: true }`: a figura se
  mexe, trocando de quadro (1 a 8 quadros além do primeiro, de 80 a 1500 ms cada).
  Um quadro repetido na lista faz o movimento parar ali um instante, e `pausa: 1100`
  (200 a 3000) diz quanto a figura espera antes de recomeçar.
  Use só quando o achado **é** o movimento. Embaixo há sempre "Parar o movimento",
  e quem pediu menos movimento no celular vê a figura parada, com "Ver o movimento".
- `figuraDepois` no `toque`: a figura troca quando o aluno acerta o lugar.
- `tracados: [{ curva: febre-remitente }]`: um ou mais desenhos de linha.

Na figura da pergunta não pode haver nada que entregue a resposta. Os ajustes
(cortar, espelhar, repintar de verde o linfonodo vermelho) ficam em `AJUSTES`,
em `livro/figuras-de-aula.py`. Para refazer só algumas figuras:
`python3 livro/figuras-de-aula.py nome-da-figura`. Os quadros do movimento saem de
`livro/movimento.py`.

Texto com vírgula dentro de `{ }` precisa de aspas. Sem elas o fim da frase
sumiria da tela; agora o `build:content` recusa o arquivo e aponta o trecho.

## Regras de escrita

1. O aluno tenta antes de ver. A primeira resposta vem nos dois primeiros passos.
2. O mecanismo vem antes do padrão.
3. Uma ideia por tela, frases com menos de 20 palavras, "você".
4. Nunca só "errado" ou "parabéns": o retorno diz por que a opção é tentadora e
   o que a separa da certa.
5. O caso termina em significado e conduta, não só no nome do achado.
6. Os nomes das marcas ficam embaixo da figura, nunca sobre o desenho.
7. Aba ativa, gaveta aberta e item marcado vão em `aria-selected`,
   `aria-expanded` e `aria-checked`: na web, `accessibilityState` não chega ao
   leitor de tela.
8. A aula nasce com `revisao: pendente` e mostra "Em revisão pelo autor". Depois
   da leitura do autor, troque por `revisao: ok`.

## Como testar com alunos

Cinco alunos bastam para achar os maiores problemas. Cerca de 20 minutos cada.

1. Peça duas perguntas de aquecimento, sem consulta, e anote as respostas:
   "Onde fica o ictus normal?" e "O que quer dizer um ictus baixo, para fora e
   largo?".
2. O aluno faz a aula de **Inspeção e palpação do precórdio** no próprio
   celular, pensando em voz alta. Não ajude. Anote onde ele hesita.
3. Depois, uma tarefa de consulta, com relógio: "Você está no leito e precisa
   saber quando a pressão venosa jugular é alta. Ache no guia."
4. Repita as duas perguntas do começo. Três dias depois, repita por mensagem.
5. No aparelho do aluno: Perfil, "Exportar dados de uso". Ele manda o arquivo.

Para ler os arquivos: `npm run relatorio:beta -- aluno1.json aluno2.json`. O
relatório mostra, passo a passo, quantos acertaram de primeira e onde pararam.

| Sinal | O que fazer |
|---|---|
| menos da metade acerta um passo de primeira | reescrever o passo anterior: falta ensinar algo |
| todos acertam de primeira | a pergunta está fácil demais: trocar as opções erradas |
| dois ou mais param no mesmo passo | dividir o passo ou cortar texto |
| achar uma resposta na ficha leva mais de 30 segundos | rever o nome da gaveta |
