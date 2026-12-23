# Weapon specs and recoil processing

This is an ideal recoil pattern for all weapons. It has not changed for 5–6 years and moves the crosshair perfectly against the direction of recoil.

This publication folder contains a copy of `specs.json`, the two requested functions in `functions.py`, and this README. The original program and `weapon_data/specs.json` are unchanged. No image files are included.

## English

### Data and loading

`specs.json` is a JSON list of weapon records. `load_weapons(weapon_filename)` reads `./weapon_data/<weapon_filename>.json`, returns the records and initial weapon index (`0`), and tries to attach each weapon image as an `image` field. The image files and image-loading helper are not included here; image loading is only a dependency of this extracted function.

For recoil processing, `process_no_recoil()` selects a record by `current_weapon_index` and reads its top-level `x`, `y`, and `time_points` arrays. `x` and `y` are cumulative pattern coordinates; `time_points` are cumulative milliseconds. These arrays are expected to have matching lengths.

### Sensitivity

`INGAME_SENSE` means the in-game mouse sensitivity used by this calculation. My in-game sensitivity is `2.54`; set your own value in `INGAME_SENSE`. Each point's movement is calculated as the difference from the previous cumulative coordinate, with its sign reversed, then divided by this sensitivity:

```text
dx = -(x[i] - previous_x) / INGAME_SENSE
dy = -(y[i] - previous_y) / INGAME_SENSE
```

These are in-game settings:

| Scope | Multiplier |
| --- | ---: |
| 2x | 1.1 |
| 3x | 1.2 |
| 4x | 1.3 |

## Русский

### Данные и загрузка

`specs.json` — JSON-список записей об оружии. `load_weapons(weapon_filename)` читает `./weapon_data/<weapon_filename>.json`, возвращает список записей и начальный индекс оружия (`0`), а также пытается добавить каждой записи поле `image`. Файлы изображений и функция их загрузки сюда не включены; загрузка изображений — только внешняя зависимость извлечённой функции.

Для обработки отдачи `process_no_recoil()` выбирает запись по `current_weapon_index` и читает массивы верхнего уровня `x`, `y` и `time_points`. `x` и `y` — накопленные координаты паттерна, `time_points` — накопленное время в миллисекундах. Предполагается, что длины массивов совпадают.

### Сенса

`INGAME_SENSE` — сенса внутри игры, используемая в этом расчёте. Моя сенса в игре — `2.54`; поставьте свою в `INGAME_SENSE`. Для каждой точки функция вычисляет разницу между текущей и предыдущей накопленными координатами, меняет знак и делит результат на эту сенсу:

```text
dx = -(x[i] - previous_x) / INGAME_SENSE
dy = -(y[i] - previous_y) / INGAME_SENSE
```

Это настройки в игре:

| Прицел | Мультиплаер |
| --- | ---: |
| x2 | 1.1 |
| x3 | 1.2 |
| x4 | 1.3 |