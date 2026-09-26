"""Exact controls for the displayed cover, not tests of a universal Keller claim."""
import json
from pathlib import Path
import sympy as S

s, w, a, b, T, tau, x, y = S.symbols('s w a b T tau x y')
A, B = s-3*w**2, s*w-2*w**3
checks = []


def zero(name, expression):
    assert S.cancel(expression) == 0, name
    checks.append(name)


def jac(p, q, v1, v2):
    return S.diff(p, v1)*S.diff(q, v2)-S.diff(p, v2)*S.diff(q, v1)


# The fibre oracle is the monic cubic, independent of the displayed divisor.
zero('generic fibre factorization',
     T**3-3*tau**2*T+2*tau**3-(T-tau)**2*(T+2*tau))
zero('retained sheet s=9*tau^2', -3*tau**2+3*(-2*tau)**2-9*tau**2)
zero('cubic discriminant',
     S.discriminant(T**3+a*T-b, T)+4*a**3+27*b**2)
zero('complete branch pullback', 4*A**3+27*B**2-s**2*(4*s-9*w**2))
zero('chart Jacobian', jac(A, B, s, w)-s)

g0 = S.groebner([A, B], s, w, order='lex')
assert [p.as_expr() for p in g0.polys] == [s-3*w**2, w**3]
checks.append('closed cusp fibre length 3 from Groebner basis')

# Independent affine cusp normalization oracle: only exponent 1 is absent.
semigroup = {2*i+3*j for i in range(12) for j in range(12)}
assert [i for i in range(20) if i not in semigroup] == [1]
checks.append('affine cusp delta 1 semigroup calibration')

source_T = x**3*y+x
Pstar = 1/x-3*source_T**2
Qstar = x**2*y+1-2*source_T**3
zero('localized constant Jacobian', jac(Pstar, Qstar, x, y)+1)
zero('retained endpoint pole residue', S.limit(x*Pstar, x, 0)-1)

profiles = []
for n in (2, 3, 5):
    Qn = B+A**n
    gn = 4*a**3+27*(b-a**n)**2
    zero(f'n={n}: shear Jacobian', jac(A, Qn, s, w)-s)
    zero(f'n={n}: complete branch equation',
         gn.subs({a:A,b:Qn}, simultaneous=True)-s**2*(4*s-9*w**2))
    # Eliminate the independent normalization parameter to find the image.
    implicit = S.resultant(a+3*w**2, b+2*w**3-(-3*w**2)**n, w)
    zero(f'n={n}: image implicitization', implicit-gn)
    assert S.Poly(implicit, a, b).total_degree() == 2*n
    checks.append(f'n={n}: full image degree {2*n}')
    assert [p.as_expr() for p in S.groebner([A,Qn],s,w).polys] == [s-3*w**2,w**3]
    checks.append(f'n={n}: cusp fibre length unchanged')
    zero(f'n={n}: localized source Jacobian',
         jac(Pstar,Qstar+Pstar**n,x,y)+1)
    zero(f'n={n}: second endpoint pole',
         S.limit(x**n*(Qstar+Pstar**n),x,0)-1)
    # Positive control: actual automorphism and immersed generic source line.
    zero(f'n={n}: triangular Keller control', jac(x,y+x**n,x,y)-1)
    assert S.gcd(S.diff(T,T),S.diff(T+T**n,T)) == 1
    profiles.append({'n':n,'mu':3,'image_degree':2*n,
                     'delta_aff':1,'delta_inf_by_genus':(2*n-1)*(2*n-2)//2-1,
                     'missing_generic_length':2,'missing_cusp_length':3})

# Mutations must break the indicated identity, without inventing a new source.
assert S.expand(4*A**3+27*(B+A**2)**2-s**2*(4*s-9*w**2)) != 0
checks.append('mutation: omitting inverse target shear breaks branch equation')
zero('mutation: adding w changes chart Jacobian to s+1', jac(A,B+A**2+w,s,w)-s-1)
assert S.expand(jac(A,B+A**2+w,s,w)-s) != 0
checks.append('mutation: original ramification support no longer valid')

report = {'status':'PASS','field':'Q (identities persist over C)',
          'tested_n':[2,3,5],'checks':len(checks),'profiles':profiles,
          'scope':'Exact displayed examples; uniform n proof is in pivot.md.',
          'non_claims':['No polynomial Keller counterexample','No opposite D bound',
                        'Infinity delta uses genus, not an independent Puiseux oracle'],
          'checks_passed':checks}
Path(__file__).with_name('control-output.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ('status','checks','tested_n','profiles')}))
