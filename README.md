# sle-emcee-repair-ci

Container evidence for an SLE-style *repair* task built on `dfm/emcee`
(pin `ff3dc94006167397e4ee2814fea9cb9532caeecc`, MIT).

The task ships an emcee checkout whose `DEMove.setup` uses `2.38 / (2 * ndim)`
instead of `2.38 / np.sqrt(2 * ndim)`. Chains still run, so the defect is silent:
only the acceptance fraction and the integrated autocorrelation time betray it.

Grading does not trust self-reported numbers. It runs one frozen protocol twice
inside the image - once against the candidate library, once against a hidden
clean copy - and requires the posterior summary, acceptance fraction,
autocorrelation time and protocol control fields to match.

`Actions` builds both variants, grades them, and asserts the verdicts are
opposite. Result is committed to `ci-evidence/proof.txt`.
