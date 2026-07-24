# Q1 formalization status

Q1 currently has **no Lean formalization**.

Its proof status comes from the complete paper arguments in `S2X.md`
and `PC1D.md`, followed by the internal adversarial review in
`reviews/InternalAudit.md`. The Python programs under `verification/`
provide exact finite falsification and certificate-regression gates;
they are computational evidence and do not establish the all-length
theorems.

Recorded zero-failure gates:

- S2X placement-complete exact certificates through length 5:
  1,893,888 cases;
- S2X formula coverage through length 6: 15,774,060 cases;
- PC1d exact certificates through length 5: 455,350 cases;
- PC1d formula coverage through length 6: 5,100,250 cases;
- PC1d independent state recurrence through length 6: 2,594,685 cases.

No placeholder theorem or `True`-valued marker is presented as a Q1
formalization.
