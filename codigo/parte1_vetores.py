"""Parte 1: vetor deslocamento, norma, ângulo e vetor unitário dos 60 pares fragmento/encaixe.

Responsável: Antônio Batista de Araújo Neto.

Em cada fase do Vetrúnia, um fragmento de ponte está no ponto F e precisa chegar ao encaixe E.
O vetor que leva F até E é o deslocamento v = E − F. Para cada um dos 60 pares calculamos:

  - a norma (comprimento)   |v| = √(x² + y²), em forma exata e em decimal;
  - o ângulo de v com o eixo x positivo, de 0° a 360°, medido no sentido anti-horário;
  - o vetor unitário        û = v / |v|, que tem a direção de v e norma 1.

As contas são feitas à mão (só `math` da biblioteca padrão, sem numpy), para mostrar a matemática.
Vetores e pontos são tuplas (x, y) no plano cartesiano do jogo: origem no canto inferior esquerdo, y para cima.
"""
import math


def deslocamento(F, E) -> tuple:
    """v = E − F = (xE − xF, yE − yF): o vetor que leva o ponto F até o ponto E."""
    return (E[0] - F[0], E[1] - F[1])


def norma(v) -> float:
    """|v| = √(x² + y²) (teorema de Pitágoras: v é a hipotenusa do triângulo de catetos |x| e |y|)."""
    return math.sqrt(v[0] ** 2 + v[1] ** 2)


def norma_exata(v) -> str:
    """Norma em forma exata, como texto: "5" se x² + y² é quadrado perfeito, senão "√37" (radicando x² + y²)."""
    soma = v[0] ** 2 + v[1] ** 2
    raiz = math.isqrt(soma)          # raiz inteira (arredondada para baixo), sem erro de ponto flutuante
    if raiz * raiz == soma:
        return str(raiz)
    return f"√{soma}"


def angulo_graus(v) -> float:
    """Ângulo de v com o eixo x positivo, de 0 (inclusive) a 360 (exclusive) graus, anti-horário.

    atan2(y, x) já olha o sinal de x e de y, então acerta o quadrante, mas devolve de −180° a 180°.
    Quando o resultado é negativo (vetor apontando para baixo), somamos 360°.
    O vetor nulo não tem direção, então não tem ângulo.
    """
    if v[0] == 0 and v[1] == 0:
        raise ValueError("o vetor nulo não tem ângulo")
    graus = math.degrees(math.atan2(v[1], v[0]))
    return graus + 360 if graus < 0 else graus


def unitario(v) -> tuple:
    """û = v / |v| = (x/|v|, y/|v|): mesma direção e sentido de v, comprimento 1. Erro se v for nulo."""
    n = norma(v)
    if n == 0:
        raise ValueError("o vetor nulo não tem vetor unitário (divisão por zero)")
    return (v[0] / n, v[1] / n)


def br(numero: float, casas: int = 2) -> str:
    """Número no formato brasileiro, com vírgula decimal: 5,39."""
    return f"{numero:.{casas}f}".replace(".", ",")


def executar(dados: dict, pasta_resultados) -> None:
    """Calcula v, |v|, ângulo e û dos 60 pares, grava resultados/parte1_vetores.csv e mostra o resumo."""
    import csv
    from dados_jogo import pares

    todos = pares(dados)
    linhas = []
    for p in todos:
        v = deslocamento(p["F"], p["E"])
        u = unitario(v)
        linhas.append({
            "fase": p["fase"], "fragmento": p["id"],
            "F": f"({p['F'][0]}, {p['F'][1]})", "E": f"({p['E'][0]}, {p['E'][1]})",
            "v": f"({v[0]}, {v[1]})",
            "norma_exata": norma_exata(v), "norma": f"{norma(v):.4f}",
            "angulo_graus": f"{angulo_graus(v):.2f}",
            "unitario": f"({u[0]:.4f}, {u[1]:.4f})",
            # valores numéricos (não vão para o CSV) usados no resumo
            "_v": v, "_norma": norma(v), "_angulo": angulo_graus(v),
        })

    saida = pasta_resultados / "parte1_vetores.csv"
    colunas = [c for c in linhas[0] if not c.startswith("_")]
    with open(saida, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=colunas, extrasaction="ignore")
        w.writeheader()
        w.writerows(linhas)

    def rotulo(l):
        return f"fase {l['fase']} {l['fragmento']}"

    maior = max(linhas, key=lambda l: l["_norma"])
    menor = min(linhas, key=lambda l: l["_norma"])
    media = sum(l["_norma"] for l in linhas) / len(linhas)
    inteiras = sum(l["norma_exata"].isdigit() for l in linhas)
    para_baixo = sum(l["_v"][1] < 0 for l in linhas)
    quarto_quadrante = sum(270 <= l["_angulo"] < 360 for l in linhas)

    # várias fases repetem o mesmo deslocamento; max/min devolvem o primeiro par, então contamos os empates
    empate_maior = sum(l["norma_exata"] == maior["norma_exata"] for l in linhas) - 1
    empate_menor = sum(l["norma_exata"] == menor["norma_exata"] for l in linhas) - 1

    print(f"{len(linhas)} deslocamentos v = E − F calculados.")
    print(f"  maior norma: |v| = {maior['norma_exata']} ≈ {br(maior['_norma'])}  em v = {maior['v']}, {rotulo(maior)}"
          f"  (+{empate_maior} pares com a mesma norma)")
    print(f"  menor norma: |v| = {menor['norma_exata']} ≈ {br(menor['_norma'])}  em v = {menor['v']}, {rotulo(menor)}"
          f"  (+{empate_menor} pares com a mesma norma)")
    print(f"  norma média: {br(media)}")
    print(f"  normas inteiras: {inteiras} de {len(linhas)}")
    print(f"  deslocamentos para baixo (y < 0): {para_baixo} de {len(linhas)}")
    print(f"  ângulos entre 270° e 360°: {quarto_quadrante} de {len(linhas)}")

    # passo a passo para o artigo: a primeira fase
    ex = linhas[0]
    F, E = todos[0]["F"], todos[0]["E"]
    v, n, ang = ex["_v"], ex["_norma"], ex["_angulo"]
    u = unitario(v)
    print(f"\nPasso a passo (fase {ex['fase']}, fragmento {ex['fragmento']}):")
    print(f"  F = ({F[0]}, {F[1]}),  E = ({E[0]}, {E[1]})")
    print(f"  v = E − F = ({E[0]} − {F[0]}, {E[1]} − {F[1]}) = {ex['v']}")
    print(f"  |v| = √({v[0]}² + {v[1]}²) = √{v[0] ** 2 + v[1] ** 2} ≈ {br(n)}")
    print(f"  θ = atan2({v[1]}, {v[0]}) ≈ {br(ang, 1)}°")
    print(f"  û = v / |v| ≈ ({br(u[0], 3)}; {br(u[1], 3)})")
    print(f"Tabela completa em {saida.name}")
