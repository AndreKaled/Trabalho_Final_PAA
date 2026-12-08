#!/usr/bin/env python3
"""Tron combinatório por sobrevivência: exemplo, partidas e busca com/sem poda.

    python3 tron.py toy --trace
    python3 tron.py play --a search --b greedy --depth 4

Valores: +1 = vitória do jogador DA VEZ; -1 = derrota.
A busca exata (depth=None) não guarda a árvore nem usa memoização.
"""

from __future__ import annotations

import argparse
import math
import random
import sys
import time
from dataclasses import dataclass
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


class SearchTimeout(Exception):
    """Interrompe uma busca quando o orçamento de tempo termina."""


class Game:
    def __init__(
        self,
        vertices: Iterable[str],
        edges: Iterable[tuple[str, str]],
        layout: dict[str, tuple[int, int]] | None = None,
    ):
        self.adj = {v: set() for v in vertices}
        self.layout = layout or {}  # vértice -> (linha, coluna), usado na visualização
        self.player_names = ("A", "B")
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
        return State(frozenset(self.adj) - {a, b}, (a, b), turn=0)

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


def order_moves(game: Game, state: State, moves: tuple[str, ...], mode: str) -> tuple[str, ...]:
    """Ordena jogadas sem alterar o valor minimax de uma busca concluída."""
    if mode == "lexicographic":
        return moves
    if mode != "heuristic":
        raise ValueError(f"Ordenação desconhecida: {mode}")

    def key(move: str):
        child = game.apply(state, move)
        # Vitória imediata primeiro; depois, melhor valor para quem joga agora.
        return (-game.terminal(child), area_heuristic(game, child), move)

    return tuple(sorted(moves, key=key))


def search(
    game: Game,
    state: State,
    depth: int | None = None,
    prune: bool = True,
    heuristic: Callable[[Game, State], float] = area_heuristic,
    trace: bool = False,
    deadline: float | None = None,
    order: str = "lexicographic",
) -> Result:
    """Negamax em DFS; depth=None é exato, depth=N usa a heurística.

    Se ``deadline`` é informado, um SearchTimeout é lançado ao estourá-lo.
    """
    result = Result()

    def log(level: int, text: str) -> None:
        if trace:
            print("  " * level + text)

    def visit(s: State, d: int | None, alpha: float, beta: float, level: int) -> float:
        if deadline is not None and time.perf_counter() >= deadline:
            raise SearchTimeout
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
        for move in order_moves(game, s, moves, order):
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
    if deadline is not None and time.perf_counter() > deadline:
        raise SearchTimeout
    result.seconds = time.perf_counter() - started
    return result


def iterative_deepening(
    game: Game,
    state: State,
    time_limit: float,
    prune: bool = True,
    max_depth: int | None = None,
    order: str = "lexicographic",
) -> Result:
    """Aprofunda iterativamente até o limite de tempo e agrega os resultados.

    ``max_depth`` no resultado é a última profundidade totalmente concluída.
    Buscas interrompidas pelo prazo são descartadas.
    """
    if time_limit < 0:
        raise ValueError("O orçamento de tempo não pode ser negativo.")
    if max_depth is not None and max_depth < 1:
        raise ValueError("max_depth deve ser positivo ou None.")

    started = time.perf_counter()
    deadline = started + time_limit
    total = Result()
    if game.terminal(state):
        total.value = -1
        total.nodes = 1
        total.terminals = 1
        total.seconds = time.perf_counter() - started
        return total

    depth_limit = len(state.remaining) if max_depth is None else min(max_depth, len(state.remaining))
    for depth in range(1, depth_limit + 1):
        try:
            current = search(game, state, depth, prune, deadline=deadline, order=order)
        except SearchTimeout:
            break
        total.value = current.value
        total.nodes += current.nodes
        total.terminals += current.terminals
        total.cutoffs += current.cutoffs
        total.max_depth = depth

    total.seconds = time.perf_counter() - started
    return total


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
            value = -search(game, child, depth - 1, order="heuristic").value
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
    """Cria uma grade ortogonal: # vazio, * livre, A/B marcadores iniciais.

    Outras letras nomeiam vértices; cada * recebe um nome automático.
    Vizinhos ortogonais são conectados por arestas.
    """
    rows = [row.replace(" ", "") for row in rows if row.strip()]
    if not rows or len(rows) > 20 or max(map(len, rows)) > 20:
        raise ValueError("Use de 1 a 20 linhas e colunas.")
    columns = max(map(len, rows))
    rows = [row.ljust(columns, "#") for row in rows]
    if any(char not in "#*" and not char.isalpha() for row in rows for char in row):
        raise ValueError("Use somente #, * e letras.")
    if sum(row.count("A") for row in rows) != 1 or sum(row.count("B") for row in rows) != 1:
        raise ValueError("O tabuleiro precisa ter exatamente um A e um B.")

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
                raise ValueError(f"Nome de vértice repetido: {name}")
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
    vertices = [name for name in layout if not name.startswith("wall_")]
    game = Game(vertices, edges, layout)
    return game, game.initial_state("A", "B")


def toy_game() -> tuple[Game, State]:
    """Exemplo do artigo: caminho v-u-A-w-x-y-B, com A iniciando."""
    return game_from_ascii(["###B#", "###y#", "#v#x#", "#uAw#", "#####"])


def analyze_moves(game: Game, state: State, depth: int | None = None) -> dict[str, float]:
    """Valor de cada jogada na perspectiva de quem está na vez."""
    if depth is not None and depth < 1:
        raise ValueError("A profundidade deve ser positiva ou None.")
    child_depth = None if depth is None else depth - 1
    return {
        move: -search(game, game.apply(state, move), child_depth).value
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


def run_gui(_args: argparse.Namespace) -> None:
    from tron_gui import main as gui_main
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

    gui = commands.add_parser("gui", help="interface Tkinter do exemplo toy")
    gui.set_defaults(run=run_gui)

    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
