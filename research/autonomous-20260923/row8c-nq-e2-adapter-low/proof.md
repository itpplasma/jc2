# Transporting E2 through the reviewed NQ contraction

23 September 2026. AUTHOR-PROOF, awaiting fresh independent review.
Owner: row8c_nq_h19_global_astra_low. No authority edits or global JC2 claim.

## Exact carrier and claim

Retain the actual original plane X=Spec C[f,u], its marked NQ/TD twig
Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N, and the *same contraction construction*
reconstructed in section 2 of the NQ Opus review. In particular:

1. Contract Mbar; blow up a free point of the resulting E1 zero-curve,
   calling the new exceptional curve H; contract E1; then contract E2.
2. On the resulting smooth surface S, the image L' of H is a +1 curve,
   and the NQ morphism pi:S -> P2 satisfies pi^*(line at infinity)=L'.
   The image of E3 is the affine line Gamma={x'=0} completed in P2.
3. The original-plane coordinates supplied by that *same* morphism are
   x'=f and y'=c f^5 u+beta(f), c nonzero, beta polynomial.

These are the reviewed NQ reconstruction, not an identification of two
unrelated charts with the same names. The assertion is deliberately not
about bare N/E3 support inequalities, a graph alone, or arbitrary row 8c.
The original NQ review did not verify E2. The removed hypothesis here is
the separate assumption v_E2=-deg_u within this full reconstructed carrier.

**Adapter E2.** For every nonzero R in C[f,u],

    ord_E2(R)=-deg_u R.

**First-cell consequence.** A noninvertible NQ/TD realization with
h_N=19 and twig triple (m1,m2,m3)=(0,4,0) is impossible on this carrier.
The other two h19 triples (1,2,1),(2,0,2) are not excluded by this packet.

The consumer is the first h19 survivor. This bypasses a complete infinity
place count for V(H) in the nodal pullback: that count remains unproved.
The meaningful checkpoint is identifying the *actual* E2 as the first
blow-up at L' intersect Gamma, without assuming a toric E1 valuation.

## 1. The centre of the inverse E2 contraction

Track the actual curves in the stated contraction. Initially E1 and E3
are the two boundary neighbours of E2. After the free H blow-up and
contraction of E1, the curves H and E2 intersect transversely once.
E2 has self-intersection -1, still meets E3 transversely once at its other
end, and H and E3 are disjoint. Contracting E2 therefore makes the images
of H and E3 meet transversely at a point p. Conversely, recovering the
marked E2 is exactly the ordinary blow-up of p. Later inverse operations
recover E1 and Mbar and do not change the generic valuation of E2.

The morphism pi is an isomorphism near L'. Indeed, for any pi-exceptional
curve Z, the projection formula gives L'.Z=pi^*(line).Z=0. An exceptional
curve distinct from L' therefore cannot meet L'. L' is not exceptional
since its image is the line. The exceptional locus of a birational
morphism between smooth surfaces is a union of its contracted curves;
thus none lies near L'. In particular pi is an isomorphism near p.
Hence p maps to the ordinary transverse intersection of the line at
infinity and the completed Gamma, with no extra infinitely-near centre
inserted between p and P2. This is the step that transports the marking.

## 2. The valuation on the original polynomial plane

In P2 use homogeneous coordinates [X:Y:Z] with x'=X/Z, y'=Y/Z.
The point Gamma intersect {Z=0} is [0:1:0]. Its regular coordinates are

    a=X/Y=x'/y',  t=Z/Y=1/y'.

The ordinary blow-up at this point has generic exceptional chart

    a=s, t=s v; hence f=x'=1/v, y'=1/(s v).

Here s=0 is the *same* E2 and v is its transcendental residue coordinate.
Pull back the exact original-plane relation y'=c f^5u+beta(f):

    u=c^(-1)(v^4/s-v^5 beta(1/v)).

Let R=sum_{j=0}^d a_j(f)u^j with a_d nonzero. Its coefficient of s^(-d)
is

    a_d(1/v)c^(-d)v^(4d),

which is nonzero in C(v). Every lower u power has s-order at least -d+1.
There can therefore be no cancellation of the displayed leading term.
This proves ord_E2(R)=-d, including d=0. No restriction on beta is needed,
and no localization replaces C[f,u] as the ring in which R is polynomial.
The Laurent chart is used only to compute its actual divisorial order.

The known beta=f^4 control gives v_E1(u)=1 rather than 3, but here still
u=c^(-1)(v^4/s-v). Thus it does not obstruct the E2 calculation. No raw
lambda=f^3u E1 parameter or zero corner-defect assertion has been used.

## 3. Excluding the first h19 triple

The reviewed twig identities give p2=p1+z1=2+2m1 and
q2=3+3m1. The adapter identifies these with the exact original u-degrees.
Thus the three h19 triples have respective u-degree pairs

    (0,4,0): (2,3); (1,2,1): (4,6); (2,0,2): (6,9).

For the first triple, P is of exact u-degree two in C[f,u]. The reviewed
quadratic-source-coordinate theorem applies with arbitrary polynomial
coefficients in f and arbitrary mate degree: a Keller pair with such P
is a polynomial automorphism. This contradicts the noninvertibility
assumption (equivalently the reviewed h19 nodal line collision).
All support-permitted higher u terms have been covered: the actual E2
order forbids them at this triple; they have not been set to zero by a
normal-form guess or by a finite-jet truncation.

## 4. Scope and controls

The formal h19 square-root pair is not in C[f,u] and has no admitted
same-morphism E2 divisor. It does not meet this theorem's polynomial
quadratic input. The C times C-star control has no complete polynomial
source plane or NQ contraction. The Morrow polynomial source construction
admits exactly this E2 adapter but has zero Jacobian and cannot use the
quadratic-Keller consumer. The 3D normalization control has no surface
contraction producing this E2 chart. The dimension-two bridge here is the
ordinary blow-up of two transverse boundary curves on a smooth surface.

The generic unramified map from the normalization of V(H) to A1 remains
insufficient to prove completeness. No infinity place has been discarded
or implicitly declared absent: this packet does not make that argument.
If the same NQ contraction/morphism is not included in a weaker carrier,
Adapter E2 is conditional on producing it. In particular the theorem does
not produce NQ from arbitrary row-8c geometry, nor silently admit the full
common TD/T chart used in the separate d>=22 theorem.

## Sources and review obligation

The freeze pins these precise source files:
- bb3-r8c-keller-leading-forms proof and Opus review, especially review s.2;
- bl1-r8c-b1-valuative-adjacency proof and Opus review for twig arithmetic;
- row8c-e1-face-low proof and Luna review for the hostile beta and its scope;
- row8c-h19-first-survivor-low proof and Luna review;
- quadratic-keller-classification-low proof and Luna review.

The E2 formula previously had independent review in the explicit marked
construction. The new claim is its transport through the actual reviewed
NQ reconstruction. A fresh independent reviewer must check that marking
transport and the exact first-cell application. No new computational claim
is made: a symbolic repetition of the displayed substitution would not be
an independent behavioral oracle.
