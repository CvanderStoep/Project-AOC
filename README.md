# Project AOC

Mijn oplossingen voor [Advent of Code](https://adventofcode.com), per jaar in een eigen map (`adventofcode2015` t/m `adventofcode2026`).

## Testen draaien vanuit een terminal

De tests gebruiken `unittest` uit de standaardbibliotheek. Gebruik de Python uit de virtuele omgeving van het project (`.venv`), of activeer die eerst met `source .venv/bin/activate`.

Draai alle tests van een jaar vanuit de map van dat jaar:

```sh
cd adventofcode2026
python -m unittest discover -v -s test -t .
```

Eén testbestand of één losse test:

```sh
cd adventofcode2026
python -m unittest -v test.test_day2
python -m unittest -v test.test_day2.Day2Test.test_travel_distance_roygbv
```

Dit werkt op dezelfde manier voor de andere jaren met tests: `adventofcode2020`, `adventofcode2022` en `adventofcode2023`.

Voor 2026 kan het ook vanuit de hoofdmap van het project (`Project AOC`), zoals VS Code het doet. Vanuit `adventofcode2026` zelf geeft dit `Start directory is not importable`; gebruik daar het eerste commando.

Het eerste commando gaat vanuit elke map in het project naar de hoofdmap:

```sh
cd "$(git rev-parse --show-toplevel)"
python -m unittest discover -v -s adventofcode2026/test -t .
```

De tests lezen soms invoer uit `test/input/`. Die bestanden staan niet in git (puzzelinvoer wordt niet gedeeld), dus zet ze daar zelf neer.
