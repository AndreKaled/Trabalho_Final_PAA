#!/usr/bin/env python3
"""Experimentos reproduzíveis para o Tron por sobrevivência.

Gera CSVs e figuras SVG em ``experimentos/`` usando apenas a biblioteca padrão.
"""

from collections import defaultdict
import csv
from html import escape
from pathlib import Path
import random

from tron import iterative_deepening, play_match, random_game, search

OUTPUT = Path("experimentos")
BUDGETS = (0.001, 0.005, 0.02, 0.05, 0.1)
REPETITIONS = 3


def save_csv(name, rows):
    path = OUTPUT / name
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return path


def svg_bar_chart(title, labels, series, filename, y_label, max_value=None, reference=None):
    """Desenha barras agrupadas; series = [(nome, cor, [valores])]."""
    width, height = 760, 430
    left, bottom, top = 75, 340, 50
    maximum = max_value or max(max(values) for _, _, values in series) or 1
    group_width = (width - left - 35) / len(labels)
    bar_width = group_width / (len(series) + 1)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{width / 2}" y="25" text-anchor="middle" font-family="sans-serif" font-size="18">{escape(title)}</text>',
        f'<text x="18" y="{(top + bottom) / 2}" transform="rotate(-90 18 {(top + bottom) / 2})" text-anchor="middle" font-family="sans-serif" font-size="13">{escape(y_label)}</text>',
    ]
    for tick in range(6):
        value = maximum * tick / 5
        y = bottom - (bottom - top) * tick / 5
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{width - 25}" y2="{y:.1f}" stroke="#dddddd"/>')
        parts.append(f'<text x="{left - 8}" y="{y + 4:.1f}" text-anchor="end" font-family="sans-serif" font-size="11">{value:.2f}</text>')
    parts.extend([
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="black"/>',
        f'<line x1="{left}" y1="{bottom}" x2="{width - 25}" y2="{bottom}" stroke="black"/>',
    ])
    if reference is not None:
        y = bottom - (bottom - top) * reference / maximum
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{width - 25}" y2="{y:.1f}" stroke="#666666" stroke-dasharray="5,4"/>')
    for index, label in enumerate(labels):
        x_group = left + index * group_width + 8
        for serie_index, (name, color, values) in enumerate(series):
            value = values[index]
            bar_height = (bottom - top) * value / maximum
            x = x_group + serie_index * bar_width
            y = bottom - bar_height
            parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width - 4:.1f}" height="{bar_height:.1f}" fill="{color}"/>')
            parts.append(f'<text x="{x + (bar_width - 4) / 2:.1f}" y="{y - 5:.1f}" text-anchor="middle" font-family="sans-serif" font-size="10">{value:.2f}</text>')
        parts.append(f'<text x="{x_group + group_width / 2:.1f}" y="{bottom + 22}" text-anchor="middle" font-family="sans-serif" font-size="12">{escape(str(label))}</text>')
    for index, (name, color, _) in enumerate(series):
        x = left + index * 170
        parts.append(f'<rect x="{x}" y="{height - 35}" width="14" height="14" fill="{color}"/>')
        parts.append(f'<text x="{x + 20}" y="{height - 23}" font-family="sans-serif" font-size="12">{escape(name)}</text>')
    parts.append("</svg>")
    (OUTPUT / filename).write_text("\n".join(parts), encoding="utf-8")


def search_experiments():
    """Compara poda e mede profundidade completa sob orçamentos iguais."""
    exact_rows, depth_rows = [], []
    for n in range(5, 9):
        for sample in range(4):
            graph_seed = 2026 + n * 100 + sample
            game = random_game(random.Random(graph_seed), n, density=0.25)
            state = game.initial_state("v0", f"v{n - 1}")
            plain = search(game, state, prune=False)
            pruned = search(game, state, prune=True)
            assert plain.value == pruned.value
            for name, result in (("sem poda", plain), ("com poda", pruned)):
                exact_rows.append({
                    "n": n, "sample": sample, "graph_seed": graph_seed,
                    "variante": name, "arestas": game.edge_count,
                    "inicio_a": "v0", "inicio_b": f"v{n - 1}",
                    "ordenacao": "lexicografica", "valor": result.value,
                    "nos": result.nodes, "podas": result.cutoffs,
                    "segundos": f"{result.seconds:.9f}",
                })

    for n in (12, 16, 20):
        for sample in range(2):
            graph_seed = 7000 + n * 100 + sample
            game = random_game(random.Random(graph_seed), n, density=0.25)
            state = game.initial_state("v0", f"v{n - 1}")
            for budget in BUDGETS:
                for repetition in range(REPETITIONS):
                    variants = ((False, "sem poda"), (True, "com poda"))
                    if repetition % 2:
                        variants = tuple(reversed(variants))
                    for prune, name in variants:
                        result = iterative_deepening(
                            game, state, budget, prune=prune, order="heuristic"
                        )
                        depth_rows.append({
                            "n": n, "sample": sample, "graph_seed": graph_seed,
                            "repeticao": repetition + 1, "orcamento_s": budget,
                            "variante": name, "arestas": game.edge_count,
                            "inicio_a": "v0", "inicio_b": f"v{n - 1}",
                            "ordenacao": "heuristica", "profundidade": result.max_depth,
                            "atingiu_teto": int(result.max_depth >= len(state.remaining)),
                            "nos_iteracoes_concluidas": result.nodes,
                            "podas_iteracoes_concluidas": result.cutoffs,
                            "segundos": f"{result.seconds:.6f}",
                            "excedente_s": f"{max(0.0, result.seconds - budget):.6f}",
                        })
    save_csv("comparacao_poda.csv", exact_rows)
    save_csv("profundidade_tempo.csv", depth_rows)

    labels = [str(n) for n in range(5, 9)]
    grouped = defaultdict(list)
    for name in ("sem poda", "com poda"):
        for n in range(5, 9):
            values = [int(row["nos"]) for row in exact_rows if row["n"] == n and row["variante"] == name]
            grouped[name].append(sum(values) / len(values))
    svg_bar_chart(
        "Nós visitados pela busca exata (média)", labels,
        [("sem poda", "#d62728", grouped["sem poda"]),
         ("com poda", "#1f77b4", grouped["com poda"])],
        "comparacao_poda.svg", "nós visitados",
    )

    summary_rows = []
    for n in (12, 16, 20):
        for budget in BUDGETS:
            for name in ("sem poda", "com poda"):
                selected = [row for row in depth_rows if row["n"] == n and row["orcamento_s"] == budget and row["variante"] == name]
                depths = [int(row["profundidade"]) for row in selected]
                summary_rows.append({
                    "n": n, "orcamento_s": budget, "variante": name,
                    "media": sum(depths) / len(depths), "minimo": min(depths),
                    "maximo": max(depths), "execucoes": len(depths),
                    "atingiram_teto": sum(int(row["atingiu_teto"]) for row in selected),
                })
    save_csv("profundidade_resumo.csv", summary_rows)
    labels = [str(budget) for budget in BUDGETS]
    grouped = defaultdict(list)
    for name in ("sem poda", "com poda"):
        for budget in BUDGETS:
            selected = [row for row in depth_rows if row["orcamento_s"] == budget and row["variante"] == name]
            depths = [int(row["profundidade"]) for row in selected]
            grouped[name].append(sum(depths) / len(depths))
    svg_bar_chart(
        "Profundidade completamente explorada (média)", labels,
        [("sem poda", "#d62728", grouped["sem poda"]),
         ("com poda", "#1f77b4", grouped["com poda"])],
        "profundidade_tempo.svg", "profundidade",
    )


def match_experiments():
    """Mede a taxa de vitória da busca limitada, alternando os lados."""
    rows = []
    for n in (6, 8, 10):
        for sample in range(6):
            graph_seed = 5000 + n * 100 + sample
            game = random_game(random.Random(graph_seed), n, density=0.25)
            for swap in (False, True):
                a, b = (f"v{n - 1}", "v0") if swap else ("v0", f"v{n - 1}")
                state = game.initial_state(a, b)
                for opponent in ("random", "greedy"):
                    for side in ("A", "B"):
                        agents = ("search", opponent) if side == "A" else (opponent, "search")
                        search_wins_when = 0 if side == "A" else 1
                        seed = 10000 + n * 1000 + sample * 100 + int(swap) * 10
                        winner = play_match(game, state, *agents, depth=3, seed=seed, show=False)
                        rows.append({
                            "n": n, "sample": sample, "graph_seed": graph_seed,
                            "invertido": int(swap), "arestas": game.edge_count,
                            "inicio_a": a, "inicio_b": b, "adversario": opponent,
                            "lado_busca": side, "profundidade_busca": 3,
                            "ordenacao": "heuristica", "semente": seed,
                            "vencedor": "A" if winner == 0 else "B",
                            "vitoria_busca": int(winner == search_wins_when),
                        })
    save_csv("partidas.csv", rows)
    rates = []
    for opponent in ("random", "greedy"):
        groups = [("geral", "todos")] + [("lado", side) for side in ("A", "B")] + [("n", n) for n in (6, 8, 10)]
        for group_type, group_value in groups:
            games = [row for row in rows if row["adversario"] == opponent]
            if group_type == "lado":
                games = [row for row in games if row["lado_busca"] == group_value]
            elif group_type == "n":
                games = [row for row in games if row["n"] == group_value]
            wins = sum(int(row["vitoria_busca"]) for row in games)
            rates.append({
                "adversario": opponent, "agrupamento": group_type,
                "grupo": group_value, "partidas": len(games),
                "vitorias": wins, "taxa": wins / len(games),
            })
    save_csv("taxas_vitoria.csv", rates)
    overall = [row for row in rates if row["agrupamento"] == "geral"]
    svg_bar_chart(
        "Taxa de vitória da busca com profundidade 3",
        [row["adversario"] for row in overall],
        [("taxa de vitória", "#2ca02c", [row["taxa"] for row in overall])],
        "taxas_vitoria.svg", "taxa (0 a 1)", max_value=1.0, reference=0.5,
    )


def main():
    OUTPUT.mkdir(exist_ok=True)
    search_experiments()
    match_experiments()
    print(f"Experimentos concluídos. CSVs e figuras em {OUTPUT}/")


if __name__ == "__main__":
    main()
