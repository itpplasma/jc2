# Luna exact computation: the HK differential quotient

20 September 2026. Exact local computation, scoped to the HK candidate.
**Superseded:** the inverse used below was later audited and found wrong;
use `15-luna-lambda3-repair.md` for the corrected source-chart results.
The fetched base is `origin/main@4f118bfa2c47d15bad87d3893b56ce3afce0abd5`.
No JC2 implication is claimed.

## 1. Local vector-space quotients

Write (t=V), (s=W). On the generic boundary chart the reviewed
completion is

\[
 A_*=\mathbf C[t,t^{-1}][[s]]/(s^3).
\]

As a C-vector space,
\[
 \Omega^1_{A_*/\mathbf C}
 =A_*,dt\oplus (A_*/(s^2)),ds,
\]
because (d(s^3)=3s^2ds=0).  For
\(f=f_0(t)+f_1(t)s+f_2(t)s^2\),
\[
 df=f_0'\,dt+(f_1's+f_2's^2)dt+(f_1+2f_2s)ds.
\]
Killing the (ds)-coefficient uniquely gives
\[
 \boxed{\Omega^1_{A_*/\mathbf C}/dA_*
 \simeq \mathbf C\,[dt/t]
 \oplus \mathbf C[t,t^{-1}]\,[sdt]
 \oplus \mathbf C[t,t^{-1}]\,[s^2dt].}
\]
Here the first summand is the Laurent residue quotient
\(\mathbf C[t,t^{-1}]dt/d\mathbf C[t,t^{-1}]); all nonzero Laurent
derivatives are exact.  This is a quotient of C-vector spaces only:
`dA_*` is not an (A_*)-submodule.

At the collision point the reviewed completion is
\[
 A_0=\mathbf C[[t,s]]/(ts^3).
\]
The relation in differentials is
\[
 s^3dt+3ts^2ds=0,
\]
and its multiples give (s^{b+3}dt=0) for (b\ge1) and
(t^a s^2ds=0) for (a\ge2).  Formal integration in t and s, followed
by eliminating the (ds)-terms, gives
\[
 \boxed{\Omega^1_{A_0/\mathbf C}/dA_0
 \simeq \mathbf C[[t]]\,[sdt]
 \oplus \mathbf C[[t]]\,[s^2dt]
 \oplus \mathbf C\,[s^3dt].}
\]
The last generator can equivalently be written
\([ts^2ds]=-\frac13[s^3dt]).  There is no (dt/t) class because
formal integration makes every element of (mathbf C[[t]]dt) exact.
This calculation is not a completed normalization/conductor calculation;
it is the exact completed local quotient at the stated chart(s).

## 2. Control expansions and classes

Use the source root chart
\[
 x=z^{-2},\qquad y=z^{-3}+z+z^6w,
\]
so, to the required order,
\[
 V=2w+4w^2z+O(z^4),\qquad
 W=z+4wz^2+4w^2z^3+O(z^4).
\]
The inverse begins
\[
 z=s-ts^2+3t^2s^3+O(s^4),\qquad
 w=\tfrac12t-\tfrac12t^2s+\tfrac32t^3s^2+O(s^3).
\]
With
\[
 R_0=\tfrac35xy-\tfrac85yH,
 \qquad \alpha=x\,dy-dR_0,
\]
the transformed forms modulo (s^3) are
\[
\begin{array}{c|cc}
 &dt&ds\\ \hline
\alpha
 &\frac85-\frac{16}{5}ts+16t^2s^2
 &\frac85-\frac85t^2+\frac{64}{5}t^3s
   +(\frac{24}{5}-\frac{464}{5}t^4)s^2\\
 P_c\,dQ_c-\alpha
 &-\frac85+\frac{16}{5}ts-16t^2s^2
 &-\frac85+\frac85t^2-\frac{64}{5}t^3s
   +( -\frac{24}{5}+\frac{464}{5}t^4)s^2\\
 P_*\,dQ_* -\alpha
 &-\frac85+\frac{16}{5}ts-16t^2s^2
 &-\frac85+\frac85t^2+( -\frac{64}{5}t^3+2t^2)s
   +( -\frac{24}{5}+\frac{464}{5}t^4-11t^3)s^2.
\end{array}
\]
Here (P_c=H+V), (Q_c=H^2/4+WH^2(28+27H^2)), and
(P_*=L,Q_*=H).  Reducing each row by exact differentials gives
\[
\boxed{[\alpha]_*=-\tfrac{16}{5}t^2[s^2dt],}
\]
\[
\boxed{[P_c dQ_c-\alpha]_*={16\over5}t^2[s^2dt],}
\qquad
\boxed{[P_*dQ_* -\alpha]_*=(\tfrac{16}{5}t^2-2t)[s^2dt].}
\]
The same formulas hold in the collision quotient after replacing Laurent
coefficients by formal coefficients.  The coefficient of the extra class
`[s^3 dt]` is zero for all three displayed forms (the (s^2ds) coefficient
has no linear t-term).  In particular the controls do not probe that
collision class.

For comparison, on the normalization of (C:K=0),
\[
 \alpha=\tfrac{24}{5}z^2dz,
\quad P_c=z^2,
\quad Q_c=\tfrac14z^4+28z^5+55z^9+27z^{13},
\quad P_*=0,
\quad Q_*=z^2.
\]
Thus the conductor-node interval action at (a^4=-1) is zero for
(P_cdQ_c-\alpha), while it is (-16a^3/5) for (P_*dQ_*-alpha);
the tangent determinant is (16a) for ((P_c,Q_c)) and zero for
((P_*,Q_*)).  These are reduced-curve/node data and do not see the
positive-s-adic pieces of the HK quotient.

## 3. Exact limitation and first missing component

The strongest proved source quotient here is the pair of completed local
quotients above.  A global C-vector-space presentation is not certified:
the full kernel of
\(\mathbf C[H,K,L,U,V,W]\to\mathbf C[x,y]\), its normalization at all
residual components and infinity, and the global conductor restriction
lattice have not been supplied.  The displayed surface relations are
identities but are not a certified complete presentation ideal.

Ordered by s-adic order, the first quotient component invisible to both
conductor-node actions is the entire normal-nilpotent layer
\[
 \mathbf C[t,t^{-1}][sdt]
 \quad\text{(or }\mathbf C[[t]][sdt]\text{ at }V=0\text{)},
\]
followed by the independent (s^2dt)-layer.  The collision class
\([s^3dt]) is an additional component invisible to those reduced/node
actions.  Therefore the node controls cannot certify nonvanishing of
\(\Phi_{HK}) in the global quotient.

**FIRST UNSUPPORTED IMPLICATION:** a genuine Keller pair with nonconstant
`E`-image must have nonzero class in this global conductor/infinity
quotient; the local calculation supplies no such implication.

## 4. Finite follow-up tasks

1. Derive a complete elimination presentation for the six-generator source
   algebra and recompute the normalization of every component of (HK=0).
2. Compute the conductor restriction lattice at `C`, `C_H`, `E`, and both
   target-infinity ends, including the `V=0` collision gluing.
3. Extend the displayed form expansions one order farther and compute the
   induced maps on the collision generator `[s^3dt]` for arbitrary source
   sections, not only the three controls.
4. Determine whether any finite set of conductor/node and infinity
   functionals separates the (sdt) and (s^2dt) layers.
5. Replay the resulting finite quotient map on (P_c,Q_c) and (P_*,Q_*),
   retaining the residual-curve actions and all exceptional fibers.
