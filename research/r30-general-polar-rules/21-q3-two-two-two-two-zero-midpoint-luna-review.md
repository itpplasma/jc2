# R30 note 20 — independent Luna Max review

19 September 2026. **PASS — exact midpoint scope only; no promotion.**

## Frozen inputs

The candidate was reviewed at base `3a60f2669617454543959a23d4485b100ae2eb95`
and candidate commit `3bfc0d154929d3a83b9e3a9e88cf8fe7c6a0f7d8`. The reviewed
file digests are:

```text
6d785c38837702316615b18991a4f2b55bc3433f05c7d716152644286e75521c  20-q3-two-two-two-two-zero-midpoint.md
3bf091f24f37dd7a32ca9350cdea5ab510995a6754628468f4860df1db17edf2  check_q3_two-two-two_two_zero_midpoint.py
68fa7cc4881dc45487b29f1f87bd9baeaac19a3bbe65cb10ee7976e7ffcbe104  17-q3-two-two-two-two-zero-genus-g6.md
42b092ec4df278b90966820b92cc5b0b2549fb936a577b7b827d3996f5daa40c  check_q3_two-two-two_two_zero_genus_g6.py
```

Both checkers were replayed from this frozen tree. Their exact outputs were:

```text
PASS R30 q3 [2,2,2] midpoint rank-drop g5/g6 saturation
J2/J3 augmented minors force p*(p+2)=0 without dividing the rank-drop pivot
legal g5 survivors: (p,T,t)=(0,-32/3,4), (-2,32/3,-4)
both roots have nonzero exact g6; bridge budget 23 is impossible
scope: midpoint h=2*k only, literal packet/submersion/budget hypotheses retained

PASS R30 q3 [2,2,2] two-zero bridge and bounded g6 controls
shared fiber: I_a+I_(a+h)=23 and lower 2/3/5 gives delta 1/1/2
generic control (h,k)=(1,2): legal g5 sextic, but g6 Groebner filter
midpoint (h,k)=(2,1): compatibility a=0 or -2; legal g5, nonzero g6
scope: free-position generic control and midpoint slices only; full two-zero closure open
```

## Audit

The midpoint normalization is legal over the stated complex nonzero locus:

\[
 u=k\widetilde u,\qquad s=k^{1/2}\widetilde s,
 \qquad b=k^{7/2}\widetilde b,
 \qquad p=a/k,\quad T=\widetilde b^2=b^2/k^7.
\]

It has no translation: the absolute position (p) remains in the packet.
The packet weights check as (A_0:k^6), (B_0:k^{11/2}),
(C_0:k^5), (D_0:k^{9/2}), and (E_0:k^4), so every band
(A_0,sB_0,s^2C_0,s^3D_0,s^4E_0) has weight (k^6). In particular the
free lower coefficients have weights ((c_0,c_1,c_2)=(k^5,k^4,k^3)), and
(d_0=k^{9/2}), consistently with the literal packet reconstruction.

The checker reconstructs the normalized packet with roots (p,p+2,p+1)
and verifies the reciprocal identity. All five augmented (4\times4)
minors are checked. The fourth is
`-2*p*b**2*(p+2)`, so (b\ne0) gives (p(p+2)=0) without division by
`p`, `p+2`, or `h-2*k`. The two resulting positions are both retained;
the displayed one-parameter linear solutions have rank three and are
substituted back into every lower-contact equation.

At each position the local Hensel derivative uses the unit root
separations (W'(p)=W'(p+2)=2) (and (W'(p+1)=-1)); the third root has
(B_0(p+1)=-b\ne0). The exact g5 systems have the stated Groebner bases.
Their (T=0) solutions are excluded by (b\ne0), and saturation by
`T*(t-2)` or `T*(t+2)` is equivalent to the legal leakage condition
\(\lambda=b(t-2)\) or \(b(t+2)\) on this locus. Thus no unlisted division is
used. The two legal g5 survivors are exactly

\[
 (p,T,t)=(0,-32/3,4),\qquad (-2,32/3,-4).
\]

The exact g6 values at the two roots are respectively
\((-16/27,-400/27)\) and \((400/27,16/27)\); hence both contacts are
exactly six, and the four saturation certificates exclude any legal g6
zero. The directly cited note-17 bridge, including its submersion,
corner/delta, and fixed 24-unit hypotheses, gives
\(I_p+I_{p+2}=23\) and (I_p,I_{p+2}\ge6). The third root contributes
one. Therefore the midpoint g5 survivors contradict the bridge budget.

## Verdict and scope

**PASS**, with no candidate repair required. This is an independent exact
computation and bridge audit for the literal packet-13 q=3 `[2,2,2]`
two-zero midpoint (h=2k), under (k\ne0), (b\ne0), legal
\(\lambda\ne0\), the submersion hypothesis, and the fixed 24-unit budget.
It does not close the generic (h\ne2k) chart beyond the separately
bounded note-19 slice, later contacts beyond g6, other multiplicity
partitions, or q=3/full JC2.
