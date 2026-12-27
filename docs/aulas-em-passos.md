# Aulas em passos e ficha de consulta (piloto)

Piloto de dezembro de 2026, com os 4 tópicos do exame do coração. O mesmo
tópico abre em dois modos:

- **Aprender:** uma aula em passos, aberta por um paciente, com uma ideia por
  tela. O aluno responde, toca na figura, ouve e palpa antes de ver a resposta.
- **Consultar:** o essencial em três linhas e uma figura, e o resto em gavetas
  com nome. "Completo" abre o texto revisado do guia inteiro dentro delas.

Os outros 51 tópicos seguem na leitura por seções. Um tópico passa para o novo
formato assim que existe um arquivo dele em `content/aulas/`.

## Onde fica cada coisa

| Caminho | O que é |
|---|---|
| `content/aulas/*.md` | as aulas e as fichas, no formato de blocos dos tópicos |
| `src/content/aulaSchema.ts` | o formato: tipos de passo, marcas da figura, gavetas |
| `assets/aulas/*.webp` | figuras sem nomes escritos, com a marca SemioGuia |
| `livro/figuras-de-aula.py` | gera as figuras das aulas a partir das pranchas do livro |
| `src/aulas/` | as telas: capa, passos, ficha |

`npm run build:content` recusa a aula se faltar uma figura, se uma pergunta não
tiver exatamente uma resposta certa ou se **algum bloco do tópico ficar fora das
gavetas**. Assim, nenhum texto revisado some da ficha.

## Tipos de passo

| Tipo | Para quê |
|---|---|
| `pergunta` | três opções; cada opção errada explica o próprio equívoco |
| `toque` | tocar no lugar certo da figura ou do desenho do ciclo cardíaco |
| `procura` | arrastar o dedo até sentir a batida mais forte |
| `simula` | um achado que só aparece com o tempo (a coluna da jugular) |
| `compara` | alternar entre estados na mesma figura |
| `mostra` | uma figura e duas frases |
| `fim` | o desfecho do caso e três frases para levar |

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
