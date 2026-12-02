"""Leitura dos dados reais do jogo (dados/fases.json e dados/partidas.csv).

Usado pelas três partes do projeto. Coordenadas no plano cartesiano do jogo:
origem no canto inferior esquerdo, y para cima, 1 unidade = 1 bloco.
"""
import csv
import json
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DADOS = RAIZ / "dados"
RESULTADOS = RAIZ / "resultados"


def carregar_fases() -> dict:
    """Devolve o conteúdo de dados/fases.json (regras e as 20 fases)."""
    return json.loads((DADOS / "fases.json").read_text(encoding="utf-8"))


def pares(dados: dict | None = None) -> list[dict]:
    """Lista plana de pares fragmento/encaixe: fase, regra, id, F = (x, y), E = (x, y)."""
    dados = dados or carregar_fases()
    saida = []
    for f in dados["fases"]:
        for frag in f["fragmentos"]:
            saida.append({"fase": f["fase"], "regra": f["regra"], "tema": f["tema"], "id": frag["id"],
                          "F": tuple(frag["F"]), "E": tuple(frag["E"])})
    return saida


def carregar_partidas() -> list[dict]:
    """Linhas de dados/partidas.csv: partida, fase, tempo_s, estrelas."""
    with open(DADOS / "partidas.csv", encoding="utf-8") as f:
        return [{"partida": r["partida"], "fase": int(r["fase"]), "tempo_s": float(r["tempo_s"]),
                 "estrelas": int(r["estrelas"])} for r in csv.DictReader(f)]


if __name__ == "__main__":
    d = carregar_fases()
    ps = pares(d)
    print(f"{len(d['fases'])} fases, {len(ps)} pares fragmento/encaixe, {len(carregar_partidas())} registros de partidas")
    print("exemplo:", ps[0])
