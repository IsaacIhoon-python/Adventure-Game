# Adventure Game — "The Lost Ghost Forest Treasure"

A text-based interactive adventure game written in Python with branching choices, case-insensitive input handling, and replay support.

## Run Locally

```bash
python3 adventure_game.py
```

## Fixes Made

- Renamed `Adventure Game` to `adventure_game.py` with a proper `.py` extension.
- Stripped leading/trailing whitespace on user choices so accidental spaces don't cause invalid moves.
- Wrapped execution in `main()` with an `if __name__ == "__main__":` guard and graceful exit on `EOFError`/`KeyboardInterrupt`.

## License

MIT — see [LICENSE](LICENSE).
