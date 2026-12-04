"""Apply the reference repair."""
import pathlib, sys

target = pathlib.Path(sys.argv[1]) / "moves" / "de.py"
s = target.read_text()
good = "self.g0 = 2.38 / np.sqrt(2 * ndim)"
bad = "self.g0 = 2.38 / (2 * ndim)"
if good in s:
    sys.exit("already healthy")
if bad not in s:
    sys.exit("defective line not found")
target.write_text(s.replace(bad, good, 1))
print("repaired:", good)
