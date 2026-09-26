# Independent review: fixed-prefix d=4 J7/W8 elimination

**Verdict: PASS, fixed slice only.** With the earlier coefficients held at
those of the displayed d=4 support-cut control, the two equations cannot both
hold for any polynomial choice of the remaining `b8`. This is not an
all-arrays or whole-branch exclusion.

For the fixed coefficients, coefficient extraction gives

```text
[t^7]J = 8*b8 + U' - 8*rho^2,
[t^8](Q^2-P^3) = 2*(s+1)*b8 + 2*V - 3*s^2*rho^2.
```

The first equation sets `b8=rho^2-U'/8`. Substitution into the second gives

```text
W8 = (2*(s+1)-3*s^2)*rho^2 - (s+1)*U'/4 + 2*V.
```

For the specified control, `rho=S^2`, `S=s^3(s-1)`, so `deg(rho^2)=16`
and its leading coefficient is 1. The term `-3*s^2*rho^2` has degree 18
and leading coefficient -3. The other terms have degrees at most 17, 11,
and 12, respectively, using `deg(U)=11`, `deg(V)=12`. They cannot cancel
the degree-18 term. Thus the fixed prefix has no `b8` repair satisfying
both rows.

The independent reproduction recomputes `U,V` by exact rational
polynomial arithmetic from the control's constants and checks the degree and
leading-coefficient assertions. It passed. The derivation is also directly
checkable from the coefficient products above; no Groebner computation is
used.

**Scope boundary.** The earlier control coefficients and parameters are
fixed throughout. This does not eliminate other legal arrays, other
parameters, or every continuation in the `[3,1]`, `c2 != 0`, even-d branch.
A hostile falsifier to any broader inference is a different earlier prefix
whose own free coefficients make `J7=0` and `W8=0` compatible. The result
under review correctly keeps this possibility open.

Reproduce with `python3 reproduce.py` from this directory. The script uses
only Python's standard-library `fractions.Fraction` and exact polynomial
operations.
