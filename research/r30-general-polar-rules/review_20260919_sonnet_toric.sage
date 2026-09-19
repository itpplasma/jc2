# Independent recheck of R30_TORIC_PRIMARY_CRITICAL_DETERMINANT (note 09).
# Two independent methods, distinct from the note's own resultant-valuation
# and exponent-determinant arguments:
#  (A) I_primary = ord_s Res_X(F,G) recomputed as a LOCAL intersection
#      multiplicity of {F=0},{G=0} at (X,s)=(0,0) via Singular's local
#      standard basis (ordering 'ds') + vdim  -- no resultant elimination.
#  (B) N_crit recomputed as the GLOBAL vector-space dimension (vdim) of the
#      ideal (P_x,P_y) in QQ[x,y] via a global Groebner basis -- direct
#      point count, not the exponent-matrix/mixed-volume formula.
# Three (a,b,k,r) instances: the note's own worked example, the task's
# named replay, and one genuinely new lattice point not in the checker.

import sys

def local_mult_primary(a,b,k,r):
    R = singular.ring(0, '(X,s)', 'ds')
    L = a+b; D = a*r + (k+b)*r
    U = "X^%d - s^%d" % (a, L)
    F = "%d*X^%d*(%s)^%d + s^%d" % (a*r, a-1, U, r-1, D-1)
    G = "%d*(%s)^%d*(%d*X^%d - %d*s^%d)" % (r, U, r-1, k+b, a, k, L)
    I = singular.ideal([F, G])
    Istd = I.std()
    vd = int(singular.eval("vdim(%s)" % Istd.name()))
    return vd

def global_mult_ncrit(a,b,k,r,lam):
    R = singular.ring(0, '(x,y)', 'dp')
    H = "y^%d*(x^%d*y^%d - 1)" % (k, a, b)
    P = "(%s)^%d + %s*x" % (H, r, lam)
    Px = singular.eval("diff(%s, x)" % P)
    Py = singular.eval("diff(%s, y)" % P)
    I = singular.ideal([Px, Py])
    Istd = I.std()
    dim = int(singular.eval("dim(%s)" % Istd.name()))
    if dim != 0:
        return ("NOT_ZERODIM", dim)
    vd = int(singular.eval("vdim(%s)" % Istd.name()))
    return vd

cases = [(2,1,2,2), (2,9,10,2), (3,5,2,3)]
print("case  I_primary(local-vdim)  N_crit(global-vdim, lambda=1)  N_crit(global-vdim, lambda=7/3)")
for (a,b,k,r) in cases:
    Ip = local_mult_primary(a,b,k,r)
    Nc1 = global_mult_ncrit(a,b,k,r, "1")
    Nc2 = global_mult_ncrit(a,b,k,r, "7/3")
    print((a,b,k,r), Ip, Nc1, Nc2)
    sys.stdout.flush()
