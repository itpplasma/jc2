# E-GENERIC 06: an all-odd-degree original-plane control for polar-line-bundle motion

20 September 2026. **AUTHOR-PROOF / EXACT SYMBOLIC CONTROL; fresh Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
Pre-write main: `c2bdd91c038a0a81217bdcf61964f220e7a54ca4`. The comparison from `5b3ade6a4c51750fed9e1cf408166b041890559a` adds only B0/12. Source notes 04 and 05 are unchanged. No CAS, gate, independent review or Lean execution is claimed. The all-degree calculations below are written proofs, not invented computer receipts.

## 1. What this control decides

For every odd n>=5 we construct a polynomial P on the WHOLE A2 with every closed fiber irreducible, rational total function field, generic units exactly C(P)*, and a regular unpointed lift on its compact generic curve of genus (n-1)/2. Nevertheless the pole line bundle of the supplied q has a nonzero connection obstruction. Thus all these source properties do NOT make the unpointed lift automatically preserve the polarization.

The control is NOT Keller. It has two explicitly retained affine critical points of P, and dq also has zeros on the retained generic affine source. Those failures are computed exactly. In particular it is not a counterexample to note 05 and cannot be used to deny a theorem which genuinely consumes J(P,Q)=1 on the original plane.

This tests the changed mechanism of note 05 beyond the two localized hyperelliptic controls: source localization, extra generic units and a nonrational total field are not responsible for the failure exhibited here.

## 2. Literal original polynomials

Fix odd n>=5. Use ORIGINAL coordinates (u,z) on A2 and define

    x=u z-1,
    v=((u z-1)^n+1)/u,
    P=(u-v)/2,     q=Q=z,
    y=(u+v)/2.                                           (2.1)

The quotient defining v is a polynomial: the numerator has zero constant coefficient as a polynomial in u because n is odd. Expanding at u=0 gives

    v=n z-binomial(n,2)u z^2+... .                        (2.2)

Thus every symbol in (2.1) is an actual polynomial in C[u,z]. Direct algebra gives

    u v=x^n+1,
    y^2=x^n+P^2+1.                                      (2.3)

Put k=C(t), t=P, and D=t^2+1. The generic projective curve therefore has affine equation

    C_t: y^2=x^n+D.                                     (2.4)

Its function field is the ACTUAL C(u,z). The inverse field formulas are

    u=y+t,       z=(x+1)/(y+t).                          (2.5)

They recover (2.1) and do not posit a different rational surface with similar branch data.

## 3. Exact open immersion and every closed fiber

Let

    X=Spec C[u,v,x]/(u v-x^n-1),
    H_n(x)=(x^n+1)/(x+1),   H_n(-1)=n.

The map j:A2_(u,z)->X from (2.1) is an OPEN IMMERSION. On D(u) the inverse is z=(x+1)/u. On D(H_n) the inverse is z=v/H_n(x). They agree because u v=(x+1)H_n(x). Conversely either formula recovers x=u z-1 and the polynomial v of (2.1). At u=0,x=-1 this still holds: v=n z.

The image is exactly D(u) union D(H_n), so the missing set in X is the union of the n-1 disjoint affine lines

    u=0, x=a,   a^n=-1, a!=-1,                           (3.1)

with v arbitrary. The remaining line u=0,x=-1 is RETAINED, not missing. The surface X is smooth, since simultaneous vanishing of v,u,-n x^(n-1) contradicts u v-x^n-1=0.

The restriction of P to X is (u-v)/2. Hence the ORIGINAL fiber P=c is isomorphic to

    y^2=x^n+c^2+1

with the n-1 points (x,y)=(a,-c), a^n=-1,a!=-1, deleted. This curve is irreducible for EVERY complex c. Over C(x), x^n+c^2+1 cannot be a square, because it has odd pole order n at x=infinity. Gauss's lemma gives irreducibility of y^2-x^n-c^2-1 in C[x,y]. The argument still applies when c^2+1=0: the cusp y^2=x^n is irreducible, although singular. The indicated open subset is nonempty and reduced, so P-c is prime in C[u,z].

Consequently the original generic ring

    B=(C[P] minus {0})^(-1)C[u,z]

has B*=k*: factor the product of a unit numerator and an inverse numerator into the prime polynomials P-c in the original UFD, exactly as in note 04. This statement is not obtained by deleting more affine curves.

## 4. The affine critical points are retained and explicit

Differentiating (2.1) gives

    P_z=-(n/2)(u z-1)^(n-1).                            (4.1)

A critical point must therefore have u z=1, so u is nonzero. On that locus

    P_u=(1+u^(-2))/2.

Thus the COMPLETE affine critical locus of P is

    (u,z)=(i,-i), (-i,i),                               (4.2)

with respective critical values t=i and t=-i. They correspond under (2.4) to the retained cusp point x=y=0. Neither lies in the deleted set (3.1).

The pair (P,q) has Jacobian J_(u,z)(P,q)=P_u, which is not a nonzero constant and vanishes at (4.2). It is not a Keller pair. The hypotheses "every closed fiber irreducible" and "every closed fiber smooth" are different here; only the former holds.

## 5. The actual complete boundary and pole divisor of q

Over k=C(t), the curve (2.4) is smooth because D is nonzero and x^n+D is squarefree. Its smooth projective completion has genus g=(n-1)/2 and one point infinity. At infinity,

    ord(x)=-2, ord(y)=-n, ord(u)=-n,
    ord(q)=n-2.                                         (5.1)

Let p_a be the k-rational point x=a,y=-t for a^n=-1. The actual source boundary is

    S={infinity} union {p_a : a^n=-1, a!=-1}.             (5.2)

There are n CLOSED k-points, each of residue degree one. The point p_(-1) is retained and has original coordinates u=0,z=-2t/n.

At every p_a with a!=-1, y+t has a simple zero while x+1 is nonzero, so q=(x+1)/(y+t) has a SIMPLE pole. At p_(-1) both numerator and denominator vanish simply and their quotient is regular. There are no other poles. Therefore

    E_q=sum_(a^n=-1, a!=-1) p_a,
    deg(q)=deg(E_q)=n-1.                                (5.3)

In particular infinity is an original omitted point but is a ZERO of q, not a q-pole. This distinction is essential in the polar connection test.

The hyperelliptic genus follows from the degree-two x map with n finite simple branch points and the point infinity: its total ramification is n+1, so 2g-2=-4+(n+1)=n-3. These are not ramification indices of the DIFFERENT degree-(n-1) map q.

## 6. A regular compact lift with genuine exceptional-value poles on the source

Adjoin lambda with

    lambda^(2n)=D=t^2+1.

Retain the extended delta=d/dt. Its value is

    delta(lambda)/lambda=t/(nD).                        (6.1)

Then X=x/lambda^2 and Y=y/lambda^n satisfy the constant equation Y^2=X^n+1. The coefficientwise delta in this constant presentation descends to the derivation

    V(t)=1,
    V(x)=2t x/(nD),
    V(y)=t y/D.                                        (6.2)

Indeed 2yV(y)-n x^(n-1)V(x)-2t=0 by (2.4). The constant presentation proves regularity on the ENTIRE smooth projective generic curve after a finite separable extension; faithful descent proves it on C/k. This is the unique regular semilinear lift because H0(C,T_C)=0 in genus at least two. No substitution of d/dlambda for d/dt has occurred.

In the actual source coordinates (2.5), it is

    V(u)=(t u+1)/D,
    V(z)=-((n-2)t u z+2t+n z)/(nD u).                   (6.3)

The apparent factor u in the second denominator is removable IN THE ORIGINAL POLYNOMIAL RING. By (2.2), 2P+n z=u-v+n z is divisible by u. Thus

    V(z)=-((n-2)P z+(2P+n z)/u)/(n(P^2+1)),

whose numerator is a polynomial in C[u,z]. Both coefficients have only base denominators P^2+1. V is consequently regular on the whole original source after removing the two base fibers P=+/-i; it is not defined merely on a smaller generic affine curve obtained by deleting u=0.

Those two base poles are genuine: on the irreducible fiber P=c, c=+/-i, the polynomial c u+1 is not identically zero. Otherwise u would be constant c and the fiber would reduce to the single cusp point, contradicting its one-dimensionality. Hence V(u) has a pole along the generic point of EACH such original fiber. The same regular compact generic lift does not extend at these values.

The point infinity is fixed by the constant presentation. At p_a with local parameter zeta=x-a, however,

    V(zeta)(p_a)=2t a/(nD),                              (6.4)

which is nonzero over k. Thus all the finite original boundary points p_a in (5.2) move. This agrees with note 04: the regular lift preserves only one closed original boundary orbit, not two.

## 7. Complete holomorphic basis and the exact polar obstruction

The forms

    omega_l=x^l dx/y,     0<=l<=g-1=(n-3)/2,              (7.1)

form a COMPLETE basis of H0(C,omega_C). At finite branch points of the x map, y is a local parameter and dx/y is regular. At infinity the order is n-3-2l>=0. The g displayed forms are linearly independent, and the genus computation gives dimension g. This proves completeness rather than merely checking a guessed subspace.

Compute note 05's tau_E(V) at EVERY q-pole in (5.3), each of multiplicity one. At p_a use zeta=x-a. Since y=-t there,

    omega_l=(-a^l/t+O(zeta)) d zeta,
    V(zeta)=2t a/(nD)+O(zeta).

The complete dual pairing is therefore

    <tau_E(V),omega_l>
      =-2/(nD) sum_(a^n=-1,a!=-1) a^(l+1).              (7.2)

For 1<=l+1<=g<n, the sum over ALL n roots is zero. Removing a=-1 gives -(-1)^(l+1)=(-1)^l. Thus the exact all-degree answer is

    <tau_E(V),omega_l>
       =-2(-1)^l/(n(t^2+1)),   0<=l<=g-1.              (7.3)

Every one of these values is nonzero over k. In particular tau_E(V) is nonzero, so the unique regular compact lift admits NO regular horizontal connection on O(E_q). All conjugate root data were included; in this control the roots already lie in C and every boundary residue degree equals one.

For n=5 the two components are -2/(5D) and +2/(5D). These are deductions from the formula, not reports of a computer run.

The local x-a chart uses t!=0. Its displayed coefficients have an apparent t denominator, which cancels in (7.3). At t=0 the same points are branch points of the x map and another parameter must be used. The rational obstruction class (7.3) has NO pole at t=0. Distinguish this chart change from the genuine exceptional factors D=0.

A finite separable coefficient extension cannot kill this class: H1 of an invertible sheaf on the proper curve commutes with field extension, and the nonzero residue value remains nonzero. Equivalently, polarized constancy after finite extension would give a regular horizontal connection in the constant presentation, contradicting (7.3). Hence the compact curve is isotrivial but its pole LINE-BUNDLE class is not constant under that trivialization, even after further finite extension.

## 8. Where the missing Keller coframe sits, quantitatively

The degree-(n-1) map q on a genus-(n-1)/2 curve has complete ramification degree

    deg R_q=2g-2+2deg(q)=3n-5.

At infinity, q has zero order n-2, so its ramification contribution is n-3. All finite original boundary points p_a, a!=-1, are SIMPLE q-poles, hence contribute zero to R_q. Therefore the remaining ramification multiplicity is

    (3n-5)-(n-3)=2n-2,

and ALL of it occurs on the RETAINED original generic affine curve U. Thus dq does not generate Omega_(U/k). This failure persists for every odd n>=5 and is not just the two exceptional singular fibers of P.

One must not enlarge S by these 2n-2 ramification units and then call the enlarged complement the original source. That operation removes additional affine curves. It changes the ring, the unit group, and the source-to-divisor argument of note 05.

Likewise note 05's divisor D0=(2g-2)E_q-deg(q)div(dq) now has nonzero coefficients at interior zeros of dq. Its support is NOT contained in S, so the original-unit proof of non-torsion in that note is inapplicable. The present control respects, rather than refutes, the polarized obstruction's exact hypotheses.

## 9. Exact mathematical consequence and first gap

The following proposed implication is false, with this all-degree polynomial control:

    original rational polynomial plane + all P-fibers irreducible
      + constant generic units + regular compact unpointed lift
      => zero polar-line-bundle connection class.

The full Keller source additionally requires BOTH a submersion P at every original affine point and a globally nowhere-zero generic dq supplied by the original constant Jacobian. A repaired producer has to consume those missing properties, or a genuinely stronger same-source condition, in an actual equation. It cannot rely on the four properties in the displayed false implication alone.

The lane's remaining sufficient target is still open:

    actual high-genus Keller source
      => unpointed regular lift with tau_E(V)=0,

or the stronger explicit ramification-only lift from note 05. This note supplies a precise obstruction to an automatic-polarization shortcut, not that producer and not an E closure.

## 10. Finite Luna obligations and evidence boundary

Reconstruct (2.1) over C[u,z] for symbolic odd n; verify both inverse charts and the RETAINED line x=-1,u=0; prove every fiber irreducible including the singular values; rederive the complete critical locus (4.2); enumerate the actual boundary and all q poles; prove completeness of (7.1); keep the extended d/dt in (6.1); check removal of the apparent u denominator without localizing the original source; independently check the sign and root power sum in (7.2)--(7.3); and separate t=0 chart failure from genuine poles t=+/-i. Finally check the 2n-2 retained ramification multiplicity and the failure of the coframe hypothesis.

A small exact n=5 or n=7 replay may be useful, but no such execution is claimed by this packet and it cannot replace the all-n proof or source-boundary reconstruction. No new theorem is imported beyond elementary curve Hurwitz/duality and the explicitly proved obstruction formula in note 05. This rational affine-modification construction may have classical antecedents; novelty is unresolved and no historical claim is made.

The actual parent of note 05's creation commit was later verified as `8b8469c6ea34e242b35cfdb50b3ed495c4c489ea`, not its earlier pre-write snapshot `45ecd6a0f16987a17cfbb1cf60d3b07bb05dcdf9`. Two intervening concurrent commits were preserved by the contents API. Their comparison added B/C review material and the scoped review of note 04, not changes to note 05's mathematical inputs. This records the actual parent without rewriting historical pre-write data.
