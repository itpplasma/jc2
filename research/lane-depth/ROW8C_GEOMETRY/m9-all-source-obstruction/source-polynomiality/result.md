# Two retained m=9 roots: whole-curve polynomial jets

24 September 2026. **NARROWED / OPEN.** The reviewed m=9 retained-root adapter forces a retained prime through each marked simple-root point, with generic coefficient one and residue ramification three. I construct one pair of ambient polynomials realizing both marked restrictions on two disjoint closed source curves, with the full Jacobian congruent to one to arbitrary finite order along their union. The construction does not give an exact Keller pair or an actual finite normalizer. It shows that tests using only a fixed finite-order Jacobian congruence along these model curves cannot exclude this local retained-root pattern.

## Refreshed actual-source carrier

Use the independently reviewed retained-root adapter at
`m9-incidence/residue-extensions/result-retained-classification-20260924.md` and its PASS review. For a marked simple root \(\alpha_i\in Z_i\), it gives a unique retained prime \(B_i\) through the point on \(M_i\), with
\[
(\epsilon_{B_i},I(B_i,M_i),e_{p_i},T,\rho,\beta)=(1,1,3,0,2,0),\qquad \delta_{B_i}\ge3,
\]
and original source-coordinate valuations \((v_{p_i}(x),v_{p_i}(y))=(-2,3)\). The primes \(B_0,B_1\) may coincide. The older paired-crossing no-go is used only for actual missing primes; it does not exclude these retained primes.

The earlier degree-two curve profile is not the map of either forced \(B_i\), since each such prime has a point of residue index three and hence degree at least three. That degree-two map may still describe an additional unmarked prime; it is not a complete all-prime source profile.

## One polynomial pair on two source curves

Fix distinct nonzero constants \(c_0,c_1\), and set
\[
 h_i=x^3y^2-c_i,\quad \Theta=h_0h_1,\quad
 C_i=V(h_i)\subset\mathbb A^2.
\]
The curves are smooth, closed, and disjoint. Each is isomorphic to \(\mathbb G_m\) via \(t=xy\), with
\[
 x=c_i t^{-2},\qquad y=c_i^{-1}t^3.
\]
Thus the missing place \(t=0\) has the required coordinate orders \((-2,3)\). Choose the two actual simple roots \(\alpha_i\in Z_i\), and put \(u_i=\alpha_i+c_i y\). On \(C_i\), \(u_i=\alpha_i+t^3\). The normalized target pair
\[
 \nu_3(u_i)=(u_i^2,u_i^3+u_i)
\]
has residue index three at the omitted place \(t=0\). Since \(\alpha_i\) is a simple root of \(\varphi_i=g_i\circ\nu_3\), the restriction \(\varphi_i(u_i)\) vanishes there to order three. This models both marked retained-root restrictions on one common ambient coordinate plane and one common output pair.

The map \(t\mapsto u_i=\alpha_i+t^3\) extends to a degree-three finite map \(\mathbb A^1_t\to\mathbb A^1_{u_i}\); the source curve \(C_i\cong\mathbb G_m\) omits its finite branch point at \(t=0\). This is a one-dimensional profile model, not a construction of the actual surface normalizer. In particular, the construction does not impose the restrictions on \(M_i\), the full-normalizer completion, or any unmarked prime.

Use the fixed normalized output frame in which \(\nu_3(z)=(z^2,z^3+z)\). If its change from the original outputs has determinant \(\lambda\ne0\), rescale one coordinate by \(\lambda^{-1}\) in the calculations below; this restores the original constant Jacobian normalization and does not change the curve profile.

## Arbitrary finite-order Jacobian lifting

Let \(S=\mathbb C[x,y]\), \(s=x^3y^2\), and define idempotent interpolation polynomials
\[
 e_0=\frac{s-c_1}{c_0-c_1},\qquad e_1=\frac{s-c_0}{c_1-c_0}.
\]
They restrict to \((1,0)\) on \((C_0,C_1)\) and \((0,1)\) on \((C_1,C_0)\), respectively. Set
\[
 P^{(0)}=e_0u_0^2+e_1u_1^2,\qquad
 Q^{(0)}=e_0(u_0^3+u_0)+e_1(u_1^3+u_1).
\]
These are polynomials in the same \(x,y\), and have the prescribed two-output restrictions on both curves.

For \(i\in\{0,1\}\), let \(j=1-i\). In \(S/(h_i)\), the restrictions of the two linearized Jacobian coefficients are
\[
 C_{1,i}:=J(\Theta,Q^{(0)})
 =\frac{3c_i^2(c_i-c_j)}{x}(3u_i^2+1),\qquad
 C_{2,i}:=J(P^{(0)},\Theta)
 =-\frac{6c_i^2(c_i-c_j)}{x}u_i.
\]
Here \(x\) is a unit on \(C_i\), since \(x^3y^2=c_i\). Directly,
\[
 \frac{x}{3c_i^2(c_i-c_j)}C_{1,i}
 +\frac{x u_i}{2c_i^2(c_i-c_j)}C_{2,i}=1.
\]
Thus the pair \((J(\Theta,Q^{(0)}),J(P^{(0)},\Theta))\) generates the unit ideal in \(S/(\Theta)\), using the Chinese remainder decomposition \(S/(\Theta)\simeq S/(h_0)\times S/(h_1)\).

First choose classes \(A,B\in S/(\Theta)\) componentwise so that
\[
 A J(\Theta,Q^{(0)})+B J(P^{(0)},\Theta)
 =1-J(P^{(0)},Q^{(0)})\pmod{\Theta}.
\]
They exist by the displayed unit identity; lift them to polynomials and set
\(P_1=P^{(0)}+\Theta A\), \(Q_1=Q^{(0)}+\Theta B\). Expanding the determinant shows
\[
 P_1\equiv P^{(0)},\quad Q_1\equiv Q^{(0)}\pmod{\Theta},\qquad
 J(P_1,Q_1)\equiv1\pmod{\Theta}.
\]

Inductively suppose \(J(P_n,Q_n)=1+\Theta^nR_n\), with the same restrictions modulo \(\Theta\). The two linearized coefficients modulo \(\Theta\) are unchanged, so choose polynomial representatives \(A_n,B_n\) satisfying
\[
 A_nJ(\Theta,Q_n)+B_nJ(P_n,\Theta)
 =-R_n/(n+1)\pmod{\Theta}.
\]
This is possible by the same unit-ideal identity. Put
\[
 P_{n+1}=P_n+\Theta^{n+1}A_n,\qquad
 Q_{n+1}=Q_n+\Theta^{n+1}B_n.
\]
The determinant expansion gives, modulo \(\Theta^{n+1}\),
\[
 J(P_{n+1},Q_{n+1})-J(P_n,Q_n)
 =(n+1)\Theta^n\bigl(A_nJ(\Theta,Q_n)+B_nJ(P_n,\Theta)\bigr).
\]
Terms omitted here contain at least \(\Theta^{n+1}\); the cross determinant of the two corrections has order at least \(\Theta^{2n+1}\). Hence \(J(P_{n+1},Q_{n+1})\equiv1\pmod{\Theta^{n+1}}\).

Therefore for every finite \(N\) there are ambient polynomials \(P_N,Q_N\) with the exact two curve restrictions and
\[
J(P_N,Q_N)\equiv1\pmod{(h_0h_1)^N}.
\]
The sequence also defines a formal pair in the \((\Theta)\)-adic completion with Jacobian exactly one. It is not shown to terminate or to lie in \(S\). No exact polynomial Keller pair is claimed.

The shared target equation is also retained exactly. For
\[
H(U,V)=V^2-U(U+1)^2,
\]
the identity \(H(u_i^2,u_i^3+u_i)=0\) gives \(h_i\mid H(P_N,Q_N)\) for each \(i\), hence \(\Theta\mid H(P_N,Q_N)\). Since \(J(P_N,Q_N)=1\) on each \(C_i\), the pair is étale along their affine smooth-source locus; at points mapping to the smooth locus of \(\Gamma_3\), it also has the expected conormal identification and generic multiplicity one for the pullback of \(H=0\). Thus the common-factor condition and affine conormal condition alone, even with any fixed finite-order Jacobian congruence, do not produce the desired global obstruction in this model.

## Scope and first gap

This is stronger than a target-curve map: it uses one pair of polynomials on the whole affine plane, realizes both output coordinates on both curves, and satisfies \(J(P,Q)\equiv1\pmod{\Theta^N}\) for every prescribed finite \(N\). It still omits the decisive condition \(J(P,Q)=1\) away from \(V(\Theta)\), and it has no complete finite normalizer, no other primes, and no source-wide divisor/contact ledger. Thus it defeats only a test whose information is the fixed restrictions and a finite-order Jacobian congruence along these model curves. It does not defeat a test using additional global-source hypotheses or constraints on other branches.

If an exact polynomial pair with these restrictions and \(J(P,Q)=1\) existed, its restriction to either closed \(C_i\) would have image
\(\nu_3(\mathbb A^1\setminus\{\alpha_i\})=\Gamma_3\setminus\{\nu_3(\alpha_i)\}\), a nonclosed curve because \(\nu_3(\alpha_i)\) is smooth. An automorphism cannot map a closed set to a nonclosed set. So such an exact extension would itself be a noninvertible plane Keller pair, a direct JC2 counterexample. Proving nonexistence of this particular exact extension is a special JC2 obstruction; it is not logically equivalent to unrestricted JC2, and this artificial curve model does not show the actual m=9 source has this global form. The exact extension question therefore cannot be presented as an easier consequence of the current m=9 incidence equations: the missing implication from the local pattern to an exact global pair, or an independent contradiction to such a pair, is itself a new global bridge.

**First actual-source gap:** derive a global constraint for the actual curves \(B_i\cap\mathbb A^2\) and the same exact polynomial outputs which prevents the formal lift from extending to a polynomial pair, while preserving all other retained, missing, and exceptional primes in the finite normalizer. Neither the reviewed all-root/DVR equations nor the retained-root adapter supplies that constraint. Do not transfer the missing-prime \(\epsilon\ge4\) bound to these retained primes.

**Consumer:** `ROW8C_GEOM_CONSUMPTION`, as a scoped no-go for finite-order polynomial-extension attacks and a sharper exact extension target. No m=9, row-8c, or JC2 exclusion follows.

## Exact scope against nearby controls

The curve-only control \(x^3y^2=1\), \(P=y^2\), \(Q=y^3+y\) realizes the marked valuations and both target coordinates, but has \(J(P,Q)=0\). It rules out using only the plane branch, its Puiseux semigroup, or polynomiality of the restrictions as an obstruction. The construction above strengthens this control: it uses two disjoint curves and makes the full ambient Jacobian equal to one on both curves, with arbitrary finite-order congruence transverse to them. It still does not make \(J=1\) off the curves. `verify.py` exactly replays the component identities and one-curve determinant formula; the all-order correction is proved by the displayed induction, not inferred from the computation.

For an actual retained prime with irreducible plane equation \(b\), the two-output equation forces \(b\mid H(P,Q)\), and generic étaleness identifies conormals over the smooth locus. The construction satisfies the corresponding factor and generic conormal conditions for \(h_0,h_1\). Neither this factor condition nor the local conormal identification recovers the normalization parameter in the coordinate ring or controls the finite-normalizer completion. The missing bridge remains source admission/global extension with exact \(J=1\), all \(M_i\) restrictions, and every other retained, missing, and exceptional prime included.

## Exact control check

For a single component \(h=x^3y^2-1\), the first lift is explicit. With \(u=y+\alpha\),
\[
 P=u^2+\frac{x h}{3},\qquad
 Q=u^3+u+\frac{xuh}{2},
\]
we have \(P|_{V(h)}=u^2\), \(Q|_{V(h)}=u^3+u\), and direct differentiation gives
\[
 J(P,Q)=\frac{(4x^3y^2-1)(x^4y^2-x+2)}6,
 \qquad
 J(P,Q)-1=\frac{h(4x^4y^2-x+8)}6.
\]
This verifies the first-order lift and displays its nonzero off-curve residual. The two-component construction above uses the same unit-ideal mechanism, with CRT separating the two marked curves.
