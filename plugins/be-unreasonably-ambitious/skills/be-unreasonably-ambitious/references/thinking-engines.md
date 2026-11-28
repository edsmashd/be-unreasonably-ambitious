# Thinking engines

Read this file at Step 2 when variants feel predictable, stuck in a local optimum, or locked into a stale format. Read it at Step 4 before locking a final winner.

## Contents

- Guardrail: concrete artifacts, real judges
- Engine 1: Out-of-the-box and lateral thinking
- Engine 2: Abstract thinking (ladder and first principles)
- Engine 3: Cross-domain mechanism transfer
- Engine 4: Adversarial pre-mortem and multi-lens council
- Trigger guide

## Guardrail: concrete artifacts, real judges

Thinking engines produce genuinely orthogonal, higher-ceiling options, not abstract philosophy. Pick the 1 to 2 engines that break the stated bottleneck; do not stack all four into one prompt or plan. Every abstract move must land back on a concrete artifact and face the Step 4 judge. Skip these engines when the task is trivial or one check proves a known fix.

## Engine 1: Out-of-the-box and lateral thinking

Credits: extends `lateral-thinking` (MIT, `ysskrishna`) and Edward de Bono's movement tools.

### Implicit-Rule Inversion

1. List 3 to 5 unspoken conventions everyone obeys on this task.
2. Spot the load-bearing rule that drives the default structure.
3. Invert or drop that rule. Build at least 1 or 2 variants from that escape.
4. Test whether dropping the rule breaks reality or only breaks habit.

### Provocation (`Po`), Movement, Principle, Concept Fan

Use movement before judgment when brainstorming stalls in safe territory.

1. **Provocation (`Po`):** state one impossible or jarring premise (for example: `Po: the dashboard shows zero charts`).
2. **Movement:** name the useful shift that premise suggests.
3. **Operating Principle:** state one mechanism that works in reality. Never present a `Po` as literal policy.
4. **Concept Fan:** branch from the principle in three directions: **broaden** (wider scope), **deepen** (sharper mechanism), and **redirect** (new angle). Pick concrete build briefs from the strongest branches.

### Anti-Mode-Collapse Tail Filter

Default LLM outputs cluster in the predictable center. Filter out the middle before building:

1. Estimate how likely a standard consultant or baseline LLM is to propose each brief.
2. Drop near-clones from the predictable center.
3. Reserve at least 2 variant slots for tail approaches (<10% default likelihood) that can still pass the judge.

## Engine 2: Abstract thinking (ladder and first principles)

Credits: S.I. Hayakawa's ladder of abstraction and Bret Victor's design ladders.

### Step Up, Step Across, Step Down

1. **Step up:** lift from the literal artifact ("a 10-slide deck", "a settings modal") to the underlying invariant ("resolve 3 investor doubts in 180 seconds").
2. **Step across:** look at that higher rung for a field that solved that invariant better (for example, investigative reporting or mission control).
3. **Step down:** land back on a concrete build that keeps the invariant and drops stale habits.

### First-Principles Strip

1. Separate hard constraints (physics, latency, law, budget, user time) from inherited conventions.
2. Clear the slate down to hard constraints only.
3. Rebuild at least one variant from hard constraints alone. Race it head-to-head against the conventional variant.

## Engine 3: Cross-domain mechanism transfer

Credits: TRIZ contradiction thinking and Fritz Zwicky's morphological grid.

### Concrete Mechanism Import

Import one working *mechanism* from an unrelated field, never a loose metaphor. Wire that mechanism into a variant and test it head-to-head against the native approach.

| Source field | Concrete mechanism to import | Native habit it replaces |
|---|---|---|
| Aviation | Pre-flight challenge-response checklist with abort gates | Passive status notes |
| Compilers | Type invariants and illegal-state unrepresentability | Runtime defensive checks |
| Games | Zero-manual onboarding via a tiny safe sandbox | Long setup wizards |
| Architecture | Sightline wayfinding and progressive spatial landmarks | Deep nested menus |
| Biology | Negative feedback loops with strict saturation caps | Unbounded retry loops |

### Morphological Grid

1. Pick 2 or 3 orthogonal axes that shape the problem (for example: entry path, proof model, and layout density).
2. Lay out 2 or 3 sharp choices per axis in a compact 2x2 or 3x3 grid.
3. Combine distant cells that rarely meet in the same product. Prune incoherent pairs before building.

## Engine 4: Adversarial pre-mortem and multi-lens council

Credits: Gary Klein's pre-mortem method and multi-perspective review councils.

### 60-Second Hostile Pre-Mortem

Before locking the merged winner in Step 4, run one fast pre-mortem:

> Assume this shipped today and failed badly in 6 months. Name the top failures that killed it.

Turn the top 2 failure mechanisms into code fixes, wording changes, or explicit verification checks before delivery.

### 3-Lens Stakeholder Stress Test

Inspect top candidates through 3 orthogonal stakeholder lenses. Run them in separate clean passes or subagents when possible.

- **Skeptical buyer:** asks what proof holds up under scrutiny, and where the ROI fails.
- **Hostile maintainer:** asks what breaks at 3 a.m., and which assumption hides complexity.
- **Impatient first-time user:** quits after 15 seconds if the next move feels unclear.

Keep sharp disagreements visible instead of averaging them into polite consensus. Answer the sharpest objection directly, or name it as an honest weak point in Step 5.

## Trigger guide

| Symptom in Step 2 or Step 4 | Engine to run | Concrete output added |
|---|---|---|
| Variants feel safe or look alike | Engine 1 (Rule Inversion + Tail Filter) | At least 2 non-obvious (<10% likelihood) briefs |
| Stuck inside the literal request format | Engine 2 (Ladder + First-Principles Strip) | 1 invariant-driven variant from hard constraints |
| Local optimum on workflow or UI mechanics | Engine 3 (Mechanism Import + Grid) | 1 cross-domain hybrid tested head-to-head |
| Top candidate feels brittle before lock | Engine 4 (Pre-Mortem + 3-Lens Council) | Top 2 kill-risks mitigated or tested |
