import sympy as sp

f,u,T = sp.symbols('f u T')

def jac(P,Q,f,u):
    return sp.diff(P,f)*sp.diff(Q,u) - sp.diff(P,u)*sp.diff(Q,f)

# --- Identity: J(f^r H(fu), f^s K(fu)) = f^(r+s) (r H K' - s H' K) ---
r,s = sp.symbols('r s', integer=True)
Hc = sp.symbols('h0:6')   # generic degree-5 poly coefficients for H
Kc = sp.symbols('k0:6')
Tt = f*u
H = sum(Hc[i]*Tt**i for i in range(6))
K = sum(Kc[i]*Tt**i for i in range(6))
rr, ss = 3, 5   # concrete small integers, generic coefficients
P = f**rr * H
Q = f**ss * K
J = sp.expand(jac(P,Q,f,u))

HT = sum(Hc[i]*T**i for i in range(6))
KT = sum(Kc[i]*T**i for i in range(6))
pred = f**(rr+ss) * sp.expand(rr*HT*sp.diff(KT,T) - ss*sp.diff(HT,T)*KT)
pred_fu = pred.subs(T, f*u)
diff = sp.expand(J - pred_fu)
print("identity residual (should be 0):", diff)
