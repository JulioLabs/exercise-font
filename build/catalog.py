"""Glyph metadata: catalog exercises (data/exercises.json), fallbacks, common activities."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = json.loads((ROOT / "data" / "exercises.json").read_text())

FALLBACKS = ["category-strength", "category-cardio", "category-yoga", "category-mobility",
             "category-sport", "category-dance", "category-other", "custom-exercise"]

COMMON = {
    "dance": ["tango", "waltz", "kathak", "bhangra", "barre"],
    "cardio": ["sprint", "marathon", "trek", "spin-bike", "tabata"],
    "sport": ["boxing", "kickboxing", "muay-thai", "karate", "judo", "bjj", "taekwondo", "mma",
              "wrestling", "soccer", "futsal", "table-tennis", "squash", "padel", "pickleball",
              "volleyball", "golf", "bouldering", "skateboarding", "skating", "skiing"],
    "yoga": ["meditation", "breathing"],
}

ORDER = ["strength", "yoga", "cardio", "mobility", "sport", "dance"]


def groups():
    """[(heading, [ids])] in contact-sheet order."""
    out = []
    for cat in ORDER:
        out.append((cat, [e["id"] for e in CATALOG if e["category"] == cat]))
    out.append(("common activities", [i for c in COMMON.values() for i in c]))
    out.append(("fallbacks", FALLBACKS))
    return out


def categories():
    """{category: [ids]} for the per-category fonts: the catalog entries, the common
    activities of that kind, that category's fallback icon and custom-exercise."""
    out = {}
    for cat in ORDER:
        ids = [e["id"] for e in CATALOG if e["category"] == cat] + COMMON.get(cat, [])
        out[cat] = ids + [f"category-{cat}", "custom-exercise"]
    return out


def meta():
    """id -> {name, category, aliases, kind} for the explorer."""
    m = {}
    for e in CATALOG:
        m[e["id"]] = {"name": e["name"], "group": e["category"], "aliases": e.get("aliases", []),
                      "equipment": e.get("equipment", ""), "muscles": e.get("primary_muscles", [])}
    for cat, ids in COMMON.items():
        for i in ids:
            m[i] = {"name": i.replace("-", " ").title(), "group": "common", "kind": cat,
                    "aliases": [], "equipment": "", "muscles": []}
    for i in FALLBACKS:
        m[i] = {"name": i.replace("-", " ").title(), "group": "fallback", "aliases": [],
                "equipment": "", "muscles": []}
    return m
