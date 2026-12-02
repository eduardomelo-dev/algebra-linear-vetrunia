"""Parte 3: sistemas lineares (Cramer), span, produto escalar, determinante, reflexão e mínimos quadrados.

Responsável: Pedro Salviano de Araújo Neto.

Na fase 9 o jogador digita (a, b) e o fragmento anda a·u + b·w: achar (a, b) é resolver um sistema 2x2.
Nas fases 11, 16 e 20 o deslocamento d = E − F é dividido em duas parcelas, com a·b = 0 ou det(a, b) ≠ 0.
No fim, uma reta é ajustada ao tempo médio por fase, resolvendo as equações normais AᵀA·β = Aᵀy.

As contas são feitas à mão com frações exatas, sem numpy.

O que foi implementado:
  produto_escalar, sao_ortogonais   a·b e o teste a·b = 0
  det                               determinante de dois vetores do plano
  cramer, alcancavel                solução de a·u + b·w = d e se ela é inteira (fase 9)
  decompor                          d = a + b com parcelas nos eixos (fases 11, 16 e 20)
  reflexao                          v − 2(v·n)n, com n unitário
  equacoes_normais, minimos_quadrados, r_quadrado
                                    reta ajustada aos dados e a qualidade do ajuste
  medias_por_fase                   prepara os tempos de dados/partidas.csv
  texto, gravar                     formatação na tela e gravação dos CSVs
  executar                          aplica tudo aos dados do jogo (chamada por main.py)

Arquivos gerados em resultados/: parte3_cramer.csv, parte3_decomposicoes.csv, parte3_reflexao.csv,
parte3_minimos_quadrados.csv e parte3_reta.csv.
"""
import csv
import math
from fractions import Fraction

Vetor = tuple[Fraction, Fraction]

FASE_COMBINACAO = 9
FASES_DECOMPOSICAO = (11, 16, 20)
TEMPO_MINIMO = 1  # segundos; abaixo disso o simulador pulou a fase


def produto_escalar(a, b):
    """a·b = aₓ·bₓ + a_y·b_y = |a||b|cos θ, em que θ é o ângulo entre a e b."""
    return a[0] * b[0] + a[1] * b[1]


def sao_ortogonais(a, b) -> bool:
    """a e b são ortogonais quando a·b = 0 (o vetor nulo é ortogonal a todos)."""
    return produto_escalar(a, b) == 0


def det(a, b):
    """det(a, b) = aₓ·b_y − a_y·bₓ.

    É a área, com sinal, do paralelogramo de lados a e b; é zero quando eles são paralelos.
    """
    return a[0] * b[1] - a[1] * b[0]


def cramer(u, w, d) -> Vetor:
    """Resolve a·u + b·w = d: a = det(d, w)/det(u, w) e b = det(u, d)/det(u, w).

    Cada incógnita troca a sua coluna por d no numerador. As frações mantêm a resposta exata.
    Exemplo: cramer((1, 1), (−1, 1), (3, 1)) = (2, −1). Dá ValueError se det(u, w) = 0.
    """
    D = det(u, w)
    if D == 0:
        raise ValueError("det(u, w) = 0: u e w são paralelos e não há solução única")
    return (Fraction(det(d, w)) / D, Fraction(det(u, d)) / D)


def alcancavel(u, w, d) -> bool:
    """Diz se d = a·u + b·w com a e b inteiros (os únicos que o jogador consegue digitar).

    Como det(u, w) ≠ 0, u e w geram todo o plano com a e b reais; com inteiros, só parte dos pontos.
    Na fase 9, d é alcançável quando dₓ + d_y é par.
    """
    return all(c.denominator == 1 for c in cramer(u, w, d))


def decompor(d) -> tuple:
    """Divide d = a + b com a = (dₓ, 0) e b = (0, d_y), conferindo a·b = 0 e det(a, b) ≠ 0.

    Aqui det(a, b) = dₓ·d_y, então dá ValueError quando d está sobre um dos eixos.
    """
    a, b = (d[0], 0), (0, d[1])
    if not sao_ortogonais(a, b):
        raise ValueError("as parcelas não são ortogonais")
    if det(a, b) == 0:
        raise ValueError("det(a, b) = 0: d está sobre um dos eixos e uma parcela é nula")
    return a, b


def reflexao(v, n) -> tuple:
    """Reflete v na reta perpendicular a n: v − 2(v·n)n, com n unitário.

    (v·n)n é a projeção de v em n: tirá-la uma vez leva v até a reta; duas vezes, ao outro lado.
    Exemplo: reflexao((3, −2), (0, 1)) = (3, 2). Dá ValueError se n não for unitário.
    """
    if not math.isclose(produto_escalar(n, n), 1):
        raise ValueError("n precisa ser unitário (n·n = 1)")
    k = 2 * produto_escalar(v, n)
    return (v[0] - k * n[0], v[1] - k * n[1])


def equacoes_normais(xs, ys) -> tuple:
    """AᵀA e Aᵀy para A com linhas (1, xᵢ): [[n, Σx], [Σx, Σx²]] e (Σy, Σxy).

    Elas dizem que o resíduo é ortogonal às colunas de A: Aᵀ(y − Aβ) = 0, isto é, AᵀAβ = Aᵀy.
    """
    if len(xs) != len(ys):
        raise ValueError("xs e ys precisam ter o mesmo tamanho")
    sx = sum(xs)
    AtA = [[len(xs), sx], [sx, sum(x * x for x in xs)]]
    Aty = (sum(ys), sum(x * y for x, y in zip(xs, ys)))
    return AtA, Aty


def minimos_quadrados(xs, ys) -> Vetor:
    """Reta y = β₀ + β₁x: devolve (β₀, β₁), solução de AᵀA·β = Aᵀy por Cramer.

    Aβ é a projeção ortogonal de y no plano gerado pelas colunas de A, ou seja, o ponto desse plano
    mais próximo de y. Dá ValueError se todos os x forem iguais (AᵀA singular).
    """
    AtA, Aty = equacoes_normais(xs, ys)
    coluna0, coluna1 = (AtA[0][0], AtA[1][0]), (AtA[0][1], AtA[1][1])
    return cramer(coluna0, coluna1, Aty)


def r_quadrado(xs, ys, b0, b1):
    """R² = 1 − Σ(y − ŷ)²/Σ(y − ȳ)²: fração da variação de y explicada pela reta.

    Supõe que os y não são todos iguais (senão o denominador é zero).
    """
    media = sum(ys) / Fraction(len(ys))
    sq_residuos = sum((y - (b0 + b1 * x)) ** 2 for x, y in zip(xs, ys))
    sq_total = sum((y - media) ** 2 for y in ys)
    return 1 - sq_residuos / sq_total


def medias_por_fase(partidas: list[dict]) -> tuple[list[int], list[Fraction], list[int]]:
    """Fases, tempo médio de cada uma e nº de registros, ignorando tempos menores que 1 s.

    Fraction(str(t)) lê o decimal exato do CSV; Fraction(t) traria o arredondamento do float.
    """
    tempos = {}
    for p in partidas:
        if p["tempo_s"] >= TEMPO_MINIMO:
            tempos.setdefault(p["fase"], []).append(Fraction(str(p["tempo_s"])))
    fases = sorted(tempos)
    return fases, [sum(tempos[f]) / len(tempos[f]) for f in fases], [len(tempos[f]) for f in fases]


def texto(v) -> str:
    """Escreve o vetor como (x, y)."""
    return "(" + ", ".join(str(c) for c in v) + ")"


def gravar(caminho, linhas: list[dict]) -> None:
    """Grava as linhas em CSV; o cabeçalho são as chaves da primeira linha."""
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)


def executar(dados: dict, pasta_resultados) -> None:
    """Resolve as fases 9, 11, 16 e 20, mostra uma reflexão e ajusta a reta dos tempos.

    Mostra o passo a passo na tela e grava as tabelas parte3_*.csv em pasta_resultados.
    A reta usa as médias das fases, todas com o mesmo peso, e não os registros um a um.
    """
    from dados_jogo import carregar_partidas, pares

    todos = [{**p, "d": (p["E"][0] - p["F"][0], p["E"][1] - p["F"][1])} for p in pares(dados)]
    u, w = tuple(dados["regras"]["combinacao"]["u"]), tuple(dados["regras"]["combinacao"]["w"])

    # fase 9: combinação linear por Cramer
    print(f"Fase {FASE_COMBINACAO}: a·u + b·w = d, com u = {texto(u)}, w = {texto(w)} e det(u, w) = {det(u, w)}")
    linhas = []
    for p in todos:
        if p["fase"] != FASE_COMBINACAO:
            continue
        d = p["d"]
        a, b = cramer(u, w, d)
        volta = (a * u[0] + b * w[0], a * u[1] + b * w[1])
        linhas.append({"fase": p["fase"], "fragmento": p["id"], "d": texto(d), "det_d_w": det(d, w),
                       "det_u_d": det(u, d), "a": a, "b": b, "alcancavel": alcancavel(u, w, d),
                       "confere": volta == d})
        print(f"  {p['id']}: d = {texto(d):<9} a = {det(d, w)}/{det(u, w)} = {a}   "
              f"b = {det(u, d)}/{det(u, w)} = {b}   confere: {volta == d}")
    gravar(pasta_resultados / "parte3_cramer.csv", linhas)

    # fases 11, 16 e 20: parcelas ortogonais e linearmente independentes
    print("\nDecomposição d = a + b nas fases 11, 16 e 20:")
    linhas = []
    for p in todos:
        if p["fase"] not in FASES_DECOMPOSICAO:
            continue
        a, b = decompor(p["d"])
        linhas.append({"fase": p["fase"], "fragmento": p["id"], "regra": p["regra"], "d": texto(p["d"]),
                       "a": texto(a), "b": texto(b), "a_escalar_b": produto_escalar(a, b), "det_a_b": det(a, b)})
        print(f"  {p['fase']}{p['id']}: d = {texto(p['d']):<8} a = {texto(a):<8} b = {texto(b):<8} "
              f"a·b = {produto_escalar(a, b)}   det(a, b) = {det(a, b)}")
    gravar(pasta_resultados / "parte3_decomposicoes.csv", linhas)
    ok = sum(l["a_escalar_b"] == 0 and l["det_a_b"] != 0 for l in linhas)
    print(f"  a·b = 0 e det(a, b) ≠ 0 em {ok}/{len(linhas)} fragmentos")

    # reflexão
    v, n = (3, -2), (0, 1)
    vn = produto_escalar(v, n)
    print(f"\nReflexão de v = {texto(v)} com n = {texto(n)}: v·n = {vn}, "
          f"v − 2(v·n)n = {texto(v)} − ({2 * vn})·{texto(n)} = {texto(reflexao(v, n))}")
    gravar(pasta_resultados / "parte3_reflexao.csv",
           [{"v": texto(v), "n": texto(n), "v_escalar_n": vn, "reflexo": texto(reflexao(v, n))}])

    # mínimos quadrados
    fases, medias, quantos = medias_por_fase(carregar_partidas())
    AtA, Aty = equacoes_normais(fases, medias)
    b0, b1 = minimos_quadrados(fases, medias)
    r2 = r_quadrado(fases, medias, b0, b1)
    (m, sx), (_, sxx) = AtA
    D = m * sxx - sx * sx
    print(f"\nMínimos quadrados: {sum(quantos)} registros válidos (≥ {TEMPO_MINIMO} s) em {len(fases)} fases")
    print(f"  x = fase: {fases}")
    print(f"  y = tempo médio (s): {[round(float(y), 2) for y in medias]}")
    print(f"  AᵀA = [{m} {sx}; {sx} {sxx}]   Aᵀy = ({float(Aty[0]):.2f}; {float(Aty[1]):.2f})")
    print(f"  det(AᵀA) = {m}·{sxx} − {sx}² = {D}")
    print(f"  β₀ = ({float(Aty[0]):.2f}·{sxx} − {sx}·{float(Aty[1]):.2f})/{D} = {float(b0):.2f}")
    print(f"  β₁ = ({m}·{float(Aty[1]):.2f} − {sx}·{float(Aty[0]):.2f})/{D} = {float(b1):.2f}")
    print(f"  reta: tempo ≈ {float(b0):.2f} + {float(b1):.2f}·fase   R² = {float(r2):.2f}")
    gravar(pasta_resultados / "parte3_minimos_quadrados.csv",
           [{"fase": f, "registros": q, "tempo_medio_s": f"{float(y):.4f}", "previsto_s": f"{float(b0 + b1 * f):.4f}",
             "residuo_s": f"{float(y - b0 - b1 * f):.4f}"} for f, q, y in zip(fases, quantos, medias)])
    gravar(pasta_resultados / "parte3_reta.csv",
           [{"registros": sum(quantos), "fases": len(fases), "beta0": f"{float(b0):.4f}",
             "beta1": f"{float(b1):.4f}", "r2": f"{float(r2):.4f}"}])
    print("Tabelas completas em parte3_*.csv")
