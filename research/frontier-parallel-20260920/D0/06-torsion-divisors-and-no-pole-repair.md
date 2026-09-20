# D0-06: torsion divisors forbid every quasi-finite pole repair

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, user-assigned D0 continuation.
Novelty: INDEPENDENT-REDERIVATION of standard divisor arguments, with a
source-explicit D0 application; no historical novelty claim.
No polynomial Keller counterexample or unrestricted JC2 proof.

Initial continuation head: 33a38cdbc37166321b371a668c277231a94923b1.
Previous conversation's last head: a9a62c0438e5736c318b19b1ee633c160c79ae9a.
Their comparison added the scoped Luna pass for D0/01 and unrelated E work.
The D0 two-layer review was read; it does not review D0/02--04.
Pre-write head: dec41ba71e26579dd005ded3639607fa19f90c8e.
Comparison from 33a38cd adds only B0/06 and C0/03, not D0 dependencies.
Only research/frontier-parallel-20260920/D0/ is written.

## Contract

CLAIM: after passing from the old B_n to the maximal original-polynomial
ring R_n, NO dominant quasi-finite change of source with constant units can
turn a genuinely polar rational function of R_n into a regular function.
Consequently all rational birational Darboux coordinates on this surface
fail to produce polynomial plane pairs, even after arbitrary finite chains
of etale surface endomorphisms and polynomial target automorphisms.

SOURCE: for every n>=2,

    A_n = C[u,q,r]/(q^n-u-u^2 r),  X_n=Spec A_n,  K_n=Frac A_n,
    {u,q}=u^2, {u,r}=n q^(n-1), {q,r}=1+2ur.

A_n denotes the COMMUTATIVE surface ring in this note, not a Weyl algebra.
It is the R_n of D0/04. The native map is

    phi_n(x,y)=(x^n, x(1+x^n y),
      sum_(j=1)^n binom(n,j)x^(n(j-1))y^j).

INPUTS: D0/04's native map and field dictionary, rechecked algebraically
below. The universal divisor lemma has no RNS, A0, C0, or E dependency.
The birational consumer uses Zariski's Main Theorem at its exact ordinary
quasi-finite/separated scope, not a projective extension claim.

CONSTRUCTION BEING TESTED: start with a rational bracket-one pair on X_n,
precompose with increasingly complicated etale endomorphisms to cancel its
poles, then apply the native decoder. D0/04 rejected one explicit lift and
all its vertical shears; this note excludes the WHOLE stated mechanism.

## 1. Exact divisor class group and units

THEOREM 1. X_n is smooth and integral, and

    Cl(X_n)=Pic(X_n)=Z/nZ,
    A_n^*=C^*,
    div_Xn(u)=n L,  L=V(u,q).

Proof. The polynomial q^n-u-u^2r is primitive and linear in r over C[u,q],
hence irreducible (u^2 and q^n-u have gcd 1). Its partial derivatives are

    -1-2ur,  n q^(n-1),  -u^2.

If the last vanishes then u=0, and the first is -1; hence the hypersurface
is smooth. In particular it is normal and Weil and Cartier classes agree.

After inverting u,

    A_n[1/u]=C[u,u^(-1),q],  r=(q^n-u)/u^2,

which is factorial with units exactly c u^j (c in C*, j in Z). The reduced
zero locus of u is the single prime L=V(u,q), with coordinate ring C[r].
At its generic point 1+ur is a unit and

    u(1+ur)=q^n.

Here q generates the maximal ideal: the equation solves u as an element
of (q^n) in the local DVR. Thus v_L(q)=1, v_L(u)=n, and div(u)=nL.

Every divisor on X_n becomes principal after inverting u. Subtracting that
principal divisor leaves an integer multiple of L, so Cl(X_n) is generated
by [L]. If mL=div(h), h has neither zeros nor poles on X_n minus L. Hence
h is a unit of the normal Laurent ring C[u,u^(-1),q], namely c u^j. It
follows that m=nj. These are exactly all relations, proving Cl=Z/nZ.
Likewise a unit of A_n is c u^j with v_L=nj=0, so j=0. QED.

In particular EVERY prime divisor D of X_n has a positive multiple that
is the complete zero divisor of one regular nonconstant function. Taking
the multiple n suffices. This does not say D itself is principal.

## 2. Universal quasi-finite pole-reflection lemma

THEOREM 2. Let Y and Z be normal integral affine complex surfaces. Assume
Cl(Y) is torsion, Gamma(Z,O_Z)^*=C*, and f:Z->Y is dominant and quasi-finite.
Then every prime divisor D of Y is dominated by a prime divisor E of Z.
For every h in C(Y),

    f^*h in Gamma(Z,O_Z)  iff  h in Gamma(Y,O_Y).       (2.1)

Equivalently,

    f^*C(Y) intersect Gamma(Z,O_Z) = f^*Gamma(Y,O_Y).   (2.2)

No etaleness, finiteness, Galois assumption, or set-theoretic surjectivity
is needed. Quasi-finiteness and the unit hypothesis are essential.

Proof. Fix D. Torsion of [D] gives m>=1 and a rational function a_D with

    div_Y(a_D)=mD.

Normality and affineness imply a_D is regular, since it has no height-one
pole. It is nonconstant. Dominance implies a_D composed with f remains
nonconstant. The constant-unit hypothesis makes it a nonunit. Thus its zero
locus has a prime divisor E (principal ideal theorem in the source domain).
The image of E is contained in D. Quasi-finiteness forbids E from mapping
to a point: a fiber would then contain a curve. Hence E dominates D.

The resulting local homomorphism of DVRs O_(Y,D)->O_(Z,E) is local and
injective, so

    v_E(f^*h)=e(E/D) v_D(h),  e(E/D)>=1.              (2.3)

A unit of the first DVR remains a unit of the second, which justifies the
formula for a quotient, not merely for the chosen equation a_D. If h has
a pole at D, its pullback has a pole at E. Therefore a regular pullback
forces all height-one valuations of h to be nonnegative. Normality of Y
then makes h regular. The reverse implication is a morphism pullback. QED.

This argument is the standard divisor mechanism behind polynomial/rational
intersection results for Keller maps. Applying it to Y=Z=A^2 gives
C(P,Q) intersect C[x,y]=C[P,Q] for a polynomial Keller map. That familiar
specialization is not claimed as a new A0/B0 theorem.

## 3. Apply to every original-plane source, not only one finite formula

For Y=X_n, Theorem 1 supplies all target hypotheses of Theorem 2. Hence for
EVERY dominant quasi-finite morphism f:A^2->X_n and EVERY h in K_n,

    h(f(x,y)) polynomial  iff  h in A_n.               (3.1)

The native phi_n is one such f. At every source point the three minors are

    J(u,q)=n u^2,
    J(u,r)=n^2 q^(n-1),
    J(q,r)=n(1+2ur).

They cannot all vanish. Since X_n and A^2 are smooth surfaces, the map is
etale and in particular quasi-finite. Dominance follows on u!=0. Theorem 2
therefore gives an independent divisor-theoretic proof of D0/04's exact
intersection, without assuming the invariant-Laurent calculation.

If eta:X_n->X_n is ANY dominant quasi-finite endomorphism, its source also
has only constant units. Thus

    eta^*K_n intersect A_n = eta^*A_n.                 (3.2)

For any finite composition of etale endomorphisms eta_i, (3.1)--(3.2) give

    h composed with eta_k ... eta_1 composed with phi_n
      is polynomial  iff  h in A_n.                  (3.3)

A genuinely polar rational coordinate cannot be repaired by this process,
regardless of degrees, number of compositions, or parameter values. The
maps need not preserve the chosen bracket for pole reflection to hold.
When constant-Jacobian scaling is also required, it must be checked
separately; regularity has already failed before that issue arises.

## 4. No regular birational Darboux chart

THEOREM 3. There are no F,G in A_n with

    {F,G}=kappa in C*,  C(F,G)=K_n.                    (4.1)

Proof. The displayed generator brackets never vanish simultaneously. They
define a nowhere-degenerate bivector on the smooth surface X_n. Equation
(4.1) therefore makes (F,G):X_n->A^2 etale. The field equality makes it
birational. This morphism is separated and quasi-finite, so Zariski's Main
Theorem identifies it with an open immersion into its finite normalization.
The target A^2 is normal and the fields agree, so that normalization is A^2
itself. Thus X_n is an open subset of A^2.

Every prime divisor of an open subset of A^2 is principal as a Weil divisor:
take its closure in A^2, which has an irreducible polynomial equation, and
restrict that equation. Hence the class group of any such open subset is
zero. This contradicts Cl(X_n)=Z/nZ for n>=2. QED.

The cited interface is Stacks, Section 37.43, Lemma 37.43.2, tag 02LQ;
finite birational to a normal target is an isomorphism, tag 0AB1. Both
primary HTML statements were read on 2026-09-20:
https://stacks.math.columbia.edu/tag/02LQ
https://stacks.math.columbia.edu/tag/0AB1
Their hypotheses are matched above. No compactification extension is used.

In particular the field Darboux pair (q,1/u) has bracket one but a pole of
order n on L. ANY rational birational symplectic change of these coordinates
still generates K_n; Theorem 3 says its two coordinates cannot both be
regular on X_n. Theorem 2 then prevents all quasi-finite native pullbacks
and all etale self-map chains from concealing the remaining pole.

Polynomial target automorphisms cannot alter this conclusion. If T and
T^(-1) both have polynomial coordinates and T(h_1,h_2) has regular
coordinates, composing with T^(-1) makes h_1,h_2 regular. This proves the
obstruction without assuming a triangular target transformation.

## 5. Mandatory negative controls

(A) Drop quasi-finiteness. The dominant map

    f:A^2_(s,t)->A^2_(a,b),  (a,b)=(s,st)

pulls the polar rational function b/a back to t. Its entire s=0 curve is
contracted. Both varieties have torsion class group and constant units;
this is precisely why quasi-finiteness cannot be omitted.

(B) Drop constant source units. The open immersion

    C* x A^1 -> A^2

makes 1/a regular. It has nonconstant invertible a, unlike the sources in
Theorem 2.

(C) Drop torsion of the target class group. The old B_n decoder makes
u=q^n/w polynomial although u has a genuine pole on the removed curve
V(w,r). D0/04 identifies its target open X_n. This is not a counterexample
to Theorem 2: its old target has a nontorsion divisor class. The enlargement
B_n->A_n and the no-further-pole-repair theorem concern different targets.
No claim of a computed old class group is needed for the first two
controls; the old example independently tests the necessity of a target
hypothesis rather than silently using Theorem 2 on B_n.

(D) Drop birationality in Theorem 3. The theorem is silent: an actual
regular bracket-one pair would have [K_n:C(F,G)]>=2. Its native degree is
n times that degree, not simply n. This is the genuinely surviving
constructor, not excluded by a rational-coordinate argument.

## 6. Changed construction and graph scope

The rational-birational-Darboux-plus-etale-pole-repair mechanism is now
excluded uniformly at AUTHOR-PROOF scope. Do not spend a larger support
budget composing the published pseudo-plane endomorphisms to repair a
fixed polar Darboux chart. No such quasi-finite composition repairs a pole.

The next mechanism must construct an intrinsic NONBIRATIONAL map

    (F,G):X_n->A^2,  F,G in A_n, {F,G}=kappa,

rather than disguise rational coordinates of K_n. Its generic field degree
must exceed one. This remains OPEN. The commutative surface ring and its
literal original-plane decoder remain viable as a sufficient constructor.

No existing red A0/B0/C0/E parent is removed. POISSON_COUNTEREXAMPLE is not
closed. The proposed D0_PSEUDOPLANE_BRACKET_ONE parent is narrowed by a
complete mechanism-level exclusion; shared dashboards are untouched.

## 7. Finite Luna obligations and execution boundary

1. Rebuild Cl(X_n) and units directly from the localization, including the
   exact multiplicity n of L and the proof that there are no extra relations.
2. Audit Theorem 2 at every hypothesis: the effective principal multiple,
   existence of E, dimension of its image, and the DVR formula for arbitrary
   rational h. Replay controls (A) and (B).
3. Verify all three native minors and apply (2.2) independently of D0/04's
   previous invariant-ring proof. This is also an independent check on that
   unreviewed source adapter, not a review PASS claimed by this author.
4. Audit the birational etale/open-immersion interface and Cl obstruction;
   verify that no claim about arbitrary degree is smuggled into Theorem 3.
5. Test (q,1/u), its pole valuation, arbitrary polynomial target
   automorphisms, and a supplied published etale self-map as controls of
   (3.3). No numerical test is the universal proof.

Executed: live GitHub reads/comparisons, primary Stacks HTML reads, and the
written algebraic proofs. NOT executed: CAS, repository gate, Lean,
independent review. No receipts are invented; all promotion remains with
fresh Luna review. Bibliographic/shared-graph updates are proposals only,
consistent with the assigned D0-only write scope.
