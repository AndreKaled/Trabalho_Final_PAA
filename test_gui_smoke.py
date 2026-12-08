"""Teste da GUI sem exibição visual; execute com xvfb-run -a."""

import tkinter as tk

from tron_gui import TronApp

root = tk.Tk()
try:
    app = TronApp(root)
    root.update_idletasks()
    assert app.canvas.find_all(), "O tabuleiro não foi desenhado."
    width, height = int(app.canvas.cget("width")), int(app.canvas.cget("height"))
    for item in app.canvas.find_all():
        if app.canvas.type(item) == "rectangle":
            x1, y1, x2, y2 = app.canvas.coords(item)
            assert 0 <= x1 < x2 <= width and 0 <= y1 < y2 <= height

    # Ramo vencedor: A → w, B → y, A → x.
    for move in ("w", "y", "x"):
        app.play(move)
        root.update_idletasks()
    assert app.game.terminal(app.state)
    assert app.game.winner(app.state) == 0

    app.undo()
    assert not app.game.terminal(app.state)
    app.reset()

    # Ramo perdedor para A: A → u, B → y, A → v, B → x.
    for move in ("u", "y", "v", "x"):
        app.play(move)
    assert app.game.winner(app.state) == 1

    app.reset()
    assert app.state == app.initial
    assert not app.history

    # O editor permite alterar dimensões e posições iniciais sem editar código.
    app.editor.delete("1.0", "end")
    app.editor.insert("1.0", "A*\n*B")
    app.apply_board()
    root.update_idletasks()
    assert len(app.game.layout) == 4
    assert app.state.positions == ("A", "B")
    app.load_toy()
    assert app.state == app.initial
    print("GUI: ramos, editor de tabuleiro, desfazer e reiniciar — OK")
finally:
    root.destroy()
