# Nine Moons

An original single-player card game: a poker roguelike under a strange sky.

Play poker hands to beat a score target, then spend what you earn in the market
on Spirits, Charms, Omens and Relics that bend the rules. Each of the nine moons
has three trials, and the last one is an Eclipse with a rule of its own.

## Play

Play in the browser: https://par55555.github.io/nine-moons/

Or download the repository and open `index.html` in any modern browser. The whole game is that one file and it
runs offline. Settings, your saved run and the Almanac are kept in the browser's
local storage.

## What is in it

- Scoring is Glow × Tide, with twelve hand types that level up
- 52 Spirits in four rarities, scored left to right, with shiny variants
- Charms and Omens that change your cards, and permanent Relics
- Seven card enchantments, including effects that work while a card stays in your hand
- 15 Eclipse rules, optional dares, boons, bundles and a wishing well
- Seven starting decks, three difficulty levels, a daily seeded run and an endless mode
- Run saving, a collection screen and four colour themes

## Desktop app (macOS)

`app/` holds a small Python launcher that opens the game in a native window.

```
bash app/build_mac_app.sh
```

This creates a virtual environment, installs `pywebview` and `pyinstaller`, and
builds `app/dist/Nine Moons.app`. To run without building:

```
pip install pywebview
python app/nine_moons.py
```

## Credits

- Icons from [Game-icons.net](https://game-icons.net) by its contributors, used
  under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Colours were
  changed to fit the game.
- Typefaces: IM Fell English and IM Fell English SC by Igino Marini, and Hanken
  Grotesk by Hanken Design Co., all under the SIL Open Font License 1.1.

## License

The game's code is released under the MIT License (see `LICENSE`). The embedded
icons and typefaces keep their own licenses, listed under Credits.
