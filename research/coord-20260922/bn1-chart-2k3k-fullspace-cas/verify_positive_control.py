"""Independent plain-sympy verification of the S=x^k positive control,
for k=2..5, with an EXPLICIT pair (A,B) whose top forms match S^2,S^3
exactly (no hidden overall rescaling of S): w=y+x^k, A=w^2+2x,
B=w^3+3x*w gives J(A,B)=6x for every k. This is a rescaling (by an
overall factor 3 on the cubic part) of the family quoted in the task
(w=y+b*x^m, A=w^2+2ax, B=w^3/3+axw, J=2a^2x); rescaling B by 3 keeps
B_top=S^3 exactly instead of S^3/3."""
import sympy as sp
x, y = sp.symbols('x y')

def topdeg(p):
    pp = sp.Poly(sp.expand(p), x, y)
    maxd = max(sum(m) for m in pp.monoms())
    return sp.expand(sum(cf*x**m[0]*y**m[1] for m, cf in pp.terms() if sum(m) == maxd))

def check(k):
    S = x**k
    w = y + x**k
    A = w**2 + 2*x
    B = w**3 + 3*x*w
    J = sp.expand(sp.diff(A, x)*sp.diff(B, y) - sp.diff(A, y)*sp.diff(B, x))
    ok = (sp.expand(topdeg(A) - S**2) == 0 and sp.expand(topdeg(B) - S**3) == 0
          and sp.expand(J - 6*x) == 0)
    return ok, A, B, J

if __name__ == '__main__':
    for k in range(2, 6):
        ok, A, B, J = check(k)
        print(f"k={k}: A={A}  B={B}  J={J}  OK={ok}")
