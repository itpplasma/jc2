import sympy as sp
f,u,eta = sp.symbols('f u eta')

def jac(P,Q):
    return sp.expand(sp.diff(P,f)*sp.diff(Q,u) - sp.diff(P,u)*sp.diff(Q,f))

# try p1,q1 general polynomials in f,u up to total degree n, unknown coeffs
import itertools

def poly_ansatz(name, maxdeg):
    terms=[]
    coeffs=[]
    for i in range(maxdeg+1):
        for j in range(maxdeg+1-i):
            c=sp.symbols(f'{name}_{i}_{j}')
            terms.append(c*f**i*u**j)
            coeffs.append(c)
    return sp.Add(*terms), coeffs

found=[]
for maxdeg in [0,1,2]:
    p1,pc = poly_ansatz('p', maxdeg)
    q1,qc = poly_ansatz('q', maxdeg)
    P = u**2 + f*p1
    Q = u**3+eta*u + f*q1
    J = jac(P,Q)
    Jp = sp.Poly(J, f, u)
    # constant means all coeffs except the f^0 u^0 term vanish
    eqs=[]
    for monom,coeff in Jp.terms():
        if monom!=(0,0):
            eqs.append(coeff)
    sol = sp.solve(eqs, pc+qc, dict=True)
    found.append((maxdeg, len(sol), sol[:2] if sol else None))
    print("maxdeg",maxdeg,"num free solutions found (first 2):")
    for s in sol[:3]:
        print(" ", s)
    print("---")
