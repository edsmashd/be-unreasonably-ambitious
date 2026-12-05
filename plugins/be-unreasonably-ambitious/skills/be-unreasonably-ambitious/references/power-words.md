# Power words

Read this file at Step 2, when you write the target or a prompt for another agent, and at Step 4 when the output is something people see or use and you pick feel checks. Models rise to the language they are given, so give them ambitious language. Keep every word tied to a method and a judge. A word you do not act on is role play.

## Contents

- Magnitude: targets that sound delusional
- Standard: taste bars
- Proof: verbs that demand evidence
- Game feel and craft (only for work people see or use)
- Precision words from the field
- Finding the words you do not know

## Magnitude: targets that sound delusional

Pair a measurable target with an impossible-sounding qualifier. These are shapes, not a checklist:

- "Make this 100x faster with zero behaviour change."
- "Cut latency by another order of magnitude."
- "Delete half the codebase without breaking anything."
- "Turn every bug we have ever fixed into a property test."
- "Find all implicit invariants, then formally prove them or find counterexamples."
- "Make p99 better than today's p50."
- "Make this the reference implementation that others are measured against."
- Felix Rieseberg: needs 5 seconds, ask for 200 milliseconds.

If the target has no number, give it a bar to beat: the best product, paper, page or codebase in the field.

## Standard: taste bars

- Jaw-dropping: a top professional in the field stops and looks twice.
- Passes every taste bar: write the bars for this task first, after reading the material, then check each one against a named reference.
- Beats the best in its field, not the average.
- "Ask what would make this 100x better, then do that."

## Proof: verbs that demand evidence

- "Be empirical." "Prove empirically."
- "Survive a million fuzz inputs with zero panics or mismatches."
- "Show it fails on the known-bad input first."
- "Make it correct by construction."
- "Find the counterexample or prove there is none."

## Game feel and craft

Apply this section only when the output is something people see or use (UI, product, deck, media). Read the material first, then pick the 2 or 3 terms that fit. Skip it for code fixes, analysis and research, and never set these as default targets. These terms are from @ziwenxu_'s vocabulary list (https://x.com/ziwenxu_/status/2129076297951322265), itself built on @poteto's "learn new words. you can only ask for what you can imagine". Use a term only when it names a method or a check for this task. Skip the rest.

### Feel (what the result does to a person)

- Juice: every important action has extra sensory payoff. Check feedback layering (visual + motion + sound, and haptics if the surface has them).
- Weight / heft: motion and typography feel solid, not weightless. Use anticipation, follow-through, overshoot and easing curves. Use squash and stretch only when the form supports it.
- Readability / telegraphing: the next move is obvious before the user hunts. Check visual hierarchy, information scent, affordances, signifiers, progressive disclosure and legibility at real size and at a distance.
- Flow: the user stays in the work. Cut hitches, stutter and anything that breaks the core loop.
- Forgiveness: if the user is slightly late or slightly off, the product still does what they meant. The game-dev names are coyote time, input buffering, ledge forgiveness and corner correction. Apply the same idea to forms, gestures, shortcuts and undo.

### Responsiveness

- Perceived latency and instant feedback. Optimistic UI where it is safe. Graceful degradation and progressive enhancement when the network or device is weak. Skeleton screens or other loading masking so waits never feel like a stall. Measure percentile frame times (p99), not averages. Stay inside the frame budget; no hitches.

### First-time path

- Teach by doing along the golden path (FTUE). Breadcrumbing and discoverability beat a manual. Meaningful choice and user agency stay intact: do not hide the cost of an action.

### Production

- Look development against a named reference (reference matching). Blind review. Playtesting. Visual regression testing, golden and snapshot tests, regression gates. Kill switches for anything risky you ship.

### When the task is a game, a renderer or audio

Do not guess at specialist terms (hitstop, impact frame, PBR, spatial audio, rollback netcode and the rest of the list). Ask for the field's own terms and pair each with a method, as in the last section.

## Precision words from the field

A precise word asks for a precise method. Use the ones that fit the task. Each needs its method.

- Systems: invariants, liveness, deadlock freedom, linearizability, idempotency, determinism, atomicity, vacuously true, fuzzing, property-based testing, golden and snapshot tests, regression gates.
- Interface and speed: perceived latency, optimistic UI, graceful degradation, progressive enhancement, progressive disclosure, information scent, skeleton screens, percentile frame times.
- Quality control: blind review, reference matching, visual regression testing, bisecting regressions.

## Finding the words you do not know

You can only ask for what you can imagine. When the task sits in a field with deep vocabulary (games, rendering, audio, security, finance, medicine), do not guess. Ask first:

> List the 20 terms the best practitioners in this field use for this kind of work that I have not used. Say which ones apply here and what method each one demands.

Fold the 8 to 12 that apply into the contract and the checks. Drop the rest.

## Sources

See docs/sources.md for the posts these words come from.
