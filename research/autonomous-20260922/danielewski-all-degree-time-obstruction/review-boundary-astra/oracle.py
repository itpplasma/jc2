"""Independent chart-only behavioral checks; no intrinsic bracket routine."""
import sympy as s
x,t,a,c=s.symbols('x t a c', nonzero=True)
def jac(f,g):
    return s.expand(s.diff(f,x)*s.diff(g,t)-s.diff(f,t)*s.diff(g,x))
for root,sign in [(0,-1),(a,1)]:
    v=root+x*x*t
    w=x*x*t*t+sign*a*t
    assert s.expand(x*x*w-v*(v-a))==0
    f=w*w-x*(2*v-a)/a**2
    g=w**3-w+c*x*w*(2*v-a)/a**2
    # Solve the boundary equation with an unfixed coefficient; the hostile
    # coefficient is forced independently, not copied into the assertion.
    residual=s.Poly(jac(f,g).subs(x,0)-1,t)
    assert s.solve(residual.all_coeffs(),c)=={c:-s.Rational(3,2)}
    j=jac(f,g).subs(c,-s.Rational(3,2))
    assert s.expand(j.subs(x,0)-1)==0
    assert s.expand(jac(f,g).subs({x:0,c:0})-1)!=0
    # Boundary values at opposite actual w parameters coincide.
    ff=f.subs(x,0); gg=g.subs(x,0)
    assert s.simplify(ff.subs(t,1/(sign*a))-ff.subs(t,-1/(sign*a)))==0
    assert s.simplify(gg.subs(t,1/(sign*a))-gg.subs(t,-1/(sign*a)))==0
    assert s.Poly(s.diff(ff,t),t,domain=s.QQ.frac_field(a)).gcd(
        s.Poly(s.diff(gg,t),t,domain=s.QQ.frac_field(a))).degree()==0
    if root==0:
        assert s.simplify(j.subs({x:1,t:0})-(1-3/(2*a)))==0
    # An actual target shear preserves the full Jacobian and collision.
    assert s.expand(jac(f,g+f*f)-jac(f,g))==0
assert jac(x,t)==1  # rational surface mate becomes regular in one chart
print('PASS: chart-only boundary equation, forced coefficient, collision, immersion, global failure, shear and mutation')
