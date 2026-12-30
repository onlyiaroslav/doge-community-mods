#!/usr/bin/env python3
"""Writes catalog.json, the list Doge Client reads each time a player opens its catalog.

    python3 tools/catalog.py

Every file in packages/ becomes a row: put a mod there, and the app shows it. A `.hmod` made for Horizon is renamed to
what Doge Client reads (`.smod`). What a manifest doesn't say (the source, an icon, tags) comes from about/<id>.json.
A mod is refused, with the reason, when it has no licence or source, when its licence doesn't let us pass it on, or when
it is under GPL or LGPL and has code: those may only be data (see README.md). Nothing refused stops the others.
"""
import hashlib
import json
import re
import subprocess
import sys
import tomllib
import zipfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/onlyiaroslav/doge-community-mods/main/packages/"
GAME = "26.3"
FREE = {"MIT", "MIT-0", "Apache-2.0", "CC0-1.0", "BSD-2-Clause", "BSD-3-Clause", "Unlicense", "CC-BY-4.0", "MPL-2.0", "ISC",
        "0BSD", "Zlib"}
COPYLEFT = {"GPL-3.0", "GPL-3.0-only", "GPL-3.0-or-later", "LGPL-3.0", "LGPL-3.0-only", "LGPL-3.0-or-later", "LGPL-2.1-only",
            "LGPL-2.1-or-later"}
CODE = re.compile(r"\.(wasm|rs|so|dll|dylib|jar|class|exe)$", re.I)
PLAIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._+-]{0,120}")
FOLDER = re.compile(r"^data/([^/]+)/horizon/")
DATA = re.compile(rb"\bhorizon/(block|item|creative_tab|menu|mob_effect|fluid|entity_type)\b")
NAMES = re.compile(rb"\bhorizon:(?=[a-z])")
MAX = 32 << 20


class Refused(Exception):
    pass


def renamed(path):
    """A Horizon content mod as Doge Client reads it, beside it; the original goes."""
    out = path.with_suffix(".smod")
    with zipfile.ZipFile(path) as package, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as made:
        for info in sorted(package.infolist(), key=lambda i: i.filename):
            name = info.filename
            if info.is_dir() or name.startswith(("/", "\\")) or ".." in name.split("/") or ":" in name:
                continue
            data = package.read(info)
            if name.endswith((".json", ".toml")):
                data = NAMES.sub(b"sunrise:", DATA.sub(rb"sunrise/\1", data))
            if name == "horizon-mod.toml":
                name = "sunrise-mod.toml"
                text = data.decode("utf-8-sig").replace("\r\n", "\n")
                data = re.sub(r'(?m)^side\s*=\s*"server"', 'side = "both"', text, count=1).encode()
            new = zipfile.ZipInfo(FOLDER.sub(r"data/\1/sunrise/", name), (1980, 1, 1, 0, 0, 0))
            new.compress_type = zipfile.ZIP_DEFLATED
            made.writestr(new, data)
    path.unlink()
    return out


def added(path):
    """The day the file came into the repository."""
    said = subprocess.run(["git", "log", "--diff-filter=A", "--format=%as", "-1", "--", str(path)], cwd=ROOT,
                          capture_output=True, text=True).stdout.strip()
    return said or date.today().isoformat()


def row(path):
    if not PLAIN.fullmatch(path.name):
        raise Refused("its file name may only have letters, digits and . _ + -")
    data = path.read_bytes()
    if len(data) > MAX:
        raise Refused("it is larger than 32 MB")
    try:
        with zipfile.ZipFile(path) as package:
            names = package.namelist()
            says = tomllib.loads(package.read("sunrise-mod.toml").decode("utf-8-sig"))
    except (zipfile.BadZipFile, KeyError, UnicodeDecodeError, tomllib.TOMLDecodeError) as error:
        raise Refused(f"it can't be read as a mod: {error}") from None
    if "native" in says:
        raise Refused("it is a native mod: those need a library made for each version, so they come with the app's versions")
    extra = {}
    about = ROOT / "about" / f"{says.get('id')}.json"
    if about.is_file():
        extra = json.loads(about.read_text())
    licence = str(says.get("license") or extra.get("license") or "")
    source = extra.get("source") or says.get("source") or says.get("homepage") or ""
    if licence not in FREE | COPYLEFT:
        raise Refused(f"its licence is {licence or 'not said'}, which we can't pass on")
    if not str(source).startswith("https://"):
        raise Refused(f"where it comes from is missing: write it in about/{says.get('id')}.json as \"source\"")
    code = [name for name in names if CODE.search(name)]
    if licence in COPYLEFT and code:
        raise Refused(f"it is under {licence} and has code ({code[0]}): Doge Client is closed, so those may only be data")
    release = {"version": says["version"], "published": extra.get("published") or added(path), "api": says.get("api", "0.2"),
               "side": says.get("side", "both"), "game": GAME}
    if says.get("capabilities"):
        release["capabilities"] = says["capabilities"]
    if extra.get("requires"):
        release["requires"] = extra["requires"]
    release["dependencies"] = extra.get("dependencies") or [
        {"id": name, "version": want["version"] if isinstance(want, dict) else want, "sha256": ""}
        for name, want in says.get("dependencies", {}).items() if not (isinstance(want, dict) and want.get("optional"))]
    release["file"] = {"name": path.name, "url": RAW + path.name, "size": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    if not release["dependencies"]:
        del release["dependencies"]
    project = {"id": says["id"], "kind": "mod", "name": says.get("name", says["id"]),
               "summary": str(says.get("description", ""))[:200], "description": str(says.get("description", "")),
               "authors": says.get("authors") or ["Unknown"], "license": licence, "source": source}
    keep = ("name", "summary", "description", "authors", "owners", "icon", "categories", "tags", "screenshots")
    project.update({key: extra[key] for key in keep if extra.get(key)})
    return {**project, "versions": [release]}


def newest(rows):
    """One row a mod: its last version, the others after it."""
    number = lambda row: [int(n) for n in re.findall(r"\d+", row["versions"][0]["version"])]
    whole = {}
    for one in sorted(rows, key=number, reverse=True):
        if one["id"] in whole:
            whole[one["id"]]["versions"] += one["versions"]
        else:
            whole[one["id"]] = one
    return [whole[name] for name in sorted(whole)]


def main():
    rows, refused = [], []
    for path in sorted((ROOT / "packages").iterdir()):
        try:
            if path.suffix == ".hmod":
                path = renamed(path)
            if path.suffix != ".smod":
                raise Refused("it isn't a .smod or .hmod")
            rows.append(row(path))
        except Refused as error:
            refused.append(f"{path.name}: {error}")
        except Exception as error:  # one strange file must not take the others with it
            refused.append(f"{path.name}: {type(error).__name__} {error}")
    text = json.dumps({"schema": 1, "generated": "", "projects": newest(rows), "revoked": []}, indent=1, ensure_ascii=False)
    (ROOT / "catalog.json").write_text(text + "\n")
    print(f"{len(rows)} packages in the catalog")
    for line in refused:
        print(f"::warning::Left out, {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
