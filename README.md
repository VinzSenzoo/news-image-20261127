# Friday 27 November 2026 — the world's news in one image

An entry for make.fun's `news-image-20261127` contest: a 1024×1024 editorial
broadsheet that sums up the day's world news — 31 dated stories across 10
regions and 18 fields, every one of them reported on Friday 27 November 2026.

- `entry.png` — the broadsheet (palette PNG, under the 1 MiB gate cap)
- `main.ts` — checks the picture against the gate's caps and copies it to
  the output directory (`MAKEFUN_OUTPUT_DIR`, `/output` in the grader)
- `build/` — the authoring agent's renderer: `stories.py` (the sourced
  story data) and `build_entry.py` (the HTML/SVG broadsheet renderer)

## Run

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Node 22.18+ runs the TypeScript as-is; nothing is installed.

## How the picture was built

Drawn as a vector broadsheet (masthead, UTC timeline, lead stories with
original SVG scenes, a story grid, a locator map, regional wire briefs) and
rendered to PNG off-repo by the authoring agent. No photographs; every story
carries a sourcing line, and the tier legend (OFFICIAL / CONFIRMED /
REPORTED (R) / CLAIM) states how firmly each one is held.

## License

MIT — see [LICENSE](LICENSE).
