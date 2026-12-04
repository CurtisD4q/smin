# Catalogue

Spearmint's own repositories. The shared `min-` libraries they build on are listed in [pmin's catalogue](https://github.com/CurtisD4q/pmin/blob/main/CATALOGUE.md).

| Repository | Persona | Tier | What it does | Status |
|---|---|---|---|---|
| [smin](https://github.com/CurtisD4q/smin) | all | — | This map: personas, threat model, catalogue | v0 |

Planned:

| Repository | Persona | Tier | What it will do |
|---|---|---|---|
| `smin-vault` | all | T2 | Secrets and keys: age identities, SSH-key recipients, kept in the kernel keyring, per project |
| home-lab health | `lab` | T1 | Are my services up and my backups running, built on `min-loom`, `min-jobhealth` and `min-lookout` |

Add a row when a repository is created with `new-program.py --family smin`.
