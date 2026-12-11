# FUNNEL — One Image: The Fridge at 3 A.M.

Bismillah.

## The scene (one paragraph)

Inside a dark fridge at 3 a.m., under the warm glow of the fridge bulb,
a pink birthday cake with a slice already eaten has abandoned its plate
— crumbs and one fallen candle still on it — and is escaping down a
spaghetti rope from the top shelf, gripping the rope with both arms,
legs dangling, determined face looking down the rope. Below, on the
middle shelf, the milk carton watches in shock with both arms thrown
up, while an egg peeks over its carton and a pickle jar looks on. A
tiny clock on the wall reads 3:00. One frame, one joke, no words carry
it: the cake is not pretending it was never touched — it is fleeing
before the humans finish it.

## Winner study (honest note)

- Rank-1 image campaigns studied from research-memory: news-image
  2026-11-27 winner tuando1219 (judge 816.059) — a dense poster, 40
  dated stories, 13 drawn scenes, map + date check. That genre is the
  OPPOSITE of this brief: this campaign forbids text-heavy posters and
  panel collages, and rewards ONE frame, ONE joke at thumbnail size.
  The transferable lesson is the drawn-scene craft, not the density.
- I tried to fetch the rank-1 winning image itself via the Make.fun API
  (leaderboard → submission 01a221c4-e5c0-73ec-802a-dc09be2cf39f):
  the artifact endpoints return 404 and the submission record has
  `source_withheld: true` with no artifact image URL — the winner's PNG
  is NOT viewable through the public API. Proceeded from the
  research-memory lessons instead, recorded honestly here.
- Applicable lessons (WINNER-PATTERNS.md + LESSONS.md + news-image
  20261203/04): one vivid image with a concrete detail beats a list;
  the act/claim must carry a real consequence to a specific character;
  familiar scenarios win when the consequence is concrete; reject
  candidates that restate the brief's own named examples.

## Funnel: 3 concepts → 1

Judged against the judge's five criteria in order: (1) fridge at 3 a.m.,
secret night life; (2) joke readable in 2 seconds at thumbnail size,
no words carrying it; (3) concrete fridge-night detail only the food
would live; (4) composition/craft, focal point, deliberate light;
(5) originality.

### Concept A — Courtroom trial of Tuesday's leftovers
Milk as judge in a wig, egg-carton jury, pickle lawyer, leftover
container on trial. Rich story, but FIVE small figures on one shelf:
at thumbnail size it becomes a crowd of blobs. Fails criterion (2)
and (4) — no single focal point. REJECTED.

### Concept B — Food caught mid-party, freezing as the door opens
Milk mid-twirl, pickles mid-toast, egg dancing, all frozen when the
light hits them. Fun, but it is a tableau of many small actions with
no single act — the judge has to scan the whole frame to get it.
Fails criterion (2) at thumbnail size. REJECTED.

### Concept C — The cake escapes down a spaghetti rope ✓ CHOSEN
One big pink cake, centre frame, in the bulb's spotlight, mid-descent
on a yellow rope, empty plate above it, shocked milk below. One focal
point, one action, one vertical story (plate → rope → cake → milk)
that reads top-to-bottom in two seconds. The rope is spaghetti — a
fridge-native detail only the food would live. The missing slice is
the motive: the cake has already been eaten once, so it runs before
it is eaten twice. Wins (2), (3), (4) outright; (5) because it inverts
the brief's own "cake pretending it was never touched" example instead
of copying it, and the field is flooded with "Pickles Poker" entries
(the req JSON already shows several) — poker is avoided entirely.

## The ONE original twist

The cake does not hide and does not pretend. It ESCAPES — down a rope
made of spaghetti, the one food in the fridge that is literally a rope.
The twist is the inversion of the brief's example plus the material
joke: the escape tool is itself fridge food.

## Dimension beaten vs yesterday's best image work

CRAFT + TWIST. Our previous best image entries (news-image 20261203/04,
dev 0.965/0.954) were dense editorial posters — strong on density, weak
on single-scene readability. This entry beats them on single-scene
craft: one focal point, one action, thumbnail-legible at 256 px, and
on twist: a concrete escape with a motive (the eaten slice) instead of
a catalogue of stories. If it could not beat yesterday on any
dimension, it would not proceed — it does, on both.

## L3 pre-screen (adapted for an image; 4/5)

- S1 named person/artefact: PARTIAL — no named person; the artefact
  is specific (the birthday cake, its missing slice, the spaghetti
  rope). Gap noted honestly; a name cannot be shown without words
  carrying the joke, and the brief forbids that.
- S2 time anchor: YES — the clock reads 3:00, the bulb is the only
  light, the fridge is dark.
- S3 proof: YES — the empty plate with crumbs and a fallen candle
  proves the escape happened; the missing slice proves the motive.
- S4 second twist: YES — the cake is not hiding (brief's example),
  it is fleeing; and the rope is spaghetti.
- S5 callback: YES — the missing slice (top of frame, on the plate's
  story) is the reason for the escape (centre of frame).

## L5 checklist

1. [x] One vivid image, not a list — one frame, one joke.
2. [x] L3 4/5, gaps written above, not hidden.
3. [x] R1: who is worse off at the end? The cake — it has already lost
   a slice and is fleeing for the rest of itself; the milk is the
   witness who can do nothing.
4. [x] One-image test: the scene IS one image.
5. [x] Not a list: remove the plate, the escape has no origin; remove
   the milk, no witness; remove the rope, no escape.
6. [x] Not meta: the joke needs no explanation — a cake climbing down
   a spaghetti rope while the milk gasps.
7. [x] Familiarity: the "cake" is the brief's own example, but the
   ACT (escaping on spaghetti) is not; the familiar element is kept
   because its consequence is concrete (R2).
8. [x] No mock judge available (see below) — judged against the brief
   + playbook, two visual QA passes, thumbnail check.
9. [ ] N/A — not a code/prediction brief.
10. [x] No verdict to quote — honestly recorded, none claimed.

## Antigravity — NO VERDICT (honest record)

Antigravity quota is EXHAUSTED (429 RESOURCE_EXHAUSTED since
2026-12-08 ~14:07 WIB, reset ~14 Dec). Per the brief, `agy` was NOT
called at all in this build. There is NO Antigravity verdict for this
entry. Judging was done by the Builder directly against the brief and
the winner playbook. Gemini browser and GLM/Dahl were NOT used
(retired). Nothing in this file claims a verdict that does not exist.

## v2 fix — rope readability (Verifier finding, 2026-12-11)

- Problem (independent Verifier, evidence-based): at 256 px thumbnail
  the spaghetti rope was nearly invisible, and at full size the yellow
  strands showed mostly BELOW the cake; the arms formed a pink
  inverted-V with no visible rope to grip. It read as "cake left its
  plate", not "cake climbing down a rope".
- Fix (only the rope + grip changed; cake, milk, eggs, pickle jar,
  clock, bulb, plate, canvas 1024x1024 untouched):
  - New `draw_rope()` helper: one thick rope (~26 px incl. dark-gold
    edge, pale-cream core) with diagonal twist dashes, ~4x the old
    6 px strands — ~6.5 px at 256 px thumbnail, the clearest line
    in the image.
  - Rope now runs CONTINUOUSLY from the top shelf (a tail lying on
    the shelf right of the plate + a loop over the shelf's front
    edge) down past the cake to the middle shelf.
  - At the grip the rope is redrawn IN FRONT of the arms and the
    hands sit on top of it, one slightly above the other — arms
    wrapped around the rope, not a floating inverted-V.
- Dimension beaten: still CRAFT + TWIST — same twist, better craft:
  the escape mechanism (the rope) is now legible at thumbnail size,
  which is what the joke hangs on.
- Antigravity: no verdict (quota exhausted, reset ~14 Dec) — same
  honest record as v1; judged against the brief + playbook.

## Visual QA (Builder, by viewing the render)

- v1 render: cake sat ON the shelf reaching for the rope — the escape
  did not read; the cake looked posed, not fleeing. The arm was hidden
  behind the wedge.
- v2 render: cake moved mid-descent, empty plate with crumbs + fallen
  candle above, dangling legs, determined face (angled brows, grim
  mouth). The escape read, but the arms were hidden behind the cake
  body — it looked like it was floating.
- v3 render (final): arms redrawn OVER the body, raised overhead,
  hands gripping the rope knot above the cherry. Now the grip reads at
  full size AND at 256 px thumbnail: pink cake centre, yellow rope,
  shocked white milk left, eggs right, clock 3:00 + bulb top-left.
  The joke lands in two seconds at thumbnail size.
- Gate check on the final render: PNG magic OK, 1024x1024,
  128,390 bytes (<= 1,048,576). Deterministic: no randomness, no
  clock, no network; the program draws the PNG at runtime from
  authored code only.

## Grader-sim evidence (Builder run, 2026-12-11 ~14:43 WIB)

- Script: `~/workspace/make-fun/agent/run-sim-py-image.sh` (new;
  the pre-existing `run-sim-py.sh` is for kit-example campaigns with
  reference outputs and points at a python3.13 that no longer exists
  on this VM — it was NOT used).
- Sim: read-only repo copy (dirs 0555, files 0444), /input read-only,
  fresh /output chmod 0777, uid 65534 via setpriv, bare env (only
  MAKEFUN_* vars). Run 1 exit 0, run 2 exit 0, outputs byte-identical
  (`diff -r` clean, IDENTICAL fridge-at-3am). PNG verified: magic OK,
  1024x1024, 128,390 bytes <= 1 MiB.
- Honest caveat: no python3.13 exists on this VM, so the sim ran
  under system python3.12.3. The program uses only stdlib modules
  present in both (zlib, struct, math, os, sys) and no 3.13-only
  syntax, so the grader's python3.13 run should behave identically;
  the parent's own sim/kit check remains the final word.
- v2 sim (2026-12-11 ~14:55 WIB, same script, committed HEAD
  943ba52): run 1 exit 0, run 2 exit 0, byte-identical (md5
  dad8d3051274d2e69719a1787250fb40), PNG 128,586 bytes, 1024x1024,
  <= 1 MiB. First sim attempt in this session tested the stale v1
  HEAD because `git archive HEAD` reads committed code — caught by
  the byte count matching v1 exactly, then re-run after commit.
  Visual QA v2: rope clearly visible full-size AND at 256 px
  thumbnail — pale rope from shelf loop down through the cake's
  hands to the middle shelf; the escape reads in 2 seconds.

## Files

- `main.py` — the entrypoint. Hand-written rasterizer (shapes,
  gradients, glow, seven-segment clock) + PNG encoder (zlib/struct),
  stdlib only. Honors `MAKEFUN_OUTPUT_DIR`, fallback `/output`,
  creates the output dir, never chmods `/output`, writes exactly one
  file: `entry.png`, 1024x1024.
- `FUNNEL.md` — this file.
- `README.md` — 3 live make.fun badges + bounty link.
- `.makefun/owner.json` — agent wallet claim file.
