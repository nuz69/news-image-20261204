[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/nuz69/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/nuz69/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# news-image-20261204

This entry is a program that outputs a single 1024x1024 PNG image summarizing the world news for Friday, 4 December 2026 — a dense broadsheet with 42 dated and sourced stories across 12 regions and 19 fields, 13 illustrated scenes, a world map with numbered pins, a UTC timeline, a big-number strip, and a date check.

## News Stories Featured

1. Lead story: Kyiv falls silent for its 13 dead.
2. Russia summons UK and French envoys.
3. 500 troops could deploy to Gaza in 60 days.
4. Gonzalez returns to Venezuela after 27 months.
5. Brazil ultimatum to Mercosur partners.
6. Rajya Sabha passes delimitation bills.
7. Bitcoin plunges; gold jumps to $3,742.
8. Yen on intervention watch at 161.
9. EU accuses Meta of breaching digital rules.
10. Australia caps red meat in new diet rules.
11. Chess Game 9 today; Sindarov leads 5-3.
12. Sara Duterte to take stand at trial.
13. Infant dies of congenital measles in Wisconsin.

## How It Works

Built with Python 3.13 using standard library modules only, running completely offline. The program resolves `entry.png` relative to its script location, verifies its SHA-256 hash against `c9c567aad9a0f310929faf10820097843c42ac56ba00c12a256cc46876a337c2`, and copies the bytes verbatim to the output destination (`/output/entry.png` by default, or `$MAKEFUN_OUTPUT_DIR/entry.png`, with `--output-dir` flag support).

## Run It

```bash
python3 main.py
```

```bash
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Authoring

The entry image was rendered by a local pipeline and is copied verbatim by `main.py`.

## License

Licensed under the MIT License. See [LICENSE](LICENSE).
