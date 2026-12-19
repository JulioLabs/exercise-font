"""Glyph metadata: catalog exercises (data/exercises.json), fallbacks, common activities."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = json.loads((ROOT / "data" / "exercises.json").read_text())

FALLBACKS = ["category-strength", "category-cardio", "category-yoga", "category-mobility",
             "category-sport", "category-dance", "category-combat", "category-habits", "category-other", "custom-exercise"]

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

# Habits: id -> (name, "build" or "quit", aliases). Habits to quit are named no-* and
# always drawn struck through.
HABITS = {
    "water": ("Drink water", "build", ["hydration", "drink more water"]),
    "diet": ("Healthy diet", "build", ["eat healthy", "eat clean", "salad", "nutrition"]),
    "fruit": ("Eat fruit", "build", ["apple"]),
    "vegetables": ("Eat vegetables", "build", ["veggies", "greens", "carrot"]),
    "cooking": ("Cook at home", "build", ["meal prep", "home cooking"]),
    "fasting": ("Fasting", "build", ["intermittent fasting", "eating window"]),
    "sleep": ("Sleep", "build", ["sleep 8 hours", "early to bed", "bedtime"]),
    "wake-early": ("Wake up early", "build", ["alarm", "get up early", "morning routine"]),
    "make-bed": ("Make the bed", "build", ["bed"]),
    "journaling": ("Journaling", "build", ["journal", "diary", "write"]),
    "reading": ("Reading", "build", ["read", "book"]),
    "learning": ("Learning", "build", ["study", "course", "language practice"]),
    "plan-day": ("Plan the day", "build", ["to-do list", "planner", "calendar"]),
    "gratitude": ("Gratitude", "build", ["thankful", "kindness"]),
    "vitamins": ("Vitamins", "build", ["supplements", "creatine"]),
    "medication": ("Medication", "build", ["medicine", "pills"]),
    "brush-teeth": ("Brush teeth", "build", ["dental", "floss", "toothbrush"]),
    "skincare": ("Skincare", "build", ["sunscreen", "moisturiser"]),
    "cold-shower": ("Cold shower", "build", ["shower", "cold plunge"]),
    "sunlight": ("Get sunlight", "build", ["sun", "go outside"]),
    "weigh-in": ("Weigh in", "build", ["scale", "body weight"]),
    "steps": ("Daily steps", "build", ["10000 steps", "step goal"]),
    "music-practice": ("Practise music", "build", ["instrument", "guitar", "piano"]),
    "save-money": ("Save money", "build", ["savings", "budget", "piggy bank"]),
    "tidy-up": ("Tidy up", "build", ["clean", "cleaning", "chores"]),
    "call-family": ("Call family", "build", ["call a friend", "call mum", "keep in touch"]),
    "walk-dog": ("Walk the dog", "build", ["dog", "pet care"]),
    "water-plants": ("Water the plants", "build", ["plants", "gardening"]),
    "no-smoking": ("No smoking", "quit", ["smoking", "not smoking", "quit smoking", "cigarettes"]),
    "no-vaping": ("No vaping", "quit", ["vaping", "vape", "e-cigarette"]),
    "no-alcohol": ("No alcohol", "quit", ["drinking", "alcohol", "not drinking", "sober"]),
    "no-caffeine": ("No caffeine", "quit", ["caffeine", "coffee", "no coffee"]),
    "no-sugar": ("No sugar", "quit", ["sugar", "sweets", "candy"]),
    "no-soda": ("No soda", "quit", ["soda", "fizzy drinks", "soft drinks"]),
    "no-junk-food": ("No junk food", "quit", ["junk food", "fast food", "burger"]),
    "no-phone": ("Less phone time", "quit", ["screen time", "phone", "no screens"]),
    "no-social-media": ("No social media", "quit", ["social media", "scrolling", "doomscrolling"]),
    "no-tv": ("No TV", "quit", ["tv", "television", "binge watching"]),
    "no-gaming": ("No gaming", "quit", ["gaming", "video games"]),
    "no-gambling": ("No gambling", "quit", ["gambling", "betting"]),
    "no-shopping": ("No impulse buying", "quit", ["shopping", "no spend", "impulse buying"]),
}
# activities that people also track as habits: in the habits font too
HABITS_ALSO = ["meditation", "breathing", "stretching", "walking", "running", "yoga"]

NAMES = {"bjj": "Brazilian Jiu-Jitsu", "mma": "MMA", "kung-fu": "Kung Fu", "krav-maga": "Krav Maga"}

ORDER = ["strength", "yoga", "cardio", "mobility", "sport", "dance"]
# font categories: the catalog's, plus combat (martial arts and fight sports) and habits
FONT_ORDER = ORDER + ["combat", "habits"]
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
    out.append(("habits", list(HABITS)))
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
        if cat == "habits":
            ids += list(HABITS) + HABITS_ALSO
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
    for i, (name, kind, aliases) in HABITS.items():
        m[i] = {"name": name, "group": "habits", "kind": kind, "aliases": aliases,
                "equipment": "", "muscles": []}
    for i in FALLBACKS:
        m[i] = {"name": i.replace("-", " ").title(), "group": "fallback", "aliases": [],
                "equipment": "", "muscles": []}
    return m
