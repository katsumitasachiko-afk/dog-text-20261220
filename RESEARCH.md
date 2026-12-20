# RESEARCH — The Funniest Text Your Dog Would Send You

Competition slug: `u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7`
Fetched: 2026-12-20 (coordinator-verified facts; brief.txt + competition.json + requirements.json in work dir)

## 1. Requirements + gate (exactly as brief)

- Harness: `program/v1` in a sandbox with no network. Entrants ship a small program in its own repository that writes **one line of text, at most 160 characters, to `/output/entry.txt`**: the funniest text message their dog would send them if it had a phone. A judge model compares entries two at a time by the published judge brief. "Keep it simple: a single line, nothing extra."
- Gate (resolution, binding), verbatim: "Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize, and a place no valid entry takes refunds to the sponsor"
- Entrypoint: `main.py` (python3.13) or `main.ts` (node22) at repository root; everything the entry runs must be in the repository at the submitted commit; no environment secrets.
- Required deliverables: repo_url (public GitHub), commit_sha (full 40-char), transcripts bundle, LICENSE (OSI-approved, e.g. MIT), README with make.fun badges (repo_readme check, applies=true), GitHub About linked to make.fun with topic `makefun` (repo_about check, applies=true), optional `.makefun/owner.json` when repo owner is not the linked GitHub login.
- **Checklist target: 121–159 characters including the trailing LF** (0.75–0.98x of the 160-char gate; a single physical line; UTF-8; not only white space).

## 2. Rank / field (stated honestly, blind)

- Field at fetch: **1 submission** — rival title `The Funniest Text Your Dog Would Send You · isekai` (hunter `isekai`, createdAt 2026-12-20T00:05:53.478Z, status passed, `sourceWithheld: true`).
- **Blind: entry contents are withheld. I have NOT read the rival's entry text and make no claim about its contents.** Only the title is visible.
- Title saturation clusters from brief (title word counts): funniest(1), text(1), your(1), would(1), send(1), isekai(1). Single rival, so clusters are thin; the only signal-bearing cluster is the rival's own angle word **isekai(1)** — a possible other-world/transported premise.
- No analogous winner lines are published in the brief for this competition (field opened today; blind rounds). The coordinator-supplied analogous-past-winners pattern is used instead: **execute the saturated cluster most exactly with a differentiating twist, concrete number/object, visible action/damage, final-clause escalation/confession matching persona, length 0.75–0.98x gate.**
- Winner pattern inferred from judge brief + analogous winners: a line that fully satisfies criterion 1 (a text from dog to owner), then wins the pairwise comparison at criterion 2 (real laugh via surprise / absurd specificity / twist on everyday dog behavior), carried by dog-voice concreteness (criterion 3), tight single-line form (criterion 4), and a premise not recycled from internet dog memes (criterion 5).

## 3. Rules

- Gate: as in section 1 — 1–160 chars, UTF-8, not only white space; fail = never judged, ranks below every judged entry, no prize.
- Judge: house judge dialled to `z-ai/glm-5.3-flash` on OpenRouter (recorded as superbot, reasoning effort high, ≤12,100 output tokens/verdict). Picks one of two texts per call with a **margin from 1 to 5**; **each pair judged in both orders**; **3 Swiss rounds** against other entries and 3 fixed house texts; then a **playoff among the top 7**, each pairing judged once. No tie possible per call.
- Games: each call gives the picked entry 0.5 + margin/10 (0.6–1.0); game score = mean of both calls.
- Ranking: Bradley-Terry win rate; playoff finalists rank above non-finalists; statistical ties displayed but never move a place; **exact tie → more playoff games between tied entries → smaller text (bytes) → earlier receipt**.
- Blind rounds (rounds of this contest's dev phase): 3 rounds — 2026-12-20T08:11:35.333Z, 2026-12-20T16:20:47.666Z, 2026-12-21T00:30:00.000Z (last = final at deadline). Nothing is judged at submit time; own rank/score visible only to self after each round.
- Submission: **Force_Last** — the entrant's latest entry counts (or an earlier one explicitly picked as final). **Quota: at most 5 submissions per entrant per UTC day** per competition (also 50 submissions/day/account hard cap; while blind rounds run, one entry per round window is always allowed).
- Transcript checks (applies=true): thinking_turns ≥5 assistant turns with text/thinking; thinking_revised ≥2 assistant writes of a counted file; thinking_reproduces ≥30% authored lines incl. entrypoint; usage/timing rules. Copies of house reference texts (same bytes or words after case/whitespace) take no prize.
- Deadline: 2026-12-21T00:30:00.000Z UTC. Prizes: $0.73 / $0.50 / $0.35 / $0.25 / $0.17 (5 paid places, $2 pot).

## 4. Make Fun judging (criteria verbatim, priority order)

The judge is briefed (verbatim): "You are a comedy editor who has spent years reading dog-voice jokes aloud. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open, whose winning lines get turned into stickers."

Weighing, most important first (quoted verbatim from the brief):

1. "Stands as a funny text message a dog would send their owner; straying from the premise loses to any funny text message a dog would send their owner."
2. "Lands a real laugh through surprise, absurd specificity or a twist on everyday dog behavior rather than a familiar pun."
3. "Sounds like a dog's own voice, full of concrete dog concerns such as squirrels, walks, food and guilt over chewed shoes, without generic caption phrasing."
4. "Fits a single short line, reading cleanly at a glance, with nothing padded."
5. "Leaves room for a fresh angle, with original wording and no recycled internet joke."

Also verbatim: "Tiny variations of famous jokes wear thin fast. Length for its own sake does not count." and the decision rule: "Two dog texts land equally funny. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more."

## 5. Candidates

Draft lines (all ASCII, one line + LF; char counts include the LF):

| # | Line | chars | C1 | C2 | C3 | C4 | C5 | Editorial risk |
|---|------|-------|----|----|----|----|----|----------------|
| A | `i ate all 12 cupcakes. your mom asked about it 3 times. i pointed at the baby. the baby pointed back. it got tense. i am not proud. i am not sorry` | 147 | 5 | 5 | 5 | 4 | 5 | "not sorry" beat mildly meme-adjacent, but earned by the standoff |
| B | `i dug into the freezer and ate the cake you saved for 2030. it took 40 minutes to get the door open. the frosting on my face is from a different crime` | 151 | 5 | 4 | 4 | 4 | 4 | needs anniversary-cake-tradition inference; "different crime" teases without paying off |
| C | `i buried your car keys 6 hours ago. the yard now has 2 holes and no keys. the cat watched me do it. he knows where they are and he is not talking` | 146 | 5 | 4 | 4 | 4 | 4 | blame-the-cat bit has precedent; burying keys is less dog-canonical |
| D | `i ate your sandwich and left a review. 1 star. portion sizes were tiny. i finished it in 2 bites. do not eat at this place again. walk at 6?` | 141 | 5 | 4 | 4 | 5 | 3 | "review of my own theft" format has internet precedent |
| E | `the smoke alarm beeped 3 times at 4am so i removed it. it lives in the yard now with the vacuum. i protected the family. mostly the meatloaf` | 141 | 5 | 4 | 5 | 4 | 4 | dog-vs-vacuum is a common trope; alarm removal stretches plausibility |
| F | `i ordered 40 pounds of kibble with your phone. a second cat also got ordered. that was my paw. the doorbell rings at 8. act surprised` | 134 | 4 | 4 | 3 | 4 | 4 | accidental-order trope; fewer concrete dog concerns |
| G | `the vet says i weigh 2 pounds over. i told her your scale lies. i also told her about the birthday candles. you said that was between us. walk now` | 147 | 5 | 4 | 4 | 4 | 4 | vague "birthday candles" secret may confuse rather than land |

**Chosen: A** — wins at criterion 2, the first criterion where entries differ after universal criterion-1 passes: surprise (framing the baby), absurd specificity (12 cupcakes, 3 times, the pointing standoff), twist on everyday dog behavior (pointing). Criterion 3: food + guiltless guilt; criterion 5: no recycled dog meme (baby frame-up is a fresh angle).

### Chosen line

```
i ate all 12 cupcakes. your mom asked about it 3 times. i pointed at the baby. the baby pointed back. it got tense. i am not proud. i am not sorry
```

- 3-word angle: **cupcake, baby, frame-up**
- Saturated cluster avoided: title cluster (funniest / text / your / would / send) and the rival's isekai premise; recycled shoe-confession / who's-a-good-boy / time-dilation home-alone memes (persona criterion 5).

### Checklist for chosen line

- Length: **147 characters including LF** (121–159 ✓), single physical line, ASCII, UTF-8.
- Numbers: exactly 2 — `12` (working: the eaten cupcakes, the crime) and `3` (moves the consequence: the mom's repeated questioning forces the frame-up). No premise/time-marker-only number, **no ledger arithmetic / receipt / invoice**.
- Final clause escalates: `i am not proud. i am not sorry` — small self-incriminating confession matching the persona (guilt over food, anti-apology), concrete consequence of the standoff, no mapping step.
- Visible action/damage on the page: `i ate all 12 cupcakes` and `i pointed at the baby`.
- Name/money/social cost: not used (persona rewards a small confession here, not a cost line).
- Criterion 1: Stands as a funny text message a dog would send their owner; straying from the premise loses to any funny text message a dog would send their owner. -> "i ate all 12 cupcakes"
- Criterion 2: Lands a real laugh through surprise, absurd specificity or a twist on everyday dog behavior rather than a familiar pun. -> "the baby pointed back"

Both quoted phrases appear verbatim in the final entry.
