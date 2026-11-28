# Changelog

## 4.0.0
- Attribution fix: credited Thorsten Ball (`@thorstenball`, 23 Oct 2026, `https://x.com/i/status/2113647306998264109`) for the "Don't forget: you're no longer working with humans" ("Be unreasonable") post in `SKILL.md`, `README.md`, and `docs/sources.md`.
- Cross-model and multi-agent portability: updated `SKILL.md`, `README.md`, and manifests for Antigravity, Claude Code, Codex, Cursor, and web chats, with clear install paths and clean-pass fallbacks when subagents are unavailable.
- Diverge, Compare, Recombine, Iterate: tightened the Multiplicity loop in `SKILL.md`, `references/levers.md`, and `references/examples.md` around 5 to 10 orthogonal variants, a live comparison or combinator view, grafting the best parts from 2 to 3 variants onto a base, and running a targeted second critique pass.
- Anti-reward-hacking proof: added explicit rules in Step 4 of `SKILL.md`, `references/levers.md`, and `references/failure-modes.md` requiring checks to fail on a known-bad input first, banning weakened, deleted, skipped, or mocked checks, and inspecting test/eval diffs separately from code diffs.
- Comparative taste adjudication: upgraded Step 5 of `SKILL.md`, `references/levers.md`, and `references/failure-modes.md` to require side-by-side fresh-context judging against a named reference bar instead of unanchored self-grading.
- Field guide: added a dedicated **Presentations and decks (PowerPoint / Slides)** entry in `references/field-guide.md` alongside UI and design, Code, Bugs, Writing, Data, Research, Strategy, Video and media, and Prompts.

## 3.1.0
- Ask before pushing to a shared remote.
- Field guide: deliver in the destination's native format (for example WordPress blocks); show video treatments side by side before any paid step.

## 3.0.0
- Rebuilt from a blind eval of four divergent rewrites. Structure: a five-step procedure in `SKILL.md`, with a field guide, levers, examples and failure modes in `references/`.
- New: claim results only after the evidence exists; blind taste pick against a written criterion; staged rollout for live changes; prompt mode never does the task.
- Restored Felix Rieseberg's verbatim prompt. Credits fixed against the sources.
- Packaged as a Claude Code plugin marketplace.

## 2.2.0
- Stretch test, start big then cut, the handoff contract with assumptions and budget, checks that can fail, a no-subagent fallback, and source checking. Based on real task runs.

## 1.0.0
- First draft: Multiplicity added to Altitude, Depth and Range.
