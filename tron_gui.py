#!/usr/bin/env python3
"""Interface Tkinter do exemplo toy: python3 tron.py gui."""

import io
import tkinter as tk
from contextlib import redirect_stdout
from tkinter import messagebox
from tkinter.scrolledtext import ScrolledText

from tron import analyze_moves, game_from_ascii, search, toy_game


class TronApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.game, self.initial = toy_game()
        self.state = self.initial
        self.history: list[tuple[object, str]] = []
        self.moves_made: list[str] = []

        root.title("Tron por sobrevivência — exemplo combinatório")
        root.configure(bg="#f4f6f8")
        root.columnconfigure(1, weight=1)
        root.rowconfigure(0, weight=1)

        board_frame = tk.LabelFrame(root, text="Tabuleiro: * livre | # utilizado", padx=16, pady=16)
        board_frame.grid(row=0, column=0, sticky="ns", padx=12, pady=12)
        self.canvas = tk.Canvas(board_frame, width=300, height=300, bg="#dee2e6", highlightthickness=0)
        self.canvas.pack()

        editor = tk.LabelFrame(board_frame, text="Editor: # vazio, * livre, A/B início")
        editor.pack(fill="x", pady=(12, 0))
        self.editor = tk.Text(editor, width=30, height=6, font=("TkFixedFont", 10))
        self.editor.pack(padx=6, pady=6)
        self.editor.insert("1.0", "###B#\n###y#\n#v#x#\n#uAw#\n#####")
        editor_buttons = tk.Frame(editor)
        editor_buttons.pack(pady=(0, 6))
        tk.Button(editor_buttons, text="Aplicar tabuleiro", command=self.apply_board).pack(side="left", padx=4)
        tk.Button(editor_buttons, text="Exemplo original", command=self.load_toy).pack(side="left", padx=4)

        side = tk.Frame(root, bg="#f4f6f8")
        side.grid(row=0, column=1, sticky="nsew", padx=(0, 12), pady=12)
        side.columnconfigure(0, weight=1)
        side.rowconfigure(4, weight=1)

        self.info = tk.Label(side, justify="left", anchor="w", font=("TkDefaultFont", 11))
        self.info.grid(row=0, column=0, sticky="ew", pady=(0, 8))

        self.moves = tk.LabelFrame(side, text="Caminhos da vez — análise da busca")
        self.moves.grid(row=1, column=0, sticky="ew", pady=8)

        controls = tk.Frame(side)
        controls.grid(row=2, column=0, sticky="ew", pady=4)
        tk.Button(controls, text="Desfazer", command=self.undo).pack(side="left", padx=(0, 6))
        tk.Button(controls, text="Reiniciar", command=self.reset).pack(side="left")
        tk.Label(controls, text="Profundidade (0=exata):").pack(side="left", padx=(12, 4))
        self.depth_var = tk.IntVar(value=0)
        tk.Spinbox(
            controls, from_=0, to=8, width=3,
            textvariable=self.depth_var, command=self.refresh,
        ).pack(side="left")

        self.history_label = tk.Label(side, justify="left", anchor="w", wraplength=430)
        self.history_label.grid(row=3, column=0, sticky="ew", pady=8)

        trace_frame = tk.LabelFrame(side, text="Árvore da busca na posição atual")
        trace_frame.grid(row=4, column=0, sticky="nsew", pady=8)
        self.trace = ScrolledText(trace_frame, width=52, height=18, font=("TkFixedFont", 10))
        self.trace.pack(fill="both", expand=True)

        self.refresh()

    def play(self, move: str) -> None:
        if move not in self.game.moves(self.state):
            return
        self.history.append((self.state, f"{self.game.player_name(self.state.turn)}→{move}"))
        self.state = self.game.apply(self.state, move)
        self.moves_made.append(self.history[-1][1])
        self.refresh()

    def undo(self) -> None:
        if self.history:
            self.state, _ = self.history.pop()
            self.moves_made.pop()
            self.refresh()

    def reset(self) -> None:
        self.state = self.initial
        self.history.clear()
        self.moves_made.clear()
        self.refresh()

    def apply_board(self) -> None:
        try:
            self.game, self.initial = game_from_ascii(
                self.editor.get("1.0", "end").splitlines()
            )
            self.depth_var.set(4 if len(self.initial.remaining) > 8 else 0)
            self.reset()
        except ValueError as error:
            messagebox.showerror("Tabuleiro inválido", str(error))

    def load_toy(self) -> None:
        self.game, self.initial = toy_game()
        self.editor.delete("1.0", "end")
        self.editor.insert("1.0", "###B#\n###y#\n#v#x#\n#uAw#\n#####")
        self.depth_var.set(0)
        self.reset()

    def draw_board(self) -> None:
        self.canvas.delete("all")
        positions = {coord: vertex for vertex, coord in self.game.layout.items()}
        row_count = max(row for row, _ in positions) + 1
        column_count = max(column for _, column in positions) + 1
        gap = 4
        size = max(2, min(
            90,
            (260 - (column_count - 1) * gap) // column_count,
            (260 - (row_count - 1) * gap) // row_count,
        ))
        board_width = column_count * size + (column_count - 1) * gap
        board_height = row_count * size + (row_count - 1) * gap
        start_x = (300 - board_width) // 2
        start_y = (300 - board_height) // 2

        for (row, column), vertex in sorted(positions.items()):
            x1 = start_x + column * (size + gap)
            y1 = start_y + row * (size + gap)
            x2, y2 = x1 + size, y1 + size
            free = vertex in self.state.remaining
            player = next((p for p in (0, 1) if self.state.positions[p] == vertex), None)
            outline = "#0077b6" if player == 0 else "#e09f3e" if player == 1 else "#6c757d"
            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                fill="#b7e4c7" if free else "#495057",
                outline=outline,
                width=max(1, min(5, size // 10)) if player is not None else 1,
                tags=(f"block:{vertex}",),
            )
            self.canvas.create_text(
                (x1 + x2) / 2, (y1 + y2) / 2,
                text="*" if free else "#",
                fill="#14213d" if free else "white",
                font=("TkDefaultFont", max(8, min(28, size // 2)), "bold"),
                tags=(f"block:{vertex}",),
            )
            self.canvas.tag_bind(f"block:{vertex}", "<Button-1>", lambda _e, m=vertex: self.play(m))

    def refresh(self) -> None:
        self.draw_board()
        current = self.game.player_name(self.state.turn)
        connections = ", ".join(
            f"{u}-{v}" for u in sorted(self.game.adj) for v in sorted(self.game.adj[u]) if u < v
        )
        self.info.config(
            text=(
                f"Conexões: {connections}\n"
                f"{self.game.player_name(0)} (azul): {self.state.positions[0]}    "
                f"{self.game.player_name(1)} (laranja): {self.state.positions[1]}\n"
                f"Vez: {current}    Livres: {', '.join(sorted(self.state.remaining)) or 'nenhum'}"
            )
        )
        self.history_label.config(text="Histórico: " + (" → ".join(self.moves_made) or "posição inicial"))

        try:
            depth_value = self.depth_var.get()
            if not 0 <= depth_value <= 8:
                raise ValueError
        except (tk.TclError, ValueError):
            depth_value = 0
            self.depth_var.set(0)
        depth = depth_value or None

        for child in self.moves.winfo_children():
            child.destroy()
        if self.game.terminal(self.state):
            winner = self.game.player_name(self.game.winner(self.state))
            tk.Label(self.moves, text=f"Fim da partida: {winner} venceu.", font=("TkDefaultFont", 11, "bold")).pack(padx=8, pady=8)
        else:
            for move, value in analyze_moves(self.game, self.state, depth).items():
                if depth is None:
                    label = "VENCE" if value == 1 else "PERDE"
                else:
                    label = f"valor {value:+.2f}"
                tk.Button(
                    self.moves,
                    text=f"{current} → {move}    {label}",
                    bg="#d8f3dc" if value > 0 else "#f8d7da" if value < 0 else "#e9ecef",
                    activebackground="#b7e4c7" if value > 0 else "#f1b0b7",
                    anchor="w",
                    command=lambda m=move: self.play(m),
                ).pack(fill="x", padx=8, pady=4)

        output = io.StringIO()
        with redirect_stdout(output):
            search(self.game, self.state, depth, trace=True)
        self.trace.configure(state="normal")
        self.trace.delete("1.0", "end")
        self.trace.insert("1.0", output.getvalue())
        self.trace.configure(state="disabled")


def main() -> None:
    try:
        root = tk.Tk()
    except tk.TclError as error:
        raise SystemExit(f"Não foi possível abrir a interface. Configure DISPLAY/X11: {error}")
    TronApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
