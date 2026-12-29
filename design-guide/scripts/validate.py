# -*- coding: utf-8 -*-
"""校验设计行动指南的源数据、模板同步、单文件自包含与记忆契约。"""
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED = {"ai": 59, "study": 65, "jobs": 200, "growth": 48}
FIELDS = {
    "ai": ("id", "group", "title", "status", "proof", "info", "action", "urls"),
    "study": ("id", "group", "status", "country", "school", "program", "fund", "budget", "when", "gate", "fit", "urls"),
    "jobs": ("id", "company", "position", "city", "group", "type", "sector", "evidence", "info", "advice", "links"),
    "growth": ("id", "group", "status", "title", "who", "proof", "way", "ai", "action", "links"),
}
URL_FIELD = {"ai": "urls", "study": "urls", "jobs": "links", "growth": "links"}
LABELLED_LINKS = {"jobs", "growth"}
MODE_KEYS = ("ai", "study", "jobs", "growth")


def read_text(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def is_http_url(value):
    return isinstance(value, str) and re.match(r"^https?://", value) is not None


def check_records(errors, name, rows):
    if not isinstance(rows, list):
        errors.append("%s is not a list" % name)
        return
    ids = []
    url_field = URL_FIELD[name]
    for row in rows:
        if not isinstance(row, dict):
            errors.append("%s has a non-object row" % name)
            continue
        rid = row.get("id")
        for field in FIELDS[name]:
            if field not in row:
                errors.append("%s#%s missing %s" % (name, rid, field))
        if not isinstance(rid, int) or isinstance(rid, bool):
            errors.append("%s id is not an integer: %r" % (name, rid))
        else:
            ids.append(rid)
        links = row.get(url_field)
        if not isinstance(links, list) or not links:
            errors.append("%s#%s has no %s" % (name, rid, url_field))
            continue
        for link in links:
            if name in LABELLED_LINKS:
                if not (isinstance(link, list) and len(link) == 2 and
                        isinstance(link[0], str) and link[0].strip() and is_http_url(link[1])):
                    errors.append("%s#%s has an invalid labelled link: %r" % (name, rid, link))
            elif not is_http_url(link):
                errors.append("%s#%s has an invalid URL: %r" % (name, rid, link))
    if len(ids) != len(set(ids)):
        errors.append("%s has duplicate ids" % name)


def embedded(out, name):
    marker = "const %s=" % name
    i = out.find(marker)
    if i < 0:
        raise ValueError("index.html missing %s" % marker)
    value, _ = json.JSONDecoder().raw_decode(out, i + len(marker))
    return value


def check():
    errors = []
    with open(os.path.join(ROOT, "data", "guide.json"), encoding="utf-8") as f:
        data = json.load(f)
    with open(os.path.join(ROOT, "data", "growth.json"), encoding="utf-8") as f:
        growth = json.load(f)
    for name, expected in EXPECTED.items():
        rows = growth if name == "growth" else data.get(name, [])
        if len(rows) != expected:
            errors.append("%s count %d != %d" % (name, len(rows), expected))
        check_records(errors, name, rows)
    if not isinstance(data.get("prompt"), str) or len(data["prompt"]) < 200:
        errors.append("prompt text missing or too short")

    template = read_text(os.path.join(ROOT, "src", "guide.template.html"))
    out = read_text(os.path.join(ROOT, "index.html")).replace("\r\n", "\n")
    for placeholder in ("__DATA__", "__GROWTH__"):
        if template.count(placeholder) != 1:
            errors.append("template placeholder %s count != 1" % placeholder)
        if placeholder in out:
            errors.append("index.html still contains %s placeholder" % placeholder)

    # Compare the shipped artifact with what the checked-in source builds.
    spec = importlib.util.spec_from_file_location("design_guide_build", os.path.join(ROOT, "scripts", "build.py"))
    builder = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(builder)
        built, _, _ = builder.build()
        if built != out:
            errors.append("index.html differs from source; run python scripts/build.py")
    except Exception as exc:
        errors.append("could not rebuild for comparison: %s" % exc)

    try:
        if embedded(out, "DATA") != data:
            errors.append("index.html DATA differs from data/guide.json")
        if embedded(out, "GROWTH") != growth:
            errors.append("index.html GROWTH differs from data/growth.json")
    except Exception as exc:
        errors.append("embedded data not parseable: %s" % exc)

    if re.search(r"<script\b[^>]*\bsrc\s*=", out, re.I):
        errors.append("index.html references an external script")
    for tag in re.findall(r"<link\b[^>]*>", out, re.I):
        if re.search(r"\brel\s*=\s*[\"']?canonical\b", tag, re.I):
            continue
        if re.search(r"\bhref\s*=\s*[\"']https?://", tag, re.I):
            errors.append("index.html references an external link resource: %s" % tag[:140])
    if re.search(r"url\(\s*[\"']?https?://", out, re.I):
        errors.append("index.html CSS references an external resource")
    if re.search(r"<(?:img|iframe|video|audio|source|embed|object)\b[^>]+(?:src|data|href)\s*=\s*[\"']https?://", out, re.I):
        errors.append("index.html embeds an external media resource")

    if 'id="root"' not in out:
        errors.append("index.html missing #root container")
    for mode in MODE_KEYS:
        if 'data-mode="%s"' % mode not in out:
            errors.append("index.html missing data-mode=%s" % mode)

    # These names are the browser memory contract; do not rename or migrate them.
    for key in ("favs", "done", "growth1"):
        if not re.search(r"load\(\s*['\"]%s['\"]" % key, out):
            errors.append("index.html no longer reads paths26.%s" % key)
    if "'paths26.'" not in out:
        errors.append("index.html lost the paths26. localStorage prefix")
    if "localStorage.setItem('paths26.growth1'" not in out:
        errors.append("index.html lost the growth1 localStorage write")
    return errors


def main():
    errors = check()
    if errors:
        print("FAILED (%d)" % len(errors))
        for error in errors:
            print(" -", error)
        return 1
    print("OK: ai 59 / study 65 / jobs 200 / growth 48; template in sync; page self-contained; memory keys intact")
    return 0


if __name__ == "__main__":
    sys.exit(main())
