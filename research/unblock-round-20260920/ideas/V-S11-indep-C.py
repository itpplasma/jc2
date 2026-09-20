# Adversarial probe: is d_F,d_G target-independent OFF resonance?
import sympy as sp
x,y = sp.symbols('x y')
def pot(P,Q,r,s):
    A = sp.expand(r*sp.diff(Q,y)*P - s*sp.diff(P,y)*Q)
    B = sp.expand(s*sp.diff(P,x)*Q - r*sp.diff(Q,x)*P)
    S = sp.integrate(-B,x); S = sp.expand(S+sp.integrate(sp.expand(A-(r+s)*x-sp.diff(S,y)),y))
    return sp.expand(sp.diff(S,x)), sp.expand(sp.diff(S,y)+(r+s)*x)
pairs = {
 "fresh  P=x+(y+x^2)^3, Q=y+x^2 (a=6,b=2)": (sp.expand(x+(y+x**2)**3), sp.expand(y+x**2)),
 "packet P=x+y^2, Q=y+(x+y^2)^2 (a=2,b=4)": (sp.expand(x+y**2), sp.expand(y+(x+y**2)**2)),
 "shear  P=x, Q=y+x^3 (a=1,b=3)":            (x, sp.expand(y+x**3)),
}
for name,(P,Q) in pairs.items():
    a=sp.Poly(P,x,y).total_degree(); b=sp.Poly(Q,x,y).total_degree()
    print(name, " a,b =",a,b, " J =", sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)))
    for (r,s) in [(2,3),(1,1),(3,7)]:
        row=[]
        for (a0,b0) in [(0,0),(sp.Rational(1,3),2),(5,-1)]:
            F,G = pot(sp.expand(P-a0),sp.expand(Q-b0),r,s)
            row.append((sp.Poly(F,x,y).total_degree(), sp.Poly(G,x,y).total_degree()))
        print(f"   r={r},s={s} resonant(r*b==s*a)={r*b==s*a}  (dF,dG) at t=(0,0),(1/3,2),(5,-1): {row}",
              " TARGET-DEPENDENT!" if len(set(row))>1 else "")
