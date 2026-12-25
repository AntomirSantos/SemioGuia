"""Diapasão com a base do cabo num ponto (57, 196)."""
from poses import *
un = lambda v: G(v, float) / np.linalg.norm(v); K = .74


def garfo(base, d, n):
    """diapasão de 512 Hz (sem pesos) com a base do cabo em 'base' e as hastes para o lado de d; n: face larga. Devolve as peças e o meio do cabo"""
    from objetos import quadro, cano, corda, cilindro
    R = quadro(d, n); a = G(base, float) + R[:, 0] * 122. * K; t = np.linspace(0, np.pi, 18); u = [a + K * R @ G([112, 12, 0])] + [a + K * R @ G([-22 - 12 * np.sin(x), 12 * np.cos(x), 0]) for x in t] + [a + K * R @ G([112, -12, 0])]
    return [('metal', cano(corda(u), 4.4 * K, n=160, lados=12)), cilindro(a - R[:, 0] * 33 * K, -R[:, 0], 82 * K, 3.8 * K, 'metal'), cilindro(a - R[:, 0] * 114 * K, -R[:, 0], 8 * K, 9 * K, 'metal')], G(base, float) + un(d) * 50. * K
