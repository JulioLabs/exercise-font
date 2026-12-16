"""Glyph metadata: catalog exercises (data/exercises.json), fallbacks, common activities."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = json.loads((ROOT / "data" / "exercises.json").read_text())

FALLBACKS = ["category-strength", "category-cardio", "category-yoga", "category-mobility",
             "category-sport", "category-dance", "category-combat", "category-other", "custom-exercise"]

COMMON = {
    "dance": ["tango", "waltz", "kathak", "bhangra", "barre"],
    "cardio": ["sprint", "marathon", "trek", "spin-bike", "tabata"],
    "combat": ["boxing", "kickboxing", "muay-thai", "karate", "judo", "bjj", "taekwondo", "mma",
               "wrestling", "jujitsu", "aikido", "kung-fu", "capoeira", "krav-maga", "kendo",
               "fencing", "sumo", "punching-bag"],
    "sport": ["soccer", "futsal", "table-tennis", "squash", "padel", "pickleball",
              "volleyball", "golf", "bouldering", "skateboarding", "skating", "skiing"],
    "yoga": ["meditation", "breathing"],
}

NAMES = {"bjj": "Brazilian Jiu-Jitsu", "mma": "MMA", "kung-fu": "Kung Fu", "krav-maga": "Krav Maga"}

ORDER = ["strength", "yoga", "cardio", "mobility", "sport", "dance"]
# font categories: the catalog's, plus combat (martial arts and fight sports)
FONT_ORDER = ORDER + ["combat"]
# icons that moved from the sport font to combat in 0.3.0: sport keeps them so
# nobody using the 0.2.0 sport font loses an icon
SPORT_KEEPS = ["boxing", "kickboxing", "muay-thai", "karate", "judo", "bjj", "taekwondo", "mma",
               "wrestling"]


def groups():
    """[(heading, [ids])] in contact-sheet order."""
    out = []
    for cat in ORDER:
        out.append((cat, [e["id"] for e in CATALOG if e["category"] == cat]))
    out.append(("combat", COMMON["combat"]))
    out.append(("common activities", [i for k, c in COMMON.items() if k != "combat" for i in c]))
    out.append(("fallbacks", FALLBACKS))
    return out


def categories():
    """{category: [ids]} for the per-category fonts: the catalog entries, the common
    activities of that kind, that category's fallback icon and custom-exercise."""
    out = {}
    for cat in FONT_ORDER:
        ids = [e["id"] for e in CATALOG if e["category"] == cat] + COMMON.get(cat, [])
        if cat == "sport":
            ids += SPORT_KEEPS
        if cat == "combat":
            ids += ["martial-arts"]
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
            m[i] = {"name": NAMES.get(i, i.replace("-", " ").title()),
                    "group": "combat" if cat == "combat" else "common", "kind": cat,
                    "aliases": [], "equipment": "", "muscles": []}
    for i in FALLBACKS:
        m[i] = {"name": i.replace("-", " ").title(), "group": "fallback", "aliases": [],
                "equipment": "", "muscles": []}
    return m
