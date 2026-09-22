# Independent canonical secant residue audit

Reviewer: fresh Astra Low `audit_secant_canonical_moments_low`, 22 September 2026.

VERDICT: PASS

REVIEWED SCOPE: The diagonal formula on the squarefree-line locus; the explicit polynomial automorphism's diagonal residue -1/2 and infinity residue +1/2; and the uniform punctured-plane family with 2r ordered simple collisions, Jacobian one, exact Liouville difference, and vanishing of every polynomial moment of total degree less than 2r-2. These are controls, not a universal polynomial Keller source theorem.

FIRST BAD BRIDGE: none in this scope.

## Frozen input

Base commit: `bd4c254e5d3f308c486f79cba26493db8985df54`.
The author's reproducible `candidate.patch` SHA256 is
`6fc072ca125b85a2d4d1ea58c9221566978d6499b2fa5a1270d2790c3ea50d56`.
Reviewed `proof.md`: `bb5a75b9c442af422bd356364b8158361a91a3e584e8fcb17d25dfd81ed0487c`.
Reviewed `check.py`: `97e09cd851313ef494c0bd4dc5f5e98edcbda9623a3b9a9c5140e5e346068634`.
All three hashes were checked after the author declared the packet frozen, before review. The preceding unchanged source-area sign review is `../secant-residue-defect-low/review-astra/review.md`; this audit independently reconstructs the sign needed by the new examples. No authority or integration status was changed.

## Reconstruction

Use ordered variables (t,s), ordered denominator functions (f,g), and h=t-s. Off the diagonal, replacing the second denominator by hg gives Jacobian h J0 at their common zeros. Thus the local residue of dt wedge ds/(f hg) is exactly 1/(h J0). It is not the algebra length or an unsigned point count. At the diagonal the Jacobian of (f,hg) has determinant -p''q', giving the stated negative diagonal formula. The chain rule identity p'Q_y-q'P_y=kappa gives its alternate expression. Squarefreeness ensures that p'' is a unit at every root, and immersion gives q' nonzero. Polynomial parts in partial fractions do not affect the coefficient at t^-1.

The explicit inverse of the automorphism at outputs (a,c) is y=a-c^2, x=-c-(a-c^2)^2. Hence its restriction has no distinct collisions. Its divided differences obey the asserted Bezout identity, and p' is squarefree. The sum of residues of 1/((2t+1)p') is -1/2: its pole at -1/2 contributes +1/2, since p'(-1/2)=1, and infinity contributes zero. These are the diagonal residues, with the required sign.

For the actual two-dimensional infinity calculation, the homogeneous leading factors of f and hg have common infinity point only [t:s:w]=[1:-1:0]. The point [0:1:0] is not a zero of f. In the chart t=1/r,s=z/r, the pulled-back numerator is -r^2/(1-z). Replacing the ordered generators (F,G) by (F+GL,G) has determinant one. At the intersection, 1-z is a unit and F+GL=r^3. With v=G and z=-1-r-v, the numerator becomes r^2/(2+r+v) in dr wedge dv. The residue for (r^3,v) is therefore the coefficient of r^2 in r^2/(2+r), namely +1/2. This explicitly handles the nonreduced infinity intersection, rather than applying a simple-zero Jacobian formula there.

For n=2r, the rational family lives in C[x,x^-1,y]. Its target on P!=0 is finite etale of degree two: the source algebra is obtained by adjoining x with x^2=P and recovering y=2xQ-2x^-n. The Jacobian is 1. Direct differentiation of -xy/2+(n+1)/(n-1)x^(1-n) gives both coefficients of P dQ-x dy. The denominator n-1 never vanishes for r>=1. Its nonzero Laurent term, and that of Q, prevent polynomial extension across x=0.

The collision calculation takes place in the localization where t,s,t-s are invertible. Since f=t+s, imposing f=0 makes s=-t and h=2t a unit. The second equation reduces to (b t^n+2)/(2t^(n+2)). Thus over C(m,b), or for every complex m and nonzero b, the algebra is C[t]/(b t^n+2), with n distinct nonzero roots. This proves scheme-theoretic simplicity and exactly n ordered points; there are n/2 unordered pairs. At b=0 this localized algebra is zero, so there are no collisions. There are no hidden diagonal points in this carrier since f(t,t)=2t is nonzero.

Differentiating the restricted second equation at a root gives -n/t^(n+3); the ordered Jacobian is its negative. Consequently 1/(h J0)=t^(n+2)/(2n), agreeing with the source-area parametrization. Root-of-unity summation proves formula (7) for every r>=1, without a computational cutoff. For n>=4 no exponent n+2+k with 0<=k<n-2 is divisible by n. At k=n-2 the sum equals 2/b^2. For n=2 the vanishing range is empty and the constant moment is already 2/b^2. A total-degree-d monomial x^i y^j restricts to t^i(mt+b)^j of degree at most d; hence every polynomial of degree less than n-2 has zero moment. This includes arbitrary coefficients and every fixed finite list after n is chosen sufficiently large.

For r>=2 the scalar trace is identically zero and extends across b=0, whereas the finite collision points escape to infinity there. Thus extension of that scalar form does not imply properness. Higher moments such as x^(n-2) have a pole and detect these collisions. Neither the full residue pairing nor source-dependent lists whose degree increases with n are refuted.

## Independent exact evidence

Both the author's checker and `independent_oracle.py` exited 0. The latter derives the form directly from the original outputs and eliminates f using coordinates (t,u=t+s), including the orientation reversal when u is eliminated first. It computes the sum of finite residues by Euclidean division and the coefficient at infinity, rather than using the author's root weights or companion-matrix traces. For r=1,...,5 it checks all mixed monomials through degree n-2 over Q(m,b), including the boundary-degree answer 2m^j/b^2 for x^i y^j with i+j=n-2. It separately pulls back the original automorphism form in coordinates (r,v), checks its inverse, and computes the diagonal by polynomial inversion modulo p'. Removing 1/h gives the deliberately changed-weight cancellation control; the first surviving moment rejects an all-moments-vanish rule. `oracle.log` retains the successful run. An initial reviewer-script run used an incorrect chart power and failed; correcting the pullback power from r^5 to r^4 yielded the stated verified original-form calculation. No candidate change was needed.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: A global polynomial-source theorem could still force sufficient moments to vanish and combine that with a separating bound. Neither this packet nor the prior source-area identity supplies that theorem.

UNNECESSARY DEPENDENCIES: No universal secant finiteness theorem, global residue vanishing theorem, or bounded CAS search is needed for these explicit controls. The uniform proof is elementary differentiation and root summation.

NON-CLAIMS: No polynomial plane Keller counterexample; no universal canonical scalar vanishing or nonvanishing theorem; no full-pairing degeneracy; no all-source degree bound; no inverse identities or source integrality. Global polynomial regularity of both outputs and the primitive is absent from the invisible-collision control. Formalizing the displayed identities would preserve this carrier restriction, not provide the missing producer. Novelty against external literature was not assessed.

REOPENING CONDITION: Change of numerator, ordered residue convention, map, source carrier, or a proposed transfer to whole-plane polynomial Keller pairs requires fresh review of that changed claim.
