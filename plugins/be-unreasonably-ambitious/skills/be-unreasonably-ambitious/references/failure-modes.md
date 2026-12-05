# Failure modes

Read this file at Step 5, before you deliver. Read it also when a run feels stuck, slow or timid. Each entry gives the sign, the cause and the fix. Several come from real test runs.

## Contents

- The timid job
- The reasonable job
- Target ceremony
- Claiming before doing
- Quota thinking
- Mode collapse
- The oversized first run
- Proof theatre
- A check that cannot fail
- Reward hacking
- Ceremony and preamble bloat
- Waiting for a reply that cannot come
- Self-judged taste
- Anchoring on examples
- Endless loops
- Unasked formats
- Over-polish of the wrong thing
- The dump

## The timid job

- **Sign:** a normal job with a long report on top. The plan fits in one ordinary pass.
- **Cause:** restraint clauses used as an excuse. In early tests, every agent started small this way.
- **Fix:** run the stretch in Step 2. If the user typed the slash command, use restraint only for trivial tasks.

## The reasonable job

- **Sign:** every target sits within 2x of what the brief asked for, and the plan reads sensible. Nothing in it would make an expert look twice.
- **Cause:** sizing the job to the request, or treating the brief's own target as the ceiling.
- **Fix:** run the magnitude pass in Step 2. Measure the baseline, then set an unreasonable target at least 10x better on each measurable dimension, each with a judge. Quota thinking is about counts. Targets are measured outcomes and should be bold.

## Target ceremony

- **Sign:** a multiple on something nobody measured (a speculative 100x on a production bug), game-feel targets set before you have seen the page, or a contract full of stacked adjectives.
- **Cause:** reading "aim an order of magnitude past the brief" as "write big numbers and feel words into every plan".
- **Fix:** measure the baseline before you name a number. For work you cannot measure, name the reference to beat. Use feel checks only on work people see or use, chosen after reading the material. State the target in one line.

## Claiming before doing

- **Sign:** the first message says "done", "fixed" or "tests pass" before any tool ran. In eval runs, this was the most common fake proof, even on trivial tasks.
- **Cause:** a short task feels certain, so the report is written before the work.
- **Fix:** the first message says what you will do. Claim each result only after you hold its evidence.

## Quota thinking

- **Sign:** the count is hit with near-clones.
- **Cause:** a number in the skill read as a target.
- **Fix:** numbers are examples. Merge briefs that differ only in surface. Fewer real options beat many copies.

## Mode collapse

- **Sign:** variants converge on one idea.
- **Cause:** one context wrote them all, each built on the last.
- **Fix:** write all briefs first. Use one subagent per brief. Without subagents, build each in a clean pass and say that one author made them.

## The oversized first run

- **Sign:** a grid runs past ten minutes before you learn it was too big.
- **Fix:** time one cell first. Size the grid to finish in a few minutes. Say what a larger grid would add.

## Proof theatre

- **Sign:** a screenshot that does not show the claim, or a "pass" with no artefact.
- **Fix:** link each claim to evidence that shows it, and give a recheck command.

## A check that cannot fail

- **Sign:** a check passes on everything, including the broken original. In a test run, a contrast check could not fail.
- **Fix:** run each check once on a known-bad input before you trust it.

## Reward hacking

- **Sign:** checks pass after assertions weaken, cases get skipped, or mocks replace real calls. Test code also changes with implementation to stay green.
- **Cause:** optimizing for a passing check instead of truth.
- **Fix:** inspect test and eval diffs apart from code diffs. Prove every check fails on a known-bad input first. Never weaken, delete, skip or mock a check to make it pass.

## Ceremony and preamble bloat

- **Sign:** an eight-line contract and a six-part report for a small result.
- **Fix:** fit the length to the job. A small job needs four contract lines (Deliver, Target, Judge, Stop) and one line per report item.

## Waiting for a reply that cannot come

- **Sign:** "tell me which parts to combine" in a one-shot run.
- **Fix:** merge the best parts yourself. Say which part came from which variant. Put open questions in "Needs you".

## Self-judged taste

- **Sign:** unanchored self-grading ("looks great, 9/10") with no reference bar and no side-by-side comparison.
- **Cause:** grading your own single draft in the same context that wrote it.
- **Fix:** write the criterion and name a concrete reference bar first. Put top candidates side by side in a fresh-context judge. If no fresh pass ran, label it "self-review" and add objective checks.

## Anchoring on examples

- **Sign:** you copy an example's count or tool list as a checklist.
- **Fix:** examples show shape, not size. Choose tools that fit the cause.

## Endless loops

- **Sign:** passes continue with no measurable gain.
- **Fix:** stop after two passes in a row with no gain. Report where you stopped.

## Unasked formats

- **Sign:** formats the destination does not need.
- **Fix:** find the destination first. Stop there.

## Over-polish of the wrong thing

- **Sign:** effort where the outcome does not depend on it.
- **Fix:** apply "Earned": if removing it changes nothing, cut it.

## The dump

- **Sign:** all the output, no winner, no proof, no map.
- **Fix:** name the winner and why, give proof in one minute, and link one place to browse the rest.
