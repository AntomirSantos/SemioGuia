# O livro: Guia de Semiologia

Livro didático em PDF, material da Diagno, no jeito de escrever do Mini Guia de
ECG. Cada capítulo foi reescrito para o papel. Os fatos vêm só do conteúdo
revisado em `content/`. Por decisão do autor, o livro **não cita o SemioGuia nem
o aplicativo** e não tem agenda de revisão nem carimbo de "a conferir": o que
ainda pede olho médico sai em uma lista separada.

## Como gerar

```bash
npm run build:content
pip install typst pyyaml pypdf numpy pillow pikepdf
python3 livro/figuras/desenhar.py    # redesenha os gráficos e esquemas (SVG)
python3 livro/montar.py              # Diagno-Guia-de-Semiologia.pdf na raiz
python3 livro/montar.py --lista      # a lista de conferência, só para o autor
python3 livro/montar.py --so 17 18   # rascunho de alguns capítulos
python3 livro/montar.py --etapa 1    # um volume só com as partes daquela etapa
python3 livro/conferir.py            # sinais, números, casos, blocos, travessão, RV
python3 livro/album.py               # álbum numerado das figuras, para o autor comentar
python3 livro/album214.py            # álbum das 214 imagens do roteiro: as prontas e o que falta
```

`--png` também solta as páginas em imagem, em `livro/gerado/`.
As pinturas entram no PDF com cerca de 250 pontos por polegada, para o arquivo abrir
bem no celular (`NITIDEZ=0` leva as originais, e o PDF quase dobra).

Ficam fora do Git, porque não são do repositório público:

- `livro/fontes/`: Nunito e Source Serif 4 (pacotes `@expo-google-fonts/nunito`
  e `@expo-google-fonts/source-serif-4`, licença OFL), arquivos `.ttf`.
- `livro/dino/`: poses oficiais do Dino (`dino-apontando.png`, `dino-lupa.png`,
  `dino-jaleco.png`, `dino-pensando.png`), recortadas dos stories da Diagno.
- `livro/gerado/` e `Diagno-*.pdf`: saídas.

Os ícones de `livro/icones/` são do Lucide (licença ISC).

## Ordem

Quatro etapas: Compreender (partes 1 e 2), Interpretar (3 a 6), Reconhecer
alterações (7 a 12) e Aplicar clinicamente (13). Os capítulos 1 a 55 seguem a
ordem dos tópicos de `content/`. O 56 é o exame completo, e o 57 vai da queixa ao
exame, com 30 fichas. `capitulos/NN-slug.typ` e `treino/NN-slug.yaml` usam o
mesmo número e o mesmo slug. `casos.typ` traz os 67 casos de `content/casos/`,
divididos em "pense antes" e "o raciocínio".

`abertura.typ` tem o sumário e o "Antes de começar". `livro.typ` junta tudo, com
gabarito comentado, índice de sinais, índice remissivo e referências.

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
`#alem`. Todo sinal de `content/` vira um `#sinal` com o nome idêntico. Número ou
critério que não esteja lá entra em `#conferir[...]`: no livro sai só o texto, e
na lista do autor sai o trecho com a página. O que foi escrito para o livro sem
marca no texto vai em `a-conferir.yaml` e sai na mesma lista.

A RV é lida sempre pela mesma escala: acima de 10 aumenta muito, 5 a 10 bastante,
2 a 5 um pouco, 1 a 2 quase não muda (e o espelho abaixo de 1: 0,1, 0,2 e 0,5).
No treino, cada alternativa errada ganha o motivo do erro. Se as últimas perguntas
caírem sozinhas em outra página, use `#treino("...", justo: true)`.

## Gráficos e esquemas

O livro tem 221 figuras, mais a capa e as 13 aberturas de parte. Os gráficos e
esquemas são desenhados em código, em SVG, com as cores da marca. Cada um é uma função com `@fig(nome, largura, altura)` em `figuras/`:

- `tracos.py`: cores, texto, linhas, setas e formas básicas.
- `corpo.py`: tronco, costas, cabeça, perfil, órgãos, membros, mãos e pés. Cada
  peça é desenhada em volta de (0, 0) e posta no lugar com `poe`.
- `graficos.py` e `esquemas.py`: curvas, linhas do tempo, réguas e esquemas.
- `mapas.py`, `rostos.py`, `membros.py` e `posturas.py`: os mapas do corpo.
- `desenhar.py`: junta os módulos e grava os `.svg`. Módulo novo entra ali.

O lado direito do paciente fica à esquerda da página, como no exame.
O desenho repete a legenda e o texto do capítulo: mudou um, confira os outros.

## Pranchas pintadas

As figuras de anatomia e de exame são pranchas em aquarela feitas em `atlas/`. O
desenho parte de modelos 3D abertos, em medida real, e recebe acabamento de atlas:
aquarela, lápis de cor, nanquim marrom e sombra. O rótulo é texto do SVG, por
cima da pintura.

- `raios.py`, `cena.py` e `tronco.py`: leem os modelos e montam as camadas.
- `pintura.py`, `luz.py` e `rende.py`: tinta, traço e luz de estúdio (Blender).
- `pessoa.py`, `gente.py`, `maos.py`, `vestir.py` e `elenco.py`: pose, roupa, mãos e móveis.
- `pe.py`, `coluna.py`, `arterias.py` e `pescoco.py`: levam ossos, vasos e músculos
  para dentro da pessoa em pose, vistos pela pele.
- `fios.py`, `cabelos.py`, `cabelo_mulher.py` e `cabelo_pinta.py`: cabelo em fios.
- `f_*.py`, `g_*.py` e `i_*.py`: uma cena cada. `rotulos*.py` e `placa.py`: os rótulos.
- `poses.py`, `objetos.py`, `ganglios.py`, `boca3d.py`, `dedo.py` e `ponta.py`: poses de exame, material, linfonodos,
  boca aberta e pontas de dedo. `fatia.py`: cortes pintados, em mm. `cria.py` e `cria_rig.py`: corpos de criança.
- `articula.py` e `encosta.py`: conferem se cotovelo, antebraço e punho estão numa posição possível e se a mão
  encosta sem afundar. `tapa.py`: confere se algum nome ficou em cima de uma legenda.

Os modelos não entram no repositório: BodyParts3D, © The Database Center for Life
Science, licença CC Atribuição 4.0 (exige crédito no livro), e Human Base Meshes,
Blender Studio, CC0. Os corpos de bebê e de criança partem da malha do MakeHuman, CC0.
Os rostos dos personagens também ficam de fora, com o autor:
saíram de fotos particulares. Sem eles, `atlas/` serve de registro do método.
`desenhar.py` não apaga prancha pintada.

## No aplicativo

O app usa as mesmas figuras. Mudou uma, rode `python3 livro/para-o-app.py`: ele grava os WebP em
`assets/ilustracoes/`, com a marca d'água SemioGuia por baixo dos nomes, e o mapa em `src/content/ilustracoes.ts`. No tópico, a figura entra com
`::: ilustracao`, `imagem:` (o nome) e `legenda:`.

## Imagens

As 214 imagens do roteiro já estão no livro: 170 novas (`capa`, `abertura-NN` e
`fig-CC-N`) e 44 que as figuras antigas já cobriam (`imagens/feitas.json`). Cada uma
entra com `#figura("fig-CC-N", largura: 100%)[legenda]`, logo depois do trecho que
explica. A legenda diz para onde olhar, em duas ou três frases, e não repete o rótulo.

O mesmo roteiro serve para gerar as imagens em outra ferramenta, no estilo de atlas
do Mini Guia de ECG. Ele sai das fichas em `imagens/fichas/*.yaml`:

```bash
python3 livro/imagens/roteiro.py     # Diagno-prompts-imagens.md e dados da página
```

Saem também `Diagno-imagens-parte-1.md` e `-parte-2.md`, com 107 imagens cada: o
estilo aparece uma vez, com as regras para o ChatGPT, e o arquivo inteiro cabe em
uma conversa. O roteiro completo repete o estilo em cada prompt, para copiar um
por um.

Cada ficha tem número, título, lote (1 essencial, 2 reforço, 3 abertura),
formato, cena e perguntas de conferência. O gerador junta o bloco de estilo, a
cena e o formato, e para se achar travessão, número repetido, pedido de texto na
imagem ou capítulo sem figura. `imagens/pagina.html` é a página de trabalho com
os prompts para copiar e o lugar para devolver as imagens. Rótulos, setas,
gráficos e o Dino entram no livro, nunca na imagem gerada.

## Edição nas cores do Consolida Estudos

`python3 livro/consolida.py` (depois de `montar.py`) gera `consolida-guia-de-semiologia-AAAA-MM-DD.pdf`. A página, as
fontes, o espaçamento e o texto são os da edição Diagno: o script só troca as cores e a capa e tira o Dino, então toda correção feita
no livro vale para as duas. Ficam fora do Git, em `livro/marca/`: `logo-escuro.png` (o `public/logo.png` do repositório
do Consolida, sem a margem transparente) e `fontes/Anton-Regular.ttf` (Google Fonts, licença OFL).
