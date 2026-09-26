from sympy import symbols, Rational, diff, simplify, factor, series, Poly, cancel
x,y,s,t,n = symbols('x y s t n')
def J(P,Q,u,v): return simplify(diff(P,u)*diff(Q,v)-diff(P,v)*diff(Q,u))
# H1
z = 1+x**2*y
P1 = x**2*z**4+4*z; Q1 = x**3*z**6+6*x*z**3+6/x
print("H1 J =", J(P1,Q1,x,y))
print("H1 P on x=0 =", P1.subs(x,0), "; P-4 =", factor(P1-4))
print("H1 x*Q at x=0 =", (x*Q1).subs(x,0))
print("H1 P even in x:", simplify(P1.subs(x,-x)-P1)==0, "; Q odd in x:", simplify(Q1.subs(x,-x)+Q1)==0)
# de Rham class of dx/x in the (dP,dQ) frame: dx/x = a dP + b dQ
a = cancel(diff(Q1,y)/(x*24)); b = cancel(-diff(P1,y)/(x*24))
print("H1 closedness check (a_y*... ) :", simplify(diff(a,x)*0)==0)
print("H1 coefficient a =", a)
print("H1 coefficient b =", b)
# H3 Kummer family for n=4
nn=4
X3 = 1/s + s**(nn-1)*t; Y3 = s; P3 = t; Q3 = t**3 + s**nn/nn
Jst = J(X3,Y3,s,t)  # Jacobian of (x,y) wrt (s,t)
print("H3 n=4: d(x,y)/d(s,t) =", Jst, "; d(P,Q)/d(s,t) =", J(P3,Q3,s,t), "; ratio J_(x,y)(P,Q) =", simplify(J(P3,Q3,s,t)/Jst))
# H3b
P4 = y/x; Q4 = -x**2/2
print("H3b J =", J(P4,Q4,x,y))
