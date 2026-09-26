# Same-source content roots against the delta-one ODE shapes

26 September 2026. **Scoped narrowing only.** This couples the content-fibre
orders and the reviewed ODE roots on one unchanged source pair in the q=1,
selected-carrier, strict delta-one branch, retaining the source condition
\(\mathfrak g=\gcd(d,M)\ge3\), where \(M=\deg_s r\). It gives the exact
intersection of the source root divisibilities with the ODE shape list and
checks both content-fibre endpoints. It does not solve or exclude the full
nonzero-J polynomial system.

## One-array setup and root correspondence

Assume the same \(P,Q\in I\) have \(J(P,Q)=\kappa\ne0\),
\(p=dh, q=dk\), \(h,k\ge2\), \(\gcd(h,k)=1\), and the strict delta-one
power identity, all its coefficient rows, the complete Jacobian identity,
and every literal membership row. Let \(r\) be the common leading source
polynomial, \(M=\deg r\le3d\), and let \(S\) be the nonzero polynomial in
the reviewed forced ODE
\[
2S Z'+S'Z=\eta,\qquad \eta\ne0.
\]
The reviewed order-zero identity fixes the root support of \(S\) to that of
\(r\). At each shared root \(a_i\), write
\[
m_i=\operatorname{ord}_{a_i}(r),\qquad
\nu_i=\operatorname{ord}_{a_i}(S).
\]
The selected-carrier source calculation imposes, root by root,
\[
d\nu_i=2m_i.
\]
Thus \(N=\deg S=\sum_i\nu_i=2M/d\). These are multiplicities of the
same pair's leading arrays, not independently chosen profile controls.

The exact strict-delta-one ODE classification permits no root of multiplicity
2. Its positive-degree possibilities are \([1]\) in degree 1 and, in degrees
3 through 6, \([3]\), \([4]\) or \([3,1]\), \([5]\), and
\([6]\), \([5,1]\), \([3,3]\), or \([4,1,1]\). The last shape has its two
simple roots symmetric about the multiplicity-four root. Degree 2 has no
rational solution; degree 0 has no roots.

Combining these shapes with \(\mathfrak g=\gcd(d,M)\ge3\) gives:

| parity of \(d\) | source/shape restriction on the same \(S\) |
|---|---|
| odd | \(M=dN/2\) integral forces \(N\) even, and each \(\nu_i\) is even. Hence the only nonconstant ODE shapes are \([4]\) and \([6]\), with a single root. Here \(\mathfrak g=d\), so the source restriction requires \(d\ge3\). |
| even | \(\mathfrak g=d\) when \(N\) is even and \(d/2\) when \(N\) is odd. Therefore \(d\ge4\) for even \(N\), and \(d\ge6\) for odd \(N\). All listed ODE shapes of degrees 1 and 3–6 remain arithmetically possible at those thresholds, subject to their shared root-position conditions. |

The constant \(S\) case has no root and hence no content root. In the odd-d
case, any content root must be the unique root of \(S\). In the even-d
case, it must be one of the roots in that one listed shape; the \([4,1,1]\)
position relation remains in force.

## Both content-fibre endpoints on the same coefficients

Let \(a_i\) be a root that is actually a content root. The squarefree-content
calculation says exactly one output vanishes on that fibre. It also gives
\(d\mid2m_i\) and \(2m_i/d\ge2\), which are precisely
\(d\nu_i=2m_i\) and \(\nu_i\ge2\). The latter adds no new ODE shape
exclusion: the ODE list already has no multiplicity-two root.

For a P-zero fibre, the full-array specialization is
\(A(a_i,z)=0\), \(A_s(a_i,z)=(\kappa/c)z^p\),
\(\Xi(a_i,z)=0\), and \(\Xi_s(a_i,z)=h\kappa z\), where
\(Q(a_i,t)=ct+e\), \(c\ne0\). The same-array Wronskian coefficient
identity gives, at a regular ODE root \(\nu_i=1\),
\[
\operatorname{ord}_{a_i} A_1=\operatorname{ord}_{a_i} A_0
   =hm_i=p/2.
\]
At a multiple ODE root (the allowed multiplicities are at least 3), it gives
\[
\operatorname{ord}_{a_i} A_1
 =\nu_i(p/2-1)+1. \tag{*}
\]
The fibre derivative requires this order to be at least 2. In the present
\(\mathfrak g\ge3\) stratum, \(d\ge3\) and hence \(p=dh\ge6\).
For a regular root, \(d\) is even and \(p/2\ge3\); for a multiple root,
(*) is at least 2. Therefore this local condition is compatible at every
ODE-allowed root that could be a P-zero content fibre.

For a Q-zero fibre the exact symmetric specialization is
\(B(a_i,z)=0\), \(B_s(a_i,z)=-(\kappa/c)z^q\),
\(\Xi(a_i,z)=0\), and \(\Xi_s(a_i,z)=k\kappa z\), where
\(P(a_i,t)=ct+e\), \(c\ne0\). It yields
\[
\operatorname{ord}_{a_i} B_1=qm_i=q/2\quad(\nu_i=1),\qquad
\operatorname{ord}_{a_i} B_1=\nu_i(q/2-1)+1\quad(\nu_i>1).
\]
Since \(q=dk\ge6\), these orders also meet the required lower bound 2.
Both endpoints have therefore been tested against the same ODE roots and
source multiplicities; neither supplies a further local contradiction here.

## Exact boundary and next falsifier

This calculation retains one \(P,Q\), its exact nonzero Jacobian, the full
power and Jacobian coefficient systems, and every \(I\)-membership row. The
membership conditions still constrain the global polynomials \(A_1,B_1\)
and all later coefficients; matching the displayed local orders does not
satisfy those rows by itself. In particular, the order check must not be read
as combining a content-fibre control with an unrelated ODE survivor.

The next discriminator is the full same-array system at an allowed root shape
and marked content root: either prove that the complete power, all Jacobian,
and all literal membership rows cannot coexist with the relevant endpoint
specialization, or exhibit a full polynomial pair satisfying them with
\(\kappa\ne0\), \(\mathfrak g\ge3\), and a content root. A finite coefficient
prefix is only a control and is not a witness pair. No source admission,
chart transfer, literal target integrality, W16, or JC2 conclusion follows.
