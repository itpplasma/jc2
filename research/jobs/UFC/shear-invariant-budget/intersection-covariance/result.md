# Covariance of the marked contact ledger under target shears

25 September 2026. **SCOPED SOURCE IDENTITY; the sign consumer remains open.**

## Carrier and notation

Fix one actual polynomial Keller pair \(F=(P,Q)\) on the original
\(U=\mathbb A^2\), with \(dP\wedge dQ=c\,dx\wedge dy\), and its full
normalizer. Let \(D_0\) be a horizontal finite-valued boundary divisor for
the \(P\)-pencil. At a finite critical value \(p\) of \(P|D_0\), retain the
complete fibre \(F_p=\sum_A A+\sum_Vm_VV\) and all terms in the reviewed
branchwise canonical identity. For a fixed affine component \(A\), use
\(N_A=D_0\cdot A\) and the reviewed residual \(\Gamma_A(z)\).

Both triangular maps
\[
  (P,Q)\longmapsto(P,Q+h(P)),\qquad
  (P,Q)\longmapsto(P+h(Q),Q)
\]
are legal determinant-one target automorphisms. They preserve the original
source, \(\mathbb C[P,Q]\), its fraction field and degree \(\mu\), and the
full normalizer. The divisor valuation \(D_0\), its normalizer residue and
ramification degrees \((f_0,e_0)\), and \(k_{D_0}=e_0-1\) therefore remain
fixed whenever the transformed first coordinate is nonconstant on \(D_0\).

## Exact invariance for shears that keep \(P\)

For \(Q_h=Q+h(P)\), the fibration, every fibre component, every incidence,
and the selected \(A\) are literally the same. In the relative module,
\[
                     d_{X/P}Q_h=d_{X/P}Q,
\]
so the full relative-canonical divisor is unchanged, including every
vertical coefficient. At a fibre \(P=p\), \(Q_h|_A=Q|_A+h(p)\): its
finite ramification, poles, and signed boundary orders are unchanged.
Consequently, pointwise and total residuals and the marked intersection are
invariant:
\[
 \Gamma_{A,h}(z)=\Gamma_A(z),\qquad
 \Gamma_{A,h}^{\rm tot}=\Gamma_A^{\rm tot},\qquad
 D_0\cdot A_h=D_0\cdot A.
\]
This is exact for every polynomial \(h\), including degree zero. Thus a
normalization restricted to \(Q\mapsto Q+h(P)\) cannot lower or redistribute
the fixed-\(P\) contact ledger.

## Covariance when the first coordinate changes

Put \(P_h=P+h(Q)\), \(Q_h=Q\). This changes the pencil, so an old affine
component \(A\) is not a component of the new fibre in general. On the
normalization of \(D_0\), let a branch parameter be \(t\), with
\(P(t_0)=p\), \(Q(t_0)=q\). The new branch contact at the corresponding value
\(p+h(q)\) is exactly
\[
 \operatorname{ord}_{t_0}\bigl((P-p)+(h(Q)-h(q))\bigr).
\]
This can differ from \(\operatorname{ord}_{t_0}(P-p)\) by cancellation or by
a higher order term. Thus neither \(N_A\) nor the pointwise \(\Gamma_A\)
has a same-component transformation rule under this shear: the selected
fibre, its affine components, its vertical components, and the relative
canonical coefficients must be recomputed on the new pencil.

For an actual finite-normalizer boundary, write \(p_0(t)=P|D_0\) and
\(q_0(t)=Q|D_0\) on its normalized affine line. Then the degree pair
transforms exactly as
\[
 (d_P,d_Q)\mapsto(\deg(p_0+h(q_0)),d_Q)
\]
for a first-coordinate shear, and as
\[
 (d_P,d_Q)\mapsto(d_P,\deg(q_0+h(p_0)))
\]
for a second-coordinate shear. If \(q_0\) is nonconstant and
\(\deg h\,d_Q>d_P\), then \(\deg(p_0+h(q_0))=\deg h\,d_Q\); unequal
leading degrees cannot cancel. The analogous statement holds after swapping
the coordinates when \(q_0\) is constant. Hence a coordinate degree and the
per-fibre contact budget can grow without changing \(\mu,e_0,f_0,k_{D_0}\).

One exact orbit invariant is the subalgebra
\[
                    R_{D_0}=\mathbb C[p_0(t),q_0(t)]\subseteq\mathbb C[t],
\]
and therefore its pole-order semigroup
\(\{\deg r(t):0\ne r\in R_{D_0}\text{ nonconstant}\}\). A target
automorphism changes the displayed generators but not this subalgebra.
Likewise, the minimum of \(\deg u(p_0,q_0)\) over first coordinates \(u\)
of determinant-one target automorphisms that are nonconstant on \(D_0\) is
well-defined by well-ordering and invariant on the target orbit. No bound on
that minimum in terms of \(\mu\) is proved.

Whenever \(D_0\) remains horizontal for \(P_h\), each new affine component
\(A'\) of a \(P_h\)-fibre has the complete covariant aggregate
\[
                 \Gamma_{A'}^{\rm tot}+k_{D_0}(D_0\cdot A')
                         =2g(A')-2,
\]
provided every actual vertical coefficient is retained. This is the only
component aggregate identified here; it is not a pointwise sign or a bound
on \(D_0\cdot A'\). At target-point-centred vertical divisors the corrected
local coefficients are \(c_V=m+n-1+\epsilon^{\rm fin}\) over finite
target points and \(c_V=m-n-1+\epsilon^\infty\) over \((p,\infty)\).
In particular, this note does not use the superseded \(c_V=0\) claim for a
finite nonconstant residue.

## Consequence for the UFC_SIGN task

The actual-source carrier adds a distinction absent from a degree-only
budget: fixed-\(P\) shears preserve the entire selected contact ledger, while
first-coordinate shears preserve intrinsic normalizer ramification but
change the projection and its contact distribution. The consumer remains
`UFC_SIGN`: exclude or realize positive gradient-ideal order on a target-polar
divisor. To get that sign, one must prove that the orbit-invariant data (or a
minimum of the transformed projection degrees) controls a complete
pointwise/vertical residual, not just its Euler aggregate.

**First meaningful checkpoint.** For a source-admitted strong common
dicritical, compute the orbit-invariant boundary subalgebra and determine
whether its pole-order semigroup or the minimum coordinate degree controls
the finite and polar terms of the complete \(\Gamma_{A'}\) ledger, including
all point-centred vertical excesses. The closest reviewed controls establish
\(k_{D_0}=e_0-1\le\mu-1\), the aggregate identity, and the failure of a
\(\mu\)-only bound on unnormalized total contact; they do not supply this
bridge.

## Checks and limits

- For \(Q+h(P)\), the source wedge and relative differential are literally
  unchanged; this verifies every claimed fixed-fibre invariant.
- For \(P+h(Q)\), the displayed branch order is the definition of local
  intersection with the new fibre; the degree-growth statement uses strict
  inequality of polynomial degrees, so no leading-term cancellation is
  possible.
- No finite search or computational check was needed. The canonical
  aggregate uses the corrected vertical coefficient convention above and
  remains conditional on the reviewed LC/BTR adapter.
- No sign theorem, source realization, positive-order exclusion, or JC2
  conclusion is claimed. Independent review is pending.
