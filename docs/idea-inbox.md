# Plane Jacobian proof ideas

## 1. The tree of tangent directions on a degenerating source line

**Status: REFUTED** — [lane-20261212-tangent-tree-obstruction.md](lane-20261212-tangent-tree-obstruction.md).
At \((M,a,e)=(2,3,2)\) with all three cube-root conjugates \(s\mapsto\zeta_3 s\),
explicit globally polynomial pairs \(P=u_N^2+s_N\), \(Q=u_N^3+\frac{3}{2}s_N u_N\)
in \(\mathbb C[X,Y]\) (built from \(U_0=\frac13(X^3Y^2-1)X^2Y\) and \(S_1=XY\))
are curl-free everywhere, glue across the entire tree, have limiting cusp
\((u^2,u^3)\) with reduced tangent map \([2:3u]\) of degree \(1\), have
\(\operatorname{ord}_s F_X=1=a-M\), and satisfy \(\det(F_X,F_Y)=-\frac12+O(s^N)\)
to arbitrary finite order \(N\) (explicitly \(-\frac12+10s^2u^2+O(s^3)\) at \(N=2\)).
No finite-order truncation inequality on the tangent tree can exclude \(e\le M\).

**Claim to test.** At every pole of the [forced coordinate](../research/experiments/cross-library/forced-ramified-direction-20261117/result.md),
choose source coordinates \(X,Y\) of orders \(-M,a\) with \(a>M\).
Write \(e\) for the ramification index. Exclude \(e\le M\) by tracking
the entire rational map of tangent directions as \(Y\to0\). This would
give \(b=\min\lceil e/M\rceil\ge2\) over these poles. The stronger
target is exclusion of every such pole, which suffices by C23.

**Mechanism.** For outputs \(F=(P,Q)\) with Jacobian \(\kappa\ne0\)
put \(Y=s^a\). Over the Laurent series field in \(s\), resolve
\[
 G=[P_X:Q_X]\colon\mathbb P^1_X\to\mathbb P^1.
\]
Mark infinity and the roots of three generic linear combinations of
\(P_X,Q_X\). Keep on every component both the degree of the reduced
map and the common order of the two entries before cancellation.
At the component of the missing divisor use the expansion
\[
 X=h(s)+s^{e-a}u,\qquad \operatorname{ord}_s h=-M.
\]
Here the exponent follows by comparing the area forms in \((s,u)\).
For the limiting output curve \(F_0(u)\),
\[
 s^{e-a}F_X\longrightarrow F_0'(u).
\]
Thus a bad component carries order \(a-e\ge a-M>0\) at radius
exponent \(e-a<0\). Its reduced tangent map has positive degree
because the image is not a line. Count its degree after removing
the common factor of the derivatives.

**First gap.** Prove a bound on the common order along this path using
the *second* column of the polynomial frame. In each chart subtract
\(X_s F_X\) from the derivative of the transformed output at fixed
\(u\) and divide by \(a s^{a-1}\) to recover \(F_Y\). Require the
same two polynomial columns on adjacent charts, including
\(\partial_Y F_X=\partial_X F_Y\) and
\(\det(F_X,F_Y)=\kappa\). Seek a telescoping inequality giving
\(\operatorname{ord}_s F_X<a-M\) at every nonconstant tangent component
of this type. Degree conservation alone loses the common order.

**Cheapest falsifier.** Start with \((M,a,e)=(2,3,2)\) and its
conjugate centres under \(s\mapsto\zeta_3s\), where \(\zeta_3\) is a
primitive cube root of unity. Try gluing the two columns at their
parent with the determinant fixed through order zero. A surviving
model kills any inequality using only that truncation. Include all
three conjugates.

**Library difference.** C23 counts poles of a coordinate. R1 permits
finite local jets. The proposed invariant also keeps the scalar removed
from a rational tangent map at each vertex and compares sibling branches
using one curl-free polynomial frame. The [line-degree identity](../research/experiments/cross-library/line-degree-ratio-20261211/result.md)
discards these factors.

## 2. A moving critical-value equation for the inverse branches

**Status: WALL** — [lane-20261212-moving-critical-values.md](lane-20261212-moving-critical-values.md).
Verified exact identities \(H_t=Q(r,Y)\), \(Q_X(r,Y)=-\kappa/H_Y\),
\(r_t=-H_Y H_{tt}/\kappa\), generic squarefreeness of \(P_X+tQ_X\) (from
\(\gcd(P_X,Q_X)=1\)), and the frozen-principal-part corollary (bounded \(H\)
forces \(r_t=O(Y^{-1-\alpha})\), so \(r_0(Y)\) is \(t\)-independent).
Confirmed split clusters with unbounded \(H,H_t\) on \(F_1,F_3\).
Wall: in generic linear coordinates, a missing prime \(E\) has linear
translation \(r_0(Y)=c_E Y\) while target-infinity roots have a different slope
\(c_W Y\ne c_E Y\) (by C23); the Packet 1 polynomial family realizes a split
bounded-\((H,H_t)\) cluster with exact affine \(t\)-dependence and
\(r_t=-H_Y H_{tt}/\kappa+O(Y^{-N/2})\) to arbitrary order \(N\). Closing the
gap requires a global coupling between bounded and unbounded clusters.

**Claim to test.** In generic linear source coordinates \(X,Y\), scale
\(P\) to be monic of degree \(d\) in \(X\), and write \(\kappa\) for
the resulting Jacobian. Seek to show that polynomial evolution in
\(Y\) of all the critical values forces every inverse branch over
bounded \((P,Q)\) to stay bounded. Properness would finish the target.

**Mechanism.** On the simple-root locus let \(r_i(Y)\) be the roots of
\(P_X\), and \(c_i=P(r_i,Y)\). Write a prime for differentiation in
\(Y\). Polynomial division gives a polynomial part \(B\) and
\[
 \frac{Q_X}{P_X}
 =B-\kappa\sum_i\frac{1}{c_i'P_{XX}(r_i,Y)(X-r_i)}.
\]
The velocities \(c_i'=P_Y(r_i,Y)\) are units on the affine critical
curve. Now replace \(P\) by \(P+tQ\) before division. For a critical
value \(H(t,Y)\) at a moving root \(r\), differentiation gives
\[
 H_t=Q(r,Y),\qquad r_t=-H_Y H_{tt}/\kappa.
\]
Consequently the principal parts of the moving roots are integrals
of products of derivatives of the critical values. Their symmetric
functions are also the coefficients of \(P_X+tQ_X\) divided by its
leading coefficient.

**First gap.** At \(Y=\infty\) classify clusters with bounded
\(H,H_t\) using this evolution and the affine dependence on \(t\)
of the *unnormalized* root polynomial. Test whether a divergent
common translation of a cluster must extend to all roots and hence
be removable by a source shear. A separate necessary bridge is to
capture every escaping sheet by such a cluster. Use the tangent
direction of its limiting image to choose \(t\), allowing a varying
root near that direction.

**Cheapest falsifier.** Compute the root motion for
\(P=X+(Y+X^2)^2, Q=Y+X^2\) and then after another triangular
automorphism. Reject any translation criterion that detects a split
cluster without requiring bounded \(H,H_t\). Check repeated roots
before extending the simple-root calculation.

**Library difference.** The [G14 discriminant](../research/coord-20260924/G14-source-critical-value/result.md)
uses critical values on a fixed nonproper curve. Here the roots live
on source lines and move with the target pencil. G8 gives exactness
on an output fibre. It does not impose the affine dependence of the
root polynomial on the pencil parameter.

## 3. Polynomial division on the space of source lines

**Status: REFUTED (single-pivot residue test)** — [lane-20261212-source-line-euclidean.md](lane-20261212-source-line-euclidean.md).
Confirmed the constant-remainder-degree conjecture for all automorphisms of \(\mathbb C^2\) (explicitly through deg-12 alternating shears and via Jung--van der Kulk).
Refuted the single-pivot residue test on \(P=x+x^2 y\): polynomial row additions \(A(X,s,t)(p_X,p_s)\) kill the pole in \(JC\) at \(s=0\) (already at \(A=2t\)) and kill \(\operatorname{curl}(\text{row }2)\) to \(O(s^N)\) (explicit \(A_1,A_2\) for \(O(s),O(s^2)\), and exact polynomial solutions at \(t=1\) through \(O(s^4)\)). Any proof via this chain requires global polynomiality/degree bounds across all \(s\), not a local residue at one moving pivot.

**Priority above 2. Claim to test.** On a generic slope \(t\) write
\(p=P(X,tX+s), q=Q(X,tX+s)\), where \(s\) is the intercept. Run the
Euclidean algorithm in \(X\) on \((p_X,p_s)\) over \(\mathbb C(t,s)\).
Conjecture that the degrees of the successive remainders stay constant
at every finite intercept for a Keller pair. Even the first drop would
suffice in a source frame minimizing the sum of the output degrees.

**Reason for the target.** Put \(d=\deg P\) and let \(h(t),g(t)\) be
the homogeneous parts of degrees \(d,d-1\) evaluated at \((1,t)\).
The coefficient of \(X^{d-2}\) in \(p_s-h'p_X/(dh)\) is
\[
 s\left(h''-\frac{(d-1)(h')^2}{dh}\right)
 +g'-\frac{(d-1)h'g}{dh}.
\]
If the top is not a power of one linear form, the slope of this affine
function of \(s\) is nonzero for generic \(t\). Its zero forces a drop.
In the [C23 frame](../research/experiments/cross-library/forced-ramified-direction-20261117/result.md)
a pure power would have to be the forced direction to power \(d\).
At a pole of that direction it would have strictly larger pole order
than every lower term, impossible for an output regular there.

**Mechanism.** Keep the two rows together during column operations.
Use the derivation \(D=\partial_t-X\partial_s\). For the matrix \(J\)
with rows \((p_X,p_s),(q_X,q_s)\), write \(E_{21}\) for the matrix
unit with entry 1 at row 2, column 1. Then
\[
 DJ=JE_{21},\qquad \det J=\kappa,\qquad
 \partial_s J_{i1}=\partial_X J_{i2}.
\]
For each accumulated column operation \(C\), transport the first
equation to \(JC\) with connection
\(C^{-1}(E_{21}C+DC)\). At a pole \(s=s_0(t)\) of a quotient,
\(D(s-s_0)=-X-s_0'\) raises the pole order on differentiation.
Track its principal part through the next pivot, including the second
row fixed by the determinant and the two equality-of-mixed-derivative
conditions. The endpoint after reduction has first row \((1,0)\)
after normalization and second entry \(\kappa\) in the other row.

**First gap.** Rule out cancellation of all moving poles in a complete
chain with both rows exact. A polynomial product alone permits cancellation.
Compute the transition between the generic chain and the shorter
specialized chain at the first zero. Seek a nonzero residue in the
second-row curl after imposing the first-row curl. Allow addition of
an arbitrary polynomial multiple of the first row to the second before
testing its curl.

**Cheapest falsifier.** Use \(P=x+x^2y\). Its row admits the polynomial
completion \((-4y^2,1-2xy)\) of determinant one. The second row fails
the curl equation. Check whether a polynomial row addition kills the
proposed residue at the moving pivot. If it does, discard the single-pivot
test. Check the full degree sequence on alternating triangular automorphisms.

**Library difference.** R19 retains a congruence on one polar curve.
The [line-degree result](../research/experiments/cross-library/line-degree-ratio-20261211/result.md)
tracks the two outputs themselves. This proposal tracks specialization
of the entire gradient division chain with a second exact row. The
finite-order controls in packet 1 do not have constant determinant.

## 4. Escaping inverse branches

**Status: WALL** — [lane-20261212-inverse-bezout-trace.md](lane-20261212-inverse-bezout-trace.md).
Verified \(v(X_i)^T B_Y(Y_i)v(X_i)=J(P,Q)(X_i,Y_i)\) and the exact residue identity \([Y^{-1}](B(Y)^{-1})_{a,b}=\sum_i X_i^{a+b}/J(X_i,Y_i)\) (which equals \(\operatorname{Tr}_{L/K}(X^{a+b})\) when \(J=1\), with \((0,0)\)-entry \(\mu\)).
On the rotated cheapest falsifier \((X+Y,(X+Y)^2(X+2Y)+(X+2Y)+(X+Y))\), \(\det B_0=-(p^2+1)Y-(p^3+2p-q)\) and \([Y^{-1}](B_0^{-1})_{a,b}=(2p^3+3p-q)^{a+b}/(p^2+1)^{a+b+1}\): one factor of \((p^2+1)^{-1}\) is the nonconstant Jacobian \(J=p^2+1\) and the other \((p^2+1)^{-(a+b)}\) is the escaping-branch pole.
Wall: for \(J=1\), cancellation of the leading \(Y\)-coefficient \(c_\mu(p,q)\) of \(\det B(Y)\) from the higher cofactor ratios is equivalent to \(\operatorname{Tr}_{L/K}(X^k)\in\mathbb C[p,q]\) (no escaping branches); symmetric elimination alone supplies no mechanism to force that cancellation.

**Gap.** Let \(P,Q\in\mathbb C[X,Y]\) have Jacobian determinant one.
Exclude a convergent Laurent series arc with \(Y=s^{-m}\), integer
\(m>0\), and \(X=X(s)\) meromorphic at zero on which both outputs
are bounded. A linear change of source coordinates of determinant one
may be made before choosing the arc.

**Claim to test.** After a generic source rotation, the coefficient of
\(Y^{-1}\) in the inverse Bézout matrix below is polynomial in the
target values. This would exclude escaping branches.

**Mechanism.** For generic target \((p,q)\) set \(f=P-p,g=Q-q\),
\(d=\max(\deg P,\deg Q)\), \(v(X)=(1,X,\ldots,X^{d-1})^T\).
Define \(B(Y)\) by
\[
 v(X)^TBv(Z)=\frac{f(X)g(Z)-f(Z)g(X)}{X-Z}.
\]
At a simple isolated common root, with distinct fibre ordinates,
\(Bv=0\) and \(v^TB_Yv=1\). Thus the residues of \(B^{-1}\)
are unweighted matrices \(vv^T\). Their sum gives the coefficient at
infinity. Replace \(d\) by larger degrees via triangular target
changes to reach enough power sums for Newton's identities.
Repeat in independent source directions.

**First unproved implication.** Control the Laurent coefficient through
symmetric elimination over \(\mathbb C[p,q]\). Track the affine
dependence of the numerator on the two target shifts and try to show
that a nonconstant leading determinant factor cancels from this
coefficient of every cofactor ratio. The full determinant can lose degree.

**Cheapest falsifier.** Use \((X,X^2Y+Y+X)\) after generic source
rotation. Compute the first denominator surviving in the inverse and
identify exactly where the nonconstant Jacobian changes its residue.

## 5. Poles of power sums

**Status: REFUTED** — [lane-20261212-cartier-power-sum-obstruction.md](lane-20261212-cartier-power-sum-obstruction.md).
Cartier commutes with field trace and Poincaré residue, but on any branch \(E\) with \(v_E(x)=-M<0\) and \(v_E(y)=a>0\), every regular polynomial \(G\in\mathbb C[x,y]\) of restriction degree \(r_E\) satisfies \(\deg_w(G)\ge(w_1 a+w_2 M)r_E\ge(w_1+w_2)r_E\) for all positive weights \((w_1,w_2)\) (proved via \(\widetilde G(T,Y)=T^{d_w}(G(T^{-w_1},YT^{-w_2})-c)\)). At every pole of the forced coordinate (\(a>M\ge1\)), \(\deg_w(g(P,Q))\ge(2w_1+w_2)r>(w_1+w_2)r\) (and \(d\ge 3r>2r\)), so no lift \(g\) can ever achieve the required Cartier ratio \((w_1+w_2)r>d_w\).

**Gap.** Let \(P,Q\in\mathbb C[x,y]\) satisfy \(P_xQ_y-P_yQ_x=1\). Exclude a finite pole of the sum of \(x^k\) over a generic fibre \((P,Q)=(p,q)\), for every positive integer \(k\).

**Claim.** Seek an obstruction from the cost of prescribing one residue
coefficient. Multiply a hypothetical polar trace by a fixed target
polynomial to leave a simple pole along one curve. On a polynomial
parametrization with parameter \(s\), write its two-form residue
as \(h(s)\,ds\).

**Mechanism.** Reduce the finite data modulo a large prime \(\ell\).
Cartier on two-forms selects source exponents congruent to
\((-1,-1)\) modulo \(\ell\). Thus it kills
\(x^k g(P,Q)\,dx\wedge dy\) if its coefficient has degree
below \(2(\ell-1)\). Commute Cartier through field trace and residue.
A nonzero coefficient at \(s^{\ell-1}\) in \(h(s)g|_\Gamma\)
would contradict this vanishing. Include the fixed multiplier
in the source cost. Allow positive weights in place of total degree.

**First unproved implication.** Construct cheap lifts \(g\) for infinitely
many good primes. Start with a target polynomial of source degree \(d\)
and restriction degree \(r\) with \(2r>d\). Its powers and bounded
degree corrections can hit the required leading exponent if the
restriction degrees generate the integers and \(h\) is polynomial.
The universal issue is the cost when every such ratio is small.

**Cheapest falsifier.** Compute the weighted degree bound on a branch
where one source variable has a pole and the other tends to zero.
Check first whether the existing pole orders already force
\(2r\le d\) for all lifts. Verify trace and residue compatibility
before using reduction modulo primes.

## 6. Residues at small degree ratios

**Status: WALL** — [lane-20261212-cartier-operator-algebra.md](lane-20261212-cartier-operator-algebra.md).
Over \(\mathbb F_5\), the automorphism \((x,y+x^d)\) (\(d=2,3\)) separates from the vertical line \((1,s)\) (e.g. \(T_{0,4}^2=0\) while \(S_{0,4}^2(1)=1\)), but the actual missing-curve map \((x,x^2 y+y+x)\) with its missing line \((2,s)\) (\(2^2+1\equiv0\)) has **no** separating word combination of any length at \(D=3,4\) (`separating=False`). Any separating operator identity must explicitly use \(J(P,Q)=1\), not just Cartier compatibility and \(2r\le d\).

**Gap.** Let \(F=(P,Q)\) be a polynomial map of the complex affine plane with unit Jacobian. Suppose the field trace of \(f\,dx\wedge dy\), for a source polynomial \(f\), has a simple pole on an affine curve with polynomial normalization \(s\mapsto(p(s),q(s))\) and residue \(h(s)\,ds\ne0\). Exclude this even when every target polynomial restricts to degree at most half its degree after composition with \(F\).

**Claim.** Test simultaneous invariant quotients instead of a single
degree inequality. Work at a good prime \(\ell\), linearly over the
prime field. Set \(d=\max(\deg P,\deg Q)\). On source polynomials
of degree at most \(D\ge\max(d,\deg f)\) form the operators
\[
 T_{ij}u=C_{x,y}(uP^iQ^j),\quad i+j<\ell,
\]
where \(C\) extracts Cartier coefficients on top forms. The degree
bound is stable.

**Mechanism.** The subspace with trace having at most a simple pole
at the curve is stable. Its residue image must intertwine every
\(T_{ij}\) with \(h\mapsto C_s(hp^iq^j)\) by trace and residue
compatibility. Look for a word combination killing the source space
but moving the initial residue. A single such relation suffices.

**First unproved implication.** Separate the two representations by a
common operator identity for arbitrarily large good primes. Start with
the stable image of words of length at least \(n\), then compare the
actions there. Account for semilinearity over extension fields.

**Cheapest falsifier.** Use \(F=(x,y+x^d)\) and an artificial target
line. Compute the algebra on the source by linear closure under the
generators. If the line representation occurs as a subquotient,
separation by identities fails for that test. Use a slope and frame
satisfying the degree constraint when testing its necessity.

## 7. Inverse sheets over a line

**Status: REFUTED** — [lane-20261212-quartic-deformation-pairing.md](lane-20261212-quartic-deformation-pairing.md).
On the genus-\(1\) double cover from intersecting \(p+tq=c\) with the Fermat quartic \(p^4+q^4=1\), exact evaluation at \((t,c)=(1,1)\) gives \(M_c=-6/7\ne0\) and \(M_t=3/7\ne0\); both pairings have full rank \(1\) with zero common kernel. The velocity law \(b_t=-bb_c\) alone fails.

**Gap.** Let \(P,Q\) be complex plane polynomials with \(dP\wedge dQ=dx\wedge dy\).
On the compactification of a general fibre \(P=c\), exclude a puncture
at which \(Q\) has finite value and is ramified.

**Claim.** Test the variation of the compact curves as both the slope
and intercept of \(P+tQ=c\) move. Seek a fixed holomorphic differential
on a generic pencil. Its periods would be invariant, in tension with
the absence of holomorphic one-forms on a resolved rational surface.

**Mechanism.** Use \(Q\) as the covering coordinate. At a finite
ramification point \(z\) above \(b\), compute the two infinitesimal
deformation pairings on holomorphic forms \(\omega,\eta\) by residues
of \(\omega\eta/dQ\) weighted by the two velocities of \(b\).
For a boundary image \((p(s),q(s))\), differentiation of
\(p(s)+tq(s)=c\) gives \(b_t=-b b_c\). Infinity stays fixed.
Thus the two matrices are compressions of the same local residue
pairings with weights \(1,-b\).

**First unproved implication.** Find a common kernel preserved by
parallel transport of periods. Test derivatives of the kernel along
both parameters before inferring flatness. A positive-dimensional
flat subsystem still needs a monodromy argument for fixed vectors.

**Cheapest falsifier.** Compute the two pairings on a genus-one double
cover with four branch values obtained by intersecting moving lines
with a plane quartic. If either has full rank, the velocity law alone
fails. Require an additional relation from the polynomial source.

## 8. Distinct inverse points

**Status: REFUTED** — [lane-20261212-distinct-pair-shear-obstruction.md](lane-20261212-distinct-pair-shear-obstruction.md).
On the graph of \((x,y)\mapsto(x,y+1/x)\), after two transverse shears \(\sigma_1(x,y)=(x+y^2,y)\) and \(\sigma_2(X,Y)=(X,Y+X^N)\) (\(N\ge2\)), the curve \(x=1/t\), \(y=c\,t^{N-2}\) (\(t\to0\)) sends \((d_1,d_2)\to(0,2Nc)\) (the entire line \(d_1=0\) through \(0\)) while \(m_1\sim t^{-1}, m_2\sim t^{-N}\to\infty\). Transverse shears plus the closed \(1\)-form do not eliminate divisorial midpoint escape through \(d=0\).

**Gap.** Let \(F\) be a polynomial self-map of the complex affine plane with
constant Jacobian determinant one. Exclude two distinct points with
the same image.

**Claim.** On a component of the ordered distinct-pair surface
\(F(z)=F(w)\), seek polynomial area-preserving source coordinates
in which the displacement \(d=w-z\) is dominant and finite over
a punctured neighborhood of zero.

**Mechanism.** The midpoint \(m=(w+z)/2\) obeys
\(d m_1\wedge d d_2+d d_1\wedge d m_2=0\) by equality of the two
area forms. Thus over displacement space the midpoint is locally a
rotated gradient. Finiteness off zero would extend the elementary
symmetric functions of each midpoint coordinate across zero by
Hartogs. Bounded roots then give a finite diagonal limit, forbidden
by local invertibility.

**First unproved implication.** Control divisorial escape of the midpoint
over curves through zero. Under the shear \(y\mapsto y+x^N\) the second
displacement gains
\((m_1+d_1/2)^N-(m_1-d_1/2)^N\).
Compare orders on every escaping divisor, including new ones produced
by cancellation. Use the closed one-form to constrain the leading
coefficient of \(m_2\) when the first midpoint coordinate has a pole.

**Cheapest falsifier.** On the graph of the area-preserving rational
translation \((x,y)\mapsto(x,y+1/x)\), apply two transverse shears.
Check whether a curve of escaping midpoints through zero survives.
This tests the shear argument without a common polynomial output.

## Blind B1

**Status: WALL (overlaps `W16_RESULTANT_DIRECT_MONICITY_NOGO`)** — [lane-20261212-blind-B1-B4.md](lane-20261212-blind-B1-B4.md).
The branch ODE \(dQ/dX=-1/P_Y\) with \(a=2>1\) and finite \(Q\)-limit is realized to arbitrary finite order in \(1/x\) by the `PLAN.md` §4 controls \(P=x+x^2y, Q=-y(1+\cdots+U^N)\); constant leading \(X\)-coefficient of \(H\) is equivalent to integrality of \(X\) over \(\mathbb{C}[P,Q]\).

**Rank 1. Claim.** A bound on the loss of degree in a resultant would
give all traces at once.

**Mechanism.** Write (u,v) for target coordinates. Shear the source
by replacing the old (x) by (X+\lambda Y) and (y) by (Y).
For generic (\lambda) both transformed polynomials have constant
nonzero leading coefficients in (Y). Form
\[
 H=\operatorname{Res}_Y(P-u,Q-v).
\]
A constant nonzero leading coefficient in (X) makes (X) integral.
Two distinct good shears recover the old (x) by linear combination.
Integral conjugates have integral power sums, and the target polynomial
ring is integrally closed.

**First unproved implication.** The Jacobian identity forces the top
surviving coefficient in (X) to be constant in (u,v).

**Cheapest test.** On each formal root (Y_i(X,u)) of (P=u) at
infinity compute
\[
 \frac{d}{dX}Q(X,Y_i)=-1/P_Y(X,Y_i).
\]
If (P_Y) grows like (X^a), a finite limit of (Q) requires
(a>1) (the borderline would produce a logarithm). Test the largest
exponent first. A finite limit contributes a factor depending on (v)
to the leading product for generic (u).

## Blind B2

**Status: WALL (overlaps `C2`, `PLAN.md` §4)** — [lane-20261212-blind-B1-B4.md](lane-20261212-blind-B1-B4.md).
The \(h=0\) cheapest test is refuted in two lines (\(w(x^\alpha y^\beta)\le0\) forces \(y\mid J(P,Q)\)), while positive \(t\)-powers in \(h(t)\) cannot be sheared away and land directly on `C2` (\(e>a-m\)) and the `PLAN.md` §4 local-realization wall.

**Rank 2. Claim.** A pole of (x) requires a very late first varying
coefficient in the inverse expansion.

**Mechanism.** At a generic smooth point of a target divisor take local
coordinates (s,w), with (w=0) the divisor. On a branch above it,
let (e) be the vanishing order of (w) and (m>0) the pole order
of (x). After locally extracting a unit root choose (t) with
(x=t^{-m}). Since (du\wedge dv=dx\wedge dy),
\[
 e-1=-m-1+\operatorname{ord}_t(\partial_s y).
\]
Thus (y=h(t)+b(s)t^{m+e}+\cdots), where (h) is a constant
Laurent polynomial with exponents below (m+e) and (b'\ne0).

**First unproved implication.** No such truncation admits two polynomial
functions with independent differentials of determinant one, both
bounded along the expansion and at least one varying on the divisor.

**Cheapest test.** For (m=1) subtract the nonpositive powers in (h)
by a polynomial shear of (y). If the remainder of (h) vanishes,
a polynomial bounded on the branch can still vary via \(x^{1+e}y\) in the new coordinates.
Test the determinant on the highest weight parts with weights
(1,-(1+e)), starting with (e=1). Retain lower parts whenever the
leading determinant cancels.

## Blind B3

**Status: DUPLICATE (`F10`, `G1-G3`, `G7`, `PLAN.md` §4)** — [lane-20261212-blind-B1-B4.md](lane-20261212-blind-B1-B4.md).
The Hurwitz count \(\sum(e_i-1)=2g-2+d+r\) is recorded in `F10`/`G1-G3`/`boundary-defect-transport`; \(g=0\) generic fibers are already excluded (`G1-G3`), and excluding ramified finite punctures on \(g\ge1\) fibers is the open global gap.

**Rank 3. Claim.** A global bound on the topology of a generic fiber
would exclude missing sheets.

**Mechanism.** On a smooth connected generic fiber (P=u), compactify
and let (g) be its genus, (d) the degree of (Q), and (r) the
number of poles of (Q). The Jacobian makes (Q) unramified on the
affine fiber. At punctures with finite value write (e_i) for local
degrees. Counting ramification on the compact curve gives
\[
 \sum_i(e_i-1)=2g-2+d+r.
\]
Apply the count componentwise if needed. If all finite punctures are
unramified, each component has (d=r=1) and genus zero.

**First unproved implication.** Exclude ramified finite punctures for
generic linear combinations of the two target coordinates, then exclude
unramified omissions. For the latter, a degree-one component could
still be a punctured affine line.

**Cheapest test.** In the connected case with (g=0,r=1), a single
finite puncture must have degree (d). In a coordinate (z) putting
the pole at infinity this forces (Q=a(z-b)^d+c). Test if the affine
coordinate ring can contain (1/(z-b)) on that fiber while extending
the family over special values of (u).

## Blind B4

**Status: DUPLICATE / WALL (`early-rejection-20261005.md`)** — [lane-20261212-blind-B1-B4.md](lane-20261212-blind-B1-B4.md).
On \(x=t^{-m}, y=h(t)+st^{m+e}\), the \(y\)-slice area on \(T<|x|<2T\) is \(\asymp T^{-2-2e/m}\) (sharp \(T^{-2D-2}\) at \(m=1,e=D\)), so the \(L^{2D}\) moment / \(O(T^{-2D-2-\delta})\) area bound is a pure detector for \(e\le D\) without a source producer.

**Rank 4. Claim.** Local integrability of the summed \(2D\)-th powers of absolute
inverse coordinates on target balls suffices, where \(D=[L:K]\).

**Mechanism.** Put (F=(P,Q)) and let (B) be a bounded target ball.
Real volume is preserved locally since the real Jacobian is one.
Outside a proper algebraic exceptional set, change of variables gives
\[
 \int_{F^{-1}(B)} |x|^2\,dV
 =\int_B\sum_{F(p)=q}|x(p)|^2\,dV(q).
\]
For a pole of order (m) above a divisor of local degree (e),
the transverse integral behaves as
(\int_0^\epsilon r^{1-2m/e}\,dr).
Thus the second moment alone detects only (m\ge e). Use instead
the moment (2D), where (D=[L:K]\ge e), to detect every pole.
Absence of divisorial poles puts all rational traces in the polynomial
ring.

**First unproved implication.** Bound the (2D)-th moment on every
bounded ball. Finite volume follows from the sheet count but gives
no such moment bound.

**Cheapest test.** Slice by (x) and estimate the planar area of
(\{y:(x,y)\in B'\}), where (B'=F^{-1}(B)), on dyadic annuli
(T<|x|<2T). A uniform bound of order (T^{-2D-2-\delta}) for
some (\delta>0) suffices. Check the exponent on the local model
(x=t^{-1}, y=s t^{D+1}) before seeking a global estimate.

## Blind2 B1

**Status: WALL** — [lane-20261212-blind2-B1-B3.md](lane-20261212-blind2-B1-B3.md).
\(M=A[s^{\pm1}]/(D-s)\) (\(s=t^{-1}\)) and \(E\) on \(M\) give twisted cohomology: \(\ker(E|_M)=0\) for every Keller pair (Gauss-Manin \(H^{-1}=\mathbb{C}[P]\)), so a counterexample has no horizontal class. \(\operatorname{coker}(E|_M)=0\) is equivalent to \(b_1\) of the generic \(P\)-fibre being zero, the known generic-fibre reformulation.

**Claim (rank 1).** It suffices to kill the kernel of a transverse derivative on a polynomial quotient with a time parameter.

**Mechanism.** Put A = C[x,y], E = −P_y ∂x + P_x ∂y and let t be an indeterminate. The planar determinant makes D,E commuting derivations dual to dP,dQ. Set M = A[t]/(1−tD)A[t] as a vector space. Then E acts on M. The class of f in A vanishes precisely when its unique formal preimage
Σ_{j≥0} t^j D^j f
terminates. In fact it suffices to kill the classes of x,y. In M one has [f] = t[Df], so t is invertible with inverse D. The two-term complex M → M with differential E computes degrees 1 and 2 of the polynomial differential form complex over C[t,t⁻¹] with differential d − t⁻¹ dP ∧, by eliminating the injective operator D−t⁻¹.

**First unproved implication.** Does this planar complex force every nonzero M to contain a nonzero E-horizontal class and simultaneously exclude such classes? These are separate gaps. A connection on a punctured line need not have horizontal sections.

**Cheapest test.** Test the exclusion first. A horizontal class is a pair f,g with Ef = (1−tD)g. Try to solve f = (1−tD)h, g = Eh by polynomial integration of the corresponding closed twisted one-form. At t-degree zero the first equation fixes h₀ = f₀. At the last degree the residual coefficient is killed by E, so check the remaining obstruction inside ker E.

## Blind2 B2

**Status: REFUTED** — [lane-20261212-blind2-B1-B3.md](lane-20261212-blind2-B1-B3.md).
The properness reduction is correct, but Orevkov's \(\mu=21\) index-one immersion has a dicritical \(E_6\) (\(m=0,d=60\)) and satisfies \(d_i\ge0\), \(r_i\ge0\) and, after resolving base points, every morphism condition of the test. Boundary numerics and pencils cannot exclude dicriticals.

**Claim (rank 2).** A global intersection obstruction to a boundary component mapping onto an affine curve would imply completeness.

**Mechanism.** Resolve the map (P,Q) between projective planes by blowing up the source boundary. Write F for the resulting morphism, B_i for the boundary curves, H for the target line at infinity and m_i for its pullback multiplicities. Write k_i for the orders of dx ∧ dy. Initially k = −3. A blowup adds 1 to the sum of the orders through its centre. Since dx ∧ dy = dP ∧ dQ, the ramification divisor has coefficients r_i = k_i + 3m_i. For each B_i the number
d_i = Σ_j m_j (B_j · B_i)
is nonnegative and vanishes exactly for contracted curves. A curve with m_i = 0 and d_i > 0 maps onto a curve meeting the affine plane. Excluding all such curves gives properness since a contracted boundary component over an affine point would have to meet a noncontracted boundary curve over the affine plane along the path to infinity. A proper étale cover of C² is trivial.

**First unproved implication.** Can the full boundary intersection matrix and the simultaneous pullbacks of two general target lines exclude m_i = 0, d_i > 0? The numerical conditions above alone may admit spurious trees.

**Cheapest test.** Enumerate small blowup trees with no contracted boundary (−1)-curve. Impose r_i ≥ 0, d_i ≥ 0 and Σ m_i d_i equal to the mapping degree. For surviving trees check that two general line sections restrict to a base-point-free pencil of the prescribed degrees on the entire boundary, including compatibility at nodes.

## Blind2 B3

**Status: WALL** — [lane-20261212-blind2-B1-B3.md](lane-20261212-blind2-B1-B3.md).
The chord identities are correct, and constant direction on a component is impossible (period lemma, dimension-free). The target "direction constant" is therefore equivalent to injectivity. The rational Keller map \((x^2,y/(2x))\) on \(x\ne0\) has every local property used and a nonconstant direction.

**Claim (rank 3).** Injectivity follows if a certain family of pairs of planar polynomials generates the unit ideal over the ring of chord parameters.

**Mechanism.** In the chart of nonvertical chords write the endpoints as (x,y) and (x+s,y+us). For F = P,Q put
C_F = (F(x+s,y+us)−F(x,y))/s.
At s = 0 the combination Q_y C_P − P_y C_Q equals 1. At every common zero with s ≠ 0, differentiation in s,u gives
det ∂(C_P,C_Q)/∂(s,u) = 1/s.
Thus the common zero surface is étale over the first endpoint. Interchanging endpoints gives a second étale projection and a free involution sending s to −s. The vertical chart completes the direction space to a projective line. Emptiness in both charts gives injectivity and hence a polynomial inverse by the injective endomorphism theorem.

**First unproved implication.** Can endpoint interchange and gluing over the direction line force the surface to be empty? The two projections alone give no properness. A specific target is to show that the direction map on each component is constant.

**Cheapest test.** For a fixed direction, straighten it to horizontal and differentiate the equal-image equations along the surface. Constancy would give equality of the second rows of the inverse Jacobian matrices at the endpoints, hence equality of (P_x,Q_x) there. Test this identity in the chord quotient. If direction is constant, the differential of endpoint interchange in local endpoint coordinates is triangular with diagonal 1, so the displacement depends locally only on y. For fixed generic y this gives a nonzero translation period of both polynomials in x, impossible in characteristic zero.

## Blind3 B1

**Status: PARKED (JC2 paused by Chris on 12 December 2026; not executed).**

Round 3, blind Generator (one mechanism, seven exclusions), 12 December 2026.

Mechanism: polynomial solvability of a shifted Euler derivation, tested by residues on inverse images of lines.

I can reduce the conjecture to surjectivity of one explicit first-order linear operator on C[x,y]. The obstruction to surjectivity has a direct geometric interpretation. The missing step is proving that polynomial solvability follows from the Jacobian identity.

1. The proposed claim

Put A = C[x,y] and define the polynomial derivations

    D_P = Q_y ∂_x − Q_x ∂_y,
    D_Q = −P_y ∂_x + P_x ∂_y.

The Jacobian identity gives

    D_P P = 1,    D_P Q = 0,
    D_Q P = 0,    D_Q Q = 1.

For a point (a,b) ∈ C², define

    E = (P − a)D_P + (Q − b)D_Q.

My proposed claim is

    (E + 2)A = A.                                  (1)

For a polynomial automorphism this follows immediately by decomposing polynomials into homogeneous parts in P − a and Q − b.

Conversely, I can prove that (1) for every centre (a,b) implies that (P,Q) is a polynomial automorphism.

2. The two-dimensional Jacobian identity

Write

    E = U ∂_x + V ∂_y.

Both D_P and D_Q have zero divergence, by equality of mixed partial derivatives. Hence

    ∂_x U + ∂_y V
      = D_P(P − a) + D_Q(Q − b)
      = 2.                                         (2)

Let ω = dx ∧ dy. Then

    ω = dP ∧ dQ.                                    (3)

Contraction with E gives the polynomial one-form

    η = (P − a)dQ − (Q − b)dP.

Direct differentiation yields

    dη = 2ω,                                       (4)
    df ∧ η = E(f)ω,                                (5)
    d(fη) = (E(f) + 2f)ω.                           (6)

Thus (1) is equivalent to

    d(Aη) = Ω²_A.                                   (7)

Every polynomial two-form has a polynomial primitive. Equation (7) requires a primitive in a particular rank-one submodule of the polynomial one-forms.

The constant Jacobian is essential to this formulation. For a general polynomial local diffeomorphism with Jacobian H, the corresponding calculation gives dη = 2Hω, and the polynomial derivations dual to dP,dQ need not exist.

3. Restriction to a line

Fix a line through (a,b), written

    Q − b = c(P − a).

Its inverse image C is the affine curve

    Q − b − c(P − a) = 0.

The Jacobian identity makes C smooth. On C put

    t = P − a.

The differential dt is everywhere nonzero on C. Indeed, dP and dQ are independent everywhere, and the tangent direction to C satisfies dQ = c dP.

Moreover,

    E(Q − b − c(P − a))
      = Q − b − c(P − a).

Therefore E descends to the coordinate ring of C, where

    E = t d/dt.

If (1) holds, every regular function h on C admits a regular function g on C satisfying

    t dg/dt + 2g = h.                               (8)

Multiplication by t dt gives

    d(t²g) = th dt.                                 (9)

Consequently,

    Res_z(th dt) = 0                               (10)

for every point z on the smooth projective completion of every component of C and every regular function h on that component.

This is an exactness condition for all polynomial right-hand sides. It does not depend on the genus of C.

4. A missing finite point contradicts solvability

Let C₀ be a connected component of C, and let z be a point of its smooth completion outside C₀.

Suppose

    t(z) = t₀ ∈ C \ {0}.                            (11)

At least one of x,y has a pole at z. Otherwise the affine embedding would extend to a point of C₀, contradicting smoothness and the definition of the completion.

Choose such a coordinate u. With a local parameter s at z, write

    t − t₀ = αsᵉ + higher terms,
    u = βs⁻ᵐ + higher terms,

where e,m ≥ 1 and αβ ≠ 0.

The polynomial function

    h = uᵉ(t − t₀)ᵐ⁻¹

is regular on the affine curve.

At z its leading terms give

    uᵉ = βᵉs⁻ᵐᵉ + higher terms,
    (t − t₀)ᵐ⁻¹ = αᵐ⁻¹sᵉ⁽ᵐ⁻¹⁾ + higher terms,
    dt = eαsᵉ⁻¹ ds + higher terms.

The total exponent is

    −me + e(m − 1) + e − 1 = −1.

Hence

    Res_z(th dt) = t₀ e αᵐ βᵉ ≠ 0.                  (12)

This contradicts (10).

Thus surjectivity of E + 2 excludes every missing finite point of t except possibly t = 0.

The residue calculation uses the polynomial coordinate u to construct an exact global test function. The local calculation only detects the failure of a global polynomial differential equation.

5. From solvability to a polynomial inverse

Assume (1) for every centre.

Take any nonvertical target line L. Choose two distinct centres on L and apply the preceding argument with each centre.

Every finite value on L differs from at least one of these centres. Consequently, no component of the inverse image of L has a missing point over a finite value.

On each component, the map to L therefore extends to a finite map of smooth projective curves whose entire inverse image of L is the original affine component.

The affine map is finite and unramified. A connected finite unramified cover of the complex affine line has degree one, since the complex plane is simply connected.

Each component therefore maps isomorphically to L.

It remains to exclude several components. This can be done without a generic-fibre count.

Fix a target point q. If two distinct source points p₁,p₂ map to q, consider every nonvertical line through q. Each line lifts uniquely from p₁ and from p₂, and the two lifts are disjoint.

Over the complement of the vertical line through q, these lifts give disjoint holomorphic inverse branches. Their dependence on the line and the target point follows from local inversion and continuation along the line.

In particular, each branch occupies a nonempty open subset of the source above that complement. Together the branches cover this inverse image, since every point there lies on a component mapping isomorphically to its line through q.

But the complement of a complex algebraic curve in C² is connected. Thus there can be only one branch.

Every target point is attained because a line through any point of the image maps onto the entire line, and two nonvertical lines suffice to reach any other target point.

The map is therefore bijective. Its rational inverse, obtained from the degree-one extension of function fields, is regular everywhere by local inversion. Its coordinates are polynomials.

This proves

    C[P,Q] = C[x,y]

conditional on (1).

6. First implication I cannot prove

The remaining question has a purely polynomial formulation.

Given a polynomial one-form

    α = A₁ dx + A₂ dy,

can one find f,g ∈ C[x,y] such that

    α = fη + dg?                                    (13)

Every polynomial two-form is dα, and closed polynomial one-forms are exact. Thus (13) is equivalent to (7).

There is a useful exact reduction of (13). Evaluate it on E. Since η(E) = 0, one obtains

    E(g) = α(E).                                    (14)

Conversely, if (14) has a polynomial solution, then α − dg annihilates E. The coefficients U,V of E are relatively prime: the invertible Jacobian matrix identifies their common zero set with the finite fibre over (a,b). The polynomial syzygies of U,V are therefore generated by (−V,U).

It follows that α − dg is a polynomial multiple of η.

Since α(E) ranges over the ideal (U,V), the missing assertion becomes

    E(A) = (U,V) = (P − a,Q − b).                   (15)

The last equality follows from the polynomial inverse of the Jacobian matrix.

One inclusion in (15) is immediate. The reverse inclusion is the precise point where my argument stops.

Formal solvability at every point of the central fibre follows from the ordinary Euler operator in local coordinates P − a,Q − b. That gives no polynomial solution of (14). The obstruction is global.

7. Cheapest refutation test

For the proposed mechanism, the cheapest exact test is to look for failure of

    E(g) = (P − a)x

or one of the analogous equations with y and Q − b.

The restriction calculation supplies a certificate of failure whenever a suitable missing finite point is available. More generally, for a given polynomial h, a single nonzero residue

    Res_z(th dt)

certifies that (E + 2)g = h has no polynomial solution, regardless of the degree allowed for g.

A bounded-degree linear-system failure alone would prove nothing.

There is also a cheap test of any proposed algebraic proof of (15). Apply the same proof to

    A' = C[s,s⁻¹,t],
    P = s,
    Q = t.

Here the Jacobian identity, commuting coordinate derivations and polynomial differential identities all survive localization. At centre (0,0),

    E = s∂_s + t∂_t,

and

    (E + 2)(sⁱtʲ) = (i + j + 2)sⁱtʲ.

The element s⁻² is outside the image.

Thus a proof using only the differential identities would already fail on this elementary example. The missing argument must exploit the global polynomial ring C[x,y].

Unlike the sufficient condition in Problem A, the proposed solvability condition in Problem B is equivalent to the original conjecture when imposed at every centre. Refuting it within the stated hypotheses would itself give a counterexample to the two-dimensional Jacobian conjecture.

I have not proved either missing implication.
