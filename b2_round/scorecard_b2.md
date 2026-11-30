# Batch 2 (b2) — scorecard, Nov 26–29 2026

Kit: claude/b2/* (repo b2_round/). Predictions committed 6cb5c21 (Nov 27 10:51 UTC).

## Deviations
1. **Pre-registration timing:** predictions were committed after prep and the four stage-1 smoke tests had run
   (smoke done 05:55–06:00 UTC, commit 10:51 UTC). T1, T3, T4 (does each toolchain run stage 1) are therefore
   *observed*, not pre-registered. Nothing else had started; all other predictions are pre-registered.
2. **Lost controllers:** all six group-1 controller pods disappeared during their links (pods gone, logs
   unretrievable; most likely a lost node). The stage Jobs ran to completion on their own. The controller was changed
   (restart on a lost pod; `--adopt` follows existing stage Jobs) and the six designs were recovered with
   `./launch.sh <d> --adopt`; no stage was rerun. Commit after 6cb5c21; no build setting changed.
3. **collect.sh** passed the design list with line breaks (fixed before collection).

## Per design

| design | HLS est. DSP / LUT / FF | HLS (min), stage-1 peak (GiB) | link (min), CPU | link peak anon / cgroup (GiB), at | routed WNS (ns) | clock (MHz) | outcome | card |
|---|---|---|---|---|---|---|---|---|
| wa-anomaly-r1024-p8-res | — | OOMKilled at 6 Gi (9 min) and at 16 Gi (35 min; anon 14.2) | — | — | — | — | **HLS did not finish** | — |
| wa-anomaly-r128-p2-res | 0 / 194,217 / 15,597 | 7.6, 2.73 | 267.8, Xeon Silver 4116 | 26.09 / 28.51, 15 min | 0.003 | 300.0 | built | bit-exact 0/0 |
| wa-automlp-r128-p16-lat | 7 / 29,569 / 19,766 | 3.3, 1.7 | 225.2, Xeon Gold 6338 | 25.63 / 28.14, 7 min | -1.471 | 208.1 | built | bit-exact 0/0 |
| wa-automlp-r1024-p2-res | 0 / 14,657 / 5,367 | 1.8, 1.59 | 96.1, Xeon Gold 6338 | 26.19 / 28.29, 7 min | 0.003 | 300.0 | built | bit-exact 0/0 |
| wa-cookie-r128-p16-lat | 28 / 134,540 / 90,148 | 6.5, 2.47 | 346.7, EPYC 7F72 24-Core | 30.45 / 40.0, 24 min | — | — | **routing failed** | — |
| wa-cookie-r1-p8-res | 5 / 92,950 / 28,201 | 4.4, 2.23 | 141.4, Xeon E5-2697 v3 | 26.21 / 29.12, 8 min | 0.0 | 300.0 | built | bit-exact 0/0 |
| wa-jet-r1024-p2-lat | 0 / 21,183 / 7,666 | 3.7, 1.63 | 140.2, Xeon E5-2697 v3 | 25.73 / 27.89, 9 min | 0.001 | 300.0 | built | bit-exact 0/0 |
| wa-jet-r1-p2-lat | 0 / 20,769 / 7,584 | 7.0, 1.67 | 269.3, Xeon Silver 4116 | 24.67 / 27.31, 15 min | 0.003 | 300.0 | built | bit-exact 0/0 |
| wa-particle-r128-p2-lat | 0 / 18,959 / 6,994 | 3.3, 1.69 | 89.8, Xeon Gold 6430 | 25.61 / 37.12, 5 min | 0.003 | 300.0 | built | bit-exact 0/0 |
| wa-particle-r1024-p2-res | 0 / 26,240 / 8,822 | 2.0, 1.89 | 146.8, Xeon E5-2697 v3 | 24.95 / 27.61, 34 min | -0.008 | 300.0 | built | bit-exact 0/0 |
| wa-quarks-r1024-p2-res | 0 / 13,998 / 5,589 | 1.7, 1.7 | 140.2, Xeon E5-2697 v3 | 25.61 / 28.05, 8 min | 0.001 | 300.0 | built | bit-exact 0/0 |
| wa-quarks-r128-p16-res | 3 / 15,640 / 11,477 | 5.0, 1.53 | 145.7, Xeon E5-2697 v3 | 25.62 / 28.01, 9 min | 0.003 | 300.0 | built | bit-exact 0/0 |
| hm-jet-r4-p16-res | 1066 / 56,981 / 66,823 | 6.4, 1.89 | 188.4, Xeon E5-2697 v3 | 29.12 / 31.56, 29 min | 0.003 | 300.0 | built | bit-exact 0/0 |
| hm-jet-r4-p16-lat | 1066 / 173,429 / 91,231 | 9.6, 2.55 | 645.6, Xeon E5-2697 v3 | 29.56 / 32.79, 31 min | — | — | **routing failed** | — |
| hm-wa-quarks-r1-p16-lat | 279 / 22,057 / 14,441 | 7.7, 1.54 | 94.5, Xeon Gold 6338 | 26.56 / 28.71, 7 min | 0.003 | 300.0 | built | bit-exact 0/0 |
| v23-jet-r4-p16-res | 1066 / 62,182 / 67,766 | 5.3, 1.73 | 184.2, Xeon E5-2698 v4 | 30.23 / 32.99, 27 min | 0.003 | 300.0 | built | bit-exact 0/0 |
| v23-jet-r4-p16-lat | 1066 / 176,814 / 91,868 | 13.9, 2.15 | 496.4, Xeon E5-2698 v4 | 28.26 / 29.72, 22 min | — | — | **routing failed** | — |
| v23-wa-quarks-r1-p16-lat | 279 / 23,297 / 15,599 | 4.1, 1.15 | 95.3, Xeon Gold 6430 | 25.6 / 40.0, 7 min | 0.003 | 300.0 | built | bit-exact 0/0 |
| v25-jet-r4-p16-res | 1066 / 56,998 / 64,132 | 3.6, 1.97 | 140.6, EPYC 7742 64-Core | 28.58 / 31.57, 9 min | -0.111 | 290.3 | built | bit-exact 0/0 |
| v25-jet-r4-p16-lat | 1066 / 173,210 / 91,207 | 4.0, 2.4 | 296.5, EPYC 7F72 24-Core | 31.6 / 35.25, 15 min | — | — | **routing failed** | — |
| v25-wa-quarks-r1-p16-lat | 279 / 22,048 / 14,366 | 1.4, 1.45 | 102.6, Xeon Gold 6338 | 26.07 / 28.39, 6 min | 0.003 | 300.0 | built | bit-exact 0/0 |
| u250-jet-r4-p16-res | 1066 / 56,981 / 66,823 | 3.4, 1.95 | 139.3, EPYC 7742 64-Core | 27.54 / 30.44, 15 min | 0.03 | — | built | no card stage |
| u250-big-r4-w8-res | 1834 / 79,183 / 83,527 | 7.8, 2.17 | 220.6, Xeon E5-2687W v3 | 32.15 / 35.34, 41 min | 0.009 | — | built | no card stage |
| u250-wa-quarks-r1-p16-lat | 279 / 22,057 / 14,441 | 2.0, 1.58 | 112.6, EPYC 7742 64-Core | 26.26 / 29.04, 26 min | 0.026 | — | built | no card stage |

Notes:
- U250 builds have no card stage; routed WNS ≥ 0 at 3.333 ns means they ship at 300 MHz.
- `wa-anomaly-r1024-p8-res` (Resource, RF 1,024 > layer input width 4, 8-bit): OOMKilled at 6 Gi after 9 min, rerun at
  16 Gi (pre-registered rule) OOMKilled after 35 min with 14.2 GiB anon at the last sample. Its 16-bit sibling
  (batch 1) needed 14.5 GiB and 6.1 h at 16 Gi, so HLS memory for this setting does not shrink with precision.
- Two links hit the 40 Gi cgroup limit with page cache (v23-wa-quarks, wa-cookie-r128-p16-lat) without OOM; process
  memory stayed ≤ 30.5 GiB.
- hls4ml main vs 8912ed2: HLS estimates identical for jet-r4-p16-res and wa-quarks; jet-r4-p16-lat differs slightly
  (LUT 173,429 vs 173,417; FF 91,231 vs 91,286). Vitis 2023.2 and 2025.2 give slightly different estimates
  (e.g. jet-r4-p16-res LUT 62,182 / 56,998 vs 56,981).
- Node load (/proc/loadavg) during links: mean 6–77; not related to link time (Spearman 0.14; 0.24 per core).

## Predictions

| id | prediction | verdict |
|---|---|---|
| B1 | every U55C link peaks at 24.5–32 GiB process memory | **held** (24.67–31.60 GiB, 21 links) |
| B2 | no successful link longer than 6.5 h | **held** (slowest success 269.3 min, Xeon Silver 4116) |
| B3 | every link with LUT estimate ≤ 165k routes | **failed**: wa-cookie-r128-p16-lat (LUT 134,540, FF 90,148; Latency, 16-bit, RF 128, a 512-input dense layer) failed routing. 23/24 such links in batch 2 routed |
| B4 | every card-tested bitstream bit-exact on all test and stress inputs | **held** (16/16: 10 random + 6 toolchain builds) |
| B5 | ≤ 2 of 12 random designs need the 16 Gi retry; none hits 12 h | **held** (1 retry; no stage 1 near 12 h) |
| B6 | slowest stage 1 of the 12 is one of the two anomaly designs | **held** (anomaly-r1024-p8 never finished; slowest finished: anomaly-r128-p2, 7.6 min) |
| B7 | every 2-bit design has DSP estimate ≤ 10 | **held** (all 7 two-bit designs: 0 DSPs) |
| B8 | no random design stopped by the gate | **held** |
| B9 | at most 1 of 12 random designs fails routing | **held** (1) |
| B10 | link time vs CPU-benchmark time Spearman ρ ≥ 0.5 (exploratory) | **held** (ρ = 0.74 over 19 built links) |
| T1 | hls4ml main runs unchanged | held (observed, see deviation 1) |
| T2 | hls4ml main gives the same outcomes | **held** (3/3) |
| T3 | Vitis 2023.2 runs unchanged | held (observed) |
| T4 | Vitis 2025.2 runs unchanged | held (observed) |
| T5 | same outcomes as 2024.2; jet-r4-p16-lat fails with every toolchain | **held** (9/9; clock 290.3 vs 300 MHz for jet-r4-p16-res on 2025.2) |
| T6 | toolchain links peak at 24.5–32 GiB | **held** (25.60–31.60) |
| U1 | all three U250 designs build | **held** (all at 300 MHz) |
| U2 | U250 peaks 24.5–32 GiB | **failed narrowly** (26.26, 27.54, **32.15**) |
| U3 | U250 peaks within ±7% of each other | **failed** (26.26–32.15: −8% / +12% of the mean) |
| U4 | U250 links 2.5–6.5 h | **failed** (1.9, 2.3, 3.7 h: faster than predicted) |

Tally: 16 held (3 of them observed, T1/T3/T4), 4 failed (B3, U2, U3, U4).

## What changes in the paper
1. **Random sample, 24 designs:** 22 built, all 22 bit-exact on the card (batch 1 12/12; batch 2 10/12, all 10
   bit-exact); 1 routing failure, 1 HLS that exceeded 16 GiB. Batch-2 clocks: 9 at 300 MHz, 1 at 208 MHz.
2. **The 165k LUT observation is broken** (B3): a 135k-LUT Latency design with a 512-input layer failed routing.
   Drop "165k is a safe side". What held is the structural rule: large dense Latency layers with 16-bit weights and
   RF > 1 fail routing — cookie has a 512-input layer. Routing failure stays bounded by a time limit, not predicted.
3. **Time limit, now pre-registered (B2):** no batch-2 success exceeded 269 min; 6.5 h still stops no success across
   all rounds (slowest 366 min). Recompute Fig. 4 with the 4 new failures (296.5, 346.7, 496.4, 645.6 min).
4. **Node speed:** a 10 s single-thread benchmark predicts link time (ρ = 0.74); node load does not (ρ = 0.14).
   Same design: jet-r4-p16-res 139–188 min, wa-quarks 95–113 min across nodes/toolchains.
5. **Toolchains:** hls4ml main, Vitis 2023.2, 2025.2: identical outcomes for all three designs, peaks in the band,
   bitstreams bit-exact; only clock moved (290 vs 300 MHz on 2025.2). "One Vitis release / one hls4ml commit" leaves
   threats to validity.
6. **Second platform (U250):** all built at 300 MHz; peaks 26.3–32.2 GiB, overlapping the U55C band but varying with
   the design (big model highest). Rephrase "set by the platform, not the model": the peak is dominated by the
   Vivado link of the platform and stays within ~25–33 GiB across two cards, four toolchains and all designs; larger
   designs peak up to ~6 GiB higher. 40 Gi held for every link.
7. **HLS memory:** RF ≫ layer width on the anomaly model needs > 14 GiB at 8 and 16 bits; the other 5 such designs in
   batch 2 needed < 2.8 GiB and < 8 min. Rule: give stage 1 a retry at a larger size and a time limit.
