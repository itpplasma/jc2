import sympy as S
exec(open('faces_m3_shifted.py').read().split("# --- descent check")[0])
v,s_=S.symbols('v s')
aw,bw=3,2
def wparts(P):
    parts={}
    for (i,j),cf in S.Poly(P,r,w).terms():
        parts[aw*i+bw*j]=parts.get(aw*i+bw*j,0)+cf*r**i*w**j
    return parts
def top(P):
    parts=wparts(P); D=max(parts); return D, S.expand(parts[D].subs({r:s_**aw, w:s_**bw*v})).subs(s_,1)
DA,MA=top(A); DE,VE=top(S.expand(A*B+C))
print('A face weight',DA,'M(v)=',S.factor(MA)); print('remainder E=AB+C: top weight',DE,'V(v)=',S.factor(VE))
M=MA; V=VE
# tail leading term of F^{4/3}: binom(4/3,2) E^2/A^2 -> weighted part binom * V^2/M^2 ; negative-v part = R/M^2 with R = V^2 mod M^2
Q,R=S.div(S.Poly(S.expand(V**2),v),S.Poly(S.expand(M**2),v)); R=R.as_expr()
c2=S.binomial(S.Rational(4,3),2)
Ftop=s_**(3*DA)*M**3; Ttop=c2*s_**(2*DE-2*DA)*R/M**2
J=S.simplify(S.diff(Ftop,s_)*S.diff(Ttop,v)-S.diff(Ftop,v)*S.diff(Ttop,s_))
num=S.factor(S.numer(S.together(J))); 
print('weight of the top tail Jacobian:', 3*DA+2*DE-2*DA-aw-bw, ' vs wt(kappa(r+w)) =', max(aw,bw))
core=S.factor(S.expand(S.cancel(J/ s_**(DA+2*DE-1))))
print('J_top(F_top, T_top) =', core)
# It must vanish (weight too high). Solve for the digit coefficients
eqs=S.Poly(S.numer(S.together(core)),v).coeffs()
print('number of coefficient equations:', len(eqs))
sol=S.solve(eqs, dict=True)
print('solutions:', sol)
