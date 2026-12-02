"""Testes da Parte 3 com valores conferidos à mão. Uso: python testes/test_parte3.py

Cobre produto escalar, determinante, Cramer (com a fase 9), decomposição, reflexão, mínimos quadrados
(com o resíduo ortogonal às colunas de A), o filtro de 1 s e as entradas que devem dar ValueError.
"""
import pathlib
import sys
from fractions import Fraction

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "codigo"))

from parte3_sistemas import (alcancavel, cramer, decompor, det, equacoes_normais, medias_por_fase,  # noqa: E402
                             minimos_quadrados, produto_escalar, r_quadrado, reflexao, sao_ortogonais)


def deve_falhar(funcao, *args) -> None:
    """Confere que funcao(*args) dá ValueError."""
    try:
        funcao(*args)
    except ValueError:
        return
    raise AssertionError(f"{funcao.__name__}{args} deveria falhar")


def teste() -> None:
    """Roda todas as conferências; para no primeiro assert que falhar."""
    u, w = (1, 1), (-1, 1)

    # produto escalar e determinante
    assert produto_escalar((2, 1), (-1, 2)) == 0
    assert sao_ortogonais((2, 1), (-1, 2))
    assert not sao_ortogonais((1, 1), (1, 0))
    assert det((3, 1), (6, 2)) == 0                                # paralelos
    assert det(u, w) == 2

    # Cramer
    assert cramer(u, w, (3, 1)) == (2, -1)                         # 2·(1, 1) − 1·(−1, 1) = (3, 1)
    assert cramer(u, w, (2, 1)) == (Fraction(3, 2), Fraction(-1, 2))
    assert alcancavel(u, w, (3, 1))
    assert not alcancavel(u, w, (2, 1))
    deve_falhar(cramer, (3, 1), (6, 2), (1, 1))

    # fase 9: A, B e D
    assert cramer(u, w, (-2, -8)) == (-5, -3)
    assert cramer(u, w, (-1, -7)) == (-4, -3)
    assert cramer(u, w, (6, -8)) == (-1, -7)

    # decomposição
    assert decompor((3, -6)) == ((3, 0), (0, -6))                  # a·b = 0 e det = −18
    deve_falhar(decompor, (0, 5))                                  # parcela nula: det = 0

    # reflexão
    assert reflexao((3, -2), (0, 1)) == (3, 2)
    assert reflexao((5, -6), (1, 0)) == (-5, -6)                   # igual à reflexão no eixo y da Parte 2
    assert reflexao(reflexao((3, -2), (0, 1)), (0, 1)) == (3, -2)  # refletir duas vezes volta ao início
    deve_falhar(reflexao, (3, -2), (0, 2))                         # n não unitário

    # mínimos quadrados
    xs, ys = [1, 2, 3], [2, 4, 6]
    assert equacoes_normais(xs, ys) == ([[3, 6], [6, 14]], (12, 28))
    assert minimos_quadrados(xs, ys) == (0, 2)
    assert r_quadrado(xs, ys, 0, 2) == 1                           # reta passa por todos os pontos

    # (1, 1), (2, 2), (3, 2): o resíduo é ortogonal às colunas de A, (1, 1, 1) e (1, 2, 3)
    xs, ys = [1, 2, 3], [1, 2, 2]
    b0, b1 = minimos_quadrados(xs, ys)
    assert (b0, b1) == (Fraction(2, 3), Fraction(1, 2))
    r = [y - b0 - b1 * x for x, y in zip(xs, ys)]
    assert sum(r) == 0 and sum(x * ri for x, ri in zip(xs, r)) == 0
    deve_falhar(minimos_quadrados, [2, 2], [1, 3])                 # um só x: AᵀA singular
    deve_falhar(minimos_quadrados, [1, 2], [1])

    # tempos menores que 1 s ficam fora; 1 s entra
    partidas = [{"fase": 1, "tempo_s": t} for t in (0.02, 1.0, 3.0)]
    assert medias_por_fase(partidas) == ([1], [2], [2])
    print("Parte 3: todos os testes passaram.")


if __name__ == "__main__":
    teste()
