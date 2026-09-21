# E8 ribbon producer: finite-carrier correction

Date: 2026-09-21. Mode: **REPAIR / PROVE**. Minimal corrected packet requiring
fresh scope confirmation.

This packet preserves and imports the combinatorial ribbon and word producer

`sol-e8-ribbon-producer.md`, SHA-256
`d79f34e40d84044d1baec18bec350f92bda6413123114f91c0acfa2183da207f`,

and its immutable exact checker

`sol-e8-ribbon-check.py`, SHA-256
`a98bb1c0f4b9ff0669b3680a4a2b5cf7618d25d2a0112f6d29fc7e81c2cc2cee`.

Sections 1--3 and 5 of the original packet are unchanged. This packet
replaces only section 4. It implements the independent repairs in
`luna-review-e8-ribbon-support.md` and
`luna-review-e8-carrier-repair.md` (SHA-256
`ae9e581249fcea6a7d18c5ddabaf027465cb65ed28325d3fc23001de519b22ae`).
No checker change is needed because the reviewed word identities were correct.

## Corrected finite-action theorem

Let \(\Omega\) be finite with
\[
 \mu=|\Omega|>1.                                         \tag{1}
\]
Suppose the ten displayed generators
\[
 s,t,Z,A,D,F,P,B,C,E
\]
act transitively on \(\Omega\). Assume the eight literal same-frame pairs
\[
(s,Z^{-1}s),(s,A^{-1}s),(s,D^{-1}s),(s,F^{-1}s),
\quad(t,P^{-1}t),(t,B^{-1}t),(t,C^{-1}t),(t,E^{-1}t)    \tag{2}
\]
have disjoint moved supports and conjugate entries. Assume the automorphism
words (3.1)--(3.2) of the frozen producer in this same frame.

Then
\[
 |\operatorname{Supp}(s)|=|\operatorname{Supp}(t)|=mu/2. \tag{3}
\]

### Proof

For a node letter \(Q\) of the same colour as a base letter \(r\), put
\(c_Q=Q^{-1}r\). Since \(r,c_Q\) have disjoint supports and are conjugate,
\[
 \operatorname{Supp}(Q)
 =\operatorname{Supp}(r)\sqcup\operatorname{Supp}(c_Q). \tag{4}
\]
The literal leaf identities are
\[
 S(P)=ZP,\qquad T(A)=BA,qquad T(F)=EF.                 \tag{5}
\]
The reviewed leaf argument applied to the leaves \(P,A,F\), which include
both colours, gives
\[
 u:=|\operatorname{Supp}(s)|=|\operatorname{Supp}(t)|. \tag{6}
\]
Equation (4) then says that **every node carrier has cardinality \(2u\)**,
while only the three **leaf carriers** are initially known to contain both
base supports. We do not assume that containment for internal carriers.

Write \(E_Q=\operatorname{Supp}(Q)\). Begin with the \(F\)-leaf carrier.
It contains the supports of \(s,t,F\). From the exact identities
\[
 E=T(F)F^{-1},\qquad
 D=S(E)FE^{-1},\qquad
 C=T(D)ED^{-1},                                         \tag{7}
\]
the letters \(E,D,C\) are all supported in \(E_F\). Here conjugation by
\(s\) or \(t\) preserves \(E_F\), because both base supports lie in this
leaf carrier.

The long-arm word identity is
\[
 S(C)DC^{-1}=DFZF^{-1}D^{-1}.                          \tag{8}
\]
Solving it gives
\[
 Z=F^{-1}D^{-1}S(C)DC^{-1}DF,                          \tag{9}
\]
so \(Z\) is supported in \(E_F\). Since \(|E_Z|=|E_F|=2u\),
\[
 E_Z=E_F.                                               \tag{10}
\]
Moreover \(D,F\) preserve this common set, and therefore the right side of
(8), being the \(DF\)-conjugate of \(Z\), has support exactly \(E_F\).

The \(P\)-leaf identity in (5) gives
\[
 Z=S(P)P^{-1},
\]
so \(E_Z\subseteq E_P\). Equal node-carrier cardinalities imply
\[
 E_P=E_F.                                               \tag{11}
\]

For the remaining leaf,
\[
 B=T(A)A^{-1}
\]
is supported in \(E_A\). Exact free reduction of the frozen word for
\(S(B)\) gives
\[
 A^{-1}S(B)AB^{-1}A=DFZF^{-1}D^{-1}.                  \tag{12}
\]
The left side is supported in \(E_A\), since this leaf carrier contains the
supports of \(s,t,A\), and now also \(B\). The right side has support exactly
\(E_F\) by (8)--(10). Hence \(E_F\subseteq E_A\), and equal cardinalities
give
\[
 E_A=E_F.                                               \tag{13}
\]

Equations (7), (10)--(13) show that all eight node letters and both base
letters are supported in the common set \(E_F\). If \(u=0\), (4) makes all
ten generators trivial, contradicting transitivity because \(\mu>1\).
Thus \(E_F\ne\varnothing\). Its complement is fixed pointwise by every
generator, so transitivity forces
\[
 E_F=\Omega.
\]
Finally \(\mu=|E_F|=2u\), which is (3). \(\square\)

## Scope confirmation

**REPAIRED POINTS.** The theorem now explicitly assumes \(\mu=|\Omega|>1\).
The proof begins at the \(F\)-leaf and never assumes that an internal node
carrier initially contains either base support.

**PRESERVED INPUT.** The oriented ribbon, free basis, automorphism tables,
positive model node words, fixed boundary, and exact checker remain those of
the frozen original packet.

**NON-CLAIMS.** This remains a combinatorial ribbon/finite-action theorem.
No polynomial realization, actual source marking, Euler composition, Keller
exclusion, or unrestricted JC2 conclusion is asserted here.
