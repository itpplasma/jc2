# Exact Hamiltonian orbit growth and the finite stable-lattice criterion

2026-09-15. Decision: FOLLOW THROUGH on the integral trace invariant of 11.
Status: AUTHOR PROOF, independent review pending. All universal statements
below have their hypotheses stated. No construction of the stable lattice
required for unrestricted JC2 is claimed.

## 1. Local pole growth is exact, not an upper estimate

Let X/k be a smooth projective geometrically integral curve in
characteristic zero, q a nonconstant rational function, and

    delta=d/dq

its unique extension to k(X). At a finite-value point s choose a local
uniformizer z and write

    q=q(s)+c*z^e+O(z^(e+1)), c!=0.

Then delta=(e*c)^-1*z^(1-e)*(1+O(z))*d/dz. If f has a pole of order a>0,
with leading coefficient f_0, induction gives

    ord_s(delta^n f)=-a-n*e,
    lc_s(delta^n f)=(-1)^n*f_0*(e*c)^(-n)
                       *product_(j=0)^(n-1)(a+j*e).     (1)

Every factor is nonzero in characteristic zero. In particular no
iterate vanishes. More generally, if ord_s f=l is not divisible by e,
then ord_s(delta^n f)=l-n*e for all n: the factors l-j*e never vanish.

If f is regular at s, repeated application gives the sufficient bound
ord_s(delta^n f)>=-n*e. At a POLE of q of order e, delta has the form
unit*z^(e+1)*d/dz, so for every meromorphic f

    ord_s(delta^n f)>=ord_s(f)+n*e,                    (2)

with ord(0)=infinity. A zero leading derivative can only improve the
inequality. These assertions follow by differentiating the leading
Laurent term, including the case that the constant term differentiates
to zero. No completeness, local nilpotence or genus assumption is used.

## 2. An all-place asymptotic invariant of actual polynomial orbits

Now let P,Q be a POLYNOMIAL Keller pair. Work on the geometric P-generic
fibre C, with projective completion X, and let q=Q. Here

    delta=J(P,-)/kappa

preserves C[x,y], so all delta^n x, delta^n y are ACTUAL plane polynomials.
Let S_fin and S_pole be the full finite-value and pole boundary sets.
For s at infinity put

    a_s=max(0,-ord_s x,-ord_s y).

Then a_s>0. Otherwise x,y would both extend regularly at s; the map to
the smooth affine fibre would extend through s, contradicting that its
normal projective completion adds s as a boundary point. Equivalently,
the DVR at a smooth affine point already accounts for that valuation.

Define the effective pole divisor of the PAIR of nth iterates by

    D_n=sum_(s in X) max(0,-ord_s(delta^n x),
                          -ord_s(delta^n y))*[s].        (3)

For each finite-value boundary point, choose a coordinate with pole
order a_s. Equation (1) says its pole order is a_s+n*e_s. The other
coordinate has no larger pole: apply (1) if it has a pole and the bound
following (1) if it is regular. At affine points neither coordinate
iterate has a pole. At a pole of q equation (2) removes every coordinate
pole once n>=ceil(a_s/e_s). Hence, for

    n>=N0=max_(s in S_pole) ceil(a_s/e_s),

there is the EXACT divisor identity

    D_n=sum_(s in S_fin) (a_s+n*e_s)*[s].                (4)

In particular

    deg D_(n+1)-deg D_n
        =sum_(s in S_fin)e_s
        =B_fin(Q)+|S_fin|.                              (5)

This orbit-growth invariant includes the unramified missing points that
B_fin by itself assigns zero weight. It has no residue cancellation and
uses all places of the actual generic fibre. The threshold N0 is finite
and explicitly defined, though not claimed to have a uniform degree-only
bound independent of the pair.

For a polynomial Keller pair, (5) is zero iff the pair is an automorphism.
The forward implication gives S_fin empty and hence B_fin=0, so 06a/06b
supply the four inverse identities. The reverse implication makes Q a
coordinate and delta locally nilpotent on C[x,y], so D_n=0 eventually.
This is a proved criterion, not a proof that the growth is always zero.

## 3. A quantitative total-degree obstruction

At a finite-value boundary place, a plane polynomial H obeys

    ord_s H>=-a_s*deg(H),

because it holds for each monomial and cancellation can only increase
valuation. Choose the coordinate f=x or y with pole order a_s. Then (1)
implies for EVERY n>=0

    deg(delta^n f)>=1+n*e_s/a_s.                        (6)

Consequently the following UNIFORM IN n criterion is sufficient for JC2
for a given polynomial Keller pair:

    liminf_(n->infinity)
      max(deg(delta^n x),deg(delta^n y))/n=0,            (7)

where deg(0) is set to zero for this nonnegative growth expression.
If S_fin were nonempty, the same fixed coordinate and place in (6)
would contradict (7). Conversely an automorphism satisfies (7) by local
nilpotence. No inference from finitely many small degrees to (7) is valid.

For deg P=d_P>=2, polynomial differentiation also yields

    deg(delta^n f)<=1+n*(d_P-2)                         (8)

for a coordinate f, whenever the iterate is nonzero. Combining (6)--(8)
gives the necessary local bound

    e_s<=a_s*(d_P-2).                                   (9)

As a sanity consequence, d_P<=2 excludes all finite-value boundary
places and yields automorphy; for d_P=1 the derivation has constant
coefficients and the conclusion is immediate. This is a reconstructed
low-degree check, not a claim of a new low-degree result. For d_P>2,
(9) can hold and is NOT a universal contradiction.

## 4. A full-rank finite stable lattice is enough

Let K be the actual generic constant field and L/K(q) the finite
separable extension from 06b. Suppose there exists a finitely generated
K[q]-submodule M of L such that

    K(q)*M=L,             delta(M) subset M.            (10)

Then the polynomial Keller pair is an automorphism.

Proof. Extend constants to an algebraic closure; geometric integrality
ensures that the same full field-degree argument applies. Suppose a
finite-value place of X has ramification index e>1. Choose a uniformizer
z in the rational function field of X. Since M spans that field, one
can clear the K(q) coefficients expressing z in a finite set of module
generators. There is a nonzero polynomial h(q) such that h(q)*z belongs
to M. Its valuation is 1+e*ord_(q=q(s))h, not divisible by e. The general
version of (1) therefore gives

    ord_s(delta^n(hz))=ord_s(hz)-n*e -> -infinity.

But the valuations at a finite-value point of ALL elements of a finite
K[q]-module are bounded below by the least valuation of its generators,
since polynomial q-coefficients have nonnegative valuation there.
Stability in (10) is a contradiction. Thus every finite-value place is
unramified, B_fin=0, and 06a/06b finish the polynomial inverse. QED.

This criterion allows ANY full-rank lattice, not just the integral
normalization N_K of 11. For a general curve it proves absence of finite
ramification, not absence of unramified punctures. The plane Keller
hypothesis is what allows the birational-to-polynomial final step.

A stronger elementary variant requires M to contain both x and y as
well as be delta-stable. Then (1) excludes EVERY finite-value boundary
point, even e=1, without first applying the ramification budget.

## 5. Why the obvious finite-space argument does not finish (10)

The subring K[q] is always delta-stable and finite as a module over itself,
but its span over K(q) has rank ONE. It does not span L when the degree d
is greater than one. Similarly, a finite U1 ansatz on G or a finite vector
of coefficient rows is not automatically a full-rank delta-stable lattice
of the generic-fibre function field. It must supply both parts of (10).

For a fixed pair, a candidate finite list m_i spanning L can be checked
by exact algebra: each delta(m_i) must be a K[q]-linear combination of
the SAME m_j, with no q denominators. A rational connection matrix, an
integral-basis trace erased by a rational frame change, or bounds at only
one selected endpoint do not establish this membership.

The unsuccessful closing inference is:

    finite source support + delta(A) subset A
        => a finite full-rank delta-stable K[q]-lattice.

The hypotheses only put successive derivatives in the infinite ring A.
They give no finite common q-pole bound. Equations (1),(4) show exactly
what such a bound would have to overcome. No claim that this inference
is false on an actual polynomial Keller pair is made; it is the still
unproved universal construction, equivalent here to the intended outcome.

## 6. Reconciliation with the source charts and exact controls

The sign law in 10 identifies finite-value places by j_s>0 and poles by
j_s<0. At a finite-value place e_s=j_s after correcting chart ramification;
therefore (1)--(5) can be computed in a place-PRESERVING H6 continuation.
An existential root switch cannot be used to replace those places by
terminal-contact pole branches.

For the rational-mate controls P_b=x+x^(b+1)y, q_b=1/(b*x^b), the generic
curve has x=1/z, q=z^b/b. The finite boundary z=0 has a_s=1 and e_s=b.
Thus delta^n x has pole order 1+n*b there and the stabilized growth (5)
is b, whereas B_fin=b-1. This is consistent with the vertical-source
pole order seen independently by R10-11, but no UNIVERSAL identity with
its vertical torsion exponent is asserted.

Frozen predictions for the next checker: verify (1) for e,a=1,...,5 and
n=0,...,6 directly; verify q-pole improvement (2), the rational-mate
source/derivative formulas for b=1,...,5, and actual automorphism orbit
termination. A symbolic connection calculation for q=z^3 must have a
ramification obstruction despite a rational frame of trace zero.

The universal target remains to CONSTRUCT (10), prove (7), or prove
integral-trace regularity in 11 from all actual source constraints. The
criteria and all-place growth law are complete; their universal producer
is not supplied by this checkpoint.
