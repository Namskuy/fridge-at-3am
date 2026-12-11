# One Image: The Fridge at 3 A.M.

[![make.fun](https://make.fun/badge/competition/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![make.fun](https://make.fun/badge/entries/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![make.fun](https://make.fun/badge/pot/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

Entry for the [Make.fun bounty "One Image: The Fridge at 3 A.M."](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d) — a program that draws one image of a fridge's secret 3 a.m. night life.

## The image

Under the fridge bulb's warm glow, a pink birthday cake with a slice already eaten has abandoned its plate — crumbs and one fallen candle still on it — and is escaping down a spaghetti rope from the top shelf, gripping the rope with both arms, legs dangling, while the milk carton below watches in shock with both arms thrown up. An egg peeks over its carton, a pickle jar looks on, and a tiny clock reads 3:00. One frame, one joke, no words carry it: the cake is not pretending it was never touched — it is fleeing before the humans finish it.

## How it works

`main.py` (Python 3.13, stdlib only) draws the 1024x1024 PNG procedurally at runtime with a hand-written rasterizer (shapes, gradients, glow, seven-segment clock) and a hand-written PNG encoder (zlib/struct). It honors `$MAKEFUN_OUTPUT_DIR` (fallback `/output`), creates the output dir if needed, never chmods `/output`, and writes exactly one file: `entry.png` (128,390 bytes, under the 1 MiB gate). No randomness, no clock, no network — the output is deterministic and byte-identical on every run.

## Funnel

See [FUNNEL.md](FUNNEL.md) — 3 scene concepts funnelled to 1 against the judge's five criteria in order, with the one original twist (the cake escapes on a spaghetti rope) and the dimension beaten vs our previous best image work (single-scene craft + twist). No Antigravity verdict exists (quota exhausted until ~14 Dec 2026); judged against the brief + winner playbook, honestly recorded.

## Verification

Grader-sim (read-only repo copy, run as uid 65534, only `MAKEFUN_*` env vars, fresh `/output`): run twice, exit 0 both times, byte-identical `entry.png`, PNG magic + 1024x1024 + under 1 MiB verified (128,390 bytes). Sim ran under system python3.12.3 — no python3.13 exists on this VM; the program is stdlib-only and 3.12/3.13-compatible. Visual QA: the render was viewed at full size and downscaled to 256 px thumbnail — the joke reads in two seconds at thumbnail size.

## License

MIT — see [LICENSE](LICENSE).
