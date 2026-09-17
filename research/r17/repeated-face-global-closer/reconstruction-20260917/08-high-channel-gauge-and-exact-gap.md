# The newest main task: remove the free high channel before asking for vanishing

17 September 2026. AUTHOR-PROOF; independent review pending. Preregistered in
07-high-channel-gauge-prediction.md after main advanced to
f3942564268e5ae9ccc11baa086b6633432819c6. Checker: verify_high_channel.py.
This directly addresses that main's first-ranked E_(s-1)=0 question. OPEN.

## 1. Exact target-shear law

Let P in C[x,y] be monic in y of degree rv and D its monic r-th approximate
root. Put R=P-D^r, so deg_y R<(r-1)v. Let Q have y-degree sv with leading
constant beta, and write the unique monic D-adic expansion

    Q=beta D^s+sum_(i=0)^(s-1) E_i D^i, deg_y E_i<v.

Suppose s-1=rk for an integer k>=1. For every c in C, the literal target
shear Q_c=Q+cP^k satisfies

    J(P,Q_c)=J(P,Q),
    E_(s-1)(Q_c)=E_(s-1)(Q)+c.                          (1)

Proof. Expand (D^r+R)^k. A summand with ell>=1 copies of R has y-degree
strictly less than

    r(k-ell)v+ell(r-1)v=(rk-ell)v <= (rk-1)v.

Therefore P^k-D^(rk) has degree strictly below (rk-1)v; its D-adic expansion
cannot contribute to D^(rk). Since rk=s-1, its highest block coefficient is
exactly one. Linearity of monic Euclidean division proves (1). The Jacobian
identity is bilinearity plus J(P,P^k)=0. Q_c retains y-degree sv because
(s-1)v<sv. The target shear and its inverse are actual polynomials.

In the original RNS rectangle (using its original u,v, not the degree of a
new monic direction), P^k has x-degree (s-1)u and y-degree (s-1)v,
strictly below both Q caps. Thus this operation preserves the entire native
support condition, the northeast coefficient and the nonzero Jacobian whenever
one exists. It does not presume that such a nondivisible Keller pair exists.

The consequence is a gauge warning, not a counterexample to JC2. If one proves
raw E_(s-1)=0 for EVERY Keller pair in this resonant stratum without fixing c,
then applying the same theorem to Q_c gives 0=c and already excludes the entire
stratum. One cannot treat that raw vanishing as an automatic harmless
normalization. The constant part is freely changed by a legal operation.

## 2. The desired degree gap is strictly weaker than zero

Every lower block i<=s-2 has y-degree at most (s-1)v-1. Hence exactly

    deg_y(Q-beta D^s)<=(s-1)v
      <=> E_(s-1) belongs to C[x].                        (2)

Zero E_(s-1) gives a STRICT inequality. Equation (2) permits a nonzero
coefficient independent of y. If C0's scalar Faber theorem is available in
this same monic frame, then (2) forces E_(s-1) to be a COMPLEX scalar: the
higher scalar Faber channels must vanish by their distinct leading degrees,
and the remaining degree-(s-1)v channel has constant leading coefficient.
This consumes C0 at 9f9f0ba34bd31e0245e363965366ad1e9b75ccc1, section 6, at
AUTHOR-PROOF, not as a new independently reviewed dependency.

For the resonant case s-1=rk, that scalar can then be removed by (1). The
substantive missing assertion is the absence of the nonconstant/high channels,
not the already-removable scalar. In the nonresonant case the same target power
is unavailable, so it must not be inserted as a polynomial source operation.

Even after (2), this remains a y-degree statement. The total-degree and
Keller-preserving descent obstacles proved in note 01 are unchanged. Vanishing
one block does not by itself produce the terminating inverse sequence.

## 3. Executed controls and failure record

The checker uses actual monic P=D^r+R, independently reconstructs D, computes
all D-adic blocks by monic polynomial division, and checks (1) for coprime
(r,s)=(2,3),(2,5),(3,4),(3,7),(4,5), including c=0 and rational nonzero c.
Direct differentiation and independent monomial Jacobian convolution agree.
Separate full native supports verify that the target correction fits both Q
caps. Inputs are algebraic calibration polynomials, NOT asserted Keller pairs.

It also retains Q=D^s+3D^(s-1)+x, which meets the exact degree gap while its
block coefficient is nonzero, and a nonconstant block that fails the gap.
The symbolic proof above, not these samples, gives all-index scope.

The first executable run stopped on an invalid SymPy attribute used only to
detect negative-infinite degree; no mathematical identity failed. Replacing
that test by literal zero-polynomial comparison produced the final 101-assertion
PASS. The passing script hash and dependency hash are in results/high-channel.json.
No whole-repository gate, novelty claim, or independent mathematical review.

OPEN
