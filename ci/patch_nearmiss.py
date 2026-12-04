"""Apply a plausible but wrong repair: sqrt(ndim) instead of sqrt(2 * ndim)."""
import pathlib, sys

target = pathlib.Path(sys.argv[1]) / "moves" / "de.py"
s = target.read_text()
bad = "self.g0 = 2.38 / (2 * ndim)"
near = "self.g0 = 2.38 / np.sqrt(ndim)"
if near in s:
    sys.exit("already near-miss")
if bad not in s:
    sys.exit("defective line not found")
target.write_text(s.replace(bad, near, 1))
print("near-miss:", near)
