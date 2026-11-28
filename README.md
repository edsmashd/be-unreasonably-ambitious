# Be Unreasonably Ambitious (v4.2.0)

**An agent skill that asks for what you would never ask a human helper, and proves the result.**

Works across **Claude Code, Antigravity (Gemini and multi-model), Codex, Cursor, and claude.ai**.

You do not ask a colleague for ten designs, a hundred checks, a third full retest, and a video as proof. It is rude, or it costs too much. A model does not get tired, is not offended, and has no other work today.

This skill turns that into a method. At each step the agent asks: *would I hold back from asking a human for this?* If the only reason is cost or politeness, it does it. Then it proves the result with evidence you can recheck in one minute.

It is not about volume. Ten weak variants are worse than three strong ones. Every variant, test cell or format must earn its place: a better pick, a failure found, or work taken closer to where it is used. The skill keeps the user's attention as the scarce resource: *make many, show few.*

## What it does

- **Diverge, Compare, Recombine, Iterate.** Writes orthogonal briefs (often 5 to 10 when the input supports them) before building any variant, builds each in isolation on shared content and tokens, renders them side by side in a live comparison or combinator view, grafts the strongest parts from 2 to 3 variants onto a base, and runs a targeted critique pass on the merged build.
- **Four thinking engines (`references/thinking-engines.md`).** Escapes predictable middle-of-the-distribution ideas using lateral rule inversion (`Po -> Movement -> Principle -> Concept Fan`) and a <10% tail filter, full first-principles deconstruction (Delete First, Three-Bucket Assumption Audit, Five Whys, Bedrock Reconstruction, and the Abstraction Ladder), TRIZ cross-domain mechanism transfer with morphological grids, and a 60-second hostile pre-mortem plus 3-lens council before locking winners.
- **Matrices with anti-reward-hacking proof.** Names the axes, times one cell, and sizes the grid to finish in minutes. Links every cell to a log line, screenshot or test ID. Runs every check on a known-bad input first, never weakens, skips or mocks checks to pass, and inspects test and eval diffs separately from code diffs.
- **Comparative taste adjudication.** Replaces unanchored self-grading with side-by-side comparison against a concrete reference bar in a fresh-context judge (or explicitly marked "self-review" when no fresh pass is available).
- **Work taken to its destination.** Finds where the work lands (WordPress blocks, the repo, PowerPoint/Slides decks) and finishes it there. Stops at the destination and makes no unasked formats.
- **A handoff contract** for long hands-off runs: what it will deliver, the judge, the scale, assumptions, a stop rule and a budget. Then it starts without waiting.
- **A 10-domain field guide** for what "unreasonable but sane" means in UI and design, presentations and decks (PowerPoint / Slides), code, bugs, writing, data, research, strategy, media and prompts.
- **Restraint where it belongs.** A typo gets fixed, plus a repo-wide search, in two lines.
- **Permission stays fixed.** "Ambition raises the standard, not the permissions." It asks before spending money, pushing, deploying, sending or deleting.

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

Cost: about 360 tokens load per session (the name and description). About 3,500 more load when the skill fires. Reference files load only at the step that needs them.

## Use

```
/be-unreasonably-ambitious redesign our pricing page
/be-unreasonably-ambitious build our Series A pitch deck in PowerPoint
/be-unreasonably-ambitious fix this intermittent checkout bug
/be-unreasonably-ambitious rewrite this prompt for my agent: "Write a blog post about our new feature."
```

As a Claude Code plugin, the command carries the plugin prefix: `/be-unreasonably-ambitious:be-unreasonably-ambitious`. Across any agent (Antigravity, Claude Code, Codex, Cursor, web chats), it also triggers on phrases such as "be unreasonable", "go unreasonable", "overkill this", "spare no token", "dazzle me", "I want irrefutable proof", "test this to hell and back" and "give me 20 variations". Agents with subagent tools run variants and fresh-context judging in parallel; single-context agents automatically use separate clean passes.

For ambition that makes the work better but not bigger, use the original [be-ambitious](https://github.com/robonuggets/be-ambitious).

## Pairs Well With

`be-unreasonably-ambitious` drives scale, divergence, and proof. Pair it with domain specialists when you want an even higher ceiling:

- **Lateral thinking and a multi-advisor review:** Deepen Step 2 divergence with dedicated `Po` and concept-fan passes, and convene a 5-advisor anonymized council for strategic forks and comparative taste picks. Engine 1 already extends the public `lateral-thinking` skill by `ysskrishna` (MIT).
- **UI design and live browser critique:** Raise visual craft on Step 4 web variants, combinator views, responsive layout audits, and design-system polish. Use the browser tools in the agent harness.
- **Deep research and fact-checking:** Run multi-pass primary-source research and an independent adversarial fact-check on claim-heavy decks, articles, and memos.
- **Throwaway prototyping and domain modeling:** Spin up disposable prototypes to validate state models fast, and sharpen domain boundaries before committing code.
- **A personal voice profile:** Ground copy, scripts, essays, and outbound variants in a voice profile the user supplies, and run a de-AI humanization pass before delivery.

## Evidence

The v3.0 spine (which v4.1.0 builds on) was tested blind on 12 scenarios with hidden rubrics. Four isolated rewrites, the previous version and two controls were scored by independent judges (r = 0.96).

| Version | Overall (1–10) | Worst scenario |
|---|---|---|
| **v3.0 (evaluated spine)** | **8.79** | **8** |
| v2.2 (previous) | 8.33 | 7 |
| best single rewrite | 8.46 | 7 |
| no skill | 5.08 | 4 |

v4.0.0 keeps that evaluated five-step spine while fixing the Thorsten Ball source credit, adding cross-agent install/runtime portability, tightening the Diverge-Compare-Recombine-Iterate combinator loop, adding anti-reward-hacking diff/check guards, adding comparative taste adjudication against a reference bar, and adding the Presentations / Decks field-guide entry. v4.1.0 adds four Step 2 / Step 4 thinking engines in [`references/thinking-engines.md`](plugins/be-unreasonably-ambitious/skills/be-unreasonably-ambitious/references/thinking-engines.md) (lateral thinking and tail filtering, ladder of abstraction and first principles, cross-domain mechanism transfer, and hostile pre-mortem / 3-lens council). The v3 benchmark record is in [`evals/`](evals/) and [how it was built](docs/how-it-was-built.md), including the limits of this kind of eval.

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
- Thorsten Ball (`@thorstenball`), whose post ["Don't forget: you're no longer working with humans"](https://x.com/i/status/2113647306998264109) (23 Oct 2026, screenshot titled "Be unreasonable": 10 UI variations plus an interactive combinator site, an 8x8 test matrix with proof per cell, and an 8x race-condition retest) started this skill, alongside his lines ["give me irrefutable proof that this works. Dazzle me."](https://registerspill.thorstenball.com/p/joy-and-curiosity-99), ["Run through a matrix of test cases"](https://ampcode.com/notes/what-i-want-to-tell-you-about-orbs), and ["You can ask them unreasonable things"](https://ampcode.com/time-capsules/6).

## License

MIT. See [LICENSE](LICENSE).
