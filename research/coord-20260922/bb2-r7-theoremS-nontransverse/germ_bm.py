# Braid of the quasi-homogeneous germs over the y-projection loop y = e^{i theta}, theta in [a, a+2pi].
# Strands: roots in x. Letters: adjacent swaps of real-part order; sign from imaginary parts
# (a global sign flip gives the mirror braid; the group is isomorphic). Output: GAP list of letters.
import cmath, math, sys
def strands(th, mode):
    y = cmath.exp(1j*th)
    if mode == 'cuspline':   # x*(y^2 - x^3): x=0 and x^3=y^2
        return [(0j, 'L')] + [(cmath.exp(1j*(2*th + 2*math.pi*k)/3), 'C') for k in range(3)]
    if mode == 'tacnode':    # x-projection of y(y-x^2) written with roles swapped: strands 0 and th-param^2
        x = cmath.exp(1j*th); return [(0j, 'C'), (x*x, 'D')]
def track(mode, a=0.1, N=20000):
    th = a; pts = strands(th, mode)
    order = sorted(range(len(pts)), key=lambda i: pts[i][0].real)
    word = []
    labels0 = [pts[i][1] for i in order]
    for s in range(1, N+1):
        th = a + 2*math.pi*s/N
        new = strands(th, mode)
        # strands move continuously; match by continuity is automatic since formula index is continuous
        cur = order[:]
        changed = True
        while changed:
            changed = False
            for j in range(len(cur)-1):
                p, q = new[cur[j]][0], new[cur[j+1]][0]
                if p.real > q.real:
                    # at the swap, sign: left strand passing below/above by imag parts
                    sgn = 1 if p.imag < q.imag else -1
                    word.append(sgn*(j+1)); cur[j], cur[j+1] = cur[j+1], cur[j]; changed = True
        order = cur
    return word, labels0, [new[i][1] for i in order]
mode = sys.argv[1]
w, lab0, lab1 = track(mode)
print("words := [%s];;" % str(w)); print("labels := %s;;" % str(lab0).replace("'", '"'))
print("# final labels", lab1)
