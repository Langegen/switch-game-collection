#!/usr/bin/env python3
import json
import os
import re
import time
import urllib.request
from pathlib import Path

SWITCH_GAMES_FILE = "switch_games.json"
TITLEDB_RU_FILE = "RU.ru.json"
TITLEDB_FALLBACK_FILE = "US.en.json"

SWITCH_GAMES_URL = "https://raw.githubusercontent.com/Langegen/switch-games/main/switch_games.json"
TITLEDB_RU_URL = "https://raw.githubusercontent.com/blawar/titledb/master/RU.ru.json"
TITLEDB_FALLBACK_URL = "https://raw.githubusercontent.com/blawar/titledb/master/US.en.json"

COVERS_DIR = Path("covers")
COVERS_BASE_URL = "https://raw.githubusercontent.com/Langegen/switch-game-collection/main/covers"


def proxy_image_url(url: str) -> str:
    if not url:
        return ""
    if url.startswith("https://wsrv.nl/"):
        return url
    if "cdn.nintendo.net" in url:
        return f"https://wsrv.nl/?url={url}&output=jpg"
    return url


def load_json_file(filename, fallback_url, max_age_hours=None):
    if os.path.exists(filename) and os.path.getsize(filename) > 1000:
        if max_age_hours is None or (time.time() - os.path.getmtime(filename) < max_age_hours * 3600):
            print(f"Loading {filename} from disk ({os.path.getsize(filename) / 1024 / 1024:.2f} MB)...")
            with open(filename, "r", encoding="utf-8") as f:
                return json.load(f)
    print(f"Fetching JSON from {fallback_url}...")
    req = urllib.request.Request(fallback_url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=180) as resp:
        content = resp.read().decode("utf-8")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        return json.loads(content)


def version_fields(item):
    """version (строка «1.0.3») и update_version (номер обновления Nintendo, N<<16)
    из switch_games.json. Пустые не пишем: у части раздач версии нет."""
    out = {}
    version = str(item.get("version") or "").strip()
    if version:
        out["version"] = version
    try:
        update_version = int(item.get("update_version") or 0)
    except (TypeError, ValueError):
        update_version = 0
    if update_version > 0:
        out["update_version"] = update_version
    titles = release_titles(item)
    if titles:
        out["titles"] = titles
    return out


def release_titles(item):
    """Все игры раздачи из switch_games.json (поле titles) одной строкой:
    "ID:обновление:версия;ID:обновление:версия", например
    "010066200E1E6000:524288:;01004670193D6000:196608:1.2".
    Обновление — номер Nintendo (N<<16); пусто, если в файлах нет [vN].
    Нужно менеджеру игр, чтобы находить игры из мультираздач
    (Coffee Talk / Episode 2 / Tokyo) и сравнивать версию именно этой игры.

    Строка, а не массив объектов: потоковый разбор каталога в приложении
    до 2.21 на конце вложенного массива (кроме screenshots) считает
    законченным весь список игр и теряет все следующие раздачи."""
    titles = item.get("titles") or []
    if isinstance(titles, str):
        # Уже готовая строка: build_catalogs.py собирает языковые каталоги
        # из RU_catalog.json, а не из switch_games.json.
        parts = [p for p in titles.split(";")
                 if re.fullmatch(r"0100[0-9A-F]{12}:\d*:[^:;]*", p.strip().upper()) and p.strip()]
        return ";".join(p.strip() for p in parts)
    out = []
    for t in titles:
        if not isinstance(t, dict):
            continue
        tid = str(t.get("id") or "").strip().upper()
        if not re.fullmatch(r"0100[0-9A-F]{12}", tid):
            continue
        upd = ""
        try:
            if t.get("update_version") is not None:
                upd = str(int(t["update_version"]))
        except (TypeError, ValueError):
            pass
        ver = str(t.get("version") or "").strip()
        if re.search(r"[:;]", ver):
            ver = ""
        out.append(f"{tid}:{upd}:{ver}")
    return ";".join(out)


def clean_title(t):
    if not t:
        return ""
    return re.sub(r"\s*\[.*?\]", "", t).strip()


def normalize_title(t):
    if not t:
        return ""
    t = clean_title(t)
    t = re.sub(r"[^\w\s]", " ", t, flags=re.UNICODE).lower()
    return re.sub(r"\s+", " ", t).strip()


def get_one_paragraph(text):
    if not text:
        return ""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text_clean = re.sub(r"<br\s*/?>", "\n", text, flags=re.IGNORECASE)
    text_clean = re.sub(r"</?p\s*>", "\n", text_clean, flags=re.IGNORECASE)
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n+", text_clean) if p.strip()]
    if paragraphs:
        return paragraphs[0]
    return text.strip()


# Optional mods belong in the description, not in the release's voice_lang.
# Key by topic, title and tested update to avoid advertising untested builds.
RELEASE_NOTES_RU = {
    ("6544640", "0100E0A01DD20000", 65536): (
        "Русская озвучка устанавливается отдельно (Audio-ru.pak). "
        "В некоторых роликах слышна и английская речь. "
        "Инструкция и ссылка на файл — в README на github.com/Langegen/switch-game-collection."
    ),
}


def release_note_ru(topic_id, title_id, update_version):
    if not isinstance(update_version, int):
        return None
    key = (str(topic_id).strip(), str(title_id).strip().upper(), update_version)
    return RELEASE_NOTES_RU.get(key)


def entry_score(entry):
    s = 0
    if entry.get("isDemo"):
        s -= 10
    if isinstance(entry.get("screenshots"), list) and entry.get("screenshots"):
        s += 2
    if str(entry.get("description", "")).strip():
        s += 1
    return s


def main():
    switch_games = load_json_file(SWITCH_GAMES_FILE, SWITCH_GAMES_URL, max_age_hours=3)
    titledb_ru = load_json_file(TITLEDB_RU_FILE, TITLEDB_RU_URL)
    titledb_fb = load_json_file(TITLEDB_FALLBACK_FILE, TITLEDB_FALLBACK_URL)

    ru_by_tid = {}
    ru_by_name = {}
    entries = list(titledb_ru.values()) if isinstance(titledb_ru, dict) else list(titledb_ru)
    for v in entries:
        if not isinstance(v, dict):
            continue
        tid = str(v.get("id") or "").strip().upper()
        if tid:
            if tid not in ru_by_tid or entry_score(v) > entry_score(ru_by_tid[tid]):
                ru_by_tid[tid] = v
        name = normalize_title(v.get("name"))
        if name and not v.get("isDemo"):
            if name not in ru_by_name or entry_score(v) > entry_score(ru_by_name[name]):
                ru_by_name[name] = v

    fb_by_tid = {}
    fb_by_name = {}
    fb_entries = list(titledb_fb.values()) if isinstance(titledb_fb, dict) else list(titledb_fb)
    for v in fb_entries:
        if not isinstance(v, dict):
            continue
        tid = str(v.get("id") or "").strip().upper()
        if tid:
            if tid not in fb_by_tid or entry_score(v) > entry_score(fb_by_tid[tid]):
                fb_by_tid[tid] = v
        name = normalize_title(v.get("name"))
        if name and not v.get("isDemo"):
            if name not in fb_by_name or entry_score(v) > entry_score(fb_by_name[name]):
                fb_by_name[name] = v

    print(f"Loaded {len(ru_by_tid)} TitleDB RU entries by title_id, {len(ru_by_name)} by name.")
    print(f"Loaded {len(fb_by_tid)} TitleDB Fallback entries by title_id, {len(fb_by_name)} by name.")

    ru_catalog = []
    ru_desc_count = 0
    ru_ss_count = 0
    tid_matched = 0
    name_matched = 0

    for item in switch_games:
        raw_tid = str(item.get("title_id", "")).strip().upper()
        ru_entry = ru_by_tid.get(raw_tid)
        if ru_entry:
            tid_matched += 1
        else:
            name = normalize_title(item.get("title", ""))
            ru_entry = ru_by_name.get(name)
            if ru_entry:
                name_matched += 1
        ru_entry = ru_entry or {}

        ru_desc = ru_entry.get("description")
        if ru_desc and isinstance(ru_desc, str) and ru_desc.strip():
            description = ru_desc.strip()
            ru_desc_count += 1
        else:
            description = get_one_paragraph(item.get("description", ""))

        ru_screenshots = ru_entry.get("screenshots")
        if ru_screenshots and isinstance(ru_screenshots, list) and len(ru_screenshots) > 0:
            screenshots = ru_screenshots
            ru_ss_count += 1
        else:
            fb_entry = fb_by_tid.get(raw_tid)
            if not fb_entry:
                fb_name = normalize_title(item.get("title", ""))
                fb_entry = fb_by_name.get(fb_name)
            fb_entry = fb_entry or {}
            fb_screenshots = fb_entry.get("screenshots")
            if fb_screenshots and isinstance(fb_screenshots, list) and len(fb_screenshots) > 0:
                screenshots = fb_screenshots
                ru_ss_count += 1
            else:
                screenshots = item.get("screenshots", [])
                if not isinstance(screenshots, list):
                    screenshots = []

        screenshots = [proxy_image_url(s) for s in screenshots]

        topic_id = str(item.get("topic_id", "")).strip()
        versions = version_fields(item)
        note = release_note_ru(topic_id, raw_tid, versions.get("update_version"))
        if note and note not in description:
            description = f"{description}\n\n{note}".strip()

        cover_path = COVERS_DIR / f"{topic_id}.jpg"
        if cover_path.exists() and cover_path.stat().st_size > 500:
            cover = f"{COVERS_BASE_URL}/{topic_id}.jpg"
        else:
            cover = proxy_image_url(item.get("cover", ""))

        ru_catalog.append({
            "title": item.get("title", ""),
            "size": item.get("size", ""),
            "magnet": item.get("magnet", ""),
            "topic_id": item.get("topic_id", ""),
            "url": item.get("url", ""),
            "year": item.get("year", ""),
            "genre": item.get("genre", ""),
            "developer": item.get("developer", ""),
            "publisher": item.get("publisher", ""),
            "image_format": item.get("image_format", ""),
            "interface_lang": item.get("interface_lang", ""),
            "voice_lang": item.get("voice_lang", ""),
            "performance": item.get("performance", ""),
            "multiplayer": item.get("multiplayer", ""),
            "cover": cover,
            "screenshots": screenshots,
            "description": description,
            "title_id": item.get("title_id", ""),
            **versions,
        })

    print(f"\nProcessing Complete!")
    print(f"Total entries in catalog: {len(ru_catalog)}")
    print(f"Matched by title_id: {tid_matched}, by name: {name_matched}")
    print(f"Descriptions taken from RU.ru.json: {ru_desc_count} / {len(ru_catalog)}")
    print(f"Screenshots taken from RU.ru.json: {ru_ss_count} / {len(ru_catalog)}")

    output_path = Path("RU_catalog.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(ru_catalog, f, ensure_ascii=False, indent=4)

    print(f"Successfully saved catalog to {output_path.resolve()}")


if __name__ == "__main__":
    main()
