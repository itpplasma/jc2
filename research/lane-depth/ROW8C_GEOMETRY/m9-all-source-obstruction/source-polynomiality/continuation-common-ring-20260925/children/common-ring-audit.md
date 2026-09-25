# Independent audit: the two-chart common ring

25 September 2026. **PASS for the specified chart rings and corrected carrier substitutions.** The transition, intersection, and boundary restrictions check out. The chart coordinate \(w_0\) is not the source coordinate \(x\).

## Source substitutions and overlap

In \(K=\mathbb C(x,y)\), set
\[
 t=xy,\quad B=x^3y^2,\quad D=B=1+ts,\quad
 s=(B-1)/t,\quad w_0=s/t=x-t^{-2},\quad
 w_1=(s-1)/t=x-t^{-2}-t^{-1}.
\]
Then
\[
D=1+t^2w_0=1+t+t^2w_1=x^3y^2.
\]
The substitutions back to the original source coordinates are
\[
x=(1+t^2w_0)/t^2=D/t^2,\quad y=t^3/D\quad(U_0),
\]
and
\[
x=(1+t+t^2w_1)/t^2=D/t^2,\quad y=t^3/D\quad(U_1).
\]
These verify the embeddings of the stated chart rings in \(K\). The variables \(t,w_0\) are algebraically independent because \(K=\mathbb C(t,w_0)\), with \(x=w_0+t^{-2}\) and \(y=t^3/(1+t^2w_0)\); the same holds for \(t,w_1\) by the rational transition. Whether these two specified charts exhaust the intended geometric carrier is an external chart premise and is not established by this ring calculation.

The transition follows from \(s=tw_0=1+tw_1\): on \(t\ne0\), \(w_1=w_0-t^{-1}\), and conversely \(w_0=w_1+t^{-1}\). Substitution gives
\[
D_1=1+t+t^2(w_0-t^{-1})=1+t^2w_0=D_0.
\]
Thus the overlap is
\[
\operatorname{Spec}\mathbb C[t,t^{-1},w_0,D_0^{-1}]
=\operatorname{Spec}\mathbb C[t,t^{-1},w_1,D_1^{-1}].
\]
The chart rings are \(A_i=\mathbb C[t,w_i,D_i^{-1}]\), embedded in \(K\).

## Exact intersection, including localization

For the intersection calculation, use an abstract variable \(u\) for \(w_0\), so \(w_1=u-t^{-1}\). Before inverting \(D\), put
\[
R_0=\mathbb C[t,u],\qquad R_1=\mathbb C[t,u-t^{-1}]
\]
inside \(\mathbb C(t,u)\). The two-translate intersection identity is
\[
R_0\cap R_1=\mathbb C[t,tu,tu^2-u]. \tag{1}
\]
For a coefficient proof, write \(f=\sum_{j=0}^d a_j(t)u^j\in R_0\). The condition \(f(t,z+t^{-1})\in\mathbb C[t,z]\) says, for each \(k\),
\[
\sum_{j\ge k}\binom jk a_j(t)t^{-(j-k)}\in\mathbb C[t]. \tag{2}
\]
Successively comparing the negative \(t\)-powers in (2), from \(k=d-1\) down to \(0\), gives \(t^{\lceil d/2\rceil}\mid a_d(t)\). Subtract the corresponding multiple of \((tu^2-u)^{\lfloor d/2\rfloor}(tu)^{d\bmod2}\), whose leading \(u^d\)-coefficient is \(t^{\lceil d/2\rceil}\), and induct on \(d\). This proves containment in the right side. The reverse containment follows from \(tu=t(z+t^{-1})=tz+1\) and \(tu^2-u=tz^2+z\). No assumption that \(t\) is invertible in either chart is used.

In the carrier, \(s=tw_0\) and \(r=tw_0^2-w_0=s(s-1)/t\). Abstractly set \(s=tu\), \(r=tu^2-u\); then \(tr=s(s-1)\), and
\[
R_0\cap R_1\cong\mathbb C[t,s,r]/(tr-s(s-1)).
\]
The relation generates the kernel: the displayed hypersurface is a domain of dimension two, and its image has transcendence degree two. Also \(D=1+ts=1+t^2u\) belongs to both rings. Common localization commutes with intersection: if \(a/D^m=b/D^n\in K\), with \(a\in R_0,b\in R_1\), multiplying by \(D^{\max(m,n)}\) puts the numerator in both unlocalized rings. Therefore
\[
A_0\cap A_1
=(R_0[D^{-1}])\cap(R_1[D^{-1}])
=\mathbb C[t,s,r,D^{-1}]/(tr-s(s-1)),\qquad D=1+ts.
\]
The relation is part of this presentation.

## Boundary quotient and restrictions

Modulo \(t\), \(D=1+ts\mapsto1\), so localization has no effect. Thus
\[
A/(t)\cong\mathbb C[s,r]/(s(s-1))
\xrightarrow{\sim}\mathbb C[r]\times\mathbb C[r],\qquad
f\mapsto(f(0,r),f(1,r)).
\]
On the \(U_0\) boundary, \(s=tw_0\mapsto0\) and \(r=tw_0^2-w_0\mapsto-w_0\). On \(U_1\), \(s=1+tw_1\mapsto1\) and \(r=tw_1^2+w_1\mapsto w_1\). The restrictions are \(M_0:r=-w_0\) and \(M_1:r=w_1\), with component labels \(s=0\) and \(s=1\), respectively.

**Scope:** this verifies the ring lemma and source substitutions for the specified chart carrier. It does not establish that this chart pair exhausts any larger geometric source, and it does not address any finite-order lift.
