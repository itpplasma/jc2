# E-GENERIC 11: boundary gradient factorization and singularity support of tangential ramification

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-5.6 Sol. Novelty: **NOVELTY-UNRESOLVED**.
No CAS, repository gate, Lean run, or independent review is asserted.

This continues E-GENERIC/08--10 in the visible-transverse sector.
Pre-write main: \`0b29f37d47a931aa0812acb6a8a42151d15ba253\`.
The fresh Luna review of E-GENERIC/08 was read; it is
\`PASS WITH SCOPE\`. Notes 09--10 remain author proofs.

## 0. Exact statement

Let
\[
F=(P,Q)\in\mathbf C[x,y]^2,\qquad J(P,Q)=\kappa\in\mathbf C^*,
\]
and let \(X=\operatorname{Spec}A\) be the finite normalization of
\(\mathbf C[P,Q]\) in \(\mathbf C(x,y)\).

Fix a missing component \(E\subset X\setminus\mathbf A^2\) in the
E-GENERIC/08--10 visible-transverse sector. Thus:

* \(E\simeq\mathbf A^1_z\);
* there is \(Z\in A\subset\mathbf C[x,y]\) with \(Z|_E=z\);
* \(P|_E=p(z)\), \(Q|_E=q(z)\) for polynomials \(p,q\);
* the generic normal ramification index is \(e=e_E\).

Let \(D=\pi(E)\) be the irreducible target image and let
\[
H(U,V)\in\mathbf C[U,V]
\]
be a reduced irreducible equation of \(D\). Put
\[
\mathcal U=H(P,Q)\in\mathbf C[x,y].
\]
Then
\[
v_E(\mathcal U)=e.
\]

**Theorem GF (gradient factorization).**
The source polynomial
\[
C_E:=J(Z,\mathcal U)
\]
has valuation zero at \(E\). Its restriction
\[
c(z):=C_E|_E
\]
is a nonzero polynomial in \(\mathbf C[z]\), and
\[
\boxed{
p'(z)c(z)=\kappa\,H_V(p(z),q(z)),
\qquad
q'(z)c(z)=-\kappa\,H_U(p(z),q(z)).
}                                                        \tag{GF}
\]

Let
\[
r(z)=\gcd(p'(z),q'(z))
\]
chosen monic. Write
\[
p'=r a,\qquad q'=r b,\qquad \gcd(a,b)=1.
\]
Then, up to a nonzero scalar,
\[
\boxed{
\gcd\!\bigl(H_U(p,q),H_V(p,q)\bigr)=r\,c.
}                                                        \tag{GF2}
\]

In particular:

1. every finite critical point of the polynomial map
   \(z\mapsto(p(z),q(z))\) lies over a singular point of \(D\);
2. if \(D\) is smooth, then \(r\) is constant and \(c\) is constant;
3. hence a smooth target image forces \(E\to D\) to be unramified and,
   since both are affine lines in that case, degree one.

The theorem gives an exact algebraic split of the target singularity defect:
\[
\text{pulled-back target gradient}
=
\text{tangential ramification}\times
\text{source boundary Jacobian factor}.
\]

No identification of \(c\) with a conductor generator is needed or claimed.

## 1. Local height-one calculation

Work at the generic point of \(E\). Since \(X\) is normal, its height-one
local ring is a DVR. Choose a uniformizer \(s\). Because \(z=Z|_E\) is an
affine coordinate, after shrinking at the generic point we may use \(z\) as
a separating tangential parameter.

Write
\[
\mathcal U=s^e u_0(z)+O(s^{e+1}),\qquad u_0\ne0,
\]
\[
Z=z+O(s),
\]
\[
P=p(z)+O(s),\qquad Q=q(z)+O(s).
\]

Then
\[
dZ\wedge d\mathcal U
=
e\,u_0(z)s^{e-1}\,dz\wedge ds+O(s^e),                    \tag{1.1}
\]
whereas
\[
dP\wedge d\mathcal U
=
e\,u_0(z)p'(z)s^{e-1}\,dz\wedge ds+O(s^e),               \tag{1.2}
\]
\[
dQ\wedge d\mathcal U
=
e\,u_0(z)q'(z)s^{e-1}\,dz\wedge ds+O(s^e).               \tag{1.3}
\]

The Keller identity gives
\[
dP\wedge dQ=\kappa\,dx\wedge dy.
\]
At the generic point of \(E\), the finite map has normal ramification \(e\),
so
\[
v_E(dP\wedge dQ)=e-1.
\]
Hence
\[
v_E(dx\wedge dy)=e-1.                                    \tag{1.4}
\]

Since
\[
dZ\wedge d\mathcal U
=
J(Z,\mathcal U)\,dx\wedge dy,
\]
equations (1.1) and (1.4) show
\[
v_E(J(Z,\mathcal U))=0.
\]
Because \(J(Z,\mathcal U)\) is a literal source polynomial, its restriction
belongs to the E-GENERIC/10 boundary ring
\[
\mathbf C[E]=\mathbf C[z].
\]
Its leading coefficient in (1.1) is nonzero, so
\[
c(z)=J(Z,\mathcal U)|_E\ne0.
\]

This proves the existence and polynomiality of \(c\).

## 2. Chain rule gives the two exact identities

By the polynomial chain rule,
\[
J(P,\mathcal U)
=
J(P,H(P,Q))
=
\kappa\,H_V(P,Q),                                        \tag{2.1}
\]
and
\[
J(Q,\mathcal U)
=
-\kappa\,H_U(P,Q).                                       \tag{2.2}
\]

On the other hand, divide the leading terms (1.2)--(1.3) by (1.1).
Since the common source volume form cancels,
\[
J(P,\mathcal U)|_E
=
p'(z)\,J(Z,\mathcal U)|_E,                               \tag{2.3}
\]
\[
J(Q,\mathcal U)|_E
=
q'(z)\,J(Z,\mathcal U)|_E.                               \tag{2.4}
\]

Restricting (2.1)--(2.2) to \(E\) and substituting
\(P=p(z)\), \(Q=q(z)\) gives exactly
\[
p'c=\kappa H_V(p,q),
\qquad
q'c=-\kappa H_U(p,q).
\]
This proves (GF).

No assertion is made at isolated points where the chosen \(s,z\) chart
degenerates. Both sides of (GF) are polynomials in \(z\), so equality on the
generic point is equality globally on \(E\simeq\mathbf A^1\).

## 3. GCD factorization

Let
\[
p'=ra,\qquad q'=rb,\qquad \gcd(a,b)=1.
\]
Equation (GF) becomes
\[
H_V(p,q)=\kappa^{-1}r a c,
\qquad
H_U(p,q)=-\kappa^{-1}r b c.
\]

Since \(a,b\) are coprime in the PID \(\mathbf C[z]\),
\[
\gcd(H_U(p,q),H_V(p,q))
\]
is, up to a nonzero constant,
\[
r c.
\]
This proves (GF2).

The factor \(r\) is the ordinary tangential critical divisor of the
polynomial parametrization \(z\mapsto(p,q)\). The factor \(c\) is the
remaining source-induced boundary Jacobian defect.

## 4. Tangential ramification can occur only over target singularities

Let \(z_*\in\mathbf C\) be a zero of \(r\). Then
\[
p'(z_*)=q'(z_*)=0.
\]
By (GF2),
\[
H_U(p(z_*),q(z_*))
=
H_V(p(z_*),q(z_*))
=0.
\]
Since also
\[
H(p(z_*),q(z_*))=0,
\]
the target point
\[
(p(z_*),q(z_*))
\]
is singular on the reduced plane curve \(D\).

Thus every finite ramification point of the map \(E\to D\) lies over
\(\operatorname{Sing}D\).

Equivalently, after factoring through the normalization
\[
E=\mathbf A^1_z
\xrightarrow{\psi}
\widetilde D=\mathbf A^1_t
\xrightarrow{\nu}
D,
\]
every finite critical point of the polynomial \(\psi(z)\) lies over a
normalization point mapping to a singular point of \(D\).

This is tied to the actual source polynomial \(Z\), the normal ramification
\(e\), and the factor \(c=J(Z,\mathcal U)|_E\).

## 5. Smooth image curves are impossible survivors

Suppose \(D\) is smooth. Since its normalization is \(\mathbf A^1\), the
curve itself is isomorphic to \(\mathbf A^1\).

The target gradient
\[
(H_U,H_V)
\]
never vanishes simultaneously on \(D\). Equation (GF2) therefore forces both
\[
r\in\mathbf C^*,\qquad c\in\mathbf C^*.
\]

In particular \(p',q'\) have no common finite zero. Factoring through
\(E\to\widetilde D\simeq\mathbf A^1\), the polynomial \(\psi\) has
\[
\psi'(z)\in\mathbf C^*.
\]
Hence \(\psi\) is affine-linear and
\[
f_E=\deg\psi=1.
\]

Thus a smooth target image puts this missing component in the affine-line
case. At the checked classical scope, an affine-line component of the
nonproper set is excluded for a nonsingular hypothetical Keller map unless
the map is already invertible.

The proof of (GF)--(GF2) is independent of that classical final consumer.
Without importing it, the unconditional conclusion is simply:
\[
D\text{ smooth}\Longrightarrow f_E=1,\ c\in\mathbf C^*.
\]

Therefore every noninvertible survivor in this visible-transverse sector
must carry a **singular** target image curve.

## 6. Exact factorization through the target normalization

Write the normalization parametrization
\[
\nu(t)=(p_D(t),q_D(t)),
\]
and
\[
p(z)=p_D(\psi(z)),\qquad
q(z)=q_D(\psi(z)),
\]
where \(\psi\in\mathbf C[z]\) has degree \(f_E\).

Then
\[
p'=p_D'(\psi)\psi',\qquad
q'=q_D'(\psi)\psi'.
\]

Substitution into (GF) yields, wherever the displayed rational ratios are
defined,
\[
c(z)
=
\kappa\,
\frac{H_V(p_D(\psi),q_D(\psi))}
     {p_D'(\psi)\psi'}                                   \tag{6.1}
\]
and equally
\[
c(z)
=
-\kappa\,
\frac{H_U(p_D(\psi),q_D(\psi))}
     {q_D'(\psi)\psi'}.                                  \tag{6.2}
\]

The left side is a polynomial. Hence the actual source forces these rational
expressions to have no finite poles.

This is the exact divisibility condition carried by the whole polynomial
plane. We do **not** separately assert that
\[
H_V(p_D,q_D)/p_D'
\]
is always polynomial for an arbitrary rational plane curve; that stronger
conductor formula is unnecessary here.

At every zero of \(\psi'\), the numerator in (6.1)--(6.2) must vanish to
sufficient order. This recovers Section 4 and records multiplicities.

## 7. A useful one-normalization-value corollary

Let
\[
\Sigma_D:=\nu^{-1}(\operatorname{Sing}D)\subset\widetilde D=\mathbf A^1_t.
\]
Section 4 proves that every finite critical value of \(\psi\) belongs to
\(\Sigma_D\).

Suppose now that \(\Sigma_D\) consists of a SINGLE normalization point
\(t_0\). This holds, for example, when the affine singular locus consists of
one unibranch singularity. It does NOT follow merely from saying that \(D\)
has one singular target point: a node has two normalization preimages.

Under the stated single-normalization-point hypothesis, every finite critical
point of \(\psi\) maps to \(t_0\). After affine changes of \(z\) and \(t\), a
polynomial with only one finite critical value is a pure power:
\[
\boxed{
\psi(z)=\alpha(z-\beta)^{f_E}+t_0
}
\qquad (\alpha\ne0).                                     \tag{7.1}
\]

Proof. Replace \(\psi\) by \(\psi-t_0\). Every zero of \(\psi'\) is a zero
of \(\psi\). If \(\psi\) had two distinct roots, its logarithmic derivative
\[
\frac{\psi'}{\psi}
=
\sum_i\frac{m_i}{z-a_i}
\]
would have a numerator of positive degree whose zeros are not roots of
\(\psi\), producing an additional critical point with nonzero critical
value. Hence \(\psi\) has one root, proving (7.1).

Therefore in the single-singular-normalization-value sector the tangential
cover is cyclic in the boundary coordinate. For a multibranch singularity,
or several singular points, the finite critical-value set is the full set
\(\Sigma_D\) and no pure-power conclusion is asserted.

This corollary is about the tangential map \(E\to\widetilde D\), not the
normal ramification \(e_E\) and not a claim that the full finite cover
\(\pi:X\to\mathbf A^2\) is cyclic.

## 8. First remaining implications

The visible-transverse E branch now has the source-faithful data
\[
E=\mathbf A^1_z,\quad
P|_E=p(z),\quad Q|_E=q(z),
\]
\[
Z\in A\subset\mathbf C[x,y],\quad Z|_E=z,
\]
\[
e_E=k-a+\sigma,
\]
and
\[
p'c=\kappa H_V(p,q),\qquad
q'c=-\kappa H_U(p,q).
\]

A surviving noninvertible component must have singular \(D\). Its tangential
ramification is supported over those singularities and is measured exactly by
the factor \(r\) in
\[
\gcd(H_U(p,q),H_V(p,q))=r c.
\]

The next exact tasks are:

1. identify \(c\) with, or compare it sharply to, the normalization conductor
   of \(D\) at its actual source scope;
2. insert the reviewed missing-sheet/correction budget to bound the total
   degree of \(r c\);
3. in the single-singular-normalization-value branch use (7.1) to test the cyclic tangential cover
   against the normal index \(e_E=k-a+\sigma\) and the Keller volume identity;
4. handle deeper resonance, where E-GENERIC/09's first corrected residue is
   constant.

Fresh Luna obligations:

1. independently reconstruct (1.1)--(1.4) and the sign conventions in (GF);
2. verify that \(J(Z,\mathcal U)\) is valuation zero, not merely nonnegative;
3. check the GCD statement over \(\mathbf C[z]\);
4. test the smooth-image implication without importing the affine-line
   consumer into the theorem;
5. check the normalization factorization and pole-cancellation statement;
6. stress-test the single-normalization-value power-map corollary, including a nodal two-preimage mutation.

No universal regular-direction theorem, conductor equality, source-velocity
equation, or unrestricted JC2 conclusion is claimed.
