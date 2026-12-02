"""Extrai os dados reais do jogo Vetrúnia para dados/.

Lê, do repositório do jogo (https://github.com/eduardomelo-dev/vetrunia):
  - data/levels/level_NN.txt  : mapa de cada fase (A B D E = fragmentos, a b d e = encaixes)
  - scenes/levels/level_NN.tscn: regra do Traçador da fase (tracer_rule) e, na fase 1, as posições
  - scripts/managers/game.gd   : nome e tema de cada fase
  - partidas do jogador simulado (sim_*.cfg, na pasta de dados do jogo): tempo e estrelas por fase

Coordenadas: plano cartesiano do jogo, origem no canto inferior esquerdo, y para cima, 1 unidade = 1 bloco.
A posição de um fragmento ou encaixe é o bloco mais à esquerda dele.

Uso:  python codigo/extrair_dados_do_jogo.py <pasta do jogo> [<pasta com sim_*.cfg>]
"""
import csv
import json
import pathlib
import re
import sys

LETRAS = "ABDE"


def blocos(mapa: pathlib.Path) -> tuple[int, dict[str, list[tuple[int, int]]]]:
    """Lê o mapa em texto e devolve a altura e os blocos (x, y) de cada letra, já com y para cima."""
    linhas = mapa.read_text(encoding="utf-8").splitlines()
    altura = len(linhas)
    achados: dict[str, list[tuple[int, int]]] = {}
    for linha_i, linha in enumerate(linhas):
        for coluna, ch in enumerate(linha):
            if ch.upper() in LETRAS and ch.isalpha():
                achados.setdefault(ch, []).append((coluna, altura - 1 - linha_i))
    return altura, achados


def fase_1(jogo: pathlib.Path) -> list[dict]:
    """A fase 1 é montada à mão na cena: posições em pixels (16 px por bloco, y para baixo)."""
    cena = (jogo / "scenes/levels/level_01.tscn").read_text(encoding="utf-8")
    pos = re.findall(r"position = Vector2\(([-\d.]+), ([-\d.]+)\)", cena)
    frag = tuple(int(float(v)) // 16 for v in pos[0])
    enc = tuple(int(float(v)) // 16 for v in pos[1])
    altura = 23
    F = [frag[0], altura - 1 - frag[1]]
    E = [enc[0], altura - 1 - enc[1]]
    return [{"id": "A", "F": F, "E": E, "largura": 2}]


def main(argv: list[str]) -> None:
    """Gera dados/fases.json a partir do jogo e, se receber a pasta dos saves, dados/partidas.csv."""
    jogo = pathlib.Path(argv[1])
    raiz = pathlib.Path(__file__).resolve().parent.parent
    game_gd = (jogo / "scripts/managers/game.gd").read_text(encoding="utf-8")
    nomes = re.findall(r'"name": "([^"]+)", "topic": "([^"]+)"', game_gd)[:20]

    fases = []
    for n in range(1, 21):
        cena = (jogo / f"scenes/levels/level_{n:02d}.tscn").read_text(encoding="utf-8")
        regra = re.search(r'tracer_rule = "([^"]*)"', cena)
        if n == 1:
            frags = fase_1(jogo)
        else:
            _, achados = blocos(jogo / f"data/levels/level_{n:02d}.txt")
            frags = []
            for L in LETRAS:
                if L in achados and L.lower() in achados:
                    F = min(achados[L])
                    E = min(achados[L.lower()])
                    frags.append({"id": L, "F": list(F), "E": list(E), "largura": len(achados[L])})
        fases.append({"fase": n, "nome": nomes[n - 1][0], "tema": nomes[n - 1][1],
                      "regra": regra.group(1) if regra else "", "fragmentos": frags})

    dados = {
        "fonte": "jogo Vetrúnia, https://github.com/eduardomelo-dev/vetrunia (mapas das fases e regras do Traçador)",
        "coordenadas": "plano cartesiano, origem no canto inferior esquerdo, y para cima, 1 unidade = 1 bloco",
        "regras": {
            "escalar": {"descricao": "o Traçador multiplica o vetor digitado por k", "k": 2},
            "rotacao": {"descricao": "o Traçador gira o vetor digitado 90 graus no sentido anti-horário"},
            "reflexao": {"descricao": "o Traçador reflete o vetor digitado no eixo y"},
            "combinacao": {"descricao": "o jogador digita (a, b) e o fragmento anda a·u + b·w", "u": [1, 1], "w": [-1, 1]},
            "norma": {"descricao": "o deslocamento não pode ter norma maior que o limite", "limite": 9},
            "soma": {"descricao": "o deslocamento é montado em duas parcelas, v = a + b"},
            "ortogonal": {"descricao": "v = a + b com a·b = 0"},
            "determinante": {"descricao": "v = a + b com det(a, b) diferente de 0"},
        },
        "fases": fases,
    }
    (raiz / "dados").mkdir(exist_ok=True)
    (raiz / "dados/fases.json").write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
    total = sum(len(f["fragmentos"]) for f in fases)
    print(f"dados/fases.json: 20 fases, {total} pares fragmento/encaixe")

    if len(argv) > 2:
        pasta = pathlib.Path(argv[2])
        linhas = []
        for cfg in sorted(pasta.glob("sim_*.cfg")):
            partida = cfg.stem.replace("sim_", "")
            # arquivo no formato ConfigFile da Godot: lemos só as seções [fase_N] (tempo e estrelas)
            texto = cfg.read_text(encoding="utf-8")
            for m in re.finditer(r"^\[fase_(\d+)\]\s*\ntempo=([\d.]+)\s*\nestrelas=(\d+)", texto, re.M):
                linhas.append({"partida": partida, "fase": int(m.group(1)),
                               "tempo_s": round(float(m.group(2)), 2), "estrelas": int(m.group(3))})
        linhas.sort(key=lambda r: (r["partida"].zfill(4), r["fase"]))
        with open(raiz / "dados/partidas.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["partida", "fase", "tempo_s", "estrelas"])
            w.writeheader()
            w.writerows(linhas)
        print(f"dados/partidas.csv: {len(linhas)} fases concluídas em {len({r['partida'] for r in linhas})} partidas")


if __name__ == "__main__":
    main(sys.argv)
