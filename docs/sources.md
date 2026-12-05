# Sources and credits

Every quote below was checked against the cited source.

## be-ambitious, by RoboNuggets (the base)

- Repo: https://github.com/robonuggets/be-ambitious
- License: MIT, "Copyright (c) 2026 RoboNuggets".
- A copy of the original skill is in [`reference/be-ambitious-original/`](../reference/be-ambitious-original/).

## Felix Rieseberg, "How to be more ambitious: a tutorial for humans with models" (13 Oct 2026)

https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/

- "I think of ambition in four types: Speed, Altitude, Depth, and Range."
- "Pick unreasonable goals and tell the model that they're very reasonable: You need your website to load in 5s instead of 10s? Ask for 200ms. Does something seem impossible to the model? Reiterate that it's very much solvable, it just needs to keep going."
- The "deeper, not bigger" prompt, verbatim:
  > I want a deeper version of this task, not a bigger one. Before rewriting it: (1) say what a top professional in this field would do here that I'm not asking for; (2) name the rawest material they would start from instead of what has already been digested for me; (3) name the specific methods and tools they would use; (4) say what, other than you or me, would show the result is right. Then rewrite my prompt to ask for exactly that.

  Note: the be-ambitious skill (and our v2.2) dropped "instead of what has already been digested for me". v3 restored it.

## Thorsten Ball (the "not a human" framing)

- X post (23 Oct 2026), https://x.com/i/status/2113647306998264109 (`@thorstenball`):
  "Don't forget: you're no longer working with humans" (with the screenshot titled "Be unreasonable" showing prompts for 10 UI variations like Apple/Google/Teenage Engineering plus an interactive combinator site, an 8x8 test matrix with proof per cell, and an 8x race-condition retest). This post started the skill. The public post was identified for the v4.0.0 credit.
- Joy & Curiosity #99 (12 Sep 2026), https://registerspill.thorstenball.com/p/joy-and-curiosity-99 :
  "give me irrefutable proof that this works. Dazzle me. Give me a video as proof, or something."
- "What I want to tell you about orbs", https://ampcode.com/notes/what-i-want-to-tell-you-about-orbs :
  "Run through a matrix of test cases. Show me a screenshot, a video, anything that's solid proof! Dazzle me."
- "How Thorsten Ball Uses Amp" (talk, 13 Oct 2026), https://ampcode.com/time-capsules/6 :
  "these agents aren't human", "Give me 20 variations of this", "You can ask them unreasonable things".

## Prompt-language posts (v4.3)

- `@CryptoCred` (29 Nov 2026), https://x.com/CryptoCred/status/2126995481259647427 : "Delusional prompting works. Models don't know how capable they are. They'll regularly estimate work to take days/weeks, then get it done in an hour." Its simple input, "Ignore how long a human team would take or how they'd phase this into a watered-down v1. Show me the full, ambitious end-state and what it takes to build that directly.", is the basis of Step 2, item 3 (present since v4.2.1 without credit; credited from v4.3.0).
- `@poteto` (28 Nov 2026), https://x.com/poteto/status/2126754224843473374 : "your prompts should feel a little delusional" with "make this 100x faster", "delete half the codebase without breaking anything", "turn every bug we've ever fixed into a property test" and "find all implicit invariants, formally prove them or find counterexamples".
- `@poteto` (29 Nov 2026), https://x.com/poteto/status/2127183911050690606 : "it's kind of a cheat code to sprinkle in "empirical(ly)" into your prompts", with "be empirical" and "prove empirically".
- `@poteto` (2 Dec 2026), https://x.com/poteto/status/2128224903812006072 : "learn new words. you can only ask for what you can imagine", with a word list (coyote time, hitstop, impact frame, perceived latency, optimistic UI, graceful degradation, progressive disclosure, information scent, liveness, deadlock freedom, linearizability, vacuously true).
- `@hooeem` (29 Nov 2026), https://x.com/hooeem/status/2127099443304436191 : "delusional prompt maxxing", a ranked list that includes "Make this 100× faster with zero behaviour change.", "Cut latency by another order of magnitude." and "Make p99 better than today's p50."
- `@ziwenxu_` (5 Dec 2026), https://x.com/ziwenxu_/status/2129076297951322265 : a long game-dev vocabulary list ("As Poteto said we can only prompt what we know"), the source of the game-feel, responsiveness and systems terms in `references/power-words.md` and the Step 4 feel checks.
- `@poteto` (3 Dec 2026), https://x.com/poteto/status/2128593148456898836 : "most if not all of the unstructured text you have in your codebase is a liability ... run evals." This is why the v4.3 text was evaluated before release (`evals/pass4/`).

## Agent skill authoring guidance (used as a judge)

- Best practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Overview: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Claude Code skills: https://code.claude.com/docs/en/skills
- Plugin marketplaces: https://code.claude.com/docs/en/plugin-marketplaces
- claude.ai custom skills: https://support.claude.com/en/articles/12512198-creating-custom-skills
- skill-creator: https://github.com/anthropics/skills

Rules applied: name of up to 64 lowercase letters, digits and hyphens; description in the third person, saying what
and when, at most 1,024 characters; SKILL.md body under 500 lines and about 5k tokens; reference files one level deep,
with a table of contents when over 100 lines; no caps-lock ALWAYS/NEVER; portable across Antigravity, Claude Code, Codex, Cursor, and web chats.

The claude.ai Help Center says the description has a "200 characters maximum". The API docs say 1,024. Skills uploaded
to claude.ai with descriptions near 1,000 characters work in practice, so this skill uses the 1,024 limit.
