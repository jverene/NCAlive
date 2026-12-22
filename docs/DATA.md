# Data: every file, its format, its conventions, and where each number comes from

This document describes the real data in the repository in full. It is written so that nobody has to open a file to know what is in it, and so that no number is ever reported without its source. The rules for keeping data apart are in `DATASETS.md`, under "Keeping data apart". The inventory of what exists in the world, most of which is not downloaded, is in `DATASETS.md` as well.

Contents: principles; the Secomb lab network files; the Secomb brain flow file; the Secomb 3D network files; ImageCAS-X; the Secomb lab code; units and conventions; the provenance of every number; what has not been examined.

## Principles

- Real data lives under `data/`. It is read only. The one file written there is `data/MANIFEST.md`, by `scripts/download.py`.
- Nothing under `data/` is in git except the manifest. Downloads are large and carry their own licences.
- Each real network is its own source, with its own rounding step and its own noise model.
- An assumption about a file is not used until it is an assertion in a committed script.

## How the downloads were made

`scripts/download.py` has four steps, each with a subcommand. Each uses `curl` over IPv4 with retries and resume, hashes what it fetched, and writes or replaces a row in `data/MANIFEST.md`.

| Step | What it does |
|---|---|
| `secomb-networks` | Fetches ten text files linked from six pages of the Secomb lab site |
| `secomb-code` | Shallow clones of four repositories of the Secomb lab, pinning the commit |
| `imagecas-x` | Fetches the ImageCAS-X archive and refuses to record it unless its size and md5 match the Zenodo record |
| `imagecas-x-unpack` | Extracts the verified archive into `data/ImageCAS-X/unpacked/`; nothing in it is run |

All were run on 2026-12-22. One practical note: Zenodo did not answer over IPv6 in this environment and timed out repeatedly; forcing IPv4 fixed it.
