# CLAUDE.md

## Commit message convention

This repo does not use conventional-commits prose. Commit subjects are a bracketed tag, and bodies
are a plain numbered list (no paragraphs), e.g.:

```
[bar-hbar-major-2]

1. `plotez` no longer applies its `rcParams` styling convention automatically on import.
   Opt in via `plotez.enable_style()` / `plotez.disable_style()` at runtime, or `PLOTEZ_AUTO_STYLE=1` at import time.
2. Added `grid` kwarg to `update_style()`/`enable_style()` to toggle `axes.grid` independently.
3. Fixed a double-grid artifact on twin-axis (`plot_with_dual_axes`) plots via `ax2.grid(False)`.
```

**Tag format**: `[<branch>-<major|minor>-N]`, optionally with a sub-index like `[<branch>-minor-2-1]`
for a follow-up tweak to `minor-2`.
- `<branch>` is the current working branch name (e.g. `bar-hbar`, `docfix`, `plotxy-fix`, `dev`).
- `major` = a substantive change: new public API, breaking/behavior changes, refactors, or anything that
  also touches `docs/CHANGELOG.md`.
- `minor` = smaller iterative work: cosmetic fixes, small corrections, doc/README tweaks, cleanup.
- `major` and `minor` are **independent counters** — each continues from its own most recent tag on the
  branch (`git log --oneline` for the branch), regardless of how many commits of the *other* kind happened
  in between. A `major` commit does not reset or bump the `minor` counter, and vice versa. Example: if the
  most recent tags on a branch are `...-major-1`, then `...-minor-1`, then a new `major` commit, the next
  `minor` commit is still `...-minor-2` (continuing from `...-minor-1`), not `...-minor-3`.
- Do not create the squash/merge commit back to `main` (e.g. via a PR) — that step is done manually by the
  repo owner, not by Claude.

**Body**: plain numbered list, one item per change, backtick any identifiers (function/file/class names).
Write one sentence per line and don't wrap it, however long it is; further sentences of an item go on their own indented lines.
No prose paragraphs, no "why" narrative — just what changed.

Keep the `Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>` / `Claude-Session:` trailer on commits
made by Claude, appended after the numbered list, regardless of the tag format above.

## Fixing an unpushed commit

If the tip commit on the current branch hasn't been pushed yet (check with `git status -sb` — no
`[ahead N]` beyond what's expected, or compare `git log -1 --format=%H` against
`git log origin/<branch> -1 --format=%H`), it can be corrected in place with `git commit --amend` instead
of adding a new commit on top. This rewrites that one commit (message and/or staged file changes) without
touching any commit that's already on `origin`. Never amend a commit that's already been pushed unless
explicitly asked to force-push.

## Seeding

Applies to `examples/`, `tests/` and code shown in the docs.

- The master seed is `1234`; don't pick a new literal.
- Example scripts write the seed out rather than importing it, because they are shown in `README.md` and the docs and must run when copied.
- Each example builds one generator at the top, `rng = np.random.default_rng(1234)`, and passes that object to everything that needs random numbers.
- Tests take the `rng` fixture from `tests/conftest.py` instead of building their own generator.
- Don't pass the bare seed around, and don't use the global `np.random.*` functions.
- Never re-seed inside a loop: runs that should be independent would get identical numbers.
- If something needs several independent generators, derive them from the master one with `rng.spawn(n)`.
- Don't create a generator where no random numbers are used.
- After changing a seed in an example, run the script twice and check that the images are identical.
- If the workload is shrunk to make that check faster, restore it before finishing.

## Prose formatting

Applies to prose files: `docs/`, `README.md`, `docs/CHANGELOG.md` and this file.

- Write one sentence per line: never wrap a sentence across lines, and never put two sentences on one line.
- Reflow an existing paragraph to this format when editing it; leave paragraphs that aren't being edited alone.
- Tables, code blocks and other structured blocks keep their own layout.
- Commit messages follow the same one-sentence-per-line rule inside their numbered list.
- Docstrings and code comments keep the 120-character limit.
- A caption or status note describes what is there; conclusions belong in the surrounding text.
