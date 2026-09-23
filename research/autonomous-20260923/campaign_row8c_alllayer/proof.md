# GI8 obstruction, GI8–GI10 repairs, and the row-8c all-layer gap

23 September 2026. Author computation with an exact independent series oracle; no authority update or JC2 conclusion. The frozen GI3–GI7 packet remains pending its fresh review and is used only at its stated coefficient scope.

Frozen checkout base: `a0d4852ddcf61ae5a54efc71c3ff89e1dc7ffc7a`. GI3–GI7 dependency: base `ef5437ca228b6cdd1581662823d130f71e40a428`, candidate-patch SHA-256 `3bce48baac67f62c80f247c6f16cce44577f84f5eb958399e179aa775b846d5e`.

## Exact implication and carrier

Use the original ring \(\mathbb C[x,y]\), with

\[
t=xy,\qquad B=x^3y^2,\qquad x=B/t^2,\qquad y=t^3/B,
\]

and the first-free data \(m=2,c=1,r_P=6\),
\[
a=B^6(B-1)^4,\qquad h=-(B+3)/2,
\]
with \(E:B=1+ts\), \(M:s=tw\). Write
\[
P=t^{-6}a\,\phi(t,B),\qquad \phi=1+\sum_{i\ge1}p_i(B)t^i.
\]
For an actual original-polynomial Keller pair, the complete identity is
\[
P_tQ_B-P_BQ_t=-\kappa/B. \tag{K}
\]
Set \(u^6=a\), \(Z=P^{1/6}\), and \(t=\sum_{n\ge1}v_nZ^{-n}\). The full identity, with no truncation, gives
\[
\partial_BQ\vert_Z=\frac{\kappa}{6}\sum_{n\ge1}n\frac{v_n}{B}Z^{-6-n}.
\]
Since original-polynomial \(Q\) has a Laurent expansion bounded above in \(Z\), coefficient comparison shows that every \(v_n\,dB/B\) must have a primitive in \(K=\mathbb C(B,u)\). This is necessary, not sufficient. In particular, original finiteness in \((t,B)\) does not mean the resulting \(Z\)-series terminates; a concrete proof of that distinction is below.

Lagrange inversion gives the exact all-order recurrence
\[
v_n=\frac{u^n}{n}[T^{n-1}]\phi(T,B)^{n/6}. \tag{L}
\]
For the GI3–GI7 packet, its coefficients are
\[
\begin{aligned}
p_1&=h/(B^3(B-1)), &p_2&=1/(B^4(B-1)^2),\\
p_3&=K_0/(B^4(B-1)^2), &p_4&=-L_0/(B^5(B-1)^2),\\
p_5&=M_0/(B^4(B-1)^3), &p_6=p_7=p_8=0,
\end{aligned}
\]
where
\[
K_0=29/729,\quad L_0=15883/839808,\quad
M_0=-69853933/2754990144.
\]
The packet's last `-y` term is \(p_9=-1/(B^7(B-1)^4)\), which cannot enter \(v_8\).

## First omitted primitive test and its exact repair

Put \(w^3=B-1\), so \(u=Bw^2\), and let
\(C_7(B)=[T^7]\phi(T,B)^{4/3}\). Then
\[
\omega_8:=v_8\,dB/B
=\frac38(1+w^3)^7w^{18}C_7(1+w^3)\,dw.
\]
Exact coefficient extraction and residue calculation give
\[
\operatorname{Res}_{w=-1}\omega_8=\frac{2087716639}{793437161472},
\qquad \operatorname{Res}_{w=0}\omega_8=0.
\]
Thus this particular finite GI1–GI7 polynomial is not an actual Keller first coordinate, regardless of the mate degree: it fails the first omitted necessary condition. The other two points over \(B=0\) have the same residue up to a nonzero cube-root factor, so they fail as well.

This does not give a class exclusion. The original-support-allowed layer at \(t^0\) can repair GI8. Add
\[
a_0(B)=\lambda B(B-1),\qquad
\lambda=\frac{2087716639}{66119763456}.
\]
It is a polynomial in the original variables. On \(E\) it has order one; on \(M\) it has order two and restricts to zero. Hence it preserves the marked E pole and \(P\vert_M=w^2\). Its contribution to \(\omega_7\) is
\[
\omega_7^{(a_0)}=\frac12w^4a_0(w^3+1)\,dw,
\]
a polynomial differential. It therefore preserves the GI1–GI7 primitive tests. In GI8 the residue changes by \(-\lambda/12\), cancelling the displayed obstruction exactly. All finite residues then vanish, so \(\omega_8\) is exact on \(\mathbb P^1_w\).

Two further exact repairs are available without changing the named E/M data. An original \(t^1\)-layer \(a_1(B)=\mu\) with
\[
\mu=9826767545/352638738432
\]
sets the GI9 residue to zero; replacing it by \(a_1(B)=\mu+\nu B^2\), where
\[
\nu=55873793751037/1301435304104448,
\]
sets the GI10 residue to zero while retaining GI9. The direct coefficient-matching oracle independently reverts the series and confirms GI8–GI10 exactness for these values. The packet's `-y` term has a polynomial contribution at GI10 and does not change that residue. We stop at GI10: these finite repairs imply no all-order support or termination theorem.

## Why original polynomial termination is not inverse-series termination

The repaired finite \(P\) through \(t^1\), omitting only the harmless `-y` term, can be written using \(Y=u/t\) as
\[
P(Y)=F_6(Y)+u(\mu+\nu B^2)/Y,
\]
where \(F_6\in K[Y]\) is monic of degree six. Thus
\[
\pi(Y)=R_7(Y)/Y,
\]
where \(R_7=YF_6+u(\mu+\nu B^2)\) is monic of degree seven and \(R_7(0)\ne0\) in \(K\). Thus numerator and denominator are coprime, and the rational map \(Y\mapsto\pi(Y)\) has degree seven, so \([K(Y):K(\pi)]=7\). The extension \(K(Z)/K(\pi)\) defined by \(Z^6=\pi\) is cyclic Galois of degree six: \(X^6-\pi\) is Eisenstein at \(\pi\), and \(K\) contains all sixth roots of unity. The intersection \(K(Y)\cap K(Z)\) over \(K(\pi)\) has degree dividing both seven and six, hence is the base field. Since \(K(Z)/K(\pi)\) is Galois, these extensions are linearly disjoint, and \([K(Y,Z):K(Z)]=7\). Equivalently, \(R_7(Y)-Z^6Y\) is irreducible of degree seven in \(Y\) over \(K(Z)\).

The original polynomial
\[
Q_0=t^{-9}B^9(B-1)^6=(x^2y)^9(x^3y^2-1)^6=Y^9
\]
has finite original support and D0 pole nine. If its expansion in \(Z\) terminated, then \(Y^9\in K(Z)\). If \(Y^9\) were a cube in \(K(Z)\), then \(Y^3\in K(Z)\) (as \(K\) contains the cube roots of unity), giving \([K(Y,Z):K(Z)]\le3\). Otherwise \(X^9-Y^9\) is irreducible over \(K(Z)\), since \(K\) contains the ninth roots of unity and the only prime divisor of nine is three; the degree would then be nine. Both contradict the degree-seven result. Therefore this finite original polynomial has an infinite inverse-coordinate Laurent tail. It is a termination control only: \((P,Q_0)\) is not claimed to satisfy (K), and GI11 onward is not checked.

## First unsupported all-layer bridge and controls

The smallest surviving bridge is not GI8: that residue has an allowed original-polynomial repair. It is an all-order/noetherian statement tying the infinite exact-primitive sequence from (K) to finite support in the original \((t,B)\) ring, or a global bound on that support. Neither the finite repair sequence nor bounded scans provide it. In particular, a proof may not infer eventual vanishing of the \(q_j\) from polynomiality of \(Q\) in \((t,B)\); only bounded-above Laurent expansion in \(Z\) follows formally.

The controls delimit the claim. The reviewed plane control `c3` passes its line and E checks but has nonconstant global Jacobian and the wrong E pole for its A1-coordinate; the full-J equation must be retained. The reviewed formal non-stub example has an exact formal two-form identity on the whole retained line and arbitrarily accurate polynomial jets, yet supplies no global polynomial Keller pair or pole-one coordinate. The reviewed \(\mathbb C^*\times\mathbb A^1\) example retains the nodal curve and unramified curve data while its normalization is nonproper; curve/Euler data alone do not supply the missing finite-support theorem. The three-dimensional normalization control likewise forbids using smoothness or finite freeness without a specifically plane-global step. None of these controls is identified with this first-free carrier.

The source packet for this scoped result is the reviewed GI1/GI2 proof and review in [the second-leading-integral packet](../row8c-second-leading-integral-low/); the exact frozen but still pending GI3–GI7 repair packet is [here](../row8c-third-leading-integral-max/). The closest all-layer source controls are the exact, pending-review [bn1 multi-root scan](../../../coord-20260922/bn1-adm-multiroot-second-layer/README.md) and the reviewed [three-chart support control](../row8c-multichart-support-low/review-luna/review.md). The hostile controls cited above are the reviewed [formal non-stub control](../row8c-twoform-boundary-low/review-luna/review.md), the reviewed [\(\mathbb C^*\times\mathbb A^1\) control](../row8c-nodal-second-component-low/review-luna/review.md), and [the three-dimensional normalization control](../../../docs/control-normalization.md).

No same-carrier all-order control satisfying every GI_n and original polynomial termination of a Keller mate was constructed. That implication, and row-8c admission, remain OPEN. The exact scope here is: GI8 rejects one frozen finite representative; allowed support repairs show the first failed test is not universal; and original polynomial termination alone cannot be substituted for termination of the inverse Laurent series.
