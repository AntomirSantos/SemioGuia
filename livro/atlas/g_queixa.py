"""Da queixa ao exame: o homem de frente e de costas."""
from elenco import *
v = sys.argv[1]; p = paciente(3 if ESC >= 1 else 2); de_pe(p, .22); S = cena_(400, 1000, (0, -10, 862), 0 if v == 'f' else 180, 0, 720); ele(S, p, ('short',)); S.pinta(luz=LZ_, amostras=16); S.salva('queixa-' + v, reduz=int(400 * ESC))
anota('queixa-' + v, ombroR=p.junta('braco.R'), ombroL=p.junta('braco.L'), joelhoR=p.junta('perna.R'), joelhoL=p.junta('perna.L'))
