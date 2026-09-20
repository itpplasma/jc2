# M2 repaired: UFD pullback, smooth endpoint separation, and the exact section-algebra defect

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Initial current main inspected through \`05d79e66\`. This note repairs the proposed
M2 "factorization deficit" route and pushes it to its first genuinely
source-global obstruction. It consumes the reviewed retained/missing endpoint,
the Zariski--Main finite normalizer, the reviewed divisor/norm matrix, and the
retained symbolic-ideal theorem only at their recorded scopes. It does not
claim unrestricted JC2.

## 1. The naive degree-deficit wording is false

Let
\[
P_m=\alpha H^r,\qquad Q_n=\beta H^s,
\]
be the highest ordinary homogeneous parts of a polynomial Keller pair, with
\(m=rD,n=sD\), \((r,s)=1\). Give target variables weights
\(\operatorname{wt}(U)=r,\operatorname{wt}(V)=s\). For a target polynomial
\(h(U,V)\), let \(h_W\) be its highest target-weight part.

The highest ordinary homogeneous part of \(h(P,Q)\) is
\[
h_W(\alpha H^r,\beta H^s).
\]
The kernel of
\[
\mathbf C[U,V]\longrightarrow\mathbf C[H],\qquad
U\mapsto\alpha H^r,\quad V\mapsto\beta H^s
\]
is the principal prime
\[
\bigl(\beta^rU^s-\alpha^sV^r\bigr).
\]
Hence
\[
\deg h(P,Q)=DW
\]
unless \(h_W\) is divisible by this binomial. If it is divisible, the highest
source degree cancels and lower target/source layers must be examined.

Thus the quantity "predicted degree minus actual degree" is a cancellation
depth, not the intersection number with the line at infinity. The projective
closure of the actual affine polynomial \(h(P,Q)\) meets the line at infinity
with total intersection degree equal to its **actual** degree. No argument below
uses the false deficit identification.

This also explains why the already-developed finite cancellation /
approximate-root machinery is the correct algebraic treatment of highest-form
cancellation.

## 2. Fixed actual source record

Let
\[
X=\operatorname{Spec}B=\mathbf A^2
 \hookrightarrow Y=\operatorname{Spec}S
 \xrightarrow{\pi} T=\mathbf A^2
\]
be the Zariski--Main finite normalizer of a hypothetical nonproper polynomial
Keller map. Thus \(B=\mathbf C[x,y]\), \(\pi|_X=(P,Q)\), and \(\pi|_X\) is
étale.

Let \(E\subset Y\setminus X\) be an actual missing prime and let
\[
q\in E\cap\overline C\setminus X
\]
be a reviewed retained/missing endpoint over a finite multibranch value \(p\).
Here \(C\subset X\) is an actual retained source divisor.

The new result below concerns a smooth point \(q\in Y\), a smooth analytic
branch of the target curve through \(p\), and the case in which no second
missing boundary component passes through \(q\). In particular it applies to
the reviewed \(g=1\) root-chart sector, where the missing boundary is smooth
and the boundary components are disjoint.

## 3. Same analytic branch cannot carry both the missing and retained divisor

**Theorem (smooth same-branch endpoint exclusion).**
Let \(q\in Y\) be smooth. Let \(D^\mathrm{an}\subset(T,p)\) be a smooth analytic
target branch with local equation \(u=0\). Suppose

1. \(E\) is the unique missing boundary component through \(q\);
2. \(E\) lies in the pullback of \(D^\mathrm{an}\) with multiplicity \(e\ge1\);
3. a distinct retained divisor \(C\) through \(q\) also maps to
   \(D^\mathrm{an}\);
4. \(\pi\) is finite and generically separable, so \(E\to D^\mathrm{an}\)
   is generically nonconstant; and
5. \(\pi\) is étale on \(X\).

Then these assumptions are incompatible.

### Proof

Choose analytic coordinates \(s,t\) at \(q\) with \(E=(s=0)\), and a second
target coordinate \(v\). Since the retained divisor is generically étale, its
multiplicity in the reduced target pullback is one. Including any additional
retained factors through \(q\) in one reduced local equation \(c(s,t)\), we can
write
\[
u\circ\pi=s^e c(s,t)A(s,t),                         \tag{3.1}
\]
where \(A\) is a unit, \(c(q)=0\), and \(s\nmid c\).

Write \(V=v\circ\pi\). Its Jacobian determinant is
\[
J_{s,t}(u\circ\pi,V)
 =s^{e-1}R(s,t),                                    \tag{3.2}
\]
where, after retaining the unit contribution explicitly,
\[
R(0,t)=e\,c(0,t)A(0,t)V_t(0,t).                     \tag{3.3}
\]

At the generic point of \(E\), the transverse ramification order is exactly
\(e-1\). Therefore \(R\) is not divisible by \(s\). But at \(q\),
\(c(0,0)=0\), hence
\[
R(q)=0.
\]
So \(R=0\) contains a codimension-one germ through \(q\) distinct from \(E\).

Every codimension-one ramification component meeting \(X\) is impossible
because \(\pi|_X\) is étale. Hence this extra ramification divisor must be a
missing boundary component. This contradicts uniqueness/disjointness of the
missing boundary through \(q\). QED.

The proof does not use transversality of \(C\) and \(E\); tangency merely
changes the germ \(c\).

## 4. Consequences for the reviewed endpoint

At a smooth \(g=1\) endpoint, if the selected target branch is smooth, the
retained divisor supplied by the endpoint theorem cannot map to that same
analytic target branch.

Therefore a surviving smooth endpoint over a multibranch value is necessarily
**cross-branch**:

\[
\boxed{\text{missing sheet on one analytic target branch, retained sheet on
another analytic branch through the same target point}.}                 \tag{4.1}
\]

In particular, a smooth unibranch target germ cannot support such an endpoint.
A singular unibranch cusp is not covered by the word "smooth" here and must
retain its separate Puiseux/quotient analysis.

For the fixed nonmonic \(e=4,g=1\) survivor, this removes every smooth
same-branch realization. Its finite endpoint must be realized by branch
switching at an actual multibranch target value.

## 5. Exact cross-branch control: local geometry alone cannot finish

The conclusion (4.1) is sharp locally. Take
\[
\pi:(s,t)\longmapsto(u,v)=(s^e,t)
\]
and remove \(E=(s=0)\) from the source. The map is étale on the resulting
open surface. Let the target reduced curve be the node
\[
uv=0.
\]
Then \(E\) maps to the branch \(u=0\), while the retained curve \(C=(t=0)\)
maps to the other branch \(v=0\), and their closures meet at the origin.

Thus cross-branch endpoint incidence is compatible with every local
Jacobian calculation. This control has the nonconstant unit \(s\) on the open
source and is not \(\mathbf A^2\). It shows exactly why the remaining
contradiction must use global polynomial-plane realization.

## 6. The symbolic retained ideal records the missing branch exactly

Now take a reduced target equation \(d\) containing all components of the
actual nonproper-value locus, and use the already established retained
filtration
\[
J_k=S\cap d^kB.
\]
At a smooth cross-branch endpoint as above, use local target coordinates with
the two branches \(uv=0\). Then, up to units,
\[
d\circ\pi=s^e c,                                        \tag{6.1}
\]
where \(c=0\) is the product of all non-\(E\) retained branch germs through
\(q\).
The reviewed symbolic/localization theorem gives
\[
(J_k)_q=(c^k).                                           \tag{6.2}
\]
Consequently
\[
(d^k)_q=s^{ek}c^k\cdot(\text{unit}),                    \tag{6.3}
\]
so the quotient between the principal target pullback and the retained
symbolic generator is **exactly the missing divisor to order \(ek\)**.

This is the precise M2 replacement for the vague phrase "factorization
deficit". The defect is not a degree difference: it is a divisorial
section-algebra defect supported on the missing boundary.

## 7. The whole polynomial plane is recovered from this filtration

Assume \(d\) vanishes on every target nonproper component, so every missing
prime \(E_i\) has
\[
e_i=\operatorname{ord}_{E_i}(d)>0.
\]
Then
\[
\boxed{
B=\bigcup_{k\ge0}d^{-k}J_k.
}                                                           \tag{7.1}
\]

### Proof

The inclusion from right to left is immediate from
\(J_k\subset d^kB\).

Conversely take \(b\in B\). Choose \(k\) large enough that
\[
\operatorname{ord}_{E_i}(b)+ke_i\ge0
\]
for every missing height-one prime. The function \(bd^k\) is regular on
\(X\) and has nonnegative valuation at every missing height-one prime. Since
\(Y\) is normal,
\[
S=\bigcap_{\operatorname{ht}\mathfrak p=1}S_{\mathfrak p}
\]
inside the common function field, so \(bd^k\in S\). It also belongs to
\(d^kB\), hence to \(J_k\). Therefore
\(b=d^{-k}(bd^k)\in d^{-k}J_k\). QED.

Because \(B=S[x,y]\), one may choose a single \(k\) such that
\[
a=d^kx\in J_k,\qquad b=d^ky\in J_k,
\]
and then
\[
\boxed{
B=S[a/d^k,b/d^k].
}                                                           \tag{7.2}
\]

Thus the full \(\mathbf A^2\) source is a two-section realization of the
retained symbolic filtration. This is an actual source theorem, not a finite
power experiment.

## 8. The two sections satisfy an exact logarithmic Jacobian identity

With
\[
a=d^kx,\qquad b=d^ky,
\]
the equality \(dx\wedge dy=dP\wedge dQ\) becomes
\[
\boxed{
d\,da\wedge db-kb\,da\wedge dd+ka\,db\wedge dd
   =d^{2k+1}\,dP\wedge dQ .
}                                                           \tag{8.1}
\]

The identity is an equality in \(\Omega_B^2\); its left-hand 2-form is
regular over the finite normalizer because \(a,b,d\in S\), while the right
side has its exact boundary order fixed by the finite map.

Equation (8.1), together with (6.2)--(7.2), is a concrete source-global
replacement for the earlier request for an unspecified "section-algebra
obstruction":

> find two sections \(a,b\in J_k\) which generate the polynomial open
> \(B=S[a/d^k,b/d^k]\), satisfy the Keller two-form identity (8.1), and whose
> local retained generators at every cross-branch endpoint have the exact
> missing quotient (6.3).

Any universal contradiction may now be formulated entirely inside this one
finite normalizer and its retained symbolic filtration.

## 9. Why class group or principal divisors alone still do not close it

The reviewed class-group identity
\[
\operatorname{Cl}(Y)\simeq\bigoplus_i\mathbf Z[E_i]
\]
does not make \(J_k\) principal. In fact the nonzero boundary class is exactly
why a local generator \(c^k\) need not globalize.

Likewise the reviewed signed divisor/norm equations permit compatible signed
rows. Therefore neither (6.3) nor (7.1) alone is a contradiction.

The genuine remaining M2 theorem is now narrower:

\[
\boxed{
\begin{array}{c}
J_k=S\cap d^kB,\quad
B=S[a/d^k,b/d^k]\simeq\mathbf C[x,y],\\
\text{cross-branch endpoint defects }d^k/c^k=s^{ek},\\
\text{and the exact two-form identity (8.1)}
\end{array}
\Longrightarrow
\text{no nonempty missing boundary}.
}                                                           \tag{9.1}
\]

Equivalently, construct a branch selector from the two global sections
\(a,b\) and prove that its divisor/monodromy cannot realize the finite
identification cycle. This is a global gluing problem; the local node control
shows it cannot be replaced by another Laurent cancellation calculation.

## 10. Relation to the maximal-gap/Chebyshev continuation

In the primitive maximal-semigroup-gap lane, finite target cancellation has
already reduced the A-series survivor to
\[
W(U,V)=V^2-T_s(U)
\]
with an explicit polynomial normalization of one source line. The target
pencil itself is real: it is not the contradiction.

The present M2 reduction says what an extension of that source-line record
would additionally have to realize: its multibranch collisions must lift as
cross-branch retained/missing endpoints, and the associated retained symbolic
filtration must admit two global sections satisfying (7.2)--(8.1).

Thus an unbounded search for another target multiplier is not the next step.
The next useful calculation in that lane is the **two-section extension /
branch-selector problem on the actual source**.

The Chebyshev/ADE reduction remains AUTHOR-level at its recorded scope and is
not used here to claim universal coverage.

## 11. Review targets and exact status

Fresh review should check:

1. the kernel/degree statement in section 1;
2. the same-branch ramification proof, including tangent retained germs;
3. the cross-branch local control;
4. the directed-union proof (7.1);
5. the two-section generation (7.2);
6. the differential identity (8.1);
7. that no class-group principality or branch-selector existence is silently
   assumed.

No new graph promotion is claimed.

**Strategic verdict:** M2 is no longer an undefined degree deficit. It reduces
the smooth \(g=1\) survivor to a cross-branch finite-identification problem and
packages the missing/global distinction into one exact retained symbolic
filtration with two polynomial-plane generators. The first unsupported
implication is precisely (9.1).
