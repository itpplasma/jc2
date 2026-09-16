# Finite algebraization of the normalized terminal eigenfunction

2026-09-16. **AUTHOR PROOF; independent review pending.**
Base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
This proves finite algebraicity, NOT the requested rational globalization.
No H9/H10/JC2 gate is promoted.

## 1. Exact input and field distinctions

Let A=C[x,y], L=Frac(A), and let P0,Q0 be the SAME generically translated polynomial Keller pair used in Sol R11 note 08, J(P0,Q0)=kappa!=0. Let m,n be coprime integers with 1<m<n. The source hypotheses include every H6/U1 inverse-source equation and every complete Jacobian row; none is replaced by its leading face.

Assume the actual terminal radial chart supplied by the routing has

    x=A0(t)+z*t^R, y=t^-H,
    R-H=(m+n)D, H,D>0,
    F=P0(chart)=h(z)t^(mD)+lower,
    G=Q0(chart)=k(z)t^(nD)+lower,
    J_zt(F,G)=-H*kappa*t^((m+n)D-1),
    D*(n*h'*k-m*h*k')=-H*kappa.                         (1)

Here h,k are nonconstant polynomials. Set tau=t^-1 and

    Lhat=C(z)((tau)).

The chart is an auxiliary finite cover of L, generally of degree H. Lhat is its completion. We do NOT identify L with C(z,t), and do NOT assume that an algebraic element of Lhat lies in either rational field.

Put

    partial_P=(Q0_y partial_x-Q0_x partial_y)/kappa,
    partial_Q=(-P0_y partial_x+P0_x partial_y)/kappa,
    V=mP0 partial_P+nQ0 partial_Q.

By the complete monomial Jacobian in (1), Cramer's rule gives

    V=-(tau/D)partial_tau+N,                            (2)

where N increases tau order by at least one on C(z)((tau)). This is the exact result of R10-07 note 015, not a replacement of the full Keller equation by its top row. Explicitly, the z component has t degree at most -1 and the t component is t/D plus terms of degree at most zero. Differentiation of a rational z coefficient does not change tau order, so (2) holds over C(z), not only on polynomial z coefficients.

Choose integers a,b with am+bn=1 and set

    r=P0^a Q0^b, zeta=Q0^m/P0^n,
    R0=h^a k^b, psi=k^m/h^n.

Then

    V(r)=r, V(zeta)=0,
    r=R0*tau^-D*(1+O(tau)), zeta=psi+O(tau).            (3)

The rational function psi is nonconstant by (1). In particular, substitution S -> zeta embeds C(S) into Lhat and sends every nonzero element of C(S) to a tau-adic unit with residue its value at psi. No coefficient-parameter fraction field is being substituted for the literal marked source module: this is a theorem about the function field of each actual geometric terminal state.

## 2. All completed constants are algebraic

**Theorem 2.1.** Residue is a field isomorphism

    res: Lhat^V -> C(z),                               (4)

carrying the subfield C(zeta) to C(psi). Consequently

    [Lhat^V:C(zeta)]=[C(z):C(psi)]<infinity.            (5)

**Proof.** A nonzero V-constant with leading term c(z)tau^q has leading derivative -(q/D)c(z)tau^q by (2). Hence q=0. The same observation applied to the difference of two constants with equal residue proves injectivity of residue.

For f(z) in C(z), start with f and successively correct its positive tau rows. On the q-th row, q>=1, the unknown correction coefficient is multiplied by -q/D. That scalar is nonzero; it determines a unique rational coefficient. Completeness produces a unique constant with residue f. The construction respects addition, multiplication, and inversion by uniqueness, so (4) is a field isomorphism. It respects the displayed base fields by (3). Since a nonconstant rational function psi defines a finite extension C(z)/C(psi), (5) follows. QED.

There is also an explicit algebraic construction, useful for verification. Let M_f(S,T) be the monic minimal polynomial of f(z) over C(psi). After S -> zeta its coefficients lie in C(z)[[tau]], and the reduction has the simple root f(z), since the characteristic is zero. Lift that root coefficientwise: if a root is known modulo tau^q, the next correction is the negative error divided by M_{f,T}(psi,f). This is nonzero in C(z). The resulting Phi_f satisfies

    M_f(zeta,Phi_f)=0, res(Phi_f)=f.

Apply V. Its action on every coefficient of M_f(zeta,T) is zero, so separability gives V(Phi_f)=0. Uniqueness identifies it with the lift in (4). Thus the entire completed constant field is a finite ALGEBRAIC constant extension, not an unexplained transcendental constant field.

This elementary simple-root lifting is the complete-local-ring version of Hensel's lemma; compare Stacks Project, Tag 04GE. The coefficientwise argument above is the proof needed here.

## 3. The normalized eigenfunction is algebraic, with an explicit equation

Let

    g=gcd(H,D), H0=H/g, D0=D/g.

Let u=R0^H0 and let M(S,T) be its monic minimal polynomial over C(psi), of degree e. By Theorem 2.1 there is a unique Phi in Lhat^V with residue u, and

    M(zeta,Phi)=0.                                     (6)

The element Phi*r^-H0 has tau order D*H0=H*D0 and leading coefficient one. Therefore it has a UNIQUE D0-th root with leading term tau^H: divide by tau^(H*D0) and extract the root with constant coefficient one recursively in characteristic zero. Denote it by Yhat. Then

    Yhat^D0=Phi*r^-H0,
    Yhat=tau^H*(1+O(tau)),
    V(Yhat)=-(H0/D0)Yhat=-(H/D)Yhat.                   (7)

Differentiating the first equality proves the last one. The same leading-row argument as in Theorem 2.1 proves uniqueness among all formal solutions with that leading term: the difference of two solutions begins at q>H, where V+H/D has nonzero scalar (H-q)/D. Thus this is EXACTLY the formal terminal eigenfunction forced by the complete pair, not a separately selected algebraic solution with different leading data.

**Theorem 3.1 (finite algebraization).** The formal terminal eigenfunction is nonzero and algebraic over the ORIGINAL source field L. A concrete equation is

    M(zeta, r^H0*Yhat^D0)=0,                           (8)

and

    [L(Yhat):L] <= D0*e <= D0*[C(z):C(psi)].            (9)

All coefficients in (8) belong to L. Clear their finitely many denominators to obtain an equation with coefficients in C[x,y]. This does not make that equation monic over C[x,y], and does not prove integrality or rationality.

Neither fixed-V polynomial termination nor convergence of an unbounded polynomial correction sequence in a finite source rectangle is used. Equation (8) is instead a finite algebraic replacement for the infinite formal recursion.

## 4. Irreducibility survives over the source field when Sol's constants are closed

Now impose precisely the additional input consumed by Sol note 08:

    L^V=C(zeta).                                       (10)

This is the generically translated closed-invariant-field assertion. Its provenance is separate from Theorems 2.1 and 3.1, which do not require it.

**Lemma 4.1.** If a monic separable polynomial over C(zeta) is irreducible over C(zeta), it remains irreducible over L.

**Proof.** Extend V uniquely to an algebraic closure of L. Every root of the polynomial is killed by V: differentiate its equation, using separability and the fact that its coefficients are constants. If the polynomial had a proper monic factor over L, each coefficient of the factor, being an elementary symmetric function of some roots, would also be killed by V. By (10), all these coefficients would lie in C(zeta), contradicting irreducibility there. QED.

Applying this to (6) gives the EXACT equality

    [L(Phi):L]=e,                                     (11)

and hence

    e divides [L(Yhat):L],
    e <= [L(Yhat):L] <= D0*e.                          (12)

The source extension in (11) is not the original extension L/C(P0,Q0): it is a NEW auxiliary constant-cover extension inside Lhat. Its degree must not be used as the degree of the original Keller map.

Sol's passport and nonpower theorem imply e>1. The companion note 03 proves the stronger uniform estimate e>=mE when deg h=mE and deg k=nE, and identifies a finite affine branch divisor for L(Phi)/L. Therefore finite algebraization cannot be promoted to rationality without a NEW consequence of the complete source constraints.

## 5. What has and has not been globalized

The completed constant field, and the normalized eigenfunction, have now been realized by explicit finite algebraic extensions of the original field. That resolves the algebraicity part of the finite-module/normalization approach.

The requested terminal bridge is still

    complete marked source system => Yhat belongs to L.

It does NOT follow from (8), from the finite degree bound, or from an auxiliary deck character. A Picard-Vessiot argument imposing unchanged constants would omit the very finite constant extension in (5). The normalization condition selects a generally nontrivial algebraic constant Phi, not merely a Kummer root of r.

The degree-gcd-three control in note 04 satisfies the full constant Jacobian, polynomial V, polynomial key and polynomial correction terms, but has one forbidden Laurent monomial in P and a degenerate Q-gradient along its polar line. It is explicitly NOT a full marked Keller counterexample. It disproves several weaker proposed producers, not the actual target.

## 6. Relation to the complete H6/U1/H10 system

The literal inverse source equations are those in R7 equations (4)--(6), and the complete residual/source map is R10-04 note 01, equations (3)--(5). U1 retains all low, zero, middle and high equations, all endpoint constants and all source marks. Its finite raw G-module is not a finite V-stable module containing all corrections to Yhat. No such implication appears in the audited source files.

No row or mark has been discarded to obtain the theorems above: their hypotheses are necessary consequences of the same complete pair. Conversely, proving a necessary algebraic relation for a hypothetical pair does not prove its incidence scheme empty. The rational-descent producer remains OPEN, including on special coefficient strata. No family-flatness or nilpotent-source statement is inferred from this fieldwise argument.

## Sources and verification

Repository inputs read at the pinned base: PLAN.md; docs/proof-graph.yaml; docs/r11-integration-20260916.md; all Sol and universal-core R11 files; R10-07/015; R7 constant-polar bridge; U1 sections 1--5; R10-04/01--02. In particular Sol 07a's cover correction and core 06a's Euler/moment no-go are retained.

Primary literature checked: Petravchuk--Iena, arXiv:math/0701588v2, Remark 5 and the Example following Theorem 3 (PDF pages 7--9); Stacks Project Tag 04GE. The Petravchuk--Iena assertion is used only through the stated provenance of (10), not as a theorem that formal constants automatically descend.

`check_terminal_algebraization.py` checks original-source and chart identities independently, exact formal rows and eliminated algebraic equations. Finite tests support these constructions; the universal proofs are the arguments above. Independent review and the full repository gate have not been performed in this worker run.
