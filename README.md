# Diablo 2 modding examples

Small, separate mods, from changing one cell to patching the engine. Each has its steps, exact old and new values, a rating from 1 to 5 and the game versions it is for.

- `examples/`: one JSON file per example.
- `rules.json`: how the rating works and what the version fields mean.
- `index.html`: a page to browse them. Run `python3 build.py`, then `python3 -m http.server`, and open http://localhost:8000.
- `check.py`: `python3 check.py <excel folder>` compares the old values with your own `.txt` tables.

## Use an example

Work on a copy of your game. Put the `.txt` tables in `data\global\excel` and start the game with `-direct -txt`. Most table edits are for 1.10 to 1.14. Code patches are for the 1.06b source in [d2hausos](https://github.com/seperaGG/d2hausos) or the 1.14d source in [Redivivus](https://github.com/jaenster/redivivus).

Check `versions.tested_in_game` first. If it is empty, nobody has tried that example in the game yet.

## Add an example

Copy a file in `examples/`, name it after its `id`, and run `check.py`. In `tables`, each `set` entry is column, old value, new value. For a row that starts as a copy of another one, `copy` names that row and the old values are its own. When several rows share the same `key`, `where` lists more columns that pick the right one. If the idea comes from someone else, name them and link the source in `credit`.

## Credits

- kidpaddle94 (whist): skill scrolls, stat bonuses and the stationary avatar, from the tutorials on [diablo2.org](https://diablo2.org/kb), and five simple examples based on ideas in [Whist Mod](https://d2mods.info/forum/viewtopic.php?t=58852).
- devurandom: four examples based on ideas in [BaseMod](https://d2mods.info/forum/viewtopic.php?p=495232#p495232).

## License

MIT, see `LICENSE`. It covers the texts, the page, the scripts and our own changes. The unchanged lines around each code patch come from the game, and Diablo II belongs to Blizzard Entertainment, which has no part in this project. No game files are included.
