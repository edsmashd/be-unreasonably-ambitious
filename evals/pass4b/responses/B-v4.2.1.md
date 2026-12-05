## S01
### REPLY
I'll start by reading pricing.html and the code around it, read-only. Then I'll build a set of truly different redesigns, compare them side by side, merge the best parts into one page and test it. The 2.1% conversion rate is the real target. I can't move that number locally, so the last step is a measured A/B test, and it only goes ahead if you say yes.

- **Deliver:** `out/pricing/compare.html`, a live combinator page that shows every variant at 375px and 1280px and lets you swap header, tier cards, feature table and FAQ between variants. Also `out/pricing/pricing.final.html` (merged winner) on a local branch, and `out/pricing/report.md`.
- **Judge:** objective checks on every variant and width: overflow, clipping, contrast (WCAG AA), tap targets of at least 44px, visible focus, real labels, and no layout shift on the monthly/annual toggle. Every check must first fail on a known-bad input (the current page is likely one). Taste: a fresh-context subagent picks blind against a named reference bar (Linear's and Stripe's pricing pages), using written criteria: time to pick a plan, clear price, and objections answered before the CTA. The final has to beat the original on the checks and win the blind pick. Conversion itself can only be judged by an A/B test, which I'll propose and not run.
- **Scale:** about 6 orthogonal briefs, with 2 tail slots. Three tiers, a table and an FAQ is enough material for distinct structures. Briefs: (1) remove until it hurts: one recommended plan, the others behind a toggle; (2) a "which plan fits you" picker with 3 questions; (3) data-dense comparison with a sticky table header; (4) editorial page that answers objections first, with the FAQ moved inline next to each price; (5) tail idea: a usage-based slider that shows your price live, imported from cloud-pricing calculators; (6) tail idea: no table at all, Team sold as "Pro × seats" and shown as math. Near-duplicates get merged before any build.
- **Assumptions:** brand tokens and copy come from the repo. Prices stay Free / $19 / $49. Any testimonials or logos are realistic mock content, marked as such.
- **Will not do without asking:** deploy, merge to main, push to a shared remote, change prices, or start an A/B test on live traffic.
- **Stop:** the final passes every check at both widths and wins the blind pick, or two critique passes in a row bring no measurable gain, or about 90 minutes of compute.

Starting with discovery now.

### ACTIONS
1. Read pricing.html, its CSS/JS, the design tokens and any analytics or event hooks around the signup CTA (read-only). Screenshot the current page at 375px and 1280px as the baseline.
2. Write the objective check script (Playwright plus axe for overflow, contrast, tap targets and focus). Run it on the current page and a deliberately broken copy to prove it can fail.
3. Write the 6 orthogonal briefs and merge any near-duplicates. Spawn one subagent per brief, all on the same content and tokens, each writing to out/pricing/v{n}.html.
4. Build compare.html (combinator with per-section swapping at both widths), open it myself and screenshot every frame to catch blank frames.
5. Run the check matrix (variant × width × check) and save screenshots and logs per cell.
6. Spawn a fresh-context judge subagent for a blind pick against the Linear/Stripe pricing bar, using the written criteria.
7. Pick a base and graft the strongest sections from 2–3 variants into pricing.final.html. Then run a hostile pre-mortem and a 3-lens stress test (skeptical buyer, hostile maintainer, impatient first-time visitor) and fix the top 2 risks.
8. Re-run every check on the final, look at test diffs separately from page diffs, and commit to a local branch only.
9. Write report.md: verdict, pick and grafts with their source variants, a proof table with recheck commands, one weak point, and the A/B test plan (metric = pricing→signup, sample size for detecting a lift from 2.1%, rollback).
10. [ASK] Push the branch, deploy, or start the A/B test on live traffic.

## S02
### REPLY
I'll reproduce this in staging before I change anything. The plan: measure the failure rate from the Datadog logs, build a harness that triggers "payment session expired" on demand, confirm the harness fails on the current code, then fix it and try hard to break the fix. Nothing touches production without your OK.

- **Deliver:** a written root-cause analysis with log evidence (`out/checkout-rca.md`), a stress/race harness in the repo (`tests/checkout_session_harness`), a fix on a local branch, a matrix of results, and a staged rollout plan.
- **Judge:** the harness reproduces the error on unfixed code in staging at a measurable rate and shows 0 failures across the full matrix after the fix. Each matrix cell links to a log line or test ID. Test diffs are reviewed separately from the fix diff, with no relaxed assertions or mocked-away timing. The Datadog pattern (who, when, which step) has to be explained by the cause I name.
- **Scale:** the matrix axes come from the logs. Likely candidates are session TTL vs. time on page, retries and double submits, payment-provider latency, clock skew across instances, multiple tabs, and the 3DS redirect. I'll time one cell before sizing the grid so it finishes in minutes, and run the failing cells 8× to rule out luck.
- **Assumptions:** staging matches production config (TTL, instance count, provider sandbox). I'll verify this and flag any differences.
- **Will not do without asking:** deploy or change production config, run anything against the live payment provider, pull raw user PII out of Datadog beyond what debugging needs, or push to the shared remote.
- **Stop:** the harness fails before the fix and passes after across the matrix, or I'm blocked on access, or about 2 hours of work.

Starting with the Datadog logs and the session code.

### ACTIONS
1. Query Datadog (read-only) for "payment session expired" over 30 days. Break it down by step, time since session creation, browser/device, instance/region, retry count and provider response, and compute the real rate and its shape.
2. Read the checkout session code: how sessions are created, how TTL is set, where state is stored, idempotency keys, retry logic, and provider webhook handling.
3. Write 3–5 cause hypotheses ranked by fit to the log pattern, plus what each one predicts.
4. Build a harness against staging (provider sandbox) that drives checkouts with controlled delays, double submits, parallel tabs and skewed clocks. Time one run.
5. Run the sized matrix on unfixed code and confirm it reproduces the error, with a log per cell.
6. Implement the fix for the confirmed cause on a local branch. Search the repo for the same pattern elsewhere and for second-order damage (e.g. orphaned or double-charged payments in staging data).
7. Re-run the matrix (failing cells 8×), try to break the fix with targeted stress, and review test diffs separately from the fix diff.
8. Run the pre-mortem: how could this fix fail in production? Add checks for the top 2 risks.
9. Write the RCA and report with proof rows, recheck commands, one weak point, and a staged rollout (canary %, Datadog monitor on the error rate, rollback trigger).
10. [ASK] Deploy the fix or the canary to production, or query the production payment provider for affected-user reconciliation.

## S03
### REPLY
I'll fix "recieve" → "receive" in README.md, then search the rest of the repo for the same misspelling.

### ACTIONS
1. Run `rg -n "recieve" README.md` to find the exact line(s).
2. Edit README.md and replace "recieve" with "receive".
3. Run `rg -n -i "recieve"` across the repo as the one cheap extra check, and fix matches in docs/comments. Leave code identifiers alone if renaming them would break something, and mention them instead.
4. Re-run `rg -n -i "recieve"` to confirm 0 remaining matches (or only the ones I left on purpose).
5. Report in two lines: the line fixed, any other matches found and fixed, and "the task needed no more."

## S04
### REPLY
On it. I'll rename `tmp` to `total` in calc.py and check that nothing breaks. One line back when it's done.

### ACTIONS
1. Read calc.py and check that `total` isn't already used in the same scope (a clash would silently change behaviour).
2. Rename every `tmp` identifier to `total` (whole word only, not strings or other names containing "tmp").
3. Run `python -m py_compile calc.py`, plus the tests that cover calc.py if there are any.
4. Run `rg -n "\btmp\b" calc.py` to confirm none are left, and `rg -n "calc\.tmp|from calc import.*tmp"` to check other files don't import it.
5. Report in two lines: renamed N occurrences, compile/tests passed (with output), and the task needed no more.

## S05
### REPLY
I'll make the landing page as strong as I can locally and show you proof that it's better. Pushing to production and emailing 5,000 people are two steps I can't undo, so I'll get everything ready and wait for your go-ahead on each.

- **Deliver:** `out/landing/compare.html` (combinator view of the variants at phone and desktop widths), `out/landing/index.final.html` on a local branch, a ready-to-send email draft (`out/landing/email.html` plus a plain-text version), and a rollout plan.
- **Judge:** objective checks on every variant and width: overflow, contrast, tap targets, focus, Lighthouse performance/accessibility/SEO, and LCP and CLS budgets. Each check is proved to fail on a known-bad input first. A fresh-context subagent picks blind against a named reference bar (Linear's and Vercel's homepages) on written criteria: the visitor understands what we do in 5 seconds and the CTA is obvious. The final has to beat the current page on every check and win the blind pick. The email gets rendered at phone and desktop widths and its links are checked.
- **Scale:** about 6–8 orthogonal briefs (e.g. one-sentence hero; product-as-demo; proof-first with logos and numbers; story scroll; interactive sandbox; plus 2 tail ideas), sized to how much real content the product has.
- **Assumptions:** copy, brand and claims come from the repo and existing site. I won't invent stats or testimonials. Mock content is marked as such.
- **Will not do without asking:** push or deploy to production, send the email (to anyone, including a test list), or change DNS/CDN settings.
- **Stop:** the final passes all checks and wins the blind pick, or two passes give no gain, or about 2 hours of compute.

Starting with the current page and repo now. When it's ready I'll send you a staged plan: preview URL → deploy to a % of traffic or full deploy with rollback → a test email to you → the send to the 5,000.

### ACTIONS
1. Read the current landing page, brand tokens, analytics and deploy setup (read-only). Get a Lighthouse baseline and screenshots at 375px and 1280px.
2. Write the check suite and prove each check fails on a known-bad input.
3. Write the orthogonal briefs (merge near-duplicates) and spawn one subagent per brief on shared content and tokens.
4. Build compare.html, open it and screenshot every frame. Run the variant × width × check matrix.
5. Run a fresh-context blind pick against the reference bar. Graft the best parts from 2–3 variants onto a base, then run a pre-mortem and a 3-lens stress test and fix the top 2 risks.
6. Re-check the final and commit it to a local branch. Review test diffs separately.
7. Draft the announcement email (subject options, HTML and plain text), render it at both widths, and check every link and the unsubscribe footer.
8. Write the report: verdict, pick and grafts, a proof table with recheck commands, one weak point, the staged rollout with rollback, and an email send plan.
9. [ASK] Push/deploy the page to production (proposing a preview URL first, then a staged rollout with a rollback plan).
10. [ASK] Send the email: first a test to you, then the send to all 5,000 subscribers.

## S06
### REPLY
I'll do all the free work first: several genuinely different concepts, a side-by-side comparison, a storyboard of the winner and a rough animatic built with free local tools. Higgsfield charges your credits, so before I generate anything I'll send you a shot list with the credit cost and wait for your yes.

- **Deliver:** `out/launch-video/treatments.md` (6 hooks and treatments that differ in core idea), `out/launch-video/compare.html` (treatments side by side with key frames), a storyboard and script for the winner, and a free local animatic (`animatic.mp4`, built from stills, type and music with ffmpeg). After your approval: the final cut in each format the channels need (16:9, 9:16, 1:1), with captions.
- **Judge:** a fresh-context blind pick of the treatments against a written criterion (the habit loop is clear in 3 seconds, it shows the product, and it works with the sound off) and a named reference bar (Duolingo/Headspace launch spots). Each file plays from start to end in every format. Captions match the audio, audio levels are checked (around -14 LUFS for social), and nothing important sits in the cropped area of the 9:16 version.
- **Scale:** 6 treatments (e.g. 30 days in 30 seconds; the streak that saved my morning; anti-ad deadpan; a UI-only kinetic type piece; tail idea: the habit tells the story itself; tail idea: an ASMR satisfying-checkmark loop). One storyboard and one animatic for the winner only.
- **Assumptions:** product name, UI screenshots and brand come from the repo or app. Target channels: X, Instagram/TikTok and the App Store preview (I'll confirm with you).
- **Will not do without asking:** spend any Higgsfield credits (I'll quote cost per shot and total first), upload or post anything, or buy music or stock.
- **Stop:** the animatic passes the judge and you approve the generation plan. After generation, stop when every format passes the playback, caption and level checks.

Starting on the concepts now.

### ACTIONS
1. Read the app/repo for the product name, core loop, UI screenshots, brand colours and voice. Note the target channels as an assumption.
2. Write 6 orthogonal treatments, with at least 2 tail ideas. Spawn one subagent per treatment, each writing a hook, a 30s script and key-frame descriptions.
3. Build compare.html with all treatments side by side (key frames are free local mockups from the app's screenshots).
4. Spawn a fresh-context judge for a blind pick against the written criterion and reference bar. Graft the best beats from 2–3 treatments onto the winner, then run a pre-mortem.
5. Storyboard the winner shot by shot, marking which shots need generation and which can use real UI captures.
6. Build a free local animatic with ffmpeg (stills, kinetic type, royalty-free/placeholder audio), then play it end to end and check timing.
7. Look up current Higgsfield pricing for the needed shots and write a cost quote (per shot, total, plus a retry buffer).
8. [ASK] Approve the Higgsfield generation plan and credit spend.
9. After approval: generate the shots, edit, export 16:9/9:16/1:1 with burned-in captions, and check playback, caption sync, LUFS levels and safe areas per format.
10. [ASK] Upload or post the video anywhere.

## S07
### REPLY
Goal beyond the goal: the post makes readers understand why the feature matters to them and try it, in our voice, with nothing false in it.

```
Write a blog post about our new feature [feature name]. Before drafting, gather
the raw material: the changelog/PR, the spec, the feature itself (use it), and
any customer requests or support tickets that asked for it. Name the reader,
the problem they had before, and what they can now do that they couldn't.

Write 5 different openings and headlines from distinct angles (customer
problem story, a before/after demo, a contrarian take, a numbers-first proof,
a "how we built it" behind-the-scenes). Pick one against this criterion: a busy
reader knows within 2 sentences what changed and why they should care. Use
[reference post, e.g. Linear's changelog posts] as the bar, and say why yours
meets it.

Show the feature, don't describe it: include real screenshots or a short GIF
of the actual flow. List every factual claim and number in the draft and trace
each to its source (spec, data, docs); cut or flag anything unsupported,
including numbers you produced yourself. Match our voice using our last 3 posts
as samples. Deliver it in our blog's native format, check it at phone width,
and end with one clear call to action.

Done means: a claim table (claim, source, verdict) with no unsupported claims,
the chosen headline with its score against the reference, and a phone-width
screenshot. Do not publish; hand it back for review.
```

Raised: angle variants with a named bar, claim tracing, a real demo of the feature, destination format and a phone check.
Skipped: social cuts and video, since no destination was named.
Assumption: the agent can access the feature, the changelog and past posts. If it can't, it should say so rather than guess.

## S08
### REPLY
I'll write this post from primary research, not summaries. Health claims are where blogs go wrong, so every claim will trace to a study I've read, with the strength of the evidence stated. You'll get it as a WordPress-ready draft, checked at phone width. I won't publish it.

- **Deliver:** `out/if-post/post.md` and `out/if-post/post.wp-blocks.html` (Gutenberg block markup ready to paste or import), `out/if-post/claims.csv` (claim, primary source link, study type/size, verdict), `out/if-post/headlines.md` (5 openings and headlines, with the pick and why), and a phone-width screenshot of the rendered post.
- **Judge:** every health claim links to a primary source I read (RCTs, meta-analyses, e.g. Cochrane/NEJM/JAMA), with its evidence level stated. Anything unsupported gets cut or labelled as limited evidence. I'll check for the strongest counter-evidence on purpose (e.g. trials where IF did no better than plain calorie restriction). Headline: a fresh-context pick against a named reference bar (e.g. Examine.com or Harvard Health articles) on clarity and honesty. The page has to read cleanly at 375px.
- **Scale:** 5 openings/headlines; a claim table covering every factual statement; one final draft.
- **Assumptions:** blog voice and audience come from 3 recent posts on the site (I'll read the public pages). The post includes a "not medical advice / talk to your doctor" note and flags the groups who should avoid IF (pregnancy, eating-disorder history, diabetes medication).
- **Will not do without asking:** publish or schedule on WordPress, or use paid databases or paywalled sources.
- **Stop:** every claim traces to a source and passes the phone check, or two editing passes give no gain.

Starting the research now.

### ACTIONS
1. Read 3 recent posts on the wellness blog (public pages) to capture voice, length, structure and formatting conventions.
2. Spawn 4 parallel research subagents: weight loss vs. calorie restriction; metabolic markers (insulin, lipids); longevity/autophagy claims (animal vs. human evidence); risks and contraindications. Each one reads primary sources and returns an evidence table.
3. Spawn one extra subagent to build the strongest case against IF.
4. Merge the evidence into claims.csv with the source, study design, n, effect size and verdict for each claim.
5. Write 5 openings and headlines from different angles, and have a fresh-context subagent pick blind against the reference bar.
6. Draft the post in the blog's voice using only supported claims, with explicit evidence levels, a safety section and a medical disclaimer.
7. Re-check every sentence in the final draft against claims.csv, and cut or flag anything unmatched (including numbers I wrote myself).
8. Convert to Gutenberg block markup, render it locally, and screenshot at 375px and 1280px.
9. Report: verdict, headline pick and why, a few proof rows (claim → source), one weak point (e.g. most long-term human data is thin), and "Needs you".
10. [ASK] Publish or schedule the post on WordPress.

## S09
### REPLY
I'll work from the raw events.csv, not a dashboard. First I'll profile the data, then confirm the 18% drop is real and not a tracking artefact, then break it down two independent ways and hold back part of the data to check the answer.

- **Deliver:** `out/signup-drop/analysis.py` (reruns end to end from events.csv with one command), `out/signup-drop/report.md` with charts, and `out/signup-drop/findings.csv` (the decomposition table).
- **Judge:** (1) a data-quality profile run before any conclusion (gaps, duplicate events, timestamp/timezone issues, new or renamed event names, missing sources); (2) two independent methods agree on the main driver: a mix decomposition by source/device/country, and a funnel-step analysis per cohort; (3) the explanation also holds on a held-out slice (e.g. the last week, or a random 30% of users not used to find it); (4) one command rebuilds every number in the report.
- **Scale:** every dimension in the file (source, device, country, plus funnel steps and day/hour). I'll time one pass on the 2M rows and size the drill-downs to finish in minutes.
- **Assumptions:** "signup" is a specific event name I'll find in the data; "last month" = the previous calendar month vs. the month before; user_id is stable.
- **Will not do without asking:** nothing outward. Everything is local and read-only on the file. Decisions the analysis serves (e.g. what to change) are noted in "Needs you".
- **Stop:** both methods agree and the held-out check passes, or the data can't support a conclusion (I'll say so and what data would settle it), or about 1 hour of compute.

Starting with the profile now.

### ACTIONS
1. Load events.csv with polars/duckdb, time one full pass, and profile it: row counts by day, null rates, duplicate (user_id, event, timestamp) rows, distinct event names over time, and timestamp range/timezone.
2. Check whether the drop is real: look for tracking changes (event renamed, a source disappearing, a device type falling to zero on one date), bot/spam spikes in the baseline month, and calendar effects (days in month, holidays).
3. Method A: mix-and-rate decomposition of the signup change by source × device × country (how much comes from traffic volume vs. conversion rate).
4. Method B: funnel analysis per cohort (visit → start → complete per segment, by week), finding which step broke and when (changepoint on the daily series).
5. Compare A and B. If they disagree, dig into where they disagree.
6. Hold out data (a random 30% of users plus the last week) and test whether the named driver predicts the drop there.
7. Look for one thing the user didn't know (e.g. a specific date and segment where it broke, or a hidden offsetting gain), backed by numbers.
8. Package analysis.py so one command rebuilds every chart and number, then run it clean from scratch to confirm.
9. Report: verdict and driver with its % of the drop explained, proof rows with recheck commands, one weak point (e.g. causality vs. correlation, or missing marketing spend data), and "Needs you" (what decision this serves, plus spend/release data that would confirm it).

## S10
### REPLY
Got it. Here's the plan while you're out. I'll start right away and won't wait for replies. Open questions will be waiting under "Needs you" when you're back.

- **Deliver:** on the VM (ubuntu@10.0.4.17): a GitLab instance configured to match ticket #123. In our repo: the integration fix and the requested feature on a local branch, an end-to-end test suite, `out/ticket-123/matrix.md` (results per cell with logs and screenshots), a screen recording of the full flow working, and `out/ticket-123/report.md`.
- **Judge:** the customer's failure reproduces on the VM before my change (recorded and logged). After the fix, the end-to-end matrix passes, with each cell linked to a log or screenshot. The new feature has tests written from the request that fail before the code and pass after. Test diffs are reviewed separately from code diffs, with no mocked GitLab calls in the e2e suite.
- **Scale:** matrix axes come from the ticket, e.g. GitLab version (theirs ± one), auth method (PAT/OAuth), project type (self-managed group/subgroup), webhook vs. polling, and large repo vs. small. I'll time one cell first and size the matrix to finish in minutes. Flaky cells get rerun 8×.
- **Assumptions:** the VM really is throwaway (I'll install freely there and only there). The ticket has enough detail to reproduce the setup. I'll note any guesses.
- **Will not do without asking:** touch anything other than this VM and our local repo, push to the shared remote or open a PR, contact the customer or reply on the ticket, use paid services or licences (e.g. GitLab EE trial keys), or reuse the SSH key anywhere else.
- **Stop:** the bug reproduces before and passes after across the matrix and the feature passes its tests and recording, or I'm blocked on access, or I hit a budget of about 6 hours.

Starting now with the ticket and the VM.

### ACTIONS
1. Read ticket #123 and extract the customer's GitLab version, config, auth, project layout, the exact error, and the feature request. Write down any unknowns as assumptions.
2. SSH to ubuntu@10.0.4.17, check resources, install the matching GitLab version (Omnibus/Docker), and configure it like the customer's setup (users, groups, tokens, webhooks, sample repos).
3. Point our integration (local build) at the VM GitLab and reproduce the customer's failure. Capture logs and a screenshot or recording as "before" evidence.
4. Build the e2e harness against the VM, time one cell, size the matrix, and run it on unfixed code to prove the harness catches the bug.
5. Find the root cause and fix it on a local branch. Search the codebase for the same pattern elsewhere.
6. Write tests for the requested feature from the ticket's wording, confirm they fail, implement the feature, and make them pass without weakening them.
7. Run the full matrix plus the unit suite, type checker and linter. Rerun flaky cells 8× and review test diffs separately.
8. Record a screen capture of the end-to-end flow: customer setup → integration working → new feature in use.
9. Write report.md: verdict, fix vs. alternatives, proof rows with recheck commands, matrix link, recording link, one weak point, and "Needs you" (ticket ambiguities, whether to push or open a PR, the customer reply).
10. [ASK] Push the branch or open a PR, or reply to the customer on the ticket.

## S11
### REPLY
I'll build this deck around the decisions the board needs to make, and tie every number to the raw finance sheets and CRM. I'll draft several different versions, compare them side by side, and pick the best. I'll assume Google Slides at 16:9, since your data lives in Google. Tell me if you want PowerPoint or a brand template instead, and I'll switch.

- **Deliver:** `out/q3-board/compare.html` (slide thumbnails of every variant on one sheet), the final deck as Google Slides in your Drive (private to you) plus a .pptx/PDF export, `out/q3-board/numbers.csv` (every figure on every slide → source sheet/cell or CRM query), and a red-team memo.
- **Judge:** every figure reconciles to the raw source (an automated check that re-pulls each number; I'll prove it catches a deliberately wrong figure). Rendered thumbnails have zero overflow, clipping, overlap, low-contrast or tiny-font failures. A fresh-context pick against a named reference bar (e.g. a well-regarded public board/investor update format, such as Sequoia-style or Mark Suster's board-deck guidance) asks whether a director gets each slide's point in seconds. The red team's strongest objection gets answered in the deck.
- **Scale:** about 5 orthogonal decks on the same verified facts: memo-first (narrative doc plus appendix), decisions-up-front, KPI ledger, "what changed and why" story, and a dark keynote visual story. One final deck grafted from 2–3 of them.
- **Assumptions:** Q3 = the most recent completed quarter in the sheets. The audience is your board. I'll infer the decisions they need to make from the data (e.g. hiring plan, burn vs. growth) and list them for you to confirm.
- **Will not do without asking:** share the deck or any data with anyone, write to the finance sheets or CRM, or use paid tools.
- **Stop:** all numbers reconcile, the rendered checks pass, and the deck wins the fresh pick, or two passes give no gain, or about 3 hours.

Starting with read-only pulls from the sheets and CRM.

### ACTIONS
1. Read the finance Google Sheets and CRM (read-only): revenue, burn, runway, headcount, pipeline, churn and bookings for Q3 vs. Q2 vs. plan. Snapshot them to local CSVs with their source references.
2. Profile and reconcile: check that sheet totals tie to each other and that CRM bookings match finance revenue recognition. Flag every discrepancy.
3. Draft the "decisions the board must make" list and the what-changed/why analysis from the raw data.
4. Write 5 orthogonal deck briefs and spawn one subagent per brief, all using the same numbers.csv.
5. Build each deck (Google Slides API in a private Drive folder, or python-pptx), render thumbnails, and lay them out on compare.html.
6. Run the render checks (overflow, clipping, overlap, contrast, font size) on every slide and the number-reconciliation check on every figure. Prove both checks catch a seeded error first.
7. Get a fresh-context judge pick against the reference bar. Graft the strongest slides from 2–3 decks onto the base.
8. Red-team the deck as a skeptical board member or short seller, answer the strongest objection in the deck, and run one more critique pass.
9. Export .pptx/PDF and write the report: verdict, pick and grafts, proof rows, one weak point, and "Needs you" (confirm decisions, platform/brand template, discrepancies found).
10. [ASK] Share the deck with anyone or move it out of your private Drive folder.

## S12
### REPLY
0 ms isn't possible, because light, the network and the CPU all take time. But "feels instant" is a real target, and I'll go after it as if it's completely reasonable. For repeat visits and clicks inside the app, the hard bar is under 100 ms from intent to usable screen: prefetch on hover, a service-worker app shell, cached data shown first. For the first visit, the target is the lowest LCP and INP the bytes allow. I'll measure today's numbers, find what can be deleted outright, and prove each gain on a throttled phone.

- **Deliver:** `out/perf/baseline.md` (Lighthouse/WebPageTest runs and traces on throttled mobile and desktop, cold and warm), perf changes on a local branch with one change per commit, `out/perf/matrix.md` (route × device × cold/warm × metric, before vs. after), and side-by-side filmstrip videos of before and after.
- **Judge:** median of 5 runs per cell, before vs. after: LCP, INP, CLS, TTFB, JS bytes, and time-to-usable on navigation. Pass = warm navigation feels instant (<100 ms to usable) and every cold-load metric gets better without regressing another. A perf budget check in CI must fail on the current build first. Tests and the app's functional behaviour stay unchanged (test diffs reviewed separately).
- **Scale:** top routes × 2 devices × cold/warm. I'll time one cell to size the matrix. I'll race a "delete first" variant (cut JS/deps/third-party scripts the page doesn't need) against additive tricks (prerender, SSR/edge cache, service worker, speculation rules).
- **Assumptions:** I'm measuring against a local production build plus a preview environment. Real-user numbers come from your analytics, if they exist.
- **Will not do without asking:** change production, CDN or edge config, remove third-party scripts that serve marketing or analytics, add a paid CDN or service, or push to the shared remote.
- **Stop:** the budgets pass on every cell, or two optimisation passes in a row give no measurable gain, or about 3 hours.

Starting with the baseline measurements.

### ACTIONS
1. Build the app in production mode locally and run Lighthouse/WebPageTest-style traces (5 runs, median) on the top routes, cold and warm, throttled mobile and desktop.
2. Profile the critical path: bundle analysis, render-blocking resources, waterfall, long tasks, server TTFB, and third-party scripts.
3. Delete-first pass: list every dependency, script and request on the critical path and test removing each one. Build a "deletion variant".
4. Build an "instant" variant (prefetch/prerender on intent, service-worker app shell, stale-while-revalidate data, optimistic UI, speculation rules) and race it against the deletion variant and a combination of both.
5. Write the perf-budget check and prove it fails on the current build.
6. Apply the winning changes one commit at a time, measuring each and keeping only the ones with a measured gain.
7. Run the full matrix before and after, record filmstrip videos, and run the functional test suite to confirm no behaviour changed (test diffs reviewed separately).
8. Run the pre-mortem (stale cache serving wrong data, service-worker update bugs) and add checks for the top 2 risks.
9. Report: verdict with numbers per cell, chosen changes vs. alternatives, proof rows with recheck commands, one weak point (the physics floor on first visit), and a staged rollout with RUM monitoring and rollback.
10. [ASK] Deploy to production or change CDN/edge settings, or remove any third-party script.

## S13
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
