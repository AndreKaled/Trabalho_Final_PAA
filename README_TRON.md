# Tron combinatório por sobrevivência

Simulador em Python padrão, com CLI e interface Tkinter. Implementa as regras descritas em `parte2_rascunho.md`:

- o tabuleiro é um grafo não direcionado;
- A começa e os jogadores alternam turnos;
- cada jogador move seu marcador para um vértice adjacente ainda não visitado;
- vértices visitados ficam indisponíveis para ambos;
- perde o primeiro jogador sem movimento legal.

## Executar sem Docker

A CLI não tem dependências externas:

```bash
python3 tron.py toy --trace
python3 tron.py play --a search --b greedy --depth 4
```

Para a interface gráfica, instale Tkinter (`python3-tk` no Debian/Ubuntu) e execute:

```bash
python3 tron.py gui
```

## Executar com Docker Compose

```bash
docker compose build
xhost +local:root
docker compose run --rm tron
xhost -local:root
```

O build executa os testes da lógica e o teste da GUI em display virtual.

## Exemplo e editor

O exemplo do artigo é o caminho `v-u-A-w-x-y-B`, com A iniciando. Há duas linhas principais:

- A vence: `A→w, B→y, A→x`, deixando B sem jogada;
- A perde: `A→u, B→y, A→v, B→x`, deixando A sem jogada.

No editor da GUI, use até 20 linhas e 20 colunas:

- `#`: posição indisponível;
- `*`: vértice livre com nome automático;
- outras letras: vértices nomeados, sem repetição;
- `A` e `B`: posições iniciais, exatamente uma de cada.

As conexões são criadas entre vizinhos ortogonais. **Profundidade 0** usa busca exata; valores de 1 a 8 limitam a profundidade e ativam a heurística. A interface permite desfazer, reiniciar e inspecionar a árvore da busca.

## Experimentos

```bash
python3 experimentos.py
```

O script gera CSVs e figuras SVG em `experimentos/`, sem dependências externas. Ele compara a busca exata com e sem poda, mede a profundidade completamente explorada sob orçamentos de tempo e calcula a taxa de vitória da busca limitada contra agentes aleatório e guloso. As sementes estão fixadas no código, e os resultados estão documentados em `experimentos/README.md`.

## Testes

```bash
python3 -m unittest -v test_tron.py
xvfb-run -a python3 test_gui_smoke.py
python3 verifica_reducao_dirigida.py
```

O último comando verifica 156 fórmulas pequenas na construção dirigida de Miltzow. Os testes são verificações computacionais, não substituem as demonstrações do artigo.

## Organização do código

- `tron.py`: estado, regras, busca Negamax, agentes, CLI e experimentos;
- `tron_gui.py`: interface Tkinter;
- `experimentos.py`: protocolo completo e geração dos CSVs e figuras;
- `test_tron.py`: regras, ramos do exemplo, busca e grafos aleatórios;
- `test_gui_smoke.py`: inicialização, jogadas, editor, desfazer e reiniciar;
- `verifica_reducao_dirigida.py`: verificação exaustiva da construção dirigida.

`search(..., depth=None)` faz DFS exata com backtracking, sem memoização e sem armazenar a árvore. `depth=N` ativa a avaliação heurística.
