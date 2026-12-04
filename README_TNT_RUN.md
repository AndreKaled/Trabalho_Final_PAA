# TNT Run combinatório

CLI em Python padrão e GUI em Tkinter. O `compose.yaml` já configura a imagem e o display.

## Executar com Docker Compose

### 1. Construir

```bash
docker compose build
```

O build executa os testes da lógica e abre a GUI em um display virtual para testar inicialização, jogadas, desfazer e reiniciar.

### 2. Abrir a interface

Em Linux com X11/XWayland:

```bash
xhost +local:root
docker compose run --rm tnt
```

Ao terminar, remova a permissão temporária:

```bash
xhost -local:root
```

### 3. Usar a CLI

```bash
docker compose run --rm tnt python3 tnt_run.py toy --trace
docker compose run --rm tnt python3 tnt_run.py play --a search --b greedy --depth 4
docker compose run --rm tnt python3 tnt_run.py experiment --max-n 7 --graphs 2 --seed 3
```

Para salvar o CSV no diretório atual do computador:

```bash
docker compose run --rm \
  -v "$PWD:/dados" \
  tnt python3 tnt_run.py experiment --csv /dados/resultados.csv
```

## Representação

No exemplo toy, **x e c são os jogadores**; A e B são apenas nomes de pontos. O caminho jogável é `A-u-x-B-v-w-c`, e os demais quadrados são indisponíveis. O ramo vencedor é `x→B, c→w, x→v`.

- `*`: bloco disponível;
- `#`: bloco utilizado/destruído;
- conexões e análises ficam fora do tabuleiro;
- na GUI, A tem contorno azul, B tem contorno laranja;
- jogadas vencedoras aparecem em verde e perdedoras em vermelho.

Clique em um bloco legal ou em um botão lateral para jogar. A interface também mostra histórico e árvore da busca e permite desfazer e reiniciar.

### Editar o tabuleiro

No campo **Editor**, altere o desenho e clique em **Aplicar tabuleiro**. É possível usar até 20 linhas e 20 colunas:

- `#`: espaço indisponível;
- `*`: bloco livre com nome automático;
- letras: blocos com nomes próprios, sem repetição;
- `x` e `c`: posições iniciais dos jogadores, exatamente um de cada.

As conexões são criadas automaticamente entre vizinhos ortogonais. **Profundidade 0** usa busca exata; valores de 1 a 8 limitam a busca e usam a heurística. Tabuleiros com mais de oito blocos livres começam com profundidade 4 para evitar que a interface fique travada. **Exemplo original** restaura o toy.

## Sem Docker

A CLI não precisa de dependências:

```bash
python3 tnt_run.py toy --trace
python3 -m unittest -v test_tnt_run.py
```

Para a GUI local, é necessário instalar Tkinter (`python3-tk` no Debian/Ubuntu) e executar `python3 tnt_run.py gui`.

## Modificar

- **Exemplo:** vértices, arestas, posições e `layout` em `toy_game()`;
- **Heurística:** função com o formato de `area_heuristic(game, state)`, passada a `search(..., heuristic=sua_funcao)`;
- **Agente:** nova regra em `choose_move()` e novo nome nas opções de `--a` e `--b`;
- **Instância própria:** `Game(vertices, edges)` e `game.initial_state(a, b)`.

`search(..., depth=None)` faz DFS exata com backtracking, sem memoização e sem guardar a árvore. `depth=N` ativa a heurística. O programa ilustra a busca, mas não substitui a prova manual de PSPACE-dificuldade.
