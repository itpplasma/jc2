# Source-plane volume discrepancy at a positive-gradient candidate

25 September 2026. **NARROWED source-side valuation result; UFC_SIGN remains open.**
The original plane volume form gives an exact discrepancy formula on every
target-polar dicritical valuation. Polynomial extension excludes the strict
line-at-infinity case and yields a new strict bound when the two source
coordinates have equal pole order. The remaining positive-gradient profile
is explicit.

## Setup and exact volume identity

Let \(F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2\) be a polynomial Keller pair,
\(dP\wedge dQ=\kappa\,dx\wedge dy\), \(\kappa\ne0\). Let \(E\) be a
divisorial valuation on a common source resolution such that \(P|_E\) is
finite-valued and nonconstant and \(Q\) has pole order
\(q=-v_E(Q)>0\). Put
\[
\alpha=-v_E(x),\qquad \beta=-v_E(y),\qquad M=\max(\alpha,\beta).
\]
Since \(E\) lies over the source boundary, \(M>0\). After interchanging
\(x,y\) if needed, take \(\alpha=M\).

At a general point of \(E\), choose a uniformizer \(s\) and a parameter \(t\)
along \(E\). Write
\[
P=P_0(t)+O(s),\qquad Q=s^{-q}U(s,t),\quad U(0,t)\ne0.
\]
Nonconstancy of \(P|_E\) means \(P_0'(t)\not\equiv0\). Therefore the leading
term of \(dP\wedge dQ\) has order exactly \(-q-1\), and the Keller identity
gives
\[
\operatorname{ord}_E(dx\wedge dy)=-q-1. \tag{1}
\]

Now use the \(x\)-chart of the original projective compactification
\(\mathbb P^2\):
\[
u=1/x,\qquad v=y/x,\qquad dx\wedge dy=-u^{-3}\,du\wedge dv.
\]
The center of \(E\) on \(\mathbb P^2\) cannot be the generic point of the
line at infinity: every nonconstant polynomial \(P\) has
\(v_{L_\infty}(P)=-\deg P<0\). Hence it is a closed point
\((u,v)=(0,c)\). Let
\[
\xi=v-c,\qquad \rho=v_E(\xi)>0,
\]
and let \(A_E\) be the log discrepancy of \(E\) over this smooth chart.
Thus \(\operatorname{ord}_E(du\wedge d\xi)=A_E-1\), so
\[
\operatorname{ord}_E(dx\wedge dy)=-3M+A_E-1.
\]
Comparing with (1) proves the exact identity
\[
\boxed{q=3M-A_E.} \tag{2}
\]
For a divisorial valuation centered at a closed point of a smooth surface,
\(A_E\ge v_E(u)+v_E(\xi)=M+\rho\). To see the inequality directly, at
the generic point of \(E\) write \(u=s^M U\) and
\(\xi=s^\rho V\), with \(U,V\) units. Then
\[
du\wedge d\xi=s^{M+\rho-1}
\bigl(MU\,\partial_tV-\rho V\,\partial_tU+O(s)\bigr)
\,ds\wedge dt.
\]
Thus \(du\wedge d\xi\) has order at least \(M+\rho-1\); its coefficient
at that order may vanish, which only raises the order. Consequently
\[
\boxed{q\le 2M-\rho.} \tag{3}
\]

## Source-side consequences

By the reviewed G10 identity,
\(q-M=v_E((P_x,P_y))\); thus the desired sign on this branch is
\(q\le M\).

The residue of \(v=y/x\) on \(E\) is the point \(c\). If \(\beta<M\), then
\(v_E(v)=M-\beta>0\), so \(c=0\) and \(\rho=M-\beta\). Equation (3)
becomes
\[
q\le M+\beta=\alpha+\beta. \tag{4}
\]
In particular, if \(\beta\le0\), then \(q\le M\): a positive gradient
order is impossible when at most one of \(x,y\) has a pole. For
\(0<\beta<M\), (4) gives the gap bound \(q-M\le\beta\).

If \(\beta=M\), then \(v_E(v)=0\), so the closed center has \(c\ne0\) and
\(\rho\ge1\). This gives the strict equal-pole bound
\[
\boxed{q\le2M-1,\qquad q-M\le M-1.} \tag{5}
\]
It rules out a positive-gradient candidate with equal source pole orders
\(M=1\), and removes the endpoint \(q=2M\) for every equal-pole order.
The symmetric statements hold for \(E\in H_Q\), with \(P,Q\) interchanged.

Equivalently, a positive gap \(\delta=q-M>0\) requires
\[
A_E=2M-\delta\le2M-1,\qquad \rho\le M-\delta. \tag{6}
\]
Thus the first pole of the original volume form must have order
\(-q-1=-M-\delta-1\), and its log discrepancy must stay strictly below
\(2M\). A proof of \(q\le M\) on all such divisors would need the additional
source theorem \(A_E\ge2M\); (3) alone only supplies \(A_E\ge M+\rho\).

## Why polynomial extension matters and the remaining gap

The restriction excluding the strict line at infinity uses that \(P\) is a
polynomial on the whole original plane. The rational full-J map
\[
P=y/x,\qquad Q=-x^2/2
\]
has \(J(P,Q)=1\). On the strict line at infinity, \(P\) is finite and
nonconstant, \(Q\) has pole order \(q=2\), and
\(\alpha=\beta=M=1\). Here \(A_E=1\), and (2) gives
\(q=3M-A_E=2\); it violates (5). It has an affine pole along \(x=0\), so
it is not a polynomial source. This confirms exactly where whole-source
polynomial extension enters the new strict bound.

The calculation does not establish \(A_E\ge2M\) for exceptional
\(P\)-dicritical valuations. It leaves possible positive gaps when both
coordinates have poles: for unequal orders \(0<\beta<M\), or for equal
orders \(M\ge2\) with \(\rho<M\). Controlling that discrepancy/contact
profile is the remaining source-side adapter. No sign theorem for all of
\(H_P\) or \(H_Q\), source exclusion, graph promotion, or JC2 conclusion is
claimed.

## Provenance

Task: UFC/global-differentials/volume-poles; consumer UFC_SIGN. Base:
\(80932048f0b64c9ab831334902cac7f1c68e458f\). Frozen inputs and their
SHA256 values are in freeze.json. This continuation is confined to its
assigned package. No authority file was edited; no commit or push was made.
