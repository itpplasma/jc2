# Independent Luna audit: ADM singular-residue admission packet

22 September 2026.  This review is independent of the author packet and
does not edit or promote any authoritative file.

## Frozen input

The candidate is frozen at author commit
`2eaebcb90cfb989d067e3c263019309fcad6103b` (parent
`0a5435737770523d438eefddfef3ce7ca46a5bb9`).  The six packet files were
unchanged at the live checkout when reviewed.  The principal hashes are:

```text
02-result.md       cadf1180cff2edf757c600c4ae734f61f03b4faebe81f9c6fa8a80e3687f066b
check_controls.py  0c85f20f3c224f7de42dfad6af6cd1dd62dd1a8a69e3ec2c23ca7e0f3fa5384c
local_admission.py 1d3ca7fb4f5dda72b59b889bf75febf935a0b48857fc7adbd03158d0d0515347
```

I reviewed `02-result.md` Sections 0--7, the target/bridge file, and the
author controls.  The source-index/C126/C201--202 and BGV imports were used
only at the scopes stated in the packet and in their existing reviews.  The
new review oracle is
`review-luna-20260922/independent_oracle.py`.

## Verdict

**PASS WITH SCOPE.**  No unsupported load-bearing implication was found in
Theorems A, B, C, or D after retaining their stated actual-source and BGV
hypotheses.  The packet is an admission/filter theorem, not an exclusion of a
Keller source.  The B0 chart construction is conditional on the quoted BGV
Theorem 11.2(3.a),(3.c),(5)--(7) adapter; this audit does not independently
promote that external theorem into the literature registry.

The first unresolved implication remains exactly the author's one: turning a
surviving S1/S2/S3 record into a contradiction or an actual same-frame source
core.  None of the smallest survivors is a constructed Keller map.

## Evidence and replay

The supplied exact controls replayed with Sage's Python environment:

```text
sage -python -B check_controls.py       exit 0
sage -python -B local_admission.py      exit 0
```

The final explicitly labelled “control C chart germ” row is intentionally
false in the author output; the positive `(2,3), f=2, alpha=3` germ used by
D2 is a different row and has Jacobian `-3/4 u^2`.

I independently ran:

```text
sage -python -B review-luna-20260922/independent_oracle.py
PASS independent ADM oracle checks=19
```

That oracle independently checks the deck stabilizer and primitive/faithful
congruences, the deliberate non-primitive `(q,n,k)=(4,6,2)` mutation, the
alpha-2/3 leading-jet predicates and four positive germs, five negative local
rows, and the reducible pointwise ledger rearrangement.  These are finite
behavioral checks only; they do not verify a Keller source or BGV.

## Theorem A: residue degree

The local identification used at a missing point `z` is consistent with the
reviewed C126 orbit interface.  Near a generic point of the distinguished
branch, the `f_z` points of `M_j` contribute `f_z` disjoint alpha-cycles;
the retained points in the same orbit are fixed.  Thus

```text
|O_z| = alpha_j f_z + r_z,
j_z   = (alpha_j-1) f_z.
```

Combining this with the reviewed full-germ meridian generation gives

```text
r_z=(m_beta-1)(alpha_j-1)f_z-(f_z-1)-b_z,
b_z>=0.
```

The direction of the inequality is correct: the `m_beta` branch meridians
generate a transitive action on the actual local orbit, so the sum of their
cycle indices is at least `|O_z|-1`.  This is not an abstract passport
argument; it uses the C126 distinguished branch, retained labels, and one
connector frame.

Over a smooth branch the reviewed cyclic local model forces `f_z=1` and
`r_z=0`.  Hence every finite critical point of the polynomial
`h_j:A^1 -> A^1` lies over a singular normalization branch.  In
characteristic zero the finite ramification sum is `f_j-1`; if there is only
one singular branch value, the fibre-count equalities force one point with
local degree `f_j`, and the derivative has one root of multiplicity `f_j-1`.
The pure-power conclusion follows.  No infinity ramification is counted a
second time.

Therefore A1--A3 pass at the actual-source scope.  They do not say that a
higher-residue prime exists, and they do not exclude the S1 sector.

## Theorem B: singular chart

### B0--B2: base change and quotient point

For a source coordinate with `v_M(x)=-q`, the Kummer base change
`w^q=x` has affine part `A^2_{w,y}`.  At the generic point of `M_j`, if
`1/x=pi^q v` with `v` a unit, then

```text
rho=1/(w*pi),   rho^q=v
```

so the normalized base change is etale there in characteristic zero.  The
BGV sphere-like-surface theorem supplies the affine `A^1`-bundle chart over
the chosen boundary component and hence

```text
x=u^(-q),  y=u^n(c-beta(1/u)),  n=q+alpha_j.
```

The affine torsor condition supplies a nonzero coefficient with
`1<=k<=n-1`; terms of degree at least `n` are not silently deleted when the
source coordinate changes only by `p(x)`.

For `g=gcd(q,{n-k:b_k!=0})`, direct deck-action computation gives the
stabilizer order `g` and action

```text
(c,u) -> (eta^n c, eta^(-1)u),   |eta|=g.
```

If `d=gcd(g,n)>1`, a nontrivial stabilizer subgroup fixes the generic
boundary line pointwise, contradicting the generic etaleness of the Kummer
cover.  Thus `gcd(g,n)=1`, equivalently the stated primitivity condition.
The unique fixed point on the boundary line is `c=0`.  The action has no
pseudo-reflection, so the quotient point is exactly

```text
1/g(1,-alpha_j mod g),
```

and it is singular iff `g>=2`.  This proves B0--B2, conditional on the
quoted BGV affine-cover/line-bundle theorem.  The conclusion is local to
`Y_j`; it does not assert that the whole `Y` is smooth.

### B3--B5: arithmetic and position

Since `g|q` and `n=q+alpha_j`, the stabilizer gives
`g|(alpha_j-k)` for every beta exponent and `gcd(g,alpha_j)=1`.  The
invariant-monomial argument for the polynomial chart map is sound.  A
`u^(alpha_j-1)c^0` Jacobian coefficient must pair a `u^r` monomial with a
`u^{r'}c` monomial.  Invariance gives `g|r`, `g|n-r'`; neither exponent can
be zero because `gcd(g,n)=1`.  Since `r+r'=alpha_j`, this yields

```text
alpha_j >= g+1.
```

Thus `2<=g<=alpha_j-1`, and index two indeed cannot have a singular `Y_j`.

The pole-order statement is valid for **source coordinate functions** with a
pole along `M_j`: applying the BGV Kummer construction to another such
coordinate gives the same local link fundamental group, whose order is the
intrinsic `g`; hence `g` divides its pole order.  It should not be read as a
claim about an arbitrary polynomial function without a coordinate/fibration
hypothesis.

Finally, smoothness over a smooth image branch places the quotient point over
a singular branch, and the quotient chart restriction is
`Pi(c,0)=nu o h_j o (c->c^g)`.  Its tangential degree is therefore
`g f_{z_s}`, so D applies on the smooth cover chart, with the stated extra
invariance condition.  This direction is correct; the cover germ is not
silently identified with a smooth point of `Y_j` itself.

## Theorem C: several primes and reducible support

C1 is a componentwise consequence of BGV's at-most-one-singular-point result
and the pairwise disjoint missing primes.  Singularities on distinct `M_j`
cannot be identified because the primes are disjoint.

For C2, the reviewed source-index ledger gives

```text
mu-1=sum_i(e_i+I_i J_i)-sum_(y,beta)L_(y,beta),
L_(y,beta)=(c_i-t_(y,beta))+sum_z b_z.
```

For a fixed normalization branch occurrence, `sum_z f_z=c_i`, so
`c_i-t=sum_z(f_z-1)`.  Summing the polynomial ramification losses over all
finite branch occurrences gives `sum_j(f_j-1)=c_i-k_i`.  Substitution is
exactly

```text
mu-1=sum_i[(I_i+1)J_i+k_i]-B.
```

For C3, the reducible pointwise equation also has the correct direction.  If
`Delta_out=sum_i I_{i,out}J_i-R_out-B_out`, then

```text
mu-1=sum_i e_i + Delta_y + Delta_out,
n_y=mu-sum_(i incident at y) b_(y,i)e_i-Delta_y.
```

Rearranging and moving nonincident components to the right gives exactly
(P') with `1+sum_(i not incident)(e_i+I_iJ_i)`.  Here `R_out` and `B_out`
must mean all finite losses away from `y`, including nonincident components;
with that definition no term is missing.

C4 correctly composes the irreducible H_B gate with Chau: if an irreducible
`A1`-normalized divisor has no multibranch point, its finite normalization is
a finite bijection and hence a homeomorphism, so Chau's theorem applies to
the covering over the complement.  The boundary exception of (P) is exactly
`b_y=2,I_out=1,c=1`; it forces one prime and residue degree one.  The
reducible C5 statement deliberately draws no such pointwise conclusion.

## Theorem D: local admission

The jet recursion is correctly set up.  With
`P=sum u^kP_k(c)`, `Q=sum u^kQ_k(c)`, the coefficient of `u^(k-1)` is

```text
E_k=sum_(i+j=k)(i P_i Q'_j-j P'_i Q_j).
```

For a singular branch, target changes remove the terms whose exponents are
multiples of `a`; the first remaining exponent `b` is the first
characteristic exponent.  The equations `E_k=0` for `k<alpha` have the
displayed divisibility condition and parametrization by `lambda_k`.  A
nonzero `E_alpha(0)` is sufficient for a local unit after taking a finite
polynomial truncation, so the recursion is not merely a necessary formal
calculation.

At index two,

```text
E_2(0)=a lambda_1(0)^2 (gamma'_2/c^(a-1))'(0),
```

which is nonzero exactly for `b=a+1`; divisibility of both `a,b` by `f_z`
then forces `f_z=1`.  At index three, writing `lambda_1=c^s mu` and
`T_2=K c^t`, the two nonzero boundary cases are `b=2a+1` with `s=0,t=1`
and `b=2a-2` with `s=1,t=0`, together with `(a,b)=(3,4)`.  This gives the
listed D2 set and the `f_z<=2` conclusion.  In the singular `alpha=3,g=2`
chart, both `a` and `b` are even, leaving only `b=2a-2` and forcing
`f_{z_s}=1`, as claimed.

D3/D4 remain computation/evidence only and are not used as universal
statements.

## Admission cells and non-claims

The deductions remove parameter subsectors:

* index two with `f>=2` or singular `Y_j`;
* index three with a smooth-point `f_z>=3`, `g!=2`, or singular-point
  `f_{z_s}>=2`;
* any residue ramification over a smooth target branch;
* the irreducible low-`I_out` multibranch cases and irreducible unibranch
  complete divisors, at their stated reviewed scopes.

They do **not** close the remaining source cells.  S1 (smooth `Y`, higher
residue), S2 (singular `Y_j` with the unconstructed `b_{z_s}=0` model), and
S3 (several primes, especially reducible `D`) remain genuine admissions.
The values `mu=12..14`, `mu=6`, and `mu=5` in the smallest examples are
conditional ledger ranges/models, not realizations by Keller maps.

The packet does not prove a universal bound on `alpha`, `f`, `g`, or the
number of primes; does not extend D3 beyond its tested rows; and does not
construct a based generating core, a T123 action, or a non-Keller
counterexample to JC2.

## Conditional suffix and reopening conditions

The surviving conditional consumer is P0-CV's replacement of three vague
residual labels by S1--S3, together with the chart data and exact index-2/3
branch filters.  Any consumer must retain:

1. the actual finite normalization and complete divisor;
2. C126's full boundary/retained-label/separation hypotheses and common frame;
3. the quoted BGV sphere-like-surface theorem for B0/B2/B4;
4. the actual Keller coframe/different identity `n=q+alpha`;
5. irreducibility whenever C4 or Chau is invoked.

Reopen if a later use treats the chart as a model source, applies (P') with
`R_out/B_out` omitting nonincident components, treats a finite oracle table as
an all-index theorem, or turns an admission survivor into an actual source.

## Review record

```text
FIRST BAD BRIDGE: none at the stated conditional scope
CONDITIONAL SUFFIX: S1/S2/S3 admission list and all exact ledger/chart/local filters
NON-CLAIM: no Keller source is excluded and unrestricted JC2 remains open
NEXT DISTINCT ACTION: independently review the BGV singular-chart adapter or
construct the missing source-faithful producer for S1/S2/S3
```
