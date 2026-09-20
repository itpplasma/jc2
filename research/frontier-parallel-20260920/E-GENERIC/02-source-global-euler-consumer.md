# E-GENERIC 02: generic compatibility has a source-global Euler consumer

20 September 2026. **AUTHOR-PROOF; independent Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
Source and pre-write main: `f75267aac48e56b897dedabbc36a7f326c94c24a`.
No CAS, gate, independent-review or Lean receipt is asserted.

## 0. Result and exact boundary

This note proves a conditional source theorem stronger than the old generic-to-special sufficient chain:

    actual reduced Keller plane of generic genus >=2
      + zero COMPLETE generic E obstruction
      => contradiction.                                    (SE)

It does not prove that an arbitrary reduced Keller plane has zero obstruction. Rather, it proves that a hypothetical high-genus survivor must have a NONZERO distinguished obstruction. The missing universal source-vanishing theorem remains open.

The proof bypasses extension of the generic vector field at exceptional values. It proves that those values are total collisions of the actual nonproper locus, that their original affine fibres are C*, and that the Euler characteristic of the whole polynomial plane is then impossible.

The concurrent E-SPECIAL note `../E-SPECIAL/01-extension-defects-and-euler-replacement.md`, blob `65bf7496d0cb823520a435f8b104b49c693742bf`, already contains an Euler consumer with an open special-fibre input. The argument below supplies that input in the zero-obstruction case through the actual finite normalization, NOT through an unproved finite-monodromy degeneration assertion. The concurrent note is author work, not an independent review of this note.

## 1. Quantified source theorem

Let F=(P,Q):U=A^2_C -> A^2_(t,q) be a polynomial map with J(P,Q)=1. Assume every P-fibre is irreducible. Write mu=[C(x,y):C(P,Q)] and let D be the COMPLETE nonproper-value locus, including images of omitted unramified sheets. Assume projection D->A^1_t is finite; Section 2 proves the legal coordinate adapter and also explains the existing nonvertical boundary-line adapter.

Let C/C(t) be the smooth projective completion of the actual generic P-fibre. Its marked set S is exactly the full complement of that affine fibre; q=Q. Suppose g(C)>=2.

**Theorem SE.** The complete class o_log(C,q,S,d/dt) is nonzero. Equivalently, the generic logarithmic-lift hypothesis is incompatible with this actual high-genus polynomial source.

This is not a claim that such a high-genus Keller source exists. Combining the theorem with a future universal vanishing theorem would exclude the high-genus branch; the present theorem alone does not exclude a nonzero-class survivor.

The proof uses the finite-normalization/open-embedding facts in `docs/proof.md`, Theorems 1--4 and Section 5. The main argument does NOT require an unproved smooth projective extension, does NOT require a uniform Picard-rank bound, and does NOT require the normalization boundary to be smooth or its different components to be disjoint globally.

## 2. Legal target reduction and completeness of Delta

Fix the original map F_0 and every target automorphism with its inverse BEFORE constructing the generic curve. Kaliman's proof first makes a polynomial target change and then permits P=P_1+b Q_1 for b outside a finite exceptional set, with all fibres irreducible. Read depth: primary paper, printed pp.45,49,50; in particular the final cofinite-direction choice is explicit on p.50.

The same initial choice can make projection of every nonproper-image curve finite. Indeed, after the polynomial target change, take a squarefree equation d_0(u,v) of the nonproper curve and let d_N be its highest homogeneous part. Under t=u+bv, q=v, the coefficient of q^N in d_0(t-bq,q) is d_N(-b,1). This is a nonzero polynomial in b, so it excludes only finitely many more values. For every remaining b, division by this nonzero constant makes the equation monic in q. This is an additional finite exclusion in the same initial reduction, not an unlicensed change of P after generic compatibility has been assumed.

There is also no need for an extra target change when using the existing source record of note 01: a nonconstant polynomial p_j(w_j)=P|E_j on every affine-line boundary normalization makes q_j(w_j) integral over C[P]. Its image curve, and then the finite union D, is therefore finite over the selected P already. This proves finiteness for the nonvertical choice made in the reviewed generic-fibre source package.

Let Y be the finite normalization of C[t,q] in C(x,y), with j:U->Y the actual open immersion, pi:Y->A^2 finite, and B=Y\U. Then D=pi(B). On the generic t-fibre, the finite omitted points are precisely B_eta; the other omitted points of C are the poles of q. Hence the squarefree polynomial of DISTINCT finite omitted q-values in note 01 is exactly the monic reduced equation

    Delta(t,q)=0 of D, with Delta in C[t,q].                (D)

This identification retains images of e=1 omitted points. It is not the discriminant of a guessed order and is not restricted to the branch locus of pi. No vertical image component is lost: finiteness over t precludes such a component.

If D were empty, F would already be a finite etale connected cover of A^2, hence have mu=1 and a polynomial inverse by the standard degree-one consumer. Its P-fibres would have genus zero. Thus D is nonempty under the hypotheses of SE. Likewise mu>1, since mu=1 closes the standard polynomial inverse argument. Theorem AE and Riemann--Hurwitz imply d=deg_q Delta>=2 on the present branch.

## 3. Polynomial affine motion has only total finite collisions

Assume, for contradiction, that the generic obstruction vanishes. Note 01, Theorem AE and Corollary AP, then give one pair a,beta in C(t) such that

    Delta_t+(a q+beta)Delta_q=d a Delta.                    (3.1)

Set zeta=-coefficient_(q^(d-1))(Delta)/d and write the centered polynomial

    Phi(t,X)=Delta(t,X+zeta(t))
            =X^d+sum_(i=2)^d c_i(t) X^(d-i).

All zeta,c_i are POLYNOMIALS in t by Section 2. From note 01,

    beta=zeta'-a zeta,   c_i'=i a c_i.                      (3.2)

Choose j with c_j nonzero. Such j exists because d>=2 and Delta is generically squarefree. Thus

    a=c_j'/(j c_j).                                       (3.3)

Let Sigma be the set of complex zeros of c_j. This set is independent of the chosen nonzero c_j: for any nonzero c_i, equation (3.2) implies

    ord_c(c_i)/i = ord_c(c_j)/j.                            (3.4)

Here the formula follows by comparing residues of c_i'/c_i=i a and c_j'/c_j=j a. Consequently Sigma is also the set of finite poles of a. Every such pole is simple with positive rational residue

    rho_c=ord_c(c_j)/j>0.

At c in Sigma all nonzero c_i vanish; identically zero coefficients already vanish. Therefore

    Delta(c,q)=(q-zeta(c))^d.                              (3.5)

Thus D meets the target line t=c in precisely ONE point, regardless of the number of source points above it or the ramification multiplicities.

There are no further finite collisions. To see this explicitly, in a splitting field let the distinct roots be alpha_1,...,alpha_d. Their differences satisfy

    delta(alpha_i-alpha_l)=a(alpha_i-alpha_l).

For the nonzero polynomial discriminant R(t)=Disc_q Delta this gives the rational identity

    R'/R=d(d-1)a.                                         (3.6)

The poles of the logarithmic derivative of a nonzero polynomial are precisely its zeros, so the zero set of R is exactly Sigma. This proves that every slice outside Sigma has d distinct finite values and that no collision stratum has been omitted.

One may also choose an algebraic A with A^j=c_j. Keeping the EXTENDED d/dt, (3.2) implies c_i/A^i is constant. Equivalently, the roots have the form

    alpha_i=zeta+A lambda_i,   lambda_i in C distinct.      (3.7)

The constants field of an algebraic extension of C(t) is C. Formula (3.7) is only a useful algebraic description; the argument below does not replace d/dt by a derivation in a ramified parameter.

## 4. Exact denominators on the original affine plane

The unique generic lift has

    h=V(Q)=zeta'(P)+a(P)*(Q-zeta(P)),
    V=D0+h Dq,                                           (4.1)

where D0,Dq are the polynomial Keller frame of E1. At c in Sigma the residue along the ORIGINAL prime P-c is

    residue_(P=c)(h) = rho_c*(Q|_(P=c)-zeta(c)).           (4.2)

The P-fibre is irreducible and smooth. Its restriction of Q is nonconstant, since dQ is nowhere zero there by the Keller identity. Hence (4.2) is a nonzero function on that fibre. Thus h, and therefore V, has a genuine simple pole along P=c. A cancellation between vector-field coefficients cannot remove it, because applying V to the regular function Q recovers h.

Away from Sigma, a and beta are regular at finite t, so V is regular on the corresponding original affine fibres. The finite pole set is therefore EXACTLY Sigma. No assertion is made about a boundary model over those poles. In fact (4.2) shows why simply trying to clear them on a compactification cannot work while preserving the same lift on the original plane.

This strengthens the E-SPECIAL affine pole criterion by identifying the actual residue under generic E compatibility. It also records every exceptional denominator required by the user. The theorem will exclude the whole hypothetical configuration rather than pretend these poles extend regularly.

## 5. Same-source local triviality off Sigma

We need a statement about U=A^2, not just its compactified generic curve. Here is a direct normalization argument.

### 5.1 The genuine boundary has no isolated components

The finite-normalization source record already proves that B is pure of dimension one when nonempty. For clarity, the affine-source reason can be given directly. If z were an isolated missing point, choose a neighborhood W in normal Y containing no other boundary. The original regular coordinate functions x,y on W\{z} extend across z by the codimension-two extension property of a normal surface. They define W->A^2=U. Composing with j agrees with the inclusion W->Y on the dense open W\{z}, and hence everywhere by separatedness. This would put z in U, a contradiction.

This argument uses the original affine coordinate ring. It is not a claim that an arbitrary open curve family has no isolated deletions.

### 5.2 Product lemma

Let H be a sufficiently small simply connected analytic disk in A^1_t\Sigma. Over H choose a nonvanishing analytic solution A'=a A and use the polynomial zeta. Equations (3.2)--(3.7) give distinct constants lambda_i such that the target change

    (t,z) |-> (t,A(t) z+zeta(t))

identifies D over H with H times the finite set Lambda={lambda_1,...,lambda_d}. This change is an analytic identification for the proof, not a new global polynomial target reduction or a replacement of the original source.

Over H times (C\Lambda), the ACTUAL F is finite etale of degree mu: this is the complement of its complete nonproper locus. Finite analytic coverings of this product are products with H, since H is simply connected and contractible. The covering is therefore H times a fixed finite unramified cover T^o->C\Lambda. The covering isomorphism is holomorphic, since it is an isomorphism over a complex manifold between local biholomorphisms.

Fill the finite punctures of T^o to its finite normal branched completion T->C. Locally at a puncture, a monodromy cycle of length e fills by the model z=w^e. Consequently H times T is the finite NORMAL extension of this covering over H times C. The restriction of the actual Y is the same extension: finite normal extensions are uniquely determined by their common meromorphic function algebra off the divisor, since their rings are the integral closures of the base. Thus Y over H is analytically H times T.

This last assertion can also be checked one puncture at a time. A finite cover of a disk times a punctured disk decomposes into the cyclic covers w->w^e of its transverse punctured disk. Their normal extensions are disk times disk. These are unique and glue by uniqueness from the dense unramified open. No Galois hypothesis on the full cover is needed; use its individual monodromy cycles.

The inverse image of H times Lambda is now a finite disjoint union of sections H times {p}. The closed boundary B is contained in this inverse image. Its purity from 5.1 implies that it is a union of WHOLE sections, not a section with isolated points of changing retained/missing status. This includes e=1 sections; ramification alone would not identify them. Hence U over H is a product with H as well.

This proves local topological, indeed analytic, triviality of P on the ORIGINAL source away from Sigma. It does not infer extension of D0 or V across a compactification boundary.

The poles of q have not been forgotten. The covering above is defined over the whole punctured affine q-line, so its monodromy at q=infinity is the fixed product of the finite puncture monodromies. Equivalently, filling infinity gives H times the smooth projective completion of T. Its infinity points and pole orders are constant over H. The affine source product is obtained by deleting those infinity points AND the fixed finite missing sections.

## 6. A one-value slice is C* for a noninvertible Keller source

Fix c in Sigma and put alpha=zeta(c). Section 3 shows that the complete nonproper set on the target line t=c is the singleton (c,alpha). Let

    U_c={P=c} subset ORIGINAL A^2,
    T_c={u in U_c:Q(u)=alpha}.

The fibre U_c is smooth, irreducible and nonempty. The set T_c is finite because F is quasi-finite. Restriction of F outside its nonproper locus gives a finite etale covering

    U_c\T_c -> C\{alpha}

of degree mu. In particular its compactly supported Euler characteristic is zero. Additivity gives

    chi(U_c)=#T_c >=0.                                   (6.1)

A smooth connected affine complex curve has chi=2-2g_c-s_c with s_c>=1. Therefore (6.1) allows only U_c=A^1 with #T_c=1, or U_c=C* with #T_c=0.

The A^1 case would imply mu=1. Indeed Q|U_c is a polynomial in an affine coordinate on A^1. Its differential never vanishes, because the Keller frame makes dQ a generator on U_c. A complex polynomial with nowhere-zero derivative is affine-linear. Its degree on the displayed punctured-line covering is then one, contradicting mu>1.

Consequently, for EVERY c in Sigma,

    U_c is isomorphic to C*,  T_c is empty, chi(U_c)=0.     (6.2)

This is the required special-fibre statement on the actual source. It neither replaces the source by its normalization boundary nor applies a generic genus computation at a special parameter.

## 7. The source Euler contradiction

Let s be the number of geometric punctures of the generic affine P-fibre. This is the full boundary count after splitting, or the residue-degree weighted count before splitting. Set

    h=chi(U_generic)=2-2g-s <= -3,
    r=#Sigma.

By Section 5 the family is locally trivial away from Sigma, and by Section 6 every fibre over Sigma has Euler characteristic zero. Euler additivity and multiplicativity therefore give

    1=chi(A^2)
     =chi(A^1\Sigma)*h+sum_(c in Sigma) chi(U_c)
     =(1-r)*h.                                          (7.1)

If r=0 the right side is negative. If r=1 it is zero. If r>=2 it is a positive integer at least three. None equals one. This contradiction proves Theorem SE. QED.

No regular special-value logarithmic lift was used. In particular the proof does not attempt the invalid step generic connection -> regular connection across all finite values. Instead it uses generic compatibility to compute ALL exceptional fibres well enough to contradict chi(A^2)=1.

## 8. Mandatory controls and mutations

For the localized family

    X=Spec C[q,y,y^(-1)],   t=y^2-q^n,   n odd >=5,

Delta=T^n+t, Sigma={0}, and the generic Euler characteristic is h=2-2n. Its special fibre is C*, exactly as the one-value-slice argument predicts. The total-source identity is

    chi(X)=0=(1-1)*h,

not (7.1) with left side one. This is why the mandatory localized control survives. Its pole residue in (4.2) is q/n, nonzero on the punctured special fibre. It remains a non-Keller control, not a counterexample to this theorem.

For y^2=q^n+q+t, note 01 proves failure of (3.1), so Section 3's total-collision conclusion is not applicable. No automatic-vanishing assertion has been smuggled in.

For a polynomial automorphism, for example P=x+y^2,Q=y, D is empty and the generic fibre has genus zero. The hypothesis of Theorem SE does not hold. The nonunique bad genus-zero lift in the E-SPECIAL note remains compatible with this theorem.

Dropping irreducibility of U_c would invalidate the connected-curve inference in Section 6. Replacing the nonproper locus by only the branch locus would lose omitted e=1 sections and can invalidate Sections 2 and 5. Removing affine source points can change chi(U) and permit isolated-deletion defects. These are exact load-bearing failure boundaries, not optional genericity assumptions.

## 9. Parent change, remaining gap and review contract

Subject to fresh review, this supplies a replacement consumer for `R30_E_ALL_FINITE_VALUE_EXTENSION` on the legally reduced high-genus branch: generic E compatibility already leads to a same-source contradiction. It does NOT prove the original regular-extension statement on a chosen compactification, and the canonical node must not be relabelled as such.

The surviving red parent is precisely:

    original polynomial Keller equations
      => common affine boundary velocity (note 01, SV),

or another theorem excluding the complementary non-affine-motion case. Equivalently, one must still force the polynomial identities (AC1) for the actual Delta. No such implication is assumed or proved here. A hypothetical high-genus survivor is now required to violate at least one of those identities.

Finite independent obligations for Luna are: verify the cofinite monic-direction adapter before the generic hypothesis; check (3.4)--(3.6) including identically zero coefficients and all finite roots; verify the nonzero original-prime residue (4.2); rebuild the product lemma using the full finite normalization and pure affine boundary, including unramified missing sections and infinity; check the rank-mu restricted covering and both cases of (6.1); and reconstruct (7.1) on the original source and both mandatory controls. The product lemma and its applicability, not an arithmetic replay alone, are load-bearing.

Primary inputs: Kaliman, Proc. AMS 117 (1993), 45--51, DOI 10.1090/S0002-9939-1993-1106179-7, primary pp.45,49,50; the standard finite-normalization/Zariski-main and normality facts at their exact scopes in docs/proof.md; ordinary finite-cover/Euler and curve-completion facts, with the relevant local arguments included above. Chau, arXiv:1005.3866v2, Theorem 3, was checked in its primary PDF: it requires all fibres irreducible of the same genus. That theorem remains a valid OLD terminal consumer, but is not used to turn generic genus constancy into special genus constancy here. Bibliography and graph proposals stay inside the authorized lane.
