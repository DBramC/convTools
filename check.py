#!/usr/bin/env python3
"""Checks the sheets against convRules.md: the layout of each kind, the link lines, the tables
(│ exactly under the ┬ of the top border, 73 columns wide), the 78-column limit and the catalog rows.

    python3 ~/.convTools/check.py            every sheet (keys/ ref/ conv/ rules/ local/) and the catalog
    python3 ~/.convTools/check.py dockerref  one sheet (local/ first, like the alias)
    python3 ~/.convTools/check.py --repo     the repo's check and rules, even if local/ has its own

A full check also checks the templates in localDev/, always with the repo's rules: they must stay in line.
local/convRules.md, if it exists, holds the user's own rules (git ignores local/); a ```check block in it
(JSON) changes MAX_COLS, TABLE_COLS, MAX_LINES or WORDS below, for the sheets and templates of local/ only:
the repo's sheets and templates always follow the repo's rules. local/check.py, if it exists, runs in place
of this file: start it as a copy of this one (it works from local/ as is). Templates of the user's own,
local/templates/<kind>, are checked with the user's rules. See localDev/README.md.

Only for writing sheets: the aliases and refs do not need Python.
"""
import json
import re
import runpy
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent
if DIR.name == "local":  # a copy of this file in local/ checks the same folders
    DIR = DIR.parent
LOCAL = DIR / "local"
MAX_COLS, TABLE_COLS = 78, 73
MAX_LINES = {"keys": 40, "ref": 40, "conv": 40, "Rules": 200}
BOX = set("┌┬┐├┼┤└┴┘│")
KINDS = ("keys", "ref", "conv", "Rules")
# The words of each language, as in the "Words" table of convRules.md: a sheet uses one language throughout
WORDS = [
    {"title": {"keys": "keys", "ref": "commands", "conv": "what to know", "Rules": "everything"},
     "label": {"Rules": "Everything", "keys": "Keys", "ref": "Commands", "conv": "Knowledge"},
     "see": "See also", "more": "More"},
    {"title": {"keys": "πλήκτρα", "ref": "εντολές", "conv": "ό,τι πρέπει να ξέρεις", "Rules": "όλα"},
     "label": {"Rules": "Όλα", "keys": "Πλήκτρα", "ref": "Εντολές", "conv": "Γνώση"},
     "see": "Δες και", "more": "Περισσότερα"},
]
REPO_RULES = {"MAX_COLS": MAX_COLS, "TABLE_COLS": TABLE_COLS, "MAX_LINES": MAX_LINES, "WORDS": WORDS}
OWN_RULES = LOCAL / "convRules.md"
# the placeholders of the templates: they name no real sheet
PLACEHOLDER = re.compile(r"(topic|other)(keys|ref|conv|Rules)")
errors = []


def own_rules():
    """The ```check block of local/convRules.md, checked: only the keys of REPO_RULES."""
    if "--repo" in sys.argv or not OWN_RULES.is_file():
        return {}
    m = re.search(r"^```check\n(.*?)^```", OWN_RULES.read_text(), re.M | re.S)
    try:
        own = json.loads(m[1]) if m else {}
    except json.JSONDecodeError as e:
        sys.exit(f"local/convRules.md: the ```check block is not valid JSON: {e}")
    if not isinstance(own, dict) or set(own) - set(REPO_RULES):
        sys.exit(f"local/convRules.md: the ```check block takes only {', '.join(REPO_RULES)}")
    if "MAX_LINES" in own:
        own["MAX_LINES"] = {**MAX_LINES, **own["MAX_LINES"]}
    return own


def use(rules):
    globals().update({**REPO_RULES, **rules})


def kind_of(name):
    m = re.fullmatch(r"[a-z0-9]+(keys|ref|conv|Rules)", name)
    return m[1] if m else None


def repo_path(name):
    """Where the repo keeps a sheet: in the folder of its kind (rules/ for Rules)."""
    kind = kind_of(name)
    return DIR / kind.lower() / name if kind else DIR / name


def path(name):
    return LOCAL / name if (LOCAL / name).is_file() else repo_path(name)


def err(f, n, msg):
    errors.append(f"{f.relative_to(DIR)}:{n}: {msg}")


def check_links(f, n, line, w):
    """'Label: name, name | Label: name': labels in this order, each sheet under the label of its kind."""
    order = [w["label"][k] for k in KINDS[3:] + KINDS[:3]] + [w["see"]]
    seen, names = -1, {}
    for field in line.strip().split(" | "):
        m = re.fullmatch(r"(.+?): (\S+(?:, \S+)*)", field)
        if not m or m[1] not in order:
            err(f, n, f"link field '{field}' is not 'Label: name, …' with a label of convRules.md")
            return None
        if order.index(m[1]) <= seen:
            err(f, n, f"link label '{m[1]}' out of order: {' | '.join(order)}")
        seen = order.index(m[1])
        for target in m[2].split(", "):
            names[target] = m[1]
            if f.parent in (DIR / "localDev", LOCAL / "templates") and PLACEHOLDER.fullmatch(target):
                continue
            k = kind_of(target)
            if not path(target).is_file():
                err(f, n, f"links to {target}, which does not exist")
            elif f.parent != LOCAL and not repo_path(target).is_file():
                err(f, n, f"links to {target}, which is only in local/")
            elif m[1] != w["see"] and k and m[1] != w["label"][k]:
                err(f, n, f"{target} goes under '{w['label'][k]}'")
    return names


def check(f, kind=None):
    kind = kind or kind_of(f.name)
    if not kind:
        return err(f, 1, f"name is not <topic><kind>: lowercase topic, kind one of {', '.join(KINDS)}")
    L = f.read_text().split("\n")
    if L[-1] == "":
        L.pop()
    if len(L) > MAX_LINES[kind]:
        err(f, len(L), f"{len(L)} lines, a {kind} sheet has at most {MAX_LINES[kind]}")

    cols = None
    for n, line in enumerate(L, 1):
        if len(line) > MAX_COLS:
            err(f, n, f"{len(line)} columns > {MAX_COLS}")
        if "\t" in line:
            err(f, n, "tab: use spaces")
        if not line or line[0] not in "┌├└│":
            cols = None
            continue
        pos = [i for i, c in enumerate(line) if c in BOX]
        if line[0] == "┌":
            cols = pos
            if len(line) != TABLE_COLS:
                err(f, n, f"table is {len(line)} columns wide, not {TABLE_COLS}")
        if pos != cols:
            err(f, n, f"table line out of line\n  {line}")

    m = re.fullmatch(r"(\S.*?) · (.+)", L[0]) if L else None
    w = next((w for w in WORDS if m and m[2] == w["title"][kind]), None)
    if not w or m[1] != m[1].upper():
        return err(f, 1, "line 1 must be " + " or ".join(f"'TOPIC · {w['title'][kind]}'" for w in WORDS))

    if kind == "Rules":
        if len(L) < 4 or not L[1] or L[1].startswith(" ") or L[2]:
            return err(f, 2, "line 2: the link line, not indented; line 3: empty")
        names = check_links(f, 2, L[1], w)
        if names and w["label"]["Rules"] in names.values():
            err(f, 2, f"another Rules sheet goes under '{w['see']}'")
        heads = [i for i in range(1, len(L)) if L[i].startswith("═")]
        for want, i in enumerate(heads, 1):
            if not re.fullmatch(rf"{want}\. \S.*", L[i - 1]):
                err(f, i, f"section heading must be '{want}. Title'")
            if L[i] != "═" * len(L[i - 1]):
                err(f, i + 1, "the ═ line must be as long as the heading")
            if L[i - 2] != "" or (i + 1 < len(L) and L[i + 1] != ""):
                err(f, i, "an empty line before and after a section heading")
        if not heads:
            err(f, 4, "no sections: '1. Title' with a ═ line under it")
        elif L[heads[-1] - 1].split(". ", 1)[-1] != w["more"]:
            err(f, heads[-1], f"the last section must be '{w['more']}'")
    else:
        if len(L) < 6 or L[1] or not L[2].startswith("  ") or not L[3].startswith("  ") or not L[3].strip():
            return err(f, 2, "lines 2-4: empty, the link line, the description (both indented by 2)")
        names = check_links(f, 3, L[2], w)
        if names is not None:
            rules = [t for t, label in names.items() if label == w["label"]["Rules"]]
            if len(rules) != 1 or not L[2].startswith(f"  {w['label']['Rules']}: "):
                err(f, 3, f"the link line starts with '{w['label']['Rules']}: <its one Rules sheet>'")
            elif path(rules[0]).is_file():
                back = path(rules[0]).read_text().split("\n")[1]
                if f.name not in re.split(r"[ ,|]+", back):
                    err(f, 3, f"{rules[0]} does not link back to {f.name} on its line 2")
        if "" not in L[4:6]:
            err(f, 5, "the description is one or two lines, then an empty line")
        if not any(line.startswith("┌") for line in L):
            err(f, 1, "a short sheet has a table")


def check_catalog():
    for f in (DIR / "refs", LOCAL / "refs"):
        if not f.is_file():
            continue
        for n, line in enumerate(f.read_text().split("\n"), 1):
            cells = line.split("│")
            if len(cells) != 3 or not re.search(r" (keys|ref|conv) ", cells[1]):
                continue
            if len(cells[2].strip()) > 40:
                err(f, n, "a catalog description has at most 40 characters")
            for k in cells[1].split():
                if not path(cells[0].strip() + k).is_file():
                    err(f, n, f"the catalog names {cells[0].strip()}{k}, which does not exist")


if __name__ == "__main__":
    own_check = LOCAL / "check.py"
    if own_check.is_file() and "--repo" not in sys.argv and Path(__file__).resolve() != own_check.resolve():
        print("check: local/check.py (--repo for the repo's check)", file=sys.stderr)
        runpy.run_path(str(own_check), run_name="__main__")
        sys.exit(0)
    args = [a for a in sys.argv[1:] if a != "--repo"]
    own = own_rules()
    if OWN_RULES.is_file() and "--repo" not in sys.argv:
        print("rules: local/convRules.md (--repo for the repo's rules)", file=sys.stderr)
    if args:
        targets = [path(a) for a in args]
    else:
        folders = [DIR / k.lower() for k in KINDS] + [LOCAL]
        targets = sorted(p for d in folders if d.is_dir() for p in d.iterdir()
                         if p.is_file() and "." not in p.name and p.name != "refs")
        # a sheet outside its kind's folder gets no alias
        for p in sorted(DIR.iterdir()):
            if p.is_file() and kind_of(p.name):
                err(p, 1, f"a sheet goes in {kind_of(p.name).lower()}/")
        check_catalog()
        # the templates follow the repo's rules, whatever the user's own rules say
        for t in sorted((DIR / "localDev").glob("template.*")):
            if t.suffix[1:] not in KINDS:
                err(t, 1, f"a template is template.<kind>: {', '.join(KINDS)}")
            else:
                check(t, t.suffix[1:])
    use(own)
    if not args:
        # the user's own templates follow the user's own rules, if they have them
        own_t = LOCAL / "templates"
        for t in sorted(own_t.iterdir()) if own_t.is_dir() else []:
            if t.name not in KINDS:
                err(t, 1, f"a template in local/templates/ is named after its kind: {', '.join(KINDS)}")
            else:
                check(t, t.name)
    for f in targets:
        use(own if f.parent == LOCAL else {})  # the repo's sheets always follow the repo's rules
        if f.parent != LOCAL and f != repo_path(f.name):
            err(f, 1, f"a {kind_of(f.name) or 'file without a kind'} goes in "
                      f"{repo_path(f.name).parent.relative_to(DIR)}/")
        check(f)
    print("\n".join(errors) or "OK")
    sys.exit(1 if errors else 0)
