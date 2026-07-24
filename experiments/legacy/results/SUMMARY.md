# Campaign summary

| log | outcomes | vard runs | max t* | at |
|---|---|---|---|---|
| bigadv-long-s41.jsonl | {'inconclusive': 12} | 0 | n/a |  |
| bigadv-long-s42.jsonl | {'inconclusive': 12} | 0 | n/a |  |
| bigadv-long-s43.jsonl | {'inconclusive': 12} | 0 | n/a |  |
| bigadv-long-s44.jsonl | {'inconclusive': 12} | 0 | n/a |  |
| bigadv-long-s45.jsonl | {'inconclusive': 12} | 0 | n/a |  |
| bigadv-long-s46.jsonl | {'inconclusive': 11} | 0 | n/a |  |
| bigadv-med-s51.jsonl | {'holds': 63, 'inconclusive': 3, 'done': 1} | 0 | 1e-07 | big-s51-0 |
| bigadv-med-s52.jsonl | {'holds': 57, 'inconclusive': 4, 'done': 1} | 0 | 1e-07 | big-s52-4 |
| log-k2-retry.jsonl | {'holds': 178, 'inconclusive': 5} | 122 | 2.76e-14 | k2-s21-204 |
| log-k2.jsonl | {'holds': 504, 'inconclusive': 96} | 400 | 2.22e-14 | k2-s21-153 |
| log-k3f-retry.jsonl | {'holds': 5, 'inconclusive': 6} | 0 | -0 | k3f-s31-129 |
| log-k3f.jsonl | {'holds': 389, 'inconclusive': 11} | 0 | 4.35e-14 | k3f-s31-206 |
| log-litzoo-old.jsonl | {'holds': 52, 'inconclusive': 5} | 45 | 1.36e-14 | ms-fig4-3-dunit |
| log-litzoo.jsonl | {'holds': 53, 'inconclusive': 14} | 53 | 2.68e-14 | ms-fig4-3-dunit |
| log-pb11.jsonl | {'holds': 28, 'inconclusive': 53} | 0 | 3.46e-14 | pb-s11-43 |
| log-rand1-retry.jsonl | {'inconclusive': 13, 'holds': 15} | 0 | 1.54e-12 | rand-s1-333 |
| log-rand1.jsonl | {'holds': 372, 'inconclusive': 28} | 0 | 5.33e-14 | rand-s1-55 |
| log-rand2.jsonl | {'holds': 347, 'inconclusive': 54} | 0 | 3.33e-10 | rand-s2-45 |
| log-zoo.jsonl | {'holds': 43, 'inconclusive': 37} | 0 | 2.28e-13 | complete6-t[2, 4, 5]-d(3, 4, 4) |
| plog-k3f.jsonl | {'holds': 721, 'inconclusive': 31} | 0 | 1e-07 | pk3f-s32-7 |
| plog-litzoo.jsonl | {'holds': 93, 'inconclusive': 111} | 159 | 1e-07 | ms-fig3-4 |
| plog-pb.jsonl | {'holds': 40, 'inconclusive': 78} | 0 | 1e-07 | ppb-s11-49 |
| plog-pb2.jsonl | {'holds': 44, 'inconclusive': 49} | 0 | 1e-07 | ppb-s12-9 |
| plog-rand.jsonl | {'holds': 704, 'inconclusive': 62} | 0 | 1e-07 | prand-s3-39 |
| plog-retry.jsonl | {'inconclusive': 14, 'holds': 5} | 14 | 1e-07 | chain2x3-d(2, 3, 3) |
| plog-retry2.jsonl | {'holds': 18, 'inconclusive': 41} | 0 | 1e-07 | pk3f-s32-244 |
| plog-smoketest.jsonl | {'holds': 37, 'inconclusive': 3} | 0 | 1e-07 | prand-s777-13 |
| plog-zoo.jsonl | {'holds': 69, 'inconclusive': 68} | 0 | 1e-07 | complete5-t[2, 3, 4]-d(2, 3, 5) |

Totals: {'inconclusive': 857, 'holds': 3837, 'done': 2}

Unique instances with fixed-demand certificate (holds): 3109; never-resolved (certification gaps): 496
Instances additionally certified in >=1 variable-demand mode: 223

Counterexample files: NONE

Act II instruments (see archive/failed-proof-attempts/NOTES-H1.md): 40,300+ potential-descent trials (0 violating strict termini on short/medium graphs); 454 exact weak-local-min violation certificates (all plateau); 141 robust long-graph local-search failures (plus 28 margin-STRICT ones, h1lp3), every one verified to still admit a satisfying routing; flagship worst-case flows exactly verified (exact-upgrade.md).

`holds` = numeric certificate that Conjecture 1 holds for ALL fractional flows on the instance (t* <= 0). A positive max t* would be a counterexample candidate; none occurred (t* = 0 = tight instances only).

## Results-file inventory: the 2026-07-23 k=3 session (see HANDOFF §0)

All flows in these files are persisted as EXACT path weights or exact
flow vectors (RNG-replay-free). Loaded test sets marked (L).

- sstar-smoke/-s211/-s212/-s213.jsonl (L): the 204 S*-infeasible
  flows + per-P3 Hoffman cut data (the primary loaded corpus).
- astress-s511/-s512, astress-L521/-L522.jsonl (L): the extreme-regime
  (m=1, rho2=e3-1) refutation flows for (alpha'-a)/SL-2R/SL-2R''.
- sl2-*, sl2R-*, sl2RR-*, sl2X-*, sl2P-*.jsonl: SL-2 falsifier family
  records (SL-2 survived everywhere; R/R'' refuted — historical).
- alpha-fails.jsonl (empty = no per-cut failures on standard corpus),
  t6-*, t6z-*.jsonl: construction-pipeline records (all grade A).
- pocket-*, pocket2-*, pocket3.jsonl: targeted-adversary runs
  (all grade A; 630 + 384 engineered flows).
- t3d-*.jsonl, t3dL-*.jsonl: direct T3-statement IP decisions
  (1,647 small + 240 long; all feasible, witnesses exact-verified).
- t3gap-s971/-s972/-s973.jsonl: LP/IP threshold scans. t3gap-s972
  contains the 3 ABOVE-NATIVE gap witnesses (control set for any
  future no-gap argument — a correct proof must fail exactly there).
- t3vert-s981.jsonl: vertex-integrality probe records.

Older files (bigadv, log-*, plog-*, descend, h1lp, evolve, a0/a1,
c4direct, t1, t5) are the 2026-07-22 campaigns tallied above.

## Session-5 additions (2026-07-23 late)

- nu2-deficit2-cert.jsonl: exact ordered-model deficit-2 certificate
  for the nu-system (PC2), demands (9,8,5), ferry word — the Q2.1
  falsify-first gate firing (nu2.py found 1,653 hits / 2.3M LPs).
- nu3-deficit2-flow.jsonl: FLOW-LEVEL realization (instance
  nu3-ferry): exact v0(S)=2 cut via audited window/nlo primitives,
  exhaustive over all cuts, control passed. REFUTES the PC2
  deficit-1 lemma (MANUSCRIPT §15 session-5 addendum). PC2 itself
  HOLDS on the instance (nu3b.py: 3/4 paths clear all cuts —
  multi-relief). The old "max deficit 1" empirics (102 flows) were a
  random-sweep artifact.
- dual-scan.jsonl: session-5 dual-pattern scan (572 violating words,
  2 parameter points, all infeasible; skeleton universal). The
  decoded rule was then verified WITHOUT LP as exact Farkas
  certificates: 1,144/1,144 (dual_verify.py; controls passed) —
  see MANUSCRIPT §17.1.
- (session-5 late) dichotomy gate: proofs/Msverify/K3/Q1/verification/dichotomy_gate.py —
  exhaustive words to len 6, full alphabet, 179,729 violating ×4
  params. T0∨T1∨T2 leaves 15,520 uncovered (all LP-infeasible; zero
  feasible violating words). T3 (pure-B, conservation-augmented)
  proved + verified 1,240/1,240. Two residual classes remain
  (MANUSCRIPT §17.2).
- (session-5 final block) COMPLETE gate coverage: the box-compensated
  window frame (MANUSCRIPT §17.3) certifies 718,916/718,916
  violating word/param pairs (all words len<=6, full alphabet, 4
  params) with exact rule-based Farkas certificates — zero
  uncovered, zero feasible violating words. Progression 131,968 →
  15,520 → 3,182 → 126 → 24 → 6 → 0 as templates T0–T5 + mode
  choices were derived.
- (round-8 correction) The pre-review length-7 gate omitted the
  master-span template and left four pairs uncovered, despite the
  earlier zero claim.  All four have exact master-span certificates.
  After adding `master_weights_all`, the repaired exact run checked
  1,582,030 violating words at four parameter points with zero
  uncovered.  This is finite computational evidence, not a proof of
  all-length coverage; see audits/2026-07-23/reviews/REVIEW-S17-ROUND8.md.
