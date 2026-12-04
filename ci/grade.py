"""Grade the repaired emcee against a hidden clean reference.

The verifier never trusts the candidate's reported numbers: it re-runs the frozen
protocol twice, once against the candidate library and once against the clean
reference copy shipped in /tests/clean, and compares the two runs.
"""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

PROBE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "probe.py")
CLEAN = os.environ.get("CLEAN_LIB", "/tests/clean")
CANDIDATE = os.environ.get("CANDIDATE_LIB", "/app")

RTOL = 1e-6
ATOL = 1e-9


def run(lib, tag):
    fd, path = tempfile.mkstemp(suffix=f"-{tag}.json")
    os.close(fd)
    proc = subprocess.run(
        [sys.executable, PROBE, "--lib", lib, "--out", path],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"probe failed for {lib}: {proc.stderr[-900:]}")
    with open(path) as f:
        data = json.load(f)
    os.unlink(path)
    return data


def compare(name, got, exp):
    got = np.asarray(got, dtype=float)
    exp = np.asarray(exp, dtype=float)
    if got.shape != exp.shape:
        raise AssertionError(f"{name}: shape {got.shape} != {exp.shape}")
    if not np.allclose(got, exp, rtol=RTOL, atol=ATOL):
        raise AssertionError(
            f"{name}: got {got.tolist()} expected {exp.tolist()} "
            f"(max rel diff {np.max(np.abs(got - exp) / np.maximum(np.abs(exp), 1e-12)):.3e})"
        )


def main():
    reference = run(CLEAN, "ref")
    candidate = run(CANDIDATE, "cand")

    compare("mean", candidate["mean"], reference["mean"])
    compare("std", candidate["std"], reference["std"])
    compare(
        "acceptance_fraction",
        [candidate["acceptance_fraction"]],
        [reference["acceptance_fraction"]],
    )
    compare(
        "integrated_autocorr_time",
        candidate["integrated_autocorr_time"],
        reference["integrated_autocorr_time"],
    )

    for key in ("nwalkers", "ndim", "nsteps", "discard", "seed", "n_samples"):
        if candidate[key] != reference[key]:
            raise AssertionError(f"{key}: {candidate[key]} != {reference[key]}")

    print("checks: posterior-summary acceptance-fraction autocorrelation-time protocol-controls")
    print("all 4 checks passed")


if __name__ == "__main__":
    main()
