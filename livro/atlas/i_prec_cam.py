"""Câmera por cima da maca (a mesma de i_prec, para importar sem desenhar nada)."""
from elenco import *


def de_cima(W, H, c, larg, tomba=14.):
    """cabeça do paciente no alto da imagem; tomba: quanto a câmera vai para o lado direito dele (graus)"""
    e = np.radians(tomba); return Palco(int(W * ESC), int(H * ESC), G(c, float), G([0, np.cos(e), np.sin(e)]), G([-1., 0, 0]), larg)
