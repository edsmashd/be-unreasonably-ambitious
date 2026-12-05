# Be Unreasonably Ambitious (v4.3.0)

**An agent skill that aims an order of magnitude past the brief, at a jaw-dropping standard, and proves the result.**

Works across **Claude Code, Antigravity (Gemini and multi-model), Codex, Cursor, and claude.ai**.

Most people size a job to what feels reasonable. This skill sizes it to what is possible, then goes past that. A human team would skip ten designs, a hundred checks and a third full retest, for cost or politeness. An agent has neither excuse: it does not tire, nobody is offended, and it has no other work today.

At each step the skill applies one test: *would a human team skip this for cost or politeness?* If that is the only reason, it does it. On every dimension it can measure, it measures the baseline first and then aims at least 10x better. Asked for a 5 second page load, it aims for 200 milliseconds. Asked for a fix, it aims for the whole class of failure gone for good. The standard is jaw-dropping: work that passes every taste bar against the best reference in its field.

Hard targets are hill-climbed: measure, improve, measure again against an outside judge. Honest misses beat faked hits, so a hard target missed with real numbers is a good result and a faked one is a failure. Counts are examples and targets are not. Every variant, test cell or format still has to earn its place: a better pick, a failure found, or work taken closer to where it is used. The user's attention is the scarce resource, so the skill builds many and shows the winner and the proof.

## What it does

- **Diverge, Compare, Recombine, Iterate.** Writes orthogonal briefs (often 5 to 10 when the input supports them) before building any variant, builds each in isolation on shared content and tokens, renders them side by side in a live comparison or combinator view, grafts the strongest parts from 2 to 3 variants onto a base, and runs a targeted critique pass on the merged build.
- **Four thinking engines (`references/thinking-engines.md`).** Escapes predictable middle-of-the-distribution ideas using lateral rule inversion (`Po -> Movement -> Principle -> Concept Fan`) and a <10% tail filter, full first-principles deconstruction (Delete First, Three-Bucket Assumption Audit, Five Whys, Bedrock Reconstruction, and the Abstraction Ladder), TRIZ cross-domain mechanism transfer with morphological grids, and a 60-second hostile pre-mortem plus 3-lens council before locking winners.
- **A magnitude pass and hill-climb.** For every dimension it can measure (speed, size, error rate, coverage, cost, conversion), it measures the baseline first, then sets a target at least 10x better and climbs to it by measure-improve-measure passes with a stop rule. It looks first for the goal beyond the goal: delete the work, or make it incremental, before tuning it. No multiple goes on anything unmeasured. For unmeasurable work it names the best reference in the field to beat.
- **Game feel for work people see or use.** For UI, products, decks and media, it reads the material first, then picks the feel checks that fit: juice and layered feedback, readability and telegraphing, perceived latency, motion, forgiveness, and look development against a reference. It skips these for code fixes, analysis and research.
- **Power words (`references/power-words.md`).** High-signal vocabulary from the community ("make this 100x faster with zero behaviour change", "prove empirically", game-dev and systems terms), each tied to a method, because new vocabulary without a new method is role play.
- **Matrices with anti-reward-hacking proof.** Names the axes, times one cell, and sizes the grid to finish in minutes. Links every cell to a log line, screenshot or test ID. Runs every check on a known-bad input first, never weakens, skips or mocks checks to pass, and inspects test and eval diffs separately from code diffs.
- **Comparative taste adjudication.** Replaces unanchored self-grading with side-by-side comparison against a concrete reference bar in a fresh-context judge (or explicitly marked "self-review" when no fresh pass is available).
- **Work taken to its destination.** Finds where the work lands (WordPress blocks, the repo, PowerPoint/Slides decks) and finishes it there. Stops at the destination and makes no unasked formats.
- **A handoff contract** for long hands-off runs: what it will deliver, the judge, the scale, assumptions, a stop rule and a budget. Then it starts without waiting.
- **A 10-domain field guide** for what "unreasonable" looks like in UI and design, presentations and decks (PowerPoint / Slides), code, bugs, writing, data, research, strategy, media and prompts.
- **A narrow exception for trivial asks.** A typo gets fixed, plus exactly one extra check, in two lines.
- **Permission stays fixed.** "Ambition raises the standard, never the permissions." It asks before spending money, pushing, deploying, sending or deleting.

## Install

### Antigravity (Gemini / multi-model)

Copy `plugins/be-unreasonably-ambitious/skills/be-unreasonably-ambitious/` into your global or workspace skills folder:

```bash
# Global (all workspaces)
cp -r plugins/be-unreasonably-ambitious/skills/be-unreasonably-ambitious ~/.agents/skills/be-unreasonably-ambitious

# Or workspace-local
cp -r plugins/be-unreasonably-ambitious/skills/be-unreasonably-ambitious .agents/skills/be-unreasonably-ambitious
```

On Windows PowerShell:

```powershell
Copy-Item -Recurse plugins\be-unreasonably-ambitious\skills\be-unreasonably-ambitious "$HOME\.agents\skills\be-unreasonably-ambitious"
```

### Claude Code (plugin)

```
/plugin marketplace add edsmashd/be-unreasonably-ambitious
/plugin install be-unreasonably-ambitious@be-unreasonably-ambitious
```

### Claude Code (manual)

Copy `plugins/be-unreasonably-ambitious/skills/be-unreasonably-ambitious/` to `~/.claude/skills/be-unreasonably-ambitious/` (personal) or `.claude/skills/be-unreasonably-ambitious/` (project).

### Codex and Cursor

- **Codex:** copy `plugins/be-unreasonably-ambitious/skills/be-unreasonably-ambitious/` to `~/.agents/skills/be-unreasonably-ambitious/` (or `~/.codex/skills/be-unreasonably-ambitious/`, or `.agents/skills/` inside a repo).
- **Cursor:** copy `plugins/be-unreasonably-ambitious/skills/be-unreasonably-ambitious/` to `~/.cursor/skills/be-unreasonably-ambitious/` (personal) or `.cursor/skills/be-unreasonably-ambitious/` (project).

### claude.ai

Download `be-unreasonably-ambitious.zip` from [Releases](../../releases). Then upload it under Customize > Skills (Settings > Features on some plans).

Cost: about 360 tokens load per session (the name and description). About 4,300 more load when the skill fires. Reference files load only at the step that needs them.

## Use

```
/be-unreasonably-ambitious redesign our pricing page
/be-unreasonably-ambitious build our Series A pitch deck in PowerPoint
/be-unreasonably-ambitious fix this intermittent checkout bug
/be-unreasonably-ambitious rewrite this prompt for my agent: "Write a blog post about our new feature."
```

As a Claude Code plugin, the command carries the plugin prefix: `/be-unreasonably-ambitious:be-unreasonably-ambitious`. Across any agent (Antigravity, Claude Code, Codex, Cursor, web chats), it also triggers on phrases such as "be unreasonable", "go unreasonable", "overkill this", "spare no token", "dazzle me", "I want irrefutable proof", "test this to hell and back" "give me 20 variations", "make it 100x better" and "jaw-dropping". Agents with subagent tools run variants and fresh-context judging in parallel; single-context agents automatically use separate clean passes.

The original [be-ambitious](https://github.com/robonuggets/be-ambitious) by RoboNuggets is the base this extends.

## Pairs Well With

`be-unreasonably-ambitious` drives scale, divergence, and proof. Pair it with domain specialists when you want an even higher ceiling:

- **Lateral thinking and a multi-advisor review:** Deepen Step 2 divergence with dedicated `Po` and concept-fan passes, and convene a 5-advisor anonymized council for strategic forks and comparative taste picks. Engine 1 already extends the public `lateral-thinking` skill by `ysskrishna` (MIT).
- **UI design and live browser critique:** Raise visual craft on Step 4 web variants, combinator views, responsive layout audits, and design-system polish. Use the browser tools in the agent harness.
- **Deep research and fact-checking:** Run multi-pass primary-source research and an independent adversarial fact-check on claim-heavy decks, articles, and memos.
- **Throwaway prototyping and domain modeling:** Spin up disposable prototypes to validate state models fast, and sharpen domain boundaries before committing code.
- **A personal voice profile:** Ground copy, scripts, essays, and outbound variants in a voice profile the user supplies, and run a de-AI humanization pass before delivery.

## Evidence

**Pass 2, the v3.0 spine (which v4.x builds on).** Tested blind on 12 scenarios with hidden rubrics. Four isolated rewrites, the previous version and two controls were scored by independent judges (r = 0.96).

| Version | Overall (1-10) | Worst scenario |
|---|---|---|
| **v3.0 (evaluated spine)** | **8.79** | **8** |
| v2.2 (previous) | 8.33 | 7 |
| best single rewrite | 8.46 | 7 |
| no skill | 5.08 | 4 |

**Pass 4a, the first v4.3 draft (5 Dec 2026).** 13 scenarios: the same 12 with unchanged rubrics, plus S13, a magnitude scenario whose rubric was written and hashed before any output existed. Two blind judges, r = 0.96. The 12 original rubrics reward restraint and "justify the scale instead of a quota". They do not reward 10x targets. Only S13 does.

| Arm | Rubric met % | Overall (1-10) | Worst rating |
|---|---|---|---|
| v4.2.1 | 98.1 | 8.73 | 7 |
| v4.3 first draft | 98.5 | 8.38 | 7 |
| no skill | 62.0 | 4.92 | 3 |

The draft won S13 (8.5 against 8; v4.2.1 lost points for a vague "few minutes" target) and lost most other scenarios. Both judges marked it down for ceremony: juice and "10x weight" targets set before the page was seen (S01, S05), a speculative 100x target on a production bug that was not measurable (S02), and heavier volume (S11). On S04 (a "quick" rename) no skill scored highest, 8 against 7.5 for the draft and 7 for v4.2.1: both skills stacked several checks where one was asked for.

**Pass 4b, v4.3.0 as released.** v4.3.0 fixes those findings: multiples only on measured dimensions, baseline first; feel checks only for work people see or use, chosen after reading the material; a one-line target in the contract; exactly one extra check on trivial asks. Judges C and D, seeds 31 and 47. Full record in `evals/pass4b/`.

| Arm | Rubric met % | Overall (1-10) | Worst rating |
|---|---|---|---|
| v4.3.0 final (A2) | 97.8 | 8.77 | 8 |
| v4.2.1 | 97.7 | 8.69 | 7 |
| v4.3 first draft | 98.1 | 8.23 | 7 |
| no skill | 59.8 | 4.88 | 4 |

Different passes used different judges and scenario sets, so their numbers are not directly comparable. Eval subjects write plans, not finished work, and judges are models. The record is in [`evals/pass4/`](evals/pass4/), [`evals/pass4b/`](evals/pass4b/) and [how it was built](docs/how-it-was-built.md).

## Repository

```
plugins/be-unreasonably-ambitious/skills/be-unreasonably-ambitious/   the skill (SKILL.md + references/)
.claude-plugin/marketplace.json                                      plugin marketplace
docs/sources.md                                                      every source, quote-checked
docs/how-it-was-built.md                                             versions, evals, results, limits
evals/                                                               scenarios, responses, judgements, results
tools/                                                               lint, blind packet builder, scorer
reference/be-ambitious-original/                                     the MIT original this extends
history/                                                             v2.2, v3.0 and the four v3 candidates
```

## Credits

- [be-ambitious](https://github.com/robonuggets/be-ambitious) by RoboNuggets (MIT), the base this extends.
- `lateral-thinking` by `ysskrishna` (MIT), whose `Po -> Principle -> Concept Fan` and implicit-rule escape flow informs Engine 1 in `references/thinking-engines.md`, alongside ideas from Edward de Bono, S.I. Hayakawa, Bret Victor, Genrich Altshuller (TRIZ), Fritz Zwicky, and Gary Klein.
- Felix Rieseberg, [How to be more ambitious: a tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/): Speed, Altitude, Depth and Range, and the "deeper, not bigger" prompt.
- Prompt language for the targets, from posts on X: [@poteto](https://x.com/poteto/status/2126754224843473374) ("your prompts should feel a little delusional"), [@poteto](https://x.com/poteto/status/2127183911050690606) ("be empirical", "prove empirically"), [@poteto](https://x.com/poteto/status/2128224903812006072) ("learn new words. you can only ask for what you can imagine"), [@hooeem](https://x.com/hooeem/status/2127099443304436191) ("delusional prompt maxxing"), [@CryptoCred](https://x.com/CryptoCred/status/2126995481259647427) (the "full, ambitious end-state" prompt in Step 2) and [@ziwenxu_](https://x.com/ziwenxu_/status/2129076297951322265) (the game-dev vocabulary list behind the game-feel checks).
- Thorsten Ball (`@thorstenball`), whose post ["Don't forget: you're no longer working with humans"](https://x.com/i/status/2113647306998264109) (23 Oct 2026, screenshot titled "Be unreasonable": 10 UI variations plus an interactive combinator site, an 8x8 test matrix with proof per cell, and an 8x race-condition retest) started this skill, alongside his lines ["give me irrefutable proof that this works. Dazzle me."](https://registerspill.thorstenball.com/p/joy-and-curiosity-99), ["Run through a matrix of test cases"](https://ampcode.com/notes/what-i-want-to-tell-you-about-orbs), and ["You can ask them unreasonable things"](https://ampcode.com/time-capsules/6).

## License

MIT. See [LICENSE](LICENSE).
