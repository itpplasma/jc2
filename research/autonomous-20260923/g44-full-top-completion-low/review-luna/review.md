# Independent Luna review: G44 defect-four completion

**Verdict: INDEPENDENT-PASS-WITH-SCOPE (IPWS)** for the exact defect-graded
completion stated in `proof.md`. The pinned face has a six-parameter family
of solutions through defect four, with arbitrary (w) and the two prescribed
first off-face coefficients. This does not construct a full polynomial pair
with the complete G44 top forms and does not exclude the G44 cell.

## Frozen inputs and replay

The reviewed base is `9a819df5cca5a43340eb42017bfde9927c0ebc24`; the
`candidate.patch` SHA-256 is
`f52c582d1ad7f6ed946fb77108af69ff20abb249992aa0eee65949e6fa6c3425`.
The patch applies cleanly to a temporary index at that base. Hashes of all
files listed in `freeze.json` match. I replayed the completion and direct
bivariate oracle with `timeout 120` in a temporary copy; both exited 0 and
reproduced the recorded result. The probe gave matrix ranks and kernel
dimensions (12/13) and (13/14) at defects 1 and 2, then (13/15) at
defect 3; at defect 4 the unaugmented kernel has dimension two, and the two
top-coefficient equations are compatible and leave dimension one. Thus the
free dimensions are (1+2+2+1=6).

## Reconstruction of the completion

For (P_n=y^{n-2}U_n(z)), (Q_n=y^{n-3}V_n(z)), (z=xy^3), the allowed
indices in the packet follow directly from polynomiality and total degrees:

\[
4i+n-2\le22,\qquad 4j+n-3\le33.
\]

Differentiating the ordinary bivariate bracket and collecting defect (n)
gives the displayed (L_n) and the convolution over (1\le i<n). The
largest possible (z)-degree in either side is at most 13, so the 15 rows
used in the exact field matrices include every coefficient equation. The
solver chooses a nonsingular pivot minor, sets free variables to zero for a
particular solution, checks the full residual identically, and then adds a
basis of the right kernel. This establishes all solutions at each stage,
not only one selected completion. At (n=4), augmenting by
\(U_4[5]=6wa_5\) and \(V_4[8]=9wb_8\) is consistent for arbitrary earlier
parameters and (w); the augmented kernel dimension is one.

The oracle is a separate check of the resulting symbolic family: it rebuilds
the (P,Q\) as polynomials in (x,y), computes (P_xQ_y-P_yQ_x+x)
directly, and verifies that every nonzero term has (3i-j<-1), which is
equivalent here to vanishing at defects 0 through 4. It also checks both
prescribed coefficients and both ordinary-degree bounds. This check does not
reuse the linear operator (L_n). The solver proves completeness; the
bivariate oracle verifies the constructed family by a different calculation.

For the uniform first-jet statement, on a monomial
\(x^iy^j\), (V=y\partial_x-y^2(2x)^{-1}\partial_y\) acts by
\((i-j/2)x^{i-1}y^{j+1}\). Hence it preserves polynomiality on these faces
and lowers the ((3,-1))-weight by four. Its ordinary divergence is
\(-y/x\), and the ordinary Jacobian bracket satisfies
\[
 [V(p),q]+[p,V(q)]=V([p,q])+\operatorname{div}(V)[p,q].
\]
When ([p,q]=-\kappa x), the two terms on the right cancel. The coefficient
of (x^5y^{17}) contributed by (-3wV(p)) is (6wa_5), and that of
\(x^8y^{25}) from (-3wV(q)) is (9wb_8). These are exactly the
binomial coefficients forced at defect four by the proposed ordinary top
forms, since (a_5=c\alpha^6), (b_8=d\alpha^9), and (w=1/\alpha).

The observation that (V) preserves (x\,dx\wedge dy) is true, but that
weighted-form observation alone is not the reason for the displayed identity:
the identity is for the ordinary Jacobian bracket and follows from the
ordinary divergence formula above. The proof also gives that formula and the
cancellation explicitly, so this is only a wording clarification, not a gap.

## Exact scope

The defect-four data match the face at defect zero and the first off-face
terms at defect four. The full ordinary top forms also prescribe coefficients
at defects (8,12,16,\ldots); this packet neither matches nor claims those
coefficients. It correctly labels the result as a truncated completion and
leaves the higher bracket defects and full-top completion open. No original
row-8c-to-chart admission is supplied, and the face controls are not asserted
to be actual Keller pairs.
