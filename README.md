# Morell–Skutella Conjecture 1 research repository

This repository studies whether every fractional flow on a
single-source DAG admits an unsplittable flow whose load differs on
each arc by at most the largest demand.

Start here:

- [Problem statement](docs/PROBLEM.md)
- [Authoritative research status](docs/STATUS.md)
- [Live \(k=3\) proof checklist](REVIEW.md)
- [Target-rooted dependency graph](docs/DEPENDENCIES.md)
- [Selected \(k=3\) proof architecture](proofs/Msverify/K3/Live/README.md)
- [Certified Q1 / Lemma OM package](proofs/Msverify/K3/Q1/README.md)
- [Certified Q2-01--Q2-04 foundation](proofs/Msverify/K3/Q2/Proof.md)
- [Current Q2-09 handoff](research/K3/Q2/HANDOFF.md)
- [External theorem boundary](proofs/Msverify/ExternalInputs/README.md)
- [Stage 1 proof foundations](proofs/Msverify/Foundations/README.md)
- [Stage 2 established results](proofs/Msverify/EstablishedBounds/README.md)
- [Live roadmap](docs/ROADMAP.md)
- [Proof index](proofs/README.md)
- [Active research](research/K3/README.md)
- [Audit index](audits/README.md)
- [Comprehensive all-results audit](audits/all-results/README.md)
- [Historical archive](archive/README.md)
- [Computational experiments](experiments/README.md)
- [Zero-loss migration report](MIGRATION-REPORT.md)

The repository separates complete human-readable Markdown proofs, Lean
formalizations, computational verification, open research, and
historical attempts. Co-location never implies that Lean verifies an
entire paper proof; each proof package has an explicit correspondence
document.

Python commands use UV. Lean commands run from `proofs/`.
