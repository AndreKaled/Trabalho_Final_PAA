#!/usr/bin/env python3
"""Experimentos reproduzíveis para o Tron por sobrevivência.

Gera CSVs e figuras SVG em ``experimentos/`` usando apenas a biblioteca padrão.
"""

from collections import defaultdict
import csv
from html import escape
import math
from pathlib import Path
import random

from tron import iterative_deepening, play_match, random_game, search

OUTPUT = Path("experimentos")
EXACT_NS = (5, 6, 7, 8, 10, 12, 14, 16)
EXACT_SAMPLES = 4
DEPTH_NS = (12, 24, 48, 96)
DEPTH_SAMPLES = 2
BUDGETS = (0.005, 0.02, 0.1, 0.5, 2.0)
REPETITIONS = 3
MATCH_NS = (8, 12, 16, 20)
MATCH_SAMPLES = 6
MATCH_DEPTHS = (3, 4, 5)


def save_csv(name, rows):
    path = OUTPUT / name
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return path


def number_text(value, decimals=2):
    return f"{value:.{decimals}f}".replace(".", ",")


def superscript(number):
    return str(number).translate(str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻"))


def svg_line_chart(title, xs, series, filename, x_label, y_label,
                   y_max=None, y_step=None, log_x=False, log_y=False,
                   percent=False, reference=None, show_values=True):
    """Desenha linhas com marcadores; series = [(nome, cor, [valores])]."""
    width, height = 760, 430
    left, right, bottom, top = 85, 35, 335, 45
    x_min, x_max = (math.log10(min(xs)), math.log10(max(xs))) if log_x else (min(xs), max(xs))
    largest = max(max(values) for _, _, values in series)
    if log_y:
        y_max = 10 ** max(0, math.ceil(math.log10(largest)))
    elif y_max is None:
        y_step = y_step or 2
        y_max = max(y_step, math.ceil(largest / y_step) * y_step)

    def x_pos(value):
        value = math.log10(value) if log_x else value
        return left + (width - left - right) * (value - x_min) / (x_max - x_min)

    def y_pos(value):
        if log_y:
            return bottom - (bottom - top) * math.log10(value) / math.log10(y_max)
        return bottom - (bottom - top) * value / y_max

    def value_text(value, tick=False):
        if percent:
            return f"{100 * value:.0f}%".replace(".", ",") if tick else f"{100 * value:.1f}%".replace(".", ",")
        if log_y and tick:
            exponent = round(math.log10(value))
            return "1" if exponent == 0 else f"10{superscript(exponent)}"
        decimals = 0 if tick or (log_y and value >= 100) else 2
        return number_text(value, decimals)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{width / 2}" y="25" text-anchor="middle" font-family="sans-serif" font-size="17">{escape(title)}</text>',
        f'<text x="20" y="{(top + bottom) / 2}" transform="rotate(-90 20 {(top + bottom) / 2})" text-anchor="middle" font-family="sans-serif" font-size="13">{escape(y_label)}</text>',
        f'<text x="{(left + width - right) / 2}" y="380" text-anchor="middle" font-family="sans-serif" font-size="13">{escape(x_label)}</text>',
    ]
    if log_y:
        tick_values = [10 ** exponent for exponent in range(round(math.log10(y_max)) + 1)]
    else:
        y_step = y_step or y_max / 5
        tick_values = [tick * y_step for tick in range(int(round(y_max / y_step)) + 1)]
    for value in tick_values:
        y = y_pos(value)
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{width - right}" y2="{y:.1f}" stroke="#e1e1e1"/>')
        parts.append(f'<text x="{left - 9}" y="{y + 4:.1f}" text-anchor="end" font-family="sans-serif" font-size="11">{value_text(value, tick=True)}</text>')
    for value in xs:
        x = x_pos(value)
        label = number_text(value, 3).rstrip("0").rstrip(",") if log_x else str(value)
        parts.append(f'<text x="{x:.1f}" y="{bottom + 21}" text-anchor="middle" font-family="sans-serif" font-size="11">{label}</text>')
    parts.extend([
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#444444"/>',
        f'<line x1="{left}" y1="{bottom}" x2="{width - right}" y2="{bottom}" stroke="#444444"/>',
    ])
    if reference is not None:
        y = y_pos(reference)
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{width - right}" y2="{y:.1f}" stroke="#666666" stroke-dasharray="5,4"/>')
        parts.append(f'<text x="{width - right}" y="{y - 6:.1f}" text-anchor="end" font-family="sans-serif" font-size="10">{value_text(reference)}</text>')
    for series_index, (name, color, values) in enumerate(series):
        points = [(x_pos(x), y_pos(y)) for x, y in zip(xs, values)]
        path = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
        parts.append(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="2.5"/>')
        for index, ((x, y), value) in enumerate(zip(points, values)):
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="white" stroke="{color}" stroke-width="2"/>')
            if show_values:
                offset = -9 if series_index % 2 == 0 else 17
                if index == len(points) - 1:
                    offset = -9
                parts.append(f'<text x="{x:.1f}" y="{y + offset:.1f}" text-anchor="middle" font-family="sans-serif" font-size="10" fill="{color}">{value_text(value)}</text>')
    legend_width = 190 if len(series) <= 2 else 155
    for index, (name, color, _) in enumerate(series):
        x = left + index * legend_width
        parts.append(f'<line x1="{x}" y1="404" x2="{x + 25}" y2="404" stroke="{color}" stroke-width="2.5"/>')
        parts.append(f'<circle cx="{x + 12}" cy="404" r="4" fill="white" stroke="{color}" stroke-width="2"/>')
        parts.append(f'<text x="{x + 32}" y="408" font-family="sans-serif" font-size="12">{escape(name)}</text>')
    parts.append("</svg>")
    (OUTPUT / filename).write_text("\n".join(parts), encoding="utf-8")


def search_experiments():
    """Compara poda e mede profundidade completa sob orçamentos iguais."""
    exact_rows, depth_rows = [], []
    for n in EXACT_NS:
        for sample in range(EXACT_SAMPLES):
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
        print(f"Busca exata concluída para n={n}", flush=True)

    for n in DEPTH_NS:
        for sample in range(DEPTH_SAMPLES):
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
        print(f"Busca sob orçamento concluída para n={n}", flush=True)
    save_csv("comparacao_poda.csv", exact_rows)
    save_csv("profundidade_tempo.csv", depth_rows)

    grouped = defaultdict(list)
    for name in ("sem poda", "com poda"):
        for n in EXACT_NS:
            values = [int(row["nos"]) for row in exact_rows if row["n"] == n and row["variante"] == name]
            grouped[name].append(sum(values) / len(values))
    svg_line_chart(
        "Nós visitados pela busca exata (média)", list(EXACT_NS),
        [("sem poda", "#d62728", grouped["sem poda"]),
         ("com poda", "#1f77b4", grouped["com poda"])],
        "comparacao_poda.svg", "n (vértices)", "nós visitados (escala logarítmica)",
        log_y=True,
    )

    summary_rows = []
    for n in DEPTH_NS:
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
    grouped = defaultdict(list)
    for name in ("sem poda", "com poda"):
        for budget in BUDGETS:
            selected = [row for row in depth_rows if row["orcamento_s"] == budget and row["variante"] == name]
            depths = [int(row["profundidade"]) for row in selected]
            grouped[name].append(sum(depths) / len(depths))
    largest = max(max(values) for values in grouped.values())
    y_step = 2 if largest <= 12 else 5
    svg_line_chart(
        "Profundidade completamente explorada (média geral)", list(BUDGETS),
        [("sem poda", "#d62728", grouped["sem poda"]),
         ("com poda", "#1f77b4", grouped["com poda"])],
        "profundidade_tempo.svg", "orçamento de tempo (s, escala logarítmica)",
        "profundidade", y_step=y_step, log_x=True,
    )

    by_size = []
    for n, color in zip(DEPTH_NS, ("#1f77b4", "#ff7f0e", "#2ca02c", "#9467bd")):
        values = []
        for budget in BUDGETS:
            selected = [
                row for row in depth_rows
                if row["n"] == n and row["orcamento_s"] == budget and row["variante"] == "com poda"
            ]
            values.append(sum(int(row["profundidade"]) for row in selected) / len(selected))
        by_size.append((f"n = {n}", color, values))
    svg_line_chart(
        "Profundidade com poda, separada por tamanho", list(BUDGETS), by_size,
        "profundidade_vertices.svg", "orçamento de tempo (s, escala logarítmica)",
        "profundidade", y_step=y_step, log_x=True, show_values=False,
    )

    totals = {
        name: sum(int(row["nos"]) for row in exact_rows if row["variante"] == name)
        for name in ("sem poda", "com poda")
    }
    print(f"Totais da busca exata: {totals}", flush=True)


def match_experiments():
    """Mede a taxa de vitória em diferentes profundidades e lados."""
    rows = []
    for n in MATCH_NS:
        for sample in range(MATCH_SAMPLES):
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
                        for depth in MATCH_DEPTHS:
                            winner = play_match(game, state, *agents, depth=depth, seed=seed, show=False)
                            rows.append({
                                "n": n, "sample": sample, "graph_seed": graph_seed,
                                "invertido": int(swap), "arestas": game.edge_count,
                                "inicio_a": a, "inicio_b": b, "adversario": opponent,
                                "lado_busca": side, "profundidade_busca": depth,
                                "ordenacao": "heuristica", "semente": seed,
                                "vencedor": "A" if winner == 0 else "B",
                                "vitoria_busca": int(winner == search_wins_when),
                            })
        print(f"Partidas concluídas para n={n}", flush=True)
    save_csv("partidas.csv", rows)

    rates = []
    for depth in MATCH_DEPTHS:
        for opponent in ("random", "greedy"):
            groups = [("geral", "todos")] + [("lado", side) for side in ("A", "B")] + [("n", n) for n in MATCH_NS]
            for group_type, group_value in groups:
                games = [
                    row for row in rows
                    if row["adversario"] == opponent and row["profundidade_busca"] == depth
                ]
                if group_type == "lado":
                    games = [row for row in games if row["lado_busca"] == group_value]
                elif group_type == "n":
                    games = [row for row in games if row["n"] == group_value]
                wins = sum(int(row["vitoria_busca"]) for row in games)
                rates.append({
                    "adversario": opponent, "profundidade": depth,
                    "agrupamento": group_type, "grupo": group_value,
                    "partidas": len(games), "vitorias": wins, "taxa": wins / len(games),
                })
    save_csv("taxas_vitoria.csv", rates)

    for side_specific in (False, True):
        series = []
        if side_specific:
            definitions = (
                ("random", "A", "#1b7837"), ("random", "B", "#7fbf7b"),
                ("greedy", "A", "#d94801"), ("greedy", "B", "#fdae6b"),
            )
        else:
            definitions = (("random", None, "#2ca02c"), ("greedy", None, "#ff7f0e"))
        for opponent, side, color in definitions:
            values = []
            for depth in MATCH_DEPTHS:
                selected = [
                    row for row in rates
                    if row["adversario"] == opponent and row["profundidade"] == depth
                    and row["agrupamento"] == ("lado" if side else "geral")
                    and (side is None or row["grupo"] == side)
                ]
                values.append(selected[0]["taxa"])
            opponent_name = "aleatório" if opponent == "random" else "guloso"
            name = f"{opponent_name} — {side}" if side else opponent_name
            series.append((name, color, values))
        svg_line_chart(
            "Taxa de vitória por profundidade e lado" if side_specific else "Taxa de vitória por profundidade da busca",
            list(MATCH_DEPTHS), series,
            "taxas_vitoria_lado.svg" if side_specific else "taxas_vitoria.svg",
            "profundidade da busca", "taxa de vitória",
            y_max=1.0, y_step=0.2, percent=True, reference=0.5,
            show_values=not side_specific,
        )


def main():
    OUTPUT.mkdir(exist_ok=True)
    search_experiments()
    match_experiments()
    print(f"Experimentos concluídos. CSVs e figuras em {OUTPUT}/", flush=True)


if __name__ == "__main__":
    main()
