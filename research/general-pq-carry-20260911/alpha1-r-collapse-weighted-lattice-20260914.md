# Uniform alpha=1 r-collapse by weighted root correction and a lattice no-gap lemma

14 September 2026. POST-B16 generalization lane requested by the user.

**Evidence status: AUTHOR PROOF, independent review pending.** A complete
uniform proof is supplied below. This is not a promotion to the repository's
`PROVED HERE` status: AGENTS.md reserves that for a frozen candidate, an
independent written review, and integration. No independent reviewer, Lean
verification, repository-wide gate, commit, or push is claimed here.

Reading base: `itpplasma/jc2@d8e46b5c2d0d591909fa0cf90309ff5564ac257f`.
Main was rechecked at `372341340eb1a9b6dbd169c1c0dd79d541c112bc`; the connector's
comparison lists no change to the eight requested mathematical input notes.
The latter commit is the proposed patch-application base. This lane makes no
use of its newly added special-family endgame or ODE results.

## Result and exact scope

### Theorem `alpha1_r_collapse`

Let

\[
 b\ge3,\qquad 2\le m<n,\qquad \gcd(m,n)=1,\qquad b\le m+n.
\tag{H0}
\]

Let \(F,G\in\mathbb C[r,w]\), and let \(\epsilon,\kappa\in\mathbb C^*\).
Assume their highest ordinary homogeneous forms are

\[
 F^{\rm top}=(\epsilon rw^b)^m,\quad
 G^{\rm top}=(\epsilon rw^b)^n,
 \quad\deg F=(b+1)m,\quad\deg G=(b+1)n.
\tag{H1}
\]

Assume the literal transverse bounds, including the entire highest rows,

\[
 \deg_w F=bm,\quad [w^{bm}]F=\epsilon^m r^m,
 \qquad
 \deg_w G=bn,\quad [w^{bn}]G=\epsilon^n r^n.
\tag{H2}
\]

Finally assume the **complete** polynomial identity

\[
 J_{r,w}(F,G):=F_rG_w-F_wG_r=-\kappa(r+w)^{b-2}.
\tag{H3}
\]

Then

\[
 \boxed{\deg_r F=m.}
\tag{T}
\]

All coefficients below the displayed top forms are arbitrary subject to these
hypotheses. No nonzero digit, squarefree root, selected Magnus mode, bound on
\(n-m\), or classification of occurring corners is assumed. There is **no
exceptional resonance family** under (H0)--(H3).

The inequality \(b\le m+n\) is an explicit hypothesis of the reviewed H3
note, not an inferred corner classification. It is retained here. Removing
it is not claimed. The word `alpha=1` alone also does not assert the single
source-face pattern: this theorem concerns the reviewed H3 scope with shifted
top form \(rw^b\), not its descriptive multi-root/\(A>1\) extension.

For actual descended H3/H4 charts, (H2) follows from their literal chart and
top forms, by Section 1. Thus the statement does not introduce an unproved
extra support hypothesis. Conversely, the abstract theorem needs only
(H0)--(H3); once those have been supplied it does not use the descent ideal.

### Mathematical delta

Replace the cubic enumeration of squarefree faces and individual digit poles
by the following uniform argument:

\[
\begin{gathered}
\text{first exposed edge beyond }(m,bm)
 \longrightarrow F_{\rm face}=Q^m,\ G_{\rm face}=Q^n,
 \quad\operatorname{ord}_{r=0}Q=1,\\
\text{finite exact root correction of }G
 \longrightarrow J(Q,U)=-\kappa r^{b-2},\quad U\in\mathbb C(r,w),\\
\text{physical rational-function lattice + principal-pole budget}
 \longrightarrow Q\text{ has a single transverse root}
 \longrightarrow Q=\epsilon rw^b.
\end{gathered}
\]

The last conclusion contradicts that this was an edge. The decisive new
invariant is **valuation one along \(r=0\) of the primitive exposed-face
root**. It forces all rational homogeneous centralizer resonances to be
integer powers of that root. The angular ODE alone is insufficient; an exact
countercontrol is given in Section 8.

## 1. Literal descent supplies the transverse bound

Use the actual alpha=1 H4 chart before the final shear. Its primitive root has
form \(D=xC(y)+B(y)\). H4 Theorem 2, at its reviewed scope, says that a
polynomial Keller pair which descends in this chart has \(C(y)=y^b\).
Absorb \(B(0)\) into the chart's \(r\)-translation and write

\[
 r=xy^b+B(y),\quad B(0)=0,\quad\deg B\le b,\quad v=1/y,
 \qquad x=rv^b-\widetilde B(v),\quad
 \widetilde B(v)=v^bB(1/v).
\]

In particular \(\deg\widetilde B\le b-1\). This is a literal rational
coordinate identity. Polynomiality of the transforms is a supplied
hypothesis, not deduced from birationality.

For a source monomial \(x^i y^j\), \(i,j\ge0\), its Laurent image has
highest total-degree term

\[
 r^i v^{bi-j},\qquad\text{of total degree }(b+1)i-j.
\tag{1.1}
\]

Every other term has strictly smaller total degree, since replacing one
\(rv^b\) by \(\widetilde B\) lowers that degree by at least two.
The displayed monomials for different \((i,j)\) are different. Consequently
the maximum of \((b+1)i-j\) on the original polynomial support is exactly
the total degree of its Laurent image: a term at that maximum cannot cancel
with any other leading term or any lower term. For a descended \(F\) of
degree \((b+1)m\), every original support monomial therefore satisfies

\[
 (b+1)i-j\le(b+1)m.
\tag{1.2}
\]

Its largest \(v\)-exponent is at most \(bi-j\). If \(i\le m\), this is at
most \(bm\) because \(j\ge0\). If \(i\ge m\), (1.2) gives
\(bi-j\le(b+1)m-i\le bm\). Thus \(\deg_v F\le bm\).
Equality at exponent \(bm\) can come only from \(i=m,j=0\), so the entire
highest row is a constant times \(r^m\). The specified source-face top form
fixes that constant to \(\epsilon^m\). The same argument applies to \(G\).

The tracked normalization and shear \(v=w+r\) preserve transverse degree
and its highest coefficient; they give exactly (H1)--(H3), with a rescaled
nonzero \(\kappa\). This proves (H2) in the supplied H3/H4 setting. No
coverage, existence of this chart for other corners, or Laurent-to-polynomial
extension is asserted.

## 2. Exact arbitrary-b, arbitrary-m approximate-root digits

Work temporarily over \(K=\mathbb C(r)\) and expand at \(w=\infty\).
Choose the unique formal root

\[
 S=F^{1/m}=\epsilon rw^b(1+O(w^{-1})),\qquad A=[S]_+\in K[w].
\]

Here \([\ ]_+\) retains the nonnegative powers of \(w\). Since
\(S-A=O(w^{-1})\),

\[
 \deg_w(F-A^m)\le b(m-1)-1.
\]

Repeated Euclidean division by the degree-\(b\) polynomial \(A\) gives the
unique exact expansion

\[
 \boxed{F=A^m+\sum_{j=2}^{m}d_j A^{m-j},
 \qquad d_j\in K[w],\quad\deg_w d_j<b.}
\tag{2.1}
\]

There is no \(A^{m-1}\) digit. This is a consequence of the approximate-root
choice, not a deletion of a free coefficient. Every other digit, including
the zero digit, remains available. Neither \(A\) nor \(d_j\) is asserted
polynomial in \(r\); the checker includes an example where they are not.

For any integer \(k\), (2.1) yields the exact formal expansion

\[
 F^{k/m}=\sum_{\boldsymbol e\in\mathbb N^{m-1}}
 {k/m\choose |\boldsymbol e|}
 \frac{|\boldsymbol e|!}{\prod_{j=2}^m e_j!}
 A^{\,k-\sum_{j=2}^m j e_j}\prod_{j=2}^m d_j^{e_j}.
\tag{2.2}
\]

Every normalized digit has strictly positive transverse deficit:
\(jb-\deg_w d_j\ge(j-1)b+1>0\). Therefore every coefficient in (2.2)
depends on only finitely many multi-indices. This is formal local finiteness,
not an analytic convergence assumption or a truncation of the equations.

### Complete high-row form, rederived

Put \(P_k=[F^{k/m}]_+\), \(k\ge0\). The negative tail starts at
\(w^{-1}\), so \(J(F,P_k)\) has transverse degree at most \(bm-2\).
For any \(T=t_j(r)w^j+\text{lower}\in K[w]\), its highest possible
Jacobian row is

\[
 [w^{bm+j-1}]J(F,T)
 =m\epsilon^m r^{m-1}\bigl(jt_j-brt_j'\bigr).
\tag{2.3}
\]

The source (H3) has transverse degree \(b-2<bm-1\). Descending through the
rows of \(G\), (2.3) forces \(t_j=c r^{j/b}\). A nonzero such function is
rational in \(r\) only when \(b\mid j\), as its valuation at \(r=0\)
must be integral. Subtract the corresponding constant multiple of \(P_{j/b}\)
and continue. This finite degree descent proves

\[
 \boxed{G=\sum_{k=0}^n c_kP_k,\qquad c_k\in\mathbb C,\qquad c_n=1.}
\tag{2.4}
\]

All lower modes and the constant are retained. The residual rows below
\(bm-1\) are not discarded. Individual \(P_k\) need not descend or even
be polynomial in \(r\); (2.4) is used over \(K\), while the given complete
\(G\) is polynomial in both variables.

## 3. The arbitrary exposed-face operator

Let \(a,c\) be coprime positive integers. To avoid confusion, these are
**weights**, not the corner parameter alpha or any digit. Make the formal
weighted substitution

\[
 r=t^a,\qquad w=t^c v.
\]

Its coordinate determinant is \(a t^{a+c-1}\). If weighted homogeneous
rational functions pull back to \(t^U h(v)\), \(t^V k(v)\), direct
differentiation gives

\[
 \boxed{J_{r,w}(t^U h,t^V k)
 =\frac1a t^{U+V-a-c}(Uhk'-Vh'k).}
\tag{3.1}
\]

In particular, if \(Q=t^D M(v)\) and a rational correction is
\(R=t^qN(v)\),

\[
 J(Q^m,R)=\frac ma t^{mD+q-a-c}
 M^{m-1}\bigl(DMN'-qM'N\bigr).
\tag{3.2}
\]

These formulas are derived from the coordinate determinant, not by replacing
3 with b in a cubic formula.

### First exposed edge, including the complete G correction

Assume for contradiction that \(\deg_r F>m\). By (H2), \((m,bm)\) is the
unique highest-transverse support point. Define

\[
 \frac ac=\min_{(i,j)\in\operatorname{supp}F,\ i>m}
 \frac{bm-j}{i-m},\qquad\gcd(a,c)=1.
\tag{3.3}
\]

The minimum is attained because the support is finite. Every other monomial
has ordinary degree strictly below \((b+1)m\), by (H1), so \(a>c\ge1\).
Set \(D=a+bc\). The weight of \(F\) is \(mD\), and its face contains
\((m,bm)\) and at least one point with \(i>m\). Points with \(i<m\)
cannot lie on this face, since their transverse exponent is at most \(bm\).

Expand each \(P_k\) around the literal term
\(\epsilon^m r^m w^{bm}\). Every normalized lower monomial has weight
at most zero and strictly negative transverse degree. In a nonnegative
transverse coefficient only finitely many binomial factors can occur.
Consequently

\[
 \operatorname{wt}_{a,c}(P_k)\le kD.
\tag{3.4}
\]

Its weight-\(kD\) angular part has leading transverse term
\(\epsilon^k v^{bk}\), so that part is nonzero. Thus (2.4), including
**all** lower modes, gives \(\operatorname{wt}(G)=nD\). No bound obtained
from F alone is substituted for the face of G.

The highest possible Jacobian weight exceeds the source weight by

\[
 (m+n)D-a-c-(b-2)a
 =(m+n-b+1)a+\bigl(b(m+n)-1\bigr)c>0.
\tag{3.5}
\]

This is where the retained hypothesis \(b\le m+n\) is used.
Let the two polynomial faces be \(H,K\), with angular parts \(h,k\).
Equation (3.1) now forces

\[
 mhk'-nh'k=0,
 \qquad K^m=\text{nonzero constant}\cdot H^n.
\]

Unique factorization in \(\mathbb C[r,w]\), together with
\(\gcd(m,n)=1\), therefore gives, with the branches fixed by the top rows,

\[
 H=Q^m,\quad K=Q^n,
 \quad Q\in\mathbb C[r,w],\quad\operatorname{wt}Q=D.
\tag{3.6}
\]

Its least r exponent is exactly one, its transverse degree is b, and its
highest transverse coefficient is \(\epsilon r\). The lattice equation
for its monomials is thus

\[
 Q=\epsilon r\sum_{\ell=0}^{\lfloor b/a\rfloor}
 q_\ell r^{c\ell}w^{b-a\ell},\qquad q_0=1.
\tag{3.7}
\]

At least one \(q_\ell\), \(\ell>0\), is nonzero. In particular
\(\operatorname{ord}_{r=0}Q=1\). No squarefreeness is asserted. Its angular
polynomial \(M(v)\) has degree b and no \(v^{b-1}\) term because
\(a\ge2\). If M had one distinct root, it would be
\(\epsilon(v-\alpha)^b\), and the missing coefficient would force
\(\alpha=0\). That would make Q monomial. Hence this exposed Q has at
least two distinct transverse roots.

## 4. Every global rational homogeneous resonance

### Lemma 4.1: valuation-primitive centralizer

Let Q be as in (3.6)--(3.7), and let nonzero
\(R\in\mathbb C(r,w)\) be weighted homogeneous of integer weight q.
If \(J(Q,R)=0\), then

\[
 q=kD\quad(k\in\mathbb Z),\qquad R=\eta Q^k\quad(\eta\in\mathbb C^*).
\tag{4.1}
\]

**Proof.** The Euler equations and the Jacobian equation give
\(DQ\,dR=qR\,dQ\). Hence both partial derivatives of \(R^D/Q^q\) vanish,
so this rational function is a nonzero complex constant. Taking the
valuation of that identity along the prime divisor \(r=0\) gives

\[
 D\operatorname{ord}_{r=0}R=q\operatorname{ord}_{r=0}Q=q.
\]

Thus \(q/D\) is an integer k. Substituting it in the differential identity
shows \(d(R/Q^k)=0\), proving (4.1). This includes k negative and k zero.
There is no assumption that Q is irreducible. QED.

This classifies all *global rational homogeneous kernel weights*. At an
individual root of M, other apparent local resonances exist; they are not
incorrectly equated with (4.1). Section 6 retains and handles them.

## 5. Finite approximate-root correction to the actual source layer

Introduce an **auxiliary formal parameter** z and the complete scaled pair

\[
 F_z=F(z^a r,z^c w),\qquad G_z=G(z^a r,z^c w).
\]

They lie in \(\mathbb C(r,w)((z^{-1}))\), with leading terms
\(z^{mD}Q^m,z^{nD}Q^n\). In this complete Laurent-series field define

\[
 S_z=z^D Q\left(\frac{F_z}{z^{mD}Q^m}\right)^{1/m},\qquad S_z^m=F_z.
\tag{5.1}
\]

The parenthesized factor is \(1+O(z^{-1})\). Every coefficient of every
integer power \(S_z^k\), including negative k, is a rational function of
r,w and is computed by finitely many terms. A coefficient of \(z^q\) is
weighted homogeneous of weight q. Moreover
\(J(F_z,S_z^k)=0\) exactly as a formal identity.

By the chain rule, the full scaled Jacobian is

\[
 J(F_z,G_z)=-\kappa z^{a+c}(z^a r+z^c w)^{b-2}.
\tag{5.2}
\]

Its highest z exponent is \(L_*=(b-1)a+c\), with coefficient
\(-\kappa r^{b-2}\). Put

\[
 q_*=L_*-mD.
\tag{5.3}
\]

Start with \(E=G_z\). Suppose its largest exponent q is greater than
\(q_*\), and let its nonzero leading coefficient be R_q. Equation (5.2)
forces \(J(Q^m,R_q)=0\); there is no source term at exponent \(mD+q\).
Lemma 4.1 gives \(q=kD\), \(R_q=\eta Q^k\). Replace E by

\[
 E-\eta S_z^k.
\tag{5.4}
\]

This preserves the exact Jacobian and strictly lowers its largest integer
z exponent. It does **not** set a coefficient of the original G to zero.
Every encountered constant is retained in the finite sum of subtracted
terms, including any constant or negative-power mode.

The process takes at most \(nD-q_*\) steps: the leading exponent starts
at nD, strictly decreases by at least one, and the loop stops at a fixed
integer threshold. If E became zero or its leading exponent fell below
\(q_*\), its Jacobian with \(F_z\) could not have the nonzero coefficient
at \(L_*\) required by (5.2). Thus its first remaining layer is exactly
\(z^{q_*}R\), and

\[
 J(Q^m,R)=-\kappa r^{b-2}.
\tag{5.5}
\]

Set \(U=mQ^{m-1}R\). It is rational and weighted homogeneous, and satisfies

\[
 \boxed{J(Q,U)=-\kappa r^{b-2},\qquad
 \operatorname{wt}U=\lambda=(b-2)a-(b-1)c.}
\tag{5.6}
\]

This is the general approximate-root correction / digit-absorption step.
There is no unbounded iteration over binomial digits: the actual source
layer supplies the stopping threshold. It simultaneously accommodates all
mixed digits and every lower mode of G.

**Scope guard.** (5.4) is an operation inside an auxiliary formal field,
used to prove a necessary rational identity. It is not a polynomial target
automorphism, not a replacement of the given pair, not a degree reduction
of a Keller map, and not a claim that negative root powers descend.

## 6. Principal-pole/no-gap lemma, with every resonance retained

Write \(Q=t^D M(v)\), \(U=t^\lambda N(v)\). Equations (3.1), (5.6) give

\[
 \boxed{D M N'-\lambda M'N=-a\kappa,\qquad N\in\mathbb C(v).}
\tag{6.1}
\]

Let \(\gamma=\lambda/D\). A crucial strict inequality is

\[
 \gamma+1=\frac{(b-1)a+c}{D}>0.
\tag{6.2}
\]

### 6.1 Finite poles, including repeated roots

N has no pole away from a root of M: differentiation of such a pole in
\(DMN'\) would have one higher order than any term in \(\lambda M'N\).

Let a root of M have multiplicity e, and suppose N has a pole of order l.
Write their leading local terms as \(u_0\xi^e\), \(v_0\xi^{-l}\), with
\(u_0v_0\ne0\). The principal term on the left of (6.1) is

\[
 -D(l+\gamma e)u_0v_0\,\xi^{e-l-1}.
\tag{6.3}
\]

If \(l\ge e\), then \(l+\gamma e\ge e(1+\gamma)>0\), and (6.3) is a
nonzero pole, impossible for the constant right side. Therefore

\[
 l\le e-1\quad\text{at every root.}
\tag{6.4}
\]

This proves the needed principal-pole lemma **without** squarefreeness.
The apparent local resonance \(\gamma=-l/e\) is explicitly retained.
When \(\gamma>-1\), every such positive l is smaller than e and lies
inside (6.4); it is not silently removed. No local coefficient at such a
resonance is asserted zero.

If M has s distinct roots, the reduced denominator of N consequently divides

\[
 H=M/\operatorname{rad}(M),\qquad\deg H=b-s.
\tag{6.5}
\]

Every permitted local resonance is included in this one denominator budget.

### 6.2 Infinity and its exact physical-lattice resonance

Let k be the largest exponent in the Laurent expansion of N at infinity.
If \(k\ne b\gamma\), the leading coefficient on the left of (6.1) is
nonzero and has degree \(b+k-1\). Hence

\[
 k=1-b.
\tag{6.6}
\]

The only remaining possibility is the infinity resonance \(k=b\gamma\).
It cannot be removed merely because k is integral: that inference is false
for arbitrary rational angular functions (Section 8).

Use the fact that U is a rational function of the **original two variables**.
The substitutions \(r=t^a,w=t^c v\) and
\((t,v)\mapsto(\zeta t,\zeta^{-c}v)\), \(\zeta^a=1\), represent the same
r,w. Thus a nonzero leading angular term \(v^k\) in
\(U=t^\lambda N(v)\) must satisfy

\[
 a\mid(\lambda-ck).
\tag{6.7}
\]

At the infinity resonance,

\[
 \frac{\lambda-ck}{a}
 =\frac{\lambda-cb\lambda/D}{a}=\frac\lambda D=\gamma.
\]

Therefore \(\gamma=h\in\mathbb Z\); (6.2) makes \(h\ge0\).
Subtract the unique constant multiple of \(M^h\) that cancels the leading
term of N. This is the homogeneous kernel \(U\mapsto U-\eta Q^h\), so
(6.1) remains unchanged. It adds no finite pole and strictly lowers the
infinity degree. The result is nonzero because the right side is nonzero;
its leading degree is no longer \(b\gamma\), and hence is (6.6).

Thus every physical infinity resonance is absorbed. Its exact weight equation
is

\[
 \boxed{(b-2-h)a=(b(h+1)-1)c,\qquad h\in\mathbb Z_{\ge0}.}
\tag{6.8}
\]

For fixed b the equation itself implies \(h\le b-3\). No particular b or h
is omitted; (6.7)--(6.8) prove the absorption uniformly.

### 6.3 No-gap conclusion

After the possible one-time infinity absorption, N remains nonzero, its
denominator divides H, and \(\deg_\infty N=1-b\). Consequently
\(HN\) is a polynomial of degree

\[
 \deg(HN)=(b-s)+(1-b)=1-s.
\tag{6.9}
\]

If \(s\ge2\), this is negative, impossible for a nonzero polynomial.
Therefore (6.1) has no physical rational homogeneous solution when M has
at least two distinct roots. This handles every simple or repeated finite
root, every apparent fractional local resonance, and every integral infinity
resonance at once. It is a pole/degree proof, not a finite computation.

## 7. Closure of the uniform collapse proof

The assumed offending support supplied an exposed Q whose angular polynomial
has at least two distinct roots (Section 3). Finite root correction supplied
a physical rational homogeneous U solving (5.6) (Section 5). The no-gap lemma
of Section 6 rules this out. Thus no offending support point exists, and
\(\deg_r F\le m\). The fixed monomial \(r^m w^{bm}\) gives the opposite
inequality, proving (T).

There is no coefficient-stratum enumeration hidden in this last step. A
finite support supplies an actual first edge; all its coefficients and root
multiplicities are allowed. The finite well-founded induction is (5.4).
Its contradiction excludes **all** coefficients of r-degree greater than m,
not merely the finitely many examples used in the checker.

### Resonance inventory and disposition

| Location | Exact exceptional condition | Disposition in the proof |
|---|---|---|
| Original high-w row | j divisible by b | Keep the constant multiple of P_(j/b); finite high-row descent, Section 2. |
| Coupled ordinary leading face | m h k' - n h' k = 0 | Factor both complete faces by coprimality; no F-only face shortcut. |
| Above-source weighted correction | q=kD, k any integer | Subtract the exact auxiliary S_z^k; all constants retained; finitely many steps. |
| Local finite root of multiplicity e | gamma=-l/e | Retain it; gamma>-1 places it within the e-1 pole budget. |
| Infinity | deg N=b gamma | Physical lattice forces gamma=h>=0 integral; absorb M^h exactly. |
| All remaining finite-root configurations | At least two distinct roots | Pole budget and infinity degree contradict (6.9). |
| One distinct root | No contradiction to companion equation alone | Missing v^(b-1) coefficient makes the first face monomial, contradicting its selection as an edge. |

## 8. Hostile controls and sharpness

The checker uses literal differentiation and an independent standard-library
Fraction/Laurent oracle. It does not import any earlier repository checker.

**Essential new non-lattice control.** Take
\(b=4,a=16,c=7,D=44,\lambda=11\), \(M=v^4+1,N=v\). Then

\[
 44MN'-11M'N=44.
\]

M has four distinct roots and N is rational. Thus the statement "(6.1) alone
forces a single root" is **FALSE-AS-STATED**. It survives the unconstrained
angular equation exactly as it should. It is not a physical counterexample:
(6.7) would require \((11-7)/16=1/4\) to be an integer. Also the proposed Q
would contain \(r^{11/4}\), rather than be a polynomial in r,w. Both defects
are kept visible. The physical-lattice version, not the false angular-only
version, is the lemma used above.

**Primitive-valuation guard.** For \(Q_0=r(w^4+r)\),
\(J(Q_0^2,Q_0)=0\). Relative to \(Q_0^2\), the kernel contains a
half-power, because its r-valuation is two. Thus valuation one in Lemma 4.1
is essential and is derived from the actual first edge, not postulated.

**One-root survivor.** For every \(b\ge3\),

\[
 Q=rw^b,\qquad U=\frac{r^{b-2}w^{1-b}}{b^2-b-1}
 \quad\Longrightarrow\quad J(Q,U)=-r^{b-2}.
\]

The no-gap lemma does not incorrectly exclude its sole-root stratum. This
is a rational companion control, not a descended polynomial Keller pair.

| AGENTS control | Exact test and first failed theorem hypothesis |
|---|---|
| Abhyankar weight (1,0) | C=x^2 y(y+1)^3, D=xy(y+1), J(C,D)=C; the y multiplicities 1 and 3 are not even. Its nonzero high source is retained; the zero-leading-Jacobian inference (3.5) does not apply. No perfect-power conclusion is drawn. |
| Completion f+alpha w | With f=r^p, g=r^(p+1), G=g+alpha (p+1)rw/p, J=-alpha^2(p+1)w/p exactly. The literal original F contains alpha/y and fails descent. This chart-only control also lacks the theorem's specified transverse top forms. |
| max finite-row family | phi_N(z)=1+(-1)^N z^(N+1), F_N=r^p+alpha w phi_N(rw), G_N=r^(p+1)+alpha (p+1)rw phi_N(rw)/p. Both descend in the literal cubic control chart. J=-kappa w[1+(N+3)(-1)^N(rw)^(N+1)+(N+2)(rw)^(2N+2)]; the first defect is row N+2. Wrong prescribed top forms and nonzero later source rows are retained. |
| (32,48) near-Keller | Reconstructed from the literal T1/T2 lifts in gcd16-corner-normalization-and-controls.md, (8). It descends and has both recorded leading faces; J_0=0, J_1=108, J_2(0)=-1683/8, J_11=486r^4, J_12=J_13=J_14=0. The full source hypothesis fails; it is not cut using only extreme rows. |
| Extreme-row | Both roots of 6 tau^2-5 tau+324=0 are retained. J_0=0, J_1=108, J_5=0, but J_2(0)=36(9 tau-5) is nonzero at both roots. Descent passes; complete source fails. |
| Actual automorphisms | P=x+y^ell, Q=y+P^k: J=1 and all four inverse identities pass. The corresponding chart first component has a negative transverse power, so polynomial chart descent and the prescribed tops fail. No automorphism is excluded. |
| Jacobian-zero compositions | Q^m,Q^n with nonlinear r support retain J=0, even when the abstract top and transverse bounds hold. The genuinely descended composition of the repository's H also has J=0. The nonzero source layer required in Section 5 is absent. |

The controls are used only to test the present implication. This lane does not
work on their unrelated source-cusp, special B16 family, or global-comparison
programmes.

## 9. Implication classifications and evidence boundary

In the following table `PROVED HERE (manuscript)` means a complete derivation
is written above, not a repository promotion. The whole new result remains
**AUTHOR PROOF, independent review pending**, under AGENTS.md.

| Major implication | Mathematical classification | Provenance / qualification |
|---|---|---|
| Actual descended alpha=1 chart -> C(y)=y^b | QUOTED-CHECKED at its reviewed scope | H4 Theorem 2; no occurrence or coverage assertion. |
| Literal source support + total top -> transverse bounds | PROVED HERE (manuscript) | Section 1, with original polynomiality and B(0)=0 explicitly retained. |
| Arbitrary b,m -> exact approximate-root digits | PROVED HERE (manuscript) | Section 2; over C(r), not a descent claim. |
| Complete high rows -> all-mode constant root-projection form | PROVED HERE (manuscript) | Equations (2.3)--(2.4), no lower mode suppressed. |
| First exposed face -> common polynomial root Q with ord_r Q=1 | PROVED HERE (manuscript) | Section 3; uses the full source, both tops, coprimality and b<=m+n. |
| Rational homogeneous kernel -> integer Q-power | PROVED HERE (manuscript) | Lemma 4.1; divisor r=0 is load-bearing. |
| Full source -> rational homogeneous companion | PROVED HERE (manuscript) | Finite exact correction, Section 5. |
| Companion + physical lattice -> single transverse root | PROVED HERE (manuscript) | Sections 6.1--6.3, including all resonances. |
| First edge impossible -> deg_r F=m | PROVED HERE (manuscript) | Section 7; no finite test is used as a premise. |
| Angular ODE alone -> single root | FALSE-AS-STATED | The 44MN'-11M'N=44 control. |
| This note -> repository PROVED HERE promotion | OPEN review/integration gate | No independent reviewer or full repository gate was available in this run. |
| Accepted collapse + reviewed H3 -> collapsed residual system and one root of F_m^(1/m) | CONDITIONAL on acceptance of this new proof; reviewed consumer already PROVED HERE at scope | H3 R5(i)--(iii). This coefficient root is not a GGV source-face root. |
| Collapsed residual system -> no Keller pair for every b,m,n | OPEN | The general-b pole-order cascade/endgame is not proved here. |
| All alpha=1 corners occur in these polynomial charts | OPEN / outside this task | No H6 or unproved classification is used. |

No independent gap was found in the author's self-audit of Sections 1--7.
This is not a claim of independent validation. The most important review
points are the support-to-depth lemma, both-face extraction, the valuation-one
centralizer, exact formal correction with negative k allowed only
auxiliarily, and the physical-lattice step at infinity.

## 10. Tests, integration, and the first remaining blocker

Commands (from the directory containing the files):

```sh
python3 -B check_alpha1_r_collapse.py
python3 -B probe_alpha1_r_collapse_companions.py
```

The first passes **4,490 counted exact checks**: 884 descent/degree checks,
26 digit checks, 60 projection checks, 120 high-row checks, 144 weighted
operator checks, 70 pole checks, 3,092 resonance-arithmetic/absorption checks,
86 hostile-control checks and 8 exact root-correction checks. It includes
38 integral infinity-resonance weight triples in its finite test range.
Counts include elementary parameter-grid identities; their quantity is not
the evidential basis of the uniform theorem.

The separate falsification probe passes **254 fixed physical companion
systems**, with rational linear consistency checked by both SymPy and an
independent Fraction-based Gaussian elimination. It also retains the
non-lattice angular countercontrol. These fixed computations can falsify a
lemma; they do not prove the theorem for other b,m,n or coefficients.

The scripts use Python standard library plus SymPy (tested with 1.14.0).
The main checker changes no files unless `--report PATH` is supplied. No
upstream checker, Groebner certificate, floating-point calculation, external
model, or previously claimed collapse result is imported into the proof.

**First remaining mathematical blocker, after acceptance:** the full
general-b collapsed residual endgame of reviewed H3 R5(iv), with source

\[
 J_{s,w}(F,G)=-\kappa\frac{(s+Mw-T_0)^{b-2}}{M^{b-1}},
 \qquad M=c(w-\alpha)^b.
\]

For b>m the b-m inhomogeneous coefficient ODEs above the m-1 moment rows
must still be retained. The lower moment integrability and pole-order cascade
are not supplied by collapse. No unrestricted JC2, corner coverage,
non-descending chart, special-family equality endgame, or other excluded
lane is claimed closed.

**Operational limit:** the GitHub connector provided reads, while the local
Git clone failed DNS resolution and no write/commit action was available.
Accordingly the delivery is an additions-only, base-pinned patch plus this
review bundle. There was no branch creation, commit, push, change to PLAN,
change to the proof graph, or repository-wide gate. The integration handoff
contains proposed AUTHOR-PROOF-only status/graph entries; they have not been
applied and are not an alternate live dashboard.

## Input provenance

All paths below are relative to `research/general-pq-carry-20260911/`, unless
qualified. Historical text inside a note is read under its current reviewed
header, not treated as a new promotion.

* `h3-uniform-corner-residual-opus-20260914.md`, H1--H3, Theorem R5, Sections
  3--7: exact single-source-face scope, source, degree inequality, conditional
  collapsed consumer and remaining endgame.
* `h4-uniform-descent-support-opus-20260914.md`, Theorem 2, Sections 1, 3,
  5--6: literal chart, C=y^b necessity under actual descent, Taylor constraints.
* `m3-weighted-collapse-and-pole-endgame.md`, Sections 1--3b: cubic weighted
  face/pole mechanism and its lower-mode constraints; not a premise of the
  uniform proof.
* `uniform-two-n-emptiness-author-proof.md`, Lemmas S/T and Section 7:
  finite projection/weight interchange, rational high-row induction, exact
  controls. The present note rederives the needed versions for arbitrary b,m.
* `s-coordinate-reduction.md` and `finite-moment-coordinates-all-m.md`:
  conditional collapsed coordinate system and reviewed moment consumer;
  neither is applied before collapse.
* `chart-polygon-consequences.md`, Sections 1--3 and corrected Section 8:
  literal support transport and the warning against an unjustified E_1=0
  generalization. Section 1 above gives the required general-b support proof.
* `delta-three-maximal-face-classification.md`, primitive-root/birationality
  sections and controls: polynomial primitive root is not polynomial descent.
  No classification theorem from that file is used to select corners here.
* `gcd16-corner-normalization-and-controls.md`, (5)--(8), and
  `laurent-row-system-and-extreme-row-control.md`, explicit CONTROL/DEFECT and
  max-family formulas: hostile controls only.
* `AGENTS.md`, `PLAN.md` H3/H4, relevant `docs/proof-graph.yaml` nodes:
  evidence contract and the distinction between proved conditional consumers
  and unconstructed hypotheses.
