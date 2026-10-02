# Primitive-H all-g initial ring and descent obstruction

2 October 2026. Consumer `B0_NEW_GLOBAL_INPUT`. Task 7. Independent
reconstruction of the staged primitive-H theorem, followed by a NEW uniform
source-derived initial-ring theorem. Author candidate; fresh independent
review and controller promotion remain required.

## Exact source and before/after claim

Retain ONE actual polynomial Keller source `S=C[x,y]`, `R=C[P,Q]`,
`K=Frac(R)`, `L=Frac(S)`, `J(P,Q)=kappa!=0`, and the reviewed primitive-H
`N=1` source premise, with

    d=rg, e=sg, g>=3, gcd(r,s)=1, 1<r<s,
    p>q>=2, gcd(p,q)=1, M=x^p*y^q, D=p+q,
    P=rho^d, Q=beta*rho^e+c*rho^(1-d)-delta,
    delta=C*xy*rho^-d*(1+XY*h),
    C=-kappa/[d*(p-q)], beta*c!=0.

The formal root `rho=M*f^(1/d)`, `f in 1+XY*C[X,Y]`, lies in the
double Laurent completion. It is never placed in `L`. Both original
polynomial outputs and their full coupled-gap identity are retained.

Before: the staged theorem proves only
`C(M,xy) subset Frac(gr R)`, `e0*f0<=p-q`, and a residue compatibility
condition. Other leading forms and residue extensions remained possible.

After: a smaller mixed cancellation gives the EXACT embedded initial ring

    gr R=C[M^d,M^e,M^n,xy*M^(gn-1)],
    n=g*(rs-r-s)+1.

Therefore `Frac(gr R)=C(M,xy)`, `e0=gcd(D,2)`, and
`f0=(p-q)/gcd(D,2)`. This gives `mu>=p-q`, never an upper bound on `mu`.
It also excludes EVERY strictly degree-lowering polynomial Keller
replacement inside `R`, and hence every such replacement preserving `K`.
This is new uniform source structure and an exact descent obstruction;
it does not construct a field-changing descent or exclude the original
source. The `q=1` and canonical `N>1` classes remain open.

## Independent reconstruction of the staged calculations

Put `L_*=rs-r-s>=1`, `n=g L_*+1`,
`alpha=r*beta^(r-1)*c`, and `gamma=r*beta^(r-1)*C`. Since `er=ds`,
the leading powers cancel in the actual target polynomial

    U=Q^r-beta^r*P^s
     =alpha*rho^n-gamma*xy*rho^(n-1)+R_U,
    deg R_U<(n-1)*D+2.                            (1)

The one-`c` term has exponent `e(r-1)+1-d=n`. The one-delta term has
exponent `n-1` and its unit correction lowers degree at least two.
Relative to a beta factor, a `c` factor loses `(d+e-1)D` degrees and
a leading delta factor loses `(d+e)D-2`. Thus two lower factors are
strictly below the one-delta term. The degree gap between the displayed
terms is `D-2>0`; no bounded support assumption is used.

In the staged `V=U^d-alpha^d P^n`, the first powers cancel EXACTLY in
the completion. The linear use of the second term of (1) gives

    V_top=-d*alpha^(d-1)*gamma*xy*M^(dn-1).

Every other term is lower. `gcd(d,e,n)=1` then gives the stated initial
field inclusion. The staged valuation argument legitimately yields only
divisibility bounds before the new exact ring theorem below.

The formal residue calculation also survives independent reconstruction.
The polynomial field satisfies `E(rho)=kappa*rho` and
`div E=(d+e)kappa`. Coefficientwise integration by parts is valid because
`E` has finite polynomial support. Thus

    (k+d+e)*[x^-1*y^-1]rho^k=0,  k in Z.

For `k=-(d+e)`, every exponent is at most `-p(d+e)` in `x` and
`-q(d+e)` in `y`; the exceptional residue vanishes directly. This
identity does not eliminate the negative-quadrant `M^-1` kernel term.
No invalid bridge was found in the staged theorem's displayed scope.

## The smaller mixed cancellation

Choose the unique integer `b` with `0<=b<r` and `s*b=n mod r`; put
`a=(n-s*b)/r`. Then `a>=0`. Indeed

    n>=L_*+1=rs-r-s+1,
    n-s*b>=1-r,

and the last quantity is divisible by `r`, so cannot be negative.
Consequently `n=r*a+s*b` is a NONNEGATIVE semigroup representation,
valid uniformly for every allowed `r,s,g`.

Define the actual source/target polynomial

    Z=U^g-alpha^g*beta^(-b)*P^a*Q^b.              (2)

Both terms have leading formal power `alpha^g*rho^(gn)`. In the second
term, every correction from `Q` loses at least `(d+e-1)D`, whereas the
first correction from `U^g` loses only `D-2`. Thus

    Z_top=-g*alpha^(g-1)*gamma*xy*M^(gn-1),       (3)
    deg Z=(gn-1)*D+2.

All comparisons occur in the SAME double Laurent completion and preserve
the actual polynomial identity (2). No branch substitution is used.

As a target polynomial in independent variables `P,Q`, equation (2) is
MONIC of `Q`-degree `rg=d`: `U^g` has leading term `Q^(rg)`, while
the subtracted term has `Q`-degree `b<r`. This monicity is PRODUCED by
the actual cancellation, not assumed in a changed source frame.

## Exact canonical basis and embedded initial ring

Monic polynomial division gives `R` free over `C[P,Z]` with basis
`1,Q,...,Q^(d-1)`. Replacing this basis by

    Q^j*U^k, 0<=j<r, 0<=k<g,

is a triangular monic change over `C[P]`, since their `Q`-degrees are
`j+r*k`, each integer from zero through `d-1` exactly once. Every
element of `R` therefore has a UNIQUE finite expansion in

    P^i*Q^j*U^k*Z^l,
    i,l>=0, 0<=j<r, 0<=k<g.                     (4)

The initial source monomial of (4), up to its nonzero constant, is

    M^(d*i+e*j+n*k+(gn-1)*l)*(xy)^l.             (5)

These monomials are pairwise distinct. Equality of their two source
exponents first gives `l=l'`, because `p!=q`. Reducing the remaining
exponent equality modulo `g` gives `k=k'`, since `n=1 mod g` and
both `k` lie between zero and `g-1`. Dividing by `g` and reducing
modulo `r` then gives `j=j'`, since `gcd(r,s)=1` and `j<r`.
Finally `i=i'`.

Thus no initial monomial cancels in ANY finite canonical expansion.
In particular its actual ordinary source degree is the maximum of

    D*(d*i+e*j+n*k)+((gn-1)*D+2)*l.              (6)

Every initial form is generated by the four displayed initials, and
each generator is realized by an actual element of `R`. This proves
the claimed equality of embedded associated graded rings, not merely
a field inclusion or a finite-prefix SAGBI calculation.

## Exact valuation invariants

Let `v=-deg` be ordinary total-degree infinity valuation on `L`, with
ambient value group `Z` and residue field `C(x/y)`. Formula (6) shows
that every value on `K` is a multiple of `G=gcd(D,2)`. Conversely
integer combinations of `dD,eD,nD` give `D`, and (3) then gives `2`.
Hence the restricted value group is EXACTLY `G Z` and `e0=G`.

Since `gcd(d,e,n)=1`, homogeneous fractions of the initial generators
give `M`; equation (3) then gives `xy`. Therefore

    Frac(gr R)=C(M,xy).

Its degree-zero homogeneous fraction field is exactly

    C(M^(2/G)/(xy)^(D/G))
      =C((x/y)^((p-q)/G)).

The assertion follows directly from the kernel of the integer weight
map `(a,b)->D*a+2*b`; that kernel is generated by
`(2/G,-D/G)`. Ratios of homogeneous sums give rational functions of
the same generator. These homogeneous fractions are realized by
fractions in `K`, so this is also the EXACT restricted residue field.
It follows that `f0=(p-q)/G`, `e0*f0=p-q`, and the valuation fundamental
inequality gives `mu=[L:K]>=p-q`.

Other extensions of the restricted valuation remain possible. The graded
source ring is not shown finite over this monomial initial ring, which
has no nonconstant pure `x` or pure `y` monomial. This calculation gives
neither `mu<=p-q` nor source finiteness/properness.

## Uniform obstruction to field-preserving degree descent

For ANY actual polynomials `F,G in R` with nonzero constant Jacobian,
the exact basis implies

    min(deg F,deg G)>=dD,
    max(deg F,deg G)>=eD.                        (7)

First, `gn-1>e`: `3L_*>=s` for all coprime `1<r<s`, and `g>=3`
gives `gL_*>=s`, hence `gn-1>=e+g-1`.
Except for `(r,s)=(2,3)`, one has `L_*>=r`, so `n>d`.
Formula (6) then permits no nonconstant element of degree below `dD`.
For `(2,3)`, `n=g+1<d=2g` and `2n>d`; the only such elements are
`lambda*U+constant`. Their target polynomials
`lambda*(Q^2-beta^2 P^3)+constant` have a critical point at `P=Q=0`.
The target chain rule forbids a constant-J mate in `R`.

If both degrees were below `eD`, formula (6) would exclude every term
containing `Q` or `Z`. Both polynomials would lie in `C[P,U]`, but

    J(P,U)=r*kappa*Q^(r-1)

is a nonunit dividing every Jacobian of two elements of that subring.
This proves the second inequality in (7). It is an exclusion proof
using the complete ring basis, not a replay restricted to two chosen
approximate-root generators.

The reviewed actual-source fact `S intersect K=R` now implies that every
polynomial Keller replacement with total degree below `(d+e)D` must
change `K`. A successful descent must prove noninverse transport across
that change; constant Jacobian and smaller degree alone do not do so.
This is the precise residual. No source contradiction or legal replacement
has been constructed. The first falsifier of the new ring theorem would
be a failure of (3), monic division, or distinct initials in (5) under
the full stated source premises.

## Frozen inputs

Base `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`; exact tracked
`git diff HEAD --binary` patch, including staged changes, SHA256
`2c1daf885274705616ca5f1a723996227ab966d6da77bd7b0f12ff50136982af`.
The patch and hashes of every mathematical input are preserved in
`/tmp/jc2-primitive-h-audit-sol-20261002/freeze.json` and its sibling
`input-tracked.patch`. The initial-ring proof uses the staged candidate's
independently reconstructed identities and the reviewed source premises in
`general-hamiltonian.md` and `two-infinity-gap.md`.

No finite search, literature transfer, child agent, host or cluster work,
shared-state edit, commit, or push was used. The complete proof is the
uniform monic-basis and distinct-initial argument above. Fresh independent
review is required before any promotion.
