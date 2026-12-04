#!/usr/bin/env python3
"""TNT Run combinatório: exemplo toy, partidas e busca com/sem poda.

    python3 tnt_run.py toy --trace
    python3 tnt_run.py play --a search --b greedy --depth 4
    python3 tnt_run.py experiment --max-n 7 --graphs 2 --csv resultados.csv

Valores: +1 = vitória do jogador DA VEZ; -1 = derrota.
A busca exata (depth=None) não guarda a árvore nem usa memoização.
"""

from __future__ import annotations

import argparse
import csv
import math
import random
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterable


@dataclass(frozen=True)
class State:
    remaining: frozenset[str]
    positions: tuple[str, str]  # posições de A e B
    turn: int                   # 0 = A, 1 = B

    @property
    def current(self) -> str:
        return self.positions[self.turn]


@dataclass
class Result:
    value: float = 0
    nodes: int = 0
    terminals: int = 0
    cutoffs: int = 0
    max_depth: int = 0
    seconds: float = 0


class Game:
    def __init__(
        self,
        vertices: Iterable[str],
        edges: Iterable[tuple[str, str]],
        layout: dict[str, tuple[int, int]] | None = None,
        player_names: tuple[str, str] = ("A", "B"),
    ):
        self.adj = {v: set() for v in vertices}
        self.layout = layout or {}  # vértice -> (linha, coluna), usado na visualização
        self.player_names = player_names
        for u, v in edges:
            if u == v or u not in self.adj or v not in self.adj:
                raise ValueError(f"Aresta inválida: {(u, v)}")
            self.adj[u].add(v)
            self.adj[v].add(u)

    @property
    def edge_count(self) -> int:
        return sum(map(len, self.adj.values())) // 2

    def player_name(self, turn: int) -> str:
        return self.player_names[turn]

    def initial_state(self, a: str, b: str) -> State:
        if a == b or a not in self.adj or b not in self.adj:
            raise ValueError("Posições iniciais inválidas.")
        # Vértices isolados servem como espaços indisponíveis na visualização.
        remaining = frozenset(v for v in self.adj if self.adj[v] or v in (a, b)) - {a, b}
        return State(remaining, (a, b), turn=0)

    def moves(self, state: State) -> tuple[str, ...]:
        return tuple(sorted(self.adj[state.current] & state.remaining))

    def terminal(self, state: State) -> bool:
        return not self.moves(state)

    def winner(self, state: State) -> int | None:
        return 1 - state.turn if self.terminal(state) else None

    def apply(self, state: State, move: str) -> State:
        if move not in self.moves(state):
            raise ValueError(f"Movimento ilegal: {move}")
        positions = list(state.positions)
        positions[state.turn] = move
        return State(state.remaining - {move}, tuple(positions), 1 - state.turn)


def area_heuristic(game: Game, state: State) -> float:
    """Diferença de áreas alcançáveis, na perspectiva do jogador da vez."""
    def area(player: int) -> int:
        seen, stack = set(), [state.positions[player]]
        while stack:
            for neighbor in game.adj[stack.pop()] & state.remaining:
                if neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)
        return len(seen)

    own, other = area(state.turn), area(1 - state.turn)
    return 0.0 if own + other == 0 else (own - other) / (own + other)


def search(
    game: Game,
    state: State,
    depth: int | None = None,
    prune: bool = True,
    heuristic: Callable[[Game, State], float] = area_heuristic,
    trace: bool = False,
) -> Result:
    """Negamax em DFS; depth=None é exato, depth=N usa a heurística."""
    result = Result()

    def log(level: int, text: str) -> None:
        if trace:
            print("  " * level + text)

    def visit(s: State, d: int | None, alpha: float, beta: float, level: int) -> float:
        result.nodes += 1
        result.max_depth = max(result.max_depth, level)
        player = game.player_name(s.turn)
        log(
            level,
            f"{player}: {game.player_name(0)}={s.positions[0]} "
            f"{game.player_name(1)}={s.positions[1]} livres={sorted(s.remaining)}",
        )

        moves = game.moves(s)
        if not moves:
            result.terminals += 1
            log(level, f"{player} não tem jogada => -1")
            return -1
        if d == 0:
            value = heuristic(game, s)
            log(level, f"h={value:+.3f}")
            return value

        best = -math.inf
        for move in moves:
            log(level, f"{player} escolhe {move}")
            child_depth = None if d is None else d - 1
            value = -visit(game.apply(s, move), child_depth, -beta, -alpha, level + 1)
            log(level, f"{player} obtém {value:+.3f} após {move}")
            best = max(best, value)
            if prune:
                alpha = max(alpha, best)
                if alpha >= beta:
                    result.cutoffs += 1
                    log(level, "poda alfa-beta")
                    break
        return best

    started = time.perf_counter()
    result.value = visit(state, depth, -math.inf, math.inf, 0)
    result.seconds = time.perf_counter() - started
    return result


def choose_move(agent: str, game: Game, state: State, rng: random.Random, depth: int) -> str:
    moves = game.moves(state)
    if agent == "random":
        return rng.choice(moves)

    best_move, best_value = moves[0], -math.inf
    for move in moves:
        child = game.apply(state, move)
        if agent == "greedy":
            value = math.inf if game.terminal(child) else -area_heuristic(game, child)
        else:  # search
            value = -search(game, child, depth - 1).value
        if value > best_value:
            best_move, best_value = move, value
    return best_move


def play_match(game: Game, state: State, a: str, b: str, depth=4, seed=0, show=True) -> int:
    rng, agents = random.Random(seed), (a, b)
    if show:
        print(render_state(game, state))
    while not game.terminal(state):
        agent = agents[state.turn]
        move = choose_move(agent, game, state, rng, depth)
        if show:
            print(f"\n{game.player_name(state.turn)} ({agent}) joga {move}")
        state = game.apply(state, move)
        if show:
            print(render_state(game, state))
    if show:
        print(f"\nVencedor: {game.player_name(game.winner(state))}")
    return game.winner(state)


def game_from_ascii(rows: list[str]) -> tuple[Game, State]:
    """Cria uma grade ortogonal: # vazio, * livre, letras nomeiam blocos.

    x e c são os marcadores iniciais. Outras letras são blocos nomeados;
    cada * recebe um nome automático. Os vizinhos ortogonais se conectam.
    """
    rows = [row.replace(" ", "") for row in rows if row.strip()]
    if not rows or len(rows) > 20 or max(map(len, rows)) > 20:
        raise ValueError("Use de 1 a 20 linhas e colunas.")
    columns = max(map(len, rows))
    rows = [row.ljust(columns, "#") for row in rows]
    if any(char not in "#*" and not char.isalpha() for row in rows for char in row):
        raise ValueError("Use somente #, * e letras.")
    if sum(row.count("x") for row in rows) != 1 or sum(row.count("c") for row in rows) != 1:
        raise ValueError("O tabuleiro precisa ter exatamente um x e um c.")

    layout: dict[str, tuple[int, int]] = {}
    for row in range(len(rows)):
        for column, char in enumerate(rows[row]):
            if char == "#":
                name = f"wall_{row}_{column}"
            elif char == "*":
                name = f"r{row}c{column}"
            else:
                name = char
            if name in layout:
                raise ValueError(f"Nome de bloco repetido: {name}")
            layout[name] = (row, column)

    playable = {name for name in layout if not name.startswith("wall_")}
    edges = []
    for name, (row, column) in layout.items():
        if name not in playable:
            continue
        for dr, dc in ((1, 0), (0, 1)):
            neighbor = next(
                (other for other, coord in layout.items() if coord == (row + dr, column + dc)),
                None,
            )
            if neighbor in playable:
                edges.append((name, neighbor))
    game = Game(list(layout), edges, layout, player_names=("x", "c"))
    return game, game.initial_state("x", "c")


def toy_game() -> tuple[Game, State]:
    return game_from_ascii(["###c#", "###w#", "#A#v#", "#uxB#", "#####"])


def analyze_moves(game: Game, state: State, depth: int | None = None) -> dict[str, float]:
    """Valor de cada jogada na perspectiva de quem está na vez."""
    return {
        move: -search(game, game.apply(state, move), depth).value
        for move in game.moves(state)
    }


def render_state(
    game: Game,
    state: State,
    analysis: dict[str, float] | None = None,
    color: bool = False,
) -> str:
    """Tabuleiro */# à esquerda e conexões/jogadas à direita."""
    if game.layout:
        positions = {coord: vertex for vertex, coord in game.layout.items()}
        rows = max(row for row, _ in positions)
        columns = max(column for _, column in positions)
        board = []
        for row in range(rows + 1):
            cells = []
            for column in range(columns + 1):
                vertex = positions.get((row, column))
                cells.append(" " if vertex is None else "*" if vertex in state.remaining else "#")
            board.append("".join(cells))
    else:
        board = [f"{v}: {sorted(game.adj[v])}" for v in sorted(game.adj)]

    connections = ", ".join(
        f"{u}-{v}" for u in sorted(game.adj) for v in sorted(game.adj[u]) if u < v
    )
    info = [
        f"Conexões: {connections}",
        f"{game.player_name(0)}={state.positions[0]} | {game.player_name(1)}={state.positions[1]} | vez={game.player_name(state.turn)}",
        f"Livres: {', '.join(sorted(state.remaining)) or 'nenhum'}",
        f"Movimentos: {list(game.moves(state))}",
    ]
    if analysis:
        info.append("Análise exata das jogadas:")
        for move, value in analysis.items():
            label = "vence" if value == 1 else "perde" if value == -1 else "estimativa"
            text = f"  {game.player_name(state.turn)} → {move}: {label} ({value:+.0f})"
            if color:
                ansi = "\033[92m" if value == 1 else "\033[91m"
                text = f"{ansi}{text}\033[0m"
            info.append(text)

    width = max(map(len, board))
    lines = []
    for index in range(max(len(board), len(info))):
        left = board[index] if index < len(board) else ""
        right = info[index] if index < len(info) else ""
        lines.append(f"{left:<{width}}   {right}")
    return "\n".join(lines)


def random_game(rng: random.Random, n: int, density: float) -> Game:
    """Um caminho mais arestas aleatórias; portanto, sempre conexo."""
    edges = {(f"v{i}", f"v{i + 1}") for i in range(n - 1)}
    edges.update(
        (f"v{i}", f"v{j}")
        for i in range(n) for j in range(i + 2, n)
        if rng.random() < density
    )
    return Game([f"v{i}" for i in range(n)], edges)


def summary(result: Result) -> str:
    return (
        f"valor={result.value:+.0f} | nós={result.nodes} | terminais={result.terminals} "
        f"| podas={result.cutoffs} | profundidade={result.max_depth}"
    )


def run_toy(args: argparse.Namespace) -> None:
    game, state = toy_game()
    print(render_state(game, state, analyze_moves(game, state), color=sys.stdout.isatty()))
    plain = search(game, state, prune=False)
    pruned = search(game, state, prune=True, trace=args.trace)
    print(f"\nSem poda:  {summary(plain)}")
    print(f"Com poda: {summary(pruned)}")
    assert plain.value == pruned.value == 1


def run_play(args: argparse.Namespace) -> None:
    if args.depth < 1:
        raise ValueError("A profundidade deve ser positiva.")
    game, state = toy_game()
    play_match(game, state, args.a, args.b, args.depth, args.seed)


def run_experiment(args: argparse.Namespace) -> None:
    if args.max_n < 4 or args.graphs < 1 or not 0 <= args.density <= 1:
        raise ValueError("Use max-n >= 4, graphs >= 1 e 0 <= densidade <= 1.")
    rng, rows = random.Random(args.seed), []
    for n in range(4, args.max_n + 1):
        for sample in range(args.graphs):
            game = random_game(rng, n, args.density)
            state = game.initial_state("v0", f"v{n - 1}")
            plain, pruned = search(game, state, prune=False), search(game, state)
            assert plain.value == pruned.value
            rows.append({
                "n": n, "sample": sample, "edges": game.edge_count,
                "winner": "A" if plain.value == 1 else "B",
                "plain_nodes": plain.nodes, "ab_nodes": pruned.nodes,
                "cutoffs": pruned.cutoffs, "plain_seconds": plain.seconds,
                "ab_seconds": pruned.seconds, "max_depth": plain.max_depth,
            })
            print(
                f"n={n} grafo={sample} vencedor={rows[-1]['winner']} | "
                f"nós {plain.nodes} -> {pruned.nodes} | podas={pruned.cutoffs} | "
                f"tempo {plain.seconds:.4f}s -> {pruned.seconds:.4f}s"
            )
    if args.csv:
        with Path(args.csv).open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        print(f"CSV salvo em {args.csv}")


def run_gui(_args: argparse.Namespace) -> None:
    from tnt_gui import main as gui_main
    gui_main()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    toy = commands.add_parser("toy", help="exemplo e busca exata")
    toy.add_argument("--trace", action="store_true", help="mostra a árvore")
    toy.set_defaults(run=run_toy)

    play = commands.add_parser("play", help="partida no exemplo toy")
    play.add_argument("--a", choices=("random", "greedy", "search"), default="search")
    play.add_argument("--b", choices=("random", "greedy", "search"), default="greedy")
    play.add_argument("--depth", type=int, default=4)
    play.add_argument("--seed", type=int, default=0)
    play.set_defaults(run=run_play)

    experiment = commands.add_parser("experiment", help="compara com e sem poda")
    experiment.add_argument("--max-n", type=int, default=7)
    experiment.add_argument("--graphs", type=int, default=2)
    experiment.add_argument("--density", type=float, default=0.25)
    experiment.add_argument("--seed", type=int, default=0)
    experiment.add_argument("--csv")
    experiment.set_defaults(run=run_experiment)

    gui = commands.add_parser("gui", help="interface Tkinter do exemplo toy")
    gui.set_defaults(run=run_gui)

    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
