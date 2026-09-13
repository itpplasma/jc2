# Horizontal scalar and the double-root cubic stratum

13 September 2026. **PROVED HERE with the explicitly QUOTED/CHECKED
arithmetic input; independent Astra/max audit PASS. JC2 remains OPEN.**

The reviewed candidate has SHA256
`74f800109dfefe02513e173761eb37c6c34b21b01ddcd75c16cd37080f499046`;
the independent review has SHA256
`a0a6d9f5c0b11b3280b1e332ba4867c57926a3c5ce275aba40259c8a12d7276a`.
Review base: main `aea7b2796d83a975bcc13291c7d379a384fc6374`.

## Exact statement and evidence classes

Let `P,Q` be original polynomials in `C[x,y]` with
`J_xy(P,Q)=kappa != 0`. Let `p=deg_x P >= 1` and suppose the leading
coefficient `A(y)=[x^p]P` is monic of degree `3p`, with vanishing
coefficient of `y^(3p-1)`. Choose the Laurent root

`a=A^(1/p)=y^3+u*y+v+O(y^-1)`

at `y=infinity`, and put `C=a_+=y^3+u*y+v`.

**Family conclusion:** `C` cannot have one double root and a
distinct simple root.

The algebraic reduction is proved here from the literal Keller identity.
The Mordell-curve fact is QUOTED/CHECKED against the primary curve record
and an unconditional rank computation, not proved here by a new descent
argument. Its full rational group, not a bounded point search, is the input.
The symbol R below denotes an auxiliary one-variable polynomial; the
constructed original-plane source root is denoted D in section 5.

The statement does not assume coprime `p,q`, any finite-tail truncation,
generic nonzero Magnus coefficients, or a Keller mate for an approximate
root. It does not exclude the squarefree or triple-root cubic strata.

## 1. Independent horizontal expansion

Work in the finite algebraic differential field `K=C(y,a)`. Its constant
field under `d/dy` is `C`. Construct

`X=P^(1/p)=a*x+O(1)`

directly as a Laurent series at `x=infinity`, and invert it there. Thus
the full original polynomial `Q` has a Laurent expansion

`Q=sum_(i<=q) b_i(y)*X^i`, with `q=deg_x Q` and every `b_i in K`.

The original Keller identity, in coordinates `(X,y)`, is exactly

`(partial_y Q)|_X = kappa/(p*X^(p-1)*X_x)`.

Since `X_x=a+O(X^-2)`, its first possible nonzero term is
`(kappa/(p*a))*X^(1-p)`. Hence, without discarding any later coefficient,

`b_i'=0` for `i>1-p`, and `b_(1-p)'=kappa/(p*a)`.

Let `h=[K:C(y)]`. This is a cyclic Kummer extension with `h|p` and
automorphisms `sigma(a)=zeta*a`, `zeta in mu_h`. Since the coefficients
of `P,Q` belong to `C(y)`, applying `sigma` to the defining Laurent
expansions gives `sigma(X)=zeta*X` and
`sigma(b_i)=zeta^(-i)*b_i`. Consequently

`sigma(a*b_(1-p))=zeta^p*a*b_(1-p)=a*b_(1-p)`.

This includes `h=1`; there is no assumption that the root field has
degree `p`. Therefore

`R=(p/kappa)*a*b_(1-p) in C(y)`

satisfies the exact rational equation

`R'-(a'/a)*R=1`, where `a'/a=(1/p)*A'/A`.                 (1)

This is an independent horizontal construction; no interchange of a
vertical root expansion and an `x->0` specialization is used.

## 2. Polynomiality and the exact cubic shape

The rational function `R` has no finite pole. At a nonroot of `A`, the
derivative of its highest pole cannot cancel. At a root of `A` of
multiplicity `M>0`, a pole with leading term `b*(y-rho)^k`, `k<0`, would
produce in (1) the nonzero coefficient `(k-M/p)*b` at order `k-1`.
Thus `R` is polynomial.

At infinity `a'/a=3/y+O(y^-3)`. Equation (1) excludes `deg R>3`, because
the leading coefficient of its left side is multiplied by `deg R-3`.
Now use `(R/a)'=1/a` and

`1/a=y^-3+0*y^-4+O(y^-5)`.

If `tau` is the coefficient of `y^3` in `R` (possibly zero), comparison
of the powers `y^-2,y^-3,y^-4` in this equation gives exactly

`R=tau*C-y/2`.                                          (2)

For clarity, writing `R=tau*y^3+r2*y^2+r1*y+r0` gives
`r2=0`, `r1=tau*u-1/2`, `r0=tau*v`. If `tau=0`, equation (1) yields
`a'/a=3/y`, so the monic branch is `a=y^3` and `C=y^3`. Therefore the
double-plus-simple stratum requires `tau!=0`. For the rest of the
exclusion argument assume `tau!=0`, so R is cubic.

Every root of this cubic `R` is simple. Otherwise at a root of
multiplicity at least two, `(R'-1)/R=a'/a` would have a pole of order
at least two, whereas the logarithmic derivative `A'/A` has only simple
poles. Every root of `A` is a root of `R` as well.

At each of the three distinct roots `rho_i` of `R`, let `M_i` be the
multiplicity of `A` there, allowing `M_i=0`, and put `lambda_i=M_i/p`.
Then

`lambda_i = 1-1/R'(rho_i) in Q_(>=0)`,                    (3)

`sum lambda_i=3`, and `sum lambda_i*rho_i=0`.              (4)

The last equality is the missing `y^-2` coefficient in `a'/a`; it uses
the depression of `A`, not a genericity choice. Also `sum rho_i=0` by
(2). All zero multiplicity strata are retained. In particular, one
must not replace `lambda_i>=0` by `lambda_i>0`.

## 3. The double-plus-simple cubic forces rational roots

Assume `C=(y-eta)^2*(y+2*eta)`, `eta!=0`, which is every monic depressed
double-plus-simple cubic. Substitute `y=eta*z` and replace `R` by
`R(eta*z)/eta`. Its shape is now

`R(z)=t*(z^3-3*z+2)-z/2`, with `t=tau*eta^2 != 0`.

The derivatives at roots and all the rational residues `lambda_i` are
unchanged by this rescaling. Relabel the three roots `rho_i`. They obey

`sum rho_i=0`, `rho_1*rho_2*rho_3=-2`,
`sum lambda_i*rho_i=0`.

The rational vectors `(1,1,1)` and `(lambda_1,lambda_2,lambda_3)` are
linearly independent: otherwise (4) would make every `lambda_i=1`,
contradicting (3). Their common kernel is a one-dimensional rational
space. Hence `rho_i=q_i*z0`, where `q_i in Q` and `z0!=0`. The product
condition makes every `q_i` nonzero, and distinctness of the roots makes
the `q_i` distinct.

Equation (3) says `R'(rho_i)` is nonzero and rational. Since

`R'(rho_i)=t*z0^2*product_(j!=i)(q_i-q_j)`,

we obtain `t*z0^2 in Q*`. Write the monic cubic `R/t` as
`z^3-B*z+2`, where `B=3+1/(2*t)`. Its roots give

`B/z0^2 = -sum_(i<j) q_i*q_j in Q`.

Thus

`3/z0^2 = B/z0^2 - 1/(2*t*z0^2) in Q*`,

and `z0^2 in Q*`. The product gives `z0^3 in Q*`; consequently
`z0=z0^3/z0^2 in Q*`. All three distinct roots `rho_i` are rational.

## 4. The exact arithmetic input and contradiction

**QUOTED/CHECKED fact:** the full Mordell-Weil group of

`E: Y^2=X^3+1`

over `Q` is `Z/6`, generated by `(2,3)`. Its rational points are exactly
`O`, `(-1,0)`, `(0,+/-1)`, `(2,+/-3)`.

The [LMFDB curve record](https://www.lmfdb.org/EllipticCurve/Q/36/a/4)
identifies this exact equation as 36.a4 (Cremona 36a1), with rank zero,
torsion group Z/6 and generator (2,3). Its
[underlying data](https://www.lmfdb.org/EllipticCurve/Q/data/36.a4)
gives rank bounds [0,0] and torsion generator [2:3:1].
These refer to the full rational group, not just the displayed integral
points. The sources were checked on 13 September 2026.

Both the independent reviewer and controller reproduced the following in
PARI/GP 2.17.4:

```text
E=ellinit([0,0,0,0,1]);
ellrank(E)
[0, 0, 0, []]
elltors(E)
[6, [6], [[2, 3]]]
vector(6,k,ellmul(E,[2,3],k-1))
[[0], [2, 3], [0, 1], [-1, 0], [0, -1], [2, -3]]
```

The [official ellrank documentation](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank)
specifies unconditional lower and upper rank bounds from 2-descent and
Cassels pairings. Their equality at zero settles the rank here; no BSD
assumption, analytic-rank approximation or finite point-search cutoff is
used. The quoted full-group computation remains distinct from the
algebraic proof in this note.

There cannot be three distinct rational numbers `a,b,c` with sum zero
and product `-2`. Indeed, put `u=a+b=-c!=0`, `v=a-b`. The product gives
`ab(a+b)=2`, hence `u*(u^2-v^2)=8`. Then

`X=-2/u`, `Y=v/u`

is a rational point of `E`, with `X!=0`. The point `(-1,0)` gives
`(a,b,c)=(1,1,-2)`. The points `(2,+/-3)` give its permutations.
The point at infinity and the points with `X=0` cannot arise from the
finite nonzero `u`. Every possibility has repeated entries, contrary
to the three simple roots established in Section 2. This proves the
family conclusion using the stated checked arithmetic input.

## 5. Literal source-model attachment

For the active cubic source model the original rectangle has
`deg_x P=p`, leading corner `x^p*y^(3p)`, and a monic depressed vertical
root whose polynomial part is

`D=(P^(1/p))_+=x*C(y)-c*y+d0`.

For an explicit coefficient-ring argument put w=1/y, t=1/x and

    H(t,w)=P/(x^p*y^(3p)) in C[t][[w]], H(t,0)=1.

The rectangle supplies the nonnegative t powers; the pure leading
y coefficient supplies H(t,0)=1. The unique root H^(1/p) has coefficients
in C[t]. The full vertical root is x*y^3*H^(1/p). Its coefficient of x^1
is obtained by setting t=0 in H^(1/p), which commutes with the unique
formal root. Consequently

    [x^1]P^(1/p)=y^3*H(0,1/y)^(1/p)=([x^p]P)^(1/p)=a(y).

Every fixed w coefficient involves only a finite polynomial in t. Taking
the polynomial part in y therefore gives [x]D=a_+=C(y), without exchanging
uncontrolled infinite expansions.

Thus this note's `C` is the actual constructed cubic, not an arbitrary
member of the universal surface's cubic pencil. No field identity for
arbitrarily changed pencil members is claimed or used. It requires no
extra source or target multiplication and retains all original
polynomial coefficients. Neither global degree minimality nor the
right-factor theorem is needed for this particular exclusion.

## Controls and nonclaims

The cheapest falsifiers are: a failure of the horizontal first-scalar
coefficient or Kummer character calculation; a surviving finite pole
of `R`; an overlooked multiple root or zero-multiplicity stratum; a
failure of the rational-kernel/rational-scale argument; or a mismatch
between the quoted elliptic curve and its full rational group. These
are exact universal obligations, not finite computational tests.

Run `python3 research/general-pq-carry-20260911/check_horizontal_cubic_controls.py`.
Its original polynomial Keller controls check the first scalar, including
p=1 and a nonzero later term. Rational-only controls retain Kummer degrees
h=p and h<p, zero multiplicities, squarefree C and the triple-root
tau=0 stratum. A support control checks the literal coefficient extraction
while retaining a nonzero x*y^(-1) tail. These finite checks do not prove
the rank-zero statement or the universal exclusion.

This theorem does not identify D with a target polynomial, construct a
smaller Keller pair, eliminate the squarefree or triple-root cubic strata,
or prove the unrestricted conjecture. The displayed rational companions
in the checker are not polynomial Keller counterexamples.
