# Path 2 (no Groebner): f'=P'+bQ' must equal m*(t-t0)^(d-1); t0 is forced linearly by the t^(d-2) coefficient.
# Remaining coefficient conditions are univariate in b; take their gcd over Q.
import sympy as sp
t,b=sp.symbols('t b')
curves={'A':(t**4-2*t**2+t,t**3-t),'B':(t**5-t,t**3-2*t),'C':(t**5-t,t**4+t),'G':(t**4+t**2,t**3-t)}
def test(fp,var):
    n=sp.degree(fp,t); cs=sp.Poly(fp,t).all_coeffs(); m=cs[0]
    t0=-cs[1]/(n*m)
    diff=sp.Poly(sp.expand(fp-m*(t-t0)**n),t).all_coeffs()
    diff=[sp.numer(sp.together(x)) for x in diff if sp.simplify(x)!=0]
    if var is None: return 'pure power' if not diff else 'not pure power'
    g=diff[0]
    for x in diff[1:]: g=sp.gcd(g,x)
    return 'gcd=%s'%sp.factor(g)
for k,(P,Q) in curves.items():
    print(k,'finite b:',test(sp.diff(P+b*Q,t),b),'| Q:',test(sp.diff(Q,t),None))
# sanity: control that DOES have a tot. ram. fibre at a!=0: P=(t-1)^4+5+b0*Q with b0=0
f=(t-1)**4+5; d=4
print('control (t-1)^4+5: author identity residual =',sp.factor(sp.expand(d*f*sp.diff(f,t,2)-(d-1)*sp.diff(f,t)**2)))
print('control via path2:',test(sp.diff(f,t),None))
# positive control of path 2 with a pencil: P=(t-1)^4+7 - 3*(t^3-t) , Q=t^3-t ; b=3 must be found
P=sp.expand((t-1)**4+7-3*(t**3-t)); Q=t**3-t
print('pencil control gcd:',test(sp.diff(P+b*Q,t),b))
