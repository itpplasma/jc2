# E-GENERIC 04: two closed boundary orbits and a complete partial-jet obstruction

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
This is a self-contained integration of the preceding session's locally delivered two-orbit packet. That session did not commit the packet. The present continuation starts at `c16e44d862fbf2d54bee601b6f2a908aceb0b5dc`; its instruction/dependency reread is `7d94bfdceac039dd85b029c986a94c402009bbec`; pre-write main is `c3a00cbe69812885261dc0cad823444318edc627`. The last comparison adds only B0/09 and C0/E-continuation/02. The three existing E-GENERIC notes are preserved.

No CAS, repository gate, independent review or Lean execution is claimed. The mathematical proof below is the evidence offered for review, not a review PASS. No shared dashboard is modified.

## 1. Exact source and claim

Let A=C[x,y], let P,Q in A satisfy J(P,Q)=1, and make the legally recorded Kaliman target reduction before constructing any generic-fiber datum. Every P-c is irreducible. The original source stays A^2; no old RNS degree data is transported unchanged. Put

    k=C(t), t=P, L=C(x,y), B=(C[P] minus {0})^(-1)A.

Let C/k be the smooth projective geometrically integral curve with function field L, let U=Spec B and S=C minus U, and assume g(C)>=2. These are the actual curve and the FULL original affine boundary. Source geometric integrality and the unit/coframe statements below are the reviewed inputs of docs/irreducible-fiber-genus.md and packets 186--187.

**Theorem TO.** There is no C-derivation V of L extending d/dt which is regular on the entire C and preserves two distinct CLOSED k-points a,b of S. Preservation means tangency to all their conjugates after finite separable splitting, with the extended d/dt. Other points of S need not be preserved.

This is a necessary obstruction on a hypothetical source, not an existence assertion about such a source. It gives a weaker sufficient target than full E compatibility: constructing just this regular two-orbit lift would already be a contradiction. No construction of that lift is supplied here.

## 2. Source units and the first evaluation of one divisor

We have B*=k*. Indeed a unit f/p(P) has an inverse g/q(P), so fg=p(P)q(P) in the UFD A. Since every P-c is irreducible, unique factorization makes f a scalar times a product of these prime factors. Its localization is in k*. This calculation is in the ORIGINAL ring; it is not asserted after an arbitrary splitting extension.

Set

    d_a=[kappa(a):k], d_b=[kappa(b):k], d=gcd(d_a,d_b),
    D_ab=(d_b/d)a-(d_a/d)b.                              (2.1)

This is a nonzero degree-zero divisor. Its Picard class has infinite order. For if nD_ab=div(f), n>0, both f and 1/f are regular on U, so f is a unit of B and lies in k*. Its divisor on C is zero, a contradiction.

The proof will evaluate THIS SAME class as torsion from the assumed lift. It does not compare anonymous Picard groups or combine different source models.

## 3. Complete generic regularity gives pointed isotriviality

We include the algebraization step. It is not enough to cite uniqueness of a lift or finiteness of automorphisms.

Choose a finite separable extension K0/k splitting a+b and extend d/dt uniquely. Spread the smooth projective pointed curve over an open subset T of the smooth complex curve with function field K0. After shrinking, it is a smooth projective family with disjoint labeled sections. The generic lift is a rational vector field on the total surface. Regularity at every point of the generic complete curve excludes horizontal poles. Delete the finitely many base values containing its other poles, the poles and zeros of the base derivation, and the failures of disjointness of sections. Smoothness of the surface then makes the field regular everywhere over the remaining T: coefficients of a rational section of a locally free sheaf regular at every height-one point extend across codimension two. Tangency spreads by the same local argument.

On a small analytic disk in T the base vector field has a local flow coordinate. Compactness of the complete central fiber gives a common small time disk for the lifted flow. Properness and the inverse flow then identify WHOLE neighboring compact fibers, not merely dense affine subsets. Tangency preserves the labeled marked sections. Hence the pointed fibers over this disk are holomorphically, and therefore algebraically, isomorphic to one fixed complex pointed projective curve (C0,M0).

The relative Isom algebraic space between that constant pointed curve and the given family is of finite presentation. For the unpointed assertion use Stacks 109.5.1, tag 0DSP; preserving the finite labeled sections imposes closed conditions. Its image in T is constructible. It contains the analytic disk, so it contains infinitely many closed points of the irreducible algebraic curve T. A constructible subset of an irreducible curve which does not contain its generic point is finite. Thus the generic Isom fiber is nonempty. An etale scheme chart and a closed point of that nonempty finite-type generic fiber give an isomorphism over a finite extension. Enlarge to a finite Galois K/k containing K0. We obtain

    (C,a+b)_K is isomorphic to (C0,M0)_K.                (3.1)

No regularity at the deleted special values has been asserted. The derivation remains the extended d/dt throughout.

## 4. Constant descent and the rational quotient

For a smooth projective complex curve of genus at least two, deg T_C0=2-2g<0, so H0(T_C0)=0. Its automorphism scheme is separated and finite type; in characteristic zero it is smooth, and the displayed tangent-space vanishing makes it zero-dimensional and finite. Since C is algebraically closed, every automorphism after any extension of constants is a constant complex automorphism. The precise background is Stacks 109.7, tag 0DST; the genus hypothesis is checked by the negative degree, not assumed from an affine automorphism statement.

Transport G=Gal(K/k) descent through (3.1). Its constant automorphism cocycle is a homomorphism (up to the harmless opposite-action convention). Let H be its image in Aut_C(C0). It preserves M0 as a set. Geometric integrality supplies the linear disjointness needed for actual field descent, and

    L=K(C0)^G,       C(C0)^H is a subfield of L.          (4.1)

A kernel of G->H is allowed. Let Y=C0/H be the smooth projective complex quotient curve. Its function field embeds in the ORIGINAL rational field C(x,y). A dominant rational map A^2 --> Y restricts nonconstantly to a suitable affine line: choose a nonconstant rational function from C(Y) and a line on which its restriction is nonconstant and the map is defined generically. Properness extends this to a nonconstant P1->Y. Riemann--Hurwitz gives

    -2=n(2g(Y)-2)+R, n>0, R>=0,

so Y=P1. A rational base-changed source is not substituted for the actual rational total field at this step.

## 5. Second evaluation of the same divisor

The two closed points a,b correspond to two distinct H-orbits O_a,O_b in M0. Their sizes are d_a,d_b; these are residue degrees, not ramification indices of q. On Y=P1 choose a rational function with divisor the image of O_a minus the image of O_b. Pull it back to C0. Because it is H-invariant it belongs, by (4.1), to the ORIGINAL L.

The quotient ramification orders at these orbits are |H|/d_a and |H|/d_b. After descent its divisor on C is therefore

    div(u)=(|H|/d_a)a-(|H|/d_b)b
          =(|H|/lcm(d_a,d_b)) D_ab.                    (5.1)

The multiplier is a positive integer. Separably splitting a closed point does not multiply its valuation; it replaces it by all its conjugates. Thus (5.1) retains residue degrees correctly. It makes [D_ab] torsion, contradicting Section 2. This proves Theorem TO.

Notice that u has no zero or pole at the other, possibly moving, points of S. Hence it is still a unit on the original U. Full preservation of S was not used.

More generally the same argument, for s preserved closed points, constructs s-1 independent units on their complement. The upper rank bound is s-1 because principal supported divisors have weighted degree zero. This gives exactly rank O(C minus M)^*/k*=s-1 under the rational-total-field and regular pointed-lift hypotheses.

## 6. The complete partial-jet problem

We now give a precise weaker existence problem without silently ignoring boundary regularity. Retain q=Q and ALL points of the original S. After a finite normal separable splitting extension write

    q=alpha_b+unit*z_b^e_b at finite omitted b,
    q=unit*z_a^(-m_a) at q-poles a.

Let M be a reduced union of CLOSED boundary points to be preserved, with epsilon_p=1 on M and zero otherwise. Define

    E_M=sum_(a in S_inf) (m_a+1-epsilon_a)a,
    Z_M=sum_(b in S_fin) (e_b-1+epsilon_b)b.              (6.1)

An unmarked e_b=1 point contributes a zero-length factor, but remains in the boundary record. This is a proved regularity condition, not omission from the source.

Let D0(q)=0,D0(t)=1 and Dq(q)=1,Dq(t)=0 be the actual Keller derivations. Every extension of d/dt is V=D0+hDq. With the coefficientwise local derivation delta_z fixing z,

    V(z)=(h-delta_z q)/q_z.                             (6.2)

At a finite b, regularity requires divisibility of h-delta_z q by z^(e_b-1); tangency requires one additional order. Because delta_z q=delta(alpha_b) modulo z^e_b, the exact condition is

    h=delta(alpha_b) modulo z_b^(e_b-1+epsilon_b).       (6.3)

At a q-pole, q_z has order -m_a-1 and delta_z q has order at least -m_a. Regularity allows h a pole of order m_a+1; tangency allows at most m_a. At every other point dq is a unit and h must be regular. These statements prove the full equivalence

    o_M=0 in coker(L(E_M)->O_ZM)
      iff a lift is regular on all C and tangent on M,  (6.4)

where o_M is represented by the complete vector in (6.3). The entire space L(E_M), not a guessed polynomial-in-q subspace, occurs.

The exact divisor identity is

    Z_M-E_M=div(dq)+M.

Consequently O(E_M-Z_M)=T_C(-M) and the evaluation kernel is H0(T_C(-M))=0 in genus at least two. This proves uniqueness, not existence.

Before splitting, degrees use every residue factor [kappa(p):k]. The whole construction is Galois invariant; delta commutes with Galois automorphisms by uniqueness of separable extension. Solvability descends by finite-dimensional linear algebra, and uniqueness also descends the solution itself. Two geometric conjugates of ONE closed point are not two admissible orbits in Theorem TO.

It follows that o_M is nonzero for every M containing at least two closed boundary points of a hypothetical reduced high-genus Keller source. Such pairs are available: q has a pole, and the positive canonical degree together with the negative pole orders of dq forces a finite zero of dq. The affine coframe places that zero in the omitted boundary.

## 7. Full dual and original polynomial provenance for this partial problem

Ordinary curve duality gives the perfect residue pairing

    coker(ev_M)^dual =
      H0(omega_C(Z_M-E_M))/H0(omega_C(-E_M)).            (7.1)

This follows either by dualizing the full divisor exact sequence or by checking the local principal-part pairing and its dimensions through Riemann--Roch. The latter dimension calculation proves completeness of the dual representation, not vanishing of the distinguished class.

For eta=f dq the numerator space in (7.1) has the EXACT bounds

    v_b(f)>=2-2e_b-epsilon_b,
    v_a(f)>=2m_a+2-epsilon_a,
    f regular at every original affine point.           (7.2)

These follow by adding the differential orders e_b-1 and -m_a-1 respectively. The residue functional is

    sum_b Tr_(kappa(b)/k)
          (delta(alpha_b) Res_b(f dq)).                 (7.3)

Where e_b-1+epsilon_b=0 the form is regular and the summand is zero, as it must be.

On the actual source, Omega_(B/k)=B dQ. Hence every such f lies in B, not just in an abstract isomorphic affine coordinate ring. Write f=A0/s(P) and clear the nonzero base denominator. Every generic-fiber valuation in (7.2) is unchanged because s(t) is a scalar in k*. Thus (7.3) has complete original-polynomial representatives, with all exceptional zeros of s recorded. Clearing a base denominator is not a special-value extension theorem.

## 8. Controls and exact failure boundaries

For the localized family y^2=q^n+t, n odd >=5, the full lift h=q/(nt) exists and has a genuine pole at t=0. Its affine source has the extra unit y. Over k=C(t), the divisor y is b-n infinity where b is the ONE closed point y=0 of residue degree n. Thus the contradiction of Section 2 is unavailable exactly because the original localized unit group is not k*. This is not a Keller-plane counterexample.

For y^2=q^n+q+t the full lift fails by the reviewed complete affine-exhaustion control. An explicit dual form eta=dq/y^2 has pairing -2 sum 1/(n alpha^(n-1)+1)^2, which at t=0 is -2n/(n-1), nonzero. This all-odd-degree calculation requires no numerical root finding.

The partial criterion really can succeed where the full criterion fails. Take the constant curve y^2=q^5-1 over k=C(t), mark the fixed points infinity and (q,y)=(1,0), and additionally omit the moving closed pair q=t,y^2=t^5-1. The coefficientwise delta is a regular lift preserving the two fixed marks, while uniqueness of a regular lift in genus two prevents another lift from preserving the moving pair. This is not a rational-total-field example: its total field is C(C0)(t), not C(x,y). It tests the dropped conditions, not the source theorem.

On the monomial localized family, additionally omitting BOTH unramified points q=1 makes full tangency fail because the formerly unique h has value 1/(nt), while their value velocity is zero. Keeping them unmarked in the partial problem demands regularity only; their zero-length factors are then intentional. Both points, their shared value, and the extended coefficient field remain in the record.

## 9. Integration and exact open implication

This file preserves the full-space AE and trace-witness work of notes 01--03. It does not claim their authorship or review. The E-SPECIAL full generic-lift consumer now has the scoped independent review in ../E-SPECIAL/04-luna-finite-monodromy-review.md, blob 05e60d3432988687821f657322eb9aacd8e3d655. The present argument neither assumes its finite-degeneration theorem nor independently reviews it.

No red source producer is closed. A sufficient remaining target is:

    actual reduced high-genus Keller source
      => o_M=0 for SOME union M of two closed boundary orbits.

That is weaker than full E vanishing, but it has not been proved. The theorem establishes an obstruction/consumer, not its missing producer. No universal mathematical claim is inferred from a file's presence on main.

Fresh Luna obligations: (i) rebuild the original-unit calculation and non-torsion divisor; (ii) check compact flows, Isom constructibility and finite algebraization; (iii) verify constant Galois descent and the quotient's rationality; (iv) verify every degree and integer multiplier in (5.1); (v) rebuild (6.1)--(7.3), including unmarked e=1 points and all poles; (vi) check the controls and distinguish closed orbits from split points. No acceptance is asserted.

Primary background checked in this continuation: Stacks tags 0DSP (Isom for proper curve families), 0DST (automorphism schemes and tangent criterion), and 0B5B (curve Riemann--Roch/duality). Chevalley constructibility is used in its finite-presentation form. These are classical inputs, not novelty claims. Source reduction/unit/coframe references are the existing reviewed repository records. Proposed bibliography and graph changes remain inside the lane's later integration handoff.
