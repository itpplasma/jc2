# Quadratic/odd source elimination by an uncancellable affine pole

Author proof, awaiting fresh independent Luna review. B0 remains open.

**Mode / result:** DISCOVER, then REPAIR / genuine narrowing. The complete
23-variable cubic seed is inconsistent. The mechanism proves the uniform
statement below, without a bound on the other source degree or on factor
degrees. It does not cover arbitrary degrees in both source variables.

**Initial read base:** `fee96b67c543684cac7a329bba8dca8c3d714fb7`.
The shared checkout advanced during this work. The exact review base and
worker-only patch digest are in `review-freeze.json`; input hashes and archive
references are frozen in `provenance.json`.

## Exact claim

There are no `P,Q in C[x,y]` satisfying

```text
deg_y(P)=2,   deg_y(Q)=2n+1,   n>=1,
J(P,Q)=P_x Q_y-P_y Q_x=kappa in C*.
```

All lower coefficients in `C[x]` are unrestricted. In particular this excludes
the full seed `P=x^2 y^2+lower rectangle`,
`Q=x^3 y^3+lower rectangle`, with all 23 free coefficients retained.
It also excludes the literal RNS parameter family `r=2, v=1, s` odd and
`s>=3`, for every `u>=1`; exchanging `x,y` gives `r=2,u=1` as well.
This is a scoped family theorem, not a proof of B0 or JC2.

## 1. Leading-row elimination retains both outputs

Write

```text
P=a(x)y^2+b(x)y+c(x),       a != 0,
Q=d(x)y^(2n+1)+lower,       d != 0,
m=2n+1.
```

The coefficient of `y^(m+1)` in the full Jacobian identity is

```text
m a' d - 2 a d' = 0.
```

Therefore `(d^2/a^m)'=0`, so `d^2/a^m` belongs to `C*`; the constants of
the usual derivative on `C(x)` are exactly `C`. At every finite root,
`2 ord(d)=m ord(a)`. Since `m` is odd, unique factorization in `C[x]` gives

```text
a=A h^2,          d=B h^m,
A,B in C*,       0 != h in C[x].
```

Replace `P,Q,kappa` by `P/A,Q/B,kappa/(AB)` and rename the lower
coefficients. This is an invertible target scaling and retains nonzero
constant Jacobian. Hence assume `a=h^2`, `d=h^m`.

Work temporarily in `C(x)[y]=C(x)[z]`, with

```text
w=b/(2h),        z=h y+w,        D=c-w^2,
P=z^2+D,         J(x,z)=h.
```

No source replacement or descent is claimed: this is coefficient elimination
in the localization `C(x)`. Polynomiality of both original outputs will be
reimposed below. Differentiation with respect to `x` in the next formula fixes
`z`. The full Jacobian equation becomes

```text
h [D' Q_z - 2z Q_x] = kappa.                         (1)
```

The coordinate change has introduced only the denominator `h` (and constants
in `C*`). No finite root of `h` is omitted from the later argument.

## 2. A finite recurrence with an arbitrary-degree proof

For every integer `k>=0`, define

```text
R_k(z,D) = sum_(j=0)^k binom(k+1/2,j) D^j z^(2k+1-2j),
c_k      = binom(k+1/2,k) != 0.
```

For `L=D'(x) partial_z - 2z partial_x`, direct cancellation gives

```text
L(P)=0,                 L(R_k)=c_k D^k D'.           (2)
```

This holds for every `k`, not merely the indices replayed by the checker.
Indeed the coefficient recurrence is

```text
2(j+1) binom(k+1/2,j+1)
    = (2k+1-2j) binom(k+1/2,j),       0<=j<k.
```

Now let `Q in C(x)[z]` satisfy `L(Q) in C(x)`. If its degree is `N`, the
coefficient of `z^(N+1)` in `L(Q)` is `-2 q_N'`; hence its top coefficient
`q_N` is constant. For even `N=2k`, subtract `q_N P^k`; for odd
`N=2k+1`, subtract `q_N R_k`. The degree decreases and `L(Q)` remains in
`C(x)`. At degree zero the same equation forces the last coefficient constant.
Induction therefore proves the exact normal form

```text
Q = E(P) + sum_(k=0)^n t_k R_k(z,D),
E in C[t],       t_k in C,       t_n=1.               (3)
```

The normalization of the leading coefficient gives `t_n=1`. Equation (1)
is now equivalent to the single scalar equation

```text
h D' F(D)=kappa,
F(t)=sum_(k=0)^n t_k c_k t^k,       deg F=n.          (4)
```

This eliminates every lower coefficient of the second output using the
full Jacobian equation, not just its leading forms or its restrictions to
individual factors of the actual RNS polynomial `Q^2-P^m`.

## 3. Polynomiality kills every affine pole

Suppose `w` has a finite pole of order `ell>0`. Evaluate (3) at the original
source line `y=0`; then `z=w`, `D=c-w^2`, and `P=c` is polynomial.
The highest power of `w` in `R_k(w,c-w^2)` is `w^(2k+1)`, with coefficient

```text
S_k = sum_(j=0)^k (-1)^j binom(k+1/2,j)
    = (-1)^k binom(k-1/2,k)
    = (-1)^k (2k)!/[4^k (k!)^2] != 0.               (5)
```

The finite binomial-sum identity follows by Pascal's identity and telescoping;
the factorial expression proves nonvanishing for every `k>=0`.
All other terms of `R_k(w,c-w^2)` have strictly smaller pole order because
`c` has no finite poles. Since `t_n=1`, the term of pole order
`(2n+1)ell` in (3) cannot cancel against any lower `R_k` or the polynomial
`E(c)`. Thus `Q(x,0)` would have a pole, contradicting `Q in C[x,y]`.

Consequently `w` has no finite poles, so `w in C[x]` and `D=c-w^2 in C[x]`.
If `D` is constant, (4) says `0=kappa`, impossible. Otherwise write
`d_D=deg D>=1`. Characteristic zero and `deg F=n` give

```text
deg(h D' F(D)) = deg h + (n+1)d_D - 1 >= n >= 1,
```

contradicting the nonzero constant right side of (4). This proves the claim.
Constant `h`, vanishing lower coefficients, all multiplicities of roots of
`h`, constant `D`, and arbitrary `E` were included; no exceptional stratum
was discarded.

## 4. The cubic seed and the failed first variant

For `n=1`, the normal form is particularly small:

```text
Q=z^3+(3D/2+mu)z+lambda P+nu,
h D'(3D/2+mu)=kappa,
Q(x,0)=-w^3/2+(3c/2+mu)w+lambda c+nu.              (6)
```

In the seed, the top `x` coefficients imply `h` is monic linear. Then (6)
also gives the rational-derivative obstruction
`(3D^2/4+mu D)'=kappa/h`, whose right side has a nonzero simple-pole residue.
That already eliminates the complete finite seed.

The first attempted extension used only rational exactness of `dx/h`.
That extension fails for repeated roots: `h=x^5` has the rational primitive
`-1/(4x^4)`. There is even the exact control

```text
P=x^10 y^2+x^4 y,
Q=x^15 y^3+(3/2)x^9 y^2+(3/8)x^3 y-1/(16x^3),
J(P,Q)=-3/16.
```

Here `w=1/(2x)`, `D=-1/(4x^2)`, and the unavoidable pole in `Q` is exactly
the cubic pole in (6). Deleting that pole yields polynomial `Q_trunc` but
`J(P,Q_trunc)=(3/8)x^6 y`, not a nonzero constant. Reimposing polynomiality
of the second output repairs the first variant; increasing the cutoff does not.

## 5. Evidence, interpretation, and remaining gap

`check_certificate.py` differentiates the unrestricted cubic outputs directly
and verifies all five coefficient rows. It independently substitutes the
rational normal form into the original Jacobian, checks the constant
coefficient, and replays (2) and (5) for `1<=k<=12` using rational arithmetic.
The symbolic recurrence and induction above, not that finite replay, prove
the uniform statement. The checker also checks the rational control and its
polynomial truncation, detects the mutation `3/2 -> 1`, and verifies the
whole-source identity `J(P,Q^2-P^3)=2 kappa Q` on the rational control.
A positive polynomial control is `P=x+y^2`, `Q=P+y`, with `J=1` and even
second `y`-degree. `receipt.json` records every check and the executable hash.

This realizes the useful part of **unreviewed idea B0-I133**: distinguish
localized exact-J solutions from polynomial pairs by their common coefficients.
The new restriction is the uncancellable affine pole in the same second output.
No factor-gradient congruence was promoted to a global equality.

**First gap for the B0 consumer:** no comparable normal form and noncancelling
pole coefficient has been proved when the smaller `y`-degree exceeds two.
The recurrence exploits the exact quadratic completion. Its extension to
`deg_y P=2v, v>1`, or general `r,s`, is unsupported.

**Surviving conditional suffix:** a larger-degree normal-form module with a
uniform nonzero leading pole coefficient would impose an actual common-source
polynomiality obstruction; it must retain every lower coefficient and both
outputs before any source-boundary sign application.

**Nonclaims:** no arbitrary-degree inconsistency; no sign for the adjunction
defect; no disappearance of finite ramification; no construction of a
polynomial Keller counterexample; no novelty claim relative to the literature;
no review or controller promotion. Factor degrees need no bound within the
proved quadratic/odd family, but this is not a bound outside that family.

**Next distinct test:** at `deg_y P=4, deg_y Q=5` (full coefficient supports),
construct the analogue of the `C[P]` plus `R_k` module and identify whether
multiple lower generators can cancel the leading affine pole. This tests the
missing structural premise rather than a larger coefficient cutoff.
