#!/usr/bin/env python3
"""Check data/personas.json and data/pursuits.json: every persona has the
settings programs read, with values they understand, and every pursuit
names a persona that exists and a slug no persona uses."""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RECORD = {"plain", "encrypted", "amnesic", "none"}
NETWORK = {"allowed", "lan+vpn", "scoped", "tor-only", "off"}
TIERS = {"T0", "T1", "T2", "T3"}

def load(name):
    return json.load(open(os.path.join(HERE, "data", name), encoding="utf-8"))

bad, personas, old = [], set(), {}
for p in load("personas.json").get("personas", []):
    pid = p.get("id", "?")
    if pid in personas:
        bad.append(f"persona {pid}: listed twice")
    personas.add(pid)
    for key, allowed in (("record", RECORD), ("network", NETWORK), ("tier", TIERS)):
        if p.get(key) not in allowed:
            bad.append(f"persona {pid}: {key} is {p.get(key)!r}, not one of {', '.join(sorted(allowed))}")
    if not p.get("name") or not p.get("plain"):
        bad.append(f"persona {pid}: needs a name and a plain description")
    for w in p.get("was", []):
        if w in old:
            bad.append(f"old persona name {w} points at both {old[w]} and {pid}")
        old[w] = pid
if not personas:
    bad.append("no personas")

slugs, numbers = set(), []
for q in load("pursuits.json").get("pursuits", []):
    s = q.get("slug", "?")
    if not re.fullmatch(r"[a-z][a-z0-9]*", s):
        bad.append(f"pursuit {s}: a slug is lower-case letters and digits")
    if s in slugs:
        bad.append(f"pursuit {s}: listed twice")
    if s in personas:
        bad.append(f"pursuit {s}: a persona has the same name")
    slugs.add(s)
    numbers.append(q.get("number"))
    if q.get("persona") not in personas:
        bad.append(f"pursuit {s}: persona {q.get('persona')!r} does not exist")
    if not q.get("name") or not q.get("plain"):
        bad.append(f"pursuit {s}: needs a name and a plain description")
if numbers != list(range(1, len(numbers) + 1)):
    bad.append("pursuits are not numbered 1, 2, 3 ... in order")

if bad:
    sys.exit("data:\n  " + "\n  ".join(bad))
print(f"data: {len(personas)} personas and {len(slugs)} pursuits, all valid")
