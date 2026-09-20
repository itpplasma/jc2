# E-GENERIC 12: conductor pullback identity and exact singularity length

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-5.6 Sol. Novelty: **NOVELTY-UNRESOLVED**.
No CAS, repository gate, Lean run, or independent review is asserted.

This continues the visible-transverse branch of E-GENERIC/08--11.
Pre-write main: \`34f558c8cebfa23686dc34422cb7aed25b4bd343\`.
The scope correction to E-GENERIC/11 was committed before this note.

## 0. Exact result

Retain the source-faithful situation of E-GENERIC/11. Thus

\[
E=\mathbf A^1_z,\qquad
P|_E=p(z),\quad Q|_E=q(z),
\]
and the target image \(D=\pi(E)\) has reduced irreducible equation
\[
H(U,V)=0.
\]

Let
\[
\nu:\widetilde D=\mathbf A^1_t\to D
\]
be the normalization, written
\[
\nu(t)=(p_D(t),q_D(t)).
\]
Factor the tangential map as
\[
p(z)=p_D(\psi(z)),\qquad
q(z)=q_D(\psi(z)),
\]
where
\[
\psi\in\mathbf C[z],\qquad \deg\psi=f_E.
\]

Let
\[
A_D=\mathbf C[p_D(t),q_D(t)]
\simeq\mathbf C[U,V]/(H),\qquad
B_D=\mathbf C[t].
\]
Let
\[
\mathfrak c_D
=
\{b\in B_D:bB_D\subset A_D\}
\]
be the conductor, and choose its monic generator
\[
\mathfrak c_D=h_D(t)\mathbf C[t].
\]

**Theorem CF (plane-curve conductor differential formula).**
There is a scalar \(\lambda\in\mathbf C^*\) such that
\[
\boxed{
H_V(p_D,q_D)=\lambda h_D\,p_D',
\qquad
-H_U(p_D,q_D)=\lambda h_D\,q_D'.
}                                                        \tag{CF}
\]

Put
\[
\delta_D:=\dim_{\mathbf C}(B_D/A_D),
\]
the total affine normalization defect of \(D\). Then
\[
\boxed{\deg h_D=2\delta_D.}                              \tag{CL}
\]

Now let \(c(z)\) be the source boundary-Jacobian factor of E-GENERIC/11:
\[
p'c=\kappa H_V(p,q),\qquad
q'c=-\kappa H_U(p,q).
\]

**Theorem CP (conductor pullback identity).**
There is \(\Lambda\in\mathbf C^*\) such that
\[
\boxed{
\psi'(z)c(z)=\Lambda\,h_D(\psi(z)).
}                                                        \tag{CP}
\]

Consequently, as effective finite divisors on \(\mathbf A^1_z\),
\[
\boxed{
\operatorname{div}_0(\psi')
+
\operatorname{div}_0(c)
=
\psi^*\operatorname{div}_0(h_D).
}                                                        \tag{CPD}
\]

Thus the pulled-back conductor defect splits **exactly** into

* tangential ramification of \(E\to\widetilde D\), and
* the source boundary-Jacobian defect \(c\).

Taking degrees gives
\[
\boxed{
\deg c
=
2f_E\delta_D-f_E+1
=
f_E(2\delta_D-1)+1.
}                                                        \tag{DEG}
\]

In particular, a singular target image (\(\delta_D\ge1\)) satisfies
\[
\deg c\ge f_E+1.
\]

This converts the qualitative statement “the target image must be singular”
into an exact finite length carried by a literal source-polynomial Jacobian.

## 1. Dualizing module of the plane curve

The affine plane curve ring
\[
A_D=\mathbf C[U,V]/(H)
\]
is a one-dimensional hypersurface, hence Gorenstein.

Its dualizing module is free of rank one. In the common function field
\(\mathbf C(t)\), choose the Poincare-residue generator
\[
\eta
=
\frac{dU}{H_V}
=
-\frac{dV}{H_U}.                                        \tag{1.1}
\]

For completeness, this is the usual hypersurface Ext calculation:
resolve \(A_D\) over \(\mathbf C[U,V]\) by multiplication by \(H\).
The resulting
\[
\operatorname{Ext}^1_{\mathbf C[U,V]}
(A_D,\mathbf C[U,V]\,dU\wedge dV)
\]
is free of rank one over \(A_D\), and on the smooth locus its residue is
exactly (1.1). Equality over the function field extends the generator across
the Gorenstein curve.

Pulling (1.1) to the normalization gives
\[
\eta
=
\frac{p_D'(t)}{H_V(p_D,q_D)}\,dt.                        \tag{1.2}
\]

The polynomial \(p_D\) is nonconstant in the E coordinates because the target
image is finite over the selected \(P\)-coordinate. Hence the displayed
rational function is well-defined in the common function field.

## 2. Finite duality identifies the conductor

For the finite birational normalization
\[
A_D\subset B_D=\mathbf C[t],
\]
finite duality gives
\[
\omega_{B_D}
\simeq
\operatorname{Hom}_{A_D}(B_D,\omega_{A_D}).              \tag{2.1}
\]

Both sides are naturally rank-one submodules of the rational differential
space \(\mathbf C(t)\,dt\). Since
\[
\omega_{B_D}=B_D\,dt,
\qquad
\omega_{A_D}=A_D\,\eta,
\]
we only need to identify
\[
\operatorname{Hom}_{A_D}(B_D,A_D).
\]

Tensor an \(A_D\)-linear homomorphism
\[
\varphi:B_D\to A_D
\]
with the common fraction field. It becomes multiplication by one rational
function \(\xi\in\mathbf C(t)\). The condition that \(\varphi(B_D)\subset A_D\)
is precisely
\[
\xi B_D\subset A_D.
\]
Therefore
\[
\operatorname{Hom}_{A_D}(B_D,A_D)
=
\mathfrak c_D
=
h_D B_D.                                                 \tag{2.2}
\]

Combining (2.1)--(2.2),
\[
B_D\,dt
=
h_D B_D\,\eta
\]
inside rational differentials, up to the harmless scalar ambiguity in the
choice of a global dualizing generator.

Using (1.2), the ratio
\[
h_D\frac{p_D'}{H_V(p_D,q_D)}
\]
must therefore be a unit of \(B_D=\mathbf C[t]\), hence a nonzero constant.
This proves
\[
H_V(p_D,q_D)=\lambda h_D p_D'
\]
for some \(\lambda\in\mathbf C^*\).

Differentiate
\[
H(p_D(t),q_D(t))=0:
\]
\[
H_U(p_D,q_D)p_D'
+
H_V(p_D,q_D)q_D'=0.
\]
Substituting the first identity and cancelling the nonzero polynomial \(p_D'\)
in the fraction field gives
\[
-H_U(p_D,q_D)=\lambda h_D q_D'.
\]

This proves Theorem CF, including the case where \(q_D'\) has isolated or
identical zeros. No division by \(q_D'\) is required.

## 3. Conductor length for a plane Gorenstein curve

The quotient
\[
B_D/A_D
\]
has finite length: normalization is an isomorphism away from the finitely many
affine singular points of \(D\).

Localize at one singular point. The local plane curve ring \(A\) is
one-dimensional Gorenstein and its semilocal normalization \(B\) is a finite
torsion-free \(A\)-module. Let \(\mathfrak c\) be the local conductor.

Apply \(\operatorname{Hom}_A(-,A)\) to
\[
0\to A\to B\to B/A\to0.
\]
Because \(B\) is maximal Cohen--Macaulay over the one-dimensional Gorenstein
ring \(A\),
\[
\operatorname{Ext}^1_A(B,A)=0.
\]
Using
\[
\operatorname{Hom}_A(B,A)=\mathfrak c,
\]
we obtain
\[
A/\mathfrak c
\simeq
\operatorname{Ext}^1_A(B/A,A).                          \tag{3.1}
\]

One-dimensional local duality for the finite-length module \(B/A\) preserves
length:
\[
\operatorname{length}(A/\mathfrak c)
=
\operatorname{length}(B/A).                             \tag{3.2}
\]

The exact sequence
\[
0\to A/\mathfrak c
\to B/\mathfrak c
\to B/A
\to0
\]
therefore gives
\[
\operatorname{length}(B/\mathfrak c)
=
2\,\operatorname{length}(B/A).                          \tag{3.3}
\]

Summing over all affine singular points yields
\[
\operatorname{length}_{\mathbf C}(B_D/h_D B_D)
=
2\dim_{\mathbf C}(B_D/A_D)
=
2\delta_D.
\]
For a monic polynomial \(h_D\),
\[
\operatorname{length}_{\mathbf C}
\mathbf C[t]/(h_D)
=
\deg h_D.
\]
This proves (CL).

The argument uses only the Gorenstein property of a plane curve and finite
normalization. It does not identify \(\delta_D\) with any source boundary
correction \(b_j(t)\).

## 4. Pull back the conductor to the actual missing component

E-GENERIC/11 gives
\[
p'(z)c(z)=\kappa H_V(p(z),q(z)).
\]
Using
\[
p=p_D\circ\psi,\qquad q=q_D\circ\psi,
\]
the left side is
\[
p_D'(\psi)\psi' c.
\]
The conductor formula gives
\[
H_V(p,q)
=
\lambda h_D(\psi)p_D'(\psi).
\]
Therefore
\[
p_D'(\psi)\psi'c
=
\kappa\lambda h_D(\psi)p_D'(\psi).
\]

Cancel the nonzero rational function \(p_D'(\psi)\). Since both remaining
sides are polynomials,
\[
\psi'(z)c(z)
=
\Lambda h_D(\psi(z)),
\qquad
\Lambda=\kappa\lambda\in\mathbf C^*.
\]
This proves (CP).

Taking finite zero divisors gives (CPD). No contribution at infinity is hidden
there: (CPD) is explicitly the divisor identity on the affine line
\(\mathbf A^1_z\). Its degree form records the corresponding infinity orders
through ordinary polynomial degree.

## 5. Degree consequences

Let
\[
f=f_E=\deg\psi.
\]
Characteristic zero gives
\[
\deg\psi'=f-1.
\]
The conductor formula gives
\[
\deg h_D=2\delta_D.
\]
Hence
\[
\deg h_D(\psi)=2f\delta_D.
\]

Taking degrees in (CP),
\[
(f-1)+\deg c
=
2f\delta_D,
\]
so
\[
\deg c
=
2f\delta_D-f+1
=
f(2\delta_D-1)+1.
\]

If \(D\) is normal, then \(\delta_D=0\). The degree identity forces
\[
f=1,\qquad \deg c=0,
\]
recovering the smooth-image conclusion of E-GENERIC/11.

If \(D\) is singular, then \(\delta_D\ge1\), so
\[
\deg c\ge f+1.
\]

Thus every singular visible-transverse survivor carries a nonconstant source
polynomial
\[
J(Z,H(P,Q))
\]
whose boundary restriction has degree at least \(f_E+1\).

## 6. Exact distribution of singularity complexity

Write
\[
h_D(t)=\prod_{\xi}(t-\xi)^{\gamma_\xi}.
\]
The points \(\xi\) are precisely the normalization points lying above affine
singularities where the conductor is nontrivial.

Equation (CPD) says that for every \(z_0\),
\[
\operatorname{ord}_{z_0}\psi'
+
\operatorname{ord}_{z_0}c
=
\gamma_{\psi(z_0)}
\operatorname{ord}_{z_0}(\psi-\psi(z_0))
\]
when \(h_D(\psi(z_0))=0\), and both sides are zero away from the conductor
support.

So the finite singularity budget is not merely support-theoretic. At each
preimage it divides exactly between:

* tangential ramification multiplicity of \(\psi\);
* residual source boundary-Jacobian multiplicity of \(c\).

Summed over the whole missing line,
\[
(f-1)+\deg c
=
2f\delta_D.
\]

This is a finite all-degree equality and needs no local Puiseux truncation.

## 7. Controls

### Cusp

Take
\[
p_D=t^2,\qquad q_D=t^3,\qquad
H=V^2-U^3.
\]
Then
\[
H_V=2t^3,\quad p_D'=2t,
\]
so
\[
h_D=t^2
\]
up to scalar. The affine defect is
\[
\delta_D=1,\qquad \deg h_D=2.
\]

For a tangential cover \(\psi=z^f\),
\[
h_D(\psi)=z^{2f},\qquad
\psi'=f z^{f-1},
\]
and (CP) forces
\[
c\sim z^{f+1},
\]
exactly agreeing with
\[
\deg c=f+1.
\]

### Node-type polynomial normalization

For
\[
p_D=t^2-1,\qquad
q_D=t(t^2-1),
\]
one has
\[
H=V^2-U^2(U+1).
\]
The two normalization points \(t=\pm1\) lie over the node. The conductor is
generated by
\[
h_D=t^2-1,
\]
again of degree two and \(\delta_D=1\).

This control is the reason E-GENERIC/11 was repaired: one singular target
point can have TWO normalization points. The conductor formula retains both
factors and makes no one-critical-value simplification.

## 8. Relation to the reviewed boundary budget

The reviewed global boundary identity is
\[
\mu
=
1+\sum_j e_j f_j+\sum_{j,t} b_j(t).
\]

For the present component the two generic sheet indices remain
\[
e_E,\qquad f_E.
\]
The new conductor number
\[
2\delta_D
\]
is a different invariant. It measures affine singularity/normalization defect
of the target image and is not silently identified with
\[
\sum_t b_E(t).
\]

What is now available for a future joint inequality is the exact source
factorization
\[
\psi'c=h_D\circ\psi
\]
together with
\[
e_E=k-a+\sigma
\]
and the global sheet cost
\[
e_E f_E.
\]

Any further step must prove an actual relation between conductor multiplicity,
the exceptional local lengths \(b_E(t)\), or the pole order at the unique
boundary point at infinity. This note does not invent such a relation.

## 9. First remaining implications

In the one-integral-direction, first-visible-transverse branch, the unresolved
data are now finite:

\[
(e_E,f_E,\delta_D),
\qquad
\psi'(z)c(z)=\Lambda h_D(\psi(z)),
\]
\[
\deg c=f_E(2\delta_D-1)+1.
\]

A surviving noninvertible component has
\[
\delta_D\ge1.
\]

The next exact targets are:

1. compare the conductor divisor \(h_D\) to the reviewed exceptional correction
   lengths \(b_E(t)\) on the SAME normalization record;
2. use the unique point at infinity of \(D^\nu\simeq\mathbf A^1\) to compute
   the missing infinity contribution to the conductor/source Jacobian factor;
3. combine that with
   \[
   \mu=1+\sum e_jf_j+\sum b_j(t)
   \]
   to seek a strict sheet-budget contradiction;
4. separately continue the deeper-resonance sector and the both-polar
   no-regular-direction sector.

Fresh Luna obligations:

1. reconstruct the hypersurface dualizing generator and finite-duality
   identification of the conductor;
2. verify the Gorenstein length equality \(\deg h_D=2\delta_D\), including
   multibranch singularities;
3. check every scalar/sign in (CF) and cancellation in (CP);
4. replay the cusp and nodal controls;
5. verify that no equality with the \(b_j(t)\) correction has been assumed;
6. test the formulas on a plane curve with two distinct affine singularities.

No universal regular-direction theorem, conductor/correction inequality,
source-velocity theorem, or unrestricted JC2 conclusion is claimed.
