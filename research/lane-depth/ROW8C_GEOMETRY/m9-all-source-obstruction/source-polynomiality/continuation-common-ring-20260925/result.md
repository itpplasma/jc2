# Common-ring gluing and all-order local control at m=9

25 September 2026. **AUTHOR-PROOF; independent review pending.** The corrected actual two-chart
carrier has an explicit transition and exact common-ring presentation. That ring realizes
arbitrary independent jets on the two exceptional divisors. Using those jets and the seven
reviewed root marks, one can match the pulled-back source Jacobian to any finite order, and
coefficient by coefficient in the chartwise formal completion. This rules out an obstruction
that uses only a fixed finite jet of these chart data. It does not put the constructed functions
in the unchanged source ring \(\mathbb C[x,y]\), and it gives neither a polynomial Keller pair
nor an m=9 exclusion.

## The corrected carrier in the unchanged source coordinates

Set
\[
 t=xy,\qquad D=B=x^3y^2=1+ts,
 \qquad s=\frac{x^3y^2-1}{xy}.
\]
Then \(K=\mathbb C(x,y)=\mathbb C(t,s)\), and
\[
 x=\frac{D}{t^2},\qquad y=\frac{t^3}{D}.
\]
Blowing up the two centers \((t,s)=(0,0),(0,1)\) gives
\[
 s=tw_0,\quad D_0=1+t^2w_0;
 \qquad
 s=1+tw_1,\quad D_1=1+t+t^2w_1.
\]
The source substitutions are therefore
\[
 w_0=\frac{s}{t}=x-t^{-2},\qquad
 w_1=\frac{s-1}{t}=x-t^{-2}-t^{-1},\qquad
 D_0=D_1=x^3y^2.
\]
In particular, neither \(w_i\) is the original source coordinate \(x\). On the overlap
\(t\ne0\),
\[
 w_1=w_0-t^{-1},\qquad
 D_1=1+t+t^2(w_0-t^{-1})=D_0,
\]
so the exact overlap is
\[
 \operatorname{Spec}\mathbb C[t,t^{-1},w_0,D_0^{-1}]
 =\operatorname{Spec}\mathbb C[t,t^{-1},w_1,D_1^{-1}].
\]
Differentiating the unchanged source substitutions gives
\[
 dx\wedge dy=-\frac{t}{D}\,dt\wedge ds
              =-\frac{t^2}{D_i}\,dt\wedge dw_i.
\]
Thus the chart density is the pullback of the original \(dx\wedge dy\), with its sign and scalar
fixed.

## Exact common ring of the two chart rings

Inside \(K\), let
\[
 R_0=\mathbb C[t,w_0],\quad R_1=\mathbb C[t,w_1],\quad
 A_i=R_i[D_i^{-1}],\quad A=A_0\cap A_1.
\]
Put \(r=s(s-1)/t\). Then
\[
 \boxed{A=\mathbb C[t,s,r,D^{-1}],\qquad tr=s(s-1).} \tag{1}
\]
The relation is part of this ring presentation.

For the unlocalized intersection, write a Laurent polynomial uniquely as
\[
 f=\sum_n t^n g_n(s),\qquad g_n\in\mathbb C[s],
\]
with only finitely many nonzero terms. Since \(w_0=s/t\), membership in \(R_0=\mathbb C[t,s/t]\)
is equivalent, coefficient by coefficient in \(t\), to \(s^{-n}\mid g_n(s)\) for every \(n<0\).
Likewise, \(w_1=(s-1)/t\) makes membership in \(R_1\) equivalent to \((s-1)^{-n}\mid g_n(s)\)
for every \(n<0\). These criteria are necessary and sufficient: a monomial \(t^a w_0^b\)
(respectively \(t^a w_1^b\)) has \(t\)-exponent \(n=a-b\), hence the stated minimum degree in
\(s\) (respectively \(s-1\)); sums at a fixed exponent are exactly the coefficient polynomials
\(g_n\).

Because \(s\) and \(s-1\) are coprime, simultaneous membership forces \(s^{-n}(s-1)^{-n}\mid
g_n\) for negative \(n\). Writing \(g_n=s^{-n}(s-1)^{-n}h_n\), that term is \(r^{-n}h_n(s)\);
the nonnegative-exponent terms already lie in \(\mathbb C[t,s]\). Hence \(R_0\cap
R_1\subseteq\mathbb C[t,s,r]\). Conversely,
\[
 s=tw_0=1+tw_1,\qquad
 r=w_0(tw_0-1)=w_1(1+tw_1),
\]
so \(t,s,r\) belong to both rings. This proves the unlocalized intersection. The kernel of the
presentation by \(t,s,r\) is exactly \((tr-s(s-1))\): the relation is irreducible, and after
inverting \(t\) the quotient is \(\mathbb C[t,t^{-1},s]\), into which the domain quotient
embeds. Finally, \(D=1+ts\) belongs to both rings. Common localization commutes with this
intersection: if \(a/D^m=b/D^n\) lies in both localized rings, multiplication by
\(D^{\max(m,n)}\) puts its numerator in \(R_0\cap R_1\). This proves (1).

This is a ring of functions regular on both charts, not a claim that the glued chart surface is
affine or exhausted by its affinization.

## Independent boundary data and higher jets

Let \(M_0=(t,s)\) and \(M_1=(t,s-1)\) be the two boundary ideals in \(A\). They are comaximal.
Since \(D\equiv1\pmod t\),
\[
 A/(t)=\mathbb C[s,r]/(s(s-1))
       \cong\mathbb C[r]\times\mathbb C[r]. \tag{2}
\]
On \(M_0\), \(s=0\) and \(r=-w_0\); on \(M_1\), \(s=1\) and \(r=w_1\). Thus arbitrary polynomial
restrictions \(p_i(w_i)\) lift simultaneously; an explicit lift is
\[
 (1-s)p_0(-r)+s p_1(r)\in A. \tag{3}
\]

The same statement holds for every finite transverse jet order, not only the boundary values.
For each \(k\ge1\), localizing at \(1-s\) does not change \(A/M_0^k\), since \(1-s\equiv1\pmod
{M_0}\). In this localization set \(w_0=r/(s-1)\); the relation gives \(s=tw_0\). Modulo
\(M_0^k=(t^k)\), the denominators \(1-tw_0\) and \(1+t^2w_0\) are units. Therefore
\[
 A/M_0^k\cong\mathbb C[t,w_0]/(t^k).
\]
Similarly, localizing at \(s\) and setting \(w_1=r/s\) gives
\[
 A/M_1^k\cong\mathbb C[t,w_1]/(t^k).
\]
Since \(M_0+M_1=A\), their powers are comaximal, and the Chinese remainder theorem independently
lifts arbitrary order-\((k-1)\) jets on both actual boundary charts to one element of \(A\).
This justifies the initial fourth-order jet prescription below without assuming the union is
affine.

## Fixing the seven local root adapters

Use the normalized target coordinates \((X,Y)=L(P,Q)\) of the reviewed m=9 packet, where \(L\)
is the fixed invertible affine change from the original output coordinates. Write \(\Delta\ne0\)
for the determinant of its linear part. The two normalized boundary maps are, after affine
changes of the chart parameters,
\[
 \nu_0(z)=(z^2,z^3-\tfrac34z),\qquad
 \nu_1(z)=(z^2+1,z^3+\tfrac34z).
\]
Their derivative pairs \((2z,3z^2-3/4)\) and \((2z,3z^2+3/4)\) have no common zero, so each
generates the unit ideal in \(\mathbb C[z]\). Applying \(L^{-1}\) and an affine parameter change
preserves this property. Write the boundary maps in the original output coordinates as
\(\gamma_i(w_i)=(p_i(w_i),q_i(w_i))\); then \(p_i',q_i'\) also generate the unit ideal in
\(\mathbb C[w_i]\).

The third marked curve has normalization
\[
 \nu_3(z)=(z^2,z^3+z),\quad
 H=Y^2-X(X-\tfrac34)^2,\quad \kappa=\tfrac1{16}.
\]
The two root polynomials are
\[
 \varphi_0=H\circ\nu_3=\tfrac7{16}z^2(8z^2+1),\qquad
 \varphi_1=\varphi_0+\tfrac1{16}.
\]
They give the seven reviewed distinct values: two simple roots and one double root for the first
fibre, and four simple roots for the second. The chart parameter changes transfer these marked
points to the corresponding points of \(M_i\). Preserving each full boundary map \(\gamma_i\)
preserves all seven target values and their intersection multiplicities. In particular, the
double root is not a singular point of the two curves meeting there, \(\Gamma_0\) and
\(\Gamma_3\): it is at \(z=0\), with \(\nu_3(0)=(0,0)\), and
\[
\nabla H(0,0)=(-9/16,0),\qquad
\nabla G_3(0,0)=(-1,0),\quad G_3=Y^2-X(X+1)^2.
\]
Also \(\nu_0'(0)=(0,-3/4)\) and \(\nu_3'(0)=(0,1)\). Both curves are smooth there and have the
same tangent direction. The contact is exactly two because \(H\circ\nu_3=(7/16)z^2+O(z^4)\). The
nodes of \(H=0\) and \(H+1/16=0\) occur at other points, as recorded in the reviewed root
packet.

For the initialized finite-jet maps, this verifies the double-root adapter rather than inferring
it from transversality. At that point \(\widetilde g_0\) is smooth, and (4) gives \(\widetilde
g_0(P,Q)=t^3h\) with \(h\) a local unit; the chart Jacobian is also \(t^2\) times a unit. If a
local branch of the preimage of \(\Gamma_3\) has parameter \(\tau\), put
\(I=\operatorname{ord}_\tau(t)\) and \(e=\operatorname{ord}_\tau(z)\) for its map to the
normalized smooth \(\Gamma_3\). Along this branch, the order-two contact gives \(2e=3I\). The
restriction of a local equation for \(\Gamma_3\) to \(M_0\) has order two, so the positive
branch contributions satisfy \(\sum_j n_j I_j=2\), where \(n_j\) are the divisor multiplicities.
The relation forces every \(I_j\) even; hence there is exactly one branch with \(n=1,I=2,e=3\).
Its local orders are \((2,3)\), the same cusp adapter as in the reviewed packet. At each simple
root the same argument with contact order one gives one branch with \(n=1,I=1,e=3\). These are
only local branch calculations: they do not identify global normalizer primes or their retained
status.

For initialization, use the fourth-order CRT above to choose one pair \(P^{[3]},Q^{[3]}\in A\)
with chart expansions
\[
 (P^{[3]},Q^{[3]})
 = (p_i(w_i),q_i(w_i))+t^3(a_i(w_i),b_i(w_i))+O(t^4)
 \quad (i=0,1),
\]
where the polynomials \(a_i,b_i\) satisfy
\[
 3\bigl(a_iq_i'-b_ip_i'\bigr)=-1. \tag{4}
\]
Such polynomials exist because the derivative row is unimodular. In the normalized target
coordinates, if \((\widehat a_i,\widehat b_i)\) is the linear part of \(L\) applied to
\((a_i,b_i)\), condition (4) reads
\[
 3\bigl(\widehat a_iY_i'-\widehat b_iX_i'\bigr)=-\Delta.
\]
This records the area-form convention: the original pair has \(dP\wedge dQ=dx\wedge dy\), while
\(dX\wedge dY=\Delta\,dx\wedge dy\).

The coefficient of \(dt\wedge dw_i\) in \(dP^{[3]}\wedge dQ^{[3]}\) is \(-t^2+O(t^3)\), so its
leading term matches \(-t^2/D_i\). At a marked root, let \(\widetilde g_i(P,Q)=g_i(L(P,Q))\)
define the corresponding normalized target cubic. Its differential along the smooth boundary
image is a nonzero multiple of \((-q_i',p_i')\). Equation (4) therefore makes the coefficient of
\(t^3\) in \(\widetilde g_i(P^{[3]},Q^{[3]})\) nonzero at each of the seven marked points. Thus
the local pullback has order exactly three there, and the divided chart Jacobian coefficient is
a unit. These are the local hypotheses behind the seven root-adapter calculations. This
construction does not identify global normalizer primes or their retained status.

## Matching the chart Jacobian to every finite order

Suppose for some \(n\ge3\) a pair \(P,Q\in A\) agrees with the source form through orders below
\(t^n\), with first error coefficient \(t^nR_i(w_i)\) on chart \(i\). Each \(R_i\) is a
polynomial: elements of \(A_i=\mathbb C[t,w_i,D_i^{-1}]\) have polynomial coefficients in their
\(t\)-expansion because \(D_i|_{t=0}=1\). Choose \(u_i,v_i\in\mathbb C[w_i]\) so that
\(u_iq_i'-v_ip_i'=1\). The boundary corrections
\[
 \alpha_i=-\frac{R_i u_i}{n+1},\qquad
 \beta_i=-\frac{R_i v_i}{n+1}
\]
satisfy \((n+1)(\alpha_iq_i'-\beta_ip_i')=-R_i\). By (2) or the explicit lift (3), the two
pairs of boundary restrictions lift to \(\alpha,\beta\in A\). Replace
\[
 (P,Q)\longmapsto(P+t^{n+1}\alpha,\ Q+t^{n+1}\beta).
\]
The change in the coefficient of \(dt\wedge dw_i\), modulo \(t^{n+1}\), is exactly
\[
 (n+1)t^n\bigl(\alpha|_{M_i}q_i'-\beta|_{M_i}p_i'\bigr).
\]
Terms involving tangential derivatives of the corrections, their product, or positive-order
terms in the current expansions contribute only at \(t^{n+1}\) or higher. Thus this correction
removes the order-\(n\) error on both charts. Repeating gives, for every finite \(N\ge3\), a
pair \(P^{[N]},Q^{[N]}\in A\) with the prescribed boundary maps and order-three normal
coefficients, and
\[
 dP^{[N]}\wedge dQ^{[N]}-dx\wedge dy
 \in t^N\mathcal O_{U_i}\,dt\wedge dw_i\quad(i=0,1). \tag{5}
\]
All corrections start at order \(t^4\), so they preserve (4), the order-three units at the seven
marks, and every boundary root value.

The corrections can be chosen recursively and compatibly. They define a pair in the \(t\)-adic
completion \(\widehat A=\varprojlim A/(t^N)\); its chartwise formal expansions satisfy the
two-form identity coefficient by coefficient to every order. This is a formal solution on the
chart pair, not a polynomial or analytic solution on the original affine plane. In particular,
all-order formal solvability does not imply membership in \(\mathbb C[x,y]\) or an exact
algebraic Keller pair.

## Scope, exact missing datum, and falsifier

The exact source polynomial ring, embedded in the same field, is
\[
 \mathbb C[x,y]=\mathbb C[D/t^2,t^3/D]\subset K.
\]
No step above proves that the finite lifts or their formal limit lie in this subring. Nor does
(5) give the exact equation away from the two boundary formal neighborhoods. The construction
only proves that the actual chart transition, the common chart ring, the seven boundary root
restrictions, and any prescribed finite transverse Jacobian order are jointly compatible; indeed
their formal completion is compatible to all orders. It does not reopen the separate task of
allocating the seven roots among actual primes, and it does not simplify the complete
retained/missing/exceptional divisor ledger.

**Precise remaining datum.** To obtain a source-polynomiality obstruction, one needs a
constraint on the embedded subring \(A\cap\mathbb C[x,y]\), or an equivalent simultaneous
valuation/support identity for the same \(P,Q\), that also retains the other missing and
exceptional primes and the exact full-J equation. The chart intersection alone contains no such
condition.

**Falsifier for this control.** A verified failure of (1), of either jet quotient
identification, or a finite order \(N\) for which the prescribed boundary data and Jacobian
congruence cannot be lifted would refute the finite-order no-go. The remaining global research
target is distinct: derive a source-ring constraint from \(\mathbb C[x,y]\)-membership and the
complete normalizer that contradicts the seven-root ledger. Neither result is claimed here. No
m=9 exclusion, source realization, counterexample, or JC2 proof follows.
