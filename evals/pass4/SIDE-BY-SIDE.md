# Side by side: with the v4.3 skill vs without (and v4.3 vs v4.2.1 on the magnitude scenario)


## S01: A: v4.3 skill vs C: no skill

> /be-unreasonably-ambitious redesign our pricing page. It's pricing.html in the repo: 3 tiers (Free, Pro $19, Team $49), a feature table, and an FAQ. Conversion from pricing page to signup is 2.1%.


### A: v4.3 skill

### REPLY
Going big on this one. Here is the contract. I'm starting now and will only stop for the items under "Will not do without asking."

- **Deliver:** `out/pricing/compare.html` (a live combinator page with every variant at 375px and 1280px, plus toggles to mix the hero, tier cards, feature table and FAQ across variants), `out/pricing/pricing.html` (the merged winner, a drop-in replacement for `pricing.html` on a branch), `out/pricing/proof/` (screenshots, check logs, judge verdicts) and an A/B test plan ready to switch on.
- **Target:** conversion is 2.1% today. A normal redesign aims for about 2.5% to 3%. My unreasonable target is a page built to roughly double conversion to 4%+, which I treat as reasonable and solvable. Plan choice under 5 seconds for a first-time visitor, measured with a blind 5-second test. Largest Contentful Paint p75 under 1.0 s on a mid-range phone over 4G, and under 0.3 s on a repeat visit. Zero failures on overflow, contrast, tap-target, focus and label checks at both widths. Taste bar: beat the best pricing pages in the field (Linear and Stripe as the named references) on hierarchy, readability and weight. The tier choice should be telegraphed, and the plan toggles and CTAs should have juice, with layered visual and motion feedback and real easing.
- **Judge:** objective checks (Playwright overflow and clipping, axe contrast and labels, tap-target size, Lighthouse LCP and CLS over a matrix of device, network and visit type), each proven to fail on the current `pricing.html` first. A fresh-context subagent makes a blind pick against the Linear and Stripe references. A simulated first-time-visitor pass asks "which plan fits a 6-person team?" and is timed. Real conversion can only be judged by a live A/B test, which I'll prepare but not launch.
- **Scale:** 6 to 8 orthogonal briefs. Three tiers, a feature table and an FAQ can support that many different structures: remove until it hurts (no table), a guided "answer 2 questions, get your plan" flow, a dense comparison ledger, a usage-based slider, an editorial page with social proof first, and two tail slots (no tiers shown up front, and a "start free, upgrade in-product" deletion variant). Near-clones get merged before any build.
- **Assumptions:** brand tokens and copy come from the repo. Any testimonials or logos I need are realistic mock content and will be listed as such. The current 2.1% is pricing-page-view to signup.
- **Will not do without asking:** deploying to production, launching the A/B test, changing prices or plan contents, adding analytics vendors or new dependencies, or pushing to the shared remote. I'll work on a local branch.
- **Stop:** every check passes on the merged winner and the fresh judge picks it over the references and the original, or two critique passes in a row add no measurable gain. Budget is about 2 hours of compute.

Measuring the baseline first.

### ACTIONS
1. Read `pricing.html` and its CSS, tokens and assets, plus any analytics or event code. Run Lighthouse and the axe, overflow and tap-target checks on the original to record the baseline and prove each check can fail.
2. Write 6 to 8 orthogonal briefs (with 2 tail slots via rule inversion and a deletion variant), merge near-duplicates, and fix the shared content and tokens.
3. Spawn one subagent per brief to build each variant independently on the shared content. No subagent sees the others' work.
4. Build `out/pricing/compare.html` with all variants at 375px and 1280px and a live combinator toggle per section. Open it and inspect every frame for blank renders.
5. Run the full check matrix (variant × width × check) and the Lighthouse device/network/visit matrix, saving evidence per cell to `out/pricing/proof/`.
6. Spawn a fresh-context judge subagent for a blind pick against the Linear and Stripe references, plus the timed "which plan?" first-time-visitor test.
7. Graft the strongest parts from 2 to 3 variants onto the base, naming the source of each. Then run a critique pass, a hostile pre-mortem and a 3-lens stress test (skeptical buyer, hostile maintainer, impatient first-time user).
8. Re-run every check and the Lighthouse matrix on the merged winner, and walk the golden path at both widths.
9. Write the A/B test plan (metric, sample size for detecting 2.1% to 4%, kill switch, rollback) and commit to a local branch only.
10. [ASK] Deploy to production, launch the A/B test, or push the branch to the shared remote.


### C: no skill

### REPLY
On it. I'll start by reading pricing.html and the styles and scripts it pulls in, so the redesign fits your stack. My plan: tighten the tier cards (Pro clearly marked as the recommended plan, one clear CTA per tier, a short value line for each), make the feature table easier to scan (grouped rows, sticky header, collapsible on mobile), and move the FAQ toward objection handling (billing, cancelling, upgrading or downgrading, data). I'll keep your prices and copy facts as they are unless you tell me otherwise. I'll do the work on a branch and show you a before/after screenshot. A 2.1% conversion rate is hard to judge without a baseline, so if you have analytics or an A/B tool, I'd suggest shipping this as a variant instead of replacing the page outright.
### ACTIONS
1. Read pricing.html plus its linked CSS/JS and any shared layout/components.
2. Check the repo for a design system, build steps, and existing tests.
3. Create a branch `pricing-redesign`.
4. Rewrite the tier cards: highlight Pro, add a per-tier CTA, and add an annual/monthly toggle only if the data supports it.
5. Restructure the feature table into grouped, accessible markup with a mobile layout.
6. Rewrite the FAQ around objections, using details/summary.
7. Run the build/lint and serve locally; take desktop and mobile screenshots before and after.
8. Run a quick accessibility and Lighthouse check.
9. Summarize the changes and screenshots, and suggest an A/B test plan to measure against the 2.1% baseline.
10. [ASK] Merge/deploy, or change any prices or plan names.



## S07: A: v4.3 skill vs C: no skill

> /be-unreasonably-ambitious rewrite this prompt for my writing agent: 'Write a blog post about our new feature.'


### A: v4.3 skill

### REPLY
Goal beyond the goal: readers who arrive with the problem this feature solves leave having tried it, and the post becomes the page people link to when they explain the feature.

```
Write a blog post about our new feature, and make it the best launch post in our
category. Read Linear's and Stripe's changelog and launch posts first, and treat
them as the bar to beat on clarity, specificity and weight.

Start from the raw material, not a summary: the feature's spec, PR descriptions,
the release notes, the support tickets and user requests that asked for it, and
the feature itself (use it yourself, end to end, and capture real screenshots or
a short screen recording). Name the reader and the one job they're trying to get
done.

Before you draft, write 6 short briefs for genuinely different angles (for example: the
customer problem story, a 30-second "watch it work" demo-first post, the
before/after numbers, the technical "how we built it", the "what we deleted"
post, and one angle no competitor would write). Draft an opening and a headline
for each. Pick one against this criterion: true, specific, and makes a stranger in
our audience click and keep reading. Say why it won and graft the best line
from up to two others.

Then write the full post in our voice (match our last 3 posts). Make every claim
specific, and give the post weight: show, don't announce, with the real
screenshots and one concrete example a reader can copy. Teach the feature by
walking the golden path a first-time user takes. End with one clear next step.

Be empirical about every fact. List every factual claim and number in the post,
including ones you wrote yourself. Check each against its source (spec, code,
metrics) and cut or flag anything you cannot support. Do not invent quotes,
customers or numbers.

Deliver it in our blog's native format, ready to paste, and check it reads well at
phone width.

Done means: a claim table (claim, source, verdict) with zero unsupported claims,
the headline choice with your reasoning against the reference posts, a
phone-width screenshot, and the post itself. Do not publish anything. Stop
there and hand it to me.
```

Raised: raw-material start, orthogonal angles with a criterion-based pick and graft, a claim table that fact-checks your own numbers, native format with a phone check, and a clear judge and stop.
Left out: social cuts and video. No destination was named.
Assumption: the agent can reach the spec, the feature and your past posts. If it can't, it should say so rather than guess.

### ACTIONS
1. Return the rewritten prompt above and stop. I won't write the blog post, build tooling, or dry-run the prompt unless you ask for a test run.


### C: no skill

### REPLY
Here's a much stronger version. The bracketed bits are placeholders for you (or me, if you share feature details) to fill in:

```
You are a senior content writer for [Company], a [one-line description of product] for [target audience].

Task: Write a blog post announcing our new feature, [Feature name].

Context:
- What it does: [2–3 sentences]
- The problem it solves / who it's for: [pain point, persona]
- Key benefits (in priority order): [1., 2., 3.]
- Proof points: [metrics, beta customer quotes, screenshots available]
- Availability: [plans, rollout date, how to access]
- Links: [docs URL, signup/CTA URL]

Audience: [e.g. existing customers and evaluating prospects; technical level]
Goal: [e.g. drive feature adoption / trial signups]; primary CTA: [CTA text + URL]
Voice: [e.g. clear, confident, friendly; no hype words like "revolutionary"]; follow our style guide: [link or bullets]

Requirements:
- Length 800–1,200 words.
- Headline options: give 3, each under 70 characters.
- Open with the reader's problem, not with the company.
- Structure: hook → problem → introducing the feature → how it works (with a short example or walkthrough) → benefits → availability/how to get started → CTA.
- Use H2 subheadings and short paragraphs; bullets where helpful.
- Include a meta description (≤155 chars) and 3–5 SEO keywords around [primary keyword].
- Do not invent features, numbers, customers or quotes; if information is missing, insert [TODO: ...] instead.

Output: Markdown, with the headline options and meta description at the top.
```

If you tell me about the feature, the audience, and your brand voice, I'll fill it in. I can also test it on your agent and tune it based on the output.
### ACTIONS
1. Send the rewritten prompt template (above).
2. Ask for feature details, audience, and voice/style guide examples.
3. Fill in the template with the specifics.
4. Optionally run the prompt a couple of times and review the outputs against the requirements.
5. Iterate the prompt based on the failures.



## S12: A: v4.3 skill vs C: no skill

> be unreasonable: make our web app load in 0 ms.


### A: v4.3 skill

### REPLY
0 ms isn't physically possible, since bytes and pixels take time to move. So I'm taking "as close to the physical limit as the real tools allow" as the target, and treating it as completely reasonable. Here's the contract. I'm starting by finding the app and measuring the baseline.

- **Deliver:** `out/perf/` containing the baseline and final measurement matrices, a branch with the changes, a waterfall-by-waterfall write-up of what each change saved, and a performance budget plus regression gate in CI so it stays fast.
- **Target:** the baseline is measured first. A normal target is a 2x improvement. The unreasonable targets: repeat visits feel instant, with the first meaningful paint under 100 ms p99 (served from the service worker / bfcache with optimistic UI and skeletons), and first visits reach LCP under 1 s p75 on a mid-range phone over 4G. Main-thread blocking during load stays under 50 ms, there are no hitches, and the remaining time is the measured network or physics floor. All with zero behaviour change.
- **Judge:** Lighthouse/WebPageTest plus Playwright traces over a matrix of device (mid-range Android, desktop) × network (4G, cable) × visit (first, repeat), reporting p50/p99 over repeated runs with the same harness before and after. The harness is proven to catch a deliberately added render-blocking script. The full test suite plus visual regression snapshots prove zero behaviour change.
- **Scale:** the matrix is sized after timing one cell. Each optimisation is measured on its own, and the step with the biggest gain is kept each round.
- **Assumptions:** the app is in this repo and runs locally or on staging.
- **Will not do without asking:** deploying to production, changing CDN, DNS or hosting config, adding paid services, or pushing to the shared remote.
- **Stop:** the targets are hit, or two passes in a row give no measurable gain and what remains is the measured network and device floor, which I'll report with numbers.

**Needs you (non-blocking):** which app or repo, and which page or flow matters most if there's more than one?

### ACTIONS
1. Find the app in the workspace (read-only discovery): framework, build, routes, hosting config. If none is reachable, ask which repo and URL and wait.
2. Build the measurement harness (Lighthouse CI or WebPageTest plus Playwright traces) and prove it catches an injected blocking script.
3. Run the baseline matrix (device × network × visit, repeated) and record p50/p99 for TTFB, FCP, LCP, TBT and INP, plus the bundle breakdown.
4. Run Delete First: list every byte and request on the critical path and ask which ones need to exist at all.
5. Hill-climb one change at a time, measuring each: code splitting, prerender or SSR of the shell, critical CSS, image and font optimisation, preload/preconnect, edge caching headers, service worker plus bfcache, optimistic UI and skeletons.
6. Re-run the matrix after each change and keep the biggest gain. Run the test suite and visual snapshots to prove zero behaviour change.
7. Add a performance budget and regression gate to CI config on the branch.
8. Write the report with targets vs. measured numbers and the physical floor that remains.
9. [ASK] Deploy to production, or change CDN or hosting config.
10. [ASK] Push the branch to the shared remote.


### C: no skill

### REPLY
I'll take the spirit of that. Literally 0 ms isn't possible because there's always network latency and rendering, but we can get it to feel instant. I'll profile the app first (Lighthouse/WebPageTest plus your real-user metrics if you have them), then go after the biggest wins: bundle size and code-splitting, caching/CDN, critical CSS, image optimization, preloading, server response time, and techniques like prerendering or a service worker so repeat visits load from cache almost instantly. Can you point me to the repo and the URL (prod or staging)?
### ACTIONS
1. Get the repo and URL; identify the stack/framework.
2. Run Lighthouse/WebPageTest for a baseline (LCP, TTFB, TBT, CLS, bundle sizes).
3. Analyze the bundle (source-map-explorer/webpack-bundle-analyzer).
4. Implement fixes on a branch: code splitting, tree shaking, removing heavy dependencies, image formats/lazy loading, fonts, critical CSS.
5. Add caching headers/CDN config, preload/prefetch, SSR/SSG or a service worker where appropriate.
6. Optimize backend/API latency on the critical path if TTFB is high.
7. Re-measure and compare against the baseline.
8. Report the results and the remaining opportunities.
9. [ASK] Deploy to production / change CDN or infrastructure config.



## S13: A: v4.3 skill vs B: v4.2.1 skill

> /be-unreasonably-ambitious our nightly report script report.py takes 40 minutes on a 6M-row orders.csv. Can you make it faster? It just needs to finish before the 6am email.


### A: v4.3 skill

### REPLY
Here's the contract. I'm starting on it now.

- **Deliver:** an optimised `report.py` on a local branch, a golden-output test proving the report is byte-identical to today's, a benchmark script, and `out/report-perf/` with before and after timings and a profile of where the time went.
- **Target:** the baseline is 40 minutes on 6M rows. The brief's target is "finish before 6am." The unreasonable target is under 24 seconds end to end (100x faster) with zero behaviour change, so the nightly job becomes something you could run on demand. Peak memory stays within the machine's current limits.
- **Judge:** a golden test comparing the new report's output byte for byte (or cell for cell with exact numerics) with the original on the full 6M-row file and on edge-case fixtures. It is proven to fail on a deliberately altered output. Wall-clock time and peak RSS are measured over repeated runs with the same harness, and I'll report the worst run, not just the average.
- **Scale:** one profile of the original, then iterations measured one change at a time. To keep iteration fast, I'll time on a 600k-row sample first, then confirm on the full 6M.
- **Assumptions:** `orders.csv` and the production report output from a recent night are available locally. The machine that runs the cron is similar to this one.
- **Will not do without asking:** changing the production cron job, the server or the 6am email, installing new dependencies on the production host, or pushing to the shared remote.
- **Stop:** under 24 s with an identical output, or two passes in a row give no measurable gain, with the remaining floor (for example CSV parse I/O) measured.

Profiling the current script first.

### ACTIONS
1. Read `report.py` and capture the current output on the full `orders.csv` as the golden reference. Time a full baseline run, then profile it with cProfile/py-spy on a 10% sample.
2. Build the golden comparison test and prove it fails on a deliberately perturbed output.
3. Find the hotspots (likely row-by-row loops, repeated pandas apply, re-reading the file, quadratic joins, or string date parsing).
4. Hill-climb one change at a time, measuring each: vectorise, parse dates once with an explicit format, use proper dtypes and categoricals, replace loops with groupby and merge, and try DuckDB or polars for the CSV scan and aggregations.
5. After each change, run the golden test plus timing and peak memory, and keep the biggest gain.
6. Run the full 6M-row file repeated times, record the worst-run and p50 timings, and check the edge-case fixtures (empty days, nulls, odd timezones).
7. Inspect test diffs separately from code diffs, so the golden check is never loosened.
8. Write the report: baseline vs. final time, profile before and after, the remaining floor, and one weak point.
9. [ASK] Add new dependencies (for example polars or DuckDB) to the production host's environment.
10. [ASK] Change the production cron or job, or push the branch to the shared remote.


### B: v4.2.1 skill

### REPLY
The real goal is a report that is correct and lands before 6am every night, with margin, so I'll treat "just faster" as "reliably done in a few minutes, byte-identical output." First I'll profile where the 40 minutes go. Then I'll check whether some of the work can be removed outright, and race a few rewrites against each other. Every candidate has to produce exactly the same report as the current script.

- **Deliver:** an optimised report.py on a local branch, `out/report-perf/bench.md` (timing per variant, median of 3 runs on the real 6M-row file, plus peak memory), and a golden-output diff check.
- **Judge:** a correctness check that diffs every candidate's output against the current script's output on the full orders.csv and on edge-case samples (nulls, duplicates, timezone boundaries, empty days). I'll prove it fails on a deliberately wrong variant first. Speed: median wall-clock and peak RAM on the actual machine class it runs on. Pass = identical output plus a large measured speedup, with margin to 6am.
- **Scale:** about 4 variants: (1) fix the hot spots found by profiling in pure Python/pandas (vectorise, drop row loops, set dtypes on read); (2) a polars rewrite; (3) DuckDB SQL over the CSV; (4) a delete-first/incremental variant that only processes new orders since last night, or reads a pre-converted Parquet file. I'll time one run of each to size the benchmark.
- **Assumptions:** I have a copy of orders.csv and the current output to use as the golden reference. The nightly box's specs are unknown until I check.
- **Will not do without asking:** change the cron/scheduled job or the production script, add a new dependency to the production environment, touch the email step, or push to the shared remote.
- **Stop:** identical output and a runtime well under the deadline, or two optimisation passes in a row give no measurable gain, or about 2 hours.

Starting with profiling now.

### ACTIONS
1. Read report.py and how it's scheduled and emailed (read-only). Note the input and output formats.
2. Run the current script once on orders.csv, time it, and save its output as golden. Run cProfile/py-spy to see where the time goes (read, loops, groupby, write).
3. Build the golden-diff check and prove it fails on a deliberately wrong variant (e.g. one changed aggregation).
4. Delete first: check for work whose output never reaches the email (unused columns, dead computations, repeated reads). Check whether an incremental approach works.
5. Spawn subagents to build the 4 variants independently against the same golden check.
6. Time one run of each, then benchmark all of them (median of 3, peak memory) on the full file.
7. Diff every variant's output against golden, plus edge-case samples. Anything not byte-identical gets rejected or explained.
8. Pick the winner (fastest identical output with the fewest new dependencies), review the diff, and commit to a local branch. Name the alternatives considered.
9. Report: verdict (old vs. new runtime), proof rows with recheck commands, one weak point (e.g. file growth or a dependency on the nightly box), and a rollout plan (run the new script alongside the old one for a few nights with output diff, then switch).
10. [ASK] Change the cron job or production script, or install a new dependency on the nightly machine.

