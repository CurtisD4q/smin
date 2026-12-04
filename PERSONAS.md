# Personas

A persona is an **admin preset**: how careful a Spearmint program must be. It sets three things and nothing else: the record of changes, what the network may reach, and the threat-model tier. What a person is *doing* is their pursuit ([PURSUITS.md](PURSUITS.md)); each pursuit suggests a persona, and any persona can go with any pursuit.

Choose one with `SMIN_PERSONA`, or set the record alone with `SMIN_RECORD`. The same presets are in [data/personas.json](data/personas.json), for programs to read.

| Persona | Record of changes | Network | Tier | For |
|---|---|---|---|---|
| `open` | local, plain | allowed | T0 | Everyday tinkering and building |
| `home` | local, plain | LAN, plus WireGuard or Tailscale | T1 | Machines you run yourself |
| `careful` | local, plain | allowed | T2 | Work others depend on: signing, pinning, secrets kept out of files |
| `guarded` | local, encrypted | allowed, checked against a scope | T2 | Work that touches other people's systems |
| `hidden` | amnesic (memory only) | off, or Tor only | T3 | Work someone may try to watch or seize |

What the record settings mean:

- **plain**: a local record of changes, readable by you, where a changed or removed line is found.
- **encrypted**: the same, sealed with a key from your passphrase.
- **amnesic**: kept only in memory and gone when the program closes. Nothing about the work is written to disk.
- **none**: no record, only when chosen with `SMIN_RECORD=none`.

`hidden` is the strictest, and its defaults are only safe within the limits in [THREAT-MODEL.md](THREAT-MODEL.md). A Spearmint program does not replace an amnesic system such as Tails for that work; it is meant to run inside one.

## Earlier names

The first six personas were named after kinds of people, which now clash with pursuits. Programs still accept the old names for a while:

| Old | Now |
|---|---|
| `tinker`, `ship` | `open` |
| `lab` | `home` |
| `oss` | `careful` |
| `hack` | `guarded` |
| `press` | `hidden` |
