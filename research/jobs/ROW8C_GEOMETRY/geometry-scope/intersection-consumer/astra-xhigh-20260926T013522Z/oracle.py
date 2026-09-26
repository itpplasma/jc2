"""Exact local-intersection and source-polynomial calibration; not a Keller search."""
import json
import sympy as s

U, V, x, y, t, w = s.symbols('U V x y t w')

def local_length_at_only_origin(polys):
    gb = s.groebner(polys, U, V, order='grevlex')
    exps = [p.LM(order=gb.order).exponents for p in gb.polys]
    u_bound = min(a for a, b in exps if b == 0)
    v_bound = min(b for a, b in exps if a == 0)
    return sum(not any(i >= a and j >= b for a, b in exps)
               for i in range(u_bound) for j in range(v_bound))

# Homogeneous degree-five curvettes at the ORIGINAL plane point [1:0:0].
C00 = U**2 - V**5
C01 = U**2*(1-V) - V**5
C10 = U**2 - U*V**3 - V**5
# Each ideal has only the origin as support: differences give U^2 V or U V^3.
length_same = local_length_at_only_origin([C00, C01])
length_other = local_length_at_only_origin([C00, C10])
assert (length_same, length_other) == (12, 11)
assert length_other != 10  # Deliberately mutated proposed kernel.

# A multiplicity-two chart branch, without assuming finite jets prove a theorem.
# Exact rational parametrization t=z^2,w=2+z^3 in chart zero.
z = s.symbols('z')
D = 1 + z**4*(2+z**3)
uv = {U:z**10/D**2, V:z**4/D}
def order_z(expr):
    p, q = s.fraction(s.cancel(expr))
    def order(poly):
        return min(e[0] for e,c in s.Poly(poly,z).terms() if c)
    return order(p)-order(q)
assert order_z(C00.subs(uv, simultaneous=True)) == 24
assert order_z(C10.subs(uv, simultaneous=True)) == 22

# Published hostile control: same source polynomial ring and both boundary maps,
# but J(0,0)=0. No actual Keller source is asserted.
txy=x*y
Dxy=x**3*y**2
e1=s.cancel(Dxy*(Dxy-1)/txy)
a=s.cancel(Dxy*(Dxy-1)/txy**2-Dxy**2*(Dxy-1)**2/txy**3)
b=s.cancel(-Dxy**2*(Dxy-1)**2/txy**3+Dxy**2*(Dxy-1)**3/txy**4)
u0=s.expand(a+b+e1)
u1=s.expand(b)
P=s.expand(u0**2+u1**2+e1)
Q=s.expand(u0**3-s.Rational(3,4)*u0+u1**3+s.Rational(3,4)*u1)
H=s.Poly(Q**2-P*(P+1)**2,x,y)
R=s.Poly(s.cancel(-16*H.as_expr()/(x**2*(Dxy-1))),x,y)
assert H.total_degree()==102 and R.total_degree()==95
j00=s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)).subs({x:0,y:0})
assert j00==0
# Independently check source polynomial chart orders by binomial expansion.
def initial(poly,i):
    # Every x^a y^b becomes t^(-2a+3b)(1+i*t+w*t^2)^(a-b).
    # Clear one common power of D, whose chart restriction is 1. This is
    # exact, preserves the initial coefficient, and uses no series cutoff.
    terms=s.Poly(poly,x,y).terms()
    shift=max(0,max(by-ax for (ax,by),c in terms))
    coeff={}
    for (ax,by),c in terms:
        for (k,),v in s.Poly((1+i*t+w*t**2)**(ax-by+shift),t).terms():
            power=k-2*ax+3*by
            coeff[power]=coeff.get(power,0)+c*v
    for k in sorted(coeff):
        v=s.expand(coeff[k])
        if v!=0:
            return k,s.factor(v),s.degree(v,w)
    raise AssertionError('zero polynomial')
rows=[]
for name,f,mult in [('x',x,2),('D-1',Dxy-1,1),('R',R.as_expr(),1),('H',H.as_expr(),1)]:
    degree=s.Poly(f,x,y).total_degree()
    v0,c0,W0=initial(f,0)
    v1,c1,W1=initial(f,1)
    E0=2*degree+v0-12*W0-11*W1
    E1=2*degree+v1-11*W0-12*W1
    assert E0>=0 and E1>=0
    rows.append(dict(factor=name,multiplicity=mult,degree=int(degree),
                     valuations=[int(v0),int(v1)],W=[int(W0),int(W1)],
                     E=[int(E0),int(E1)]))
assert rows[-1]['W']==[4,4]
assert rows[-1]['E']==[112,112]

# Sharp polynomial-only control with the exact two quartic restrictions.
C0=Dxy-1
C1=Dxy-txy-1
S0=C0**2-x*y**3
F0=C0**2+s.Rational(1,8)*txy**4
F1=C1**4+s.Rational(17,8)*txy**4*C1**2+s.Rational(8,7)*txy**8
L=s.prod(x+j for j in range(1,7))
sharp_factors=[L,S0,F0,F1]
sharp_degree=sum(s.Poly(f,x,y).total_degree() for f in sharp_factors)
assert sharp_degree==46
sharp_initial=[]
for i in (0,1):
    data=[initial(f,i) for f in sharp_factors]
    val=sum(a for a,b,c in data)
    restriction=s.factor(-s.Rational(7,2)*s.prod(b for a,b,c in data))
    expected= (-s.Rational(7,16)*w**2*(8*w**2+1) if i==0 else
               -s.Rational(1,16)*(56*w**4+119*w**2+64))
    assert val==0 and s.expand(restriction-expected)==0
    sharp_initial.append(str(restriction))
print(json.dumps(dict(local_lengths=[length_same,length_other],
                     double_branch_contacts=[24,22],control=rows,
                     J_at_origin=int(j00),mutation_rejected=True,
                     sharp_polynomial_degree=sharp_degree,
                     sharp_restrictions=sharp_initial),indent=2))
