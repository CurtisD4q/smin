# Threat model

What a Spearmint program protects against depends on who might be against you. The tiers below go from mistakes to a determined adversary. Each program says in its README which tier it is built for, and makes no claim beyond it.

## T0: your own mistakes

Persona `open`: tinkering and building.

- A change is shown before it is made, and can be undone where that is possible.
- Files are written atomically, so a crash never leaves half a file.
- Work in progress is kept as recovery copies, unless the persona or the person turns them off.

## T1: exposure on a network

Persona `home`: machines you run yourself.

- No program listens on a port unless it says so and the person agrees.
- Admin access goes over WireGuard or Tailscale, not the open internet.
- Updates are pointed out, not applied silently.

## T2: stolen credentials and supply chain

Personas `careful` and `guarded`: open-source and security work.

- Secrets are kept in the kernel keyring and locked memory, never on the command line or in the environment where that can be avoided.
- Commits are signed, actions in CI are pinned to exact commits, and builds can be rebuilt and compared.
- A scan or a probe is checked against a stated scope before anything is sent.

## T3: a targeted adversary

Persona `hidden`: journalism and whistleblowing, against someone who can watch the network or seize the device.

- The record is amnesic: nothing about the work is written to disk.
- No network unless it goes over Tor.
- Metadata is stripped before anything is sent, and untrusted documents are opened only after conversion in a sandbox with no network.
- Each case has its own key.

## What Spearmint does not do

- **It is not an amnesic operating system.** For T3 work, run Spearmint inside Tails, or in a compartment like Qubes or the SecureDrop workstation. A program cannot hide what the system around it records.
- **It does not cover a shell beside it.** Anything typed into another terminal is outside every guarantee here.
- **Nothing is T3-ready until it has had an independent security review.** Until then, no Spearmint program should be presented as protecting sources.
- **The shared `min-` libraries are private.** People using a Spearmint program cannot read or rebuild the libraries under it, so they have to trust the author for that part. A program's T2 or T3 claims rest on its author's own review, and its README says so.
