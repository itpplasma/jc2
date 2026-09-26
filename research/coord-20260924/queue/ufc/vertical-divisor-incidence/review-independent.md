# Independent audit: vertical divisor incidence

**VERDICT: PASS WITH SCOPE** for the corrected local theorem at result SHA256
`525e82932107909467ee89b3967312dbf5668aa83a3f357b1a0e72674c1e8b37`.
This replaces my earlier report, which described the superseded 212-line
version (SHA256 `87537f8a9457452766e995bc31dd0aa8ba68d64557dc11d111b1bd92ab56d87d`).

## Freeze and reviewed scope

The corrected packet's `freeze.json` records base commit
`608cbe36ec7d0fa6b5958ff065f3b2368058a3eb`, the result hash above, and patch
SHA256 `af13f67e1b498f88060e2ffae12d2272ace59eba4c7bee1e1c8c1b11e96802fe`.
The base exists; result, patch, and frozen inputs match. I reviewed the local
canonical coefficient and excess formulas, the complete incidence identity,
and both identity-source infinity controls plus the added multiplicity-two
control.

## Local coefficient and incidence identity

For η as a section of
\(\omega_{X/P}=\omega_X\otimes f^*\omega_{\mathbb P^1}^{-1}\), the base
frame \(dP_{\rm base}\) is nonvanishing at finite \(p\). Thus
\(\eta=(dP\wedge dQ)\otimes(dP_{\rm base})^{-1}\), and
\(c_V=\operatorname{ord}_V(dP\wedge dQ)\). The order \(m-1\) of the
pulled-back one-form \(dP\) is not subtracted from this canonical-line
coefficient. Expanding at \(P-p=s^m a\), the point formulas are
\[
c_V=m+n-1+\epsilon_V^{\rm fin},\qquad
c_V=m-n-1+\epsilon_V^\infty.
\]
The finite nonconstant-residue case gives \(c_V=m-1\).

Intersecting the complete LC divisor with \(V\), applying adjunction, and
using \(F_p\cdot V=0\) gives the stated identity
\[
m_V(H_V+R_V-2p_a(V)+2)=(1+c_V)\Theta_V.
\]
Its substitutions in (5) have factors \(m+n+\epsilon_V^{\rm fin}\) and
\(m-n+\epsilon_V^\infty\). These yield a nonnegative complete residual at
a finite target point and no forced sign at \((p,\infty)\).

## Identity-source controls

The added chart \(t=s^2u,\ w=s\) has \(m=2,n=1,\epsilon^\infty=0\) and
\(dP\wedge dQ\) a unit, so \(c_{V_2}=0\). For the full fibre
\(A+V_1+2V_2\), the LC/VS sides on \(A,V_1,V_2\) are respectively
\((0,0),(0,0),(-1,-1)\). The fibre relations are
\(-2+2=0\), \(-2+2=0\), and \(2(-1)+1+1=0\). At \(A\cap V_2\),
the BTR correction \((c_{V_2}-m_{V_2})I=(0-2)\) matches the signed
order \(-2\) of \(d(Q|_A)\); multiplicity-weighted RH-P totals \(-2\).

The generic exceptional chain has \(c_{V_j}=j-2\); its displayed VS and
fibre relations hold, and its affine branch correction and weighted RH-P
total are both \(-2\). The alternate \(t=r,w=r^2v\) blowup has
\((m,n,\epsilon^\infty,c)=(1,2,0,-2)\); its component equations, fibre
relations, and negative residual check hold. Together these controls show
model dependence and that no infinity-point sign follows from LC, VS, the
fibre relation, and RH-P. They have no finite-valued horizontal \(D_0\), so
they give no UFC_SIGN counterexample or bound.

## Separate upstream limitation

The exact upstream result is
`research/coord-20260924/queue/ufc/global-residual-bound/result.md`, frozen
at SHA256 `cc786eb84af376a11ab2c6b56f50f3fd375d6730e03f4ab92ba95f0318f0eb76`
and base `9cb0cf676775211a0059017a3c33ab6022ecb489`. Its assertion at lines
86–92 that \(c_V=0\) for a finite, nonconstant \(Q|_V\) subtracts the
vanishing order of the pulled-back form \(dP\). In a local model
\(P-p=u^r\), \(Q=q(t)+O(u)\), the class \(dQ=q'(t)dt\) in the
torsion-free relative differentials has order zero, but its image in the
relative-dualizing line has coefficient \(r u^{r-1}\) in the frame
\((du\wedge dt)\otimes(dP_{\rm base})^{-1}\). Hence the LC coefficient is
\(c_V=r-1\), not zero unless \(r=1\). The BTR correction at \(A\cap V\)
is then \(c_V-m_V=-1\), where \(m_V=r\).

This is a conditional coefficient error; the identity control above is at
\((p,\infty)\), not a finite nonconstant-residue vertical divisor. The
upstream BTR, \(R\)-A, and \(B\)-A aggregate algebra survives when it retains
the true canonical \(c_V\) as an uncontrolled term. The horizontal
normalizer cap \(k_{D_0}=e_0-1\le\mu-1\) is separate and unaffected. The
existing upstream review is provenance, not a valid independent check of
this \(c_V=0\) subclaim.

No actual finite-Q vertical example, pointwise residual bound, sign theorem,
positive-order \(D_0\) example, or JC2 result is established. No result,
proof graph, PLAN, or status file was edited.
