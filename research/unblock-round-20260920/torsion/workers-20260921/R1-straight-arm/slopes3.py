# slopes3.py TAG [TAG...] -- n = 3 only: slopes (W2's psl3.py, B_3 -> SL(2,Z)) of every factor of a straight-arm
# basis, in argument order, with the cusp/node label; pairwise dets between the two cusp slopes and between every
# node slope and each cusp slope.  Tests the prediction "every node slope is a Farey neighbour of both cusp slopes".
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "R1-clean-chain"))
import psl3
from sa_chain import load
for tag in sys.argv[1:]:
    d = load(tag)
    if d["n"] != 3:
        print(tag, "n != 3"); continue
    fac = []
    for w in d["words"]:
        M = psl3.braid_mat(w); sk = psl3.slope_of(M)
        fac.append(sk)
    cusps = [v for (v, k) in fac if k == 3]; nodes = [v for (v, k) in fac if k == 2]
    dc = psl3.det(cusps[0], cusps[1]) if len(cusps) == 2 else None
    dn = [(psl3.det(b, cusps[0]), psl3.det(b, cusps[1])) for b in nodes]
    ok = all(abs(x) == 1 and abs(y) == 1 for x, y in dn)
    print(f"{tag}: factors={[ (v,k) for v,k in fac]}  det(cusps)={dc}  node dets vs cusps={dn}  all-Farey={ok}")
