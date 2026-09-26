# Exact singularity census of Gamma = (p(t),q(t)): number of affine singular points, and
# whether every singular point other than the origin is an ordinary node (Hessian det != 0).
import sys
K = GF(1000003)
def census(pt, qt, label):
    R.<t,X,Y> = K[]
    F = (X - pt(t)).resultant(Y - qt(t), t)
    S.<x,y> = K[]
    F = S(F.subs({X:x, Y:y}))
    I = S.ideal([F, F.derivative(x), F.derivative(y)])
    npts = I.radical().vector_space_dimension()
    J = I.saturation(S.ideal([x,y]))[0]              # singular points off the origin
    nodes = J.radical().vector_space_dimension()
    H = F.derivative(x,2)*F.derivative(y,2) - F.derivative(x,y)^2
    bad = (J + S.ideal([H])).radical().vector_space_dimension()   # degenerate (non-A1) points off origin
    print(label, 'sing pts', npts, 'off-origin', nodes, 'non-A1 off-origin', bad)
d = int(sys.argv[1]); a = K(sys.argv[2]); b = K(sys.argv[3])
census(lambda t: t^d*(t+a), lambda t: t^(d+1)*(t+b), 'P_%d a=%s b=%s'%(d,a,b))
census(lambda t: t^(d+1), lambda t: t^d*(t^2+1), 'Q_%d'%d)
aa = K((d+1)^2); bb = K(d*(d+2))
census(lambda t: t^d*(t+aa), lambda t: t^(d+1)*(t+bb), 'P_%d graph-dual ratio'%d)
