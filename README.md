# Álgebra Linear em Vetrúnia

Projeto da disciplina de Álgebra Linear e Geometria Analítica (Engenharia de Software, UniCatólica-RN).

**Integrantes:** Antônio Batista de Araújo Neto, Eduardo de Melo Campêlo e Pedro Salviano de Araújo Neto.

## O problema

Vetrúnia é um jogo de plataforma 2D em que o jogador reconstrói pontes movendo fragmentos com vetores: cada fragmento está num ponto F e precisa chegar a um encaixe E, e em cada fase o deslocamento passa por uma regra diferente (multiplicar por escalar, girar, refletir, combinar dois vetores, exigir parcelas ortogonais ou de determinante não nulo). Este projeto usa os **dados reais do jogo** (os 60 pares fragmento/encaixe das 20 fases e 237 fases concluídas em 17 partidas do jogador simulado) e resolve cada fase com os métodos da disciplina: deslocamento e norma, transformações lineares e suas inversas, sistemas lineares pela regra de Cramer, produto escalar, reflexão e ajuste por mínimos quadrados.

**Resultado principal:** as 20 fases do jogo têm solução exata com as ferramentas da disciplina. Os 60 deslocamentos v = E − F têm norma média 6,71 blocos (de √10 ≈ 3,16 a 10). Nas 22 posições com regra linear, a inversa da matriz da regra dá o vetor que o jogador deve digitar, e ele sai inteiro em 22 de 22. Na fase 9, a regra de Cramer resolve a·u + b·w = d com det(u, w) = 2, e só os pontos com dx + dy par são alcançáveis. Nas fases 11, 16 e 20, a decomposição d = a + b com a·b = 0 e det(a, b) ≠ 0 vale nos 11 fragmentos. Por mínimos quadrados (AᵀA·β = Aᵀy), o tempo médio do jogador simulado cresce cerca de 9,5 s por fase (tempo ≈ 28,11 + 9,52·fase, R² = 0,67).

## O jogo

![Vetrúnia: o Traçador mostra o vetor digitado e a regra de rotação R·(x, y) = (−y, x) da fase](imagens/jogo-tracador.png)

A **versão beta** do jogo Vetrúnia (1.2.0, Godot 4.7.2) está na página de versões deste repositório, para a avaliação do trabalho:
**https://github.com/eduardomelo-dev/algebra-linear-vetrunia/releases/tag/jogo-beta**

O jogo é de Eduardo de Melo Campêlo, com todos os direitos reservados: não pode ser copiado, redistribuído, modificado nem usado em outros projetos sem autorização (veja [Licença](#licença)).

| Sistema | Arquivo | Como abrir |
|---|---|---|
| Windows 10/11 | `Vetrunia-beta-windows.zip` | descompacte e abra `Vetrunia.exe`. Se o Windows avisar "O Windows protegeu o computador", clique em **Mais informações → Executar assim mesmo** (o executável não tem assinatura paga). |
| Linux x86_64 | `Vetrunia-beta-linux.zip` | descompacte, rode `chmod +x Vetrunia.x86_64` e depois `./Vetrunia.x86_64`. |
| macOS 11 ou mais novo | `Vetrunia-beta-macos.zip` | descompacte e abra `Vetrunia.app` com **botão direito → Abrir** na primeira vez (assinatura local, sem notarização da Apple). |

Controles principais: setas ou A/D para andar, Espaço para pular, **E** para abrir o Traçador perto de um fragmento, setas para montar o vetor e **Enter** para confirmar (também funciona com controle). No combate, **L** atira, **J** golpeia e **G** ergue um bloco de pedra. **Para ver as contas na tela, ligue Opções → Jogo → "Mostrar contas":** o painel do Traçador passa a mostrar o vetor, a norma |v| e o ângulo. O fragmento anda exatamente o vetor digitado. As fases 7 a 16 trocam a regra do Traçador (escalar, rotação, reflexão, combinação etc.), que são as transformações estudadas na Parte 2.

O combate também usa a disciplina: o tiro crava um vetor **a**, o golpe soma um vetor **b**, e o inimigo é arremessado na direção de R = a + b.

## Apresentação

A apresentação do trabalho está publicada em https://eduardomelo-dev.github.io/algebra-linear-vetrunia/ (arquivo `docs/index.html`, que também abre direto no navegador).

## Como executar

- **Python:** 3.10 ou mais novo (testado com o 3.12.10).
- **Bibliotecas:** só a biblioteca padrão do Python (`json`, `csv`, `math`, `fractions`, `pathlib`, `re`). Não é preciso instalar nada.
- **Comando exato**, na raiz do repositório:

```
python codigo/main.py
```

Ele lê `dados/`, roda as três partes, mostra as contas passo a passo e grava as tabelas em `resultados/`. Os testes de cada parte:

```
python testes/test_parte1.py
python testes/test_parte2.py
python testes/test_parte3.py
```

Para gerar os dados de novo a partir dos arquivos originais do jogo (o resultado é idêntico a `dados/`):

```
python codigo/extrair_dados_do_jogo.py dados/brutos/jogo dados/brutos/partidas
```

## Estrutura

```
codigo/      dados_jogo.py (leitura), main.py (executa tudo), parte1/2/3, extrair_dados_do_jogo.py
dados/       fases.json (fases, fragmentos e regras) e partidas.csv (tempos do jogador simulado)
  brutos/    arquivos originais do jogo de onde os dados saíram (mapas, cenas, saves das partidas)
resultados/  tabelas geradas por cada parte
testes/      conferências de cada parte com valores calculados à mão
docs/        apresentação (GitHub Pages)
artigo/      artigo em PDF (a versão entregue vai pelo Classroom)
```

| Parte | Responsável | Conteúdo |
|---|---|---|
| Início | Eduardo de Melo Campêlo | estrutura, extração e leitura dos dados do jogo |
| 1 | Antônio Batista de Araújo Neto | deslocamento E − F, norma, ângulo e vetor unitário |
| 2 | Eduardo de Melo Campêlo | transformações lineares como matrizes, inversas e determinante |
| 3 | Pedro Salviano de Araújo Neto | regra de Cramer, span, produto escalar, reflexão e mínimos quadrados |

## Origem dos dados

`dados/fases.json` e `dados/partidas.csv` foram extraídos do código do jogo Vetrúnia por `codigo/extrair_dados_do_jogo.py`. Os arquivos de origem estão em `dados/brutos/`:

- `jogo/data/levels/level_NN.txt`: mapa de cada fase em texto (`A B D E` são os fragmentos, `a b d e` os encaixes);
- `jogo/scenes/levels/level_NN.tscn`: cena de cada fase, de onde sai a regra do Traçador (`tracer_rule`);
- `jogo/scripts/managers/game.gd`: nome e tema de cada fase;
- `partidas/sim_N.cfg`: tempo e estrelas de cada fase em 17 partidas do jogador simulado (piloto automático do jogo).

Os dados são da primeira versão beta (dezembro de 2026). Na versão 1.2.0 as posições dos 60 pares e as regras das 20 fases são as mesmas, então os resultados valem para ela; os tempos das partidas foram medidos na primeira beta.

Coordenadas: plano cartesiano do jogo, origem no canto inferior esquerdo, y para cima, 1 unidade = 1 bloco.

## Licença

**Jogo Vetrúnia:** © 2026 Eduardo de Melo Campêlo. **Todos os direitos reservados.**

**Trabalho acadêmico** (código em Python, artigo e apresentação): © 2026 Antônio Batista de Araújo Neto, Eduardo de Melo Campêlo e Pedro Salviano de Araújo Neto. **Todos os direitos reservados.**

Sem autorização por escrito, é proibido copiar, redistribuir, modificar, criar obras derivadas ou usar qualquer parte deste material em outros projetos. A professora e a instituição podem baixar, executar e conferir tudo para avaliar o trabalho. O texto completo está em [`LICENSE`](LICENSE).

A engine Godot (MIT), parte dos efeitos visuais (pixelfx, MIT) e as fontes (SIL Open Font License 1.1) são de terceiros e continuam sob as próprias licenças: veja [`LICENCAS-DE-TERCEIROS.md`](LICENCAS-DE-TERCEIROS.md).

## Uso de IA

Usamos IA generativa (Claude) como apoio na escrita do código e do texto, como permite a disciplina. Todas as contas foram conferidas pelos testes em `testes/` e à mão.
