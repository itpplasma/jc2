# Finite Jacobian jets lift in the embedded source ring

25 September 2026. **AUTHOR-PROOF; independent review requested.**

## Claim and exact scope

Let \(S=\mathbb C[x,y]\), \(t=xy\), \(D=x^3y^2\), and use the two reviewed
charts
\[
w_0=x-t^{-2},\quad D_0=1+t^2w_0;\qquad
w_1=x-t^{-2}-t^{-1},\quad D_1=1+t+t^2w_1.
\]
Write \(A_i=\mathbb C[t,w_i,D_i^{-1}]\), \(A=A_0\cap A_1\) in
\(\mathbb C(x,y)\), and \(B=A\cap S\). For every \(N\ge1\), the restriction
map
\[
B\longrightarrow
\mathbb C[t,w_0]/(t^N)\ \times\ \mathbb C[t,w_1]/(t^N)
\tag{1}
\]
is onto. Consequently, for every finite \(N\ge3\), one pair
\(P_N,Q_N\in B\subset\mathbb C[x,y]\) realizes the reviewed two boundary
maps and satisfies
\[
dP_N\wedge dQ_N-dx\wedge dy\in
t^N A_i\,dt\wedge dw_i\qquad(i=0,1).
\tag{2}
\]
The pair at each finite \(N\) is an actual pair of source polynomials. This
does not assert that any one pair satisfies the exact global equation or
that a limiting formal pair belongs to \(S\). The claim is confined to the
specified two charts; it does not say they exhaust the full normalizer.

## Source-polynomial lifts of arbitrary finite jets

Use the source polynomials already exhibited in the reviewed source
intersection calculation:
\[
e_1=\frac{D(D-1)}t,\quad
a=\frac{D(D-1)}{t^2}-\frac{D^2(D-1)^2}{t^3},\quad
b=-\frac{D^2(D-1)^2}{t^3}+\frac{D^2(D-1)^3}{t^4}.
\]
Their expansions in \(x,y\) are
\[
\begin{aligned}
e_1&=x^5y^3-x^2y,\\
a&=x^4y^2-x-x^9y^5+2x^6y^3-x^3y,\\
b&=x^{11}y^6-3x^8y^4-x^9y^5+3x^5y^2
       +2x^6y^3-x^3y-x^2.
\end{aligned}
\tag{3}
\]
Thus these are genuinely in the unchanged source ring. Direct substitution
gives their chart restrictions
\[
e_1=(0,1),\quad a=(w_0,-1-w_1),\quad b=(0,w_1).
\]
On chart 0, substitution of \(D_0=1+t^2w_0\) gives
\[
e_1=tD_0w_0,\quad a=D_0w_0-tD_0^2w_0^2,\quad
b=-tD_0^2w_0^2+t^2D_0^2w_0^3.
\]
On chart 1 put \(c=1+tw_1\), so \(D_1=1+tc\); then
\[
e_1=D_1c,\quad a=-D_1c(w_1+c^2),\quad b=D_1^2c^2w_1.
\]
These are polynomials in each chart ring and give the stated restrictions,
so the source polynomials lie in \(B\).

Set \(e_0=1-e_1\), \(u_0=a+b+e_1\), and \(u_1=b\). Their boundary restrictions modulo \(t\) are
\[
e_0=(1,0),\quad e_1=(0,1),\quad u_0=(w_0,0),\quad u_1=(0,w_1).
\]
For any \(p,q\in\mathbb C[z]\), the element
\[
\mathcal L(p,q)=p(u_0)-p(0)e_1+q(u_1)-q(0)e_0\in B
\tag{4}
\]
restricts to \((p(w_0),q(w_1))\). This is the reviewed order-zero
surjectivity, with its lift explicitly in \(B\).

To prove (1), use a triangular residual correction; the higher \(t\)-terms
of a lift in (4) must be absorbed at later stages. Let
\(\mathscr C_m=\prod_{i=0}^1\mathbb C[t,w_i]/(t^m)\), and regard the target
as \(H\in\mathscr C_N\). Set \(R^{(0)}=H\). At stage \(k<N\), take
\(h_{i,k}(w_i)\) to be the constant-in-\(t\) coefficient of the two
components of \(R^{(k)}\in\mathscr C_{N-k}\), and put
\(G_k=\mathcal L(h_{0,k},h_{1,k})\in B\). Since (4) has the prescribed
order-zero restrictions, \(R^{(k)}-G_k\) is divisible by \(t\) in both
components. For \(k<N-1\), define
\[
R^{(k+1)}=(R^{(k)}-G_k)/t\in\mathscr C_{N-k-1}.
\]
At the final stage \(k=N-1\), subtraction makes the residual zero in
\(\mathscr C_1\). Inductively,
\[
H-\sum_{j<k}t^jG_j=t^kR^{(k)}\quad\text{in }\mathscr C_N,
\]
so \(F=\sum_{k=0}^{N-1}t^kG_k\in B\) maps to \(H\). This proves (1)
inside \(A\cap S\); no exact chart restriction of \(\mathcal L\) beyond
its order-zero boundary values is used.

## Recursive Jacobian matching by source polynomials

Let the reviewed boundary maps be
\(\gamma_i(w_i)=(p_i(w_i),q_i(w_i))\). The pairs \(p_i',q_i'\) generate
\(\mathbb C[w_i]\), so fix polynomials \(\rho_i,\sigma_i\) with
\[
\rho_iq_i'-\sigma_ip_i'=1.
\tag{5}
\]
Choose initial chart jets
\[
P=p_i+t^3a_i+O(t^4),\qquad Q=q_i+t^3b_i+O(t^4),
\quad a_i=-\rho_i/3,\quad b_i=-\sigma_i/3.
\]
By (1) at \(N=4\), both chart prescriptions come from one pair
\(P^{[3]},Q^{[3]}\in B\). In the coefficient convention
\(dP\wedge dQ=J_i\,dt\wedge dw_i\), equation (5) gives
\[
J_i=3t^2(a_iq_i'-b_ip_i')+O(t^3)
=-t^2+O(t^3),
\]
matching the leading term of
\(dx\wedge dy=-t^2D_i^{-1}dt\wedge dw_i\).
At each of the seven reviewed roots, the coefficient of \(t^3\) in the
corresponding target cubic pulled back by \((P^{[3]},Q^{[3]})\) is nonzero:
its target differential is a nonzero normal covector to \(\gamma_i\), and
(5) makes \((a_i,b_i)\) transverse to the boundary tangent. Thus the
boundary root values and their reviewed simple/double contact adapters are
present at initialization.

Suppose a current pair \(P,Q\in B\) has the prescribed boundary values and
the error in \(J_i+t^2D_i^{-1}\) first occurs at \(t^nR_{i,n}(w_i)\),
where \(n\ge3\). Each \(R_{i,n}\) is a polynomial: the chart expansions of
elements of \(A_i\) have polynomial \(w_i\)-coefficients since
\(D_i\equiv1\pmod t\). Prescribe boundary corrections
\[
\alpha_i=-R_{i,n}\rho_i/(n+1),\qquad
\beta_i=-R_{i,n}\sigma_i/(n+1).
\]
Only the order-zero boundary restrictions in (4) are needed here: lift the
two \(\alpha_i\) to one \(\alpha\in B\) and the two \(\beta_i\) to one
\(\beta\in B\), then replace
\[
(P,Q)\longmapsto(P+t^{n+1}\alpha,\ Q+t^{n+1}\beta).
\]
Modulo \(t^{n+1}\), the change in \(J_i\) is
\[
(n+1)t^n(\alpha_iq_i'-\beta_ip_i')=-t^nR_{i,n}.
\]
Tangential derivatives of the corrections and products of corrections
have higher order. The order-\(n\) error is removed simultaneously on both
charts. The corrections lie in \(B\), start at order \(t^4\), and therefore
preserve the boundary maps, the \(t^3\) normal coefficients, and all seven
marked root adapters. Induction through order \(N-1\) proves (2) with one
source-polynomial pair for each finite \(N\).

The older reviewed one-boundary construction at
c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7:research/autonomous-20260923/row8c-twoform-boundary-low/proof.md
already gives original-polynomial approximants to arbitrary fixed Jacobian
order along one retained affine line. The present increment is simultaneous
lifting on the actual two-chart carrier from \(A\cap\mathbb C[x,y]\), with
the seven reviewed m=9 boundary marks fixed. It is also stronger in source
scope than the common-ring construction, whose finite lifts were only shown
to lie in \(A\).

## Degree qualification and first gap

For total degree, (3) gives
\(\deg e_0=\deg e_1=8\) and \(\deg u_0=\deg u_1=17\). Therefore a lift
\(\mathcal L(p,q)\), with \(d=\max(\deg p,\deg q)\), can be chosen with
\[
\deg_{x,y}\mathcal L(p,q)\le\max(17d,8).
\]
For a source polynomial of total degree at most \(D\), each coefficient
of \(t^r\) in either chart expansion has \(w_i\)-degree at most
\(D+\lfloor r/2\rfloor\): a monomial is
\(x^ay^b=t^{-2a+3b}D_i^{a-b}\), where \(-2a+3b\ge-2D\), and each
factor of \(w_i\) in \(D_i^k=(1+c_it+t^2w_i)^k\), including negative
integer \(k\) expanded at \(t=0\), costs at least two further \(t\)-orders.

This gives a valid degree recurrence for the triangular lift. Suppose every
coefficient of the target jet has degree at most \(d\). Let \(m_0=d\),
\(D(m)=\max(17m,8)\), and recursively set, for \(1\le j<N\),
\(D_0=D(m_0)\). For \(1\le j<N\), set
\[
m_j=\max\left(d,\max_{k<j}\left(D(m_k)+\left\lfloor(j-k)/2\right\rfloor\right)\right),
\qquad D_j=D(m_j).
\]
At stage \(j\), the residual's order-\(j\) coefficient is the original
target coefficient minus the order-\((j-k)\) chart coefficients of the
previous lifts \(G_k\), \(k<j\). Since \(\deg G_k\le D(m_k)\), the chart
coefficient estimate above proves \(\deg h_{i,j}\le m_j\), inductively.
Thus \(\deg G_j\le D_j\), and the resulting source polynomial satisfies
\[
\deg_{x,y}F\le\max_{0\le j<N}(2j+D_j).
\]
This is finite for every \(N\) and depends on \(N\); it gives no uniform
source-degree ceiling.

There is also a crude bound for the Jacobian recursion. For a source
polynomial of total degree at most \(d\), a monomial becomes
\[
x^ay^b=t^{-2a+3b}D_i^{a-b},\qquad
D_i=1+c_it+t^2w_i,\quad c_0=0,\ c_1=1.
\]
Each \(w_i\) in a coefficient of \(D_i^k\), including negative integer
\(k\) expanded at \(t=0\), costs at least two \(t\)-orders. Since
\(-2a+3b\ge-2d\), the coefficient of \(t^r\), \(r\ge0\), in a chart
expansion has \(w_i\)-degree at most \(d+\lfloor r/2\rfloor\). It follows
that for a pair of source degree at most \(d_n\),
\[
\deg_{w_i}R_{i,n}\le 2d_n+\lfloor(n+1)/2\rfloor.
\tag{6}
\]
Let \(C=\max_i(\deg\rho_i,\deg\sigma_i)\), fixed once the boundary maps
are fixed. The explicit lifts and (6) give the valid, coarse stage bound
\[
d_{n+1}\le
\max\!\left(d_n,\ 2(n+1)+
\max\!\left(17\bigl(2d_n+\lfloor(n+1)/2\rfloor+C\bigr),8\right)\right).
\tag{7}
\]
This is an upper bound for this construction, not a claim that degrees
actually attain it. It supplies no degree bound uniform in \(N\), and
does not rule out stronger tests that impose a fixed source-degree cap.

The first missing implication is from these finite source-polynomial
congruences to one fixed pair satisfying \(dP\wedge dQ=dx\wedge dy\)
globally. The sequence depends on \(N\); its formal completion is not
shown to lie in \(S\). No complete normalizer inventory or global
retained/missing/exceptional-prime constraint is derived. Thus an obstruction
using only finite jets on these two chart neighborhoods, source-polynomial
membership, and the seven fixed adapters is unavailable at every finite
order for this carrier. Degree caps or full-normalizer constraints can add
information. No exact Keller pair, actual global source realization, m=9
exclusion, or JC2 conclusion follows.

**Consumer:** extend ROW8C_M9_SOURCE_INTERSECTION_BOUNDARY_SURJECTIVITY
from order-zero restrictions to the finite-jet map (1); refine the boundary
of ROW8C_M9_COMMON_RING_FORMAL_JACOBIAN_CONTROL to note that every finite
stage can be chosen in the embedded source ring. The exact surviving target
is an all-prime, source-global constraint beyond every fixed finite jet.

**Falsifier:** a counterexample to the explicit source-polynomial
restrictions (3)–(4), a failed finite-jet quotient (1), or a failed
order-\(n\) Jacobian cancellation after the same source lift would refute
the claim.
