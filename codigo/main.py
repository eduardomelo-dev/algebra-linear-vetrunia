"""Executa o projeto inteiro: lê os dados do jogo e roda as três partes que já existirem.

Uso (na raiz do repositório):  python codigo/main.py
Cada parte grava os seus resultados em resultados/.
"""
import importlib
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
# o console do Windows usa cp1252 e não imprime −, √, ² e ⁻¹
sys.stdout.reconfigure(encoding="utf-8")

from dados_jogo import RESULTADOS, carregar_fases  # noqa: E402

PARTES = [
    ("parte1_vetores", "Parte 1: vetores (deslocamento, norma, ângulo, unitário)"),
    ("parte2_transformacoes", "Parte 2: transformações lineares (matrizes, inversas, determinante)"),
    ("parte3_sistemas", "Parte 3: sistemas, produto escalar, reflexão e mínimos quadrados"),
]


def main() -> None:
    """Carrega as fases e roda, em ordem, cada parte que existir em codigo/."""
    RESULTADOS.mkdir(exist_ok=True)
    dados = carregar_fases()
    print(f"Dados do jogo: {len(dados['fases'])} fases\n")
    for modulo, titulo in PARTES:
        print("=" * len(titulo))
        print(titulo)
        print("=" * len(titulo))
        try:
            parte = importlib.import_module(modulo)
        except ModuleNotFoundError:
            print("(ainda não adicionada)\n")
            continue
        parte.executar(dados, RESULTADOS)
        print()


if __name__ == "__main__":
    main()
