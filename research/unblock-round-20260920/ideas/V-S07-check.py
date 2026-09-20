import sympy as sp
from math import gcd
print("sympy", sp.__version__)

# ---------- (A) Lemma 1 algebra, symbolic ----------
K,r,s,Mp,mu = sp.symbols('K r s Mp mu', positive=True)
degP, degQ = K*r, K*s
jel = (degP*degQ - mu)/sp.Min(degP,degQ)          # JEL93-T15 bound
jel_rs = (degP*degQ - mu)/(K*r)                   # with r<s
lhs = s*Mp                                        # deg S_F = s*M'  (claimed)
ineq = sp.simplify(sp.expand((jel_rs - lhs)*(K*r)))
print("A1 K*r*(JEL - sM') =", ineq, " -> mu <=", sp.expand(K*r*s*(K-Mp)))
print("A2 K^2rs - K r s M' == K r s (K - M') :",
      sp.simplify(sp.expand(K**2*r*s - K*r*s*Mp) - sp.expand(K*r*s*(K-Mp)))==0)
print("A3 K r s (K-1) == (1-1/K)*degP*degQ :",
      sp.simplify(K*r*s*(K-1) - (1-1/K)*degP*degQ)==0)
print("A4 s*(K-1) == degQ - s :", sp.simplify(s*(K-1)-(K*s-s))==0)
print("A5 Bezout K^2rs always exceeds Jelonek-max K r s(K-1) by K r s :",
      sp.simplify(K**2*r*s - K*r*s*(K-1) - K*r*s)==0)

# ---------- (B) properness reduction: nu | m r and nu | m s, gcd(r,s)=1 => nu | m
bad=[]
for m in range(1,40):
    for rr in range(1,12):
        for ss in range(1,12):
            if gcd(rr,ss)!=1: continue
            for nu in range(1,60):
                if (m*rr)%nu==0 and (m*ss)%nu==0 and m%nu!=0: bad.append((m,rr,ss,nu))
print("B  counterexamples to nu|m :", len(bad))

# ---------- (C) deg(image) = max(deg p, deg q) for a PROPER poly parametrization
t,u,v = sp.symbols('t u v')
def implicit_deg(p,q):
    f = sp.Poly(sp.resultant(sp.Poly(p-u,t), sp.Poly(q-v,t)), u,v)
    g = sp.factor_list(f.as_expr())
    red = sp.prod([b for b,_ in g[1]])*g[0]
    return sp.Poly(sp.expand(red),u,v).total_degree(), sp.Poly(f.as_expr(),u,v).total_degree()
tests = [("cusp m=1,(r,s)=(2,3)", t**2, t**3),
         ("perturbed (2,3)",      t**2+t, t**3+t),
         ("m=2,(r,s)=(2,3)",      t**4+t, t**6+t**2),
         ("(r,s)=(3,5)",          t**3+1, t**5+t),
         ("NON-proper nu=2",      (t**2)**2, (t**2)**3)]
for name,p,q in tests:
    dred,dres = implicit_deg(p,q)
    print(f"C  {name:22s} degp={sp.degree(p,t)} degq={sp.degree(q,t)} "
          f"deg(image,reduced)={dred} deg(resultant)={dres}")
