import random
import unittest

from tnt_run import area_heuristic, analyze_moves, game_from_ascii, play_match, random_game, render_state, search, toy_game


class TntRunTests(unittest.TestCase):
    def setUp(self):
        self.game, self.initial = toy_game()

    def test_toy_rules_and_winning_branch(self):
        self.assertEqual(self.initial.remaining, frozenset({"A", "B", "u", "v", "w"}))
        self.assertEqual(self.game.moves(self.initial), ("B", "u"))

        state = self.game.apply(self.initial, "B")  # x → B
        state = self.game.apply(state, "w")         # c → w
        state = self.game.apply(state, "v")         # x → v
        self.assertEqual(self.game.winner(state), 0)  # x vence

    def test_toy_losing_branch(self):
        state = self.game.apply(self.initial, "u")  # x → u
        state = self.game.apply(state, "w")         # c → w
        state = self.game.apply(state, "A")         # x → A
        state = self.game.apply(state, "v")         # c → v
        self.assertEqual(self.game.winner(state), 1)  # c vence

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
        self.assertEqual(analysis, {"B": 1, "u": -1})
        output = render_state(self.game, self.initial, analysis)
        # Na CLI, x e c ficam na legenda; suas casas usadas aparecem como #.
        for row in ("#####", "###*#", "#*#*#"):
            self.assertIn(row, output)
        self.assertIn("x → B: vence", output)
        self.assertIn("x → u: perde", output)

    def test_custom_ascii_board(self):
        game, state = game_from_ascii(["x**", "***", "**c"])
        self.assertEqual(state.positions, ("x", "c"))
        self.assertEqual(len(state.remaining), 7)
        self.assertEqual(game.moves(state), ("r0c1", "r1c0"))
        self.assertEqual(game.edge_count, 12)
        with self.assertRaises(ValueError):
            game_from_ascii(["x*", "**"])

    def test_illegal_move(self):
        with self.assertRaises(ValueError):
            self.game.apply(self.initial, "A")


if __name__ == "__main__":
    unittest.main()
