# Audit verification programs

This directory contains the dated audit falsifiers, exact certificate
generators, and review harnesses. They use shared legacy experiment
modules from `experiments/legacy/code/` and preserve their outputs in
`experiments/legacy/results/`.

They are evidence and regression tools, not substitutes for the paper
proofs. Run individual programs from the repository root with
`uv run python audits/2026-07-23/verification/<program>.py`.
