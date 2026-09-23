import sympy as sp

t = sp.symbols('t')
a5,a3,a1 = sp.symbols('a5 a3 a1')

# w = t^2*(1+4t^-3)^(1/2), series in u=1/t up to enough order
u = sp.symbols('u')
# express t^-1 = u, so t^-3=u^3
series_order = 20
expand = sp.series(sp.sqrt(1+4*u**3), u, 0, series_order).removeO()
w_over_t2 = expand  # w = t^2 * expand(in u=1/t)

def Pol_of_wpow(n):
    # w^n = t^(2n) * expand^n (in u=1/t), expand as poly in u, then multiply by t^(2n),
    # substitute u=1/t giving powers t^(2n-k); keep terms with exponent >=0
    poly = sp.expand(expand**n)
    poly = sp.Poly(poly, u)
    result = 0
    for (k,), c in poly.terms():
        exp = 2*n - k
        if exp >= 0:
            result += c * t**exp
    return sp.expand(result)

Pw1 = Pol_of_wpow(1)
Pw3 = Pol_of_wpow(3)
Pw5 = Pol_of_wpow(5)
Pw7 = Pol_of_wpow(7)

print("Pol(w)=",Pw1)
print("Pol(w^3)=",Pw3)
print("Pol(w^5)=",Pw5)
print("Pol(w^7)=",Pw7)

q = Pw7 + a5*Pw5 + a3*Pw3 + a1*Pw1
q = sp.expand(q)
print("q=",q)

qprime = sp.expand(sp.diff(q,t))
print("q'=",qprime)

# roots of p' = 4(t^3+1): t0 with t0^3=-1
t0 = sp.symbols('t0')
qprime_t0 = qprime.subs(t,t0)
qprime_t0 = sp.expand(qprime_t0)
print("q'(t0) with t0^3=-1 reduction:")
# reduce powers of t0 using t0^3=-1
def reduce_t0(expr):
    poly = sp.Poly(expr, t0)
    res = 0
    for (k,), c in poly.terms():
        m = k % 3
        sign = (-1)**(k//3)
        res += c*sign*t0**m
    return sp.expand(res)
qprime_t0_red = reduce_t0(qprime_t0)
print(qprime_t0_red)
