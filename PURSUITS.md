# Pursuits

Peppermint's second axis is the industry a person works in. Spearmint's is the **pursuit**: what a person is doing with their own machines and time. A pursuit is a framework, as an industry is in Peppermint: data that adds to the shared function modules (what to check, when, in which situation, what never to do, and named values), and runs nothing itself.

The first axis is the same in both families: the 15 things people use a terminal for (copy and find files, read text, edit config, pipes, schedules, build, processes, services, software, users and security, monitoring, other machines, transfers, Git, and help). Those are the `min-` function modules, listed in [pmin's MATRIX.md](https://github.com/CurtisD4q/pmin/blob/main/MATRIX.md).

So a Spearmint program is the modules, with the pursuits its person chose plugged in, under the persona (an admin preset, see [PERSONAS.md](PERSONAS.md)) that says how it records and reaches the network.

| Axis | Answers | Where |
|---|---|---|
| Function (15) | What am I doing at the terminal? | `min-` modules |
| Pursuit (11) | What is it for? | [`smin-pursuits`](https://github.com/CurtisD4q/smin-pursuits) |
| Persona (5) | How careful must the program be? | [data/personas.json](data/personas.json), admin only |

## The eleven

| # | Pursuit | Slug | Default persona | What it covers |
|---|---|---|---|---|
| 1 | Self-hosting and home lab | `lab` | `home` | Services, containers, VPNs, backups and a fleet of small machines you run for yourself and your household |
| 2 | Makers, hardware and radio | `maker` | `open` | Raspberry Pis, microcontrollers, 3D printers, serial consoles, SDR and amateur radio |
| 3 | Security research and CTF | `sec` | `guarded` | Bug bounties, capture-the-flag, reverse engineering and testing systems you are allowed to test |
| 4 | Open source maintenance | `oss` | `careful` | Reviewing and merging contributions, releasing, signing, and keeping dependencies safe |
| 5 | Journalism and source protection | `press` | `hidden` | Receiving and handling documents, protecting sources, stripping metadata and verifying material |
| 6 | Privacy and anonymity | `privacy` | `hidden` | Leaving data-hungry services, compartmentalising identities, and acting anonymously, whistleblowing included |
| 7 | Indie building and solo products | `indie` | `open` | Shipping and running a small product alone: a VPS, deploys, domains, payments and uptime |
| 8 | Desktop and dotfiles | `desk` | `open` | Your own workstation: shells, editors, window managers, themes and dotfiles across machines |
| 9 | Personal archives and media | `archive` | `home` | Photos, media libraries, backups and web archives, kept whole and readable for decades |
| 10 | Local AI | `ai` | `home` | Running models on your own hardware: GPUs, model files, local inference servers and their data |
| 11 | Gaming and emulation | `gaming` | `open` | Linux gaming, Proton and game prefixes, emulators, controllers, handhelds and save files |

The same list is in [data/pursuits.json](data/pursuits.json). A person may choose several; the default persona is only a suggestion.

## How they were chosen

Each candidate had to pass four tests:

1. **A real community** with its own tools, vocabulary and places to talk.
2. **It changes the modules**: it would make at least a few of the 15 check, allow or forbid something differently. A group that would get the same defaults as everyone else is not a pursuit.
3. **Terminal and Linux use** is common in it, by evidence, not assumption.
4. **Not part of another**: if every rule it needs is already in a wider pursuit, it merges.

Evidence used (December 2026):

- **Self-hosting**: the selfh.st 2025 survey (4,081 responses): privacy is the main reason given; Linux 81%, Proxmox 45%, Docker nearly nine in ten.
- **Makers**: Raspberry Pi user surveys (Farnell/Newark): about a third use one for personal projects; SDR and amateur radio are mature on Linux (the kernel carries AX.25).
- **Security research**: HackerOne and Bugcrowd hacker surveys: over a third hack as a hobby; interest in hacking AI systems doubled in a year.
- **Open source**: Tidelift maintainer surveys: under a quarter of maintainers' time is new code; reviewing and answering users take about a fifth, and security work has roughly tripled.
- **Journalism**: Pew's survey of investigative reporters: most spend little or no time learning to secure their work, so safe defaults matter more than options. SecureDrop's workflows (Tails, air gaps, document handling) set the practice.
- **Privacy**: Privacy Guides' threat-modelling material, which separates privacy from anonymity; the latter is where whistleblowing sits.
- **Indie building**: Indie Hackers stack threads and write-ups: a cheap VPS running the whole business is a common pattern.
- **Desktop**: a 2025 study of dotfiles found a quarter of the 500 most-starred GitHub users keep public dotfiles; Julia Evans' terminal survey found 84% customise colours and 53% changed their shell.
- **Archives**: self-hosting surveys (media servers and backups among the most common services) and consumer backup surveys.
- **Local AI**: home-lab write-ups running models on their own GPUs, and the security surveys' growing AI share.
- **Gaming**: Steam's hardware survey: Linux reached a record 5.3% in March 2026 and sits near 4%, with SteamOS around a quarter of it.

Considered and not taken: **learning** (everyone does it, and it is already function 15, help); **personal finance and notes** (too few rules of their own; they fit `archive` and `desk`).

## What a pursuit adds

The same five parts as a Peppermint industry, through [min-contracts `framework`](https://github.com/CurtisD4q/min-contracts):

| Part | Example from `sec` | Example from `press` |
|---|---|---|
| Specifications | Recon tools that should be found and their versions | Metadata a document can carry, to be listed before sending |
| Conditions | Only while an engagement is open | Only for files from outside |
| Contexts | `engagement`, `ctf`, `idle` | `desk`, `travelling`, `meeting a source` |
| Rules | Nothing is sent to a host outside the scope file | No cloud sync while `travelling`; no document opened outside the sandbox |
| Variables | `scope_file` | `case_key` |

Rules only tighten, as in Peppermint: a pursuit can forbid, never allow what the persona or the module refuses.

## How they are built

1. `smin-pursuits` holds one folder per pursuit, `<slug>/<module>/`, created only when it has real content. [MATRIX.md](MATRIX.md) shows which of the 165 cells are filled.
2. The first column filled whole is `lab`, wired into `labwatch` to prove it.
3. Then the columns whose rules forbid things: `press`, `privacy`, `sec`. Then the rest.
4. Anything two pursuits both need moves into the module itself (`PROMOTE.md` in `smin-pursuits`).
5. `smin-apps` plugs the chosen pursuits into the shared hub: `SMIN_PURSUITS=lab,sec`.
