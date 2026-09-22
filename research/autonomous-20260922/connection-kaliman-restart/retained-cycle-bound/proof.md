# Retained-cycle period detection bounds the actual connection orbit

22 September 2026. AUTHOR-PROOF; fresh independent review required.
Author: ChatGPT connection continuation. Frozen source revision:
`c4ddf3fadd5efce67cf9d5104198c138783e484b`.

This is a source-to-denominator theorem, not a proof of universal detection.
It proves uniform local pole bounds on every part of the positive orbit
that is detected by cycles which persist INSIDE the original affine
special fibre. The only possible local growth is in the annihilator of
those cycles. No claim that this annihilator vanishes is made.

## 1. Exact original source and input already available

Use the reselected pair of `../proof.md` and its independent review:

    S=C[x,y], Jac(u,v)=1, B=C[u], K=C(u),
    delta=Jac(u,-), epsilon=Jac(-v,-), H=S/delta(S),
    nabla[a]=[epsilon(a)].

Every original affine u-fibre is smooth and irreducible. In particular H
is B-torsion-free; no change to a punctured source is allowed. Let U_D be
the actual rebuilt fixed marked adjoint space, and put

    N_+ = sum_(a in U_D, n>=1) B nabla^n[a],
    V = K N_+ subset H_K,       r=dim_K V <=2g.

Under hypothetical noninvertibility N_+ is nonzero. The residue-zero
positive-orbit assertion, this nonvanishing, and torsion-free localization
are reused from the exact committed restart and its review. This note
does not reprove the marked-adjoint construction.

Fix a finite base value c, set z=u-c, and let X_c={u=c} in the ORIGINAL
plane. O_c denotes C[u]_(u-c). Finite sums of smooth loops in X_c represent
its singular H_1. They have compact support even though X_c is noncompact.

## 2. Persistent affine cycles and their polynomial periods

Let gamma_1,...,gamma_b be a finite homology basis of X_c. The polynomial
holomorphic vector field epsilon has a holomorphic flow for sufficiently
small complex time, uniformly on a neighborhood of this finite union of
compact loops. This is only local flow existence on a compact subset,
not completeness of epsilon or properness of u.

Since epsilon(u)=1, flow for time z carries gamma_j into X_(c+z). Write
this transported cycle as gamma_j(z). The cycles depend continuously on
the whole small disc and thus give single-valued flat homology sections
on its punctured part after removing any other atypical values.
Relations among the cycles also persist: apply the same compact-support
flow to a finite bounding singular chain. Different choices of local
transport give the same nearby homology class by a small isotopy. No
assertion that these cycles span the entire nearby homology is used.

For f in S define

    P_j(f;z) = integral_(gamma_j(z)) f dv.                 (1)

These are holomorphic on the WHOLE disc, including z=0. To justify this,
pull the form back by the flow to the fixed compact loop. The resulting
coefficients are holomorphic in z on a common neighborhood; integrating
on finitely many compact paths preserves holomorphic dependence.
Moreover L_epsilon(dv)=d(epsilon(v))=0, so differentiation under the
integral gives

    d P_j(f;z)/dz = P_j(epsilon(f);z).                    (2)

On a fibre, d_rel h=delta(h)dv. Therefore delta-exact representatives have
zero period. Equations (1)-(2) descend to H and are valid for every iterate,
not just finitely many jets. Localizing by polynomials not vanishing at c
preserves holomorphy, so every h in H_c=H tensor_B O_c has holomorphic
periods as well.

The existence disc is determined by epsilon and the chosen loops, not by
the iteration number. Holomorphy of every iterate is all that is needed;
there is no assertion of a uniform numerical bound on the sizes of periods.

## 3. Actual-source denominator theorem

Choose a K-basis e_1,...,e_r of V represented by polynomials in S. Such a
basis exists: a finite selection of positive orbit vectors spans V, and
these vectors have representatives epsilon^n(a) in S. For nearby generic
fibres consider the b-by-r period matrix

    P(z)_(ji) = integral_(gamma_j(z)) e_i dv.             (3)

Each entry is holomorphic at zero. By 'rank at c' below we mean rank over
the FIELD OF MEROMORPHIC GERMS C({z}), not merely evaluation of P at z=0.

**Theorem (full retained detection).** If P(z) has column rank r over
C({z}), then there is an integer m_c>=0 such that the coordinates in this
fixed rational basis of EVERY h in H_c intersect V have z-valuation
at least -m_c. In particular all vectors of N_+ have this same bound.

Proof. Select r rows with a nonzero determinant and call the resulting
square holomorphic matrix Q(z). Let m_c=ord_0 det Q. Write h=sum q_i(u)e_i,
where q_i are rational. Its period vector p_h on the selected cycles is
holomorphic, by Section 2. Equality of classes on the generic fibre gives

    Q(z) q(z)=p_h(z),   q=adj(Q)p_h/det Q.               (4)

The adjugate and p_h are holomorphic. Consequently each rational q_i has
pole order at most m_c, independently of h and of its derivative order.
A rational function's analytic valuation is its algebraic (u-c)-valuation.
This proves the asserted actual-source bound. Q(0) need not be invertible;
a finite-order zero of its determinant only changes the bound m_c.

Equivalently H_c intersect V is contained in z^(-m_c) O_c^r. It is an
O_c-submodule of a finite free module, hence finite. It is stable under
nabla because H_c and V are stable. Thus the theorem also CONSTRUCTS an
ordinary connection lattice by taking this intersection; an a priori
meromorphic gauge is unnecessary on the detected sector.

The last statement concerns the rational intersection in H_K. The period
matrix itself need not have algebraic entries or an algebraic inverse.
Only the resulting valuation estimates for the already rational coordinates
are used to get the algebraic lattice.

**Global conditional application.** Use the finite set Sigma of possible
poles of the orbit's rational connection matrix and initial coordinates.
If full retained detection holds at every c in Sigma, Section 3 supplies
the bounds of the reviewed Kaliman restart. Therefore N_+ is finite over
B and contradicts the reviewed finite-connection consumer. This would
exclude the hypothetical source. The new hypothesis is retained-cycle
DETECTION, not a claim that all special fibres have generic topology.

## 4. Partial detection and the exact remaining local subspace

Let V_an=V tensor_K C({z}). Integration defines the horizontal linear map

    rho_c: V_an -> C({z})^b,   h |-> (P_j(h;z))_j,
    E_c=ker rho_c.                                      (5)

Horizontality means rho_c(nabla h)=(rho_c(h))'. Hence E_c is a differential
subspace. It may be defined only over meromorphic germs; no descent to K
is inferred. If rank P=s, then dim E_c=r-s.

The quotient V_an/E_c has a meromorphic basis chosen from s of the e_i.
Choose s rows giving a nonzero s-by-s minor for those basis columns. For
any h in H_c intersect V, the quotient coordinates solve the corresponding
system with holomorphic right-hand side. The same adjugate argument bounds
all their poles uniformly. Therefore every possible failure of the full
bound is confined to E_c, not to the detected quotient.

In particular, unbounded actual positive-orbit coordinates at c imply
E_c!=0. All vectors in this local subconnection have ZERO periods on every
cycle obtainable from the original affine special fibre by compact local
transport. This is sharper than a statement that some denominator grows:
it identifies precisely the part invisible to retained source topology.
It does not show that this part is zero for a Keller source.

Full detection also forces local monodromy to be the identity on V: the
single-valued transported cycles separate V, and so its monodromy fixes
every pairing and every vector. The converse is NOT claimed. In a general
nonproper family the persistent cycles need not exhaust invariant cycles.
Neither trivial monodromy nor constant residues is silently substituted
for (3)'s rank condition.

## 5. Sharp test against the concurrent compact-orbit control

The reviewed control on R=C[x,y,y^-1] uses

    u=y^2-x^3, v=x, epsilon=(1/(2y)) partial_y,
    delta=partial_x+(3x^2/(2y)) partial_y, a=1/y,
    e=[a], nabla(e)=-e/(6u).

Its generic e is a nonzero elliptic compact class. On the special fibre
u=0, put x=t^2, y=t^3. Then

    a dv = 2 t^(-2) dt = d(-2/t).                       (6)

The period on the generator of H_1(C*) is zero. In fact its holomorphic
period p(z) on the transported generator must satisfy

    z p'(z) = -(1/6)p(z).

A holomorphic solution is identically zero: every Taylor coefficient obeys
(n+1/6)p_n=0. Thus rho_0 is the zero map on this rank-one compact orbit,
E_0=V_an, exactly as required by the nonfinite recurrence. The control does
NOT satisfy the detection hypothesis. No false inference from 'connected
special fibre', 'regular primitive', or 'zero module completion' is made.

This calculation uses the existing control on its own carrier and does not
transfer it into the plane. The new theorem itself applies there at its
local-source scope and correctly predicts that an undetected sector remains.

## 6. Exact evidence, imports, and open step

`check_period_bound.py` directly tests the elliptic source recurrence,
the parametrized special-fibre exactness, the Taylor-coefficient test,
actual polynomial-Keller flow/coframe identities, and the adjugate valuation
bound on positive and deliberately mutated matrix controls. The proof of
uniformity is Sections 2-4, not a finite symbolic experiment. All checks
are author checks; they are not an independent review.

Reused review-pinned inputs at the stated base:
- `../review-astra/review.md`: lawful reselection and faithful H->H_K;
- `../../adjoint-connection-orbit-low/review-astra/review.md`: actual
  quotient, generic de Rham comparison and positive compact-orbit scope;
- `../../finite-connection-consumer-low/review-astra/review.md`: terminal
  finite-submodule consumer, including its Deligne import;
- `../../connection-lattice-producer-max/local-compact-orbit-low/review-astra/review.md`:
  the concurrent punctured-plane control.

Local holomorphic flow existence on a compact set and differentiation of
path integrals are proved at the elementary scope used above. They do not
import a global flow, an affine properness theorem, or an invariant-cycle
surjectivity theorem. Algebraic de Rham comparison on the smooth affine
generic curve is reused from the reviewed consumer rather than recreated.

FIRST REMAINING SOURCE STEP: exclude every nonzero invisible subconnection
E_c for the actual positive orbit, or show that its ACTUAL initial sections
nevertheless have bounded iterates there. The complete mate marking and
unit-ideal adjoints have not yet supplied this implication. Their unit
identity does not act on H as an S-module.

No source exclusion beyond the detection-conditional theorem, unchanged
old-genus transport, independent review, authoritative promotion, or JC2
closure is claimed. The matrix-rank hypothesis is explicit and not a
renaming of connectedness or finite generic rank.
