# D0-14: a curved nonfinite constructor and its exact mixed-pole obstruction

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, user-assigned D0 continuation.
Novelty: NOVELTY-UNRESOLVED; no historical priority claim.
No polynomial Keller counterexample or unrestricted JC2 proof is asserted.

## Checkpoint and changed mechanism

D0/13 was committed at b1d80df9f77cc00e37f3236d0e7bfa91110808b0 and fetched
remotely (blob 90488b3b8b2cb4f86a548d3fc4cc24187fc3f326).
Subsequent main reads: 6fc18e4edd481a5ef61b878daf2972e51000f8d9 and
29e91bcd20586f3280aa5fcd8303178658ffbc32 immediately before this write.
Both comparisons were inspected; the current PLAN was reread. The changes
are other-lane source/trace/polarization packets and reviews, not amendments
to D0/12--13. They are not used as premises. Only the D0 scope is written.

The straight-normal outer map of D0/13 is finite; every rational repair is
therefore obstructed by normality and constant units. Here add a quadratic
normal correction that makes the outer map GENUINELY NONFINITE. The proof
below gives its exact escaping branch, so failure of finiteness is not
inferred merely from a nonmonic equation. Then follow every possible pole
of a rational reconstruction on the original source.

SOURCE: a normal integral finitely generated C-algebra R with R*=C*, a
Poisson bracket preserving R, and regular P,Q with {P,Q}=kappa in C*.
The applications are the ORIGINAL R=C[x,y], or the literal R_n and decoder
from D0/04. All rational inner functions must belong to Frac(R); algebraic
or formal roots outside that field do not count.

CLAIM: for the displayed nonfinite constructor, every rational successful
repair would require a reducible reduced fibre P=0, with a genuine pole on
some but not all of its components. There is no such repair when that fibre
is irreducible or when its branch choice is uniform. On the original plane,
no repair with denominators in a single source coordinate is possible.
All source degrees and all rational numerator/denominator degrees are
unrestricted. The remaining mixed-component case is explicitly NOT excluded.

## 1. The curved outer map and the complete equation

In independent variables h,t, put

    U=t^2-h,
    V=t^3-t-(3/2)t h+h^2(t^2-h).                        (1)

This preserves the nodal boundary and its first normal frame at h=0, but is
not a straight-normal map. Its exact determinant is

    J_(h,t)(U,V)=1+(3/2)h-4t h U.                       (2)

Set p=U, so h=t^2-p. The second coordinate becomes

    g(p,t)=p t^4-(1/2)t^3-2p^2 t^2+((3/2)p-1)t+p^3.    (3)

Thus the proposed rational reconstruction is exactly

    Q=g(P,T),  T in Frac(R).                           (4)

It is not a free parameterization of arbitrary pairs. Its generic outer
field degree is four: over C(p), the polynomial g has degree four in t,
and [C(p,t):C(p,g)]=4. Equivalently, g(p,Z)-v is irreducible over C(p,v):
in C(p)[Z,v] it is linear in v with coefficient -1, so a nontrivial factor
independent of v would divide -1; Gauss's lemma gives the field assertion.
No degree bound for the original P,Q is inferred from this outer degree.

## 2. Exact escaping branch and its regular chart

Write

    Z=4+p s,
    t=1/(2p)+4p+p^2 s=1/(2p)+p Z.                      (5)

Direct expansion, with no omitted terms, gives g(p,t)=B(p,s), where

    B(p,s)=1/4+s/8
      +p[(3/4)Z^2-Z]-(1/2)p^2 Z
      +p^3[1+(3/2)Z^3]-2p^4 Z^2+p^5 Z^4,
    Z=4+p s.                                          (6)

In particular B is a POLYNOMIAL in p,s, and

    B(0,s)=1/4+s/8,
    coefficient_(s^4) B=p^9.                          (7)

For any fixed complex s, (5) and h=t^2-p give an exact rational algebraic
branch with t,h unbounded as p tends to zero, but

    (U,V)=(p,B(p,s)) -> (0,1/4+s/8).

This proves that (1) is nonfinite/nonproper; it is not an application of the
finite-normal theorem with a missing hypothesis. The whole target line U=0
occurs as bounded limits of these branches. The map (1) is NOT Keller, so no
Keller restriction on nonproper lines may be applied to it.

The two rational chart operations on p!=0 are inverse:

    (p,t) -> (p, (t-1/(2p)-4p)/p^2),
    (p,s) -> (p, 1/(2p)+4p+p^2 s).

Their first components compose to p in both orders; their second components
compose respectively to t and to s by the displayed identities. These are
all four component inverse identities ON THAT OPEN SET. Neither operation
is claimed to be a global polynomial source automorphism. The p=0 branches
are checked separately below.

Although (5) makes the outputs (p,B(p,s)) polynomial, their full Jacobian is
B_s, not a constant. It has B_s(0,s)=1/8 but also s^3 coefficient 4p^9.
Thus regularity and a correct boundary Jacobian do not complete the repair.

## 3. Every fibre component is reduced, and every possible pole is located

Assume (4) and {P,Q}=kappa!=0. The functions P,Q are algebraically independent,
so P is nonconstant and P=0 has a nonempty divisor, since R has constant units.

For any height-one prime E in the zero divisor of P, let v_E be its normalized
DVR valuation. The derivation delta={-,Q} preserves the localization R_E.
Writing P=s^e a in that DVR, with a a unit, gives

    delta(P)=e s^(e-1) a delta(s)+s^e delta(a).

If e>=2 both terms have positive valuation, contradicting delta(P)=kappa.
Consequently

    v_E(P)=1 for EVERY component E of P=0.              (8)

This is a proved consequence of the full bracket, not an assumed reduced
special fibre or a smoothness assertion from a generic fibre.

At any height-one prime where P is a unit, divide the quartic equation
(4) by P. It is monic in T with coefficients in that normal local ring.
Thus T is integral and belongs to that local ring. Hence ALL possible poles
of T are supported on the actual components of P=0.

## 4. There are precisely two local branch types at P=0

Fix E in P=0 and use P as a uniformizer by (8). If T is regular there,
this is the REGULAR branch type. Suppose instead v_E(T)=-k<0. In (3), the
five summand valuations are

    1-4k, -3k, 2-2k, -k, 3.

Regularity of Q forces cancellation of the lowest valuation. For k>1 the
first valuation is uniquely smallest, impossible. Thus k=1 and comparison
of the first two terms gives

    residue_E(P T)=1/2.

Write T=1/(2P)+a with a regular at E. The exact expansion is

    g(P,1/(2P)+a)
      =a/(8P^2)-1/(2P)+1/4+(3a^2)/(4P)
       -a-(1/2)Pa+(3/2)a^3-2P^2a^2+P a^4+P^3.        (9)

If v_E(a)=0 the first term has the unique pole of order two; impossible.
Therefore a=P Z with Z regular. Substitution in (9) shows that the only
possibly polar term is (Z-4)/(8P). Consequently Z=4+P S with S regular.
Every POLAR branch therefore has exactly the finite principal part

    T=1/(2P)+4P+P^2 S,  S regular at E.                 (10)

Conversely (10) makes Q regular, by (6). No intermediate coefficient,
ramified alternative, or additional Laurent stratum was discarded.

## 5. Uniform branch choices are impossible on the whole source

THEOREM MP. Any solution of (4) with {P,Q}=kappa!=0 must have at least one
regular and at least one polar component over P=0. In particular, the
constructor admits NO rational constant-bracket repair when P=0 is
irreducible, regardless of all degrees and coefficients of the source pair.

Proof. If all components are regular, T is regular at every height-one
prime, by section 3, so normality gives T in R. The complete chain rule is

    kappa=g_t(P,T){P,T}.

Both factors are in R, and hence g_t(P,T) must be a nonzero scalar. But P,T
are algebraically independent (otherwise P,Q would not be independent),
and g_t is a nonconstant polynomial. Contradiction.

If all components are polar, define the rational function

    S=(T-1/(2P)-4P)/P^2.

By (10) it is regular at every prime dividing P. At all other height-one
primes, P is a unit and T is regular, so S is regular there too. Normality
again gives S in R. Now Q=B(P,S), whence

    kappa=B_s(P,S){P,S}.

The same constant-unit argument contradicts the nonconstant polynomial
B_s (whose s^3 coefficient is 4p^9). Algebraic independence of P,S follows
from that of P,Q. These are contradictions on the actual global source,
not a claim that branchwise normal coordinates automatically glue. QED.

The proof deliberately stops when regular and polar components coexist.
On a regular component, the candidate global S above has a genuine pole
of order three: T is regular but 1/(2P) is polar, and division by P^2 raises
the pole order. On a polar component, the alternative coordinate T has its
simple pole. Neither is a global regular coordinate, so neither constant-unit
factorization is licensed. This is the precise remaining construction gap.

For R=C[x,y], or the smooth symplectic surface R_n, {P,Q}=kappa also makes
P a submersion. Distinct components of P=0 are therefore disjoint in the
affine source. This permits component selectors in the special-fibre ring;
it does NOT construct a global rational solution T or a Keller pair.
Do not replace the missing construction by an abstract assignment of branch
labels to independently chosen curves.

## 6. Denominators in one source coordinate never repair this map

THEOREM VD. Let P,Q be literal original polynomials in C[x,y] with J(P,Q)
in C*. There is NO solution of Q=g(P,T) with

    T in C[x,y,1/H(x)]

for any nonzero H in C[x], including H constant. All degrees are unrestricted.
The same conclusion holds after a genuine polynomial source automorphism,
with its inverse and Jacobian transported.

Proof. If T is polynomial, section 5's first factorization is already a
contradiction. Otherwise some line x=alpha is a genuine polar divisor of T.
Section 3 forces P=0 identically on that line. Restrict the ORIGINAL Jacobian
there. Since P_y(alpha,y)=0,

    P_x(alpha,y) Q_y(alpha,y)=kappa.

Both are polynomials in y; each is a nonzero constant. Thus Q on that line
is affine linear and (P,Q) is injective on that literal source line.
The primary-checked Gwozdziewicz injectivity-on-one-line theorem (D0/12,
Theorem 1.1 of arXiv:alg-geom/9305008v1) makes (P,Q) an automorphism.

But then C(x,y)=C(P,Q), whereas g(P,Z)-Q is irreducible of degree four over
C(P,Q) by section 1. It cannot have the rational root T in that field.
Contradiction. This last argument does not even require P to lie in the
D0 decoder field; it proves VD for arbitrary original polynomial pairs.

Consequently clearing denominators through functions only of u=x^n cannot
supply a repair either. For a remaining rational construction the polar
components must be genuinely mixed source curves; a pole supported on any
polynomial-coordinate curve is likewise excluded after straightening it
by the actual polynomial automorphism. No general boundary curve is being
silently identified with an embedded affine line.

## 7. Controls, source adapters and exact remaining problem

The curved map is a changed mechanism: (6) proves a genuine nonfinite
escape, so D0/13's finite-factor obstruction cannot close it. Conversely,
its regular escape chart gives the explicit non-Keller control

    P=p, Q=B(p,s), J=B_s,

where the Jacobian is a nonzero constant along p=0 but nonconstant globally.
This control checks that the pole-branch calculation alone is not an
exclusion; the global constant-unit chain rule is the decisive extra step.

On R_n, original-source decoding remains exactly

    u=x^n, q=x(1+x^n y),
    r=sum_(j=1)^n binom(n,j)x^(n(j-1))y^j,
    P_native=P(phi_n)/n, Q_native=Q(phi_n).

No rational T in R_n has been constructed, and no rational native T with
mixed polar components has been constructed. If one is proposed, (4) must
be verified in the actual field, and the entire constant bracket must be
verified after native substitution; local labels and truncated series are
not substitutes.

The remaining question for this constructor is now exact: can a rational T
on one normal constant-unit source realize the regular/polar component
partition (10), make Q=g(P,T) a GLOBAL polynomial, and satisfy the FULL
constant bracket? MP excludes uniform partitions, VD excludes coordinate-
curve polar components, and neither theorem excludes all mixed partitions.
A target change making P-fibres irreducible would change (4); Kaliman's
reduction cannot be invoked while pretending the same quartic equation is
unchanged. No universal A0/B0/C0/E parent is removed.

## 8. Finite fresh-Luna obligations and execution boundary

1. Expand (1)--(3) independently, retain the quadratic normal correction,
   and verify all four rational chart inverse identities.
2. Rebuild (6) from (5), especially coefficients 4p and p^2 s, the constant
   boundary value, the s^4 coefficient, and the exact escaping branch.
3. Audit the DVR reduction (8), every pole valuation, and (9)--(10) directly
   from the full quartic. Check regular and polar strata separately.
4. Verify both uses of normality and algebraic independence in MP. Include
   a mixed-component control where the proposed S is genuinely not regular.
5. Recheck the original-line hypotheses and degree-four field argument in VD.
   Do not apply the line theorem to an arbitrary abstract boundary curve.
6. Keep this result separate from old B_n and R_n monic no-mate theorems;
   this is a nonfinite rational-factorization obstruction, not a universal
   representation theorem for all polynomial Keller pairs.

Executed: live GitHub synchronization/comparison, remote verification of
D0/13, current PLAN read, and the written exact algebra above. NOT executed:
CAS, repository gate, Lean, independent Luna review or a novelty audit.
No execution or promotion receipt is claimed. This is AUTHOR-PROOF.
