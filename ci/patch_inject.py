"""Turn the healthy emcee checkout into the shipped (defective) checkout."""
import pathlib, sys

target = pathlib.Path(sys.argv[1]) / "moves" / "de.py"
s = target.read_text()
good = "self.g0 = 2.38 / np.sqrt(2 * ndim)"
bad = "self.g0 = 2.38 / (2 * ndim)"
if bad in s:
    sys.exit("already defective")
if good not in s:
    sys.exit("healthy line not found; upstream moved")
target.write_text(s.replace(good, bad, 1))
print("injected:", bad)
