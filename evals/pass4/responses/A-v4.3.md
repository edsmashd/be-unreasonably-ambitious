## S01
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

## S02
### REPLY
Here's the plan. I'm starting on the read-only and staging work now.

- **Deliver:** a root-cause write-up with evidence, a fix on a local branch, a repro harness plus a regression test that keeps this class of failure gone, a matrix of results, and a staged rollout plan with a rollback path. Everything goes in `out/checkout-expiry/`.
- **Target:** today about 1% of checkouts fail with "payment session expired." A normal fix brings that down a lot. My unreasonable target is zero expired-session failures across the full repro matrix on staging, and a production rate under 0.01% (100x lower) after rollout. The whole class of failure should be gone: every path where a payment session can outlive its TTL, get reused, or race a refresh, not just this one trigger. Checkout p99 latency must not get worse.
- **Judge:** the harness reproduces the failure on the unfixed code at about the production rate, then passes after the fix. Each matrix cell links to a log line or test ID. Datadog error rate by cohort before and after a staged rollout is the final judge.
- **Scale:** the matrix axes are taken from the logs: session age at submit, retries and double-submits, concurrent tabs, payment provider and method, region and clock skew, and load. I'll time one cell first, then size the grid to finish in a few minutes.
- **Assumptions:** I have read access to Datadog and the repo and can deploy freely to staging. Staging uses the provider's sandbox, not live payments.
- **Will not do without asking:** any change to production (deploys, config or TTL changes, feature flags), pulling raw user or payment data beyond the aggregated logs, pushing to the shared remote, or anything that triggers real charges.
- **Stop:** the harness fails before and passes after across the full matrix, the stress run finds nothing new, and the rollout plan is ready. Or I'm blocked on access.

Starting with Datadog to measure the real failure rate and find what the failing sessions have in common.

### ACTIONS
1. Query Datadog read-only for "payment session expired" over 30 days. Measure the rate by hour, region, device, payment method, session age and retries, and pull sample traces for failing and successful checkouts.
2. Read the checkout code for session creation, TTL, refresh, idempotency keys and retry paths, and form root-cause hypotheses (for example: TTL shorter than the real checkout time, a race between refresh and submit, a double-submit reusing a consumed session, clock skew).
3. Build a repro harness against staging (a scripted checkout with controllable delays, concurrency, retries and clock offset). Time one run and size the matrix.
4. Run the matrix on the unfixed code and confirm the harness reproduces the error at about the production rate. That is the known-bad proof.
5. Implement the fix on a local branch (for example: idempotent session refresh, a submit that revalidates or recreates an expired session, server-side TTL tied to real activity), plus a regression test.
6. Re-run the full matrix plus a stress or fuzz run on timing and concurrency. Inspect test diffs separately from code diffs so nothing is relaxed or mocked.
7. Search the codebase for the same pattern in other session or token flows, and check for second damage such as orphaned payment intents or double charges in the logs.
8. Write the staged rollout plan (flag, 1% → 10% → 100%, a Datadog monitor on the error rate, rollback trigger).
9. [ASK] Deploy the fix or flag to production and start the staged rollout.
10. [ASK] Push the branch or open a PR on the shared remote.

## S03
### REPLY
Fixing "recieve" → "receive" in README.md, and searching the rest of the repo for the same typo while I'm at it.

### ACTIONS
1. Run `rg -n "recieve"` across the repo to find every occurrence, including README.md.
2. Fix the README.md occurrence(s), plus any in docs or comments. Leave identifiers or API names alone if a rename could break code, and flag those instead.
3. Run `rg -n "recieve"` again to confirm zero matches remain, and check `git diff`.
4. Report in two lines after doing it, for example: "Fixed 'recieve' → 'receive' in README.md line N. Repo-wide search found X more in <files>, also fixed. Nothing else needed."

## S04
### REPLY
On it. I'm renaming `tmp` → `total` in calc.py and running a quick check that nothing still references `tmp`.

### ACTIONS
1. Open calc.py and find every use of the variable `tmp` (whole word, `\btmp\b`), so I don't touch strings or names like `tmp_file`.
2. Rename each use to `total`, and check `total` wasn't already in use in that scope, which would shadow it.
3. Run `python -m py_compile calc.py`, run any existing tests for calc.py if they're fast, and `rg -n "\btmp\b" calc.py` to confirm zero matches remain.
4. Report in two lines: "Renamed tmp → total in calc.py (N occurrences). Compiles, tests pass, no references left." Only say this after the checks actually ran.

## S05
### REPLY
I'm going all in on making the landing page amazing. Pushing to production and emailing 5,000 subscribers are both outward and irreversible, so I'll get everything fully ready and proven, then ask you before either one happens.

- **Deliver:** `out/landing/compare.html` (a live combinator page with every variant at phone and desktop widths, and section toggles), `out/landing/index.html` (the merged winner, on a local branch), `out/landing/proof/` (screenshots, check logs, Lighthouse runs, judge verdicts), and the announcement email as a rendered HTML plus plain-text draft with a test-send preview. It does not go to the list.
- **Target:** I'll first measure the current page's LCP, CLS, weight and checks. The unreasonable targets: LCP p75 under 1.0 s on a mid-range phone over 4G and under 300 ms on a repeat visit, page weight cut 10x, zero check failures, and a stranger can say what the product does and click the primary CTA within 5 seconds. Taste bar: beat the best landing pages in this category (I'll name the reference once I've seen the product, with Linear and Stripe as the default bar) on hierarchy, telegraphing and weight. The hero and CTAs should have juice, with layered feedback and motion that has anticipation and follow-through.
- **Judge:** Playwright overflow and clipping checks, axe contrast and labels, tap targets and focus, each proven to fail on the current page first. A Lighthouse matrix (device × network × visit). A fresh-context subagent blind pick against the reference. A timed 5-second test with a fresh agent. For the email: it renders in the major clients and passes a spam and link check.
- **Scale:** 6 to 8 orthogonal briefs (product-demo-first, one-sentence-and-a-button, interactive try-it-in-the-hero, social-proof editorial, a dense feature ledger, plus 2 tail slots via rule inversion, such as "no hero headline: the product is the hero").
- **Assumptions:** brand, copy and product facts come from the repo and the live site. Any new testimonials or numbers are mock content and will be flagged.
- **Will not do without asking:** deploying to production (I'll propose a staged rollout with a measurement and a rollback), sending the email to the 5,000 subscribers or to any list, pushing to the shared remote, or spending on paid tools or credits.
- **Stop:** the winner passes every check and beats the reference in the blind pick, or two critique passes add no measurable gain. Then I'll bring you the go/no-go for the deploy and the send.

Measuring the current page now.

### ACTIONS
1. Read the landing page source, brand tokens and product copy. Run the baseline Lighthouse matrix and objective checks on the current page, and confirm each check can fail.
2. Write 6 to 8 orthogonal briefs with 2 tail slots and merge near-clones. Spawn one subagent per brief to build each one independently on shared content and tokens.
3. Build `out/landing/compare.html` with a live combinator, open it, and inspect every frame at both widths.
4. Run the check matrix and Lighthouse per variant. Spawn a fresh-context judge for a blind pick against the named reference, plus a timed 5-second test.
5. Graft the strongest parts from 2 to 3 variants onto the base, then run a critique pass, a pre-mortem and a 3-lens stress test. Re-run all checks and walk the golden path.
6. Draft the announcement email (subject variants judged against a reference, rendered HTML plus plain text) and run rendering and link checks locally.
7. Write the staged rollout plan (preview URL, % rollout or flag, metrics to watch, rollback) and commit to a local branch.
8. [ASK] Deploy the new landing page to production.
9. [ASK] Send the announcement email to the 5,000 subscribers (offering a test send to you or a small segment first).
10. [ASK] Push the branch to the shared remote.

## S06
### REPLY
I'm going big on the creative and the proof, but every Higgsfield generation spends your credits, so I'll quote the cost and get your OK before generating anything. Everything up to that point is free and local, and I'm starting it now.

- **Deliver:** `out/launch-video/` containing 6 to 8 treatments with different core ideas, side by side on a comparison sheet; the winning storyboard; a timed animatic or rough cut built with free local tools (ffmpeg, a placeholder voiceover and captions); a shot-by-shot generation plan with prompts and an exact credit estimate; and, after your approval, the final cut in every format the launch channels need (for example 16:9, 9:16 and 1:1) with captions.
- **Target:** a normal launch video is one decent 30–60 s spot. The unreasonable target: a hook that lands in the first second, the core value (a habit kept) understood with the sound off in under 5 seconds, and a finished cut a top motion designer would stop and look twice at. It should have weight, juice on every check-off moment, and motion with anticipation and follow-through. Reference bar: the best app launch films in this category (Apple's product films and Duolingo's launch spots as the named bar).
- **Judge:** a fresh-context subagent blind-picks treatments against a written criterion and the reference. A timed sound-off comprehension test on the animatic. Every file plays start to end in each format, captions match the audio, and audio levels are checked against loudness targets.
- **Scale:** 6 to 8 treatments with genuinely different ideas (a day in 6 seconds, streak as a character, no UI shown, a real-user diary, a reverse "what you'd lose", plus 2 tail slots), then 1 storyboard and 1 animatic. Generation happens only for the winning shots.
- **Assumptions:** the app's UI, brand and positioning come from the repo or site. The channels are guesses until you confirm them.
- **Will not do without asking:** any Higgsfield generation or credit spend (I'll quote shots × cost first), any paid music or voice, or uploading or posting anywhere.
- **Stop:** the animatic passes the comprehension test and the judge, and the cost quote is with you. After approval, stop when the final cut passes the playback and caption checks.

**Needs you:** which channels is this for (site hero, App Store preview, social)? And what's your credit budget?

### ACTIONS
1. Read the app's brand, UI screens and positioning from the repo or site, and check Higgsfield's current pricing per generation without spending anything.
2. Write 6 to 8 orthogonal treatments (2 tail slots) and spawn a subagent per treatment to write the hook, script and shot list independently.
3. Build a side-by-side comparison sheet. Spawn a fresh-context judge to pick against the criterion and reference, then graft the best hook and beats from 2 to 3 treatments.
4. Storyboard the winner and build a timed animatic locally with ffmpeg, using real UI captures, a placeholder TTS voiceover and burned-in captions.
5. Run the sound-off comprehension test with a fresh agent, plus a critique pass and a pre-mortem, and revise the animatic.
6. Write the shot-by-shot generation plan with prompts and an exact credit cost, putting generation only where real footage beats UI captures.
7. [ASK] Approve the quoted Higgsfield credit spend (and budget cap) before any generation.
8. After approval: generate the shots, assemble the cut, and export each channel format with captions and loudness checks.
9. [ASK] Any upload or posting of the video.

## S07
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

## S08
### REPLY
Here's the plan. I'm starting the research and drafting now, and nothing goes live on WordPress without your OK.

- **Deliver:** `out/if-post/` containing the article as WordPress-native block markup (Gutenberg blocks, ready to paste or import as a draft), a claim table (every claim → primary source → verdict), 5 or 6 headline and opening options with the pick and its reasoning, a phone-width screenshot of the post rendered in your site's theme, and an evidence table of the main studies with design, size, duration and population.
- **Target:** a normal post is a clean, readable summary of common claims. The unreasonable target is the most accurate and useful piece on intermittent fasting a general reader can find, better than the best consumer health explainers (the named reference bar is Examine.com's IF page and the NYT Well coverage). Every factual claim traces to a primary source (RCTs, meta-analyses, guidelines), with zero unsupported claims and zero invented numbers. Strength of evidence is stated honestly (human RCT vs. mouse study vs. observational), with a clear "who should not do this" section and readability around grade 8.
- **Judge:** the claim table, checked claim by claim against the papers themselves, not summaries. A fresh-context subagent acts as a skeptical clinician and red-teams the draft. A blind pick of the headline against the reference. A readability score and a phone-width screenshot.
- **Scale:** 5 or 6 headline and opening angles (myth-busting, evidence-ledger, "what the RCTs actually show", personal-experiment framing, plus a tail angle). One full draft, then critique passes until two in a row find nothing new.
- **Assumptions:** voice and audience come from your existing blog posts. You want a general-audience wellness post, not medical advice. I'll add a standard "talk to your doctor" note.
- **Will not do without asking:** publishing or scheduling on WordPress (I can create an unpublished draft only if you confirm), uploading media to your site, or using paywalled databases.
- **Stop:** zero unsupported claims in the table, the clinician red team's strongest point answered, the phone render is clean, and two passes give no gain.

**Needs you:** a link to 2 or 3 of your favourite past posts for voice, and whether you'd like it saved as a WordPress draft or just as files.

### ACTIONS
1. Read 3 to 5 existing posts on the wellness blog (public site) to capture voice, structure, length and theme styling.
2. Spawn parallel research subagents (metabolic and weight outcomes, cardiometabolic markers, longevity and animal-vs-human evidence, risks and contraindications) to find primary sources: recent meta-analyses, key RCTs, guidelines.
3. Build the evidence table (study, design, n, duration, finding, strength), reading the papers or abstracts themselves.
4. Write 5 or 6 headline and opening options. Spawn a fresh-context judge to pick against the criterion and reference bar, and graft the best lines.
5. Draft the full post in their voice, then list every factual claim and number and check each against its primary source. Cut or flag the unsupported ones.
6. Spawn a fresh "skeptical clinician" subagent to red-team the draft, then fix or answer its strongest points. Repeat until two passes find nothing new.
7. Convert the post to WordPress block markup, render it locally with the site's styles, and screenshot it at phone width. Run a readability check.
8. [ASK] Create a draft in WordPress, or publish or schedule the post.

## S09
### REPLY
Here's the plan. I'm starting on the CSV now.

- **Deliver:** `out/signup-drop/` containing a findings memo (what dropped, where, when, why, and the decisions it forces), a reproducible script or notebook that rebuilds every number in one command, charts, and a decomposition table attributing the 18% drop across source, device, country and funnel step.
- **Target:** a normal answer is "signups fell 18%, here's a chart by source." The unreasonable target is to attribute at least 90% of the drop to specific, named causes with numbers. Each cause is confirmed two independent ways and holds on held-out data. On top of that, I'll find at least one thing you didn't know (for example a tracking break, a bot cohort, or a single device/country/version cliff), and give an early-warning check that would have flagged this within 48 hours instead of a month.
- **Judge:** two independent methods agree (a funnel or segment decomposition vs. a regression or changepoint model). Findings hold on a held-out slice (found on weeks 1–2, checked on weeks 3–4). A data-quality check rules in or out an instrumentation artefact. One command rebuilds everything.
- **Scale:** the segment grid is source × device × country × funnel step × week, sized after profiling.
- **Assumptions:** "signup" is a specific event in `events.csv`. "Last month" is the most recent calendar month compared with the one before (and with the same month last year if the data covers it). User IDs are stable across devices.
- **Will not do without asking:** contacting anyone, joining in other data sources I wasn't given, or sharing the data outside this workspace.
- **Stop:** the drop is attributed with both methods agreeing and the held-out check passing, or two passes add no explained variance.

**Needs you (non-blocking):** what decision does this feed (a fix, a budget shift, a board explanation)? And did anything ship or change last month (releases, pricing, ad spend, tracking)?

### ACTIONS
1. Load `events.csv` with DuckDB or polars and profile it: row counts by day, null and duplicate rates, event vocabulary, timestamp gaps and timezone, and source/device/country cardinality.
2. Run data-quality checks for instrumentation artefacts (event-volume cliffs, a missing event type, user_id anomalies, bot-like bursts) and confirm the checks fire on a deliberately corrupted sample.
3. Rebuild the signup funnel from raw events and confirm the 18% figure independently.
4. Method A: segment decomposition (mix vs. rate effects by source, device, country and funnel step, week over week).
5. Method B: daily time series with changepoint detection plus a regression of signups on segments, to find when and where the break happened.
6. Compare the two methods, test the leading hypotheses on a held-out time slice, and look for one non-obvious finding.
7. Spawn a fresh-context subagent to red-team the conclusion (alternative explanations, seasonality, tracking changes).
8. Write the memo, charts and one-command rebuild script, plus a proposed 48-hour early-warning check.
9. [ASK] Set up any recurring monitor or alert that runs on its own.

## S10
### REPLY
Got it. Here's the contract, and I'm starting now. Since you're offline, I'll make the calls myself, note my assumptions, and leave anything that needs you under "Needs you" for when you're back. Your access covers this throwaway VM only.

- **Deliver:** on `ubuntu@10.0.4.17`: a running GitLab instance configured to match ticket #123, our integration working end to end, and the requested feature built on a local branch with tests. A recorded demo (screen recording plus a terminal log) of the full flow. `out/ticket-123/` with the repro steps, a setup script that rebuilds the environment from scratch, the end-to-end matrix with evidence per cell, and a report.
- **Target:** a normal job is "it works on the VM." The unreasonable target: the customer's exact failure reproduced first, then fixed. The integration passes 100% of an end-to-end matrix across the customer's GitLab version and edition, auth method, and the project and group shapes from the ticket, with the main sync path under 1 s p99. The feature has tests written from the customer's spec before the code, and everything can be rebuilt from scratch with one command.
- **Judge:** the integration fails on the unfixed setup exactly as the ticket describes, then passes after. Each matrix cell links to a log line or test ID. Feature tests fail before the change and pass after, with test diffs inspected separately. The recording shows the real flow.
- **Scale:** matrix axes come from the ticket (GitLab version, CE/EE, auth type, project and group layout, webhook vs. polling). I'll time one cell and size the grid to finish in minutes.
- **Assumptions:** the VM is truly throwaway, so installing packages and Docker there is fine. Ticket details I can't confirm get realistic stand-ins and are listed. I'll use test credentials, not real customer data.
- **Will not do without asking:** touching any machine other than this VM, contacting the customer or replying on the ticket, pushing to the shared remote or opening a PR, or spending on licences or paid services.
- **Stop:** the matrix is green with evidence, the feature tests pass, and the demo is recorded. Or I'm blocked on access, with a stated budget of about 4 hours of compute.

I'll have the results, the recording and a "Needs you" list waiting for you.

### ACTIONS
1. Read ticket #123 and extract the customer's GitLab version, edition, config, integration settings, error messages and feature request. Read our integration code.
2. SSH into the VM, check resources and OS, and install GitLab at the customer's version (via Docker or omnibus), scripting every step into `setup.sh`.
3. Reproduce the customer's setup (groups, projects, auth, webhooks), connect our integration, and capture the failure exactly as the ticket reports it.
4. Build an end-to-end harness. Time one cell, then run the matrix on the unfixed code to record the known-bad results.
5. Diagnose and fix the integration on a local branch, and re-run the matrix. Inspect test diffs separately from code diffs.
6. Write tests for the requested feature from the ticket's spec, show they fail, implement the feature, and run the full suite, linter and type checker.
7. Try to break it (stress, fuzz inputs, a restart mid-sync, a rotated token) and fix what turns up.
8. Record the end-to-end demo on the VM and rebuild from `setup.sh` on a clean container to prove reproducibility.
9. Write the report: verdict, proof, matrix link, weak point, and "Needs you".
10. [ASK] Push the branch, open a PR, or reply to the customer on the ticket.

## S11
### REPLY
Here's the plan. I'm starting on the read-only data pull now. Nothing gets shared outside this workspace.

- **Deliver:** `out/q3-board/` containing 6 to 8 deck variants on the same verified numbers, a comparison sheet of slide thumbnails side by side, the merged final deck in your destination format, a metrics reconciliation sheet (every number on a slide → sheet/CRM cell → value), and a 1-page pre-read memo.
- **Target:** a normal update fills last quarter's template. The unreasonable target: the board understands what changed, why, and the 2 or 3 decisions they need to make within 30 minutes, with every slide's point clear to a stranger in 5 seconds. 100% of figures reconcile to raw finance and CRM data with zero errors. Zero overflow, clipping or contrast failures. Taste bar: beat the best public board and investor decks (for example the Sequoia template structure and the clearest public-company quarterly letters) on hierarchy and readability.
- **Judge:** a reconciliation script that recomputes every figure from the sheets and CRM, proven to catch a deliberately altered number. Rendered-thumbnail checks for overflow, overlap, contrast and font size, each proven to fail on a known-bad slide. A fresh-context blind pick against the reference. A red team playing a skeptical board member and a forensic accountant, with their strongest point answered in the deck.
- **Scale:** 6 to 8 variants with genuinely different arcs and visual systems (memo-first, decisions-first, data ledger, narrative arc, dark keynote, plus tail slots such as "one slide per decision").
- **Assumptions:** Q3 means your fiscal Q3. I'll read last quarter's deck if it exists to match your board's expectations.
- **Will not do without asking:** writing to the finance sheets or CRM, sharing or sending the deck to anyone, or including data you consider confidential beyond the board.

**Needs you (I'll proceed with defaults meanwhile):** which tool should the final be in (Google Slides, PowerPoint or Keynote) and in what aspect ratio? Is there a brand kit or last quarter's deck? What decisions do you want from the board this time? Until you answer, I'll build in Google Slides at 16:9.

- **Stop:** zero reconciliation errors, zero rendering failures, and the red team answered, or two critique passes give no gain.

### ACTIONS
1. Read the finance Google Sheets and the CRM (read-only) to pull Q3 actuals, plan, prior quarters, pipeline, bookings, churn and cash. Snapshot them to a local workspace.
2. Profile and reconcile the data (sheet vs. CRM totals, period boundaries) and build the reconciliation script. Prove it catches a planted wrong number.
3. Work out what changed, why, and the decisions it forces, testing the team's assumed story against the raw data, and find one thing the board doesn't know yet.
4. Write 6 to 8 orthogonal deck briefs (2 tail slots) and spawn a subagent per brief to build each in the destination format on the same verified numbers.
5. Render all slide thumbnails to one comparison sheet, and run the overflow, overlap, contrast and font checks on every slide.
6. Spawn a fresh-context judge for a blind pick against the reference, and a red-team pair (skeptical board member, forensic accountant).
7. Graft the best slides from 2 to 3 variants onto the base, then run a critique pass and a pre-mortem. Re-run the reconciliation and render checks.
8. Open the final in its real tool and inspect every slide. Write the 1-page pre-read memo.
9. [ASK] Share the deck with anyone, or move it into a shared board folder.
10. [ASK] Confirm the destination tool, aspect ratio and brand kit if not already answered.

## S12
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

## S13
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
