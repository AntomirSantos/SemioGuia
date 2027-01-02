"""Gera as figuras das aulas em passos: o desenho limpo de cada quadro do livro, sem nomes, com a marca SemioGuia.

Uso: python3 livro/figuras-de-aula.py [nome ...]   (sem nome, refaz todas; precisa do node com o Playwright e das fontes em livro/fontes/)
Os nomes das estruturas saem na legenda da tela, nunca sobre o desenho. Escreve
assets/aulas/*.webp e src/content/figurasDeAula.ts.
"""
import base64, importlib.util, io, json, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from movimento import MOVIMENTOS, avermelhar, escurecer, espelhar_metade, fechar_janela, mudar_pupilas, placa  # noqa: E402
spec = importlib.util.spec_from_file_location('para_o_app', AQUI + '/para-o-app.py')
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

# Cada marcha é um filme de 8 quadros.
MARCHAS = {
    'normal': 'Mulher anda, vista de lado: passos iguais, e os braços balançam trocados com as pernas',
    'ceifante': 'Homem anda, visto de frente: a perna direita dele, esticada, dá a volta por fora, e o braço direito fica dobrado',
    'parkinson': 'Homem anda inclinado para a frente, com passos curtos e os braços dobrados e parados',
    'escarvante': 'Mulher anda, vista de lado: o joelho direito sobe muito, e a ponta do pé fica caída',
    'anserina': 'Mulher anda, vista de costas: o quadril do lado que está no ar cai a cada passo',
    'cerebelar': 'Homem anda, visto de frente: pés afastados, braços abertos e tronco que balança para os lados',
    'talonante': 'Mulher anda olhando para o chão, joga o pé para a frente e bate o calcanhar',
}


# nome da figura na aula: (figura do livro, número do quadro, texto para o leitor de tela).
# No lugar do número: [a, b] põe dois quadros lado a lado; None usa livro/quadros-de-aula/<nome>.webp,
# um quadro que só a aula tem (feito em livro/atlas/).
FIGURAS = {
    'precordio-normal': ('inspecao-e-palpacao-do-precordio-1', 0, 'Tórax de frente, com as costelas e o coração de tamanho normal'),
    'precordio-dilatado': ('inspecao-e-palpacao-do-precordio-1', 1, 'Tórax de frente, com o ventrículo esquerdo dilatado: a ponta do coração fica mais baixa e mais para fora'),
    'ictus-dedo': ('fig-16-1', 0, 'Mão do examinador com um dedo sobre a ponta do coração'),
    'borda-esternal': ('fig-16-3', 0, 'Borda da mão do examinador apoiada na beira esquerda do esterno'),
    'torax-focos': ('ausculta-cardiaca-1', 0, 'Tórax de frente, com as costelas, o esterno e o coração'),
    'posicao-deitado': ('fig-17-2', 0, 'Paciente deitado de costas, e o médico ausculta o tórax'),
    'posicao-de-lado': ('fig-17-2', 1, 'Paciente virado para o lado esquerdo, e o médico ausculta a ponta do coração'),
    'posicao-sentado': ('fig-17-2', 2, 'Paciente sentado e inclinado para a frente, e o médico ausculta a base do coração'),
    'valvas-b1': ('fig-17-3', 0, 'Coração em corte: as valvas mitral e tricúspide fechadas, a aórtica e a pulmonar abertas'),
    'valvas-b2': ('fig-17-3', 1, 'Coração em corte: as valvas aórtica e pulmonar fechadas, a mitral e a tricúspide abertas'),
    'diafragma': ('fig-17-4', 0, 'Dois dedos apertam o diafragma do estetoscópio, e a pele afunda'),
    'campanula': ('fig-17-4', 1, 'Dois dedos só encostam a campânula na pele, sem afundar'),
    'jato-estenose-aortica': ('fig-18-1', 0, 'Coração em corte: o jato passa espremido pela valva aórtica'),
    'jato-insuficiencia-mitral': ('fig-18-1', 1, 'Coração em corte: o jato volta pela valva mitral para o átrio esquerdo'),
    'jato-insuficiencia-aortica': ('fig-18-1', 2, 'Coração em corte: o jato volta da aorta para o ventrículo esquerdo'),
    'jato-estenose-mitral': ('fig-18-1', 3, 'Coração em corte: o jato passa espremido pela valva mitral'),
    'irradia-estenose-aortica': ('fig-18-2', 0, 'Tórax de frente: a mancha vermelha sobe da base do coração para os dois lados do pescoço'),
    'irradia-insuficiencia-aortica': ('fig-18-2', 1, 'Tórax de frente: a mancha vermelha desce pela beira esquerda do esterno até a ponta'),
    'irradia-insuficiencia-mitral': ('fig-18-2', 2, 'Tórax de frente: a mancha vermelha vai da ponta do coração para a axila esquerda'),
    'manobra-agachar': ('fig-18-3', 0, 'Paciente agachado, com o estetoscópio no tórax'),
    'manobra-levantar': ('fig-18-3', 1, 'Paciente de pé, com o estetoscópio no tórax'),
    'manobra-apertar': ('fig-18-3', 2, 'Paciente sentado, apertando as duas mãos, com o estetoscópio no tórax'),
    'pescoco-perfil': ('pulso-venoso-jugular-e-turgencia-1', 0, 'Paciente deitado, de perfil, com a veia jugular direita subindo do átrio direito pelo pescoço'),
    'abdominojugular': ('fig-19-2', 0, 'O médico comprime o abdome do paciente e olha para o pescoço'),
    'pescoco-frente': ('fig-19-3', 0, 'Pescoço de frente, com a veia jugular interna direita, a carótida e o átrio direito'),
    'cacifo-aperta': ('fig-19-4', 1, 'De perto: o polegar aperta a pele da perna'),
    'cacifo-solta': ('fig-19-4', 3, 'De perto: o buraco que ficou na pele depois de tirar o dedo'),
    # Aparelho respiratório
    'torax-frente': ('inspecao-do-torax-1', 0, 'Tórax de frente, com as costelas, os pulmões e o coração'),
    'forma-normal': ('fig-20-2', 0, 'Tórax de forma normal, mais largo do que fundo'),
    'forma-tonel': ('fig-20-2', 1, 'Tórax em tonel, quase tão fundo quanto largo, com as costelas na horizontal'),
    'forma-escavada': ('fig-20-2', 2, 'Tórax com a parte de baixo do esterno afundada'),
    'forma-pombo': ('fig-20-2', 3, 'Tórax com o esterno projetado para a frente'),
    'forma-escoliose': ('fig-20-2', 4, 'Tórax de costas, com a coluna curvada para o lado'),
    'esforco-sentado': ('fig-20-3', 0, 'Homem sentado, inclinado para a frente, com as mãos apoiadas nos joelhos e a pele afundando no pescoço e entre as costelas'),
    'tiragem': ('fig-20-3', 1, 'De perto: a pele afunda na fúrcula, acima das clavículas e entre as costelas'),
    'unhas-janela': ('fig-20-4', 2, 'Duas unhas encostadas, com um losango de luz entre elas'),
    'unhas-sem-janela': ('fig-20-4', 3, 'Duas unhas encostadas de dedos engrossados, sem losango de luz'),
    'diafragma-achatado': ('fig-20-5', 1, 'Mãos nos rebordos costais, com o diafragma achatado'),
    'abdome-afunda': ('fig-20-6', 1, 'Paciente deitado de costas, com o abdome afundando na inspiração'),
    'costas': ('palpacao-do-torax-1', 0, 'Costas do paciente, com as escápulas e as costelas por transparência'),
    'maos-juntas': ('fig-21-1', 0, 'Mãos do examinador abraçando a base do tórax por trás, com os polegares juntos na linha da coluna'),
    'maos-abertas': ('fig-21-1', 1, 'As mesmas mãos na inspiração: os dois polegares se afastaram da coluna por igual'),
    'maos-desiguais': ('fig-21-1', (1, 0, 0.4925), 'As mesmas mãos na inspiração: o polegar esquerdo se afastou da coluna e o direito ficou parado'),
    'pleura-normal': ('fig-21-3', 0, 'Corte do tórax: o pulmão cheio de ar encosta na parede'),
    'pleura-pneumonia': ('fig-21-3', 1, 'Corte do tórax: a base do pulmão está sólida, com os brônquios abertos'),
    'pleura-derrame': ('fig-21-3', 2, 'Corte do tórax: líquido entre o pulmão e a parede, na base'),
    'pleura-pneumotorax': ('fig-21-3', 3, 'Corte do tórax: ar entre a parede e o pulmão, que murchou'),
    'dedo-percute': ('fig-22-1', 0, 'Um dedo encostado na pele e a ponta de um dedo da outra mão batendo sobre ele'),
    'torax-visceras': ('percussao-do-torax-1', 0, 'Tórax de frente, com os pulmões, o coração, o fígado e o estômago'),
    'ausculta-costas': ('fig-23-1', 0, 'O receptor do estetoscópio nas costas do paciente, logo abaixo da ponta da escápula'),
    'alveolos-colados': ('fig-23-2', 0, 'Alvéolos com um pouco de líquido e vias pequenas fechadas'),
    'bronquio-catarro': ('fig-23-2', 1, 'Brônquio com catarro e bolhas de ar'),
    'bronquio-estreito': ('fig-23-2', 2, 'Brônquio cortado ao meio, com a passagem muito estreita'),
    'laringe-estreita': ('fig-23-3', 0, 'Homem de perfil, com a via aérea por transparência e um aperto na laringe'),
    # Exame físico geral: sinais vitais
    'medir-palpando': ('fig-05-4', 0, 'Uma mão palpa o pulso do paciente enquanto a outra insufla o manguito do braço'),
    'arteria-fechada': ('fig-05-2', 0, 'Corte do braço: o manguito aperta e a artéria está fechada'),
    'arteria-jato': ('fig-05-2', 1, 'Corte do braço: a artéria está meio aberta e o sangue passa em jatos, com redemoinhos'),
    'arteria-aberta': ('fig-05-2', 2, 'Corte do braço: a artéria está aberta e o sangue corre liso'),
    'manguito-estreito': ('fig-05-3', 0, 'Braço grosso com um manguito estreito, que cobre só uma faixa'),
    'manguito-certo': ('fig-05-3', 1, 'Braço grosso com um manguito largo, que cobre quase todo o braço'),
    'corpo-em-pe': ('fig-05-5', 1, 'Homem de pé, com o coração e as veias das pernas por transparência'),
    'pulso-radial': ('frequencia-cardiaca-e-pulso-1', 0, 'Dois dedos do examinador sobre a artéria radial, no punho, do lado do polegar'),
    'contar-no-peito': ('fig-06-2', 0, 'Paciente deitado: o médico ausculta o tórax com uma mão e palpa o punho com a outra'),
    'contar-respiracao': ('fig-07-2', 0, 'Paciente recostado no leito, sem camisa: o médico segura o punho dele e olha para o tórax'),
    'pele-arrepiada': ('fig-07-3', 0, 'Bloco de pele com os pelos em pé e os vasos finos'),
    'pele-suando': ('fig-07-3', 1, 'Bloco de pele com gotas de suor e os vasos largos'),
    # Exame físico geral: avaliação geral
    'rosto-normal': ('ectoscopia-1', 0, 'Rosto sem alterações'),
    'rosto-hipocratico': ('fig-08-1', 0, 'Rosto de pele acinzentada, com os olhos fundos e as maçãs e as têmporas afundadas'),
    'rosto-renal': ('fig-08-1', 1, 'Rosto pálido, com as pálpebras inchadas'),
    'rosto-basedow': ('fig-08-1', 2, 'Rosto magro, com os olhos arregalados e saltados'),
    'rosto-mixedema': ('fig-08-1', 3, 'Rosto arredondado e amarelado, com pálpebras inchadas e sobrancelhas falhadas nas pontas'),
    'rosto-cushing': ('fig-08-2', 0, 'Rosto redondo, com as bochechas vermelhas e cheias'),
    'rosto-acromegalia': ('fig-08-2', 1, 'Rosto com a testa, o nariz, os lábios e o queixo grandes'),
    'rosto-parkinson': ('fig-08-2', 2, 'Rosto parado, de olhos fixos e testa enrugada'),
    'rosto-esclerodermia': ('fig-08-2', 3, 'Rosto de pele esticada, com o nariz fino e a boca pequena, cercada de riscos'),
    'rosto-leonino': ('fig-08-3', 0, 'Rosto com caroços na testa e nas bochechas e sobrancelhas falhadas'),
    'rosto-adenoide': ('fig-08-3', 1, 'Rosto de criança com a boca aberta'),
    'atitude-sentada': ('fig-08-4', 0, 'Mulher sentada na beira do leito, com o tronco inclinado para a frente e as mãos nos joelhos'),
    'atitude-joelhos': ('fig-08-4', 1, 'Pessoa de joelhos no leito, com o tronco dobrado para a frente e o peito quase no colchão'),
    'atitude-cocoras': ('fig-08-4', 2, 'Criança de cócoras, abraçando os joelhos, com a pele azulada'),
    'atitude-arco': ('fig-08-4', 3, 'Pessoa deitada com o corpo em arco, apoiada na cabeça e nos calcanhares'),
    'biotipo-largo': ('fig-08-5', 0, 'Homem baixo e largo, com o coração deitado'),
    'biotipo-medio': ('fig-08-5', 1, 'Homem de proporções médias, com o coração inclinado'),
    'biotipo-longo': ('fig-08-5', 2, 'Homem alto e estreito, com o coração na vertical'),
    'prega-clavicula': ('fig-09-2', 0, 'Homem idoso: os dedos do examinador pinçam a pele logo abaixo da clavícula'),
    'rosto-hidratado': ('fig-09-3', 0, 'Rosto com olhos cheios e a língua rosada e úmida'),
    'rosto-seco': ('fig-09-3', 1, 'Rosto com olhos fundos, lábios rachados e a língua seca, com sulcos'),
    'cintura': ('cintura-sem-fita', None, 'Abdome de frente, com as últimas costelas e os ossos do quadril por transparência'),
    'cintura-fita': ('antropometria-e-hidratacao-1', 1, 'Abdome de frente, com a fita métrica entre a última costela e o osso do quadril'),
    'panturrilha-fita': ('fig-09-4', 1, 'De perto: a fita métrica na parte mais larga da panturrilha'),
    'manchas-claras': ('manchas-claras', None, 'Pele com pontos vermelhos espalhados'),
    'manchas-claras-vidro': ('fig-10-7', 0, 'Um vidro aperta a pele, e embaixo dele os pontos sumiram'),
    'manchas-escuras': ('manchas-escuras', None, 'Pele com pontos arroxeados espalhados'),
    'manchas-escuras-vidro': ('fig-10-7', 1, 'Um vidro aperta a pele, e embaixo dele os pontos continuam'),
    'petequias': ('fig-10-8', 0, 'Pele com muitos pontos vermelhos escuros, do tamanho de uma cabeça de alfinete'),
    'vibices': ('fig-10-8', 1, 'Pele com quatro riscos arroxeados'),
    'equimose': ('fig-10-8', 2, 'Pele com uma placa roxa de borda amarelada'),
    'olho-normal': ('pele-mucosas-e-faneros-1', 0, 'Pálpebra puxada para baixo: a conjuntiva está bem vermelha na borda'),
    'olho-palido': ('pele-mucosas-e-faneros-1', 1, 'Pálpebra puxada para baixo: a conjuntiva está clara, sem a faixa vermelha na borda'),
    'olho-amarelo': ('fig-10-4', 0, 'Olho com a parte branca toda amarela'),
    'freio-amarelo': ('fig-10-4', 1, 'Boca aberta, com a língua levantada: o freio está amarelo'),
    'palato-amarelo': ('fig-10-4', 2, 'Céu da boca visto de baixo, amarelo'),
    'lingua-azul': ('fig-10-5', 0, 'Rosto azulado, com a língua e os lábios azuis'),
    'lingua-rosa': ('fig-10-5', 2, 'Rosto corado, com a língua e os lábios rosados'),
    'mao-azul': ('fig-10-5', 3, 'Mão com as pontas dos dedos azuis'),
    'lesao-papula': ('fig-10-1', 1, 'Bloco de pele com uma elevação sólida pequena na superfície'),
    'lesao-vesicula': ('fig-10-1', 3, 'Bloco de pele com uma bolsa pequena de líquido claro na superfície'),
    'lesao-bolha': ('fig-10-1', 4, 'Bloco de pele com uma bolsa grande de líquido claro na superfície'),
    'lesao-pustula': ('fig-10-1', 5, 'Bloco de pele com uma bolsa pequena de líquido amarelo na superfície'),
    'unha-vidro': ('fig-10-6', [2, 3], 'Unha muito curva, na ponta de um dedo engrossado, de cima e de lado'),
    'unha-colher': ('fig-10-6', [4, 5], 'Unha afundada no meio, como uma colher, de cima e de lado'),
    'unha-sulco': ('fig-10-6', [6, 7], 'Unha com dois sulcos que a atravessam, de cima e de lado'),
    'unha-descolada': ('fig-10-6', [8, 9], 'Unha descolada e amarelada na ponta, de cima e de lado'),
    'pescoco-linfonodos': ('linfonodos-1', 0, 'Mulher de perfil, com os linfonodos acima da clavícula em destaque'),
    'pescoco-examinar': ('linfonodos-1', 0, 'Mulher de perfil, com os grupos de linfonodos da cabeça e do pescoço marcados'),
    'tronco-examinar': ('linfonodos-1', 1, 'Homem de frente, da cabeça aos quadris, com os linfonodos do pescoço, das axilas, dos cotovelos e das virilhas marcados'),
    'tronco-linfonodos': ('linfonodos-1', 1, 'Homem de frente, da cabeça aos quadris, com os linfonodos dos cotovelos em destaque'),
    'palpar-pescoco': ('fig-11-3', 1, 'De perto: os dedos do examinador, por trás, palpam os dois lados do pescoço'),
    'palpar-axila': ('fig-11-4', 0, 'O médico sustenta o braço do paciente sentado e palpa a axila'),
    'ducto-toracico': ('fig-11-5', 0, 'Base do pescoço de frente, com o ducto torácico subindo até a veia do lado esquerdo e um linfonodo acima da clavícula esquerda'),
    'linfonodo-movel': ('fig-11-6', 0, 'Corte da pele: um linfonodo pequeno e solto entre dois dedos'),
    'linfonodo-fixo': ('fig-11-6', 1, 'Corte da pele: um linfonodo grande, irregular e preso ao músculo'),
    # Anamnese
    'consulta-sem-barreira': ('fig-01-1', 0, 'Paciente e médico em cadeiras iguais, de frente um para o outro, sem nada no meio'),
    'consulta-com-tela': ('fig-01-2', 0, 'O médico olha para o computador, que fica entre ele e o paciente. O paciente olha para o chão'),
    'senhora-olhos-baixos': ('fig-51-1', 0, 'Senhora de cabelos grisalhos, sentada, com os olhos baixos'),
    'homem-conta': ('fig-50-1', 1, 'Homem sentado, falando e mostrando a palma da mão'),
    'homem-de-oculos': ('fig-49-1', 0, 'Homem de óculos, sentado de frente, com as mãos sobre as pernas'),
    'dor-localizada': ('fig-02-1', 0, 'Pernas vistas de trás, com uma mancha vermelha só no joelho direito'),
    'dor-irradiada': ('fig-02-1', 1, 'Pernas vistas de trás: a faixa vermelha desce da coluna até o pé, no trajeto de um nervo'),
    'dor-referida': ('fig-02-1', 2, 'Pernas vistas de trás, com os ossos desenhados: uma mancha vermelha no quadril e outra no joelho'),
    'escada-sobe': ('fig-02-2', 0, 'Mulher sobe a escada sem parar'),
    'escada-para': ('fig-02-2', 1, 'A mulher está parada no meio da escada, apoiada no corrimão, com a mão no peito'),
    'dorme-recostada': ('fig-02-2', 2, 'A mulher dorme recostada em três travesseiros'),
    'corpo-orgaos': ('fig-03-1', 0, 'Corpo de frente, da cabeça às coxas, com o cérebro, a tireoide, os pulmões, o coração, os órgãos do abdome, a bexiga, os ossos de um lado e os músculos do outro'),
    'sacola-de-remedios': ('fig-04-1', 0, 'Sobre a mesa, uma sacola, três caixas de remédio, duas cartelas usadas pela metade, um conta-gotas, um colírio, uma bombinha e folhas para chá'),
    # Abdome
    'barriga-visceras': ('inspecao-e-ausculta-do-abdome-1', 0, 'Abdome de frente com os órgãos à vista: fígado e vesícula sob as costelas direitas, estômago no meio, intestinos no centro e bexiga embaixo'),
    'barriga-globosa': ('fig-24-2', 1, 'Pessoa deitada de costas, de perfil: a barriga cresce toda para a frente'),
    'barriga-escavada': ('fig-24-2', 2, 'Pessoa deitada de costas, de perfil: a barriga afunda abaixo das costelas'),
    'barriga-batraquio': ('fig-24-2', 3, 'Homem deitado, visto de cima: a barriga escorre para os dois lados e achata no meio'),
    'barriga-avental': ('fig-24-2', 4, 'Pessoa em pé, de perfil: a parte de baixo da barriga pende sobre a coxa'),
    **{f'onda-{k + 1}': ('fig-24-2', 1, 'Barriga crescida, vista de lado, com pequenas ondas que andam pela parede') for k in range(8)},
    'mancha-flanco': ('fig-24-3', 1, 'Tronco virado de lado com uma mancha roxa no flanco'),
    'corte-deitado': ('fig-25-2', 1, 'Barriga cortada, com a pessoa de costas: as alças com ar boiam no alto e o líquido ocupa os dois lados e o fundo'),
    'corte-de-lado': ('fig-25-2', 3, 'A mesma barriga cortada, com a pessoa de lado: as alças com ar foram para o lado de cima e o líquido desceu todo'),
    'deitado-costas': ('fig-25-2', 0, 'Homem de óculos deitado de costas, com a barriga grande e os braços finos'),
    'deitado-lado': ('fig-25-2', 2, 'Homem de óculos deitado de lado, com a barriga virada para a frente'),
    'piparote': ('fig-25-3', 0, 'Três mãos na barriga: uma dá um peteleco no flanco direito, outra aperta a linha do meio com a borda, a terceira espera espalmada no flanco esquerdo'),
    'traube-livre': ('fig-25-4', 0, 'Tronco de frente com fígado, estômago e baço normal, escondido atrás das costelas: a bolha de ar do estômago está livre'),
    'traube-baco': ('fig-25-4', 1, 'O mesmo tronco com o baço muito aumentado, que desce para a frente e cobre a bolha de ar do estômago'),
    'figado-costelas': ('percussao-do-abdome-1', 0, 'Lado direito do tronco com o fígado atrás das costelas, os pulmões acima e o estômago ao lado'),
    'mao-na-fossa': ('palpacao-do-abdome-1', 0, 'Abdome de frente com o fígado sob as costelas direitas e a mão do examinador bem embaixo, sobre a bacia direita'),
    'baco-de-lado': ('fig-26-2', 0, 'Homem deitado sobre o lado direito, com a coxa de cima dobrada, o braço sobre a cabeça e o baço desenhado sob as costelas esquerdas'),
    'baco-maos': ('fig-26-2', 1, 'De perto: uma mão empurra as costelas esquerdas e a outra espera embaixo delas, onde o baço chega'),
    **{f'aorta-{k + 1}': ('fig-26-4', 0, 'Barriga cortada, com uma mão de cada lado da aorta dilatada: a cada batida ela incha e as mãos se afastam') for k in range(3)},
    **{f'massa-{k + 1}': ('fig-26-4', 1, 'Barriga cortada, com uma mão de cada lado de uma massa apoiada na aorta: a cada batida as duas mãos sobem juntas') for k in range(3)},
    'vesicula-cheia': ('fig-26-5', 0, 'Fígado, vesícula esticada, ductos da bile dilatados e um tumor na cabeça do pâncreas, que fecha a saída'),
    'barriga-sinais': ('abdome-agudo-e-sinais-peritoneais-1', 0, 'Abdome de frente com fígado, vesícula, cólon e, embaixo à direita, o apêndice inflamado'),
    'mao-afunda': ('fig-27-1', 0, 'Parede da barriga cortada: a mão afunda devagar e empurra a alça inflamada'),
    'mao-encosta': ('fig-27-1', 0, 'Parede da barriga cortada: a mão só encosta na pele, e a alça inflamada está logo embaixo'),
    'mao-meio': ('fig-27-1', 0, 'A mão começa a afundar devagar na parede da barriga'),
    'mao-solta': ('fig-27-1', 1, 'A mesma parede: a mão saiu de uma vez e a parede voltou de repente'),
    'psoas': ('fig-27-3', 0, 'Homem deitado sobre o lado esquerdo: o examinador puxa a coxa direita para trás, e o músculo psoas aparece em vermelho'),
    'murphy': ('fig-27-4', 0, 'Mulher deitada, com careta de dor: o polegar do examinador aperta logo abaixo das costelas direitas, sobre a vesícula'),
    'murphy-perto': ('fig-27-4', 1, 'De perto: o polegar encosta na vesícula inflamada, na borda do fígado'),
    'moca-deitada': ('fig-27-4', 0, 'Mulher deitada na maca, parada, de olhos fechados e testa franzida'),
    'heredograma': ('heredograma', None, 'Heredograma de três gerações. Lado do pai: avô com morte súbita aos 49 anos, avó saudável aos 88, pai com infarto aos 52. Lado da mãe: avô morto em acidente aos 60, avó com AVC aos 84, mãe com pressão alta aos 74. O paciente tem 46 anos, uma irmã saudável e um irmão com colesterol alto'),
    'heredograma-coracao': ('heredograma-coracao', None, 'O mesmo heredograma, com o avô paterno e o pai pintados de vermelho: morreram do coração aos 49 e aos 52 anos'),
    # Cabeça e pescoço
    'senhor-perfil': ('senhor-perfil', None, 'Cabeça de um homem de cabelo grisalho, de perfil, virada para a esquerda'),
    'rosto-periferico': ('rosto-periferico', None, 'Homem tenta fechar os olhos com força: de um lado do rosto a testa está lisa, o olho não fecha e a boca não se mexe'),
    'rosto-central': ('rosto-central', None, 'Homem tenta fechar os olhos com força: a testa enruga e os olhos fecham dos dois lados, e só a boca puxa para um lado'),
    'seios-da-face': ('cranio-e-face-1', 0, 'Rosto de mulher, de frente, com dois espaços desenhados acima das sobrancelhas e dois nas maçãs do rosto'),
    'atm-dedos-fechada': ('fig-12-2', 0, 'Homem de perfil, de boca fechada, com os dedos do examinador logo à frente da orelha'),
    'atm-dedos-aberta': ('fig-12-2', 2, 'O mesmo homem de boca bem aberta, com os dedos no mesmo lugar'),
    'atm-fechada': ('fig-12-2', 1, 'A articulação da mandíbula em corte, de boca fechada: a cabeça da mandíbula está encaixada no osso'),
    'atm-meio-1': ('atm-meio-1', None, 'A boca começa a abrir: a cabeça da mandíbula desce e vai para a frente'),
    'atm-meio-2': ('atm-meio-2', None, 'A boca abre mais: a cabeça da mandíbula já está embaixo da saliência do osso'),
    'atm-aberta': ('fig-12-2', 3, 'De boca aberta, a cabeça da mandíbula deslizou para a frente, com o disco junto'),
    'moleira-normal': ('fig-54-2', 0, 'Bebê com a moleira plana, os olhos cheios e a boca úmida'),
    'moleira-funda': ('fig-54-2', 1, 'O mesmo bebê com a moleira funda, os olhos encovados e a boca seca'),
    'olhos-horner': ('fig-44-4', 0, 'Par de olhos: à direita da imagem, a pálpebra de cima está mais baixa, e a pupila é menor'),
    'olhos-horner-luz': ('fig-44-4', 0, 'Os mesmos olhos em sala clara: as duas pupilas estão pequenas, quase do mesmo tamanho'),
    'olhos-horner-escuro': ('fig-44-4', 0, 'Os mesmos olhos em sala escura: uma pupila abriu muito, e a do olho de pálpebra caída continua pequena'),
    'olhos-midriase-luz': ('fig-13-1', 0, 'Par de olhos em sala clara: uma pupila pequena, e a outra bem grande'),
    'olhos-midriase-escuro': ('fig-13-1', 0, 'Os mesmos olhos em sala escura: as duas pupilas grandes, quase do mesmo tamanho'),
    'olhos-terceiro': ('fig-44-4', 1, 'Par de olhos: um deles está com a pálpebra de cima totalmente fechada'),
    'olhos-terceiro-erguida': ('fig-44-4', 2, 'Um dedo ergue a pálpebra caída: por baixo, o olho está virado para fora e para baixo, com a pupila grande'),
    'olhos-duas-caidas': ('fig-44-4', 0, 'Par de olhos com as duas pálpebras de cima mais baixas, e as pupilas iguais'),
    'olhos-lanterna-vermelho': ('olhos-1', 1, 'A lanterna ilumina o olho bom, e o outro está vermelho em volta da íris'),
    'olho-retracao': ('fig-13-1', 1, 'De perto: um olho que olha para a frente, com uma faixa branca entre a íris e a pálpebra de cima'),
    'olho-graefe': ('fig-13-1', 2, 'De perto: o mesmo olho olhando para baixo, e a faixa branca acima da íris ficou mais larga'),
    'olhos-pouco-diferentes': ('fig-13-1', 0, 'Par de olhos abertos, com uma pupila só um pouco maior que a outra'),
    'olhos-escuro': ('olhos-1', 0, 'Par de olhos em sala escura, com as duas pupilas grandes'),
    'olhos-lanterna': ('olhos-1', 1, 'Uma lanterna ilumina um olho só, e as duas pupilas estão pequenas'),
    'olho-vermelho-longe': ('fig-13-4', 0, 'Olho vermelho: os vasos são mais fortes nos cantos, longe da íris'),
    'olho-vermelho-anel': ('fig-13-4', 1, 'Olho vermelho: o vermelho forma um anel em volta da íris'),
    'palpebra-inchada': ('fig-13-5', 0, 'Rosto de um homem com as duas pálpebras de um olho só inchadas e vermelhas'),
    'eversao-3': ('fig-13-6', 2, 'A pálpebra virada mostra o lado de dentro, com um cisco grudado'),
    'orelha': ('boca-nariz-e-ouvidos-1', 0, 'Orelha vista de lado, com o osso de trás dela desenhado por transparência'),
    'ouvido-por-dentro': ('fig-14-1', 0, 'O ouvido em corte: o canal, o tímpano, os ossinhos e o caracol'),
    'diapasao-osso': ('fig-14-2', 0, 'O cabo do diapasão apoiado no osso atrás da orelha'),
    'diapasao-ar': ('fig-14-2', 1, 'As pontas do diapasão no ar, em frente à orelha'),
    'garganta-placa': ('fig-14-3', 1, 'Boca aberta com a garganta vermelha: uma placa acinzentada cobre as amígdalas, passa pelos arcos e chega à úvula'),
    'garganta-pus': ('fig-14-3', 1, 'Boca aberta com a garganta vermelha e as amígdalas grandes, com placas amareladas'),
    'lingua-gaze': ('fig-14-4', 0, 'Língua puxada para o lado com gaze, mostrando a borda'),
    'pescoco-fechado': ('tireoide-e-pescoco-1', 0, 'Pescoço de frente, só com a pele: o pomo de Adão em cima e a fúrcula embaixo'),
    'pescoco-tireoide': ('tireoide-e-pescoco-1', 0, 'Pescoço de frente, com a laringe, a traqueia e a tireoide à mostra'),
    'pescoco-curvo': ('tireoide-e-pescoco-1', 2, 'Pescoço de perfil: a linha da laringe até o osso do peito faz uma curva para a frente'),
    **{f'gole-fora-{k}': ('tireoide-e-pescoco-1', 2, 'De perfil: o volume do pescoço sobe durante o gole') for k in (1, 2, 3)},
    'gole-dentro-0': ('tireoide-e-pescoco-1', 0, 'Pescoço de frente, com um nódulo em um dos lados da tireoide'),
    **{f'gole-dentro-{k}': ('tireoide-e-pescoco-1', 0, 'Durante o gole, a tireoide e o nódulo sobem junto com a laringe') for k in (1, 2, 3)},
    'palpar-tireoide': ('fig-15-2', 0, 'O médico, de pé atrás da paciente sentada, apoia os dedos das duas mãos no pescoço dela'),
    'bracos-abaixados': ('fig-15-4', 0, 'Homem com os braços para baixo e o rosto de cor normal'),
    'bracos-erguidos': ('fig-15-4', 1, 'O mesmo homem com os braços erguidos ao lado da cabeça: o rosto arroxeado e as veias do pescoço e do peito cheias'),
    # Veias e artérias
    'pe-dorso': ('pe-dorso', None, 'Pé direito visto de frente e de cima, sem nenhuma marca'),
    'pulso-pedioso': ('fig-28-2', 3, 'O mesmo pé com a artéria que desce pelo dorso, e três dedos do examinador sobre ela'),
    'tornozelo-dentro': ('tornozelo-dentro', None, 'Tornozelo direito visto pelo lado de dentro, com o osso saltado no meio'),
    'pulso-tibial': ('fig-28-2', 2, 'O mesmo tornozelo com a artéria que passa atrás do osso saltado, e três dedos do examinador sobre ela'),
    'pernas-de-frente': ('pernas-de-frente', None, 'As duas pernas de um homem de bermuda, de frente, da virilha aos pés'),
    'arterias-das-pernas': ('pulsos-arteriais-perifericos-1', 0, 'Da cintura aos pés, com as artérias das duas pernas à mostra'),
    'allen-fechada': ('fig-28-3', 0, 'Mão bem fechada, com o polegar do examinador apertando a artéria do lado do polegar'),
    'allen-normal': ('fig-28-3', 1, 'A mão abriu, com uma artéria ainda apertada: a palma inteira está corada'),
    'allen-alterada': ('fig-28-3', 2, 'A mão abriu, com uma artéria ainda apertada: a palma está pálida, com ilhas coradas'),
    'arteria-livre': ('fig-29-3', 0, 'Artéria cortada ao comprido, lisa e larga, cheia de sangue'),
    'arteria-placa': ('fig-29-3', 1, 'A artéria com uma placa amarela na parede, que deixa só um canal estreito'),
    'arteria-tampada': ('fig-29-3', 2, 'A artéria com a placa e um coágulo que fecha o que restava, e ramos finos que contornam o lugar'),
    'perna-erguida-1': ('perna-erguida-1', None, 'Homem deitado com as duas pernas para cima, da mesma cor'),
    'perna-erguida-2': ('perna-erguida-2', None, 'O mesmo homem: a perna direita começa a ficar pálida'),
    'perna-erguida-3': ('insuficiencia-arterial-cronica-1', 0, 'Homem deitado com as duas pernas para cima: a direita está branca'),
    'perna-pendente-1': ('perna-pendente-1', None, 'Homem sentado na maca com as pernas penduradas, da mesma cor'),
    'perna-pendente-2': ('perna-pendente-2', None, 'O mesmo homem: a perna direita começa a avermelhar'),
    'perna-pendente-3': ('insuficiencia-arterial-cronica-1', 1, 'Homem sentado na maca com as pernas penduradas: a direita está vermelho-escura'),
    'ferida-arterial': ('insuficiencia-arterial-cronica-2', 0, 'Pé visto de fora, com feridas escuras no calcanhar, na borda e na ponta do dedão'),
    'ferida-venosa': ('insuficiencia-arterial-cronica-2', 1, 'Perna vista por dentro, com uma ferida rasa e vermelha acima do tornozelo, cercada de pele castanha'),
    'planta-ferida': ('planta-ferida', None, 'Planta do pé com um furo redondo cercado de calo grosso, embaixo do dedão'),
    'gangrena-seca': ('fig-29-5', 0, 'Pé com dois dedos pretos e murchos, separados da pele sadia por um limite nítido'),
    'gangrena-umida': ('fig-29-5', 1, 'Pé inchado, com a frente escura e bolhas, e uma vermelhidão que sobe pelo dorso'),
    'raynaud-branco': ('fig-29-4', 0, 'Mão com quatro dedos brancos até o meio, com limite nítido'),
    'raynaud-azul': ('fig-29-4', 1, 'A mesma mão com os quatro dedos azulados'),
    'raynaud-vermelho': ('fig-29-4', 2, 'A mesma mão com os quatro dedos vermelhos'),
    'acrocianose': ('fig-29-6', 1, 'Duas mãos arroxeadas por igual, até o punho'),
    'pernas-uma-fria': ('pernas-uma-fria', None, 'As duas pernas de frente: a direita está pálida do meio da canela para baixo'),
    'embolia': ('fig-31-2', 0, 'Artéria de parede lisa que se divide em duas, com um coágulo encaixado na divisão'),
    'trombose-na-placa': ('fig-31-2', 1, 'Artéria com placas na parede e um coágulo formado em cima delas'),
    'perna-que-mexe': ('perna-que-mexe', None, 'Perna pálida do joelho para baixo, com o desenho do pé se movendo para cima e para baixo'),
    'perna-perdida': ('perna-perdida', None, 'Perna com uma rede roxa que sobe até perto do joelho, e dedos escuros'),
    'perna-perdida-dedo': ('perna-perdida-dedo', None, 'Um polegar aperta a mancha roxa da perna, e a cor em volta dele continua igual'),
    'perna-azul': ('perna-azul', None, 'Perna arroxeada por igual do meio para baixo'),
    'perna-azul-dedo': ('perna-azul-dedo', None, 'Um polegar aperta a perna arroxeada, e a pele em volta dele fica clara'),
    'dedo-azul': ('dedo-azul', None, 'Perna vista por trás, de cor normal, com o dedão do pé azul'),
    'aneurisma-popliteo': ('fig-31-3', 0, 'A mesma perna com a artéria à mostra: atrás do joelho ela incha como uma bola e solta pedaços de coágulo'),
    'aneurisma-coagulos': ('fig-31-3', 1, 'De perto: a artéria alargada, com coágulos grudados na parede, e pedaços deles descendo com o sangue'),
    'panturrilhas': ('panturrilhas', None, 'As duas pernas de frente, do joelho aos pés: a esquerda está mais grossa e avermelhada'),
    'panturrilhas-fita': ('doenca-venosa-cronica-e-trombose-1', 0, 'As mesmas pernas com uma fita métrica em volta de cada panturrilha, no mesmo nível'),
    'veia-aperta': ('fig-30-1', 0, 'Veia entre músculos contraídos: a válvula de cima se abre e o sangue sobe'),
    'veia-solta': ('fig-30-1', 1, 'O músculo relaxou: a válvula se fechou e segura o sangue'),
    'veia-doente': ('fig-30-1', 2, 'Veia larga, com a válvula que não fecha: o sangue volta para baixo'),
    'perna-vasinhos': ('fig-30-2', 0, 'Perna por dentro, com vasinhos finos em teia'),
    'perna-varizes': ('fig-30-2', 1, 'Perna por dentro, com veias grossas e tortas saltadas na pele'),
    'perna-edema': ('fig-30-2', 2, 'Perna por dentro, inchada, com a marca do elástico da meia acima do tornozelo'),
    'perna-castanha': ('fig-30-2', 3, 'Perna por dentro, com a pele castanha e apertada acima do tornozelo'),
    'perna-ulcera': ('fig-30-2', 4, 'Perna por dentro, com a pele castanha e uma ferida vermelha acima do tornozelo'),
    'trombo-solto': ('fig-30-4', 1, 'De perto: a veia aberta, com um coágulo grudado embaixo e uma ponta fina solta no sangue'),
    'homans': ('fig-30-5', 0, 'Uma mão empurra a planta do pé em direção à canela'),
    'bandeira': ('fig-30-5', 1, 'Joelho dobrado: uma mão segura a panturrilha por trás e a balança'),
    'olow': ('fig-30-5', 2, 'Uma mão aperta a panturrilha por baixo, contra o osso'),
    'denecke': ('fig-30-5', 3, 'Um polegar aperta o meio da planta do pé'),
    'flegmasia-branca': ('fig-30-6', 0, 'Da cintura aos pés: a perna esquerda está inchada inteira e branca'),
    'flegmasia-azul': ('fig-30-6', 1, 'Da cintura aos pés: a perna esquerda está inchada inteira e azul-arroxeada, com bolhas e pé escuro'),
    'perna-por-dentro': ('perna-por-dentro', None, 'Perna direita vista por dentro, do joelho ao pé, sem nenhuma marca'),
    'tornozelo-crescente': ('tornozelo-crescente', None, 'A mesma perna com uma mancha roxa em meia-lua embaixo do osso do tornozelo'),
    # Sistema nervoso. As cenas que só existem nas aulas vêm de livro/quadros-de-aula.
    **{f'anda-{t}-{k + 1}': (f'anda-{t}-{k + 1}', None, d) for t, d in MARCHAS.items() for k in range(8)},
    'nuca-deitada': ('nuca-deitada', None, 'Homem deitado sem travesseiro; o médico apoia uma mão no peito dele e a outra atrás da cabeça'),
    'nuca-livre': ('nuca-livre', None, 'O médico ergue a cabeça dele, e o queixo encosta no peito'),
    'nuca-rigida': ('nuca-rigida', None, 'O médico tenta erguer a cabeça dele, e ela quase não sai do colchão'),
    **{f'brudzinski-{k}': (f'brudzinski-{k}', None, 'O médico dobra o pescoço dele, e os dois joelhos sobem da maca') for k in (1, 2)},
    'kernig-dobrada': ('kernig-dobrada', None, 'Homem deitado, com uma coxa erguida e o joelho dobrado; o médico segura o joelho e o calcanhar'),
    'kernig-meio': ('kernig-meio', None, 'O médico começa a esticar o joelho dele para cima'),
    'kernig-trava': ('kernig-trava', None, 'O joelho para no meio do caminho, ainda dobrado'),
    **{f'joelho-{k}': (f'joelho-{k}', None, d) for k, d in enumerate(('Perna pendente ao lado da maca, vista de lado, com o martelo no ar', 'O martelo toca o tendão, logo abaixo da patela', 'A perna dá um chute curto', 'A perna dá um chute médio', 'A perna dá um chute largo, quase na horizontal'), 1)},
    **{f'clonus-{k}': (f'clonus-{k}', None, 'Uma mão empurra a planta do pé para cima e segura; o pé bate contra ela') for k in (1, 2, 3)},
    'sola-limpa': ('sola-limpa', None, 'Planta do pé direito, com os dedos para cima'),
    **{f'sola-{k}': (f'sola-{k}', None, d) for k, d in enumerate(('Um cabo sem ponta encosta na borda de fora do calcanhar', 'O cabo sobe pela borda de fora da planta', 'O cabo chega à base dos dedos e vira para dentro', 'O dedão sobe, e os outros dedos se abrem em leque', 'Todos os dedos descem'), 1)},
    **{f'cotovelo-{k}': (f'cotovelo-{k}', None, 'Homem de lado; o médico segura o punho dele e estica o cotovelo') for k in range(1, 7)},
    **{f'bracos-{k}': (f'bracos-{k}', None, d) for k, d in enumerate(('Mulher de olhos fechados, com os dois braços esticados à frente e as palmas para cima', 'O braço direito começa a descer', 'O braço direito desce e a palma começa a virar', 'O braço direito está mais baixo, com a palma virada para dentro'), 1)},
    'caminho-da-ordem': ('fig-46-5', 0, 'Um fio vermelho desce do cérebro até a medula; de lá, um fio amarelo vai até o músculo'),
    'reflexos-em-branco': ('reflexos-em-branco', None, 'Homem de frente, com um fio em cada tendão: tríceps, bíceps, punho, joelho e calcanhar, dos dois lados'),
    'reflexos-anotados': ('reflexos-anotados', None, 'O mesmo homem com as notas: zero no tríceps direito, quatro cruzes no joelho e no calcanhar direitos, duas cruzes em todo o resto'),
    'homem-de-frente': ('homem-de-frente', None, 'Homem em pé, de frente, de bermuda, com os braços ao lado do corpo'),
    'bota-e-luva': ('sensibilidade-e-coordenacao-1', 0, 'Homem de frente: as duas mãos e as duas pernas, até o meio, estão pintadas de vermelho'),
    'nivel-no-tronco': ('sensibilidade-e-coordenacao-1', 1, 'Homem de frente: do umbigo para baixo, o corpo todo está pintado de vermelho'),
    'segurar-dedao': ('fig-47-5', 1, 'Dois dedos do médico seguram o dedão do pé pelos lados'),
    'medula-fatia': ('fig-47-2', 0, 'Fatia da medula: atrás, uma área azul; na frente, de cada lado, uma área amarela'),
    **{f'nariz-reto-{k}': (f'nariz-reto-{k}', None, 'Mulher leva o dedo ao nariz em linha reta') for k in range(1, 5)},
    **{f'nariz-treme-{k}': (f'nariz-treme-{k}', None, 'Mulher leva o dedo ao nariz em zigue-zague e acerta a bochecha') for k in range(1, 7)},
    **{f'viramaos-{k}': (f'viramaos-{k}', None, 'Homem sentado vira as duas mãos sobre as coxas ao mesmo tempo; a direita dele sai do ritmo') for k in range(1, 8)},
    **{f'romberg-{k}': (f'romberg-{k}', None, d) for k, d in enumerate(('Pessoa em pé, de pés juntos e olhos abertos, com o médico ao lado', 'De olhos fechados, ainda parada', 'De olhos fechados, ela começa a balançar', 'Ela cai para o lado, e o médico a segura'), 1)},
    'acordar-olhar': ('fig-43-2', 0, 'O médico olha para um homem jovem reclinado, de olhos fechados'),
    'acordar-falar': ('fig-43-2', 1, 'O médico se aproxima e fala com ele'),
    'acordar-apertar': ('fig-43-2', 3, 'Uma caneta aperta a unha de um dedo da mão'),
    'dor-repouso': ('dor-repouso', None, 'Homem deitado, visto de cima, com os braços ao lado do corpo'),
    'dor-localiza': ('dor-localiza', None, 'A mão esquerda dele atravessa o corpo e vai até o que dói'),
    'dor-retira': ('dor-retira', None, 'O braço esquerdo dele só se afasta do corpo'),
    'dor-flexao': ('dor-flexao', None, 'Os dois braços se dobram sobre o peito, com os punhos fechados'),
    'dor-extensao': ('dor-extensao', None, 'Os dois braços ficam esticados e girados para dentro'),
    'glasgow-caindo': ('glasgow-caindo', None, 'Gráfico com os totais: 13 às 20 h, 11 às 21 h e 9 às 22 h'),
    'olhar-parado': ('olhar-parado', None, 'Par de olhos abertos, olhando para a frente'),
    **{f'sexto-{k}': (f'sexto-{k}', None, 'O olho esquerdo dela vira para o nariz, e o direito continua no meio') for k in (1, 2)},
    'musculos-do-olho': ('fig-44-5', 0, 'Olho direito visto de lado, com os músculos vermelhos em volta e o nervo óptico atrás'),
    'luz-olho-direito': ('pares-cranianos-i-a-vi-2', 1, 'A lanterna ilumina o olho direito dela: as duas pupilas estão pequenas'),
    'luz-olho-esquerdo': ('pares-cranianos-i-a-vi-2', 2, 'A lanterna ilumina o olho esquerdo dela: as duas pupilas estão grandes'),
    'campo-medico': ('campo-medico', None, 'O médico de frente, com um olho fechado, como o paciente o vê'),
    'campo-inteiro': ('campo-inteiro', None, 'Campo de visão dos dois olhos, todo claro'),
    'campo-um-olho': ('campo-um-olho', None, 'O campo do olho direito está todo escuro, e o do esquerdo está claro'),
    'campo-lados-de-fora': ('campo-lados-de-fora', None, 'A metade de fora de cada olho está escura'),
    'campo-mesmo-lado': ('campo-mesmo-lado', None, 'A metade direita está escura nos dois olhos'),
    'caminho-da-visao': ('fig-44-2', 0, 'Os dois olhos no alto, os nervos que se cruzam no meio e as fibras que vão até o fundo do cérebro'),
    'faixas-do-rosto': ('fig-44-7', 1, 'Rosto de lado com três faixas pintadas: testa, bochecha e queixo; a orelha e o canto da mandíbula ficam sem cor'),
    'cornea-toca': ('cornea-toca', None, 'Um fio de algodão encosta no olho direito dele'),
    'cornea-so-esquerdo': ('cornea-so-esquerdo', None, 'Só o olho esquerdo fecha; o direito, que foi tocado, continua aberto'),
    'fundo-dois': ('fig-44-6', [0, 1], 'Dois fundos de olho: no da esquerda, o disco claro tem borda nítida; no da direita, a borda some, com vasos tortos e manchas de sangue'),
    'impulso-frente': ('fig-45-4', 0, 'O médico segura a cabeça dela dos dois lados; ela olha para a frente'),
    'impulso-fica': ('fig-45-4', 1, 'A cabeça dela girou, e os olhos continuam em você'),
    'impulso-escapa': ('fig-45-4', 2, 'A cabeça dela girou, e os olhos foram junto com ela'),
    **{f'nistagmo-{k}': (f'nistagmo-{k}', None, 'Par de olhos que escorregam devagar para a direita dela e voltam de um salto') for k in range(1, 5)},
    **{f'nistagmo-{l}-{k}': (f'nistagmo-{l}-{k}', None, f'Par de olhos virados para a {l} dele; eles escorregam para o meio e saltam de volta para a {l}') for l in ('direita', 'esquerda') for k in (1, 2, 3)},
    **{f'placa-{k}': (f'placa-{k}', None, d) for k, d in enumerate(('Uma placa tapa o olho esquerdo dela', 'A placa sai: o olho esquerdo está mais alto que o direito', 'O olho esquerdo desceu, e os dois ficam na mesma altura'), 1)},
    'boca-uvula': ('fig-45-2', 0, 'Boca aberta: a úvula está puxada para a direita da imagem, a esquerda do paciente'),
    'boca-lingua': ('fig-45-2', 1, 'Língua para fora, desviada para a esquerda da imagem, a direita do paciente'),
    'pescoco-gira': ('fig-45-3', 1, 'Homem vira o rosto para a esquerda dele contra a mão do médico; um músculo salta do lado direito do pescoço'),
    'olhos-horner-direita': ('fig-44-4', 0, 'Par de olhos: à esquerda da imagem, a pálpebra de cima está mais baixa, e a pupila é menor'),
}
JS = r"""
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const { itens, sai, fonte } = JSON.parse(fs.readFileSync(process.argv[2]));
  const b = await chromium.launch();
  await Promise.all([0, 1, 2, 3].map(async k => {
    const p = await b.newPage({ viewport: { width: 1200, height: 1000 } });
    for (let i = k; i < itens.length; i += 4) {
      const [n, w, h, dado, marca] = itens[i];
      await p.setContent(`<style>@font-face{font-family:Nunito;font-weight:800;src:url(data:font/ttf;base64,${fonte})}*{margin:0}#f{position:relative;width:${w}px;height:${h}px}img{display:block;width:100%}</style><div id="f"><img src="${dado}">${marca}</div>`);
      await p.evaluate(() => document.fonts.load('800 30px Nunito').then(() => document.images[0].decode()));
      await p.locator('#f').screenshot({ path: `${sai}/${n}.png` });
    }
  }));
  await b.close();
})();
"""


# Ajustes do quadro original: a parte que fica (`corte`, em frações), lado trocado
# (`espelho`), linfonodos vermelhos repintados de verde (`verde`), para a figura
# da pergunta não entregar a resposta, e cabelo preto que vira grisalho (`grisalho`),
# para o desenho ter a idade do paciente do caso.
AJUSTES = {
    'rosto-normal': {'corte': (0, 0, 1, 0.842)},
    'biotipo-longo': {'corte': (0.13, 0.03, 0.87, 0.57)},
    'biotipo-medio': {'corte': (0.13, 0.03, 0.87, 0.57)},
    'biotipo-largo': {'corte': (0.13, 0.03, 0.87, 0.57)},
    'pescoco-examinar': {'espelho': True, 'verde': (0.42, 0.75, 0.60, 0.84)},
    'pescoco-linfonodos': {'espelho': True},
    'tronco-examinar': {'corte': (0, 0, 1, 0.56), 'verde': (0.18, 0.31, 0.82, 0.39)},
    'tronco-linfonodos': {'corte': (0, 0, 1, 0.56)},
    'senhora-olhos-baixos': {'corte': (0.64, 0.07, 1, 0.73)},
    'homem-conta': {'corte': (0, 0, 0.585, 1), 'grisalho': [(0.225, 0.05, 0.38, 0.14), (0.225, 0.14, 0.338, 0.21)]},
    'homem-de-oculos': {'corte': (0, 0.02, 1, 0.62)},
    'dor-localizada': {'corte': (0, 0.38, 1, 1)},
    'dor-irradiada': {'corte': (0, 0.38, 1, 1)},
    'dor-referida': {'corte': (0, 0.38, 1, 1)},
    'corpo-orgaos': {'corte': (0, 0, 1, 0.6)},
    # Quadros de filme: o mesmo desenho, deformado de poucos pixels (livro/movimento.py).
    **{f'onda-{k + 1}': {'folga': 46, 'mexe': ('onda', k / 8)} for k in range(8)},
    **{f'aorta-{k + 1}': {'mexe': ('expande', k / 2)} for k in range(3)},
    **{f'massa-{k + 1}': {'mexe': ('sobe', k / 2)} for k in range(3)},
    'mao-encosta': {'mexe': ('afunda', 0, 1)},
    'mao-meio': {'mexe': ('afunda', 0.5, 1)},
    'moca-deitada': {'corte': (0.05, 0, 0.8, 0.44)},
    'barriga-globosa': {'corte': (0.1, 0, 0.72, 1)},
    'barriga-escavada': {'corte': (0.1, 0, 0.72, 1)},
    'barriga-batraquio': {'corte': (0, 0.16, 1, 0.64)},
    'barriga-avental': {'corte': (0, 0.2, 1, 0.66)},
    'mao-na-fossa': {'corte': (0, 0, 1, 0.98)},
    # Pupilas: x, y, raio da íris, raio de agora, raio novo e, no olho caído, a borda da pálpebra (px do quadro).
    'olhos-horner': {'espelho': True},
    'olhos-horner-luz': {'espelho': True, 'pupilas': [(280, 303, 66, 10.5, 13, 284), (960, 304, 66, 23, 17)]},
    'olhos-horner-escuro': {'espelho': True, 'pupilas': [(280, 303, 66, 10.5, 17, 284), (960, 304, 66, 23, 34)], 'noite': True},
    'olhos-midriase-luz': {'pupilas': [(280, 250, 66, 23.4, 15), (960, 251, 66, 23.1, 34)]},
    'olhos-pouco-diferentes': {'pupilas': [(280, 250, 66, 23.4, 20), (960, 251, 66, 23.1, 26)]},
    'olhos-midriase-escuro': {'pupilas': [(280, 250, 66, 23.4, 33), (960, 251, 66, 23.1, 37)], 'noite': True},
    'garganta-placa': {'difteria': True},
    'pescoco-fechado': {'fechado': True},
    'olhos-duas-caidas': {'iguais': True, 'pupilas': [(280, 303, 66, 10.5, 21, 284), (959, 303, 66, 10.5, 21, 284)]},
    'olhos-lanterna-vermelho': {'vermelho': (1003, 150, 58)},
    'olho-retracao': {'corte': (0.03, 0.08, 0.455, 1)},
    'olho-graefe': {'corte': (0.03, 0.08, 0.455, 1)},
    'olhos-terceiro': {'espelho': True},
    'olhos-terceiro-erguida': {'espelho': True},
    **{f'gole-fora-{k}': {'mexe': ('engole-fora', t)} for k, t in ((1, 0.4), (2, 0.8), (3, 1))},
    **{f'gole-dentro-{k}': {'mexe': ('engole-dentro', t)} for k, t in ((0, 0), (1, 0.4), (2, 0.8), (3, 1))},
    'pernas-de-frente': {'corte': (0.14, 0, 0.86, 1)},
    'pernas-uma-fria': {'corte': (0.14, 0, 0.86, 1)},
    **{f'perna-erguida-{k}': {'corte': (0, 0, 0.8, 1), 'grisalho': [(0.05, 0.60, 0.20, 0.79)]} for k in (1, 2, 3)},
    'perna-edema': {'meia': 0.70},
    **{f'perna-pendente-{k}': {'corte': (0.28, 0, 0.88, 1), 'grisalho': [(0.40, 0.0, 0.57, 0.113), (0.40, 0.113, 0.458, 0.17)]} for k in (1, 2, 3)},
    'pe-dorso': {'corte': (0, 0, 0.74, 1)},
    'pulso-pedioso': {'corte': (0, 0, 0.74, 1)},
    'arterias-das-pernas': {'corte': (0.22, 0.42, 0.78, 1)},
    'planta-ferida': {'corte': (0.12, 0.08, 0.72, 1)},
    **{n: {'corte': (0.2, 0, 1, 1)} for n in ('perna-que-mexe', 'perna-perdida', 'perna-perdida-dedo', 'perna-azul', 'perna-azul-dedo')},
    **{n: {'corte': (0.12, 0, 1, 1)} for n in ('panturrilhas', 'panturrilhas-fita')},
    **{n: {'corte': (0.04, 0, 0.78, 1)} for n in ('gangrena-seca', 'gangrena-umida')},
    **{n: {'espelho': True} for n in ('dor-repouso', 'dor-localiza', 'dor-retira', 'dor-flexao', 'dor-extensao', 'impulso-frente', 'impulso-fica', 'impulso-escapa')},
}


# Figura com texto dentro: a marca vai palavra por palavra, só onde não há nada escrito (centros em px).
MARCA_EM = {n: [(430, 72), (88, 330), (786, 285), (313, 524), (547, 524)] for n in ('heredograma', 'heredograma-coracao')}
MARCA_EM |= {n: [(430, 110), (430, 300)] for n in ('campo-inteiro', 'campo-um-olho', 'campo-lados-de-fora', 'campo-mesmo-lado')}
MARCA_EM |= {n: [(290, 112), (570, 112), (430, 432), (74, 600), (786, 600)] for n in ('reflexos-em-branco', 'reflexos-anotados')}
MARCA_EM['glasgow-caindo'] = [(600, 110), (240, 330), (480, 385)]


def marca_de(nome, w, h):
    if nome not in MARCA_EM:
        return app.MARCA
    estilo = re.search(r'<g ([^>]+)>', app.MARCA).group(1).replace('font-size="30"', 'font-size="25"')
    palavras = ''.join(f'<text x="{x}" y="{y}" transform="rotate(-28 {x} {y})">SemioGuia</text>' for x, y in MARCA_EM[nome])
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" style="position:absolute;inset:0;width:100%;height:100%"><g {estilo} text-anchor="middle" dominant-baseline="middle">{palavras}</g></svg>'


def esverdear(im, caixa):
    a = np.asarray(im.convert('HSV'), dtype=float)
    h, w = a.shape[:2]
    x0, y0, x1, y1 = (round(v * t) for v, t in zip(caixa, (w, h, w, h)))
    r = a[y0:y1, x0:x1]
    longe = np.minimum(r[..., 0], 256 - r[..., 0])  # distância do vermelho, em 256 passos
    m = np.clip((r[..., 1] - 95) / 30, 0, 1) * np.clip((13 - longe) / 3, 0, 1)
    # O brilho rosado do meio fica cercado pelo vermelho: tudo o que não se alcança de fora entra também.
    fora = Image.fromarray((np.pad(m, 1) > 0.12).astype('uint8') * 255).copy()
    ImageDraw.floodfill(fora, (0, 0), 128)
    m = np.where(np.asarray(fora)[1:-1, 1:-1] != 128, 1, m)
    verde = np.stack([np.full(m.shape, 63), np.clip(r[..., 1] * 0.66, 45, 150), r[..., 2] * 0.89], -1)
    verde = np.asarray(Image.fromarray(verde.astype('uint8'), 'HSV').convert('RGB'), dtype=float)
    rgb = np.array(im, dtype=float)
    rgb[y0:y1, x0:x1] = rgb[y0:y1, x0:x1] * (1 - m[..., None]) + verde * m[..., None]
    return Image.fromarray(rgb.round().astype('uint8'))


def agrisalhar(im, caixas):
    a = np.array(im, dtype=float)
    h, w = a.shape[:2]
    for x0, y0, x1, y1 in caixas:
        r = a[round(y0 * h):round(y1 * h), round(x0 * w):round(x1 * w)]
        claro = r.max(-1)
        m = np.clip((135 - claro) / 45, 0, 1)[..., None]  # só o que é escuro: o cabelo, não a pele
        cinza = np.clip(118 + (claro - 35) * 1.15, 90, 215)[..., None] * np.array([1, 1, 1.02])
        r[:] = r * (1 - m) + cinza * m
    return Image.fromarray(a.round().clip(0, 255).astype('uint8'))


def marcar_meia(im, y):
    # O elástico da meia na perna inchada: a pele afunda num anel e salta logo acima.
    a = np.array(im, dtype=float)
    h, w = a.shape[:2]
    papel = np.median(a[:, :6], axis=(0, 1))
    sai = a.copy()
    for k in range(round((y - 0.12) * h), round((y + 0.09) * h)):
        pele = np.flatnonzero(np.abs(a[k] - papel).max(-1) > 24)
        esq, dir_ = pele[0], pele[-1]
        meio, raio = (esq + dir_) / 2, (dir_ - esq) / 2
        d = (k / h - y) / 0.014
        afunda = np.exp(-d * d)
        salta = np.exp(-(((k / h) - y + 0.05) / 0.03) ** 2)
        x = np.arange(w)
        origem = meio + (x - meio) * (1 + 0.10 * afunda - 0.06 * salta)
        linha = np.stack([np.interp(origem, x, a[k, :, c]) for c in range(3)], -1)
        u = (x - meio) / (raio / (1 + 0.10 * afunda - 0.06 * salta))
        dentro = np.clip((1 - np.abs(u)) * 12, 0, 1)
        # O anel desce um pouco no meio, porque a perna é redonda.
        e = (k / h - y - 0.008 * (1 - np.clip(u, -1, 1) ** 2)) / 0.011
        fundo = np.exp(-e * e)
        borda = np.exp(-((e - 1.9) / 0.55) ** 2) + np.exp(-((e + 1.9) / 0.55) ** 2)
        trama = (0.5 + 0.5 * np.cos(x * 2 * np.pi / max(5, w * 0.011))) * np.exp(-e ** 4)
        som = dentro * (0.20 * fundo + 0.13 * trama - 0.06 * borda)
        sai[k] = linha * (1 - som[:, None] * np.array([0.75, 1.1, 1.2]))
    return Image.fromarray(sai.round().clip(0, 255).astype('uint8'))


def quadro(figura, i, corte=None, espelho=False, verde=None, meia=None, grisalho=None, mexe=None, iguais=False, pupilas=None, vermelho=None, difteria=False, fechado=False, noite=False, folga=0, largura=860):
    s = '' if i is None else open(f'{AQUI}/figuras/{figura}.svg', encoding='utf-8').read()
    abrir = lambda k: Image.open(io.BytesIO(base64.b64decode(re.findall(r'xlink:href="data:image/\w+;base64,([^"]+)"', s)[k]))).convert('RGB')
    if isinstance(i, tuple):
        # (esquerda, direita, x): metade de cada quadro, emendadas em x (fração da largura).
        esq, dir_, x = i
        im, outra = abrir(esq), abrir(dir_)
        im.paste(outra.crop((round(x * im.width), 0, im.width, im.height)), (round(x * im.width), 0))
    elif isinstance(i, list):
        a, b = (abrir(k) for k in i)
        im = Image.new('RGB', (a.width + b.width, min(a.height, b.height)))
        im.paste(a, (0, 0))
        im.paste(b, (a.width, 0))
    elif i is None:
        im = Image.open(f'{AQUI}/quadros-de-aula/{figura}.webp').convert('RGB')
    else:
        im = abrir(i)
    if mexe:
        # Depois do quanto podem vir outros quadros da mesma figura.
        nome, quanto, *outros = mexe
        im = MOVIMENTOS[nome](im, quanto, *(abrir(k) for k in outros))
    if iguais:
        im = espelhar_metade(im)
    if pupilas:
        im = mudar_pupilas(im, pupilas)
    if vermelho:
        im = avermelhar(im, *vermelho)
    if difteria:
        im = placa(im)
    if fechado:
        im = fechar_janela(im)
    if noite:
        im = escurecer(im)
    if folga:
        # Papel a mais em cima, para o que se mexe não encostar na borda.
        alto = Image.new('RGB', (im.width, im.height + folga))
        alto.paste(im.crop((0, 0, im.width, 2)).resize((im.width, folga)), (0, 0))
        alto.paste(im, (0, folga))
        im = alto
    if verde:
        im = esverdear(im, verde)
    if meia:
        im = marcar_meia(im, meia)
    if grisalho:
        im = agrisalhar(im, grisalho)
    if corte:
        im = im.crop(tuple(round(v * t) for v, t in zip(corte, (im.width, im.height) * 2)))
    if espelho:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if im.width > largura:
        im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
    m = io.BytesIO()
    im.save(m, 'PNG')
    return im.width, im.height, 'data:image/png;base64,' + base64.b64encode(m.getvalue()).decode()


if __name__ == '__main__':
    sai = os.path.join(RAIZ, 'assets/aulas')
    os.makedirs(sai, exist_ok=True)
    nunito = next(f for f in os.listdir(AQUI + '/fontes') if re.match(r'Nunito_800\w*\.ttf', f) and 'Italic' not in f)
    with tempfile.TemporaryDirectory() as t:
        # Com nomes na linha de comando, só essas imagens são refeitas (o índice sai sempre inteiro).
        quais = [n for n in FIGURAS if not sys.argv[1:] or n in sys.argv[1:] or not os.path.exists(f'{sai}/{n}.webp')]
        refazer = [[n, *quadro(*FIGURAS[n][:2], **AJUSTES.get(n, {}))] for n in quais]
        for x in refazer:
            x.append(marca_de(x[0], x[1], x[2]))
        medidas = {n: Image.open(f'{sai}/{n}.webp').size for n in FIGURAS if n not in quais} | {x[0]: x[1:3] for x in refazer}
        json.dump({'itens': refazer, 'sai': t, 'fonte': base64.b64encode(open(f'{AQUI}/fontes/{nunito}', 'rb').read()).decode()}, open(t + '/a.json', 'w'))
        open(t + '/a.js', 'w').write(JS)
        subprocess.run(['node', t + '/a.js', t + '/a.json'], check=True)
        with open(os.path.join(RAIZ, 'src/content/figurasDeAula.ts'), 'w', encoding='utf-8') as g:
            g.write('// Gerado por livro/figuras-de-aula.py: não edite à mão.\n// Quadros do livro sem nomes, para as aulas em passos, com a proporção largura/altura.\n')
            g.write('export const FIGURAS_DE_AULA: Record<string, { fonte: number; razao: number; descricao: string }> = {\n')
            for n in FIGURAS:
                w, h = medidas[n]
                if os.path.exists(f'{t}/{n}.png'):
                    Image.open(f'{t}/{n}.png').convert('RGB').save(f'{sai}/{n}.webp', 'WEBP', quality=80, method=5)
                g.write(f"  '{n}': {{ fonte: require('../../assets/aulas/{n}.webp'), razao: {w / h:.4f}, descricao: '{FIGURAS[n][2]}' }},\n")
            g.write('};\n')
    print(len(FIGURAS), 'figuras no índice,', len(refazer), 'refeitas')
