# R30 note 11 — Luna review of the contact-staircase/Hermite checkpoint

19 September 2026. **INDEPENDENT-PASS, EXACT-COMPUTATION-SCOPED.** The
review is frozen at base
`77b910fe997f8d6eb02fc674981da95162ed3fe2` and candidate commit
`8c9e5fedbe84c51a726f70b37c3b00dd0c51bd4d`.

Reviewed-file SHA-256 digests:

```text
10-contact-staircase-hermite.md
f859ccdb160f70f43231e62046d01e8d3ed1eac833be932775de23512b807e0d

check_contact_staircase_hermite.py
8689bc70cdbb42a52e2c03eedad48b0ef2bc7d45cde77659967f499df7516f0b
```

## Replay

```text
python3 research/r30-general-polar-rules/check_contact_staircase_hermite.py

PASS R30 smooth contact staircase/Hermite compatibility checkpoint
newest-band shifts: n=2 -> +2R(c), n=3 -> +R(c), n=4 -> 0, n=5 -> -R(c)
quadratic Hermite relation: 2(B(a)-B(c))+h(B'(a)+B'(c))=0
q3 position-honest shared data satisfy the relation identically
scope: smooth double-root branch and degree-two band only
```

## Audit and verdict

**PASS at the stated scope; no repair is required.** If `F=Psi_v` and
`F_v(0,alpha)=A''(alpha)` is a unit, the formal/analytic implicit-function
theorem gives a unique smooth graph. Along it,
`phi'=Psi_s`, so `g=M*phi-s*phi'` and `g_n=(M-n)*phi_n`. Adding
`s^n R(v)` changes the graph only at order `s^n`; because `Psi_v=0` on the
old graph and `A'(alpha)=0`, its first new value is exactly `R(alpha)`.
Thus the newest-band shift is `(M-n)R(alpha)`, with the genuine Euler rank
drop at `n=M`, not an illicit division.

The checker reconstructs the literal q3 `[3,2,1]` double-root source. Its
Hensel pivot is `F_t(0,0)=-2*h^3*q`, and the imported position-honest source
identifies `C0` as the local value of the order-two `C` band and `d0` as the
constant parameter whose local `D` value is `d0-b*c`. Hence the checked pivots
`partial(g2)/partial(C0)=2` and `partial(g3)/partial(d0)=1` are the expected
`M-2` and `M-3`; the order-four shift vanishes by Euler resonance. The
extra-band tests correctly show that only the constant value at the root can
enter the newest coefficient, including the order-five shift `-R(c)`.

For a quadratic band, the four value/derivative data at `a` and `c=a+h`
have the checked left-null relation
`2(B(a)-B(c))+h(B'(a)+B'(c))=0`. Substitution of the actual position-honest
q3 band `B(c+t)=m*t+b*t^2`, including the shared allocation `m=b*h`, is an
identity. This is a compatibility constraint, not an obstruction or a
dimension-count claim.

The exact scope remains essential. The q3 partition additionally has the
separation `h+q!=0`; the imported literal dependency records it, while the
local Hensel denominator uses only `h*q`. The checker therefore remains valid
for its smooth graph calculation, but no collision chart is silently included.
The lemma does not apply to triple-root branches (`A''=0`), does not construct
the later native bands or their simultaneous jets at multiple smooth roots,
and does not prove a universal contact cap or any JC2 closure. The first open
bridge is precisely that later source-band/Hermite compatibility construction.
No authoritative files were edited.
