# smin: Spearmint

Spearmint is the Mint family for personal workflow: tinkerers, home labbers, makers, hackers, open-source maintainers, journalists, indie builders and gamers. It is Peppermint's sibling. Both build on the same shared libraries; they differ in who the software answers to.

| | Peppermint (`pmin`) | Spearmint (`smin`) |
|---|---|---|
| Answers to | the organisation | you |
| Record of changes | always kept, hash-chained, written before the change | yours to choose: none, encrypted, or amnesic (memory only) |
| Rules | compiled in; frameworks only tighten them | data you can edit; speed bumps, with hard stops only for leaks and irreversible loss |
| Second axis | 12 industries | 11 pursuits ([PURSUITS.md](PURSUITS.md)) |
| How careful | fixed by the organisation | 5 personas, an admin preset ([PERSONAS.md](PERSONAS.md)) |
| Network | assumed | offline first; each program says what it reaches |
| Map | [pmin](https://github.com/CurtisD4q/pmin) | this repository |

What stays the same: a program explains itself, shows a change before making it, is one binary with no daemon and no database, installs with one command, and runs on Linux first.

## Names

Every repository's name says who it is for:

| Prefix | Means | Examples |
|---|---|---|
| `min-` | Shared by both families: the core foundation, and anything one family uses that the other could use too | `min-base`, `min-kit`, `min-loom`, `min-hub`, `min-diskmap` |
| `pmin-` | Only for commercial and enterprise use | `pmin`, `pmin-industries`, `pmin-apps` |
| `smin-` | Only for Spearmint | this map; new projects called smin |

The shared CI enforces the rule: a `min-` repository never requires a `pmin-` or `smin-` one, and the two families never require each other. Something both could use becomes a `min-` repository, and each family plugs its own parts in from outside (as `pmin-apps` does for `min-hub`).

## Starting a Spearmint project

From a clone of [pmin](https://github.com/CurtisD4q/pmin), beside the libraries:

```
python3 pmin/scripts/new-program.py ../smin-vault --name vault --family smin
cd ../smin-vault && GOPRIVATE='github.com/CurtisD4q/*' go mod tidy && make install
```

That makes the repository and module `smin-vault`, with the command `vault`, its `pmin.json` (family `smin`), the GNU GPL v3 licence, install and release workflows, the daily bump and the shared CI. A Spearmint program uses the `min-` libraries and Spearmint's own `smin-` ones, never Peppermint's.

Before a program handles anything sensitive, read [THREAT-MODEL.md](THREAT-MODEL.md) and say in its README which tier it is built for.

## What is here

- [PURSUITS.md](PURSUITS.md): the eleven pursuits, how they were chosen, and `data/pursuits.json`
- [MATRIX.md](MATRIX.md): the 15 functions by the 11 pursuits, which cells have content (`scripts/sync-matrix.py`)
- [PERSONAS.md](PERSONAS.md): the five personas (admin presets), and `data/personas.json`
- [THREAT-MODEL.md](THREAT-MODEL.md): what Spearmint protects against, by tier, and what it does not
- [CATALOGUE.md](CATALOGUE.md): Spearmint's repositories

## Status

Released: `smin-vault` (`vault`) and `smin-labwatch` (`labwatch`); see [CATALOGUE.md](CATALOGUE.md). Next: [`smin-pursuits`](https://github.com/CurtisD4q/smin-pursuits), the pursuit frameworks, starting with `lab`.

## Licence

This map and every `smin-` project are GNU GPL v3 ([LICENSE](LICENSE)); `new-program.py --family smin` gives a new project the licence. The shared `min-` libraries are Apache 2.0, which GPL v3 projects can use, and they stay private.
