# Trabalho Final de PAA

Repositório do trabalho final da disciplina de Projeto e Análise de Algoritmos. O objetivo é relacionar problemas reais e jogos combinatórios aos conceitos de complexidade, reduções e heurísticas estudados na disciplina.

A descrição completa das atividades e entregas está em [especificacao.md](especificacao.md).

## Partes do trabalho

- **Parte I — Aplicação real:** modelagem de um problema real como um problema clássico de decisão, prova de NP-completude, redução polinomial, heurística com análise de qualidade, algoritmo exato e experimentos.
- **Parte II — Jogo combinatório:** estudo do TNT Run generalizado, com regras formais, análise de complexidade, busca adversarial e experimentos.

## TNTRun

O TNTRun é uma adaptação por turnos do minigame para dois jogadores. A arena é representada por um grafo: cada vértice é um bloco e cada aresta é um movimento possível.

- Os jogadores se alternam e devem ir para um bloco adjacente disponível.
- Blocos utilizados são destruídos e não podem ser visitados novamente.
- Perde quem não tiver nenhum movimento legal na sua vez.

O projeto inclui uma CLI, uma interface gráfica em Tkinter, busca exata com backtracking e busca com profundidade limitada usando heurística.

## Uso rápido

Execute o exemplo no terminal, sem instalar dependências:

```bash
python3 tnt_run.py toy --trace
```

Para abrir a interface gráfica localmente, é necessário ter o Tkinter instalado:

```bash
python3 tnt_run.py gui
```

Também é possível usar Docker Compose:

```bash
docker compose build
xhost +local:root
docker compose run --rm tnt
xhost -local:root
```

Para rodar os testes da lógica:

```bash
python3 -m unittest -v test_tnt_run.py
```

Consulte o [README do TNTRun](README_TNT_RUN.md) para ver partidas entre agentes, experimentos, edição do tabuleiro e todas as opções de execução.
