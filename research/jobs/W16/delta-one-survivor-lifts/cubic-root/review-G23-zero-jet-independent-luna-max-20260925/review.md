# Independent review: cubic-root `G2=G3=0` low-jet branch

**Disposition: PASS WITH SCOPE.** The same-array R2/R3 and J2/J3 derivations
and the stated lower-H contribution check are correct on the frozen slice.
They do not solve the complete membership rows or the later power/Jacobian
system.

## Scope and reconstruction

I checked the fixed `d=6,h=2,k=3` profile with
`A0=alpha*x^18`, `B0=beta*x^27`, `G0=c0*x^12`,
`G1=(kappa*beta/(3*alpha))*x^10`, `lambda=beta^2/alpha^3`,
`A1=B1=0`, and `G2=G3=0`, with `alpha,beta,c0,kappa` nonzero. The same
coefficient arrays are used throughout.

Since `D=28`, the z^2 and z^3 power coefficients vanish. Direct expansion
gives `R2: 2*B0*B2-3*lambda*A0^2*A2=0` and
`R3: 2*B0*B3-3*lambda*A0^2*A3=0`. Both yield
`Bi=(3*beta/(2*alpha))*x^9*Ai` for `i=2,3`.

The J2 row reduces to
`c0*x^11*(8*x*A2'-120*A2)=0`; hence polynomiality forces
`A2=C2*x^15`, and then `B2=(3*beta/(2*alpha))*C2*x^24`.
For J3 the exact equation is

```text
7*A2'*G1 - 10*A2*G1' + 8*A3'*G0 - 9*A3*G0' = 2*kappa*B2.
```

The A2/G1 terms contribute `(5*kappa*beta/(3*alpha))*C2*x^24`.
Thus
`c0*x^11*(8*x*A3'-108*A3)=(4*kappa*beta/(3*alpha))*C2*x^24`.
The unique polynomial solution is
`A3=-(kappa*beta/(3*alpha*c0))*C2*x^13`; the homogeneous equation would
require a monomial of degree `108/8`, which is not an integer. R3 then gives
`B3=-(kappa*beta^2/(2*alpha^2*c0))*C2*x^22`. No step forces `C2=0`.

## Lower-H contribution check

For a term `a_l(s)*t^l` with `a_l(s)=C*(s-a)^n`, substituting
`s=1/u`, `t=u^2*(u*c-1)` gives its coefficient of `c^j` as
`(-1)^(l-j)*binom(l,j)*C*u^(2*l-n+j)*(1-a*u)^n`.
The four terms here have `(l,n)=(10,15),(9,13),(16,24),(15,22)`, so the
P contributions have powers `u^(5+j)` and the Q contributions `u^(8+j)`.
They are polynomials for every marked `a` and every requested `0<=j<=8`.
This verifies only the contributions from `A2,A3,B2,B3`; it does not show
that all other terms in those H rows satisfy membership or can be chosen
consistently with the full array.

## Exact checks and boundary

All 19 artifact/input hashes named by the candidate freeze match, and its
base commit exists. The candidate verifier exits 0; its mutated-B2 control
is detected by R2 and J3. I independently reran the R28-R31 verifier and
the lower-H boundary verifier; both exit 0. The former has no separate
independent-review artifact in this package, so this review treats its rows
as context, not as a promoted conclusion. The exact-profile hostile control
also verifies, but it has `kappa=0` and a different fixed profile; it does
not meet this slice's nonzero-Jacobian hypotheses.

R30/R31, all intervening and remaining power rows, Jacobian rows through
`m=20`, and the complete lower-H rows remain unresolved on the same arrays.
No full pair, obstruction, source transfer, chart admission, or W16
conclusion follows.
