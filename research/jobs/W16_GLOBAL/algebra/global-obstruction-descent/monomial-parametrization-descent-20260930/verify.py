#!/usr/bin/env python3
"""Exact corroboration of the named families; not a universal proof."""
import json
from pathlib import Path
import sympy as S

u, c, z, a, b = S.symbols('u c z a b')
checks = []


def check(label, condition):
    assert condition, label
    checks.append(label)


def jac(p, q):
    return S.expand(S.diff(p, u)*S.diff(q, c)-S.diff(p, c)*S.diff(q, u))


for m in range(1, 4):
    for ell in range(1, 4):
        # Integrate at fixed A independently of the displayed source formula.
        qa = S.integrate((a-c**ell)**m, c)
        p = u+c**ell
        q = S.expand(qa.subs(a, p))
        check(f'constant alpha: m={m},ell={ell}', jac(p, q) == u**m)
        cert = S.Poly(qa-b, c)
        check(f'constant leading: m={m},ell={ell}',
              not cert.LC().free_symbols)
        for n in (2, 3):
            pn, qn = p.subs(u, u**n), q.subs(u, u**n)
            check(f'descent: n={n},m={m},ell={ell}',
                  jac(pn, qn) == n*u**(n*(m+1)-1))

for m in range(1, 6):
    for ell in range(1, 4):
        rhs = S.Poly((z-c**ell)**m, z, c)
        resonant = [(powers, coef) for powers, coef in rhs.terms()
                    if powers[0] == powers[1] and coef]
        if resonant:
            check(f'resonance detected: m={m},ell={ell}', m % (ell+1) == 0)
            continue
        qz = S.expand(sum(coef*z**i*c**j/S.Integer(j-i)
                         for (i, j), coef in rhs.terms()))
        p = c*(u+c**ell)
        q = S.expand(qz.subs(z, u+c**ell))
        check(f'linear alpha: m={m},ell={ell}', jac(p, q) == u**m)
        cert_c = S.Poly(S.cancel(c**m*(qz.subs(z, a/c)-b)), c)
        cert_z = S.Poly(S.cancel(z**(m*ell)*(qz.subs(c, a/z)-b)), z)
        check(f'two monic certificates: m={m},ell={ell}',
              cert_c.degree() == m*(ell+1) and
              cert_z.degree() == m*(ell+1) and
              not cert_c.LC().free_symbols and not cert_z.LC().free_symbols)
        check(f'whole identities: m={m},ell={ell}',
              S.expand(cert_c.as_expr().subs({a:c*z, b:qz})) == 0 and
              S.expand(cert_z.as_expr().subs({a:c*z, b:qz})) == 0)

# Noncollapsed critical image is essential: this exact power-Jacobian map
# has a whole affine line over (0,0), so cannot be finite.
check('collapsed boundary has full positive-dimensional fibre',
      jac(u, u**3*c) == u**3 and
      (u**3*c).subs(u, 0) == 0)
check('constant-term resonance rejects mutation',
      S.Poly((z-c-1)**3, z, c).coeff_monomial(1) != 0)

output = {'scope': 'declared bounded families and mutations only',
          'passed': len(checks), 'failed': 0, 'checks': checks}
Path(__file__).with_name('checks.json').write_text(json.dumps(output, indent=2)+'\n')
print(json.dumps({'passed': len(checks), 'failed': 0, 'scope': output['scope']}))
