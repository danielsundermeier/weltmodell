"""Gezielter Abruf und Integritätsprüfung des Weltmodells."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
BOOKS = ROOT / "eudaimonica"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def source(ref):
    path, _, title = ref.partition("#")
    lines = (ROOT.parent / path).read_text(encoding="utf-8").splitlines()
    if title:
        require(any(re.fullmatch(r"#+ " + re.escape(title), x) for x in lines), ref)


def check(files, books, local):
    require(files, "Keine Bausteine")
    for key, path in files.items():
        data = read(path)
        require(key == data["id"] and data["begriff"] and data["stand"], path)
        for target, reason in data["verweise"].items():
            require(target in files and reason, f"{key} -> {target}")
        sources = data["quellen"]
        if "position" in data:
            require(data["position"]["quelle"] in sources, key)
        for ref in data["deutung"]["quellen"]:
            require(ref in sources, f"{key}: {ref}")
        if local:
            for ref in sources.values():
                if ref.startswith(("blog/", "d15r/", "knowledge/")):
                    source(ref)
    for book, app in books.items():
        require(app["modell"] and set(app["modell"]) <= files.keys(), book)
        require((BOOKS / (book + ".md")).is_file(), book)
        if local:
            source(f"d15r/resources/markdown/eudaimonica/{book}.md#" + app["kapitel"])


def check_paths(files, paths, local):
    for book, path in paths.items():
        ids = set(path["modell"])
        require(ids and ids <= files.keys(), f"{book}: {ids - files.keys()}")
        if local:
            source("d15r/resources/markdown/eudaimonica/" + path["datei"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    files = {p.stem: p for p in (ROOT / "modell").glob("*.json")}
    books = read(BOOKS / "zuordnung.json")
    paths = read(BOOKS / "lesepfade.json")
    parser.add_argument("id", nargs="?", choices=sorted(files))
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--werk", choices=sorted(paths), help="Lesepfad für ein Gesamtwerk")
    group.add_argument("--buch", choices=sorted(books))
    group.add_argument("--check", action="store_true")
    group.add_argument("--quellen", action="store_true", help="Auch Nachbar-Repositories prüfen")
    args = parser.parse_args()
    if args.check or args.quellen:
        check(files, books, args.quellen)
        check_paths(files, paths, args.quellen)
        print(f"OK: {len(paths)} Lesepfade, {len(files)} Bausteine, {len(books)} Buchproben")
        return
    if args.buch or args.werk:
        key = args.werk or args.buch
        app = paths[key] if args.werk else books[key]
        if args.id and args.id not in app["modell"]:
            parser.error("Kein Bezug zum gewählten Buch")
        result = dict(buch=key, anwendung=app,
                      bausteine=[read(files[k]) for k in app["modell"] if not args.id or k == args.id])
    elif args.id:
        result = read(files[args.id])
        result["lesepfade"] = [b for b, a in paths.items() if args.id in a["modell"]]
        result["verwendet_in"] = [b for b, a in books.items() if args.id in a["modell"]]
    else:
        result = sorted(files)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
