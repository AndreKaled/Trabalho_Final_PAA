import random
import time
import unittest
from unittest.mock import patch

from tron import (
    Game,
    SearchTimeout,
    area_heuristic,
    analyze_moves,
    game_from_ascii,
    iterative_deepening,
    order_moves,
    play_match,
    random_game,
    render_state,
    search,
    toy_game,
)


class TronTests(unittest.TestCase):
    def setUp(self):
        self.game, self.initial = toy_game()

    def test_toy_rules_and_winning_branch(self):
        self.assertEqual(self.initial.remaining, frozenset({"u", "v", "w", "x", "y"}))
        self.assertEqual(self.game.moves(self.initial), ("u", "w"))

        state = self.game.apply(self.initial, "w")  # A → w
        state = self.game.apply(state, "y")         # B → y
        state = self.game.apply(state, "x")         # A → x; B fica sem jogada
        self.assertEqual(self.game.winner(state), 0)

    def test_toy_losing_branch(self):
        state = self.game.apply(self.initial, "u")  # A → u
        state = self.game.apply(state, "y")         # B → y
        state = self.game.apply(state, "v")         # A → v
        state = self.game.apply(state, "x")         # B → x; A fica sem jogada
        self.assertEqual(self.game.winner(state), 1)

    def test_exact_search(self):
        plain = search(self.game, self.initial, prune=False)
        pruned = search(self.game, self.initial, prune=True)
        self.assertEqual(plain.value, pruned.value)
        self.assertEqual(plain.value, 1)

    def test_area_heuristic(self):
        self.assertAlmostEqual(area_heuristic(self.game, self.initial), 1 / 4)

    def test_match(self):
        winner = play_match(self.game, self.initial, "search", "greedy", show=False)
        self.assertEqual(winner, 0)

    def test_exact_algorithms_agree_on_random_graphs(self):
        rng = random.Random(42)
        for n in range(4, 8):
            game = random_game(rng, n, density=0.3)
            state = game.initial_state("v0", f"v{n - 1}")
            plain = search(game, state, prune=False)
            pruned = search(game, state, prune=True)
            self.assertEqual(plain.value, pruned.value)
            self.assertLessEqual(pruned.nodes, plain.nodes)

    def test_board_and_move_analysis(self):
        analysis = analyze_moves(self.game, self.initial)
        self.assertEqual(analysis, {"u": -1, "w": 1})
        output = render_state(self.game, self.initial, analysis)
        for row in ("#####", "###*#", "#*#*#"):
            self.assertIn(row, output)
        self.assertIn("A → w: vence", output)
        self.assertIn("A → u: perde", output)

    def test_custom_ascii_board(self):
        game, state = game_from_ascii(["A**", "***", "**B"])
        self.assertEqual(state.positions, ("A", "B"))
        self.assertEqual(len(state.remaining), 7)
        self.assertEqual(game.moves(state), ("r0c1", "r1c0"))
        self.assertEqual(game.edge_count, 12)
        with self.assertRaises(ValueError):
            game_from_ascii(["A*", "**"])

    def test_illegal_move(self):
        with self.assertRaises(ValueError):
            self.game.apply(self.initial, "A")

    def test_iterative_deepening(self):
        result = iterative_deepening(self.game, self.initial, time_limit=1.0)
        self.assertEqual(result.value, 1)
        self.assertGreaterEqual(result.max_depth, 1)
        self.assertLessEqual(result.seconds, 1.0)

    def test_search_deadline(self):
        with self.assertRaises(SearchTimeout):
            search(self.game, self.initial, deadline=time.perf_counter() - 1)
        with patch("tron.time.perf_counter", side_effect=[0, 0, 0.1]):
            with self.assertRaises(SearchTimeout):
                search(self.game, self.initial, deadline=0.05)

    def test_iterative_deepening_terminal(self):
        game = Game(["a", "b"], [])
        state = game.initial_state("a", "b")
        result = iterative_deepening(game, state, time_limit=1.0)
        self.assertEqual(result.value, -1)
        self.assertEqual(result.nodes, 1)
        self.assertEqual(result.terminals, 1)

    def test_iterative_deepening_validates_limits(self):
        with self.assertRaises(ValueError):
            iterative_deepening(self.game, self.initial, time_limit=-1)
        with self.assertRaises(ValueError):
            iterative_deepening(self.game, self.initial, time_limit=1, max_depth=0)

    def test_analyze_moves_uses_root_depth(self):
        expected = {
            move: -search(self.game, self.game.apply(self.initial, move), 1).value
            for move in self.game.moves(self.initial)
        }
        self.assertEqual(analyze_moves(self.game, self.initial, depth=2), expected)

    def test_heuristic_move_order_prioritizes_immediate_win(self):
        moves = self.game.moves(self.initial)
        self.assertEqual(order_moves(self.game, self.initial, moves, "heuristic")[0], "w")
        plain = search(self.game, self.initial, order="lexicographic")
        ordered = search(self.game, self.initial, order="heuristic")
        self.assertEqual(plain.value, ordered.value)


if __name__ == "__main__":
    unittest.main()
