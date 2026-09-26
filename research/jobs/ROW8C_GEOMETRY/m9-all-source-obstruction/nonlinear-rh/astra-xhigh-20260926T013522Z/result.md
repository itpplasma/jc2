# A finite torus projection forces both Laurent endpoints to be monomials

**AUTHOR-LEVEL — genuine narrowing; independent Astra xhigh review required.**
Worker 6.3, consumer `ROW8C_GEOM_CONSUMPTION`, 26 September 2026.
Frozen base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The assigned cofactor/adjunction calculation is already covered by the repaired
PASS result in the parent directory. Its pointwise ledger and conditional
suffix remain valid. The different implication proved here is a uniform
restriction on the *entire finite Laurent support* of the same source pullback.
No degree cutoff, retained-prime partition, or new source is assumed.

Fix the actual source coordinates and one polynomial pair with
\(J(P,Q)=\kappa\in\mathbb C^*\), in the target frame
\[
G(P,Q)=Q^2-P(P+1)^2=:F(x,y),\qquad
(P,Q)|_B=(z^2,z^3+z).
\]
For every actual retained factor, use its actual normalization and this induced
parameter. Set, without changing the source,
\[
t=xy,\quad D=x^3y^2,\quad x=D/t^2,\quad y=t^3/D,
\qquad F(D/t^2,t^3/D)=\sum_{j=l}^{h}A_j(t)D^j.
\]
The sum is finite and its extreme coefficients are nonzero Laurent polynomials.
Then
\[
\boxed{A_l(t)=c_l t^{a_l},\qquad A_h(t)=c_h t^{a_h},
\quad c_lc_h\ne0,\quad a_l,a_h\in\mathbb Z.} \tag{1}
\]
This includes every plane factor of the full pullback, with its multiplicity;
there is no selected-factor replacement. It is a necessary condition, not an
exclusion of the m=9 carrier.

## Exactness on the retained normalizations

The polynomial one-form \(\kappa x\,dy-P\,dQ\) is closed, hence has one
polynomial primitive \(H\in\mathbb C[x,y]\). The polynomial Poincare assertion
can be checked directly: for a closed form \(a\,dx+b\,dy\), use
\(H=\int_0^x a(u,0)du+\int_0^y b(x,v)dv\).
On each actual retained normalization this gives
\[
\boxed{\kappa x\,dy=d\bigl(H|_B+\Phi(z)\bigr),\qquad
\Phi(z)=\tfrac35z^5+\tfrac13z^3.} \tag{2}
\]
Indeed \(d\Phi=z^2d(z^3+z)\). The same polynomial \(H\) works on all factors.
The polynomial primitive itself is established prior input, including the
reviewed W16 primitive packet; it is not claimed as new. The new adapter is
(2), its finite-torus consequence, and (1).

Every residue of \(x\,dy\) on the complete projective normalization vanishes,
and (2) requires a global rational primitive, stronger than residue vanishing
when the genus is positive. All source-infinity points are included, whether
\(z\) is finite, is a node value, or has a pole. At any affine source node,
its two normalized branches have \(z=i,-i\); their primitive values differ by
\(\Phi(i)-\Phi(-i)=8i/15\), even when they lie on different factors.
This follows because their values of the same polynomial \(H\) agree.
No corresponding pairing at source infinity is assumed.

## Finiteness over the punctured t-line

Let \(p\) be a place of an actual retained normalization. If
\(v_p(x)=-m,\ v_p(y)=m\ne0\), and \(xy\to c\ne0\), a uniformizer gives
\[
x=a u^{-m}(1+O(u)),\quad y=b u^m(1+O(u)),\quad ab=c,
\qquad \operatorname{Res}_p(x\,dy)=mc\ne0.
\]
This contradicts (2). Thus there is no source-infinity point with
\(t(p)\in\mathbb C^*\): at such a point the two valuations sum to zero;
unless both are zero, they give exactly the forbidden case. If both are zero,
\(x,y\) have a center in the source torus, hence this is an affine place.

A non-axis plane factor also cannot have \(t\equiv c\in\mathbb C^*\).
It would be the irreducible hyperbola \(xy=c\), on which
\(x\,dy=-c\,dx/x\) is not exact. Constant \(t=0\) gives only the axes.
Consequently, on every non-axis retained factor the projective function
\(t\) is nonconstant, and
\[
t^{-1}(\mathbb C^*)=
\text{normalization of }B\cap(\mathbb C^*)^2. \tag{3}
\]
The map from the projective normalization to \(\mathbb P^1_t\) is finite;
base change makes (3) a finite cover of \(\mathbb C^*\). Its degree is a new
projection degree, not \(\delta_B\), \(\epsilon_B\), or \(\mu\).

On this finite curve, both \(D\) and \(D^{-1}\) are regular, hence integral
over \(R=\mathbb C[t,t^{-1}]\). The minimal polynomial of \(D\) over
\(\mathbb C(t)\) is therefore monic with coefficients in the integrally
closed ring \(R\), and its constant coefficient is a unit in \(R\): it is,
up to sign, the norm of the unit \(D\). Equivalently apply the same argument
to \(D^{-1}\). Since \(x=D/t^2,y=t^3/D\), the function field of the factor
is \(\mathbb C(t,D)\). Gauss's lemma identifies its irreducible Laurent
equation, up to a unit \(ct^aD^b\), with that minimal polynomial.
Thus both extreme coefficients of each factor are units of \(R\).
The axes become Laurent units. Multiplying all factors proves (1), without
discarding any cofactor, node fiber, or infinity contribution.

## Separation from the cofactor ledger and every finite Jacobian jet

An explicit fixed-curve control shows the added condition is not supplied by
the complete cofactor/adjunction identity, even with arbitrarily deep finite
Jacobian congruences. Put
\[
f=xy-1,\qquad P_1=x^2-yf,\qquad Q_1=x^3+x-\tfrac32f.
\]
Direct calculation gives
\[
J(P_1,Q_1)=1+f(6x^2-\tfrac32y+2),\quad
(P_1,Q_1)|_f=(z^2,z^3+z),\quad z=x.
\]
Write \(G(P_1,Q_1)=fK\). Then
\[
K|_f=z+z^{-1},\quad \eta_f=dz/z,\quad
K\,dz=(z^2+1)\eta_f.
\]
Thus the full reviewed cofactor differential identity holds. The projective
hyperbola is a smooth conic, so its adjunction divisor is zero and
\(H_\infty=[0]+[\infty]\). Here \(\deg K=7\), and its full homogeneous
cofactor section has divisor
\([i]+[-i]+6[0]+6[\infty]\), exactly the parent adjunction ledger.
Nevertheless \(x\,dy=-dz/z\), with residues \(-1,+1\) at the two ends.
Its full Laurent pullback has endpoints
\[
A_{-3}=t^9(t-1)^3,\qquad A_3=3(t-1)^2/t^6,
\]
which both violate (1).

This same fixed curve admits compatible polynomial lifts to *every* finite
Jacobian order. If \(J(P_n,Q_n)=1+f^nE_n\), retaining the displayed restrictions,
set
\[
P_{n+1}=P_n+\frac{f^{n+1}E_ny}{n+1},\qquad
Q_{n+1}=Q_n+\frac{3f^{n+1}E_n}{2(n+1)}.
\]
Modulo \(f\), the two linearized coefficients are
\(J(f,Q_n)=-x(3x^2+1)\), \(J(P_n,f)=2x^2\), and
\((-y)J(f,Q_n)-\tfrac32J(P_n,f)=1\).
The determinant expansion therefore cancels \(f^nE_n\) modulo \(f^{n+1}\).
This proves the induction for all \(n\ge1\), and supplies a compatible formal
pair. Yet *no* polynomial pair with these fixed restrictions can have constant
nonzero Jacobian, by the nonzero residue above. In particular this sequence
cannot terminate at an exact Keller pair. Every finite lift retains the same
factor, the same cofactor identity, and both complete source-infinity points.
This is a scoped extension no-go, not an m=9 source or a Keller counterexample.

## Hostile controls and remaining implication

The actual seven marked branches have \((v(x),v(y))=(-2,3)\) at the six
simple roots and \((-4,6)\) at the double root. They have \(t=0\), so (3)
retains them. In either literal chart,
\[
x\,dy=3\,dt-t\,dD_i/D_i,\qquad
D_0=1+t^2w_0,\quad D_1=1+t+t^2w_1,
\]
is regular at every mark, including its pullback to the double-root cusp.
The marks therefore supply no nonzero residue. The reviewed artificial
finite-jet controls \(x^3y^2=c_i\) have \(x\,dy=3dt\) and Laurent equations
\(D-c_i\), and pass both exactness and endpoint tests. No realization or
exclusion of those controls follows. Abstract normal-cover controls without
actual functions \(x,y\) cannot be tested against (2) or (3) without a lawful
source adapter.

**First gap.** The m=9 boundary maps and exact-J equations have not been shown
to force a non-monomial extreme \(D\)-coefficient of the same finite polynomial
\(G(P,Q)\), or any nonzero residue/period on an actual retained factor.
A pair of arbitrary compatible Laurent endpoints is not a source realization.
The source degree, every retained-prime partition, and all unmarked infinity
places remain unbounded by this result.

**Surviving conditional suffix.** Keep the parent's repaired
\(R_q+A+Z_K=E_++E_-+(d+k-3)H_\infty\), its multiplicity-correct node terms,
all seven forced defects, both source charts, and the complete retained/missing/
exceptional ledgers. Nothing here assigns a missing-prime genus, deletes a
boundary divisor, or changes the complete \(\mu=\sum\epsilon_B\delta_B\) sum.

**Strongest next discriminator.** Intersect the actual finite-support
source-polynomial equations with (1): prove that one extreme coefficient of
\(Q^2-P(P+1)^2\) necessarily has two nonzero \(t\)-terms, or exhibit a complete
finite-support candidate satisfying both endpoints and all exact-J equations.
This is an endpoint obstruction for the whole source, not another row cutoff.
Its coordinates are exactly the embedded \(t,D\) coordinates already used by
the source-polynomiality capsule; the lead can transfer (1) there without
transporting a new plane pair. The rational-curve proof also transfers to
other profiles only after exhibiting the same-source polynomial target
parametrization; no unconditional m=7 coverage is asserted.

The bounded exact oracle `verify.py` checks the explicit positive Keller
controls, the negative control, its first nontrivial lift, both endpoint
coefficients, residues, and deliberate mutations. The universal claims use
the proofs above. `freeze.json` records exact input/result hashes and the
worktree-patch digest. No shared state was edited or promoted.
