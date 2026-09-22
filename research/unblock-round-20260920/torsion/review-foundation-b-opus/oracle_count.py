# Sanity oracle for note 28 Thm 2 count: distinct singular fibres of a random ordinary cell member in a
# random direction should be N = delta + (s-1-c), delta=(r-1)(s-1)/2.
import sympy as sp, random, sys
x,U,V=sp.symbols('x U V')
random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 1)
r,s,c=map(int,sys.argv[1:4])
roots=random.sample(range(-5,6),c)
w=sp.prod([x-z for z in roots]) if c else sp.Integer(1)
a=r*x**(r-1-c)+sum(random.randint(-3,3)*x**i for i in range(r-1-c))
b=x**(s-1-c)+sum(random.randint(-3,3)*x**i for i in range(s-1-c))
p=sp.integrate(sp.expand(w*a),x); q=sp.integrate(sp.expand(w*b),x)
al,be=random.randint(1,5),random.randint(1,5)
up=sp.expand(be*p-al*q)
R=sp.resultant(up-U,q-V,x)
D=sp.discriminant(sp.Poly(R,V),V)
Dp=sp.Poly(sp.expand(D.as_expr() if hasattr(D,'as_expr') else D),U)
sq=sp.sqf_part(Dp)
delta=(r-1)*(s-1)//2
# count cusps/ ordinariness: gcd(p',q')
g=sp.gcd(sp.diff(p,x),sp.diff(q,x))
print(f"(r,s,c)=({r},{s},{c}) p={p} q={q} dir=({al},{be}) gcd(p',q')={sp.factor(g)}")
print("distinct singular fibres:",sq.degree()," predicted N=",delta+s-1-c)
