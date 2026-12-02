"""Testes da Parte 1 com valores conferidos à mão. Uso: python testes/test_parte1.py"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "codigo"))

from dados_jogo import pares  # noqa: E402
from parte1_vetores import angulo_graus, deslocamento, norma, norma_exata, unitario  # noqa: E402


def perto(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol


def teste() -> None:
    todos = pares()
    assert len(todos) == 60                                        # 20 fases, 60 pares fragmento/encaixe

    # fase 1: F = (64, 2), E = (66, 7)  →  v = (2, 5), |v|² = 4 + 25 = 29
    f1 = next(p for p in todos if p["fase"] == 1 and p["id"] == "A")
    assert f1["F"] == (64, 2) and f1["E"] == (66, 7)
    v = deslocamento(f1["F"], f1["E"])
    assert v == (2, 5)
    assert norma_exata(v) == "√29"
    assert perto(norma(v), math.sqrt(29))
    assert perto(round(norma(v), 2), 5.39)
    assert perto(round(angulo_graus(v), 1), 68.2)                  # atan(5/2) ≈ 68,2°

    # fase 7, fragmento A: F = (238, 15), E = (237, 9)  →  v = (−1, −6), |v|² = 1 + 36 = 37
    f7 = next(p for p in todos if p["fase"] == 7 and p["id"] == "A")
    assert f7["F"] == (238, 15) and f7["E"] == (237, 9)
    v = deslocamento(f7["F"], f7["E"])
    assert v == (-1, -6)
    assert norma_exata(v) == "√37"
    assert perto(round(angulo_graus(v), 1), 260.5)                 # 180° + atan(6/1) = 180° + 80,54°

    # fase 4, fragmento A: v = (−3, −5), |v|² = 9 + 25 = 34, θ = 180° + atan(5/3) ≈ 239,04°
    f4 = next(p for p in todos if p["fase"] == 4 and p["id"] == "A")
    v = deslocamento(f4["F"], f4["E"])
    assert v == (-3, -5)
    assert norma_exata(v) == "√34"
    assert perto(round(norma(v), 2), 5.83)
    assert perto(round(angulo_graus(v), 2), 239.04)

    # v = (3, 4): triângulo 3-4-5
    v = (3, 4)
    assert norma_exata(v) == "5"
    assert perto(norma(v), 5)
    assert perto(round(angulo_graus(v), 2), 53.13)                 # atan(4/3)
    u = unitario(v)
    assert perto(u[0], 0.6) and perto(u[1], 0.8)
    assert perto(norma(u), 1)                                      # unitário tem norma 1

    # ângulos nos eixos e nos quatro quadrantes (sempre entre 0° e 360°)
    assert angulo_graus((1, 0)) == 0
    assert angulo_graus((0, 1)) == 90
    assert angulo_graus((-1, 0)) == 180
    assert angulo_graus((0, -1)) == 270
    assert perto(angulo_graus((-1, 1)), 135)                       # 2º quadrante
    assert perto(angulo_graus((-1, -1)), 225)                      # 3º quadrante
    assert perto(angulo_graus((1, -1)), 315)                       # 4º quadrante
    assert all(0 <= angulo_graus(deslocamento(p["F"], p["E"])) < 360 for p in todos if p["F"] != p["E"])

    # vetor nulo: não tem unitário nem ângulo
    for funcao in (unitario, angulo_graus):
        try:
            funcao((0, 0))
            raise AssertionError("vetor nulo deveria falhar")
        except ValueError:
            pass
    assert norma_exata((0, 0)) == "0"

    print("Parte 1: todos os testes passaram.")


if __name__ == "__main__":
    teste()
