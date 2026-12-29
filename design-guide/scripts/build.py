# -*- coding: utf-8 -*-
"""把两份 JSON 注入模板，生成自包含的 design-guide/index.html。"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(ROOT, "src", "guide.template.html")
DATA = os.path.join(ROOT, "data", "guide.json")
GROWTH = os.path.join(ROOT, "data", "growth.json")
OUT = os.path.join(ROOT, "index.html")


def _read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def build():
    with open(TPL, encoding="utf-8", newline="") as f:
        tpl = f.read()
    data = _read_json(DATA)
    growth = _read_json(GROWTH)
    for placeholder, value in (("__DATA__", data), ("__GROWTH__", growth)):
        if tpl.count(placeholder) != 1:
            raise SystemExit("template must contain exactly one %s placeholder" % placeholder)
        payload = json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
        tpl = tpl.replace(placeholder, payload, 1)
    if "__DATA__" in tpl or "__GROWTH__" in tpl:
        raise SystemExit("unresolved placeholder remains in output")
    return tpl, data, growth


def main():
    out, data, growth = build()
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print(
        "wrote index.html: %d bytes, ai %d / study %d / jobs %d / growth %d"
        % (len(out.encode("utf-8")), len(data["ai"]), len(data["study"]),
           len(data["jobs"]), len(growth))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
