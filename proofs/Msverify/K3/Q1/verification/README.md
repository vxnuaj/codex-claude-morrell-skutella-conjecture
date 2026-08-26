# Q1 exact verification

These programs preserve the exact finite falsifiers, certificate
reconstruction, state recurrences, and earlier dual-discovery tools
used by the Q1 proof program.

The principal reproducible gates are:

```sh
uv run python proofs/Msverify/K3/Q1/verification/ordered_twoledger.py 5
uv run python proofs/Msverify/K3/Q1/verification/ordered_twoledger.py 6 formula
uv run python proofs/Msverify/K3/Q1/verification/pc1d_coverage.py 5
uv run python proofs/Msverify/K3/Q1/verification/pc1d_coverage.py 6 formula
uv run python proofs/Msverify/K3/Q1/verification/pc1d_states.py 6
```

For runners with short per-process limits, either formula gate can be
partitioned by appending `SHARD_INDEX SHARD_COUNT`; for example, the
twelve commands ending in `0 12` through `11 12` form a disjoint,
exhaustive partition of the same word domain.  Sum their reported case
counts and require zero uncovered in every shard.

The commands without `formula` reconstruct the exact Farkas
certificate and check every column. The `formula` commands perform the
larger placement-complete coverage enumeration only; they do **not**
reconstruct or check the Farkas columns. Their valid reported conclusion
is therefore “zero uncovered,” not “zero column failures.”

Replay completed 2026-07-25:

| Gate | Cases | Result |
|---|---:|---|
| S2X, exact columns through length 5 | 1,893,888 | zero uncovered; zero formula and column failures |
| S2X, coverage formula through length 6 | 15,774,060 | zero uncovered; columns not evaluated |
| PC1(d), exact columns through length 5 | 455,350 | zero uncovered; zero formula and column failures |
| PC1(d), coverage formula through length 6 | 5,100,250 | zero uncovered; columns not evaluated |
| PC1(d), independent state recurrence through length 6 | 2,594,685 | zero invariant failures |

Every finite result is computational evidence, not a proof of the
all-length statement.
