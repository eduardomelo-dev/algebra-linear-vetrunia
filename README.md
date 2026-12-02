# Álgebra Linear em Vetrúnia

Projeto da disciplina de Álgebra Linear e Geometria Analítica (Engenharia de Software, UniCatólica-RN).

**Integrantes:** Antônio Batista de Araújo Neto, Eduardo de Melo Campêlo e Pedro Salviano de Araújo Neto.

## O problema

Vetrúnia é um jogo de plataforma 2D em que o jogador reconstrói pontes movendo fragmentos com vetores: cada fragmento está num ponto F e precisa chegar a um encaixe E, e em cada fase o deslocamento passa por uma regra diferente (multiplicar por escalar, girar, refletir, combinar dois vetores, exigir parcelas ortogonais ou de determinante não nulo). Este projeto usa os **dados reais do jogo** (os 60 pares fragmento/encaixe das 20 fases e 237 fases concluídas em 17 partidas do jogador simulado) e resolve cada fase com os métodos da disciplina: deslocamento e norma, transformações lineares e suas inversas, sistemas lineares pela regra de Cramer, produto escalar, reflexão e ajuste por mínimos quadrados.

**Resultado principal:** _(preencher quando as três partes estiverem prontas, com os números de `resultados/`)_

## Apresentação

A apresentação do trabalho está publicada em https://eduardomelo-dev.github.io/algebra-linear-vetrunia/ (arquivo `docs/index.html`, que também abre direto no navegador).

## Como executar

- Python 3.10 ou mais novo, só a biblioteca padrão (nenhuma instalação extra).
- Na raiz do repositório:

```
python codigo/main.py
```

Os resultados vão para `resultados/`. Os testes de cada parte rodam com `python testes/test_parte1.py` (e 2, 3).

## Estrutura

```
codigo/      dados_jogo.py (leitura), main.py (executa tudo), parte1/2/3, extrair_dados_do_jogo.py
dados/       fases.json (fases, fragmentos e regras) e partidas.csv (tempos do jogador simulado)
resultados/  tabelas geradas por cada parte
testes/      conferências de cada parte com valores calculados à mão
```

| Parte | Responsável | Conteúdo |
|---|---|---|
| Início | Eduardo de Melo Campêlo | estrutura, extração e leitura dos dados do jogo |
| 1 | Antônio Batista de Araújo Neto | deslocamento E − F, norma, ângulo e vetor unitário |
| 2 | Eduardo de Melo Campêlo | transformações lineares como matrizes, inversas e determinante |
| 3 | Pedro Salviano de Araújo Neto | regra de Cramer, span, produto escalar, reflexão e mínimos quadrados |

## Origem dos dados

`dados/fases.json` e `dados/partidas.csv` foram extraídos do repositório do jogo (https://github.com/eduardomelo-dev/vetrunia) por `codigo/extrair_dados_do_jogo.py`.

## Uso de IA

Usamos IA generativa (Claude) como apoio na escrita do código e do texto, como permite a disciplina. Todas as contas foram conferidas pelos testes em `testes/` e à mão.
