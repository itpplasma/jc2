# B16 m=0 source-open: universal factorization and quadratic-cover half descent

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF, unreviewed**. This is a
continuation of `r7-b16-minimal-route-b-gpt-5-6-sol-20260915.md` and the
one-variable scaling quotient. It treats the exact B16 source-open sector

    m=mu3=0,  b=mu2!=0,  c=[y^2]A!=0

for arbitrary degree and both leading roots. Here `c` is the geometric
Route-B coefficient `[y^2]A`, not the residual-miner constant `q(0)`.

The result is a structural reduction, not a claim that B16 is closed. Its
main new point is a denominator-free universal differential factorization
whose quadratic pullback splits the degree `2d-1` factor exactly in half.
The terminal remaining statement is that the resulting half-system has no
polynomial solution.

```text
TERMINAL CLAIM: no full corrected normalized m=0, b*c!=0 solution.
NEW RESULT:
  (i) after dimensionless normalization the full equation is the universal
      first-order identity (6), independent of d except for degree data;
  (ii) it factors as F L = 1+3H^2+3xH^4;
  (iii) on x=3(1-z^2)/4 there are polynomials U,V of degrees
        2d-1 and 2d-2 with
        F(x(z))=U(z)U(-z),
        L(x(z))=V(z)V(-z)/4,
        U(z)V(z)=2+3(1+z)Hhat(z)^2;
  (iv) the same system carries an exact linear square-class congruence.
FIRST GAP: exclude this half-system uniformly.  The already-known
  Riemann-Hurwitz inequalities are consequences/companions, not closure.
FALSIFIER: a full m=0 source-open GGV solution whose normalized data fail
  any displayed identity or degree statement.
FORBIDDEN: infer emptiness from factorization alone; assume F or L
  squarefree; divide by H, U, V, or a free coefficient; discard z=0;
  confuse c=[y^2]A with m=q(0).
CHECK: check_r7_b16_m0_half_descent.py, symbolic identities and degree guards.
```

## 1. Dimensionless variables

Start with the full corrected normalized equation at `m=0`:

    E = 6(A-q^2/4-b*y/6)^2 - 4*y*A*A'
        - b^2*y^2/6 + b*y*q^2 + 2*b*c*y^3 = 0.          (1)

The marked conditions are

    q(0)=q'(0)=0,  A(0)=0,  A'(0)=b,  [y^2]A=c,         (2)

with `b*c!=0`, `q` monic of degree `d`, and `deg A=2d`.
Put

    x=(c/b)y,
    D=A/y,
    F(x)=D((b/c)x)/b,
    Q(x)=(c/b)^d q((b/c)x),
    psi=c^(2d-1)/b^(2d-2).                                (3)

Then `Q` is monic of degree `d`, `x^2|Q`, and

    F(0)=1,  F'(0)=1,  deg F=2d-1.                        (4)

Define the polynomial

    J=Q^2/(4*psi*x).

Because `x^2|Q`, `J` is polynomial, divisible by `x^3`. Over C choose
`s` with `s^2=psi` and put

    H=Q/(2*s*x),     J=x*H^2.                              (5)

The sign of `s` only changes `H` to `-H`, so every identity below is
independent of that choice. We have `deg H=d-1` and `H(0)=0`. Finally set

    G=F-x*H^2.

No coefficient of the GGV solution has been discarded; (3)-(5) are reversible
on this explicitly named source-open sector.

Substitute (3)-(5) in (1) and divide only by the nonzero scalar
`b^2 y^2`. One obtains the universal equation

    3 G(G-1) + x = 2 F(F+x F'-1).                         (6)

The degree `d` has disappeared from the formula. It remains only in

    deg F=deg G=2d-1,       deg H=d-1.                    (7)

This is useful because the difficult all-degree sector has been converted to
one fixed differential identity with a moving degree.

## 2. Polynomial factorization

Substitute `G=F-xH^2` in (6) and collect. The result is

    2x F F' - F^2 + F - x
      = 3x H^2 (xH^2-2F+1).                               (8)

Since `(1-F)/x` is polynomial by `F(0)=1`, define

    L = 2F' + (1-F)/x + 6H^2.                             (9)

Then (8) is exactly

    F L = 1 + 3H^2 + 3xH^4.                              (10)

This is the first load-bearing new identity. It is not an identity modulo a
partial residual ideal: it is equivalent to the full normalized equation
after the reversible changes above.

Write `n=2d-1`. Then

    deg F=n,       deg L=n-1.                             (11)

To see the second equality at infinity, let `f=lc(F)` and `h=lc(H)`.
The leading coefficient of `L` is `(2n-1)f+6h^2`; (10) gives

    f((2n-1)f+6h^2)=3h^4.                                (12)

Here

    f=a/psi,       h^2=1/(4psi),

so (12) is precisely

    (64d-48)a^2+24a-3=0,                                 (13)

the usual two-root leading equation. Thus no leading branch has been lost.

A second form of (10) is especially rigid. Put `J=xH^2`. Modulo `F`,

    3J^2+3J+x = 0,

hence

    (2J+1)^2 = 1 - 4x/3          in C[x]/(F).             (14)

This statement uses `J`, so it is defined over the coefficient field of the
original normalized solution; the temporary square root `s` is not present.

Consequently, over any characteristic-zero coefficient field `K` containing
the normalized solution coefficients, the norm of `1-4x/3` in `K[x]/(F)`
is a square. If `f=lc(F)` and `n` is odd, this says equivalently that

    4 F(3/4)/(3 f)  is a square in K.                      (15)

The determinant norm interpretation retains nonreduced quotients. Equation
(15) is an arithmetic obstruction, not a complex-field nonexistence theorem.

## 3. Quadratic cover and exact half-factorization

Set

    x = (3/4)(1-z^2),
    Fhat(z)=F(x), Hhat(z)=H(x), Lhat(z)=L(x).              (16)

The involution is `iota:z->-z`. Define

    A_+(z)=2+3(1+z)Hhat(z)^2,
    A_-(z)=A_+(-z).                                       (17)

A direct multiplication gives

    A_+ A_- = 4(1+3Hhat^2+3xHhat^4)
            = 4 Fhat Lhat.                                (18)

Moreover `A_+` and `A_-` have no common nonzero root. Indeed their
difference is `6z Hhat^2`; at a nonzero common root this would force
`Hhat=0`, but then `A_+=2`. A common root can occur only at `z=0`, and is
retained below.

**Theorem 1 (quadratic-cover half descent).** There are polynomials
`U,V in C[z]`, after choosing one member of each involution-paired root
packet, such that

    Fhat = U(z) U(-z),                                    (19)
    Lhat = V(z) V(-z)/4,                                  (20)
    A_+ = U(z) V(z),                                      (21)

and

    deg U = n=2d-1,
    deg V = n-1=2d-2.                                     (22)

No squarefreeness hypothesis on `F` or `L` is used.

Proof. Factor over C. For every nonzero pair `{zeta,-zeta}`, equation (18)
and the preceding no-common-root observation imply that the entire
`Fhat` multiplicity at exactly one sign can be allocated to `A_+`; allocate
its reflected packet to `A_-`. At `z=0`, a root of `Fhat` has even
multiplicity because `Fhat=F(3(1-z^2)/4)`. The two factors `A_+,A_-`
have equal order there, so half of the `Fhat` multiplicity may be allocated
to each; the remaining equal multiplicity belongs to `Lhat`. This constructs
a factor `U|A_+` with `Fhat=k U U^-` and degree half of `deg Fhat`, namely
`n`. Put `V=A_+/U`. Equation (18) then gives
`Lhat=V V^-/(4k)`. Rescale `U` by a square root of `k` and `V` by its inverse.
Equations (19)-(22) follow. QED.

Combining (17) and (21) gives the degree-halved Pell-type identity

    U V - 3(1+z) Hhat^2 = 2.                              (23)

Because `Hhat` is even, reflection gives the exact determinant relation

    (1-z) U(z)V(z)
      -(1+z) U(-z)V(-z) = -4z.                            (24)

The original marked point is visible at both ends of the cover:
`Hhat(1)=Hhat(-1)=0`, hence

    U(1)V(1)=U(-1)V(-1)=2.                                (25)

Thus the full m=0 source-open problem is not merely a root-count problem.
It carries a pair of degree-halved factors linked by (23)-(25) and the
differential norm equation obtained by pulling back (9):

    V(z)V(-z)/4
      = 2 F'(x) + (1-F(x))/x + 6 H(x)^2,
      x=3(1-z^2)/4, F=U(z)U(-z).                          (26)

Equation (26) is the part not seen by a raw Pell factorization.

## 4. Relation to the existing rational-map theorem

Set

    Y=2G-1.

Equation (6) is equivalently

    Y^2-(1-4x/3) = (8/3) F(F+xF'-1).                     (27)

Under (16),

    P_+(z)=Y(x)+z,
    P_-(z)=Y(x)-z,

so

    P_+ P_- = (8/3)Fhat(F+xF'-1),                         (28)
    P_+-P_-=2z.                                           (29)

This is the same Pell-Abel geometry underlying the R8 rational-map
ramification note, but (18)-(26) add the square `Q^2` information which that
root-count argument did not use.

There is an exact linear compatibility between the two factorizations:

    P_+ = 2 Fhat - (1-z) A_+/2.                           (30)

Therefore every factor `U` in (19)-(21) also divides `P_+`. This is an
actual shared half-factor, not a comparison of unrelated covers.

The R8 Riemann-Hurwitz inequalities remain valid, but they are compatible
with squarefree many-point divisors. The new target is instead to show that
no triple `(U,V,Hhat)` with the degree/parity data can satisfy simultaneously
(23) and the differential norm equation (26).

## 5. Why this is a strict reduction

The variables in the original m=0 normalized problem have degree growing
roughly `2d`. Equations (19)-(22) split the central degree-`4d-2` pullback
into one chosen factor of degree `2d-1` and its involutive conjugate. The
square source becomes the single equation (23), while the full differential
content is retained by (26).

In particular, a proposed closure may now work entirely on the `z`-line:
prove that the only polynomial solutions of

    U V = 2+3(1+z)Hhat^2,
    Fhat=U U^-,
    V V^-/4 = 2F_x+(1-F)/x+6H^2,

with `Hhat` even of degree `2d-2`, `deg U=2d-1`, `deg V=2d-2`,
and the marked endpoint data, are the source-zero degenerations. Such a
theorem immediately excludes the m=0 part of `(NB_d)`.

The half-factorization alone does NOT prove this statement; polynomial
Pell-type equations can have nontrivial factorizations, so a Mason or
root-count argument that ignores (26) is insufficient.

## 6. Verification and scope

`check_r7_b16_m0_half_descent.py` checks the universal identities before
any finite-degree specialization, the cover norm, the Pell compatibility,
the leading-root equation, and the odd-degree norm square class. It also
runs coefficientwise polynomial regressions for `d=2..6` and integer degree
guards through `d=79`.

Local replay used while preparing this commit:

    248 PASS, 0 FAIL

under one second. The written factor-allocation proof, not the finite loops,
supplies the all-degree statement.

Both leading roots survive through (13). No positivity or reality is used.
Repeated roots and the `z=0` collision are retained explicitly. No
coefficient other than the already nonzero `b,c` is inverted. The theorem
does not touch the `m!=0` source-open stratum and does not mark B16 closed.

## First gap

Prove the polynomial half-system (23),(26) has no source-open solution for
all `d>=5`; then treat the `m!=0` source-open sector. The preferred next move
is to eliminate `V(z)V(-z)` from (23),(26) and derive a differential equation
for the involutive factor `U`, because that retains the square source and all
multiplicities while reducing the unknown degree by half.
