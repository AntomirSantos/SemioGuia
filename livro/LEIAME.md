# O livro: Guia de Semiologia

Livro didático em PDF escrito a partir do conteúdo revisado do SemioGuia, no
jeito de escrever do Mini Guia de ECG da Diagno. Não é impressão do app: cada
capítulo é reescrito. O conteúdo de `content/` é a única fonte de fatos.

## Como gerar

```bash
npm run build:content
pip install typst pyyaml segno
python3 livro/montar.py              # SemioGuia-livro.pdf na raiz
python3 livro/montar.py --so 17 18   # rascunho de alguns capítulos
python3 livro/montar.py --etapa 1    # um volume só com as partes daquela etapa
python3 livro/conferir.py            # sinais, números, blocos, travessão, RV
```

Ficam fora do Git, porque não são do repositório público:

- `livro/fontes/`: Nunito e Source Serif 4 (pacotes `@expo-google-fonts/nunito`
  e `@expo-google-fonts/source-serif-4`, licença OFL), arquivos `.ttf`.
- `livro/dino/`: poses oficiais do Dino (`dino-apontando.png`, `dino-lupa.png`,
  `dino-jaleco.png`, `dino-pensando.png`), recortadas dos stories da Diagno.
- `livro/gerado/` e `SemioGuia-livro.pdf`: saídas.

Os ícones de `livro/icones/` são do Lucide (licença ISC).

## Ordem

Quatro etapas: Compreender (partes 1 e 2), Interpretar (3 a 6), Reconhecer
alterações (7 a 12) e Aplicar clinicamente (13). Os 55 capítulos seguem a ordem
dos tópicos no app; `capitulos/NN-slug.typ` e `treino/NN-slug.yaml` usam o mesmo
número e o mesmo slug.

## Receita do capítulo

1. `#capitulo(título, id, pergunta)`: a pergunta prática em uma linha.
2. `#dino(pose, título, corpo)`: título de 2 a 4 palavras, 1 ou 2 frases. Tema
   grave usa a pose `pensando` e fala séria.
3. Mecanismo antes do critério, com uma analogia concreta que volta no texto.
4. `#figura`, `#procurar`, `#tabela`, `#fazer`, `#sinal`, `#pegadinha`, `#alem`.
5. `#passos`, `#dica`, `#must`, `#gravar(frase, limite)`, `#caso`, `#treino`.

Regras: você, voz ativa, frases com menos de 20 palavras, parágrafos de até 3 ou
4 frases, sigla explicada na primeira vez, número com unidade, sem travessão,
sem obra citada no corpo, segurança no texto principal (`#alarme`), avançado em
`#alem`. Todo sinal do app vira um `#sinal` com o nome idêntico. Número ou
critério que não esteja no app entra em `#conferir[...]` e sai na lista final.
O que foi escrito para o livro sem marca no texto vai em `a-conferir.yaml` e sai
na mesma lista. `abertura.typ` tem o sumário e o "Antes de começar"; `livro.typ`
junta tudo, com gabarito, índices, pendências e referências.

A RV é lida sempre pela mesma escala: acima de 10 aumenta muito, 5 a 10 bastante,
2 a 5 um pouco, 1 a 2 quase não muda (e o espelho abaixo de 1: 0,1, 0,2 e 0,5).
No treino, cada alternativa errada ganha o motivo do erro.

## Imagens

As ilustrações anatômicas são geradas pelo autor no ChatGPT, no estilo de atlas
do Mini Guia de ECG. O roteiro sai das fichas em `imagens/fichas/*.yaml`:

```bash
python3 livro/imagens/roteiro.py     # SemioGuia-prompts-imagens.md e dados da página
```

Saem também `SemioGuia-imagens-parte-1.md` e `-parte-2.md`, com 107 imagens cada:
o estilo aparece uma vez, com as regras para o ChatGPT, e o arquivo inteiro cabe
em uma conversa. O roteiro completo repete o estilo em cada prompt, para copiar
um por um.

Cada ficha tem número, título, lote (1 essencial, 2 reforço, 3 abertura),
formato, cena e perguntas de conferência. O gerador junta o bloco de estilo, a
cena e o formato, e para se achar travessão, número repetido, pedido de texto na
imagem ou capítulo sem figura. `imagens/pagina.html` é a página de trabalho com
os prompts para copiar e o lugar para devolver as imagens. Rótulos, setas,
gráficos e o Dino entram no livro, nunca na imagem gerada.
