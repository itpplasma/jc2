# Next coefficient: radical divisibility and the squarefree-leading case

23 September 2026. AUTHOR-PROOF, conditional on fresh review of the corrected
first-coefficient case split in corrected-first-coefficient.md. No promotion.
Base: 53cf1978c801f8b4d43b9276d4b0f0bab1cd9a12.

## Theorem

Let P,Q in the original ring C[f,u] have constant nonzero Jacobian,
deg_u(P,Q)=(8,4s) for positive odd s, and lc_u P=alpha^2 with
nonconstant alpha in C[f]. Write P=alpha^2 u^8+p7u^7+p6u^6+... .
By the corrected first-coefficient theorem, t=p7/alpha is polynomial.
Then

    rad(alpha) divides N:=4p6-t^2.                     (1)

Here rad(alpha) is the product of the distinct monic linear factors of
alpha. Consequently, if alpha is SQUAREFREE, the desired full next
coefficient divisibility holds:

    alpha | 4p6-(p7/alpha)^2,
    t2=(4p6-(p7/alpha)^2)/(8alpha) in C[f].             (2)

More precisely at every root r of alpha of multiplicity e,
ord_r(t2)>=1-e. Full local regularity holds also when the positive-mu
quartic face has no triple root at the original section, regardless of e.
No total-degree bound or marked bb2 chart is needed.

## Proof with the corrected local case split

Use the notation of corrected-first-coefficient.md:
a^4=alpha, v=au+b, b=p7/(8a^7), and
P=v^8+p2v^6+p3v^5+p4v^4+... . At a root put x=f-r,
e=ord(alpha), eta=e/4 and mu=max_i(-ord(p_i)/i).
The quartic approximate root is the actual field polynomial

    T(v)=v^4+(p2/2)v^2+(p3/2)v+p4/2-p2^2/8.            (3)

Polynomial-part extraction at infinity commutes with the invertible
affine FIELD substitution v=au+b: strictly negative powers remain
strictly negative in u. Thus (3) is exactly [sqrt(P)]_+ in C(f)[u],
whose u^2 coefficient is the rational function t2 in (2).
This does not make v a polynomial coordinate or T a target-ring element.

If mu<=0 (including all p_i=0), the corrected section argument gives
ord(b)>=0. All entries of (3), and a, are then Puiseux-regular.
Substitution v=au+b makes every coefficient of T regular locally,
in particular t2. No regularity of their f-derivatives is used.

Suppose mu>0. The corrected joint Faber/section argument gives

    P_+=x^(-8mu)h(W)^2, W=x^mu v,
    h monic depressed quartic,
    ell=mult_(b0)(h) in {1,2,3},
    mu<=ell*eta/(4-ell), ord(b)>=-mu.                  (4)

Formula (3) is weighted homogeneous in the p_i, with weights i;
therefore its leading part is x^(-4mu)h(W). All its remaining
terms have strictly smaller pole weight. In the u^2 coefficient after
substitution, this gives the bound

    ord(t2)>=2eta-2mu,                                (5)

with the coefficient at equality proportional to h''(b0)/2.
The proportionality factor is the nonzero square of the leading
coefficient of a. Lower-weight terms contribute strictly higher order,
since ord(b)>=-mu.

If ell<=2, (4) gives mu<=eta, so (5) is nonnegative: t2 is regular.
If ell=3, then mu<=3eta, so (5)>=-4eta=-e. If mu<3eta the last
inequality is strict. If mu=3eta, the potential leading coefficient
vanishes because h''(b0)=0 at a triple root. Thus in ALL ell=3 cases

    ord(t2)>-e.

Since t2 belongs to C(f), its valuation is integral: ord(t2)>=1-e.
Combining both cases gives ord(N)=ord(8alpha t2)>=1 at every root
of alpha. N is polynomial by the first-coefficient theorem, so this
is exactly (1). For squarefree alpha every e=1, proving (2). QED.

## Exact falsifiers delimiting what has been proved

The infinite P-only family

    P_e=(f^e u^4+4u^3)^2+f u^6+u, e>=2,

has alpha=f^e, p7/alpha=8, p6=16+f. Hence N=4f and

    ord_0 N=1, t2=1/(2f^(e-1)), ord_0 t2=1-e.

It realizes equality in the new bound and satisfies radical divisibility
while violating full alpha divisibility. Along the entire root divisor
f=0, P_f=u^6 and P_u=96u^5+1 have no common zero. Its polar quartic
face is h=(W-1)^3(W+3), with ell=3 and mu=3e/4. These identities
hold algebraically for every e>=2, not merely a finite sample.
At e=12 its total degree is 32, but no Q or marked-chart source is supplied.

Thus the radical condition, the already acquired square-face information,
and nonsingularity along the root divisor do not force the full next
coefficient when alpha has repeated roots. This is a rigorous obstruction
to THAT inference only, not a counterexample to any Keller theorem.

The tame Keller pair H=u^4+f, P=H^2+u, Q=H has J=-1, repeated
faces, and a polynomial inverse. Here alpha=1 and T=H, so t2=0.
It is a positive control, not a nonconstant-alpha counterexample.
Neither control permits treating an auxiliary approximate root as an
output or importing target automorphism descent for nondividing degrees.

## Remaining producer and exact scope

For a root of multiplicity e>=2 whose section meets a triple quartic-face
root, the full desired statement needs the EXTRA e-1 orders of vanishing
of N beyond (1). The exact lower joint-Jacobian equations might supply
these; this proof does not. No mate-degree cutoff or finite search would
replace them. Squarefree alpha removes that obstruction at t2 only;
t1,t0, the literal ring C[P,Q], and inversion remain separate questions.

The proof is plane-specific through the corrected Faber/section input.
It gives no regularity conclusion for the three-dimensional normalization
control. No fresh literature, authority edit, or status promotion is used.
