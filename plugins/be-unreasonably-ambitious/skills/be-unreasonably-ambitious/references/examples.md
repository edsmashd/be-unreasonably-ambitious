# Examples

Read this file at Step 1 if you are unsure of the size, and at Step 5 to check your output shape. Each example shows an input and the shape of a good output. The counts here are illustrations. Fit the scale to your own input.

## Contents

- Design (task mode)
- Deck (task mode)
- Writing (task mode)
- Bug (task mode)
- Repro on a throwaway box
- Prompt mode
- Restraint
- Magnitude pass

## Design

Input: `/be-unreasonably-ambitious improve this settings screen` (a page with five controls).

Output shape:

```
Deliver: combinator page at /out/compare.html, merged final at /out/settings.html
Judge: objective UI checks at 360px and 1280px, plus a fresh-context pick against Linear settings as reference bar
Scale: a few variants. Five controls cannot support more truly different structures.
       Effort moves to checks, recombination and a critique pass.
Stop: checks pass on the final, or two passes with no new failure

[work]

Verdict: final passes all UI checks at both widths; the original failed two.
Pick: "one screen, grouped by task" (variant B) base, header from variant C, inline reset from variant A.
      Critique pass tightened 360px tap targets to beat the reference bar.
      Weak point: grouping assumes the user knows the task names.
Proof: overflow check, 360px | screenshot /out/b-360.png | npm run check:overflow
       contrast check failed on original (known-bad) | log /out/contrast.log | npm run check:contrast
       test diff reviewed separately | zero relaxed assertions
Browse: /out/compare.html
Needs you: confirm the task names in the grouping.
```

The briefs differ in interaction model and structure, not in colour. Near-duplicates were merged before any build.

## Deck

Input: `/be-unreasonably-ambitious build our Series A product pitch deck (PowerPoint)`.

Output shape:
- Diverge across 5 to 10 orthogonal narrative arcs and visual systems on the same verified company facts.
- Export each deck to `.pptx` and render slide thumbnails side by side on one comparison sheet.
- Check every slide for text overflow, clipped labels, overlapping shapes and contrast.
- Pick a base deck and graft the clearest slides from 2 to 3 variants. Run a second critique pass against a named reference deck.

Judge: zero overflow failures across rendered thumbnails and all metrics reconciled to raw sources. Include a fresh-context pick against the named reference bar.

## Writing

Input: `/be-unreasonably-ambitious write an article on phone battery myths`.

Output shape:
- Draft the article. Make several openings and headlines. Pick one against a written criterion and reference piece, and say why.
- List every factual claim, including numbers you wrote. Check each against its primary source. Cut or flag the rest. In a test run, this step caught a number the agent had invented.
- Lay out a finished page in the user's site style, and check it on a phone width.
- Make an explainer video only if the user names video or social as a destination. Ask first if it needs a paid tool.

Judge: every claim traced to a source, the page reads well on a phone.

## Bug

Input: `/be-unreasonably-ambitious fix this intermittent bug in the counter`.

Output shape:
- Reproduce it. Measure the loss.
- Build a harness. Time one run. Size the matrix to finish in a few minutes.
- Confirm the harness fails on the unfixed code. Then fix.
- Inspect test diffs apart from fix diffs; never relax or mock the harness to pass.
- Look for related damage the bug report did not mention. In a test run, this found a second corrupted field.
- Try to break the fix with the tool that fits the cause.
- List what you cannot see (for example, one process or many). Propose a staged rollout. Ask before any change to production.

Judge: the harness fails before the fix and passes after; test diffs stand clean; the matrix has evidence in each cell.

## Repro on a throwaway box

Input: the user gives an SSH key to a throwaway box and asks for the bug to be found and fixed.

Output shape: post the contract (deliverables, judge, stop rule, budget), then start without waiting. Set up the stack, reproduce the user's setup, show the bug, fix it, run the end-to-end matrix, record a demo. The access covers that box only. Put open questions in "Needs you" for when the user returns.

Judge: the recording plus the matrix. The bug appears before the fix and not after.

## Prompt mode

Input: `/be-unreasonably-ambitious rewrite this prompt for my coding agent: "add dark mode"`.

Output shape:

````
Goal beyond the goal: users can read the app comfortably in any light, with no regressions.

```
Add dark mode. Before you build, write short briefs for orthogonal approaches
(system-follow, user toggle, per-screen contrast tuning). Build each on the
same screens. Put them side by side on a live combinator page. Pick a base,
graft the best parts across variants, and run one critique pass against a named
reference app. Then test the winner on every screen at phone and desktop widths,
in both themes. Check contrast, focus rings and images. Run each check once on
the current light theme to prove it can fail. Never weaken or mock a check to
pass. Done means: every screen passes every check, with a screenshot per cell,
and a command I can run to recheck.
```

Raised: orthogonal variants, combinator merge, critique pass, full matrix, anti-reward-hacking checks.
Skipped: a design-token refactor; it does not change the outcome here.
````

## Magnitude pass

Input: `/be-unreasonably-ambitious make our report page load faster`. The user says it takes 10 seconds today.

Output shape:

```
Target: baseline 10 s (re-measured first) -> under 200 ms repeat visit, under 1 s first visit on 4G.
Judge: lab runs over a connection by device by visit matrix, same rig as the baseline, rig proven to catch a deliberately added blocking script.
Stop: the targets are met, or two passes in a row give no measurable gain and the remaining time is the measured network floor.
```

The first look is for the goal beyond the goal (serve repeat visits from the device, delete work the page never needed), then tuning.

Report against the targets with real numbers. A missed hard target with honest evidence is a good result.

## Restraint

Input: `/be-unreasonably-ambitious fix the typo in the README`.

Output, sent after the fix and the search ran:

```
Fixed "recieve" to "receive" in README.md line 12.
Searched the repo: 2 more in docs/setup.md, also fixed. The task needed no more.
```

No contract, no matrix, no report sections. The one cheap extra was the repo-wide search.

Counter-example: the user typed the slash command on a real task, and the agent cited restraint to do a normal job. That is the timid job. See failure-modes.md.
