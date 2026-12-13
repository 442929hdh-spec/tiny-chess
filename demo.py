#!/usr/bin/env python3
"""Run Tiny Chess locally: print the engine's best move for a FEN.

Usage:
    python3 demo.py                 # starting position
    python3 demo.py "<FEN>"         # any position, side to move plays

main.py is the 4 KB competition entry and talks to a game harness over
HTTP, so this wrapper loads its engine code without starting that loop
and drives the same search directly.
"""
import sys
from pathlib import Path

src = Path(__file__).with_name("main.py").read_text()
# Drop the final main() call so importing the engine does not start
# the HTTP harness loop.
src = src.rsplit("\nmain()", 1)[0]
engine = {}
exec(compile(src, "main.py", "exec"), engine)

START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"


def best_move(fen):
    P, G, U, A, S, O = (engine[k] for k in "PGUASO")
    engine["HC"].clear()
    engine["TT"].clear()
    P(fen)
    legal = []
    for m in G(engine["side"]):
        U(m, 0)
        # Same legality test as main(): after U flips the side to move,
        # the mover's king must not be under attack.
        if not A(engine["K"][engine["side"] ^ 1], engine["side"] == 0):
            legal.append(m)
        U(m, 1)
    if not legal:
        return None
    best, best_score = legal[0], -10**18
    engine["N"] = 0
    snapshot = bytes(engine["B"])
    for depth in range(15):
        engine["Z"] = depth
        try:
            O(legal)
            cand, cand_score = best, -10**18
            for m in legal:
                U(m, 0)
                score = -S(depth, -10**9, 10**9)
                U(m, 1)
                if score > cand_score:
                    cand, cand_score = m, score
            best, best_score = cand, cand_score
        except OSError:
            engine["B"][:] = snapshot
            break
    m = best
    move = "%c%d%c%d" % (97 + (m & 7), (m >> 4 & 7) + 1,
                          97 + (m >> 7 & 7), (m >> 11 & 7) + 1)
    return move + ("q" if m >> 14 else "")


if __name__ == "__main__":
    fen = sys.argv[1] if len(sys.argv) > 1 else START
    move = best_move(fen)
    print(move if move else "no legal move (checkmate or stalemate)")
