# A torsion-free restart of the actual connection attack

22 September 2026. AUTHOR-PROOF; fresh independent review required.
Author: ChatGPT connection continuation. Frozen mathematical base:
`ac175fcebcbc6fe3acb0aca6195b57890360f42a`.
Pre-publication main: `43ad565912d487f8cf6e30b8e4c287e588248ca4`;
its intervening A1-only addition changes none of the dependencies below.

This is an actual-source adapter and a reduced sufficient producer, not a
proof of unrestricted JC2. It removes the affine-fibre torsion obligation
from an EXISTENTIALLY SELECTED direction. It does not prove that the old
fixed-direction orbit has no torsion or identify old and new adjoints.

## 1. The universal mission allows a different first coordinate

Let F=(P,Q) be the original plane polynomial Keller map on S=C[x,y].
After scaling Q by the nonzero constant Jac(P,Q), apply Kaliman's
irreducible-fibre target change. There is a polynomial target automorphism
A for which (u,v)=A composed with F has Jac(u,v)=1 and every affine fibre
u=c is irreducible. If the automorphism supplied by the theorem has
Jacobian j other than one, rescale its second output by the corresponding
nonzero constant; the first-coordinate fibres are unchanged.

The exact imported constructive statement, scalar normalization and
same-ring/source transfer are already read and reviewed in
`research/a1-20260922/w16-kaliman/adapter.md`, Sections 'Proof of
preservation' and 'Sources and review boundary', together with
`research/a1-20260922/retained-pole-first-integrals/review-luna-20260922/review.md`.
That adapter's elementary target-change argument precedes and does not use
its additional W16 partial-normalizer assumptions. Here no W16 chart,
old degree pair, common face, low genus or RNS normalization is retained.

Because A and its inverse are polynomial,

    C[u,v]=C[P,Q] inside the SAME S.                     (1)

Thus the field degree mu and the literal finite normalizer are unchanged.
All theorem inputs stated for every actual plane Keller pair can be applied
AFRESH to (u,v), regardless of its changed degrees and fibre geometry.

This also transports the immutable endpoint. If G' is a polynomial inverse
of F'=A composed with F with both identities, set G=G' composed with A.
Then G composed with F=G' composed with F'=id, while
F composed with G=A^{-1} composed with F' composed with G' composed with A=id.
Their two components are the four required original-coordinate identities.

Crucial limitation: B=C[u], the complete generic curve, the mate-pole
marking, U_D, delta, epsilon and H are all REBUILT. No isomorphism of the
old and new differential modules is asserted. Kaliman can increase both
the degree and genus, so old low-complexity or fixed-degree claims cannot
be carried across this change.

## 2. Torsion disappears on this rebuilt literal source

Put B=C[u], K=C(u), delta=Jac(u,-), epsilon=Jac(-v,-), and

    H=S/delta(S),      nabla[a]=[epsilon(a)].            (2)

Every fibre u=c is smooth because Jac(u,v)=1, and irreducible by Section 1.
For completeness, the torsion-removal argument can be given directly.
Suppose (u-c)[a]=0 in H, so delta(b)=(u-c)a for some polynomial b.
Modulo u-c the derivation delta is a nowhere-zero tangent derivation of
the smooth irreducible affine curve. Its function-field constants are C:
a nonconstant element annihilated by a nonzero derivation would make the
one-variable function field a finite separable extension of a field on
which that derivation vanishes, an impossibility in characteristic zero.
Thus b is constant on the fibre, say b0, and

    b=b0+(u-c)b1,      delta(b)=(u-c)delta(b1).

Cancellation in S gives a=delta(b1), hence [a]=0. Every u-c is therefore
injective on H. Factoring a nonzero polynomial in C[u] into linear factors
shows that H has NO B-torsion and that

    H -> H_K=H tensor_B K is injective.                 (3)

This is the same torsion criterion as the reviewed affine-fibre dictionary,
now with its required connected-affine-fibre predicate actually supplied.
It uses neither finite generation of H nor a claim that a connection alone
kills torsion. Connectedness of a complete normalizer fibre is not used.

In particular the Broughton torsion tower cannot be a countercontrol to
this restarted source: its special fibre has two components. Its role as a
countercontrol to generic-to-literal inference in an arbitrary fixed
coordinate is unchanged.

## 3. Rebuild the nonzero marked input after the change

For the NEW actual pair let C_K be its complete generic u-curve and D its
complete reduced v-pole marking. Reuse at their exact universal scopes:

* `adjoint-constancy-max/proof.md` and its `review-astra/review.md`;
* `constant-adjoint-residues-low/proof.md` and its review;
* `adjoint-connection-orbit-low/proof.md` and its review;
* `finite-connection-consumer-low/proof.md` and its review.

These paths are relative to `research/autonomous-20260922/`.
They give the fixed polynomial space U_D, its literal lattice B U_D,
source-unit-ideal generation, constant marked residues and injectivity of
U_D into H_K. In the hypothetical noninvertible case U_D is nonzero:
its reviewed rank is g+k-1, and the all-direction lower bound already
excludes rank zero. Equivalently, the available source-unit-ideal property
itself rules out the zero space. No OLD marking is used to infer this.

Define just the POSITIVE differential orbit

    N_plus = sum_{n>=1} B nabla^n[U_D] inside H.         (4)

It is stable under nabla by the Leibniz rule. The reviewed constant-residue
argument places its generic span in complete-curve de Rham cohomology:

    rank_K (K N_plus) <= 2g.                           (5)

The full generic orbit has bound 2g+k-1, but (5) is the smaller target.
The positive orbit is nonzero under these actual hypotheses: if it were
zero, nabla would kill [U_D] in H. The polynomial Poincare kernel lemma
says ker(nabla:H->H)=0, contradicting the nonzero generic logarithmic
classes. The same observation and (3) rule out a zero generic positive
orbit. Consequently g=0 cannot survive this RESELECTED source.

This last conclusion is a conditional assembly of reviewed consumers,
not a new historical rational-fibre theorem and not an assertion that the
old arbitrary genus-zero direction had connected fibres.

## 4. Exactly one remaining obstruction: finite-base denominator bounds

Let V=K N_plus, of finite dimension r<=2g. Fix ANY K-basis e1,...,er of V,
and express the finite initial list nabla[U_D] in that basis. The restricted
connection has a rational matrix C(u). Let q0 be the product of denominators
appearing in C and in this finite initial list. Every positive iterate has
coordinates in B[1/q0]: differentiating and multiplying by C introduces no
new irreducible denominator factors. Thus there is a FIXED FINITE set
Sigma of possible finite-base poles. This observation bounds the SUPPORT
of the denominators, not their orders.

The following conditions are equivalent for the restarted positive orbit:

(i) N_plus is finitely generated over B;
(ii) there is one nonzero q in B such that N_plus is contained in
     q^{-1}(B e1+...+B er), under (3);
(iii) for every c in Sigma there is an integer M_c such that the
      (u-c)-valuation of EVERY coordinate of EVERY nabla^n[a],
      n>=1 and a in a fixed C-basis of U_D, is at least -M_c.

Proof. Finite generators give a common denominator, so (i) implies (ii),
which implies (iii). For (iii), multiply by the finite product
q=product_{c in Sigma}(u-c)^{max(M_c,0)}. All coordinates then have no
finite pole and hence are polynomials. This proves (ii). Finally a
B-submodule of the finite free module q^{-1}B^r is finite because B is
Noetherian; (3) makes this a statement about the LITERAL N_plus, not merely
its generic image. There is no additional localization kernel to control.
No degree bound at u=infinity is required for this equivalence: polynomial
coefficients may have arbitrary degree.

This equivalence alone does NOT prove (iii). Regular singularity is not a
uniform bound for repeated ordinary derivatives. For example
nabla e=lambda e/(u-c), with lambda=-1/2, yields
nabla^n e=lambda(lambda-1)...(lambda-n+1)(u-c)^{-n}e.
It has finite generic rank, torsion-free literal localization, zero residue
interpretations in suitable curve examples, and unbounded pole orders.
The actual polynomial-mate and full marked-space hypotheses must still
supply new information at precisely this point.

## 5. Terminal conditional assembly and review target

If the bounds in Section 4(iii) are proved for every rebuilt Kaliman pair,
then N_plus is a nonzero finite connection-stable B-submodule of H.
The independently reviewed finite-connection consumer says it is zero.
This contradicts Section 3 and excludes every hypothetical noninvertible
original pair, with the four endpoint identities transported by Section 1.

The proof task is therefore reduced from

    arbitrary fixed-direction denominators PLUS torsion

to

    finite-base pole-order bounds for the positive compact-period orbit
    of a rebuilt all-irreducible-fibre actual Keller pair.             (OPEN)

This is a lawful sufficient universal route, not a proof of the previous
all-directions finiteness statement. It neither claims uniform bounds nor
promotes the terminal graph node. Author independence cannot be manufactured
by rechecking this note: a fresh reviewer must validate the source reselection,
reapplication of each geometric input and the positive-orbit assembly.

## 6. Provenance, literature and non-claims

The Kaliman input is reused from the existing independently repaired
same-source adapter above. Primary citation: S. Kaliman, 'On the Jacobian
conjecture', Proc. AMS 117 (1993), 45-51,
DOI 10.1090/S0002-9939-1993-1106179-7. The repository's recorded primary
read is the constructive theorem on p.45 and final coordinate choice on
p.50. A fresh publisher-PDF request in this session returned 403; this note
does not misreport a new primary proof audit.

Friedland, 'Some finitely generated modules and cohomologies and the
Jacobian conjecture', Ann. Polon. Math. 76 (2001), 101-112,
DOI 10.4064/ap76-1-10, pp.103-106, was read from the publisher PDF in this
session. It is established ancestry for irreducible-fibre reduction and
whole-cokernel finiteness, not a proof of the positive-orbit bound.

No new bounded CAS search is needed for the algebraic cancellation proof.
No full build, independent review, Lean proof, unchanged old-degree
transport, finite-module producer or JC2 closure is claimed. Shared PLAN,
proof graph, route ledger and other workers' files are intentionally not
rewritten by this author contribution.
