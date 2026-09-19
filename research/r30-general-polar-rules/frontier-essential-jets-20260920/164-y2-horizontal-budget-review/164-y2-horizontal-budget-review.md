# Y2 notes 03--04: independent horizontal-degree and missing-sheet-budget review

20 September 2026. **PASS WITH SCOPE.** This is a fresh Luna Max audit of
notes 03 and 04. It checks the horizontal field-degree calculation, the
central-curve specialization, and the simultaneous missing-sheet inequality.
It does not review or promote the root-chart classification in note 02.

## Frozen inputs

The observed checkout was main@410d3b84.

| input | SHA-256 |
|---|---|
| 02-polynomialization-kummer-and-boundary-points.md | 3f1f4217099555723e7c13169daae01534d2b783055e0b05c37f4fad0e20edde |
| 03-horizontal-degree-and-common-source-survivor.md | fe47f29b00ff864939c6e9e7d5ef407c6856c6f29c54379f14729bab617285a8 |
| 04-simultaneous-missing-sheet-budget.md | bbf7ae3629eea6e5ecf56cb620fde3290e881026ed4b6e690d66cae9475e997c |

No checker is supplied by either note. The review below is an algebraic
reconstruction from the displayed formulas. No PLAN, proof graph, route
ledger, or frozen registry was edited.

## Verdict and scope

The two principal conditional results are sound:

1. Given the actual root chart of note 02, polynomial source membership and
   J(G_1,G_2)=-m z^(e-1) imply the horizontal degree restrictions
   n|e, n|N, gcd(n,m)=1, and n|(r-m) for every supported r with m not
   dividing r.
2. Given the actual finite flat normalization and the note-02 disjoint
   missing-line classification, the missing-sheet weights obey
   sum_i b_(i,p) M_i <= N at every finite target point.

The result is PASS WITH SCOPE, not an unconditional source theorem. The use
of note 03 for a polynomial Keller source still requires the note-02
normal-form and normalizer adapter, including the identification of its
exponent e with the actual divisorial ramification index. The use of note 04
additionally requires the actual finite-normalization boundary classification
and the retained generic branch over every nonproper target component. Those
are author-level premises in this packet and were not independently reviewed
here.

## 1. Horizontal degree calculation

Put k=C(w) and

    n=[k(z):k(G_1,G_2)].

The one-variable normalization argument is valid. Since G_1,G_2 are
polynomials in z over k, their only pole on the source projective line is at
infinity. The normalization of their image is a genus-zero curve with one
point at infinity, hence is A^1_k; a coordinate on it pulls back to a
polynomial h(z). Thus

    k(G_1,G_2)=k(h),       deg_z h=n,
    G_i=A_i(h)             (A_i in k[T]).

Differentiating in z gives h_z | (G_i)_z and hence
h_z | J(G_1,G_2). Because the latter is the monomial -m z^(e-1),

    h_z=c(w) z^(n-1),       h=a(w)z^n+b(w).

Therefore both G_i have only z-exponents divisible by n. Their Jacobian has
all nonzero z-exponents congruent to n-1 modulo n, so its exact monomial
exponent gives n|e. This also yields n<=e.

There is a minor notation repair worth making in the author note: the finite
automorphism group in the next paragraph is

    Aut(C(z,w)/C(G_1,G_2)) = Aut(C(z,w)/C(P,Q)),

not Aut(C(z,w)/k(G_1,G_2)), because the root automorphisms do not fix the
auxiliary parameter w. With that target-field name made explicit, the group
proof is correct. The order-n group tau_epsilon:(z,w)->(epsilon z,w) fixes
G_1,G_2. The order-m root group from note 02 fixes P,Q and hence the same
target field. Their commutator fixes z and is a translation in w; in
characteristic zero a nonzero translation has infinite order, whereas the
target automorphism group is finite of order dividing
[C(z,w):C(P,Q)]=mN. Hence the groups commute.

If a prime divided both m and n, then n|e and the support congruence below
would make it divide every supported exponent. This contradicts
gcd(m,e,J)=1 from note 02. Thus gcd(m,n)=1; the commuting cyclic groups
have product order mn. Lagrange's theorem and the finite field extension
degree give mn | mN, hence n|N.

For a supported exponent r with m not dividing r, the root-group translation
term contains the nonzero monomial c_r(1-zeta^r)z^(r-M). Commuting with
every tau_epsilon forces n|(r-M). Since M=m+e and n|e, this is exactly
n|(r-m).

These deductions preserve the edge cases n=1, constant phi, and zero
coefficients; a zero coefficient imposes no support congruence.

## 2. Central curve specialization

The assertion

    C(z^-m,phi(z))=C(z^g),       g=gcd(m,{r:c_r!=0}),

is correct, but the phrase “same cyclic stabilizer calculation” should be
expanded in a promoted version. The inclusion C(z^g) contains the two
displayed generators. Conversely, the generic fiber of
z -> (z^m,phi(z)) consists of the roots epsilon z, epsilon^m=1, for which
phi(epsilon z)=phi(z). For generic z this stabilizer is exactly mu_g, so
the map has degree g. Since [C(z):C(z^g)]=g, the two subfields coincide.
This avoids the false general inference that an arbitrary rational-function
field is determined by its automorphism group; here the first coordinate
supplies the finite mu_m fiber and makes the degree count valid.

The positive coefficient supplied by the separate nonpositive-jet
contraction makes both ends of this C* curve missing. The specialized map
G(z,0) is nonconstant because a Keller map is quasi-finite. Its polynomial
normalization parameter has the form a z^(n_0)+b with 1<=n_0<=e by the same
derivative-divisibility argument. Since all specialized functions lie in
C[z^g], field inclusion gives g|n_0. This is a genuine restriction on the
central source curve, but it is not an identification with a component of
the nonproper locus and cannot replace the generic n.

## 3. Controls in note 03

The displayed pair

    P_c=x_0^2 y_0^2-y_0,
    Q_c=x_0+x_0^2P_c

is a valid quasi-finite degree-four control. Solving
U x_0^2+x_0-V=0 and then
x_0^2y_0^2-y_0-U=0 gives finite fibers, and direct differentiation gives

    J(P_c,Q_c)=(1-2x_0^2y_0)(1+2x_0P_c),

so it is explicitly non-Keller. Its positive root-chart jet and finite
endpoint therefore test only the limits of valuation/endpoint arguments;
they cannot be inserted into the Keller group proof.

The torsor/gluing calculation is likewise correctly scoped. The class of
A(t)=t^M phi(1/t) modulo t^M C[t]+C[t^-1] records positive jet
coefficients on the root cover. For m>1 this is a root-cover model, not an
original A^2 compactification; even for m=1 it does not produce global
target functions with Jacobian one. No contradiction follows from its
existence.

## 4. Simultaneous missing-sheet budget

Let pi:Y->T be the actual finite normalization, with rank N, and let E_j
be disjoint missing primes over target components D_i. Under note 02, each
E_j is a smooth A^1, and its map to the normalization D_i^nu=A^1 is finite
of degree f_j. Define

    M_i=sum_(j:i(j)=i) e_j f_j.

The local inequality is correct. At a point q in E_j over p, let
ell_(j,q) be the local degree of E_j -> D_i^nu. A nearby generic point on
the selected normalized branch has exactly ell_(j,q) boundary points
specializing to q, each with transverse finite degree e_j. Local degree
conservation for the finite flat map gives

    d_q >= e_j ell_(j,q).

For a fixed normalization preimage a of p on D_i^nu, summing over all q with
a_j(q)=a gives e_j f_j; summing over all branches and all components gives

    sum_i b_(i,p)M_i <= sum_(q over p)d_q=N.

Disjointness of distinct E_j is exactly what prevents double-counting a local
factor. Tangencies, singular image points, and ramification of the curve
maps do not invalidate the inequality because they are retained in
ell_(j,q).

The flatness used here is a genuine hypothesis of the finite-normalization
setup: a normal finite surface over the regular target surface is
Cohen--Macaulay in dimension two, and finite miracle flatness gives a finite
locally free map. A promoted proof should cite that step explicitly rather
than saying only “normal surface.”

Every D_i has a retained generic source branch because an equation for D_i
pulls back to a nonconstant polynomial on the dominant quasi-finite source;
a one-dimensional component of its zero set cannot be contracted.
Consequently 1<=M_i<=N-1. The N=3 statements in note 04 follow as arithmetic
consequences, and the deduction M_i=1 => e_j=f_j=1 is immediate. Combining
this with note 02's g>1 => g<e and the positive-jet condition gives the
stated calibration g=1, m>=2, and a positive coefficient with
1<=r<=m-1.

The Euler identity chi(Y)=1+r is also a valid conditional consistency check
after the no-isolated-boundary assertion. It does not determine N or
identify the source and target boundary graphs.

## First unsupported bridge

The first unsupported bridge for using these notes as certified JC2 input is
not the horizontal divisibility or the local budget. It is the source adapter
inherited from note 02:

    every actual missing divisor of a hypothetical polynomial Keller map
    admits the stated polynomialized root chart with d=1, and the exponent
    e in J(G)=-m z^(e-1) is the actual divisorial ramification index.

The finite-normalizer open immersion, coverage of every finite point of E,
disjointness of missing lines, and the special quotient description are all
downstream of that author-level theorem. Until that packet is independently
reviewed, note 03 is a conditional horizontal restriction and note 04 is a
conditional same-source budget, not a universal source theorem.

Even after that adapter is reviewed, the surviving class includes n=g=1 and
unramified missing components. The notes do not prove that the budget is
incompatible with the actual retained ideals, filling data, or a full
constant-Jacobian pair.

## Nonclaims and reopening condition

These notes do not prove N=1, exclude all positive primitive jets, prove
source-to-chart coverage, or establish a nontrivial filling quotient. The
cubic discussion is a calibration only; it is not a new exclusion of cubic
maps. The route should be reopened for promotion after a fresh review of note
02 (including the e=e_E adapter) and a separate same-source review coupling
the weighted budget to the actual retained/missing record.
