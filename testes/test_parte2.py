"""Testes da Parte 2 com valores conferidos à mão. Uso: python testes/test_parte2.py"""
import pathlib
import sys
from fractions import Fraction

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "codigo"))

from parte2_transformacoes import (COMBINACAO, ESCALAR, REFLEXAO, ROTACAO, compor, det2,  # noqa: E402
                                   entrada_para, inversa2, matriz, multiplicar)


def teste() -> None:
    # determinantes: rotação preserva área e orientação, reflexão inverte a orientação, 2I quadruplica a área
    assert det2(ROTACAO) == 1
    assert det2(REFLEXAO) == -1
    assert det2(ESCALAR) == 4
    assert det2(COMBINACAO) == 2

    # inversas
    assert inversa2(ROTACAO) == matriz(0, 1, -1, 0)              # R⁻¹ = Rᵀ
    assert inversa2(REFLEXAO) == REFLEXAO                         # a reflexão é a própria inversa
    assert inversa2(ESCALAR) == matriz(Fraction(1, 2), 0, 0, Fraction(1, 2))
    assert compor(ROTACAO, inversa2(ROTACAO)) == matriz(1, 0, 0, 1)
    assert compor(ROTACAO, ROTACAO) == matriz(-1, 0, 0, -1)

    # exemplos calculados à mão
    assert multiplicar(ROTACAO, (3, 1)) == (-1, 3)
    assert entrada_para("rotacao", (3, -2)) == (-2, -3)            # R·(−2, −3) = (3, −2)
    assert entrada_para("escalar", (6, 4)) == (3, 2)
    assert entrada_para("reflexao", (5, -6)) == (-5, -6)
    assert entrada_para("combinacao", (3, 1)) == (2, -1)           # 2·(1, 1) − 1·(−1, 1) = (3, 1)
    assert entrada_para("combinacao", (2, 1)) == (Fraction(3, 2), Fraction(-1, 2))  # fora do span inteiro

    try:
        inversa2(matriz(3, 6, 1, 2))
        raise AssertionError("matriz singular deveria falhar")
    except ValueError:
        pass
    print("Parte 2: todos os testes passaram.")


if __name__ == "__main__":
    teste()
