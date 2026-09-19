# Extra checks for the toric node: (C) opposite-chart local multiplicity
# independent of resultant valuation; (D) lambda=0 necessity/sharpness probe.
import sys

def local_mult_opposite(a,b,k,r):
    R = singular.ring(0, '(y,s)', 'ds')
    M = a*r; N = (k+b)*r
    Q = "y^%d - s^%d" % (b, a)
    Fop = "%d*y^%d*(%s)^%d*(%d*y^%d - %d*s^%d)" % (r, k*r-1, Q, r-1, k+b, b, k, a)
    Gop = "%d*y^%d*(%s)^%d + s^%d" % (M, k*r+b, Q, r-1, M-1)
    I = singular.ideal([Fop, Gop])
    Istd = I.std()
    vd = int(singular.eval("vdim(%s)" % Istd.name()))
    return vd, (M-1)*(N-1)

for (a,b,k,r) in [(2,1,2,2), (2,9,10,2), (3,5,2,3)]:
    print("opposite", (a,b,k,r), local_mult_opposite(a,b,k,r))
    sys.stdout.flush()

def global_dim_ncrit_lambda0(a,b,k,r):
    R = singular.ring(0, '(x,y)', 'dp')
    H = "y^%d*(x^%d*y^%d - 1)" % (k, a, b)
    P = "(%s)^%d + 0*x" % (H, r)
    Px = singular.eval("diff(%s, x)" % P)
    Py = singular.eval("diff(%s, y)" % P)
    I = singular.ideal([Px, Py])
    Istd = I.std()
    dim = int(singular.eval("dim(%s)" % Istd.name()))
    return dim

for (a,b,k,r) in [(2,1,2,2), (2,9,10,2)]:
    print("lambda=0 ideal dim (0=isolated pts still,>0=positive-dim locus)", (a,b,k,r), global_dim_ncrit_lambda0(a,b,k,r))
    sys.stdout.flush()
