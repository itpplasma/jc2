# Independent re-derivation of Lemmas A,B,C,D of P-S11-B0-bezout.md.
# No code imported from the packet.  sympy, exact QQ / symbolic coefficients.
import sympy as sp
x, y, r, s = sp.symbols('x y r s')

def eigenfield(P, Q, r, s):
    A = r*sp.diff(Q,y)*P - s*sp.diff(P,y)*Q
    B = s*sp.diff(P,x)*Q - r*sp.diff(Q,x)*P
    return sp.expand(A), sp.expand(B)

def J(P,Q): return sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))

print("sympy", sp.__version__)
# --- 1. Lemma A as a UNIVERSAL polynomial identity (generic coefficients, J not assumed) ---
cs = sp.symbols('a0:10'); ds = sp.symbols('b0:10')
mon = [1,x,y,x**2,x*y,y**2,x**3,x**2*y,x*y**2,y**3]
Pg = sum(c*m for c,m in zip(cs,mon)); Qg = sum(d*m for d,m in zip(ds,mon))
A,B = eigenfield(Pg,Qg,r,s); Jg = J(Pg,Qg)
print("LemA universal  X(P) - r*P*J   =", sp.simplify(sp.expand(A*sp.diff(Pg,x)+B*sp.diff(Pg,y) - r*Pg*Jg)))
print("LemA universal  X(Q) - s*Q*J   =", sp.simplify(sp.expand(A*sp.diff(Qg,x)+B*sp.diff(Qg,y) - s*Qg*Jg)))
print("LemA universal  divX - (r+s)*J =", sp.simplify(sp.expand(sp.diff(A,x)+sp.diff(B,y) - (r+s)*Jg)))
# --- 2. Lemma C matrix identity, universal ---
M = sp.Matrix([[r*sp.diff(Qg,y), -s*sp.diff(Pg,y)],[-r*sp.diff(Qg,x), s*sp.diff(Pg,x)]])
v = M*sp.Matrix([Pg,Qg])
print("LemC universal  M*(P,Q)^T - (A,B)^T =", sp.simplify(sp.expand(v[0]-A)), sp.simplify(sp.expand(v[1]-B)))
print("LemC universal  det M - r*s*J       =", sp.simplify(sp.expand(M.det() - r*s*Jg)))
