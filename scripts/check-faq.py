#!/usr/bin/env python3
"""Compare the per-language FAQ catalogs in _data/faq/ and report gaps.

English is the reference: every other language should have the same ids, with
the same group and tags. Missing translations are allowed (the page simply skips
them) but are listed so they are not forgotten.
"""
import sys, yaml, pathlib

root = pathlib.Path(__file__).resolve().parent.parent / "_data" / "faq"
langs = ["en", "es", "fr", "pt", "it"]
data = {l: yaml.safe_load((root / f"{l}.yml").read_text()) for l in langs}
ref = {i["id"]: i for i in data["en"]["items"]}
problems = 0
for l in langs:
    items = data[l]["items"]
    ids = [i["id"] for i in items]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        print(f"{l}: duplicate ids {sorted(dup)}"); problems += 1
    for i in items:
        if not i.get("q") or not i.get("a"):
            print(f"{l}: {i['id']} has an empty question or answer"); problems += 1
        r = ref.get(i["id"])
        if r is None:
            print(f"{l}: {i['id']} is not in en"); problems += 1
        elif (i["group"], i["tags"]) != (r["group"], r["tags"]):
            print(f"{l}: {i['id']} group/tags differ from en"); problems += 1
    missing = [k for k in ref if k not in ids]
    if missing:
        print(f"{l}: missing translation for {', '.join(missing)}")
    if any(not g.get("title") for g in data[l]["groups"]):
        print(f"{l}: a group has no title"); problems += 1
    if [g["id"] for g in data[l]["groups"]] != [g["id"] for g in data["en"]["groups"]]:
        print(f"{l}: group ids differ from en"); problems += 1
sys.exit(1 if problems else 0)
