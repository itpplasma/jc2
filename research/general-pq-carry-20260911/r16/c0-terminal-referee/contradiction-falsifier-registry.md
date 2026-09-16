# R16-C0 contradiction and falsifier registry

2026-09-16. One label per record. A failed inference is rejected at its stated scope, never inflated into a counterexample to the polynomial-plane theorem. Source abbreviations and SHA pins are in review-02.md.

## F01 — Sum of brackets is not a pair
Label: NEGATIVE-CONTROL.
In B_n, 1={q,r(2w-1)}-6/(n-1){w,rq}. For n=2, xi=q wedge(zr)-3z wedge(qr) has beta(xi)=1 but xi^2!=0. The exact short separator certificate does not make xi decomposable. Sources: X2 section 5, PN note 01 and exact script. Reject promotion of the linear bracket equation or the absence of a constant separator to existence of a single pair.

## F02 — Rational coprime top weights
Label: NEGATIVE-CONTROL.
In the faithful rational q,w chart of B2, F=q^2 w^2+q^-1, G=-(2/3)q^3 w^3-w satisfy {F,G}=1, with actual top weights (2,3). The negative coefficient 1 of F is not divisible by T=w(w-1), so F is not in B2. Reject leading-row or Laurent solutions as polynomial pair certificates. This does not falsify JD for actual B2 pairs. Source: U3 note 01 citing PN note 03; independently differentiated here.

## F03 — Divisible top weights with a ramified finite end
Label: NEGATIVE-CONTROL.
For n>=2,b,m>=1, F=q^b w and G=F^m+q^(-(b+n-1))/(b+n-1) have bracket one. On F=p,q=1/t,w=p t^b, G=p^m+t^(b+n-1)/(b+n-1), so e=b+n-1>=2 despite top weights b,mb. The negative constant coefficient prevents B_n membership. Source: BC note 02; exact derivative and substitution checked. Reject a local/top-weight equivalence, not the globally regular JD conjecture.

## F04 — Projection ramification is not forbidden
Label: NEGATIVE-CONTROL.
P=x+y^d,Q=y is a polynomial automorphism with J=1 and a ramified generic x-projection for d>1. Its generic P-fibre coordinate Q is unramified. Reject any argument identifying ramification of x with ramification of the Keller coordinate Q. Source: U2/P1 dashboard controls; all four inverse identities checked on this and composed-shear families.

## F05 — Boundary parametrization versus normalization
Label: NEGATIVE-CONTROL.
The map t -> (t^2,t^3) has vanishing plane differential at zero but is birational to its image, with C(t^2,t^3)=C(t) and identity map to its normalization. It does not exhibit ramification of Q on any specified original generic P-fibre. Source: U3 note 02. The singular-parametrization multiplicity cannot be substituted for the normalized finite-end index.

## F06 — Inverse different can have zero differential principal part
Label: NEGATIVE-CONTROL.
At q-a=t^e, O^vee=(e t^(e-1))^-1 O, and O^vee dq=O dt. Trace-dual coefficients may have poles but their products with dq are regular and locally exact. Source: D1 working packet; independently derived in R15 of the review and exactly checked. Reject strict inverse-different enlargement -> nonzero P1 differential principal part. No original-plane counterexample follows.

## F07 — Original-field rational Keller control
Label: NEGATIVE-CONTROL.
P=x+x^(e+1)y, q0=1/(e x^e), e>=2, satisfies J(P,q0)=1. With t=1/x, y=P t^(e+1)-t^e and q0=t^e/e, the finite end is ramified in the ORIGINAL field, not merely an auxiliary cover. But q0 is not polynomial on A2. Sources: D1 and G1 working packets. Reject locality, original-field membership or a rational primitive as substitutes for polynomiality of BOTH native coordinates. Exact J and substitutions checked.

## F08 — Infinite differential saturation is not a finite lattice
Label: NEGATIVE-CONTROL.
For p=t^e, the repeated d/dp derivatives of t have valuations 1-e,1-2e,..., with all falling-factorial coefficients nonzero. A stable derivative saturation may therefore be unbounded even at one finite ramified place. Source: P1 note 02 and D1 working packet. Reject finite number of punctures or derivation stability of a localization as finite generation of a full integral lattice.

## F09 — Missing transversality in the n=1 extension
Label: NEGATIVE-CONTROL.
For the actual polynomial pair P=x,Q=y and uv=zL(z), the missing restrictions of P are constant; y=z/u has poles on those components. Thus P1/U2 componentwise extension cannot drop the nonconstant-restriction premise. Source: U2 note 01. Likewise the n=1 global bracket-annihilating functional cannot be transferred to n>=2, because F01 gives 1 as a sum of brackets there.

## F10 — Constant-L stratum
Label: NEGATIVE-CONTROL.
P=y(2y-1)^r+3x,Q=y is an automorphism with J=3. It falsifies dropping deg L>=1 in U2's repeated-block theorem, not the theorem with its guard. Inverse x=(U-V(2V-1)^r)/3,y=V. Source: U2 note 06.

## F11 — Top cancellation does not automatically shrink width
Label: NEGATIVE-CONTROL.
In B2 set F=q+r,G=q^3+qr. The support width of G increases from 4 to 6 after G-F^3. These are actual ring elements but are NOT asserted to be a bracket-one pair. Source: U3 note 03. Reject unconditional width monotonicity; the conditional fixed positive top-sum invariant survives and is the correct consumer at its scope.

## F12 — Selected-image guard in P2's minimality control
Label: AUTHOR-PROOF.
P2 STATUS describes the identity-map forced-minimal family with a_E=m_E=e,E^2=-k and c_E=ek for unbounded k. Its selected component maps to (0,infinity), not to a finite curve, and the chosen d is not the identity map's nonproper divisor. Full forced-cluster proof was not replayed in this controller. Retain the recorded scope; do not relabel it as a counterexample to a genuinely finite-image theorem. Source: P2 STATUS and note 05.

## F13 — P3's finite-image chart is not a polynomial-plane example
Label: AUTHOR-PROOF.
At P3 head 5c13233a5a41872b2c26c9018941f43ed109e6d8, P=u+w^3-3w, Q=uw+3w^4/4-3w^2/2 have J_(u,w)=u. The proposed original chart x=u,y=u^-1+uw makes the rational determinant one, but w=(xy-1)/x^2 gives native pole orders 6 and 8 along x=0. The packet explicitly does not claim a completed boundary audit. Its formulas were read but not included in the 2,761-check run. It is not a published polynomial pair and cannot close C6 or refute C4.

## F14 — Aggregate cancellation loses components
Label: NEGATIVE-CONTROL.
On a punctured rational curve, residues +1 and -1 at two different punctures sum to zero while neither is zero. P1's maps are individually residue-field-valued and retain same-target-value punctures. Reject any replacement by the aggregate residue. This elementary local control is not a Keller counterexample. Source: P1 note 02's exact individual-place construction.

## F15 — One extremal type is not coverage
Label: INVALID.
Inference rejected: an exact obstruction at actual top weights (2,3) excludes all minimal B2 pairs or all plane Keller pairs. No polynomial operation dividing actual weights by their gcd or reducing every nondisividing pair to (2,3) is supplied. U3's fixed decoder also has field-degree factor 2, so universal fixed-decoder coverage would itself need an even-degree theorem for every hypothetical counterexample. This is an absent implication, not a claim that an odd-degree counterexample exists. Source: U3 notes 03-04.

## F16 — Nodal data are not a cusp contradiction
Label: INVALID.
Inference rejected: PN note 04's nodal cubics are components isomorphic to A1 or exhaust the nonproper set. The normalization has two distinct points over each node, and exhaustion is expressly unproved. Its consistent marked polynomial data do not solve the finite Laurent bracket system. Source: PN note 04. Do not use the affine-line nonproper-component theorem on these nodal curves.

## F17 — Complete derivative frame does not supply a global stable normalization
Label: INVALID.
Inference rejected: P1's native identity f=D_P(P_x H)+D_Q(Q_x H), or polynomial boundary values in its residue field, proves every finite-Q place of the ORIGINAL generic fibre unramified. The two fields and two ramification problems are explicitly distinct. Source: P1 full note 02; G1/D1 working contracts; R09-R11 of the review.

## F18 — A committed working contract is not a terminal theorem
Label: INVALID.
At the inspected U4,G1,D1,HC3 heads, the sole new files are working packets or provenance. X3 is still main. P3's first packet is a rational model with a stated polynomiality defect. Their terminal targets receive OPEN, not INDEPENDENT-PASS merely because a ref exists. Source: exact compare results summarized in branch-sha-table.md.

## F19 — Duplicate conditional consumer, not new terminal progress
Label: DUPLICATE.
The original-degree-one -> polynomial inverse consumer appears in P1, P2 and U3. R14 of this review independently reconstructs it once. Repeated publication does not produce the missing original degree-one hypothesis and must not be counted as three independent terminal advances.

## F20 — Missing source path on main
Label: OPEN.
The decoder path referenced by main's proof graph returned 404 at 9da00616268507be84b6c548bdf1ef222c43dde5; the exact X2 worker file was used instead. Reconcile the integration reference before a repository-wide gate consumes it. This is a provenance/availability issue, not a refutation of the decoder equations.

OPEN
