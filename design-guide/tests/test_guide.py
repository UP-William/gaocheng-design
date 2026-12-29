# -*- coding: utf-8 -*-
"""Standard-library regression tests for the merged guide source contract."""
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import build
import validate


class GuideContract(unittest.TestCase):
    def test_validator_passes(self):
        self.assertEqual(validate.check(), [])

    def test_shipped_html_matches_fresh_build(self):
        with open(os.path.join(ROOT, "index.html"), encoding="utf-8", newline="") as f:
            shipped = f.read().replace("\r\n", "\n")
        built, data, growth = build.build()
        self.assertEqual(built, shipped)
        self.assertEqual(len(data["ai"]), 59)
        self.assertEqual(len(data["study"]), 65)
        self.assertEqual(len(data["jobs"]), 200)
        self.assertEqual(len(growth), 48)

    def test_record_ids_are_unique(self):
        with open(os.path.join(ROOT, "data", "guide.json"), encoding="utf-8") as f:
            data = json.load(f)
        with open(os.path.join(ROOT, "data", "growth.json"), encoding="utf-8") as f:
            growth = json.load(f)
        for name, rows in (("ai", data["ai"]), ("study", data["study"]), ("jobs", data["jobs"]), ("growth", growth)):
            ids = [row["id"] for row in rows]
            self.assertEqual(len(ids), len(set(ids)), name)

    def test_paths26_memory_contract_is_kept(self):
        with open(os.path.join(ROOT, "src", "guide.template.html"), encoding="utf-8") as f:
            tpl = f.read()
        for token in ('paths26.', "load('favs'", "load('done'", "load('growth1'", "setItem('paths26.growth1'"):
            self.assertIn(token, tpl)


if __name__ == "__main__":
    unittest.main()
