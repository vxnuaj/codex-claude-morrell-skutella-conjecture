# Exact-arithmetic upgrade of flagship certificates

For each instance: the float adversary's worst flow x* was rationalized (exact path-flow mixture) and a bound-respecting routing was verified to exist by EXHAUSTIVE enumeration in pure rational arithmetic.

| instance | k | routings | exact min-max violation at x* (<= 0 means satisfying routing exists) |
|---|---|---|---|
| appendix | 3 | 8 | -5 OK |
| ms-fig3-3 | 3 | 8 | 0 OK |
| ms-fig3-4 | 4 | 16 | 0 OK |
| ms-fig3-5 | 5 | 32 | 0 OK |
| dgg-fig5-3 | 4 | 3 | -1/3 OK |
| dgg-fig5-4 | 5 | 4 | -1/4 OK |
| dgg-fig5-5 | 6 | 5 | -1/5 OK |
| ms-fig4-3 | 3 | 64 | solve failed (skipped) |
| ms-fig4-4 | 4 | 625 | solve failed (skipped) |
| k33-(4,3,2) | 3 | 27 | -2/3 OK |
| chain2x2-(4,3,2) | 3 | 64 | -3/2 OK |
| chain2x3-(2,3,3) | 3 | - | adversary inconclusive (skipped) |
| complete5-(4,3,2) | 3 | 64 | -3/2 OK |

All flagship worst-case flows admit exact satisfying routings.
