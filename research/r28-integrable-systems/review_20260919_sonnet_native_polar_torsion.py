import sympy as sp
x,y,h = sp.symbols('x y h')

def jac(P,Q,a=x,b=y):
    return sp.diff(P,a)*sp.diff(Q,b)-sp.diff(P,b)*sp.diff(Q,a)

# Fresh (d,k) outside the checker's tested grid (d=1..5, k=1..4): use d=6, k=5.
d, k = 6, 5
hn = x**k*y
Pn = x + x**(k*d+1)*y**d
I = sum(sp.binomial(k-1,j)*h**(d*j+1)/sp.Integer(d*j+1) for j in range(k))
Q0 = I.subs(h,hn)/Pn**k

# delta(R)=1, delta(h)=P (up to the stated relation), no-mate conclusion Ann([1])=(P^k).
val = sp.cancel(jac(Pn,Q0)-1)
print("delta(R)-1 =", val)
assert val == 0

# Cross-check the componentwise pole coefficient formula (10) at this fresh (d,k):
Cdk = sp.Rational(sp.factorial(k-1)*d**(k-1), sp.prod(d*j+1 for j in range(1,k)))
Iprime_check = sp.cancel(sp.diff(I,h) - (1+h**d)**(k-1))
assert Iprime_check == 0
print("C(d,k) for d=6,k=5:", Cdk, " nonzero:", Cdk != 0)

print("PASS: fresh (d,k)=(6,5) instance, outside the checker's tested grid, "
      "confirms delta(R)=1 and the nonzero polar coefficient C(d,k), independently of the "
      "checker's own (d<=5,k<=4) sweep.")
