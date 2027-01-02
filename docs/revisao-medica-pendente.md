# Pendências para a revisão médica do autor

Atualizado em 22/08/2026, ao fim da Fase 5. Todo o conteúdo do app segue
`revisao: pendente` até o autor aprovar; esta lista concentra os pontos que
as revisões editoriais sinalizaram como decisão médica ou curricular do
autor: nenhum é defeito técnico.

## Casos clínicos (Fase 3)

1. **Crise hipertensiva está fora do currículo atual**: nenhum tópico
   aprovado cobre emergência/urgência hipertensiva, LOA, alvos de redução ou
   a proscrição da nifedipina; o caso se ancora direto na DBHA 2025
   (§11, Figura 11.1). Decidir: acrescentar uma seção de crise hipertensiva
   ao tópico de PA, ou aceitar o caso adiantado em relação ao conteúdo.
2. **Valores pediátricos sem âncora**: o caso da febre usa FC 168 a 174 bpm e
   FR 44 a 48 irpm numa criança de 3 anos; os tópicos aprovados só trazem
   faixas de adulto. PA pediátrica foi deliberadamente omitida. Se casos
   pediátricos continuarem, vale acrescentar faixas etárias ao conteúdo.
3. **Sem âncora nos tópicos, usados com parcimônia:** enchimento capilar
   (sem corte numérico), SpO2 (progressão 93→90→88 coerente, nenhum corte
   ensinado), petéquias/digitopressão (ancorado em Porto, cap. 12: 
   Sistema tegumentar), descrição eletrocardiográfica da FA (moldura, nunca
   decisão).
4. **Fármacos e doses omitidos de propósito** ("anti-hipertensivo parenteral
   titulável"); o diagnóstico etiológico da criança nunca é nomeado.
   Reverter é decisão editorial do autor.
5. **Ajustes menores sugeridos pela revisão médica** (não aplicados para não
   reeditar texto médico sem novo ciclo de revisão): FC ausente na cena do
   edema agudo (~110 a 120 seria mais típico); menção a UTI/VNI no desfecho
   ótimo da crise; título da citação do cap. 12 do Porto; condição de
   segurança no texto da opção de ortostase ("com apoio, pronto para
   sentá-la"); o `ensino` do desfecho de dano da crise ficou longo
   (98 palavras: considerar mover os alvos não-EAP para o tópico de PA
   quando o item 1 se resolver).

## Tópicos de sinais vitais (Fases 1C/2)

6. **Faixa 37,6 a 37,8 °C ambígua**: a tabela de intensidade mantém
   "febrícula até 37,5 °C" convivendo com o corte de febre do adulto em
   >37,8 °C, e 37,5 °C aparece em três categorias (febrícula, febre na
   criança SBP ≥37,5, estado febril 37,3 a 37,5). Harmonizar na revisão.
7. **Fluxograma de febre é síntese didática própria**: conferir se o autor
   endossa cada etapa.
8. **SBP 2025 (DC nº 206)**: valores vieram de fontes secundárias
   concordantes; subir o PDF primário ao repositório de referências para
   verificação final.

## Observações de produto (não médicas)

9. Revisão espaçada: refazer o mesmo quiz no mesmo dia acelera os intervalos
   (3 acertos seguidos ≈ 15 dias): comportamento autorizado pela spec, mas
   candidato a ajuste (ignorar re-graduação no mesmo dia) numa fase futura.
10. Contadores do Perfil não mostram o backlog de itens novos represados pelo
    limite de 20/dia (aparecem nos dias seguintes).

## Pendências técnicas da Fase 4A (contas e sync, não médicas)

11. **`avaliar()` do SM-2 sem teto** (`src/revisao/sm2.ts`): a facilidade e o
    intervalo crescem sem clamp; a partir de ~14 repetições corretas seguidas
    a data de revisão estoura o ano de 4 dígitos. As regras do Firestore já
    acomodam qualquer saída com ano de 4 dígitos (faixas provadas na
    auditoria), então nada quebra hoje, mas vale limitar o intervalo (por
    exemplo, teto de 10 anos) numa fase futura.
12. **Persistência de sessão nativa ausente**: no React Native o `getAuth`
    do Firebase guarda a sessão só em memória: o gatilho de sync "ao abrir
    o app" funciona apenas na web hoje. Antes de qualquer distribuição
    nativa (lojas), é obrigatório trocar para `initializeAuth` com
    persistência em AsyncStorage. Não afeta o site publicado.
13. **Passos do autor para ativar a sincronização**: criar o projeto no
    console do Firebase e preencher `src/conta/config.ts`: roteiro completo
    em `docs/firebase-setup.md` (inclui o deploy das regras auditadas, que é
    passo de máquina do autor, nunca de CI).

## Capítulos da Fase 5: Exame do coração e Exame do tórax

Os 8 tópicos novos estão `revisao: pendente` e precisam da leitura completa
do autor (texto, aprofundamentos, 48 perguntas de quiz, 8 checklists/estações,
8 ilustrações). Cada capítulo passou por revisão médica editorial
independente em duas rodadas; zero erros factuais restantes segundo os
revisores. Os itens abaixo são **decisões editoriais/curriculares** que as
revisões deferiram ao autor: nenhum é defeito.

### Decisões de padronização do app

14. **Escala de intensidade de sopros**: Levine 1 a 6 (McGee/Semiologia
    Clínica) e cruzes + a ++++ (Porto) convivem no app, sempre rotuladas no
    ponto de uso e com aviso de não-intercambialidade. Decidir se o app
    padroniza numa delas.
15. **Política para divergências entre as próprias referências**: hoje o
    texto silencia a divergência e segue a fonte citada. Exemplos mapeados:
    palpabilidade do ictus (Porto ~70% × McGee 25 a 40% supino), ictus do
    longilíneo (5º × 6º EIC entre as duas obras de Porto), frêmito na
    congestão passiva (normal × normal-ou-aumentado). Alternativa: nota
    curta atribuída nos pontos de conflito.
16. **Páginas de Porto nos tópicos de sinais vitais** (ex. "p. 565-570"): 
    não são verificáveis nas extrações digitais; os capítulos citados estão
    corretos. Conferir no impresso ou rebaixar para capítulo/seção, como
    fazem os capítulos novos.

### Capítulo cardiovascular

17. **Taxonomia da impulsão apical**: a spec pedia "hipercinético ×
    hipocinético"; o tópico adotou a taxonomia com evidência de McGee
    (normal / hipercinético / sustentado / retrátil). Confirmar a troca.
18. **Oclusão arterial transitória** (McGee, Tabela 43.3): manobra sem
    fármaco com a maior razão de verossimilhança da caixa (LR 48,7 para
    IM/CIV, contra 5,8 do handgrip). Candidata a entrar na tabela de
    manobras dos sopros, recuperando o poder diagnóstico perdido com a
    omissão do nitrito de amila.
19. **Checklist de "Descrição completa de um sopro"**: é lista de itens de
    registro, não de gestos observáveis como as demais; conferir se a
    estação OSCE derivada fica avaliável no formato atual.

### Capítulo respiratório

20. **Limiar de cianose**: o app ensina 2,38 g/dL de desoxi-hemoglobina
    (McGee, medido); o clássico 5 g/dL (que aparece em Porto, onde o "5%"
    do cap. 36 é typo comprovado) foi omitido. Considerar restaurá-lo como
    nota rotulada ("o ensino clássico cita 5 g/dL; medidas diretas…"), já
    que é o número que o aluno encontrará em provas.
21. **Ângulo de Charpy**: descrito qualitativamente; Porto traz os números
    (≈90° mediolíneo, <90° longilíneo, >90° brevilíneo) sem ambiguidade em
    duas obras. Considerar restaurar os cortes numéricos.
22. **Menores**: desvio de traqueia listado na atelectasia obstrutiva
    (Semiologia Clínica o põe na fibroatelectasia; Porto apoia o uso geral);
    glosa "MV diminuído bilateral → DPOC / unilateral → derrame" (LRs
    exatos, mas McGee estratifica por contexto clínico, não lateralidade);
    percussão comparativa atribuída a Auenbrugger (ele descreveu a
    percussão direta em 1761; a dígito-digital comparativa é posterior).

## Aulas em passos do exame do coração (piloto, dezembro de 2026)

As quatro aulas de `content/aulas/` resumem o texto já aprovado, mas foram
escritas agora e aparecem no app como "Em revisão pelo autor". Depois de ler,
troque `revisao: pendente` por `revisao: ok` no começo de cada arquivo. Pontos
que pedem o seu olhar:

23. **Condutas dos casos, escritas para a aula:** B3 aos 62 anos com falta de ar
    ("discuta o caso no mesmo dia"); jugular alta com edema ("leve à equipe
    hoje"); ictus desviado com sopro ("justificam o ecocardiograma"); menino de
    7 anos com sopro 2/6 que some ao sentar (explicar sem alarme, sem suspender
    o esporte).
24. **Números que a aula simplifica:** jugular normal de 1 a 2 cm e alta acima de
    3 cm (a faixa de 2 a 3 cm não é comentada); teste abdominojugular positivo
    com mais de 4 cm sustentados por 10 segundos; B3 "deixa de ser esperada"
    depois dos 40 anos; frêmito a partir do grau 4.
25. **Longilíneo:** a aula ensina 5º espaço, 1 a 2 cm para dentro da linha. A
    ficha registra que há referência que o situa no 6º espaço.
26. **Simulações são ilustrativas:** a altura e a velocidade da coluna jugular e a
    força da batida no dedo foram desenhadas para mostrar o sentido do achado,
    não para medir.
27. **Comunicação com a família** no caso do sopro inocente: conferir o tom.

## Aulas em passos do exame do tórax (dezembro de 2026)

Mesma regra: resumem o texto já aprovado, foram escritas agora e aparecem como
"Em revisão pelo autor". Depois de ler, troque `revisao: pendente` por
`revisao: ok` em `content/aulas/{inspecao,palpacao,percussao}-do-torax.md` e
`content/aulas/ausculta-pulmonar.md`. Pontos que pedem o seu olhar:

28. **Condutas dos casos:** falta de ar com sonolência depois de esforço
    ("chame ajuda agora e prepare suporte para respirar"); pneumotórax (pulso,
    pressão e jugulares antes de tudo, oxigênio, radiografia com alguém ao lado,
    descompressão sem esperar a radiografia se for hipertensivo); derrame no
    décimo dia de antibiótico (imagem hoje, puncionar e analisar, drenar se for
    pus); tórax silencioso na asma (oxigênio, broncodilatador contínuo, corticoide
    e material de via aérea ao lado do leito); estridor (não sair do lado e
    chamar ajuda); sibilo em um lugar só em fumante (pedir imagem do tórax).
29. **Casos curtos inventados para as perguntas:** mulher com anemia grave,
    saturação de 85% e língua rosada; homem com fígado muito aumentado e base
    direita que se move pouco; fumante de 61 anos com sibilo localizado; base
    direita surda, sem frêmito nem murmúrio, com costelas encolhidas e traqueia
    desviada para a direita (atelectasia).
30. **Desenhos do som e barras são ilustrativos:** a altura da nota da percussão,
    o morro da inspiração e da expiração e a barra do frêmito mostram o sentido
    do achado, não uma medida.
31. **Notas da percussão sintetizadas:** cinco sons feitos por computador, com a
    ordem conferida por medida (o timpânico é o mais longo, o maciço o mais
    curto). Vale ouvir no celular e dizer se parecem com o que você percute.

## Aulas do exame físico geral (7)

Mesma regra das anteriores. Depois de ler, troque `revisao: pendente` por
`revisao: ok` em `content/aulas/`, nos arquivos `pressao-arterial.md`,
`frequencia-cardiaca-e-pulso.md`, `temperatura-e-frequencia-respiratoria.md`,
`ectoscopia.md`, `antropometria-e-hidratacao.md`, `pele-mucosas-e-faneros.md` e
`linfonodos.md`. Pontos que pedem o seu olhar:

32. **Condutas dos casos:** idosa que cai ao levantar (revisar os remédios e
    procurar a causa, em vez de suspender tudo); pulso irregular (dois números,
    eletrocardiograma e ver se está estável); queda de 22 mmHg na inspiração com
    jugular cheia (tratar como tamponamento, ultrassom agora); infecção grave sem
    febre (oxigênio, volume, culturas e antibiótico cedo); respiração de Kussmaul
    com glicose de 480 (gasometria, cetonas e volume); idoso com vômitos (repor,
    achar a causa e pesar de novo amanhã); febre com mancha que não some sob o
    vidro (chamar ajuda, acesso e antibiótico agora); olhos amarelos, calafrios e
    dor à direita (culturas, antibiótico, ultrassom e cirurgia hoje); linfonodo de
    3 cm, duro e preso acima da clavícula (procurar a origem e biópsia).
33. **Finais inventados:** diurético com dose dobrada; fibrilação atrial no
    eletrocardiograma; infecção urinária que chegou ao sangue; a moça que só
    olhava o celular; gastroenterite que passou pela casa inteira; doença
    meningocócica no começo; doença que tinha começado no ovário.
34. **Sons da pressão sintetizados:** a batida e a batida abafada foram feitas por
    computador. Na aula o ar desce a 4 mmHg por segundo, e o texto ensina 2 a 3.
35. **Curvas desenhadas:** pulsos, ritmos da respiração e curvas da febre mostram
    a forma do achado. A fibrilação foi montada para dar 96 no peito e 78 no
    punho; a respiração rápida, para dar 28 por minuto.
36. **Frases de apoio que valem conferir:** a pausa de 1 minuto entre as duas
    insuflações "evita medir com o braço cheio de sangue parado"; "cada quilo que
    sumiu é mais ou menos um litro"; perguntar por corticoide "em comprimido,
    injeção, pomada e bombinha".

## Aulas da anamnese (4)

Mesma regra das anteriores. Depois de ler, troque `revisao: pendente` por
`revisao: ok` em `content/aulas/`, nos arquivos `entrevista-clinica.md`,
`queixa-e-hda.md`, `interrogatorio.md` e `antecedentes-e-habitos.md`. Pontos que
pedem o seu olhar:

37. **Entrevista clínica:** nódulo duro na mama (exame no mesmo dia, mamografia e
    ultrassom com prioridade); dor no peito com suor frio (perguntas curtas e
    diretas enquanto já trata, e a história completa depois); tempo da conversa,
    cerca de 10 minutos na doença aguda e de 30 a 60 na doença longa.
38. **Queixa e história da doença:** sinais de alarme da dor de estômago (perda de
    peso, sangramento, anemia, dificuldade para engolir, vômitos que não param) e
    endoscopia com prioridade; dor súbita em quem tem úlcera (cirurgia agora);
    "dói, come, passa" como ritmo da úlcera do duodeno.
39. **Revisão do corpo inteiro:** glicose de 200 mg/dL ou mais, a qualquer hora e
    com sintomas, fecha o diabetes; urina em grande volume não é próstata; rigidez
    de mais de uma hora de manhã é junta inflamada; fezes pretas como piche
    (pronto-socorro no dia, hemograma, endoscopia, suspender o anti-inflamatório,
    perguntar por anticoagulante e bebida); o ferro escurece as fezes, e a pesquisa
    de sangue oculto não ajuda ali.
40. **Hábitos e família:** 20 anos-maço como limite para pensar em DPOC; 6 cigarros
    de palha valem um maço; 5 doses em uma ocasião para homem e 4 para mulher; CAGE
    com 2 respostas "sim" acha cerca de 3 em cada 4 pessoas com dependência;
    colírio que fecha os brônquios; alergia "inconclusiva" na ficha; infarto
    precoce antes dos 55 no pai ou irmão e dos 65 na mãe ou irmã; silicose décadas
    depois da pedreira; espirometria e imagem para o caso do Seu Geraldo.
41. **Finais inventados:** o nódulo da Dona Cecília; o tumor pequeno do Seu Osmar;
    a glicose de 312 do Seu Renato; a espirometria e a tomografia do Seu Geraldo.
42. **Falas dos pacientes:** foram escritas para soar como consulta de verdade.
    Veja se alguma parece forçada ou desrespeitosa.

## Aulas do abdome (4)

Mesma regra das anteriores. Depois de ler, troque `revisao: pendente` por
`revisao: ok` em `content/aulas/`, nos arquivos `inspecao-do-abdome.md`,
`percussao-do-abdome.md`, `palpacao-do-abdome.md` e `abdome-agudo.md`. Pontos que
pedem o seu olhar:

43. **Sons da barriga:** os ruídos normais e os metálicos são feitos por
    computador. As gravações que existem na internet não permitem este uso. Ouça
    os dois e diga se lembram o que se escuta no leito.
44. **Inspeção e ausculta:** até 4 minutos de silêncio em pessoa saudável, e mais
    de 30 ruídos por minuto pouco depois; 24 a 72 horas de silêncio esperadas
    depois de cirurgia no abdome; obstrução com jejum, soro, imagem e cirurgião no
    mesmo turno, e sonda se ela vomita; sopro curto em gente jovem sem queixas não
    se investiga; mancha no flanco ou no umbigo em menos de 3 em cada 100
    pancreatites.
45. **Percussão:** a primeira ascite sempre se analisa (ultrassom, sangue e
    punção); punção no mesmo dia se há febre, dor ou confusão; piparote só com muito
    líquido, em geral mais de 3 litros; limite de cima do fígado no 7º espaço como
    fígado encolhido, ou caído em gente muito magra.
46. **Palpação:** pesquisa de malária no mesmo dia, repetida se vier negativa e a
    suspeita continuar; confusão, pele amarela e pouca urina como sinais de
    gravidade; aneurisma que dói (parar de apertar e chamar a cirurgia vascular
    agora); vesícula palpável sem dor aponta bile entupida, e não só tumor.
47. **Abdome agudo:** teste de gravidez para quem pode engravidar, sempre;
    analgésico antes de o cirurgião chegar; perfuração com jejum, acesso na veia,
    analgésico, antibiótico, cirurgião e eletrocardiograma; na dúvida, repetir o
    exame em algumas horas; intestino sem sangue com angiotomografia sem esperar o
    exame de sangue, mais analgésico, anticoagulante e cirurgia avisada.
48. **Soltar a mão de uma vez (Blumberg):** a aula põe a tosse e a batida leve
    antes, e diz que o sinal pode ser dispensado se elas já responderam. Veja se é
    assim que você quer ensinar.
49. **Finais inventados:** a brida da mulher da "virose"; os nove quilos de água; a
    malária de Davi; o apêndice de Bia; a artéria de Seu Anselmo aberta a tempo.

## Aulas de cabeça e pescoço (4)

Mesma regra das anteriores. Depois de ler, troque `revisao: pendente` por
`revisao: ok` em `content/aulas/`, nos arquivos `cranio-e-face.md`, `olhos.md`,
`boca-nariz-e-ouvidos.md` e `tireoide-e-pescoco.md`. Pontos que pedem o seu olhar:

50. **Artéria temporal (crânio e face):** corticoide em dose alta no mesmo dia da
    suspeita, sem esperar a biópsia, que entra nas duas semanas seguintes; cansaço
    na mandíbula ao mastigar e perda breve da visão como sinais de alarme.
51. **Pálpebra caída com pupila pequena (olhos):** imagem do tórax quando há dor no
    ombro, por causa do tumor no alto do pulmão; imagem dos vasos na hora quando
    surge com dor no pescoço ou na cabeça; colírio que dilata imita a lesão do
    terceiro nervo.
52. **Sinal de Romaña (olhos):** pálpebra que não dói, caroço na frente da orelha,
    procurar o parasita no sangue e perguntar do barbeiro. O guia diz que o sinal
    "dura poucos dias". As fontes consultadas não dão o número de dias: veja se
    mantém a frase. A aula não fala em duração.
53. **Placa na garganta (boca):** na suspeita de difteria, soro no hospital sem
    esperar o exame, isolamento e aviso à vigilância no mesmo dia.
54. **Boca e nariz:** o câncer de boca pode não doer no começo; objeto no nariz
    melhora com antibiótico e o cheiro volta; alergia dá secreção clara dos dois
    lados.
55. **Nódulo da tireoide:** TSH e ultrassom antes, e eles dizem se o nódulo precisa
    de punção. O guia fala só da punção: veja se quer acrescentar lá também.
56. **Rouquidão que não passa:** além de apalpar a tireoide, alguém precisa olhar as
    cordas vocais. A diretriz americana marca 4 semanas, ou antes se há suspeita de
    causa grave.
57. **Sons do diapasão:** são sintetizados, um forte e um fraco. Ouça os dois e diga
    se a diferença ensina o que deveria.
58. **Finais inventados:** a artéria de Seu Otávio confirmada na biópsia; o tumor no
    alto do pulmão de Seu Valter; a rolha de cera de Seu Nelson; o nódulo benigno de
    Marta.

## Aulas de veias e artérias (4)

Mesma regra das anteriores. Depois de ler, troque `revisao: pendente` por
`revisao: ok` em `content/aulas/`, nos arquivos `pulsos-arteriais-perifericos.md`,
`insuficiencia-arterial-cronica.md`, `isquemia-aguda-e-aneurismas.md` e
`doenca-venosa-cronica-e-trombose.md`. Pontos que pedem o seu olhar:

59. **Pulso da virilha atrasado (pulsos):** as duas curvas são esquemas feitos à mão.
    A aula pensa em coarctação da aorta no jovem com pressão alta e manda medir a
    pressão nas pernas. Com dor ao andar e pulso cheio em repouso, ela pede que a
    pessoa ande e sente o pulso de novo.
60. **Dor que para a caminhada (insuficiência arterial):** parar de fumar, caminhada
    orientada, estatina e um antiagregante. Dor de repouso, ferida ou gangrena vão à
    cirurgia vascular sem demora. Índice de 1,4 pede a pressão do dedo do pé.
61. **Perna que esfriou de repente (isquemia aguda):** chamar a cirurgia vascular e
    começar heparina, se nada a contraindica, sem esperar a angiotomografia. Entre 4
    e 6 horas a lesão pode ficar sem volta.
62. **De onde vem o coágulo:** perna fria de repente com pulso sem ordem leva à
    fibrilação atrial. A aula diz que coágulo de veia vai para o pulmão e não fala da
    exceção, a passagem por um furo entre os lados do coração.
63. **Dedo azul com pulso cheio:** procurar aneurisma atrás do joelho e na barriga. A
    poplítea de 2 cm é aneurisma, e a aorta de 2 cm é normal.
64. **Perna inchada depois da viagem (veias):** ultrassom no mesmo dia e, se ele
    demorar, anticoagulante antes do resultado. Helena vai para casa andando. As
    barras, de 20 a 25% para 34 a 41%, são conta feita com os números do guia.
65. **Perna azul, fria e muito inchada:** cirurgia vascular na hora.
66. **Antes de comprimir:** pulsos e índice tornozelo-braço. As diretrizes não usam o
    mesmo corte do índice (0,5, 0,6 ou 0,8). Por isso a aula não dá número: veja se
    quer escolher um.
67. **Finais inventados:** a ferida de Seu Ademar que voltou a fechar; as cinco
    quadras de Seu Jair; a artéria de Seu Arlindo aberta às 17h; a trombose de Helena
    atrás do joelho; a ferida de Dona Neide.

## Aulas do sistema nervoso (6)

Mesma regra das anteriores. Depois de ler, troque `revisao: pendente` por
`revisao: ok` em `content/aulas/`, nos arquivos `consciencia-e-estado-mental.md`,
`pares-cranianos-i-a-vi.md`, `pares-cranianos-vii-a-xii.md`,
`forca-tonus-e-reflexos.md`, `sensibilidade-e-coordenacao.md` e
`marcha-e-sinais-meningeos.md`. Pontos que pedem o seu olhar:

68. **Onde apertar (consciência):** primeiro a unha, com uma caneta. Depois o músculo
    do ombro, para ver se a mão vai até a dor. O
    [guia oficial do Glasgow](https://glasgowcomascale.org/gcs-aid/) aceita também o
    osso acima do olho. A aula prefere não usar, porque a pessoa pode fechar os olhos.
    Diz ainda que o risco na sola mexe o pé por reflexo da medula.
69. **Caio, que apagou de novo:** pupila grande, um lado parado e queda do total.
    Respiração, tomografia e neurocirurgia ao mesmo tempo. O intervalo lúcido aparece
    em [até metade dos casos](https://www.ncbi.nlm.nih.gov/books/NBK518982/) de
    hematoma epidural.
70. **Quem não acorda faz glicemia antes de tudo,** mesmo com um lado fraco.
71. **Visão dupla (I a VI):** III nervo com pupila grande pede
    [imagem dos vasos agora](https://www.nature.com/articles/s41433-020-01349-1).
    Borda do disco apagada pede imagem no mesmo dia, e nada de punção lombar antes
    dela. Zóster na testa ou no nariz pede antiviral e oftalmologista, sem demora.
    Estes dois últimos eu escrevi sem conferir em diretriz.
72. **Tontura que não passa (VII a XII):** os três testes dos olhos só valem em quem
    está tonto agora e tem nistagmo, feitos por
    [quem tem treino](https://pubmed.ncbi.nlm.nih.gov/37166022/). A aula manda não
    girar a cabeça de quem tem problema no pescoço: confira se concorda.
73. **Nada pela boca depois do AVC** antes do
    [teste de engolir](https://www.strokebestpractices.ca/recommendations/stroke-rehabilitation-delivery/6-swallowing-nutrition-and-oral-care),
    nem água, nem comprimido.
74. **Ressonância de quê (força):** Tomás recebe um pedido urgente da coluna cervical.
    Na aula de sensibilidade, quem perdeu a sensação do umbigo para baixo e não urina
    faz a coluna inteira agora. A diretriz pede
    [em até 24 horas](https://www.nice.org.uk/guidance/NG234/chapter/recommendations).
    "Coluna inteira" é escolha da aula: confira.
75. **Notas dos reflexos:** a figura usa de 0 a ++++, com ++ para o normal. Veja se é a
    escala que você quer ensinar.
76. **Pés que formigam (sensibilidade):** a aula lembra que a metformina pode baixar a
    [vitamina B12](https://www.aafp.org/pubs/afp/issues/2018/0801/p187.html) e que a
    hanseníase costuma apagar primeiro o calor.
77. **AVC do cerebelo (marcha):** a tomografia
    [deixa passar a maioria](https://pmc.ncbi.nlm.nih.gov/articles/PMC4603286) nas
    primeiras horas. Quem não consegue andar não recebe alta por causa dela.
78. **Dor de cabeça que explode:**
    [tomografia o quanto antes](https://www.nice.org.uk/guidance/ng228/chapter/Recommendations),
    mesmo com a nuca livre. A aula não dobra o pescoço depois de trauma, nem com
    suspeita de massa na parte de trás do crânio.
79. **Finais inventados:** o hematoma do Caio, o tumor de Dona Alzira, o infarto no
    bulbo de Dona Ivone, o disco que apertava a medula de Tomás, a vitamina B12 baixa
    de Rubens e o AVC do Ivo.
