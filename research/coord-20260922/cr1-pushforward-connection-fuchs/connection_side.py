# Connection side (sympy): canonical flat connection on pi_*O_Y for two finite controls
# Y = A^2 = C[u,v][z]/(R) (free basis 1..z^(mu-1)).  Checks: tr M_u = (1/2) d_u log disc,
# residue eigenvalues along each branch curve at a rational point, and on fixed rational
# lines u=al*t+be, v=ga*t+de: T_fin = (1/2) deg_t disc (normal lattice = monic basis there,
# smoothness of the line section checked).  Prints T_fin per line; genus side is fuchs_sage.sage.
import sympy as sp
z,u,v,t,eps=sp.symbols('z u v t eps')
LINES=[(sp.Rational(3,7),sp.Rational(-2,5),sp.Rational(5,11),sp.Rational(1,3)),
       (sp.Rational(-4,9),sp.Rational(7,2),sp.Rational(2,13),sp.Rational(-6,5))]
def controls():
    yield 'fold', sp.Poly(z**3+v*z-u,z), [((2*sp.Integer(3)**3, -3*sp.Integer(3)**2),'cusp 4v^3+27u^2')]
    for m in range(2,7):
        yield 'pp m=%d'%m, sp.Poly(z**m-(u-v**2-v**3),z), [((sp.Rational(1,2)**2+sp.Rational(1,2)**3, sp.Rational(1,2)),'u=v^2+v^3')]
def conn_matrix(R):
    mu=R.degree(); K=sp.FractionField(sp.QQ.frac_field(u,v).get_ring(),) if False else None
    Rz=R.diff(z)
    # inverse of Rz modulo R over Q(u,v)
    s,tt,h=sp.gcdex(Rz.as_expr(),R.as_expr(),z)
    inv=sp.Poly(sp.cancel(s/h),z)
    dz=sp.rem(sp.expand(-R.as_expr().diff(u)*inv.as_expr()),R.as_expr(),z)   # d z/du in basis
    M=sp.zeros(mu,mu)
    for k in range(mu):
        img=sp.rem(sp.expand(k*z**max(k-1,0)*dz) if k>0 else sp.Integer(0),R.as_expr(),z)
        pc=sp.Poly(img,z)
        for j in range(mu):
            M[j,k]=sp.cancel(pc.coeff_monomial(z**j))
    return M
for name,R,pts in controls():
    mu=R.degree(); M=conn_matrix(R)
    disc=sp.discriminant(R.as_expr(),z)
    ok_tr=sp.simplify(M.trace()-sp.Rational(1,2)*sp.diff(disc,u)/disc)==0
    res=[]
    for (u0,v0),lab in pts:
        Rm=sp.Matrix(M).subs({u:u0+eps,v:v0})
        Res=(eps*Rm).applyfunc(lambda e: sp.limit(sp.cancel(e),eps,0))
        ev=sorted(Res.eigenvals(multiple=True))
        res.append((lab,ev))
    Tf=[]
    for (al,be,ga,de) in LINES:
        G=R.as_expr().subs({u:al*t+be,v:ga*t+de})
        smooth=sp.groebner([G,sp.diff(G,t),sp.diff(G,z)],z,t,order='grevlex').exprs==[1]
        dt=sp.Poly(sp.discriminant(G,z),t).degree()
        Tf.append((sp.Rational(dt,2),smooth))
    print(name,'mu=%d'%mu,'trace-identity',ok_tr,'residues',res,'T_fin per line',Tf)
