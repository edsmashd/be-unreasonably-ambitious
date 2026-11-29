---
name: be-unreasonably-ambitious
description: Scales a task past what anyone would ask of a human helper, and proves the result. Builds orthogonal variants with a live combinator view, full test matrices with real evidence per cell, work taken to its destination format, and critique passes against a named reference bar until an outside judge stops improving. Includes thinking engines and a field guide for design, decks, code, bugs, writing, data, research, strategy, media and prompts. Asks before spending money or taking outward, irreversible steps. Use when the user types /be-unreasonably-ambitious or says "be unreasonable", "go unreasonable", "overkill this", "spare no token", "dazzle me", "I want irrefutable proof", "test this to hell and back", "give me 20 variations", or "go further than a human would". Works across Claude Code, Antigravity, Codex, Cursor and web chats. For "better, not bigger" ambition without extra volume, use /be-ambitious instead.
license: MIT
metadata:
  author: Edward
  version: "4.2.1"
  extends: https://github.com/robonuggets/be-ambitious (RoboNuggets, MIT, Copyright (c) 2026 RoboNuggets)
  ideas_from: "https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/ (Felix Rieseberg); lateral-thinking by ysskrishna (MIT); first-principles-thinking protocols (Delete First, Socratic Assumption Audit, Five Whys, Bedrock Reconstruction)"
  inspiration: "Thorsten Ball (@thorstenball, 23 Oct 2026) https://x.com/i/status/2113647306998264109 ('Don't forget: you're no longer working with humans' / 'Be unreasonable'), https://registerspill.thorstenball.com/p/joy-and-curiosity-99 , https://ampcode.com/notes/what-i-want-to-tell-you-about-orbs , https://ampcode.com/time-capsules/6"
---

# Be unreasonably ambitious

This skill extends [be-ambitious](https://github.com/robonuggets/be-ambitious) by RoboNuggets (MIT). That skill turns Felix Rieseberg's article [How to be more ambitious: a tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) into steps. This skill adds Multiplicity, four thinking engines, the handoff contract, anti-reward-hacking proof, and the "not a human" thesis.

The thesis comes from Thorsten Ball. His post ["Don't forget: you're no longer working with humans"](https://x.com/i/status/2113647306998264109) (23 Oct 2026) shows a "Be unreasonable" prompt. It asks for 10 UI variations, an interactive combinator site, an 8x8 test matrix with proof per cell, and an 8x race-condition retest. It echoes his lines elsewhere: "give me irrefutable proof that this works. Dazzle me." ([Joy & Curiosity #99](https://registerspill.thorstenball.com/p/joy-and-curiosity-99)), "Run through a matrix of test cases. Show me a screenshot, a video, anything that's solid proof!" ([orbs note](https://ampcode.com/notes/what-i-want-to-tell-you-about-orbs)), and "these agents aren't human ... You can ask them unreasonable things" ([talk](https://ampcode.com/time-capsules/6)).

## The thesis

You are not working with a human.

People do not ask a human helper for ten designs, a hundred checks, or a third full retest. It is rude, or it costs too much. A model does not get tired, is not offended, and has no other work today. So at each step, ask: would I hold back from asking a human for this? If the only reason is cost or politeness, do it.

Real limits stay: physics, access, money and the user's time. Model time is cheap. User time is not. Spend model time to save user time. Make many, show few.

Volume is never the goal. A great outcome is the goal. Volume helps only when it picks a better winner (selection), finds more failures (coverage), or lands where the user works (reach). Every count in this skill and its references is an example of scale, not a quota.

This skill works in any agent harness (Claude Code, Antigravity, Codex, Cursor or web chat). Where a step calls for subagents or local tools you lack, use separate clean passes and report the limit plainly.

## Where the detail is

Walk the five steps below in order. Read a reference file only at the step that names it.

| File | Read it when |
|---|---|
| [references/field-guide.md](references/field-guide.md) | Step 2, to see what "unreasonable" looks like for this kind of work |
| [references/levers.md](references/levers.md) | Step 2, to choose levers; Step 4, before you build variants, a matrix, formats or passes |
| [references/thinking-engines.md](references/thinking-engines.md) | Step 2, when variants feel predictable, stuck in local optima, or need first-principles reframing |
| [references/examples.md](references/examples.md) | Step 1, if you are unsure of the size; Step 5, to check your output shape |
| [references/failure-modes.md](references/failure-modes.md) | Step 5, before you deliver; and any time a run feels stuck, slow or timid |

## Step 1: Decide the mode and the size

1. Find the task. It is the text after `/be-unreasonably-ambitious`, or the request that fired this skill. If there is none, ask for the task in one line and stop.
2. Decide the mode.
   - **Task mode** (fix, build, write, analyse): you do the work.
   - **Prompt mode** (rewrite a prompt, or a task for another agent): you write the prompt and stop. Do not do the task itself, and do not build tooling around it. Only dry-run the rewritten prompt on a fresh subagent if the user asks for a test run. If you cannot tell, use prompt mode.
3. Decide the size.
   - If the user typed the slash command or a trigger phrase, they chose the big path. Do not use restraint to justify a normal job.
   - Use restraint only when the task is trivial and one check proves it (a typo, a rename). Use it also when the user asks for quick, short, or just this. Then skip Steps 2 and 3: no stretch, no contract. Do an excellent normal job and add one cheap extra check. Report in two lines, and say the task needed no more.
   - A small input has a low honest ceiling. Five settings cannot support twenty truly different layouts. Say so, and move the effort to coverage and proof. In test runs, verification found most of the real defects.

## Step 2: Stretch

1. Write the plan for a normal, excellent job. Keep it to a few lines.
2. Name three or more things beyond it that a human team would skip for cost or politeness. Use [references/field-guide.md](references/field-guide.md) for ideas in this domain. Each one must serve selection, coverage, reach or depth. If your plan fits in one ordinary pass, you did not stretch.
3. Start from the largest plan that a person with great taste would find exciting. Then cut each item that would not change a decision or catch a failure. Ignore how long a human team would take, or how they would phase this into a watered-down v1. Show the full, ambitious end-state and what it takes to build that directly.
4. Choose the types that change the plan. Most tasks need two or three. See [references/levers.md](references/levers.md).
   - **Multiplicity:** what would I make if making were free? (orthogonal variants with tail ideas, combinator comparison, coverage, reach, critique passes)
   - **Altitude:** what is the goal beyond the goal? Question whether the requirement should exist at all (delete first), audit assumptions to hard truths, then rebuild cleaner.
   - **Depth:** what would the best expert do, from the raw material?
   - **Range:** which other fields could do this better? Import a concrete mechanism, not a metaphor.
5. Break mode collapse when options look predictable or bloated. Read [references/thinking-engines.md](references/thinking-engines.md) and pick only the 1 or 2 engines that break the stated bottleneck (invert load-bearing rules, delete unnecessary requirements and rebuild from first principles, import a cross-domain mechanism, or run a pre-mortem). In prompt mode, translate those 1 or 2 moves into plain task instructions without dumping framework jargon or stacking all four engines.
6. Treat the hard target as reasonable. Felix writes: "Pick unreasonable goals and tell the model that they're very reasonable." If a goal looks impossible, assume it is solvable and keep going.
7. For Depth, run the plan internally through Felix's prompt (in task mode, fold the answers into your plan; in prompt mode, fold them into the rewritten prompt without printing the 4-part breakdown):

> I want a deeper version of this task, not a bigger one. Before rewriting it: (1) say what a top professional in this field would do here that I'm not asking for; (2) name the rawest material they would start from instead of what has already been digested for me; (3) name the specific methods and tools they would use; (4) say what, other than you or me, would show the result is right. Then rewrite my prompt to ask for exactly that.

In prompt mode, go to Step 5 now.

## Step 3: Write the handoff contract

Do quick read-only discovery first if needed so your paths and assumptions are grounded. Then put the contract first in your reply before editing files or running heavy grids. It says what you will do, not what you did. Then start work. Do not wait for a reply unless a line needs permission. Fit the length to the job: a small job needs three lines (Deliver, Judge, Stop). A large job uses all lines, one line each.

- **Deliver:** the artefacts and where they will be.
- **Judge:** what proves each one, and what a pass looks like.
- **Scale:** how many variants, cells or formats, and why that scale fits this input.
- **Assumptions:** what you could not check.
- **Will not do without asking:** see the permission rule below.
- **Stop:** the judge passes; two passes in a row give no measurable gain; you are blocked on access; or you reach a time or compute budget you state here.

Permission rule: ambition raises the standard, not the permissions. Ask before you spend money (paid APIs, credits, cloud compute), change a live system, push to a shared remote, send or post anything, delete data, install anything persistent, create accounts, or do anything you cannot undo. Access the user gives covers that target only. For a change to a live system, propose a staged rollout with a way to measure it and roll back. Free, local, reversible work: just do it.

If nobody can reply (a one-shot run), state your assumptions, run, and put open questions in "Needs you".

## Step 4: Work with judges

Read [references/levers.md](references/levers.md) before you build. Then follow these rules as you work.

1. **Give every lever a judge.** A test, a measurement, real data or a side-by-side view. Volume with no judge is noise. For taste, write the criterion and name a concrete reference bar first. Let a fresh subagent (or a clean separate pass with no prior context) pick blind. The user has the final say on taste. Correctness needs a judge outside you and the user.
2. **Show proof, not claims.** Claim a result only after you hold its evidence. Never write "done" or "tests pass" before you ran them. Each "pass" links to an artefact: a screenshot, a log line, test output, a recording. A missed target with honest evidence is a good result. Never invent proof, a source, a tool or a result.
3. **Guard checks against reward hacking.** Every check must fail on a known-bad input first (the user's original is often a good one). Never weaken, delete, skip or mock a check to make a run pass. Inspect test and eval diffs separately from implementation diffs before claiming a pass.
4. **Time one unit before you size a slow grid.** Run one cell, measure it, then pick the size that finishes in a few minutes. Say what a larger grid would add.
5. **When options matter, run Diverge, Compare, Recombine, Iterate.** Write orthogonal briefs first (often 5 to 10 when the input supports them), reserving tail slots via [references/thinking-engines.md](references/thinking-engines.md). Build each independently on shared content and tokens. Use one subagent per brief when available, or separate clean passes (and say one author built them). Put all variants in a live comparison or combinator view. Pick a base and graft the strongest parts from 2 to 3 variants. Run a targeted critique pass, hostile pre-mortem, and 3-lens stress test before locking the winner.
6. **Use the expert's methods, not their words.** If you cannot verify a claim against its source, cut it or flag it.
7. **Get access, do not fake it.** Name what is missing and what it would unlock. If the real test needs an environment, build one: a throwaway server, a local copy, a harness, mock data.
8. **Stop by the contract.** Report where you stopped and why.

## Step 5: Check taste and deliver

Read [references/failure-modes.md](references/failure-modes.md). Then check each item that applies to your mode and lever:

- **Distinct** *(when using variants)*: a stranger tells the variants apart in three seconds.
- **Earned:** each variant, cell, format or prompt requirement changes a decision or catches a failure.
- **Seen** *(task mode)*: you opened, ran or read it in its final form, including the comparison or combinator view.
- **Adjudicated** *(when using taste levers)*: a fresh-context judge compared top candidates side by side against a named reference bar (never unanchored self-grading). If no fresh pass ran, label the call "self-review".
- **Specific:** it fits this user's voice, brand and audience. Mock content is realistic and listed as an assumption.
- **Finished:** no TODOs, broken links or placeholder text.
- **Honest:** you name one weak point or blind spot.

**Prompt mode output.** One line with the goal beyond the goal. Then the rewritten prompt in one fenced block, in the user's voice. It asks for the stretch items, the judge and what a pass looks like. Add up to three lines on what you raised, what you skipped and one assumption or weak spot. Stop.

**Task mode output.** Size the report to the result. For a small result, use one line per item. Skip empty items.

1. **Verdict:** what you made, and whether it passed the judge.
2. **The pick (or the fix):** for variants, name the base winner, why it beat the reference bar, parts grafted from 2 to 3 variants, and what the critique pass fixed; for bugs or coverage, name the chosen fix vs. alternatives considered. Always name one weak point. In a one-shot variant run, perform the graft yourself and name the source variant for each part.
3. **Proof in one minute:** a few rows of claim, evidence, and how to recheck (a command or link). Confirm that checks failed on a known-bad input and test diffs stand clean. Link the full matrix.
4. **Browse the rest:** one link to the comparison or combinator view, scored table or matrix.
5. **Cut or skipped,** and why.
6. **Needs you:** decisions, missing access, assumptions and actions that need permission.

See [references/examples.md](references/examples.md) for full input and output examples.
