# Tiny Chess — a 4 KB Python chess engine

A complete chess engine in a single Python file: `main.py` is **4,032 bytes**,
standard library only, no dependencies.

## What's inside

- 0x88 board representation with incremental evaluation
- Negamax search with alpha-beta pruning and quiescence search
- Null-move pruning, check extensions, transposition table
- Piece-square tables (packed into a compressed byte string) with tapered scoring
- Repetition awareness and mate-distance scoring, so won endgames get converted
  instead of shuffled into draws
- Deterministic: fixed node budget, no wall-clock, no unseeded randomness

## Background

Built for a size-constrained engine competition (4,096-byte limit, in the spirit
of sunfish). Iterated through 18 versions, each measured in practice trials
against a fixed gauntlet of anchor engines; the submitted version reached a
practice rating of about 1,451.

Known simplifications, traded for bytes: queen-only promotions and no
en-passant generation.

## Try it

No dependencies, Python 3 only. Print the engine's best move for the
starting position, or for any FEN you pass in:

```sh
python3 demo.py
# b1c3

python3 demo.py "6k1/5ppp/8/8/8/8/5PPP/4R1K1 w - - 0 1"
# e1e8  (mate in one)
```

`demo.py` is a small local wrapper. The competition entry itself,
`main.py`, speaks to a game harness over HTTP: set `MAKEFUN_ENV_URL` to
the harness base URL and run `python3 main.py`. It fetches the position
as FEN, searches, and posts its move back in UCI notation.

## License

MIT — see `LICENSE`.
