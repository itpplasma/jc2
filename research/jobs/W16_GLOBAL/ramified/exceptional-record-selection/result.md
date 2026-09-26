# Source-global amplification of ramified missing primes

26 September 2026. AUTHOR PROOF; independent mathematical review pending.
Job: W16_GLOBAL/ramified/exceptional-record-selection. Target: U1.
Consumer: W16_INTEGRALITY; applicable also to the source-wide U2/U3 reductions.
Read base: 05b94a30aef87475a8cbce28f4cf482cd09de05f.

This is a counterexample-reduction theorem, not a proof of W16 or JC2.
It removes the need to exclude singleton sources separately IF a proposed
consumer excludes every source above a fixed boundary-count threshold.
Ordinary iteration already increases the number of ramified MISSING PRIMES.
Generic translations additionally make their TARGET IMAGE curves increase.
Those two counts must not be identified.

## 1. Objects and statement

For a complex plane Keller map F, use

    R_F=C[F_1,F_2] subset S=C[x,y],
    A_F=integral closure of R_F in Frac(S),
    X=Spec S subset Y_F=Spec A_F -> A2_target.

The last arrow pi_F is finite, and X is its actual source open. This is the
finite-normalization/Zariski-main construction, not an assumption that F is
proper. Let D_F be the finite set of height-one primes in Y_F outside X.
For M in D_F let e_F(M) be its normal ramification index over its target
image curve. Define

    r(F)=|D_F|,
    a(F)=#{M in D_F : e_F(M)>1},
    B(F)=union of the target image curves of those ramified missing primes,
    b(F)=number of irreducible components of B(F).

The symbols a(F), b(F) in this note are COUNTS, not the chart parameters
or the residue degree. In particular b(F)<=a(F)<=r(F). Isolated omitted
points, if present, are not counted and do not affect the proof.

THEOREM A. For any two plane Keller maps H,G,

    r(H o G) >= r(H)+r(G),
    a(H o G) >= a(H)+a(G).                              (1)

More precisely, missing primes of G persist as distinct missing primes of
the composite, with the SAME normal ramification index. Every missing
prime of H has at least one missing prime above it in the composite's
finite normalization. At such a prime N over M,

    e_(H o G)(N)=e_rho(N/M)*e_H(M).                      (2)

Consequently B(H) is contained in B(H o G). The closure of H(B(G)) is
also contained in B(H o G). No equality of these sets is asserted.

THEOREM B. If a nonautomorphic Keller map F exists, then, for every integer
N>=1, there exists a nonautomorphic Keller map K with at least N ramified
missing primes whose target image curves are pairwise distinct. One can
choose K as a finite word of copies of F and translations. If mu(F)=m,
the word using n copies has field degree m^n and Jacobian kappa_F^n.

For missing PRIME count alone no translations are needed:

    a(F^n)>=n*a(F)>=n.                                  (3)

These are statements about a NEW genuine polynomial map on ONE plane.
They do not assert r(F)>=2 for the initially supplied F, and do not place
new primes in its old normalizer or reuse its old coefficient arrays.

## 2. A noninverse has a ramified missing prime

The repository's independently reviewed ramified-prime selector supplies
this input. Its standard argument can also be stated without W16 charts.
If pi_F were unramified at all height-one points, purity over the regular
plane would make it finite etale. A connected finite etale cover of the
complex plane A2 has degree one. The accepted degree-one Keller consumer
then makes F an automorphism. Thus a noninverse has a ramified height-one
prime. It is outside X because F is etale at every point of X.

No q=1, e=2, smooth-normalizer, residue-one, or prime-count hypothesis is
used. Purity and the source-open factorization are the only geometric
entrance facts needed by the amplification argument.

## 3. The finite tower and its ACTUAL source opens

Write the composition with three separately identified planes:

    X_2 --G--> X_1 --H--> X_0.

Inside L_2=C(X_2), use the field tower

    K=C(X_0) subset L_1=C(X_1) subset L_2,

where both inclusions are the ACTUAL pullbacks. They are finite separable
extensions. Let A_H be the integral closure of O(X_0) in L_1 and A_C its
integral closure in L_2. Then A_H is a subring of A_C. Moreover A_C is the
integral closure of A_H in L_2: integrality is transitive, and an equation
over O(X_0) is also an equation over A_H. Both algebras are finite over
O(X_0), so there is a finite surjective morphism

    rho:Y_C=Spec A_C -> Y_H=Spec A_H.                    (4)

Surjectivity here is lying-over for a finite integral extension. It does
NOT assume that either original Keller map is surjective.

Normalization commutes with restriction to an open. Hence

    rho^(-1)(X_1) = Y_G,                                (5)

canonically, with pi_G:Y_G->X_1 the finite normalization of G. The source
open X_2 in Y_G is also the source open X_2 in Y_C: both maps agree on the
function field and on the original morphisms. Thus the boundary is the
DISJOINT set-theoretic union

    Y_C\X_2 = (Y_G\X_2) disjoint-union rho^(-1)(Y_H\X_1). (6)

We do not assume closures of the first set stay disjoint from the second
at special points. The counting below concerns their distinct generic
height-one points, for which (6) is sufficient.

## 4. Old missing primes and their ramification persist

Every M in D_H has at least one height-one prime N in Y_C lying above it:
localize (4) at the DVR O_(Y_H,M), normalize in the finite extension L_2/L_1,
and use lying-over. Finiteness preserves the dimension of these divisors.
All these N are outside X_2 by (5), since their image is outside X_1.
Different M give different sets of N.

At these generic points there is a tower of DVRs

    O_(X_0,Gamma) subset O_(Y_H,M) subset O_(Y_C,N).

Multiplicativity of ramification indices gives (2). In particular every
ramified M of H contributes at least one ramified missing N of the
composite. Its target image is the same Gamma. This proves preservation
of every old ramified branch curve even when the old normalizer is singular
at other points or its boundary has additional unramified primes.

Every missing prime M of G is a height-one prime of the open Y_G in (5).
Its closure defines a different height-one prime of Y_C, with the same
local DVR. It is not one of the primes lying above D_H: its generic point
maps to the actual source plane X_1.

Let Gamma=pi_G(M) and Gamma'=closure(H(Gamma)). Because H is quasi-finite,
Gamma' is a curve, not a point. The local map

    O_(X_0,Gamma') -> O_(X_1,Gamma)

is etale and thus has ramification index one. Composing it with the DVR
at M gives

    e_C(M)=1*e_G(M).                                    (7)

Thus both ramified and unramified missing primes of G preserve their index.
Every ramified M contributes its full target image curve to B(C), since
the finite map Y_C->X_0 has closed divisor images.

Together these two DISJOINT collections prove (1). In fact, writing t_M
for the number of height-one primes above M, we have the exact count

    r(C)=r(G)+sum_(M in D_H) t_M.                        (8)

Extra ramification above an unramified M of H is allowed; this is why the
ramified count in (1) is an inequality rather than a claimed equality.
There is no Kummer-cover/source-field identification in this proof.

## 5. Iteration and distinct target images

A noninverse F has a(F)>=1 by section 2. Apply (1) inductively to its genuine
polynomial iterates to obtain (3). Although the source is again A2 at each
stage, its polynomial pair and its finite normalization have changed. The
new field degree is m^n>1, so these maps remain nonautomorphic.

For distinct IMAGE curves, fix a ramified branch curve Gamma of F and a
closed point p in Gamma. Given a Keller map H, consider the translations

    tau_t(z)=z+t, t in C^2.

The condition H(p+t) not in B(H) defines a nonempty Zariski-open subset of
the translation parameter plane: H is dominant and B(H) is a proper closed
curve set. For every such t, closure(H(tau_t(Gamma))) is an irreducible
curve not contained in B(H). Indeed it contains H(p+t) outside B(H); if its
generic image were inside the closed B(H), the whole image would be inside.
Quasi-finiteness of H guarantees its dimension is one.

Theorem A applied to H o tau_t o F preserves B(H) and adds this new curve.
The chosen ramified prime of F keeps its normal ramification index, by (7).
Therefore

    b(H o tau_t o F) >= b(H)+1.                         (9)

Starting H_1=F and choosing one such translation at each finite stage gives
H_(n+1)=H_n o tau_n o F with b(H_n)>=n. This proves Theorem B. No uniform
choice of one translation for all n is claimed or required.

Untwisted iteration need not increase b(F); it is the ramified PRIME count
that (3) increases without translations. This distinction is essential.

## 6. Exact consequence for the universal proof target

Fix ANY integer N>=1. The following would suffice to prove JC2:

    Every plane Keller map with a(F)>=N is an automorphism. (10)

So would the stronger-hypothesis version with b(F)>=N. If a counterexample
F existed, section 5 would construct a counterexample satisfying the chosen
threshold, contradicting the asserted consumer. Thus excluding all sources
with two ramified missing primes is sufficient for the UNRESTRICTED theorem;
a separate singleton exclusion is not logically necessary for that route.

A uniform absolute upper bound on a(F), r(F), or b(F) over ALL Keller maps
would also imply JC2. A bound depending on the degree of F, its ramification,
or its growing iterate index does not automatically do so. The degree m^n
is explicitly allowed to grow here, and no contradiction is obtained from
growth alone.

This is the lawful replacement for the unproved statement "the original
source must have r>=2". It must be applied BEFORE fixing the source for a
multi-prime proof: start with the amplified map H_n, then form its own
R_n subset A_n subset C[x,y], admit all its actual primes and use its own
complete P_n,Q_n arrays. Never splice old chart equations into the new pair.
No fixed q,e,beta, f, delay, support shape, or source-degree restriction is
transported to H_n without a new proof.

Theorem B supplies an entrance into the global multi-prime domain. It does
not establish its coefficient, geometry, or algebra obstruction. In particular
it does not close W16_INTEGRALITY, W16_SCOPE_ASSEMBLY, U1, U2, U3, or JC2.

## 7. Validation and review contract

The source-level proof is sections 2-5, not an increasing finite census.
The companion verify.py checks full polynomial Jacobian composition and
actual polynomial automorphism inverses. Finite NON-Keller covers
(x^m,y), (x^n,y), with an intervening translation, corroborate old/new
ramification indices and exact discriminant factors:

    Disc_x((x^m+t)^n-T) = nonzero constant *
           T^(m(n-1))*(T-t^n)^(m-1).

Their ramification is in their plane sources, so they are NOT models of
ramified MISSING primes and are never presented as Keller counterexamples.
Mutations check that t=0 merges image curves, a non-quasi-finite outer map
can contract a curve, and composing a non-Keller map does not repair its
Jacobian. These are limited controls, not verification of the geometric
normalization theorem.

Independent review must check the actual pullback field tower, (5), the two
disjoint sets of generic boundary points, preservation of the indices in (7),
and the nonempty translation open. It must also check that (10) is used as
a reduction between hypothetical sources, not as a statement about the
boundary of a fixed source. No source bound or global exclusion is asserted.

Inputs read: current W16 globality gate and source-transfer contract; the
reviewed ramified selector; the all-residue normal-form result; the pole
reduction and the simple-ramification boundary packet. None of the unreviewed
coefficient/pole theorems is needed by sections 3-5.

Primary foundational statements checked as HTML in this pass:
- Stacks Project 02LQ, Zariski's Main Theorem (normalization/open factorization):
  https://stacks.math.columbia.edu/tag/02LQ
- Stacks Project 0BMB, purity of branch locus (seed selector):
  https://stacks.math.columbia.edu/tag/0BMB
- Stacks Project 0BRL, multiplicativity of DVR ramification indices:
  https://stacks.math.columbia.edu/tag/0BRL
- Stacks Project 0EXQ, integral closures in finite separable DVR extensions:
  https://stacks.math.columbia.edu/tag/0EXQ

Composition properties of nonproper value sets are already studied in the
literature; no priority claim is made. This packet proves the stronger
marked-normalization/ramified-prime interface needed here directly, rather
than inferring it from an unmarked asymptotic-curve count.
