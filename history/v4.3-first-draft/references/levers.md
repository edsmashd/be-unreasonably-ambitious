# Levers and their judges

Read this file at Step 2 to choose levers, and at Step 4 before you build. Each lever has its own judge. Pick levers by taste. A lever that changes nothing in the plan is waste.

## Contents

- Multiplicity: variants, coverage, reach, passes
- Altitude: the ladder
- Depth: work from the raw material
- Range: bring in other fields
- Comparative taste adjudication

## Choose the type

| Type | Question | Fits when | Skip when |
|---|---|---|---|
| Multiplicity | What would I make if making were free? | The outcome depends on choosing well, covering many cases, or reaching a destination | One check proves the task |
| Altitude | What is the goal beyond the goal? | The task serves an outcome people care about | The work is its own end |
| Depth | What would the best expert do, from the raw material? | The task should be done really well | Throwaway work |
| Range | Which other fields could do this better? | The result must land with people | A narrow fix with one right answer |

## Multiplicity

Multiplicity is what this skill adds to Felix Rieseberg's types. It has four levers.

### Variants

Use variants for taste problems: design, decks, copy, naming, architecture. On a small input, variants add less than coverage. Make only as many as the input can honestly support.

Run the four-stage loop: **Diverge, Compare, Recombine, Iterate**.

1. **Diverge with orthogonal briefs.** Write one short brief per variant before building any of them (often 5 to 10 when the input supports them). Vary the architecture, interaction model, narrative arc or visual grammar, not only colour or wording. Sample briefs: "Remove until it hurts." "Playful and physical, one accent colour." "Data-dense: everything on one screen." Merge near-duplicates before you build. Build on shared content and tokens so parts swap cleanly.
2. **Keep the builds independent.**
   - With subagents: give each brief to its own subagent. Do not show a subagent the other variants.
   - Without subagents: write all briefs first. Build each one in a clean pass. Do not copy from earlier builds. Say in the report that one author made all variants.
3. **Compare in a live combinator view.** Put every variant at real size on one comparison page, labelled with its brief. For UI, decks or modular parts, add a live combinator toggle. Let users or judges mix parts across variants live. Open and inspect every frame: blank renders are common.
4. **Recombine from 2 to 3 winners.** Judge all variants against the same criterion and a named reference bar. Pick a strong base, then graft the sharpest parts from 2 to 3 other variants onto it (for example: structure from A, navigation from B, headline framing from C). Name which variant supplied each part.
5. **Iterate on the merged build.** Run a targeted second pass using fresh critique against the reference bar, then re-run every objective check.

Judge:
- The comparison or combinator view at real size, plus the recombined winner after the critique pass.
- For UI and decks, add cheap objective checks: overflow at narrow widths, clipping, overlapping shapes, labels, contrast, tap-target size, visible focus. Run each check on the user's original first. If the original passes a check it should fail, the check is broken.
- For copy, write the criterion and reference bar first (for example: true, specific, makes a stranger click). See "Comparative taste adjudication" below.

### Coverage

Use coverage for correctness problems: bugs, migrations, compatibility, and facts in text. In test runs, coverage gave most of the value.

For facts:
1. List every factual claim, including the numbers you wrote yourself.
2. Read the source itself, not a summary of it.
3. Cut or flag each claim the source does not support.

For systems:
1. Name the axes. For example: OS, browser, account type, load.
2. Time one cell. Then pick the grid size that finishes in a few minutes. Say what a larger grid would add.
3. Build the grid. Cut a cell only with a stated reason.
4. Run every cell that remains. Each cell links to real evidence: a log line, a screenshot path or a test ID.
5. Mark a cell you could not run "not run", with the reason.
6. Guard against reward hacking. Run each check on a known-bad input first (the unfixed code is often best). Never weaken, delete, skip or mock a check to turn it green. Inspect test and eval diffs apart from code diffs.
7. Try to break the result on purpose. Choose the tools that fit the cause: stress runs, fuzzing, a debugger, or log analysis. These are options, not a checklist.

Judge: the matrix, with evidence in each cell, known-bad proof, clean test diffs and a summary row.

### Reach

Use reach for work that must land somewhere.

1. Find the destination first: the user's site, channel, repo or slide tool.
2. Make the formats that destination needs, finished to its standard. A copywriter delivers text. You can deliver the text, the publish-ready page and the explainer, if the destination needs them.
3. Stop at the destination. Do not make formats nobody asked for or will use.
4. Ask first if a format needs a paid tool or publishes anything.

Judge: each format works in its real destination. A page renders on a phone. A deck exports cleanly with zero overflow. A video plays. A post fits the channel limits.

### Passes

Use passes for any work the judge can score. Make, critique, remake. Spare no token on passes that improve the work. Spend none on passes that do not.

Stop when the judge passes, or when two passes in a row give no measurable gain. For a pass/fail judge, "no gain" means no new failure found.

Judge: the score improves between passes against the named reference bar.

## Altitude

Ask what the user wants to happen next. Build a ladder of three rungs:

1. Deliver the thing, with proof.
2. Serve the decision or the class of problem behind it. For example: find every crash of this kind, not only this one.
3. Replace the ritual. Ask why the job exists, then design a better way to reach that purpose than the current process, show from the user's own history that it would have done better, and run it beside the current one. Make it durable: a workflow that does the job without the user. Ask first if it runs on its own or installs anything persistent.

If a rung has no outside judge, step down one rung.

## Depth

Go one level below the task: to the raw data, the real tools and the underlying problem.

- Use the expert's instruments, not only their words. Where you would reach for a table, a data scientist may reach for a database and a model.
- Test what everyone believes against the raw data.
- Find one thing the user did not know, and show it with data.
- Run the plan through Felix's prompt, quoted in Step 2 of SKILL.md.

## Range

1. Turn the nouns into verbs. "A deck" becomes "get busy people to believe a story and decide in 30 minutes". The verbs show which fields help.
2. Assemble a crew: a field, the job it does, and the tool it uses. Raise the stakes: the work has to be amazing or aliens blow up Earth, so who does humanity send? For example, a red team of a short seller and a forensic accountant.
3. Do, do not play. Do what the field does, with its tools. Changing the vocabulary without changing the method is role play.
4. With subagents, give each field its own agent and run them in parallel.

## Comparative taste adjudication

Unanchored self-grading ("looks clean, 9 out of 10") flatters weak work. Make taste checks comparative and anchored:

1. Write the criterion before viewing variants. Name a concrete reference bar (an exemplar, the live baseline or an industry benchmark).
2. Put top candidates side by side (unlabelled if possible) in a fresh subagent or clean session. Ask it to pick against the criterion and reference bar, list flaws, and name parts to graft.
3. Without a fresh context, compare top candidates head to head against the reference bar yourself. Label the verdict "self-review" in the report.
4. Add objective checks wherever you can. They do not depend on taste.
