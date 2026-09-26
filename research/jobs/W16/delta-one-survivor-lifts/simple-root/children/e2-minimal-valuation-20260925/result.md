# Simple-root (d=2m,h=2,k=3): an (E_2) valuation improvement

**Disposition: scoped narrowing.** In the selected resonant simple-root profile,
the exact second Jacobian row rules out equality in the existing bound
\(v=\operatorname{ord}_{s=a} A_1\ge m-1\). Thus \(v\ge m\) (or
\(A_1=0\)) for every even source-surviving \(d=2m\ge6\). This is not a
full-array obstruction.

## Exact same-array derivation

Keep the marked coordinate \(s\), and put \(x=s-a\) only for valuations.
For \(h=2,k=3\), \(L=1\), so the reviewed leading coefficients have
\[
A_0=\alpha x^{2m},\qquad B_0=\beta x^{3m},\qquad
G_0=\gamma x^{m+1},\qquad \alpha\beta\gamma\ne0,
\]
with \(p=4m, q=6m, w=2m+2\). Since
\(D=p+q-2=10m-2\ge28\), the exact same-pair rows \(R_1,E_1,E_2\)
apply as written in the parent result. Write \(v=\operatorname{ord}_a(A_1)\)
and suppose for contradiction that \(v=m-1\), with leading term
\(A_1=a_1x^{m-1}+O(x^m)\), \(a_1\ne0\).

The already derived \(R_1,E_1\) identities force
\[
B_1=\tfrac32 B_0 A_1/A_0,
\qquad G_1=G_0\bigl(\tfrac{m+1}{2m}A_1/A_0+\eta/\sigma\bigr).
\]
Consequently \(B_1\) has order \(2m-1\), while \(G_1=g_*+O(x)\)
with \(g_* = \gamma(m+1)a_1/(2m\alpha)\ne0\). In the exact row
\[
\begin{split}
E_2={}&(w-2)A_0'G_2-pA_0G_2'
+(w-1)A_1'G_1-(p-1)A_1G_1'\\
&+wA_2'G_0-(p-2)A_2G_0'-2\kappa B_1=0,
\end{split}
\]
all terms except \((w-1)A_1'G_1\) have order at least \(m-1\):
the \(A_2,G_0\) terms have order at least \(m\), the \(A_0,G_2\)
terms at least \(2m-1\), \(A_1G_1'\) at least \(m-1\), and
\(\kappa B_1\) has order \(2m-1\). Here \(A_2,G_2\) are polynomial
coefficients of the same finite arrays. But
\((w-1)A_1'G_1\) has nonzero leading term
\((2m+1)(m-1)a_1g_*x^{m-2}\). Since \(m\ge3\), this is the unique
lowest-order term of \(E_2\), a contradiction. The previous bound gives
\(v\ge m-1\), so the only remaining possibilities are \(v\ge m\) or
\(A_1=0\).

This is derived within the stipulated \(\kappa\ne0\) carrier and uses the
same R/J coefficient arrays; the valuation contradiction itself does not
depend on the value of \(\kappa\). It is a necessary consequence for any pair satisfying
the complete power, Jacobian, and literal membership system; no subset is
used as a full-pair certificate. The marked coordinate in every membership
row remains \(s\). The source-degree survivor range remains even \(d\ge6\).

## First gap

This removes only the extremal valuation \(v=m-1\) for \((h,k)=(2,3)\).
The argument leaves \(v\ge m\), including \(A_1=0\), and gives no
contradiction from higher \(R_n,E_n\) or the remaining \(H^P_j,H^Q_j\)
rows. It neither constructs a full compatible array nor changes either
endpoint of the selected conditional profile.

## Provenance

This continuation is based on the frozen parent result and its independent
review, plus the frozen `offline-next-20260925` support continuation. The
valuation calculation above is symbolic and exact; no finite-degree search,
zero-J control, or failed prefix is used. See `freeze.json` and
`candidate.patch` for base and content hashes.
