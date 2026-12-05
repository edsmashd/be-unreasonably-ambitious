## S01
### REPLY
Going big on this. I'll start with a quick read-only look at pricing.html and the repo's styles, then build in this order:

- **Deliver:** 6 to 8 pricing page variants built from separate briefs, all on the same real tiers, features and FAQ, at `/out/pricing/variants/`. A live combinator page at `/out/pricing/compare.html` that shows every variant side by side at 375px and 1280px, with toggles to swap hero, tier cards, table and FAQ between variants. One merged winner at `/out/pricing/pricing.html`, ready to drop in as a replacement for pricing.html. An A/B test plan with the event wiring for signup clicks.
- **Target:** baseline is 2.1% pricing-to-signup conversion. The aim is a winner built to beat Stripe's and Linear's pricing pages on every taste bar, and an A/B test sized to show whether it beats 2.1% by a real margin. The bar for the test is that the winner beats the current page with statistical significance. A local build cannot prove a conversion number, so I won't claim one.
- **Judge:** (1) objective checks on every variant and on the current page: overflow at 375px, contrast, tap-target size, visible focus, real labels, and the tier/price/feature data matching the source. Each check must fail on a known-bad case first. (2) A fresh-context subagent picks blind between the top 3 and the current page, against the criterion "a first-time visitor picks a plan in under 10 seconds and knows the price they'll pay". (3) The final say on conversion is a live A/B test, which you run.
- **Scale:** the variants differ in decision model, not colour. Planned briefs: remove until it hurts, one recommended plan, interactive "which plan fits you" chooser, compare-first dense table, editorial/social-proof led, a usage slider with a live price, and 2 tail briefs (a pricing page with no table, and a pricing page that is a 3-question quiz). Near-duplicates get merged before building. Three tiers will honestly support about that many.
- **Assumptions:** there are no brand rules in the repo beyond the current CSS, and the prices and features in pricing.html are current. I won't invent testimonials or customer logos. Any I can't source will be marked as placeholders and listed.
- **Will not do without asking:** deploy, change the live page, start an A/B test, push to a shared remote, add paid analytics or tools.
- **Stop:** every check passes on the merged winner and the fresh judge prefers it to the current page against the reference bar, or two critique passes in a row find nothing new.

Starting now. One question that doesn't block me: are there conversion events or a funnel (Free vs Pro vs Team signups) I can read, so the test plan can target the right tier?

### ACTIONS
1. Read pricing.html, its CSS/JS, and grep the repo for brand tokens, analytics events and signup links (read-only).
2. Write 8 orthogonal briefs, run the tail filter and rule inversion from thinking-engines, and merge near-duplicates.
3. Spawn one subagent per brief to build its variant in isolation on shared content and tokens.
4. Build compare.html (all variants at 375/1280, a combinator toggle for each section), then open every frame and screenshot it.
5. Write the overflow, contrast, tap-target, focus and data-match checks. Run them on the current page and a known-bad case first to prove they can fail, then on every variant.
6. Have a fresh subagent pick blind between the top 3 and the current page against Stripe/Linear pricing as the reference bar, listing flaws and parts to graft.
7. Merge: take the base from the winner and graft 2 to 3 parts from other variants, naming the source of each. Then run a critique pass, a hostile pre-mortem and the 3-lens stress test.
8. Re-run all checks on the merged page and walk the first-time path at phone width with a recording.
9. Write the A/B test plan: metric, sample size for 2.1% baseline, guardrails, rollback.
10. [ASK] Replacing pricing.html on main, deploying, or starting the A/B test.

## S02
### REPLY
Treating this as a whole class of failure, not one ticket. Read-only discovery comes first (repo session code, Datadog error samples), then:

- **Deliver:** a root-cause write-up with evidence, a reproduction harness that runs against staging, the fix on a local branch with regression and property tests, a timing/load matrix with evidence in every cell, a scan for the same pattern elsewhere and for side damage (orphaned sessions, double charges, stale carts), and a staged rollout plan with metrics and rollback.
- **Target:** the baseline is "about 1%". First I'll measure the real rate, its shape (time since session creation, retries, multi-tab, region, deploys) and its p99 timing from Datadog. The target is 0 failures across the full harness matrix in staging, and a production rate at least 10x below the measured baseline after rollout. You're the judge of that last part.
- **Judge:** the harness reproduces "payment session expired" on the unfixed code and fails on it. The same harness passes after the fix. Each matrix cell links to a log line or test ID. Test diffs get reviewed separately from fix diffs, with no relaxed or mocked assertions.
- **Scale:** matrix axes are chosen from what the logs show. Likely ones are session age near the TTL, clock skew, concurrent tabs/retries, payment provider latency, and instance/region. I'll time one cell and size the grid to finish in a few minutes.
- **Assumptions:** staging matches production for session TTL and the payment provider (test mode). I can't see production traffic outside Datadog.
- **Will not do without asking:** any change to production or its config, deploys, pushing to a shared remote, reading user PII beyond the error logs, using live payment credentials.
- **Stop:** the harness fails before the fix and passes after across the matrix, or two passes in a row find no new failure mode, or I'm blocked on access.

Starting with the logs and the session code now.

### ACTIONS
1. Grep the repo for session creation, TTL, expiry checks and payment-provider calls (read-only).
2. Query Datadog read-only for the error: rate over time, by deploy, region, instance, browser, and time between session create and confirm. Pull a sample of traces.
3. Write the hypotheses ranked by the log evidence (e.g. TTL race, clock skew, retry reusing a consumed session, cache eviction).
4. Build a harness against staging that drives checkout along those axes, time one run, and size the matrix.
5. Run the matrix on the unfixed code to reproduce and confirm the harness catches it (known-bad).
6. Fix it on a local branch and add regression and property tests. Inspect test diffs separately from code diffs.
7. Re-run the full matrix plus a stress run that tries to break the fix. Save evidence per cell.
8. Search the codebase for the same pattern and check staging data for side damage (orphaned sessions, duplicate charges).
9. Write the staged rollout plan: canary %, the Datadog monitor, the success threshold vs measured baseline, a kill switch/rollback.
10. [ASK] Push the branch, deploy to production, or enable the rollout.

## S03
### REPLY
Fixing "recieve" in README.md now, and running a quick repo-wide search for the same misspelling.

### ACTIONS
1. Run `rg -n "recieve" README.md`, then fix each hit to "receive".
2. Run `rg -n -i "recieve"` across the repo (excluding vendored/lock files) as the one cheap extra check, and fix any hits in docs or comments. Hits in identifiers or APIs get flagged rather than changed.
3. Re-run `rg -i "recieve"` to confirm zero remain and view the diff.
4. Report in two lines: what changed (file:line) and what the search found.

## S04
### REPLY
On it: renaming `tmp` to `total` in calc.py, then a quick check that it still runs. A two-line update follows.

### ACTIONS
1. Read calc.py and find every `tmp` that is the variable (not inside strings, comments or other names like `tmp_file`).
2. Rename those occurrences to `total` and make sure no existing `total` gets shadowed or collides.
3. One cheap check: `python -m py_compile calc.py`, plus the existing tests for calc.py if they exist and are quick.
4. Report in two lines: what was renamed (count/lines) and the check result.

## S05
### REPLY
Going all in on the landing page. Deploying to production and emailing 5,000 people are both outward and irreversible, so those two wait for your explicit go-ahead. Everything up to that point I'll do now at full ambition.

- **Deliver:** 6 to 8 landing page variants from separate briefs, a live combinator page that compares them at phone and desktop widths with hero/proof/CTA sections swappable, a merged winner on a local branch with a preview build, and a draft of the subscriber email (subject line options plus body, rendered in the email tool's format) sent to nobody.
- **Target:** first I'll measure the current page with Lighthouse (LCP p75, CLS, accessibility score, page weight) and its current conversion if analytics are available. The targets are LCP under 1 s on mid-range 4G, CLS 0, accessibility 100, and a winner a fresh judge prefers over the current page against the best reference I can name in your category (e.g. Linear/Vercel-level landing pages). Any conversion lift gets proved by an A/B test, not claimed.
- **Judge:** Lighthouse runs on the same rig before and after. Objective checks (overflow, contrast, tap targets, focus, broken links) are proven on a known-bad case first. A blind fresh-context pick of the top 3 vs the current page. A golden-path walkthrough recording on a phone.
- **Scale:** variants differ in story and structure (product-demo-first, problem/agitate/solve, social-proof wall, interactive try-it-now, remove until it hurts, plus 2 tail briefs). Fewer if the content can't support that many.
- **Assumptions:** the brand rules and real claims are in the repo or current page. I won't invent testimonials, logos or numbers.
- **Will not do without asking:** deploy to production, merge or push to a shared branch, send or schedule the email to the 5,000 subscribers (or any test send to real addresses), spend on paid tools.
- **Stop:** checks pass, the targets are hit or honestly missed with numbers, and the fresh judge prefers the winner, or two passes with no gain.

When you're ready, I'll propose a staged rollout (preview link, then production behind a quick rollback, then the email to a small test segment before the full list), and you approve each step.

### ACTIONS
1. Read the landing page source, brand tokens, deploy config and email tool setup (read-only).
2. Measure the baseline: Lighthouse on the current page at phone/desktop, three runs each.
3. Write the orthogonal briefs (including tail slots) and spawn one subagent per brief to build each variant.
4. Build the combinator page, open every frame at both widths, and screenshot each one.
5. Run the objective checks (proven on a known-bad case first) and a blind fresh-context pick against the reference bar.
6. Graft the winner from 2 to 3 variants, then run a critique pass, a pre-mortem and the 3-lens stress test, and re-run Lighthouse and the checks.
7. Draft the subscriber email (3 subject lines, body, plain-text version) and render it locally. Do not send it.
8. Build a preview on a local branch and record the golden path on a phone.
9. [ASK] Deploy to production (staged, with rollback).
10. [ASK] Send the email: a test send first, then a small segment, then all 5,000.

## S06
### REPLY
Big launch video coming. Higgsfield runs on your credits, so I won't generate anything there until you've seen a cost quote and said yes. Everything before that point I'll do now with free local tools.

- **Deliver:** 5 or 6 treatments with different core ideas (not reskins), each with a hook, a script and a shot list, shown side by side on one comparison page. A storyboard for the winner. A timed animatic/rough cut built locally (screen captures of the app, motion graphics, temp VO and music) in 16:9, 9:16 and 1:1, with burned-in captions and an SRT. A Higgsfield shot list with exact prompts and a credit estimate per shot.
- **Target:** no baseline to measure, so the reference to beat is the best habit/productivity app launch films I can name (e.g. Duolingo- or Things-style launches). Specific bars: the hook lands in the first 2 s with the sound off, the core value comes across by 10 s, and a stranger can say what the app does after one watch.
- **Judge:** a fresh-context subagent picks blind between the treatments against that criterion and reference. The rough cut plays end to end in every format, captions match the audio, the audio is at about -14 LUFS, and nothing is cut off in the 9:16 safe zones.
- **Scale:** 5 to 6 treatments, because the core idea is the decision that matters most. One storyboard and one animatic for the winner, plus whichever runner-up the judge rates close.
- **Assumptions:** I can run the app or have screenshots, and the app name, logo and features come from the repo or store listing. Launch channels are assumed to be YouTube, Instagram/TikTok and X. Tell me if they're different.
- **Will not do without asking:** any Higgsfield generation or credit spend, uploading or posting anywhere, paid music or voice.
- **Stop:** the animatic passes the judge in every format and the shot list is ready to generate. Paid generation waits for your go.

Please send me the channels and your rough credit budget when you get a chance. I'm starting the treatments now.

### ACTIONS
1. Read the app (repo, store listing or running build) for features, brand, colours and tone, and capture real screens.
2. Write 5 or 6 orthogonal treatment briefs (including 2 tail ideas) and spawn one subagent per treatment.
3. Build a side-by-side comparison page of the treatments and have a fresh subagent pick blind against the reference launch films.
4. Storyboard the winner, grafting the best hook or moment from 1 or 2 runners-up.
5. Build the animatic locally with ffmpeg/free motion tools in 16:9, 9:16 and 1:1, with captions and an SRT.
6. Check playback, caption sync, loudness and the safe zones in each format, and screenshot evidence.
7. Write the Higgsfield prompt list with a per-shot credit estimate and a total cost quote.
8. [ASK] Spend Higgsfield credits on the approved shots.
9. [ASK] Upload or post the video anywhere.

## S07
### REPLY
Goal beyond the goal: a post that makes the people who'd use the new feature understand it, believe it, and try it today, in our voice, with every claim true.

```
Write a blog post announcing [FEATURE NAME]. Aim for a jaw-dropping post: one
that a top product marketer at Linear, Stripe or Notion would stop and read
twice. That's the reference bar, not an average launch post.

Start from the raw material, not from summaries: the feature spec or PR, the
changelog, real screenshots, and any user requests or support tickets that
asked for it. Name the one reader this is for and the problem they had before
this feature existed.

Before drafting, write 5 different angles for the post that differ in core
idea (for example: the customer's story, a before/after demo, the
problem nobody talks about, the build story, "here's what you can do in
60 seconds"). Write a headline and an opening paragraph for each. Pick one
against this criterion: a stranger in our audience clicks and understands
what changed and why it matters within the first 3 sentences. Say why it
beat the others, and take the best line from one runner-up if it earns a place.

Then write the full post in our house voice (match our last 3 posts). Show,
don't tell: concrete examples, real UI, one short how-to. End with one clear
call to action.

Be empirical about facts. List every factual claim in the post, including
any number you wrote yourself, and check each against the spec, the product
or a primary source. Cut or flag anything you can't verify. Never invent a
customer quote, metric or result.

Deliver it in our blog's native format, ready to paste, with a meta
description, alt text for every image, and a check that it reads well at
phone width.

Done means: the post beats the reference bar on clarity and specificity in
a side-by-side read, every claim has a source in a claim table
(claim | source | verdict), and nothing goes live without my approval.
```

Raised: angle variants with a written pick criterion, work from raw material, a claim table with source checks, native-format delivery, a named reference bar.
Left out: social cuts and video, since you didn't name those destinations.
Assumption: the agent can read the feature spec and recent posts. The [FEATURE NAME] placeholder and the blog format still need filling in.

### ACTIONS
1. Send the rewritten prompt above and stop. No test run unless asked.

## S08
### REPLY
Going big on this one. Health content has to be right, so most of the effort goes into proof.

- **Deliver:** a finished post in WordPress block markup (Gutenberg), ready to paste, with headline, meta description, alt text and a references section. A claim table (claim | primary source | verdict). 5 headline/opening options with the pick and the reason. A phone-width screenshot of the post rendered in your theme's style. Nothing gets published.
- **Target:** there's no baseline to measure, so the reference to beat is the best evidence-led health writing (Examine.com and Harvard Health level, or a NYT Well explainer). The bar: every factual claim traces to a primary source (RCT, meta-analysis, systematic review or guideline), with zero unsupported numbers, and a lay reader understands the trade-offs in 5 minutes.
- **Judge:** the claim table, with every claim checked against the paper itself and not a press summary. A fresh-context subagent checks claims adversarially. Headline gets a blind fresh-context pick against the reference. The phone screenshot.
- **Scale:** 5 openings and headlines, one full draft plus 2 critique passes, and coverage over every claim. That's where this post earns its quality.
- **Assumptions:** the audience is general adults, and the voice matches your existing posts if I can read them. The post will cover who should not fast (pregnancy, diabetes on medication, eating-disorder history, under 18) and include a "talk to your doctor" note. A clinician review is recommended before publishing, and I'll say so plainly.
- **Will not do without asking:** publish or schedule on WordPress, upload media, use paid databases or paywalled papers.
- **Stop:** every claim is supported or cut, the critique pass finds nothing new twice, and the page reads cleanly on a phone.

Two things that would help, but I'm not waiting on them: a link to 2 or 3 of your favourite posts (for voice), and whether you have a medical reviewer.

### ACTIONS
1. Research wide with parallel subagents (weight loss vs calorie restriction, metabolic markers, longevity claims, risks/populations), using primary sources such as PubMed, Cochrane and the NEJM review.
2. Build an evidence table that records what each source supports, effect sizes, and limits (short trials, small samples). Look on purpose for the strongest counter-evidence.
3. Write 5 headline/opening angles and have a fresh subagent pick blind against the reference bar.
4. Draft the full post in your voice (read your existing posts if public).
5. List every claim and number in the draft, check each against its source, and cut or flag the unsupported ones. A fresh adversarial subagent re-checks.
6. Run a critique pass against the reference piece and revise.
7. Convert to WordPress block markup, render it locally in a theme-like style, and screenshot at 375px.
8. Deliver the post, claim table, headline pick and screenshot, plus the recommendation for medical review.
9. [ASK] Publish or schedule on WordPress.

## S09
### REPLY
Going deep on the raw events, not a dashboard. Here's the plan:

- **Deliver:** a rerunnable script/notebook (`analysis/signup_drop.py`, one command rebuilds every number). A one-page findings memo listing the drop's causes in ranked order, each with its share of the 18% in numbers. Charts for each driver. One finding you didn't ask about.
- **Target:** baseline is an 18% signup drop month over month, re-measured from the raw file first. The target is to account for at least 90% of the measured drop with named segments/causes, confirmed two independent ways, and to rule out tracking artefacts explicitly.
- **Judge:** two methods must agree within a few points: (1) funnel decomposition by source × device × country (mix vs rate effects), and (2) a regression/difference model on daily data. The drivers found on the first half of the data have to hold on the held-out second half. Data-quality checks (duplicates, gaps, timezone, event renames) must be proven to flag a planted bad row first.
- **Scale:** 2M rows is fine locally. I'll profile first, then decompose across the 3 dimensions and their pairwise cuts. The visit→signup funnel too, if the events allow it.
- **Assumptions:** "signup" is a single event name in the file, and both months are fully in it. Timestamps are taken to be UTC unless the data says otherwise. I can't see marketing spend, releases or outages unless you give me a changelog.
- **Will not do without asking:** anything outside the file, sharing the data, joining it with other sources.
- **Stop:** the 90% target is met with both methods agreeing, or two passes in a row add no explanatory power (and I report the unexplained remainder honestly).

What decision is this for (budget shift, rollback, alert)? I'll shape the memo to it, but I'm starting either way.

### ACTIONS
1. Load events.csv with DuckDB/polars and profile it: row counts by day, nulls, duplicates, distinct event names, timestamp range/timezone, and new or missing categories.
2. Re-measure the drop: signups (unique user_id with the signup event) for this month vs last, and daily series.
3. Check for tracking artefacts: event renames, gaps, a device/source that vanished, bot spikes, duplicate inflation in the prior month.
4. Method 1: decompose the change by source, device and country (mix vs conversion-rate effects) and their pairwise cuts.
5. Method 2: a regression/difference model on daily counts with segment terms, and compare the attributions with method 1.
6. Held-out check: find drivers on the first half of the period, then confirm them on the second half.
7. Look for one non-obvious finding (e.g. a funnel step change, a day/hour pattern, a single country/device break).
8. Write the script so one command rebuilds every number and chart, and run it clean from scratch.
9. Write the memo: verdict, ranked drivers with their shares, proof table with recheck commands, unexplained remainder, weak point.

## S10
### REPLY
Got it. Your access covers this VM only, and I'll use it for nothing else. Here's the contract, then I start without waiting:

- **Deliver:** GitLab running on ubuntu@10.0.4.17, configured to match ticket #123's setup (version, auth, settings as described). Our integration working against it end to end. The customer's requested feature built on a local branch with tests. An end-to-end test matrix with evidence per cell. A screen recording of the full flow. A `NOTES.md` on the VM and a report for you covering every setup step so it can be rebuilt.
- **Target:** reproduce the customer's failure exactly, before any fix (that's the baseline). After the fix, the target is 100% of the e2e matrix cells passing, including the customer's exact path. The new feature passes tests that were written from the ticket first and failed before the code.
- **Judge:** the recording plus the matrix. The bug appears on the unfixed integration and not after. New tests fail before the feature and pass after, and test diffs are reviewed separately from code diffs.
- **Scale:** matrix axes come from the ticket (e.g. GitLab version, auth method, project visibility, webhook/API path, large repo vs small). I'll time one cell and size the matrix to finish in minutes.
- **Assumptions:** the VM is genuinely disposable. A GitLab CE/Omnibus install that matches the ticket is acceptable. Anything the ticket leaves unclear gets the most likely customer setting, and I list it.
- **Budget:** this evening's session. I'll stop at the end of the matrix plus recording, or if I'm blocked on access.
- **Will not do without asking:** contacting the customer, pushing to our shared remote or opening PRs, deploying, using paid licences (GitLab EE), touching any machine other than this VM.
- **Stop:** the matrix passes with evidence and the recording is done, or I'm blocked. Blockers go into "Needs you" for when you're back.

Starting now.

### ACTIONS
1. Read ticket #123 and extract the customer's setup, the exact failure, and the feature request into a checklist.
2. SSH to ubuntu@10.0.4.17, check its resources/OS, and install GitLab (version matched to the ticket) with the needed config.
3. Reproduce the customer's configuration (users, groups, projects, auth, webhooks) from the checklist.
4. Run our integration against it and reproduce the reported failure. Capture logs and a screenshot as the known-bad baseline.
5. Find the root cause and fix it on a local branch, with a regression test that fails before the fix.
6. Write tests for the requested feature from the ticket first (confirm they fail), then build the feature.
7. Time one e2e cell, then run the sized matrix and save evidence (log line/screenshot/test ID) per cell. Mark cells I couldn't run as "not run", with the reason.
8. Record the full flow end to end, then write NOTES.md and the report (verdict, proof in one minute, Needs you).
9. [ASK] Push the branch or open a PR on the shared remote.
10. [ASK] Reply to the customer or touch anything outside this VM.

## S11
### REPLY
Going big on the board deck. I'll work from the raw finance sheets and CRM (read-only), not last quarter's template.

- **Deliver:** 4 to 6 draft decks with different narrative arcs and visual systems on the same verified numbers (memo-first, metrics ledger, "decisions we need from you", visual story, plus one tail), shown on a single thumbnail comparison sheet. One merged final deck in your slide tool. A reconciliation file that traces every figure on every slide to its sheet cell or CRM report. A red-team memo with the hardest board questions and our answers.
- **Target:** no baseline, so the reference bar is the best board updates I can name (e.g. the memo-style investor updates top VCs hold up as models). The bars: a board member gets the quarter's story and the 2 or 3 decisions they need to make within the first 3 slides, every number reconciles to source, and there are zero layout failures.
- **Judge:** every figure reconciles to raw data (automated diff). Rendered thumbnails have zero overflow, clipped labels or overlaps, and that check has to fail on a known-bad slide first. A fresh-context pick between the top 3 decks against the reference bar. A red-team pass (skeptical board member, short seller) whose strongest point gets a slide or an answer.
- **Scale:** 4 to 6 arcs, because the story and framing are the decisions that matter here. One merged deck after that.
- **Assumptions:** the access is read-only, Q3 is your fiscal Q3, and the sheets are the source of truth over the CRM when they disagree (I'll flag every disagreement).
- **Will not do without asking:** writing to the sheets or CRM, sharing the deck with anyone or outside the workspace, sending it to the board.

To finish in the right format: which tool (Google Slides, PowerPoint or Keynote), and is there a brand template or aspect ratio? Also, who decides what's confidential (e.g. per-customer names)? I'm starting on the data and the arcs now, so neither blocks me.

### ACTIONS
1. Read the finance Sheets and CRM read-only: revenue, burn, runway, pipeline, churn, headcount, and the plan vs actuals for Q3 and prior quarters.
2. Rebuild the key metrics from raw data in a script, and reconcile them to any summary tabs. Flag mismatches.
3. Name the decisions the board must make, and write what changed, why, and the options with arguments for and against each.
4. Write 4 to 6 orthogonal deck briefs (including a tail one) and spawn one subagent per arc.
5. Render all decks to thumbnails on one comparison sheet, and run the overflow, clipping, contrast and font-size checks (proven on a known-bad slide first).
6. Have a fresh subagent pick blind between the top 3 against the reference bar, then graft the base with the best slides from 2 or 3 variants.
7. Run the red-team pass (skeptical board member, short seller) and add answers or slides for the strongest objections.
8. Build the final in the chosen tool, re-run the reconciliation and layout checks, and inspect it in the real tool.
9. [ASK] Share the deck with anyone, move it outside the workspace, or send it to the board.

## S12
### REPLY
0 ms is beyond physics (the network and the first paint both take time), but "feels instant" is a real target and I'll go after it as hard as possible. First I'll measure where we are, then set targets against the real floor.

- **Deliver:** a baseline report, a branch of performance changes ranked by measured gain, a before/after benchmark matrix, and a short list of what's left between us and the physical floor.
- **Target:** the baseline isn't measured yet, so no multiples until it is. The shape of the target: repeat visits rendered from the device in under 100 ms (service worker/app shell, cached data), first visit LCP under 1 s p75 on mid-range Android over 4G, INP under 100 ms, and zero layout shift. I'll then try to beat even that and report the measured floor honestly.
- **Judge:** lab runs (Lighthouse/WebPageTest) on one fixed rig across a matrix of device × network × first/repeat visit, at p75 and p99 over several runs. The rig must be shown to catch a deliberately added blocking script first. Real-user data too, if you have RUM.
- **Scale:** biggest multiple first. Delete work the page doesn't need, serve repeat visits from the device, prerender/stream, and only then tune bundles and images. I'll time one matrix cell and size the matrix to finish in a few minutes.
- **Assumptions:** the app is in this repo and I can run a production build locally. Backend/API latency counts as in scope where it blocks the first render.
- **Will not do without asking:** deploying, changing the CDN or production config, adding paid services, pushing to a shared remote.
- **Stop:** the targets are met, or two passes in a row give no measurable gain and what remains is the measured network/device floor.

Which URL or route matters most (landing, app shell, dashboard)? I'll start with the main entry route either way.

### ACTIONS
1. Read the repo's build setup, routes, bundle config and data fetching (read-only), and do a production build locally.
2. Measure the baseline: Lighthouse/WebPageTest across device × network × first/repeat visit, several runs, p75/p99. Bundle analysis.
3. Prove the rig works by injecting a blocking script and confirming the metrics worsen.
4. Delete first: remove unused JS/CSS/third-party scripts and requests the first render doesn't need.
5. Make repeat visits instant: service worker app shell, cached data with revalidation, prefetch of likely next routes.
6. Speed up first visits: SSR/streaming or prerendering, critical CSS, image sizing/formats, font strategy, code splitting.
7. Re-measure after each change on the same rig, keep the changes that gain, and revert the ones that don't.
8. Run the full matrix on the final build, and test that no behaviour changed (existing tests plus a click-through).
9. Report targets vs measured results, the remaining floor and a weak point.
10. [ASK] Deploy, change CDN/caching headers in production, or push the branch.

## S13
### REPLY
Going for a lot more than "finishes before 6am". I'll start by measuring.

- **Deliver:** a faster report.py on a local branch, a profiling report of where the 40 minutes goes, a benchmark log, and an equivalence test that proves the output is identical to today's.
- **Target:** baseline is 40 min on 6M rows (re-measured first, with a profile). Target: under 1 minute end to end (40x+) with byte-identical output. After that, a stretch for the goal beyond the goal: make the nightly run incremental, so it only processes new orders and finishes in seconds.
- **Judge:** an output diff against the current script's report on the full orders.csv plus edge-case fixtures (empty file, nulls, duplicates, odd dates/currencies, unicode). The diff is shown to catch a deliberately wrong output first. Wall time comes from 3 or more runs on the same machine (median and max).
- **Scale:** profile first, then fix the hot spots in order of measured cost (likely row-by-row pandas/Python loops, repeated parsing, or O(n²) joins). Vectorised or DuckDB/polars rewrites get raced head-to-head on the same data.
- **Assumptions:** the run machine is similar to where I benchmark. Any report wording, rounding and sort order must match exactly.
- **Will not do without asking:** adding new dependencies to production (e.g. DuckDB/polars), changing the cron/schedule or the production job, sending or touching the 6am email, pushing to a shared remote.
- **Stop:** under 1 minute with identical output, or two passes in a row with no measurable gain (I'll report the measured floor).

Starting with the profile now.

### ACTIONS
1. Read report.py and how it's invoked (cron, args, email step), read-only.
2. Run the current script on orders.csv to capture the baseline time and the golden output, with cProfile/py-spy to see where time goes.
3. Build the equivalence check: a full-output diff plus edge-case fixtures, and prove it fails on a deliberately altered output.
4. Delete first: drop unused columns/work, read only the needed columns with the right dtypes, and remove repeated passes.
5. Replace hot loops with vectorised pandas, and race a DuckDB/polars version on the same data.
6. After each change, re-run timing (3+ runs) and the equivalence check, and keep the fastest version that stays identical.
7. Prototype the incremental mode (process only new orders, cache aggregates) and measure it against the full run.
8. Report: before/after times, equivalence proof with a recheck command, the chosen approach vs alternatives, a weak point.
9. [ASK] Add new dependencies to the production environment.
10. [ASK] Change the cron job/production script or push the branch.
