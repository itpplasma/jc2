# Full eigenfunction field: native-prime audit and a normalization discriminator

R14-P2, 2026-09-16. Author: GPT-6 Astra Pro. **AUTHOR-PROOF / scoped negative result; independent review pending.** Unrestricted JC2 remains OPEN. This is not a proof of the missing marked-source extension theorem.

## 1. Provenance and frozen working question

All paths in this section are relative to `research/general-pq-carry-20260911/` unless explicitly rooted at the repository. Connector reads verified these current heads, not merely the requested baselines:

- main: `4e547206fa4cb54efb3dbe521851959da1bd8575`; `AGENTS.md`, `docs/target.md`, relevant `PLAN.md` entries read.
- Hamiltonian: `68d022497fe303971c7fe0a32929f6f78eede948`, `r11/gordian-knot-universal-hamiltonian-sol-1025/06-eulerian-target-descent.md`, especially sections 3–7.
- Monodromy: `872a9e43a09b610804cda259c92074403197e98d`, `r11/gordian-knot-universal-sol-1052/18-terminal-passport-is-nonabelian.md`.
- R12-04: `c798b53aad07a350eabc4211cd28ac1565f368e5`, `r12/04-globalize-terminal-eigenfunction/02-finite-algebraization-and-constant-cover.md`, `03-power-cover-ramification-and-logarithmic-obstruction.md`, and `08-deck-automorphisms-and-exact-power-field.md`. Note 03 was followed specifically to check whether the native mixed-prime result was already present. It WAS: section 4 is not claimed as new here.
- R12-05: `5145e27f1709dce3d523189c653d9203278d06d1`, changed theorem/review files `r12/05-review-sol-no-global-eigenfunction/01-clean-theorem.md` and `02-independent-review.md`. Theorem 4.1 is consumed only for the SAME irreducibly translated pair and its corresponding Euler field. No eigenfunction is transported between different translations.
- R13: `a6cede08440a6866ac2bd4dc5ed11027ed151336`, `r13/terminal-resonance-saturation/05-terminal-jc2-assembly.md` and `06-contact-different-and-lattice-control.md`, including NC3a/b/c.
- Pivot metadata: R12-01 `39e33fe4faa96de370ff17f57253df5a8c3da988`; R12-11 `20d499d0a1655e2452a81d5213d5244e279df5b6`; R12-09 `d5c1bf8dbff5f7b4ed824cc74564d5e2f52e595a`. Their pivot proofs are not imported by this note.

Main and R12-04 were re-read at the first substantive checkpoint and were unchanged. Assigned branch was absent before this worker created it from current main.

TERMINAL QUESTION: can complete native polynomial marks force the actual finite normalization in L(Yhat) to be unramified over A=C[x,y]?
FIRST GAP: there is no proved preservation of that normalization by either transverse source derivation at the mixed divisor. Mere formal compatibility is insufficient.
FALSIFIER: a normal finite cover of the actual affine plane, with polynomial base frame and the same mixed angular behavior, whose lifted frame has poles.
FORBIDDEN: confuse the auxiliary extension with the Keller extension; infer normality from a root order; identify a polynomial discriminant with the normalization different; drop same-pair translation hypotheses.

## 2. Field/base diagram

Use A=C[x,y], L=Frac(A), and the SAME translated polynomial Keller pair P,Q, J(P,Q)=kappa in C*. These local notations do not override the different A/B notation in docs/target.md. Let m,n be coprime, 1<m<n; choose am+bn=1. Set

    Ktar=C(P,Q)=C(r,zeta), r=P^a Q^b, zeta=Q^m/P^n,
    D_P=(Q_y d_x-Q_x d_y)/kappa,
    D_Q=(-P_y d_x+P_x d_y)/kappa,
    V=mP D_P+nQ D_Q.

Assume exactly the algebraization/contact hypotheses of R12-04/02. Write the contact integer as Ec to distinguish it from an extension field:

    deg h=m Ec, deg k=n Ec, n h'k-m hk'=C0 !=0,
    psi=k^m/h^n, R0=h^a k^b,
    rho=(m+n)Ec-1, Lambda=lc(k)^m/lc(h)^n,
    H0=H/gcd(H,D), D0=D/gcd(H,D).

The closed-field input is L^V=C(zeta), at the reviewed same-pair translation scope. The constant lift identifies

    Hconst=C(psi,R0^H0)  with  C(zeta,Phi),
    Phi=Yhat^D0 r^H0,
    Yhat^D0=Phi r^-H0.

Thus the relevant tower is

    C(zeta) ---finite angular---> C(zeta,Phi)
       |                              |
       v                              v
    Ktar subset L ---------> Eang=L(Phi) subset Eaux=L(Yhat).

The boundary embedding is into C(z)((tau)); it is NOT an identification of L with C(z,t). Put B=normalization of A in Eaux. The finite map Spec(B)->Spec(A) is auxiliary, whereas the original Keller map is Spec(A)->Spec(C[P,Q]). Neither its degree nor its different is the original Keller degree/different.

Let

    d=[C(z):C(psi,R0^H0)]=gcd(qmax,H0).

The existing cyclic quotient argument gives d|H0, d|rho, and d<=n<rho. Its special angular point has index rho/d and Phi has order -Ec H0/d there.

## 3. Normalization is finite, and in dimension two locally free

Finiteness can be checked without assuming Yhat integral. Eaux/L is finite separable by R12-04/02. Choose a primitive element theta and multiply it by a nonzero A-element to make it integral. The span M of 1,theta,...,theta^(e-1) is a full finite A-lattice. Every b integral over A satisfies Tr(b theta^j) in A: the trace is integral and lies in L, and A is normal. Nondegeneracy of trace puts B inside the finite trace-dual lattice M*. Since A is Noetherian, B is finite.

Yhat itself need NOT be in B; in fact the mixed calculation below gives it a pole. Tests on A[Yhat] would therefore be tests on the wrong object.

A genuinely two-dimensional fact is available: B is finite locally free over A. A normal surface is Cohen–Macaulay (normality gives S2); localized over a regular two-dimensional local base, its finite module has full depth, hence is free. Equivalently use the dimension-two argument in Stacks 0BJE, Lemma 58.21.3. This proves flatness, NOT etaleness. No Quillen–Suslin or trivial-cover assertion is needed.

Primary reference: https://stacks.math.columbia.edu/tag/0BJE (checked 2026-09-16). The trace argument proves the required finiteness directly; compare https://stacks.math.columbia.edu/tag/0334 for general Nagata finiteness.

## 4. Full-field native branch theorem

**Theorem P2.1.** Under section 2's hypotheses, the branch locus of B/A is exactly the reduced divisor

    Delta=Q^m-Lambda P^n=0.

For every irreducible native component f of Delta, at least one prime of B above f has the exact ramification index

    e_full = (rho/d) * D0/gcd(D0,Ec) > 1.             (1)

Every prime over the other angular sheets at this mixed fibre is unramified. B/A is unramified at every height-one prime not dividing Delta, including primes dividing P or Q. Consequently B[1/Delta]/A[1/Delta] is finite etale.

The mixed angular factor rho/d is the PRE-EXISTING R12-04/03 theorem. The additions here are the full Yhat-field Kummer factor, the native P/Q cancellation audit, and the conclusion identifying the entire branch support.

**Proof.** The Keller identity makes P and Q squarefree and coprime. Moreover

    D_P Delta=-n Lambda P^(n-1), D_Q Delta=m Q^(m-1).

No component of Delta divides PQ. At its generic point both displayed derivatives are units. Hence Delta is reduced there and s=zeta-Lambda=Delta/P^n has order one.

By the R12-04 irreducibility argument, angular base change to L is the field Eang, not an arbitrarily selected component. The completed angular branch above s=0 has parameter w with s=w^(rho/d), after absorbing a unit. Its base change to the completed native DVR retains this index (Eisenstein); its residue extension on this factor is trivial. At this place r is a unit and

    ord_w(Phi r^-H0)=-Ec H0/d.

For a characteristic-zero DVR, adjoining a D0-th root of a nonzero element of valuation j has ramification D0/gcd(D0,j). This follows after strict henselization by extracting a root of the unit and applying the value-group calculation to T^D0=w^j. All factors have that same ramification, so choosing the actual global root field does not change it. Since d|H0 and gcd(H0,D0)=1,

    gcd(D0,Ec H0/d)=gcd(D0,Ec).

Multiplicativity in Eaux/Eang/L gives (1). At every finite unramified angular point over Lambda, Phi and r are units, so the Kummer equation adds no ramification there.

For the remaining native primes it is convenient to dominate Eaux by the field obtained by adjoining the full angular constant zhat and Yhat. Any unramified extension remains unramified in a subextension. Off PQ Delta, the angular cover is etale and R0, r are units, so the Kummer extension is also etale.

At a native prime P=0 (or a component thereof), Q is a unit and P has order one. The angular branches over zeta=infinity are the simple roots of h and have index n. But zeta^-1=P^n/Q^m has native order n. In the tame completed base change the ramification is therefore n/gcd(n,n)=1. Explicitly, after an unramified residue extension, h(zhat)/P is a unit and k(zhat) is a unit. Thus

    ord(R0(zhat))=a=ord(r),
    ord(R0(zhat)^H0 r^-H0)=0.

The Kummer extension is unramified as well. Negative a causes no problem: the two orders cancel before a root is adjoined. At Q=0 the identical argument uses angular index m, ord(k(zhat))=1, and ord(R0)=b=ord(r). This checks all height-one native primes.

Finally B is finite and normal, the base is regular, and all codimension-one points outside Delta are unramified. Purity, Stacks 0BJE/58.21.4, gives etaleness throughout that open. Conversely each component of Delta has a ramified prime by (1); closedness of the branch image for a finite map includes the whole divisor. QED.

This does NOT prove the remaining source constraints consistent, or inconsistent. A future marked-source theorem implying unramifiedness would contradict P2.1 and eliminate the terminal state. The current frame identities do not supply that theorem.

## 5. Chart and derivation-preservation audit

For an algebraic minimal polynomial M of an element theta in a finite separable extension,

    D_i(theta)=-D_i(M)(theta)/M_T(theta).

Existence of this expression is not regularity. If a lifted derivation preserves a normalization DVR S and a base parameter s has s=u w^e, then

    D(s)=D(u)w^e+e u w^(e-1)D(w).

For e>1, preservation would imply D(s) in (w). At the mixed prime, both D_P(s)=-n zeta/P and D_Q(s)=m zeta/Q are units. Neither derivation can preserve S. This proof uses an integral uniformizer, not the generally nonintegral Yhat.

The opens D(x),D(y) cover the punctured plane, not two formal completions. Every native height-one prime is contained in at least one of them. Any one of these opens containing the generic point of f|Delta has a ramified normalization prime and fails preservation under BOTH D_P,D_Q. We do not claim every f meets both charts. In particular the codimension-two origin is not the first gap; purity cannot remove an already present codimension-one branch.

Finite etale algebras on a Zariski cover of the full source with generic field Eaux cannot evade this: a finite etale algebra is normal and equals the normalization in its generic field. Actual overlap isomorphisms would glue the SAME B and contradict (1). Formal branches along axes are not such algebras. Finite etale models do exist on the smaller open D(Delta); this deletes precisely the problematic native divisor.

The diagonal field is different: V(Delta)=mn Delta, so its eigen-equation is tangent to this obstruction. Commuting with a transverse field does not prove the latter preserves B.

## 6. Explicit normal-order discriminator on an actual plane base

Take the base to be the honest original affine plane A=C[x,y] with identity Keller pair P=x,Q=y. Introduce the auxiliary cover B=C[u,v] by

    x=u^2+2v^2, y=u^3+3uv^2.

It is finite free of rank six: the equations

    u^3-3xu+2y=0, v^2=(x-u^2)/2

give basis 1,u,u^2,v,uv,u^2v; eliminating x,y identifies the algebra with C[u,v], hence it is normal. The fraction field is L(v), since u=y/(x+v^2). Its monic minimal polynomial is

    v^6+(3/2)x v^4+(y^2-x^3)/2=0.

The matrix computation and an independent successive-monic-division oracle give

    disc(B/A)=373248 (x^3-y^2)^3,
    disc(1,v,...,v^5)=1458 y^4 (x^3-y^2)^3,
    det(power basis -> normal basis)=-y^2/16.

The discriminant/index identity checks all constants. The extra y^4 is an order defect, NOT a branch divisor of the normalization. In contrast

    y^2-x^3=-v^4(3u^2+8v^2),
    J_(u,v)(x,y)=-12v^3,

so the mixed divisor has ramification four. Its two other generic sheets are unramified.

The uniquely extended base derivations are

    d_x u=-u/(2v^2), d_x v=(u^2+v^2)/(4v^3),
    d_y u=1/(3v^2), d_y v=-u/(6v^3).

They commute, but neither preserves B at v=0. Nevertheless

    2x d_x+3y d_y=u d_u+v d_v,
    (2x d_x+3y d_y)(1/v)=-1/v.

With z=u/v, the angular data are h=z^2+2, k=z^3+3z; 3h'k-2hk'=-12. Thus even a smooth finite normal auxiliary plane, a polynomial commuting frame on the actual plane base, an exact negative Euler eigenfunction and the mixed angular passport do not imply preservation. The base identity map is NOT a terminal bad record: the eigenfunction is auxiliary, not the prescribed native terminal source coordinate. This is a scoped falsifier, not a JC2 counterexample. It reuses the R13 conic-type control algebra with a different, explicitly stated base/extension role.

The mandatory sqrt(1+xy) control also remains: the infinite binomial series defines compatible elements of C[y][[x]] and C[x][[y]], but the irreducible divisor 1+xy has odd valuation, so the root is not rational. Its differentiated equation is 2theta d_x theta=y, 2theta d_y theta=x. Finite jets in the checker are regression tests, not the proof of the full formal statement.

## 7. Dimension audit and decision

The genuinely surface-specific input proved here is local freeness of the finite normal cover. The negative conclusion survives it. None of the frame/commutator facts is a specifically two-dimensional source restriction strong enough to force JC2.

For calibration, the checker independently verifies the explicit three-dimensional polynomial map displayed in Tao's July 21, 2026 account, equation (1): determinant -2, three rational points with identical image, polynomial dual derivation frame, and zero brackets. Source: https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/ . Independent formal-verification record consulted: https://isa-afp.org/entries/Jacobian_Counterexample.html . No Isabelle build is claimed here. These current primary sources and an exact local replay prevent promoting a dimension-free frame-to-automorphy inference.

DECISION: retain P2.1 as an AUTHOR-PROOF refinement/control, not as a new positive globalization theorem. Pivot to the ACTUAL generic P-fibre N over C(P)[Q], keeping added finite-Q points separate from the angular auxiliary cover. No source coefficient equation eliminating Delta has been found in this checkpoint.
