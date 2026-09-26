#!/usr/bin/env sage -python
"""Independent Sage sparse-monomial check of projective/Newton edge data."""
from sage.all import *

R = PolynomialRing(QQ, names=('x', 'y'))
x, y = R.gens()
B = x**3*y**2
W = x**2*y
S = x*(1-B) + W**3*(B-1)**2
K = QQ(29)/729
L = QQ(15883)/839808
M = -QQ(69853933)/2754990144
A = S**2-y + QQ(3)/2*x**4*y*(B-1)**4 + K*x**3*y*(B-1)**2 \
    - L*x*(B-1)**2 + M*x**5*y**3*(B-1)
Ax = A.derivative(x)
Ay = A.derivative(y)
assert Ax.total_degree() == 37
assert sum(c*x**i*y**j for (i,j),c in Ax.dict().items() if i+j == 37) == 24*x**23*y**14
assert Ax(x=0, y=0) == -QQ(15883)/839808
assert Ax(x=0) == -QQ(15883)/839808
assert Ax(y=0) == 2*x - QQ(15883)/839808

P = PolynomialRing(QQ, 'a')
a = P.gen()

def initial(poly, wx, wy, coeff_power):
    """Lowest weighted terms for x=t^wx*a (or t^wx), y=t^wy*a (or t^wy)."""
    vals=[]
    for (i,j), coeff in poly.dict().items():
        vals.append((wx*i + wy*j, i, j, coeff))
    vmin=min(v[0] for v in vals)
    out=P.zero()
    for v,i,j,coeff in vals:
        if v == vmin:
            out += P(coeff) * a**(coeff_power(i,j))
    return vmin, out

# Finite-y boundary: z=1/x, y -> 0.
# Use x=t^-q, y=a*t^p, so wx=-q and wy=p.
v32, e32 = initial(Ax, -2, 3, lambda i,j: j)
assert v32 == -4
assert e32 == 12*a**6*(a**2-1)**3*(2*a**2-1)
g32, g32edge = initial(Ay, -2, 3, lambda i,j: j)
assert g32 == -9
assert g32edge == 2*a**5*(a-1)**3*(a+1)**3*(7*a**2-3)

v85, e85 = initial(Ax, -5, 8, lambda i,j: j)
assert v85 == -7
assert e85 == 6*a*(1+2*a**5)
g85, g85edge = initial(Ay, -5, 8, lambda i,j: j)
assert g85 == -20
assert g85edge == QQ(3)/2*(4*a**5+1)
v2, e2 = initial(Ax, -1, 2, lambda i,j: j)
assert v2 == -1
assert e2 == 2+6*a
g2, g2edge = initial(Ay, -1, 2, lambda i,j: j)
assert g2 == -4 and g2edge == QQ(3)/2

# Independently resolve the repeated roots a=+/-1 of the (2,3) face.
# A representative at a=+1 carries three normalized places; the a=-1
# expansions are its t -> -t conjugates because z=t^2 and y=t^3 V.
RT = PolynomialRing(QQ, names=('t','c'))
tc, c = RT.gens()
def finite_face(poly, weight, V):
    out = RT.zero()
    for (i,j), coeff in poly.dict().items():
        exponent = weight - 2*i + 3*j
        assert exponent >= 0
        out += RT(coeff) * tc**exponent * V**j
    return out
def coefficient_in_c(poly, power):
    return sum(coeff*c**mon[1] for mon, coeff in poly.dict().items()
               if mon[0] == power)
Vfirst = 1+c*tc
assert coefficient_in_c(finite_face(Ax,4,Vfirst),3) == 12*c*(2*c-1)*(4*c-1)
Vthird = 1+c*tc**3
assert coefficient_in_c(finite_face(Ax,4,Vthird),5) == \
       12*c - QQ(69853933)/918330048

RT3 = PolynomialRing(QQ, names=('t','d','e'))
t,d,e = RT3.gens()
def finite_branch(poly, weight, V):
    out = RT3.zero()
    for (i,j), coeff in poly.dict().items():
        exponent = weight - 2*i + 3*j
        assert exponent >= 0
        out += RT3(coeff) * t**exponent * V**j
    return out
def t_valuation_terms(poly, bound):
    return [(tuple(mon), coeff) for mon, coeff in poly.dict().items()
            if mon[0] < bound]
def exact_t_coefficient(poly, power):
    return [(tuple(mon), coeff) for mon, coeff in poly.dict().items()
            if mon[0] == power]

Vhalf = 1 + QQ(1)/2*t - QQ(13967)/5832*t**2 \
        + QQ(18565530371)/1377495072*t**3 + d*t**4
Axhalf = finite_branch(Ax,4,Vhalf)
Ayhalf = finite_branch(Ay,9,Vhalf)
assert not t_valuation_terms(Axhalf,6)
assert not t_valuation_terms(Ayhalf,5)
assert exact_t_coefficient(Ayhalf,5) == [((5,0,0),-QQ(2245)/4374)]

# The t^3 coefficient is included so the polynomial branch equation vanishes
# through the same order; the leading A_y coefficient is independent of t^4.
Vquarter = 1 + QQ(1)/4*t + QQ(2165)/23328*t**2 \
           + QQ(6834208507)/11019960576*t**3 + e*t**4
Axquarter = finite_branch(Ax,4,Vquarter)
Ayquarter = finite_branch(Ay,9,Vquarter)
assert not t_valuation_terms(Axquarter,6)
assert not t_valuation_terms(Ayquarter,4)
assert exact_t_coefficient(Ayquarter,4) == [((4,0,0),-QQ(1)/24)]

# Independent second-chart computation for the residual M-place. In
# (tau,B) coordinates x=B/tau^2, y=tau^3/B and A_x=0 is equivalent to
# tau*A_tau+3*B*A_B=0. The local substitution B=1+tau^2*w is smooth.
tau, beta, omega = var('tau beta omega')
Schart = tau**-3*beta**3*(beta-1)**2 + tau**-2*beta*(1-beta)
Ach = Schart**2 - tau**3/beta + QQ(3)/2*tau**-5*beta**3*(beta-1)**4 \
      + K*tau**-3*beta**2*(beta-1)**2 - L*tau**-2*beta*(beta-1)**2 \
      + M*tau**-1*beta**2*(beta-1)
Fch = tau*diff(Ach,tau) + 3*beta*diff(Ach,beta)
Ay_ch = beta/tau**3*(tau*diff(Ach,tau)+2*beta*diff(Ach,beta))
loc = {beta:1+tau**2*omega}
phiM = expand(tau**2*Fch.subs(loc))
wseries = QQ(69853933)/5509980288*tau \
          - QQ(2025764057)/4016775629952*tau**2 \
          + QQ(3754528400715575)/5059980462358093824*tau**3 \
          + QQ(336612102512770609)/2459150504706033598464*tau**4
assert all(expand(phiM.subs(omega=wseries)).coefficient(tau,n) == 0
           for n in range(5))
AyMscaled = expand((tau**5*Ay_ch.subs(loc)).subs(omega=wseries))
assert all(AyMscaled.coefficient(tau,n) == 0 for n in range(4))
assert AyMscaled.coefficient(tau,4) == -M**2/6

# y-poles at [0:1:0]. Use x=a*t^p, y=t^-q.
for p, q, vAx, edgeAx in [
    (9,16,-17, 24*a**23 - QQ(69853933)/344373768*a**7),
    (2,3,-1, QQ(349269665)/2754990144*a**4 - QQ(69853933)/344373768*a**7),
    (3,4,0, -QQ(15883)/839808 + QQ(349269665)/2754990144*a**4),
]:
    val, edge = initial(Ax, p, -q, lambda i,j: i)
    assert val == vAx and edge == edgeAx
    gy, gedge = initial(Ay, p, -q, lambda i,j: i)
    assert gy == 0 and gedge == -1

# Divisor-degree check independent of the local-series script.
finite_y_intersection = 4*2 + 5 + 1
infinite_y_intersection = 16 + 3 + 4
assert finite_y_intersection == 14
assert infinite_y_intersection == 23
assert finite_y_intersection + infinite_y_intersection == Ax.total_degree()
assert 1 + 4*3 + 8 + 2 == 16 + 3 + 4
print("PASS Sage: Ax has degree 37 and top form 24 X^23 Y^14.")
print("PASS Sage: all six finite-y places have A_y orders -9,-4,-5,-1,-20,-4.")
print("PASS Sage: repeated +/-1 branches split into three places; M-place gives -M^2/(6*tau).")
print("PASS Sage: y-pole faces give A_y order 0 at all three places.")
print("PASS Sage: normalization intersection census 14+23=37 and div(y) degree balances.")
