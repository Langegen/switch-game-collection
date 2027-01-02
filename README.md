# Nintendo Switch Game Collections & Catalogs

Коллекции, подборки и полные каталоги игр для **Nintendo Switch** с указанием их уникального **Title ID**, актуальным рейтингом **Metacritic**, описаниями, скриншотами и метаданными раздач.

Все подборки сформированы на основе официальной классификации категорий Nintendo eShop (TitleDB) и отсортированы по оценкам Metacritic. Каждый элемент гарантированно сопоставлен с единым реестром раздач [`switch_games.json`](https://raw.githubusercontent.com/Langegen/switch-games/refs/heads/main/switch_games.json).

---

## 🎮 Полные каталоги игр (8 языков)

Полные реестры всех доступных игр для Nintendo Switch (более 7,000 игр), готовые для интеграции в сторонние приложения, боты и веб-каталоги. Все файлы имеют **100% идентичную структуру, порядок элементов и сопоставление раздач 1:1**:

| Файл | Язык | Код | Описание |
| :--- | :---: | :---: | :--- |
| 🇷🇺 [`RU_catalog.json`](./RU_catalog.json) | Русский | `ru` | Полный каталог со всеми характеристиками, описаниями и скриншотами на русском языке |
| 🇬🇧 [`EN_catalog.json`](./EN_catalog.json) | English | `en` | Полная англоязычная копия каталога с официальными описаниями eShop и переведёнными метаданными |
| 🇪🇸 [`ES_catalog.json`](./ES_catalog.json) | Español | `es` | Полный каталог на испанском языке (официальные описания eShop ES/MX) |
| 🇫🇷 [`FR_catalog.json`](./FR_catalog.json) | Français | `fr` | Полный каталог на французском языке (официальные описания eShop FR/CA) |
| 🇩🇪 [`DE_catalog.json`](./DE_catalog.json) | Deutsch | `de` | Полный каталог на немецком языке (официальные описания eShop DE/AT) |
| 🇮🇹 [`IT_catalog.json`](./IT_catalog.json) | Italiano | `it` | Полный каталог на итальянском языке (официальные описания eShop IT) |
| 🇧🇷 [`PT_BR_catalog.json`](./PT_BR_catalog.json) | Português (Brasil) | `pt-BR` | Полный каталог на бразильском португальском языке (официальные описания eShop BR/PT) |
| 🇨🇳 [`ZH_Hans_catalog.json`](./ZH_Hans_catalog.json) | 简体中文 | `zh-Hans` | Полный каталог на упрощённом китайском языке (официальные описания eShop CN/HK) |

### Формат данных каталогов:
```json
[
  {
    "title": "The Legend of Heroes: Trails in the Sky 2nd Chapter Remake (demo version) [NSZ][DEMO][ENG]",
    "size": "3.63 GB",
    "magnet": "magnet:?xt=urn:btih:BDE9FC9AC4884B1759956051405EDC3C02DF05DF...",
    "topic_id": "6897473",
    "url": "https://rutracker.org/forum/viewtopic.php?t=6897473",
    "year": "2026, September",
    "genre": "Role-Playing, Action",
    "developer": "Nihon Falcom",
    "publisher": "GungHo America",
    "image_format": ".NSZ (compressed ~22%, installed size 4.65 GB) [DEMO]",
    "interface_lang": "English [ENG]",
    "voice_lang": "Japanese",
    "performance": "Yes (on 22.5.0, Atmosphere 1.11.2)",
    "multiplayer": "No",
    "cover": "https://raw.githubusercontent.com/Langegen/switch-game-collection/main/covers/6897473.jpg",
    "screenshots": [
      "https://wsrv.nl/?url=https://img-eshop.cdn.nintendo.net/i/dd26f869597f963b1b8961e591a61923.jpg&output=jpg"
    ],
    "description": "The plot continues immediately after the events of the first part...",
    "title_id": "0100AD6029730000"
  }
]
```

---

## ⚡ Единый файл изменений за 72 часа ([`catalog_diff.json`](./catalog_diff.json))

Для удобной инкрементальной синхронизации внешних приложений генерируется единый файл изменений со скользящим окном в **72 часа** (3 суток). Он содержит все новые раздачи, обновлённые темы (магнеты, размеры, описания) и удалённые раздачи за последние 72 часа для всех 8 языков:

### Структура `catalog_diff.json`:
```json
{
  "version": 1,
  "generated_at": 1726992000,
  "window_hours": 72,
  "deleted_topic_ids": [
    "6890123"
  ],
  "added_or_updated": {
    "ru": [ ...игры за последние 72ч... ],
    "en": [ ...игры за последние 72ч... ],
    "es": [ ... ],
    "fr": [ ... ],
    "de": [ ... ],
    "it": [ ... ],
    "pt_br": [ ... ],
    "zh_hans": [ ... ]
  }
}
```

---

## 📁 Подборки по жанрам

Каждая подборка содержит **ровно 100 проверенных игр** (за исключением ежедневно автообновляемого файла свежих релизов):

| Файл | Жанр / Описание | Всего игр |
| :--- | :--- | :---: |
| 🏆 [`top_100.json`](./top_100.json) | Абсолютный Топ-100 лучших игр всех времён по версии Metacritic | 100 |
| ⚔️ [`action_adventure.json`](./action_adventure.json) | Приключенческие экшены (Action & Adventure) | 100 |
| 🕹️ [`arcade.json`](./arcade.json) | Классические и современные аркады (Arcade) | 100 |
| 👻 [`horror.json`](./horror.json) | Сурвайвал и психологические хорроры (Survival Horror) | 100 |
| 🗝️ [`metroidvania.json`](./metroidvania.json) | Метроидвании (Metroidvania) | 100 |
| 🥳 [`party_multiplayer.json`](./party_multiplayer.json) | Игры для вечеринок и локальный кооператив (Party / Co-Op) | 100 |
| 🍄 [`platformers.json`](./platformers.json) | 2D и 3D Платформеры (Platformer) | 100 |
| 🧩 [`puzzles.json`](./puzzles.json) | Головоломки и логические игры (Puzzle) | 100 |
| 💀 [`roguelike_roguelite.json`](./roguelike_roguelite.json) | Рогалики, роглайты и колодостроительные игры (Roguelite) | 100 |
| ⚔️ [`rpg_jrpg.json`](./rpg_jrpg.json) | Ролевые игры и JRPG (Role-Playing Game) | 100 |
| 🎯 [`shooters.json`](./shooters.json) | Шутеры от 1-го/3-го лица и Shmup (Shooters / FPS) | 100 |
| 🏡 [`simulation_cozy.json`](./simulation_cozy.json) | Симуляторы и уютные/фермерские игры (Simulation & Cozy) | 100 |
| ♟️ [`strategy_tactics.json`](./strategy_tactics.json) | Пошаговая тактика и стратегии (Strategy & Tactics) | 100 |
| 📖 [`visual_novels.json`](./visual_novels.json) | Визуальные новеллы и сюжетные адвенчуры (Visual Novels) | 100 |
| 🆕 [`new_release.json`](./new_release.json) | Автоматически обновляемые новые релизы | ~40 |

---

## 🤖 Автообновление (GitHub Actions)

1. **Обновление всех каталогов (`*_catalog.json`) и файла изменений (`catalog_diff.json`)**:
   - **Workflow**: [`.github/workflows/update_ru_catalog.yml`](./.github/workflows/update_ru_catalog.yml)
   - **Расписание**: Каждые 4 часа, начиная с **01:00 МСК** (02:00, 06:00, 10:00, 14:00, 18:00, 22:00 UTC).
   - **Скрипты**: [`build_ru_catalog.py`](./scripts/build_ru_catalog.py), [`build_catalogs.py`](./scripts/build_catalogs.py) и [`generate_catalog_diff.py`](./scripts/generate_catalog_diff.py). Все 8 языковых каталогов и скользящий дифф за 72 часа синхронно обновляются и сопоставляются 1:1.

2. **Обновление новых релизов (`new_release.json`)**:
   - **Workflow**: [`.github/workflows/update_new_release.yml`](./.github/workflows/update_new_release.yml)
   - **Расписание**: Каждый день в **04:00 UTC**.
   - **Скрипт**: [`update_new_release.py`](./scripts/update_new_release.py).

---

## 📊 Источники данных

- **База релизов & Title ID**: [`switch_games.json`](https://raw.githubusercontent.com/Langegen/switch-games/refs/heads/main/switch_games.json)
- **Оценки Metacritic**: [`nintendolife_switch_games_with_metacritic.csv`](https://raw.githubusercontent.com/texboy/switch-games-dasboard/refs/heads/main/nintendolife_switch_games_with_metacritic.csv)
- **Категории eShop & Описания**: [`blawar/titledb`](https://github.com/blawar/titledb) (`RU.ru.json`, `US.en.json`, `GB.en.json`, `ES.es.json`, `MX.es.json`, `FR.fr.json`, `CA.fr.json`, `DE.de.json`, `AT.de.json`, `IT.it.json`, `BR.pt.json`, `PT.pt.json`, `CN.zh.json`, `HK.zh.json`)

---

## Русская озвучка для Beyond Good & Evil — 20th Anniversary Edition

В релизе № 6544640 есть русский текст. Для русской речи нужен отдельный мод. Проверено на Nintendo Switch с Atmosphère и обновлением 1.0.1 (v65536), Title ID `0100E0A01DD20000`. **В некоторых роликах, включая вступление, за русской речью слышен английский оригинал.**

[Русскую локализацию оригинальной игры](https://gameloc.ru/games/beyond-good-evil) подготовили «Бука» и 13 Studio Records.

1. Полностью закройте игру. Скачайте [Audio-ru.pak](https://pixeldrain.com/u/my69fkHD) по ссылке, которую опубликовал djandrew 4 июля 2024 года. Это тестовая версия мода.
2. Если такой файл уже есть, сохраните его копию на ПК. Скопируйте файл без переименования по указанному ниже пути от корня microSD. При необходимости создайте папки.

   ```text
   atmosphere/contents/0100E0A01DD20000/romfs/Data/Paks/Audio-ru.pak
   ```

3. Запустите игру с русским текстом. Проверьте речь во вступительном выпуске новостей и в игровом диалоге.

**Проверка копии.** Размер файла — 397 857 121 байт. При передаче по MTP размер может совпасть даже при неполной записи. Скопируйте файл с карты обратно на ПК в другую папку и сравните SHA-256 с проверенным значением.

```text
caf5b4f1e2b87faa7f113c939a95deb67e3fcba1c3a352318abbe8dc44099f2f
```

**Откат.** Закройте игру и уберите только этот `Audio-ru.pak` или верните сохранённую копию. Остальные файлы модов оставьте на месте.
