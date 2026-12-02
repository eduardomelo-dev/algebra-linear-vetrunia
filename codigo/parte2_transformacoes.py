"""Parte 2: transformações lineares do Traçador como matrizes 2x2, suas inversas e determinantes.

Responsável: Eduardo de Melo Campêlo.

Em algumas fases, o Traçador aplica uma transformação T ao vetor u que o jogador digita, e o fragmento
anda T·u. Para levar o fragmento de F até E, o jogador precisa digitar u = T⁻¹·d, com d = E − F.

As contas são feitas à mão (multiplicação, determinante e inversa 2x2 com frações exatas), sem
numpy.linalg, para mostrar a matemática. Matrizes são listas de linhas: [[a, b], [c, d]].
"""
from fractions import Fraction

Matriz = list[list[Fraction]]
Vetor = tuple[Fraction, Fraction]


def matriz(a, b, c, d) -> Matriz:
    """Monta a matriz 2x2 [a b; c d] com frações exatas (sem erro de arredondamento)."""
    return [[Fraction(a), Fraction(b)], [Fraction(c), Fraction(d)]]


# Matrizes das regras do Traçador (colunas = imagens de î = (1, 0) e ĵ = (0, 1))
ESCALAR = matriz(2, 0, 0, 2)          # fase 8: k·v com k = 2, isto é, 2I
ROTACAO = matriz(0, -1, 1, 0)         # fases 14 e 19: rotação de 90° anti-horária, R·(x, y) = (−y, x)
REFLEXAO = matriz(-1, 0, 0, 1)        # fases 15 e 17: reflexão no eixo y, T·(x, y) = (−x, y)
COMBINACAO = matriz(1, -1, 1, 1)      # fase 9: colunas u = (1, 1) e w = (−1, 1); (a, b) ↦ a·u + b·w

REGRAS = {"escalar": ESCALAR, "rotacao": ROTACAO, "reflexao": REFLEXAO, "combinacao": COMBINACAO}


def multiplicar(M: Matriz, v) -> Vetor:
    """M·v = (m11·x + m12·y, m21·x + m22·y)."""
    x, y = Fraction(v[0]), Fraction(v[1])
    return (M[0][0] * x + M[0][1] * y, M[1][0] * x + M[1][1] * y)


def det2(M: Matriz) -> Fraction:
    """det [[a, b], [c, d]] = a·d − b·c."""
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def inversa2(M: Matriz) -> Matriz:
    """M⁻¹ = (1/det M)·[[d, −b], [−c, a]]; só existe se det M ≠ 0."""
    D = det2(M)
    if D == 0:
        raise ValueError("matriz singular (det = 0): não tem inversa")
    return [[M[1][1] / D, -M[0][1] / D], [-M[1][0] / D, M[0][0] / D]]


def compor(A: Matriz, B: Matriz) -> Matriz:
    """Produto A·B (aplicar B e depois A)."""
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def entrada_para(regra: str, d) -> Vetor:
    """Vetor que o jogador precisa digitar para que T·u = d: u = T⁻¹·d."""
    return multiplicar(inversa2(REGRAS[regra]), d)


def texto(v) -> str:
    """(x, y) com frações quando preciso: (3/2, −1)."""
    return "(" + ", ".join(str(Fraction(c)) for c in v) + ")"


def texto_matriz(M: Matriz) -> str:
    """Escreve a matriz como [a b; c d] para mostrar na saída."""
    return "[" + "; ".join(" ".join(str(c) for c in linha) for linha in M) + "]"


def executar(dados: dict, pasta_resultados) -> None:
    """Resolve todas as fases com regra linear e confere T·(T⁻¹·d) = d."""
    import csv
    from dados_jogo import pares

    print("Matrizes das regras e seus determinantes:")
    for nome, M in REGRAS.items():
        print(f"  {nome:<11} M = {texto_matriz(M):<16} det M = {det2(M)}   M⁻¹ = {texto_matriz(inversa2(M))}")
    print(f"  R·R = {texto_matriz(compor(ROTACAO, ROTACAO))} (girar 90° duas vezes = girar 180° = −I)")
    print(f"  T·T = {texto_matriz(compor(REFLEXAO, REFLEXAO))} (refletir duas vezes volta ao início = I)")

    linhas = []
    for p in pares(dados):
        if p["regra"] not in REGRAS:
            continue
        d = (p["E"][0] - p["F"][0], p["E"][1] - p["F"][1])
        u = entrada_para(p["regra"], d)
        volta = multiplicar(REGRAS[p["regra"]], u)
        inteira = all(c.denominator == 1 for c in u)
        linhas.append({"fase": p["fase"], "fragmento": p["id"], "regra": p["regra"], "d": texto(d),
                       "entrada_u": texto(u), "T_u": texto(volta), "confere": volta == d,
                       "entrada_inteira": inteira})

    saida = pasta_resultados / "parte2_transformacoes.csv"
    with open(saida, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)

    ok = sum(l["confere"] for l in linhas)
    inteiras = sum(l["entrada_inteira"] for l in linhas)
    print(f"\n{len(linhas)} fragmentos com regra linear: T·(T⁻¹·d) = d em {ok}/{len(linhas)}; "
          f"entrada inteira (digitável no jogo) em {inteiras}/{len(linhas)}")
    por_regra = {}
    for l in linhas:
        por_regra.setdefault(l["regra"], []).append(l)
    for regra, ls in por_regra.items():
        print(f"  {regra:<11} {len(ls)} fragmentos, ex.: fase {ls[0]['fase']}{ls[0]['fragmento']}: "
              f"d = {ls[0]['d']} → digitar u = {ls[0]['entrada_u']}")

    # exemplo passo a passo para o artigo: fase 14, rotação
    ex = next(l for l in linhas if l["regra"] == "rotacao")
    print(f"\nPasso a passo (fase {ex['fase']}, fragmento {ex['fragmento']}): d = E − F = {ex['d']}")
    print("  R⁻¹ = (1/det R)·[0 1; −1 0] = [0 1; −1 0], pois det R = 0·0 − (−1)·1 = 1")
    print(f"  u = R⁻¹·d = {ex['entrada_u']}   e conferindo: R·u = {ex['T_u']}")
    print(f"Tabela completa em {saida.name}")
