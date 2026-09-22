# Exact finite singularities of the nine-sheet end control

22 September 2026. Sol exact-data packet. Source pin
`0ce464e80ac210e7d4d30244b19a061a627f4cc8`. **EXACT-COMPUTATION-SCOPED;
independent mathematical review pending.**

## Scope and result

For the reviewed polynomial normalization

\[
 p(t)=t^{12}+t^7,\qquad
 q(t)=t^{16}+\frac43t^{11}+\frac29t^6-\frac4{81}t,
\]

all finite target singularities are now determined exactly:

* there are exactly **45 distinct finite singular image points** over
  \(\mathbf C\);
* every one has exactly two normalization preimages;
* the two immersed branches meet with local intersection multiplicity one;
* hence all 45 are ordinary transverse nodes;
* there is no intrinsic singular normalization branch, since
  \(\gcd(p',q')=1\); and
* the node set consists of nine orbits of size five under
  \((p,q)\mapsto(\zeta^2p,\zeta q)\), \(\zeta^5=1\).

This is finite target-curve data.  It does not show that the frozen
nine-sheet end action extends over the finite curve complement, and it does
not construct a Keller source.

## 1. Off-diagonal pair scheme

Put

\[
 P(s,t)=\frac{p(s)-p(t)}{s-t},\qquad
 Q(s,t)=\frac{q(s)-q(t)}{s-t}.
\]

These are polynomials.  On the diagonal they specialize to \(p'(t),q'(t)\),
whose gcd is one: \(p'=t^6(12t^5+7)\), \(q'(0)=-4/81\), and
\(q'\bmod(12t^5+7)=80/81\).  Thus \(V(P,Q)\) is exactly the off-diagonal
normalization-pair scheme; no diagonal point was introduced by division.

Exact elimination gives

\[
 \operatorname{Res}_s(P,Q)=-3^{-44}H(t^5),
\]

where

\[
\begin{aligned}
H(u)={}&1853020188851841u^{18}+15373204529733792u^{17}
+55626191787151836u^{16}\\
&+114197558780727540u^{15}+144309568339139580u^{14}
+112810892518725048u^{13}\\
&+50415207996676896u^{12}+8930963815653168u^{11}
-1546424180154720u^{10}\\
&-602087280287040u^9+74603330451648u^8+20889763785216u^7
-1215073265472u^6\\
&-436919909760u^5+40776410880u^4+7245282816u^3
-750117888u^2-74594304u+12800000.
\end{aligned}
\]

Both exact engines verify

\[
 \gcd(H(t^5),(H(t^5))')=1,
 \qquad \deg H(t^5)=90.
\]

The lexicographic basis has exactly two elements: \(H(t^5)\) and a
polynomial linear in \(s\) with nonzero constant coefficient
`98054941310080000`.  The full linear polynomial is frozen in
`singular_oracle.sing`; equivalently it is

\[
 98054941310080000,s=tB(t^5),
\]

with the exact degree-17 integer polynomial `B` frozen in the Python oracle.
Consequently the pair scheme is isomorphic to
\(\mathbf Q[t]/(H(t^5))\).  The Python oracle verifies directly in this
quotient that the partner map is a fixed-point-free involution and preserves
both \(p\) and \(q\).

Because the projection resultant is squarefree and both divided differences
are monic in \(s\), each one of the 90 geometric normalization parameters has
exactly one partner, with local pair-scheme length one.  This simultaneously
excludes triple (or higher) fibres.  Dividing the 90 parameters by the
fixed-point-free swap gives 45 distinct image points.

## 2. Smaller ratio certificate and node classes

No collision contains \(t=0\).  Write \(s=rt\) and \(u=t^5\).  Equality of
the first coordinate gives

\[
 u=\frac{r^7-1}{1-r^{12}}.
\]

After substitution in the second coordinate, the valid finite ratios are the
18 roots of

\[
\begin{aligned}
F(r)={}&5r^{18}-r^{17}-4r^{16}+25r^{14}-5r^{13}-2r^{12}
+27r^{11}+30r^{10}-15r^9\\
&+30r^8+27r^7-2r^6-5r^5+25r^4-4r^2-r+5.
\end{aligned}
\]

The discarded factors are precisely the diagonal/infinite artifacts
\((r-1)(r+1)^2(r^2+1)^2\); moreover
\(\gcd(F,r^{12}-1)=1\).  A compact cross-certificate is

\[
 \operatorname{Res}_r\!\left(F(r),u(1-r^{12})-(r^7-1)\right)=135H(u).
\]

The reciprocal polynomial satisfies

\[
 F(r)=r^9G(r+r^{-1}),
\]

where

\[
G(w)=5w^9-w^8-49w^7+8w^6+188w^5-25w^4-333w^3+63w^2+234w-81.
\]

Thus the nine roots of \(G\) label the unordered ratio classes.  For a root
\(w\), choose either root \(r\) of \(r^2-wr+1=0\), set
\(u=(r^7-1)/(1-r^{12})\), and let \(t\) run through the five roots of
\(t^5=u\).  The five associated node points are

\[
 \left(t^7(u+1),\ t\left(u^3+\frac43u^2+\frac29u-\frac4{81}\right)\right).
\]

Replacing \((r,t)\) by \((r^{-1},rt)\) gives the other normalization branch
of the same point.  This is an exact number-field classification, not a
floating-point list.  The exact gcds
\(\gcd(H,u(u+1))=\gcd(H,u^3+\frac43u^2+\frac29u-\frac4{81})=1\)
show that neither coordinate pair is the origin, so the order-five action on
the 45 nodes is free.

## 3. Contact multiplicities

For a collision \(s=rt\), the determinant of the two tangent vectors is,
up to the nonzero factor \(t^6\),

\[
r^6(12r^5u+7)W(u)-W(r^5u)(12u+7),
\quad
W(z)=16z^3+\frac{44}{3}z^2+\frac43z-\frac4{81}.
\]

After substituting \(u=(r^7-1)/(1-r^{12})\), the exact numerator is coprime
to \(F\).  Independently, Singular returns the unit ideal for
\((P,Q,p'(s)q'(t)-q'(s)p'(t))\).  Therefore the two tangent lines differ at
every double point.  Each local intersection multiplicity is exactly one.

## 4. Local relations and the first missing adapter

Every finite local relation is an ordinary-node commutator.  If one global
based path system gives positive branch meridians \(m_t,m_{\tau(t)}\) for the
two parameters paired by the involution above, van Kampen imposes

\[
 [m_t,m_{\tau(t)}]=1
\]

for each of the 45 involution orbits.  The algebraic involution supplies one
fixed normalization labeling; it does **not** supply the based paths.

The first unresolved topological adapter is therefore exact and narrow:
construct one global distinguished path/connector system from the fixed knot
at infinity to these algebraically labelled branches, and express all 45
commutators in the frozen cable/companion presentation.  Independently
conjugating the two meridians at each node would not test factorization of the
nine-sheet end representation.

An alternative consumer may use a global nodal-complement theorem, but its
hypotheses, the fixed end inclusion, and the direction of the induced map
still require independent proof.  No such theorem is asserted here.

## 5. Replay and controls

From this directory:

```text
python3 check_finite_singularities.py
Singular -q singular_oracle.sing
```

The Python/SymPy computation derives the resultants, ratio field, involution
and tangent determinant.  Singular independently reconstructs the pair ideal,
its vector-space dimension, the diagonal exclusion and the tangent unit
ideal.  The scripts reject mutations retaining the raw diagonal, deleting
the linear term of \(q\), altering the eliminant, or reversing the partner.

The execution environment, hashes and literal outputs are recorded in
`execution-receipt.txt`.
