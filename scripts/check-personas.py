#!/usr/bin/env python3
"""Check data/personas.json: every persona has the fields programs read,
with values they understand."""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RECORD = {"plain", "encrypted", "amnesic", "none"}
NETWORK = {"allowed", "lan+vpn", "scoped", "tor-only", "off"}
TIERS = {"T0", "T1", "T2", "T3"}

data = json.load(open(os.path.join(HERE, "data", "personas.json"), encoding="utf-8"))
bad, seen = [], set()
for p in data.get("personas", []):
    pid = p.get("id", "?")
    if pid in seen:
        bad.append(f"{pid}: listed twice")
    seen.add(pid)
    for key, allowed in (("record", RECORD), ("network", NETWORK), ("tier", TIERS)):
        if p.get(key) not in allowed:
            bad.append(f"{pid}: {key} is {p.get(key)!r}, not one of {', '.join(sorted(allowed))}")
    if not p.get("name") or not p.get("focus"):
        bad.append(f"{pid}: needs a name and a focus")
if not seen:
    bad.append("no personas")
if bad:
    sys.exit("personas.json:\n  " + "\n  ".join(bad))
print(f"personas.json: {len(seen)} personas, all valid")
