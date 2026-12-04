# Personas

Peppermint is organised by industry; Spearmint by what a person is doing. A persona is a set of defaults, not a restriction: it says how a program should behave for that kind of work, and a person can copy it and change any of it. The same defaults are in [data/personas.json](data/personas.json), so programs (and later `smin-profiles`) can read them.

| Persona | For | Record of changes | Network | What matters most |
|---|---|---|---|---|
| `tinker` | Tinkerers and makers | local, plain | allowed | Snapshots and undo; trying things safely |
| `lab` | Home labbers | local, plain | LAN, plus WireGuard or Tailscale | Services, backups, a fleet of small machines |
| `hack` | Hackers and security hobbyists | local, encrypted | allowed, checked against a scope | Scope, recon, notes |
| `oss` | Open-source contributors | local, plain | allowed | Fork, branch, sign, pull request, many repositories |
| `press` | Journalists and whistleblowers | amnesic (memory only) | off, or Tor only | Source protection, metadata, opening untrusted documents safely |
| `ship` | Indie builders | local, plain | allowed | Fast scaffolding, deploying to a VPS, dotfiles |

What the record settings mean:

- **plain**: a local record of changes, readable by you.
- **encrypted**: the same, encrypted at rest with your key.
- **amnesic**: kept only in memory and gone when the program closes. Nothing about the work is written to disk.

`press` is the strictest, and its defaults are only safe within the limits in [THREAT-MODEL.md](THREAT-MODEL.md). A Spearmint program does not replace an amnesic system such as Tails for that work; it is meant to run inside one.
