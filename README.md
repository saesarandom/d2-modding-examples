# Diablo 2 modding examples

Small, separate mods, from changing one cell to patching the engine. Each has its steps, exact old and new values, a rating from 1 to 5 and the game versions it is for.

- `examples/`: one JSON file per example.
- `rules.json`: how the rating works and what the version fields mean.
- `index.html`: a page to browse them. Run `python3 build.py`, then `python3 -m http.server`, and open http://localhost:8000.
- `check.py`: `python3 check.py <excel folder>` compares the old values with your own `.txt` tables.

## Use an example

Work on a copy of your game.

**Tables:** put the `.txt` tables in `data\global\excel` and start the game with `-direct -txt`. Most table edits are for 1.10 to 1.14.

**Code patches:** they are for the 1.06b source in [d2hausos](https://github.com/seperaGG/d2hausos) or the 1.14d source in [Redivivus](https://github.com/jaenster/redivivus), as `versions.for` says. Apply one with `git apply`, build the source, and run the result in your copy. Some examples need both a patch and tables.

Examples that add a new stat all use ID 359, or 359 and 360. To combine them, give each stat its own ID, in the table and in the code.

Check `versions.tested_in_game` first. If it is empty, nobody has tried that example in the game yet.

## Add an example

Copy a file in `examples/`, name it after its `id`, and run `check.py`. In `tables`, each `set` entry is column, old value, new value. For a row that starts as a copy of another one, `copy` names that row and the old values are its own. When several rows share the same `key`, `where` lists more columns that pick the right one. A bigger example can have a `guide`, a list of headings and texts that explain how it works. If the idea comes from someone else, name them and link the source in `credit`.

## Credits

- kidpaddle94 (whist): skill scrolls, stat bonuses and the stationary avatar, from the tutorials on [diablo2.org](https://diablo2.org/kb), and five simple examples based on ideas in [Whist Mod](https://d2mods.info/forum/viewtopic.php?t=58852). The stationary avatar goes back to an idea by Brother Laz.
- devurandom: twelve examples based on ideas in [BaseMod](https://d2mods.info/forum/viewtopic.php?p=495232#p495232).
- Medalmonkey (Derekplus): the spinning rings in one example, from the Spin Spell Pack on [derekplus.com](http://www.derekplus.com/). The art itself is not included.
- seperaGG for d2hausos and jaenster for Redivivus, the sources the code patches are made for.

## License

MIT, see `LICENSE`. It covers the texts, the page, the scripts and our own changes. The unchanged lines around each code patch come from the game, and Diablo II belongs to Blizzard Entertainment, which has no part in this project. No game files are included.

## Thank you

Without these people this wouldn't exist: KingPin, Necrolis, Nefarius, Lolet, Whist, Mnw1995, Misiek1294, Ogodei, Dav92, AFJ666, Kaladann, DarkQuake, Zekken and devurandom.
