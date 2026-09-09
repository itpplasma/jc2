import sympy as s

q, p, E, F, H = s.symbols('q p E F H')
def pb(a, b):
    return s.expand(
        s.diff(a,p)*s.diff(b,q)-s.diff(a,q)*s.diff(b,p)
        +2*E*(s.diff(a,H)*s.diff(b,E)-s.diff(a,E)*s.diff(b,H))
        -2*F*(s.diff(a,H)*s.diff(b,F)-s.diff(a,F)*s.diff(b,H))
        +H*(s.diff(a,E)*s.diff(b,F)-s.diff(a,F)*s.diff(b,E)))

h = q*p
ep, fp, hp = E, F+h*H-h**2*E, H-2*h*E
assert pb(h,h) == 0
assert pb(h,q) == q
assert pb(hp,ep) == 2*ep
assert s.expand(pb(hp,fp)+2*fp) == 0
assert pb(ep,fp) == hp
assert s.expand(hp**2+4*ep*fp-(H**2+4*E*F)) == 0
assert pb(fp,q) == s.expand(hp*q)
assert pb(F,pb(F,pb(F,E))) == 0
assert pb(F,p) == pb(F,q) == 0
print('PASS: 9 exact moment/Casimir/bracket assertions; D(q)=H prime times q.')
