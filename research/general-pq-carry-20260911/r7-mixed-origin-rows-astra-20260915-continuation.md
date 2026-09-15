# R7-2 continuation: cyclic mixed-sector exclusion

GPT-6 Astra Pro, 15 September 2026. **AUTHOR PROOF, not independently reviewed.**
This continues `r7-mixed-origin-rows-astra-20260915.md`. All full-solution
statements assume the corrected normalized polynomial GGV system over C,
`c=0`, `b!=0`, `d>=3`, with both leading roots retained. The unrestricted
mixed-divisor theorem and B16 remain OPEN.

```text
TERMINAL: exclude arbitrary mixed contact/noncontact divisors by full origin rows.
ESTABLISHED HERE: cyclic support congruence/covariance and an unbounded
  two-orbit exclusion at m=0, including arbitrarily many non-real locations.
FIRST GAP: incompatibility for arbitrary noncyclic complex profiles.
FALSIFIER: a full normalized solution in the explicitly excluded family.
FORBIDDEN: positivity for arbitrary complex measures; assuming root reality;
  dropping repeated roots, either noncontact A-type, or either leading root.
CHECK: check_r7_mixed_origin_rows_cyclic.py; exact SymPy regressions only.
```

## 1. Cyclic support and covariance

Assume `q=y^k h(y^ell)`, `ell>=2`, and `b!=0`. Give the coefficient of
`y^(2d-r)` in `A` weight `r`. The descending high-row recurrence is triangular,
and its new-coefficient multiplier is nonzero at both roots of the mandatory
leading equation. Since every coefficient of `q` has weight divisible by
`ell`, all positive coefficients of `A` vanish unless their weight is congruent
to `2d-1 (mod ell)`, except the marked coefficient `A'(0)=b` of weight
`2d-1`. Therefore

    ell | (2d-1).                                                (1)

For `m!=0`, `k=0` and `ell|d`; together with (1) this gives `ell|1`, a
contradiction. Thus every nontrivial cyclic profile is excluded in the
`m!=0` stratum.

For `m=0`, (1) is equivalent to `ell|(2k-1)`. If this holds, write
`2d-1=ell M`. The same uniqueness in the high-row recurrence gives

    A(y)=y a_*(y^ell),       T(y)=y^(ell-1)t_*(y^ell),
    q(y)^2 T(y)=W(y^ell).                                    (2)

Indeed for every `ell`th root of unity `omega`, the normalized polynomial
`omega^(-d)q(omega y)` equals `q(y)`. The transformed A has the same high
rows, the same `b`, and the same leading coefficient because (1) holds;
uniqueness forces `A(omega y)=omega A(y)`. Formula
`T=(1-C/(4A))/(2y)` gives (2). Contact/simple/regular A-types are therefore
constant on each nonzero cyclic orbit. No coefficient is assumed nonzero
except those fixed by the normalization.

## 2. Two cyclic orbits at maximal origin order

**Theorem.** For every odd integer `ell>=1` and every `e,f>=1`, there is no
full solution with

    m=0,   k=(3ell+1)/2,
    q=y^k (y^ell-alpha)^e (y^ell-beta)^f,
    alpha*beta*(alpha-beta)!=0,                              (3)

and a mixed divisor. Both leading roots and both noncontact A-types are
included. For `ell>=3`, this excludes `2ell` distinct nonzero locations,
not a literal two-location or real-ray configuration in y.

Proof. For `ell>1`, (1)-(2) apply; for `ell=1` they are tautological. A mixed
profile has one contact orbit and one noncontact orbit; rename them alpha and
beta. Put `z=y^ell`, `h=(z-alpha)^e(z-beta)^f`, and

    q^2 T=W(z),   M=3+2e+2f,   K=M theta,   theta^2=d/3.       (4)

The exact origin order `ord_y(q^2T)=4k-2=6ell` gives `ord_0 W=6`.
`W` has degree M and leading coefficient theta, so K is real and nonzero at
both leading roots, although alpha,beta and the coefficients need not be real.

At the contact orbit the reviewed principal part gives
`q^2T+2b/3=-2qq'+O((y-a)^(2e))`. Since `z=y^ell` is unramified at every
nonzero orbit point and

    qq'=z^3 h(z) (k h(z)+ell z h'(z)),                       (5)

we obtain at z=alpha

    ord_alpha(W+2b/3)=2e-1,
    LC_alpha(W+2b/3)=-2 ell e alpha^4(alpha-beta)^(2f).       (6)

At a regular noncontact, `ord_beta W>=2f`. At a simple-A noncontact, the
physical residue of T is one, hence

    ord_beta W=2f-1,
    LC_beta W=ell beta^4(beta-alpha)^(2e).                    (7)

The factors ell in both (6) and (7) are essential ramification factors.

### Regular noncontact

Degree counting saturates W', hence

    W'=K z^5(z-alpha)^(2e-2)(z-beta)^(2f-1).                 (8)

Comparing (6) gives

    K alpha=-ell E0(alpha-beta),  E0=2e(2e-1)>0.             (9)

Thus beta/alpha is real. Normalize beta=1. Since W(1)=W(0)=0,

    0=integral_0^1 K z^5(z-alpha)^(2e-2)(z-1)^(2f-1) dz,

but apart from nonzero K the integrand is strictly negative almost everywhere;
an interior real alpha only contributes an even-order zero. Contradiction.

### Simple-A noncontact

Now

    W'=K z^5(z-alpha)^(2e-2)(z-beta)^(2f-2)(z-gamma).        (10)

With `Ktilde=K/ell`, comparison with (6)-(7) gives

    Ktilde alpha(alpha-gamma)=-E0(alpha-beta)^2,
    Ktilde beta(beta-gamma)=F0(beta-alpha)^2,
    F0=2f-1>0.                                               (11)

Normalize alpha=1 and write r=beta. Eliminating gamma yields

    E0 r^2+(F0-E0-Ktilde)r-F0=0.                             (12)

Its discriminant `(F0-E0-Ktilde)^2+4E0F0` is strictly positive, so r and
gamma are real. This derives reality in the quotient; it is not an assumption
on the original `2ell` locations.

Normalize beta=1. The identity W(1)=W(0)=0 makes gamma the mean of z for

    w=z^5(1-z)^(F0-1)(z-alpha)^(2e-2),  0<z<1.

Thus `0<gamma<1`; (11) gives `Ktilde>0` and `0<alpha<gamma`. Eliminating
Ktilde gives

    gamma=(E0+F0 alpha^2)/(E0+F0 alpha),
    F0 gamma^2-4E0(1-gamma)
      =F0(E0(1-2alpha)-F0 alpha^2)^2/(E0+F0 alpha)^2 >=0.    (13)

Set `n=e-1`, `p=(z-alpha)^n`, `w0=z^5(1-z)^(F0-1)`. The Jacobi operator

    L0 p=-z(1-z)p''-[6-(F0+6)z]p'

is self-adjoint in the positive w0 inner product and triangular on degree
`<=n`, with eigenvalues `j(j+F0+5)`. Therefore

    integral z(1-z)w0(p')^2 <= n(n+F0+5) integral w0 p^2.   (14)

Writing `delta=1-gamma`, integration of `(z^6(1-z)^F0 p^2)'` followed by
Cauchy-Schwarz gives, for n>=1,

    F0 gamma^2/delta < 12+4n(n+F0+5)/F0
                      <=4n^2+24n+12
                       <16n^2+24n+8=4E0.                    (15)

For n=0, `gamma=6/(F0+6)` and the left side is `36/(F0+6)<8=4E0`.
Both contradict (13). This proves the theorem. QED.

For `e=f=1`, odd `ell>=3`, the labels are
`h=j=u=ell`, `k=(3ell+1)/2`, `d=(7ell+1)/2`; the R6 degree bound permits
both noncontact types. Thus this is a genuine new full-row exclusion, not a
restatement of the older budget. The first example is `ell=3,k=5,d=11`, a
mixed six-location profile.

## First gap

For general complex mixed divisors, neither the origin Toeplitz system nor the
root moments force the locations into a real quotient. The source hierarchy
therefore does not yet imply that some complete residual row is nonzero for
every noncyclic profile. In particular generic aperiodic mixed families in
both m strata remain open. The `bc!=0` stratum is outside this packet.

## Controls

The argument uses the full high rows before invoking cyclic covariance and
uses the exact marked-origin order before positivity. It does not infer a
perfect power, discard repeated roots, translate y, or use a finite-degree
scan as the proof. The degree-48 polynomiality-only control is noncyclic and
is not touched by this theorem; the parent note rejects it independently at
the original y^6 row. Homogeneous `b=0` solutions lie outside the hypotheses.
