# The innermost cable lift at every depth

23 September 2026. **AUTHOR-PROOF / conditional source application.**
The conditions below are explicit. This is not a new source-admission
result and is not an exclusion of all of R6.

## 1. The original source is kept fixed

Use the literal smooth one-prime residue-one source/cap contract already
spelled out in `w7r3-r6a-cap-si-scope-audit/proof.md` and its review, frozen
at `1a5f2e1be86ea01ae17d5fbd68f51a48a1358064`. In particular the actual
normalizer/corner, with all original markings, supplies

    Q=u^(-N),  P=u^(-M)(A(u)+u^k w^e),
    k=e b+M+N-1,       e>=1,
    Mbar^2=-b,         m_M=h_0,
    lambda=d_0-b h_0.

Here h_0 is the positive w-circle and d_0 the positive u-circle. The symbol
d_0 in this local torus basis is unrelated to the gcd sequence in proof.md.
To avoid that collision below call the basis element d_base instead.
The actual end is primitive and has g>=1 characteristic steps. Put
J=j_g, the LAST characteristic exponent, not the first one.

The all-depth isotopy in proof.md fixes the end parameter and eta marking.
It therefore identifies the actual innermost target cable fibre as

    h_C=h_eta-J m.

The existing literal corner map eta=u^k w^e gives

    pi_*(h_0)=e m,
    pi_*(d_base)=-h_eta+k m.

The minus sign occurs because positive u-direction is opposite to positive
orientation of the end knot (the affine parameter is 1/u).

## 2. Solve the integral lifting problem instead of assuming a closed lift

A lift of L turns of h_C has class x h_0+y d_base only if

    -y=L,        e x+k y=-L J.

Equivalently y=-L and e x=L(k-J). Its least positive possible L is therefore

    L_* = e/gcd(e,k-J).

Define

    B_g=M+N-1-J,       gamma=gcd(e,B_g)>0.

Since k-J=e b+B_g, gamma=gcd(e,k-J). In the ACTUAL source normal-frame
basis (m_M,lambda), the primitive lifted fibre has slope

    h_*=(B_g/gamma)m_M-(e/gamma)lambda.                 (S)

Indeed x h_0-L_*d_base=(x-L_*b)m_M-L_*lambda, and
x-L_*b=B_g/gamma. This calculation permits B_g=0 or either sign and
permits e=1. If B_g=0 it yields h_*=-lambda and L_*=1. No absolute-value
replacement of the signed numerator is made.

There is no step asserting global centrality or trivial one-turn monodromy.
For example e=5,B_g=7 gives L_*=5, not one. The finite exact checker solves
the lattice equations by enumerating the first closed lift independently
of the gcd formula.

## 3. What has been removed, and what has not

The two-pair predecessor obtains the identical formula with J=j_1. That
formula now applies to the innermost cable piece at EVERY finite depth,
using J=j_g and the marked companion from the recursion. The target
companion is an iterated cable when g>1. Its gluing to the remaining end
must remain in the problem; it is not replaced by a torus-knot exterior.

Thus the unconstructed deeper marked end and its local lifting degree can
be removed as separate prerequisites, subject to independent review of
proof.md and this conditional application. This is genuine finite recursion
on an auxiliary geometric description, preserving the original carrier.

Still required for an unrestricted R6 exclusion:
- produce the literal source/cap contract where SP1/SP3 are not known;
- analyze the SAME cover on the complete iterated end, with the actual
  companion-edge identifications and the finite-distance source data;
- prove the global obstruction in the surviving nonzero-B branch.

In particular the old companion-B0 or nonzero-edge consumer may have an
additional torus-companion or positivity hypothesis. It must not be applied
to an arbitrary iterated companion without a new proof of that extension.
The equations (S) alone exclude no admissible source. R5 and R7 are not
closed by this packet.
