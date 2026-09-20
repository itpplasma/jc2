"""V-S10 independent check B: sweep b over a grid, compare deg_x R(b;.) with
the number of DISTINCT affine fibre points (computed by Groebner, independent of
R), and flag whether J vanishes at some fibre point.  T1(ii) predicts equality
exactly when J != 0 on the whole fibre (Keller hypothesis, used twice)."""
import sympy as sp, itertools
x, y, U, V = sp.symbols('x y U V')

def sig(P,Q,M):
    a,b,c,d = M; s={x:a*x+b*y, y:c*x+d*y}
    return sp.expand(P.subs(s,simultaneous=True)), sp.expand(Q.subs(s,simultaneous=True))

def Rpoly(P,Q):
    return sp.Poly(sp.expand(sp.resultant(sp.Poly(P-U,y), sp.Poly(Q-V,y), y)), x)

def fibre(P,Q,u0,v0):
    """distinct affine points of P=u0,Q=v0 via lex Groebner over QQbar."""
    f = sp.expand(P-u0); g = sp.expand(Q-v0)
    G = sp.groebner([f,g], x, y, order='lex')
    if 1 in [sp.simplify(e) for e in G.exprs]: return [], True
    if not G.is_zero_dimensional: return None, False
    pts = sp.solve([f,g],[x,y],dict=True)
    pts = [p for p in pts if x in p and y in p]
    uniq=[]
    for p in pts:
        key=(sp.nsimplify(sp.N(p[x],30)), sp.nsimplify(sp.N(p[y],30)))
        if all(abs(complex(sp.N(p[x]))-complex(sp.N(q[x])))>1e-12 or
               abs(complex(sp.N(p[y]))-complex(sp.N(q[y])))>1e-12 for q in uniq):
            uniq.append(p)
    return uniq, True

CASES = [("F_2",x,x*y**2+y,2), ("F_3",x,x*y**3+y,3), ("(x,y^2)",x,y**2,2),
         ("(x,y^3+xy)",x,y**3+x*y,3), ("(x,x^2y^3+2xy^2+y)",x,x**2*y**3+2*x*y**2+y,3)]
SIG=(1,2,3,7)
GRID=[sp.Integer(k) for k in (-2,-1,0,1,2)]
for nm,P,Q,mu in CASES:
    Ps,Qs = sig(P,Q,SIG); J = sp.expand(sp.diff(Ps,x)*sp.diff(Qs,y)-sp.diff(Ps,y)*sp.diff(Qs,x))
    R = Rpoly(Ps,Qs); N=R.degree(); R0=sp.expand(R.nth(N))
    bad=[]; rows=[]
    for u0,v0 in itertools.product(GRID,GRID):
        Rb = sp.Poly(sp.expand(R.as_expr().subs({U:u0,V:v0})), x)
        db = -1 if Rb.as_expr()==0 else Rb.degree()
        pts,ok = fibre(Ps,Qs,u0,v0)
        if pts is None: rows.append((u0,v0,db,'?','?')); continue
        n=len(pts)
        Jz = any(sp.simplify(J.subs(p))==0 for p in pts)
        agree = (db==n)
        if agree != (not Jz): bad.append((u0,v0,db,n,Jz))
        rows.append((u0,v0,db,n,Jz))
    print(f"{nm}: mu(pred N)={N} R0={sp.factor(R0)}")
    print("   (u,v, deg_xR(b), #fibre pts, J vanishes on fibre) for 25 grid pts:")
    print("   ", rows[:13]); print("   ", rows[13:])
    print(f"   MISMATCHES of 'deg=#pts  <=>  J nowhere 0 on fibre': {bad}")
