import sympy as sp
x,y,z,t,A,B,C=sp.symbols('x y z t A B C')
w=1+x*y
a=w**3*z+y**2*w*(4+3*x*y); b=y+3*x*w**2*z+3*x*y**2*(4+3*x*y); c=2*x-3*x**2*y-x**3*z
n=0
def ok(cond,msg):
    global n
    assert cond, "FAIL "+msg
    n+=1

# 1. discriminant of g equals the trace discriminant (C2)
g=C*t**3-2*t**2+B*t-2*A
D=sp.factor(sp.discriminant(g,t))
C2=4*B**2-4*C*B**3-64*A+72*A*B*C-108*A**2*C**2
ok(sp.expand(D-C2)==0,"Disc_t(g) = trace discriminant (C2)")

# 2. field certificate: g(t)=0 and g'(t)=2/x with t=y+1/x
tt=y+1/x
gg=sp.simplify(c*tt**3-2*tt**2+b*tt-2*a)
ok(sp.simplify(gg)==0,"g(t)=0 identically with t=y+1/x")
gp=sp.simplify(3*c*tt**2-4*tt+b)
ok(sp.simplify(gp-2/x)==0,"g'(t)=2/x")

def fiber(Av,Bv,Cv):
    sols=sp.solve([sp.Eq(a,Av),sp.Eq(b,Bv),sp.Eq(c,Cv)],[x,y,z],dict=True)
    return [s for s in sols if len(s)==3]

# 3. generic target: 3 preimages
ok(len(fiber(sp.Rational(3),sp.Rational(5),sp.Rational(7)))==3,"generic fiber = 3")
# 4. the collision point is NOT on Disc: 3 finite preimages
dcol=C2.subs({A:sp.Rational(-1,4),B:0,C:0}); ok(dcol==16,"Disc at collision image = 16 != 0")
ok(len(fiber(sp.Rational(-1,4),0,0))==3,"collision fiber has 3 finite points")
# 5. c=0 is NOT in the non-properness set: still 3 preimages
ok(len(fiber(sp.Rational(2),sp.Rational(3),0))==3,"fiber over c=0 generic = 3")
# 6. a point of V(Disc) built from a genuine double root: 1 preimage
#    choose c=1, double root r, third root s: g = (t-r)^2 (t-s) up to scale
r,s=sp.Rational(1,2),sp.Rational(3)
gm=sp.expand((t-r)**2*(t-s))          # monic; g = C t^3 -2t^2 + B t -2A with C=1 needs coeff t^2 = -2
# scale: monic cubic with t^2 coefficient -(2r+s); we need -2, so rescale roots
k=sp.Rational(2,(2*r+s)); r2,s2=r*k,s*k
gm=sp.expand((t-r2)**2*(t-s2))
Bv=sp.expand(gm.coeff(t,1)); Av=-sp.expand(gm.coeff(t,0))/2; Cv=sp.Integer(1)
ok(sp.expand(gm-(Cv*t**3-2*t**2+Bv*t-2*Av))==0,"constructed g has the required shape")
ok(C2.subs({A:Av,B:Bv,C:Cv})==0,"constructed point lies on V(Disc)")
f=fiber(Av,Bv,Cv); ok(len(f)==1,"fiber over a generic point of V(Disc) = 1 (two sheets escape)")

# 7. corrected sheets statement inside {a=0}: Disc|_{a=0} = 4b^2(1-bc)
ok(sp.factor(C2.subs(A,0))==sp.factor(4*B**2*(1-B*C)),"Disc|_{a=0} = 4 b^2 (1-bc)")
# BC=1 : both quadratic sheets escape (leading coeff AND linear coeff vanish, constant does not)
Bs,Cs=sp.symbols('Bs Cs')
quad=Bs*(1-Cs*Bs)*x**2+2*(1-Bs*Cs)*x-Cs
q1=quad.subs({Bs:1,Cs:1}); ok(sp.simplify(q1+1)==0,"at bc=1 the sheet equation degenerates to -c=0: no solution")
ok(len(fiber(0,1,1))==1,"fiber over (0,1,1) with bc=1 is 1, not 2")
ok(len(fiber(0,2,-3))==3,"fiber over (0,2,-3) generic in a=0 is 3")
ok(len(fiber(0,0,sp.Rational(5)))==1,"fiber over (0,0,c) with b=0 is 1")
print("assertions passed:",n)
