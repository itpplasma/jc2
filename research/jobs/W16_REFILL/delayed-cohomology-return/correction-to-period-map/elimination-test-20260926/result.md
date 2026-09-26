# Elimination test for the full three-root scalar image

**Disposition: exact equivalent criterion; decisive elimination remains uncomputed.**
Consumer: `W16_INTEGRALITY`. Capsule:
`W16_REFILL/delayed-cohomology-return/correction-to-period-map`.

Fix the same three-root `R`, assigned bounds, and scalar coordinate `lambda`
from `componentwise-constancy-20260926/result.md`. Let `x` list every finite
coefficient of the same `P,Q,G` arrays and `kappa`; let `I_full` contain all
power rows, all Jacobian rows `J(P,Q)=kappa`, both literal endpoint membership
substitutions, and fixed leading data. Introduce an inverse variable `v` and
form the polynomial ideal

    K = I_full + (v*kappa - 1) + (z - lambda(x))
        in C[x,v,z].

Let `V_full` mean the underlying localized variety, so nilpotents in the
coefficient equations are discarded. Use its vanishing ideal `sqrt(K)` and set
`E = sqrt(K) intersect C[z]`. This radical elimination ideal decides the
requested componentwise question exactly:

- `E = (0)` iff `lambda` is nonconstant on some irreducible component of the
  full `kappa != 0` locus; its scalar image is cofinite in `A^1`.
- `E != (0)` iff `lambda` is constant on every irreducible component; its
  scalar image is finite (possibly empty).

The ideal `sqrt(K)` is the intersection of the finitely many irreducible
component primes of the full localized variety. If `E` contains a nonzero
polynomial `f`, factor `f` over `C`. On each component domain, `f(lambda)=0`,
so some factor `lambda-a` vanishes identically there; hence lambda is
componentwise constant. Conversely, if lambda is constant with value `a_i` on
each component, the product of the finitely many factors `(z-a_i)` vanishes
on every component and therefore belongs to `sqrt(K)`, making `E` nonzero. If
`E=(0)`, at least one component must therefore have nonconstant lambda; its
image is dense in `A^1`, and Chevalley makes that constructible image
cofinite. This argument works directly with the reduced underlying variety
and does not rely on the unreduced coordinate ring. It retains every
rank-drop component.

This reformulation avoids computing component primes individually and gives a
single exact target for radical elimination or a symbolic certificate. It does not
compute `E`: no finite Gröbner/elimination calculation, relation on the full
rows, or finite nonzero-J family is available here. The zero-J scalar-spanning
family is excluded by `v*kappa-1`. Therefore the three-root image and the
componentwise constancy test remain unresolved. Two-root and positive-genus
scope boundaries are unchanged; this yields no W16 or JC2 conclusion.

## Provenance

Base commit: `ed9230009c89fd517192009ba057ac9b87f4ecdd`.
This is a mathematical reformulation of the full localized coefficient
problem, not a computed Gröbner basis or verifier result. The exact inputs and
prior component criterion are listed in the capsule's
`componentwise-constancy-20260926` packet.
