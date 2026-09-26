# Calibration of oracle.py's link engine on known germs (reviewer, Opus).
# (i) fold cusp: S_3 on 3 sheets, transposition meridians over T(2,3): link S^3, H_1=0.
# (ii) reviewed SF/A6 PIN: 3-cycle meridians, 4 sheets, n=3 mod 6: H_1=Z/(2n/3).
# (iii) cyclic control: a=b=4-cycle is excluded by R_n unless trivial; a smooth branch
#       (n=1) with 4-cycle meridian gives the cyclic cover of an unknot: H_1=0.
from oracle import cycle_perm, relmatrix, h1, alt, comp
a = cycle_perm((0, 1), 3); b = cycle_perm((1, 2), 3)
print("fold T(2,3) S3:", [(n, h1(relmatrix(a, b, n), 3)) for n in (3,) if alt(a, b, n) == alt(b, a, n)])
a = cycle_perm((0, 1, 2), 4); found = []
import itertools
for c in itertools.permutations(range(4), 3):
    b = cycle_perm(c, 4)
    for n in range(3, 40, 2):
        if b != a and alt(a, b, n) == alt(b, a, n):
            found.append((n, h1(relmatrix(a, b, n), 4)))
print("A4 4-sheet 3-cycles:", sorted(set(found)))
a = cycle_perm((0, 1, 2, 3), 4)
print("smooth branch n=1, 4-cycle:", h1(relmatrix(a, a, 1), 4))
