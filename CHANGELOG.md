# Changelog

## 4.3.0
- Bolder language throughout: aim an order of magnitude past the brief on every dimension you can measure, a jaw-dropping standard against the best reference in the field, and "delusional but empirical" targets.
- New Step 2 magnitude pass: measure the baseline first, then name a target at least 10x better. No multiple goes on anything unmeasured. For unmeasurable work, name the reference to beat. Look first for the goal beyond the goal (delete the work, or make it incremental) before tuning.
- Step 2 now opens the plan with "Write the plan for an excellent job in a few lines. That is the baseline to beat, not the goal." and hill-climbs hard targets (measure, improve, measure again against the judge).
- New `references/power-words.md`: magnitude, standard, proof and game-feel vocabulary (from @poteto, @hooeem, @CryptoCred and @ziwenxu_), each tied to a method. Game-feel checks apply only to work people see or use, chosen after reading the material.
- Contract: a one-line Target (baseline and goal, or the reference to beat), no adjectives. Small jobs state Deliver, Target, Judge, Stop.
- Trivial asks: exactly one cheap extra check, not a stack.
- Restored from be-ambitious and Felix Rieseberg's article: "replace the ritual" top rung of the Altitude ladder, the "aliens blow up Earth" crew stakes, Locke and Latham on specific hard goals, permission to fail, and the self-efficacy close.
- New failure modes: "The reasonable job" and "Target ceremony".
- Credits added in `docs/sources.md`, including the previously missing credit for the Step 2 "watered-down v1" prompt (@CryptoCred).
- Eval record for the change in `evals/pass4/` and `evals/pass4b/`. `tools/score.py` takes `JUDGES` and `RESULTS_SUFFIX`; new `tools/length_restraint.py` and `tools/side_by_side.py`.

## 4.2.1
- Step 2 of `SKILL.md`: ignore how long a human team would take, or how they would phase this into a watered-down v1. Show the full, ambitious end-state and what it takes to build that directly.
- Synced version metadata to `4.2.1` across `SKILL.md`, `README.md`, `plugin.json`, and `marketplace.json`.

## 4.2.0
- Elevated **Engine 2 (First Principles and Abstraction Ladder)** in `references/thinking-engines.md` with full first-principles thinking protocols:
  - **Phase 0: Delete First (Question the Requirement):** test whether a step, screen, or feature should exist at all, and race a lean deletion variant head-to-head against additive builds.
  - **Three-Bucket Assumption Audit and Five Whys:** classify every baked-in constraint into Hard truths, Soft conventions, or Unverified beliefs, and run a fast Five Whys drill to expose phantom constraints.
  - **Bedrock Reconstruction:** clear the slate to hard truths alone and rebuild at least 1 clean variant upward without copying templates.
- Implemented the v4.1.0 prompt-mode friction fix across `SKILL.md` Step 2.5 and `references/thinking-engines.md`: in Prompt Mode, translate only the 1 or 2 engines that break the stated bottleneck into plain task instructions without dumping framework labels or stacking all four engines into a spec wall.
- Synced version metadata to `4.2.0` across `SKILL.md`, `README.md`, `plugin.json`, and `marketplace.json`.

## 4.1.0
- Added `references/thinking-engines.md` with four Step 2 / Step 4 engines:
  - **Engine 1 (Out-of-the-Box and Lateral Thinking):** Implicit-Rule Inversion, `Po -> Movement -> Operating Principle -> Concept Fan` (extending `lateral-thinking` MIT by `ysskrishna` and Edward de Bono), and an Anti-Mode-Collapse Tail Filter reserving at least 2 variant slots for non-obvious (<10% default likelihood) approaches.
  - **Engine 2 (Abstract Thinking):** Hayakawa / Bret Victor Ladder of Abstraction (`Step Up -> Step Across -> Step Down`) and First-Principles Strip down to hard constraints.
  - **Engine 3 (Cross-Domain Mechanism Transfer):** TRIZ-style concrete mechanism imports (never loose metaphors) and compact 2x2 or 3x3 morphological grids.
  - **Engine 4 (Adversarial Pre-Mortem and Multi-Lens Council):** 60-second hostile pre-mortem and 3 orthogonal stakeholder lenses before locking the winner.
- Wired `references/thinking-engines.md` into `SKILL.md` (`Where the detail is`, Step 2 Altitude/Range/Diverge triggers, Step 4 pre-lock stress test, and `metadata` version/credits) while keeping `SKILL.md` lean via progressive disclosure.
- Updated `README.md` with v4.1.0 details, `lateral-thinking` (`ysskrishna`, MIT) attribution, and a **Pairs Well With** companion skills guide; bumped `plugin.json` and `marketplace.json` to `4.1.0`.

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
