# R30 note 12 — Luna review of the two-smooth-root leakage obstruction

19 September 2026. **INDEPENDENT-PASS, EXACT-FINITE-MODEL-SCOPED.** The
review is frozen at base
`a35089fc6da05460c9a306d4724036e80a672731` and candidate commit
`6df88c8242e7577293ded2ea2499f29e3eaeb135`.

Reviewed-file SHA-256 digests:

```text
11-two-smooth-hermite-leakage-obstruction.md
382dc6e9be4c95998a447fcf36ba14505d1021a2c6a7b20d27b057cbde8687d4

check_two_smooth_hermite_leakage_obstruction.py
ed025bd8f1fd1f4047fe77e0c4e033ce1acec9c9db200c2d5914b5af7aa75cc9
```

## Replay

```text
python3 research/r30-general-polar-rules/check_two_smooth_hermite_leakage_obstruction.py

PASS R30 two-smooth-root Hermite leakage obstruction
K_C -2*gamma*h**3*lam/(delta*(delta + gamma*h))
legal witness (h,gamma,delta,lambda)=(1,1,1,1): K_C=-1
degree-2 B specialization gamma=0: K_C=0 identically
scope: A=u^2(u-h)^2, cubic B, quadratic C, fixed s^3 lambda
```

## Audit and verdict

**PASS at the stated finite-model scope; no repair is required.** For either
root, `A2=h^2` is a unit on `h!=0`, so the critical equation has a unique
smooth Hensel graph. Direct expansion gives

```text
g1 = 3*B0
g2 = 2*C0-B1^2/(2*A2)
g3 = lambda-B1*C1/(2*A2)+B2*B1^2/(4*A2^2)-A3*B1^3/(8*A2^3).
```

The built-in zeros `B(0)=B(h)=0` handle `g1`. Solving `g2=g3=0` uses only
`A2` and `B1`; it yields the four value/derivative conditions for the global
quadratic `C`. The checker’s local extraction verifies the formulas at both
roots, including the signs of `A3`, `B1`, and `B2`.

All divisions are legal on
`h*gamma*delta*(delta+gamma*h)*lambda!=0`: `h` makes the roots distinct and
`A2` invertible, while `delta` and `delta+gamma*h` make the two `B1` pivots
nonzero. Neither `gamma` nor `lambda` is divided by; their nonvanishing is
needed for the cubic-B model and for the final residual to be nonzero.

The quadratic Hermite functional
`2(C(0)-C(h))+h(C'(0)+C'(h))` vanishes identically for every quadratic `C`.
Substitution of the forced local data gives

```text
K_C=-2*gamma*h^3*lambda/(delta*(delta+gamma*h)),
```

which is nonzero throughout the legal locus, so the four lower-contact
conditions cannot hold at both smooth roots. The checker also verifies the
legal rational witness.

The failure strata are correctly retained rather than divided away. When
`gamma=0`, `B` drops to degree two and the residual is identically zero; when
`delta=0` or `delta+gamma*h=0`, one `B1` pivot vanishes and this chart is not
legal; `h=0` collides the roots; and `lambda=0` removes the leakage that makes
the residual nonzero. If `C` is allowed degree three, its four Hermite data are
interpolable and this particular obstruction disappears. These are exact
scope boundaries, not contradictions.

The result is only the displayed characteristic-zero finite model
`A=u^2(u-h)^2`, cubic `B`, quadratic `C`, and fixed nonzero `s^3` leakage. It
does not supply a source-to-normal-form bridge, native rectangle, global polar
budget, later-contact obstruction, or JC2 conclusion. No authoritative files
were edited.
