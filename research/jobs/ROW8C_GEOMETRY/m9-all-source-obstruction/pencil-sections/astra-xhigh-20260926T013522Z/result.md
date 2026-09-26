# A partition-independent infinity remainder, with a sharp scalar-source control

**AUTHOR-LEVEL — genuine narrowing and scoped no-go; independent review required.**
Consumer: `ROW8C_GEOM_CONSUMPTION`, literal distinct-image m=9 carrier only.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The assigned genus-budget mechanism is dominated by the reviewed, repaired
pointwise adjunction identity. Evaluating its *complete seven-branch cluster*
removes the unknown global prime partition from one remaining infinity
condition. If `N=deg G(P,Q)`, the contact of each marked branch with all
unmarked branches at the common source-plane infinity point, divided by its
line-at-infinity order, is exactly `N-46`. A squarefree scalar source polynomial
realizes this geometry at every `N>=46`; a separate exact-J line-factor test
rejects that control. Thus the new condition is explicit but is not an m=9
exclusion or a bound on residue degree.

## Same-source theorem and complete support

Fix one unchanged polynomial pair with nonzero constant Jacobian in the frozen
frame, and put
\[
 F=G(P,Q)=Q^2-P(P+1)^2,\qquad N=\deg F.
\]
Exact-J squarefreeness is a reviewed input. There are six forced simple-root
branches and one forced double-root cusp. Write `m_b=1` for a simple branch,
`m_b=2` for the cusp. Their chart intersection orders with `M_i` are `m_b`,
and their residue indices are all three. The weighted totals on `M_0,M_1`
are respectively four and four. Every one maps to a smooth target point,
outside the two node-normalization fibers `z=+i,-i`.

In the original projective source plane they all lie at `p=[1:0:0]`. Let
`U=y/x`, `V=1/x`, and let `W` be the reduced local union of **every other**
analytic branch of the projective closure of `F=0` at `p`. This includes other
branches of the same global factor as a mark and branches of every other
source factor. Empty `W` has intersection zero. Then, for every marked branch,
\[
 \boxed{I_p(b,W)=2m_b(N-46).}                                      \tag{1}
\]
Consequently `N>=46`, and `W` is empty exactly when `N=46`. No partition of the
marks into retained primes is assumed. Neither `N` nor `m_b` is a residue
map degree, a normal ramification coefficient, or the field degree `mu`.

## Proof: compute the cluster before taking degrees

The exact source charts give
\[
 V=\frac{t^2}{1+rt+t^2w},\qquad U=tV^2,\quad r=0,1.
\]
A simple marked branch has `t` as parameter and `w=a+O(t)`. Its leading
Puiseux expansion, with `v=V^(1/2)`, is
\[
 U=v^5+\frac r2v^6+\left(\frac a2+\frac{r^2}{8}\right)v^7+O(v^8).
\]
It therefore has intrinsic plane delta two and `ord_b V=2`. Distinct marks
on the same chart have distinct `a`; marks on different charts have distinct
`r`. Summing contact with the two Puiseux conjugates gives intersection 12
in the first case and 11 in the second. Higher source coefficients cannot
change these first differences.

The reviewed cusp has intrinsic plane delta 17, `ord_b V=4`, and Puiseux
characteristic `(4;10,17)`. It is on `M_0` at `a=0`, distinct from the two
simple `M_0` parameters. The same conjugate calculation gives intersection
24 with either simple `M_0` branch and 22 with each `M_1` branch. Thus all
pairwise intersections of distinct marked branches are
\[
 I_p(b,b')=m_bm_{b'}\begin{cases}12,&r_b=r_{b'},\\11,&r_b\ne r_{b'}.
 \end{cases}                                                     \tag{2}
\]

For a reduced plane germ the conductor order on a specified normalized branch
is its intrinsic `2 delta`, plus its intersections with every other branch.
For the marked union alone, (2) gives
\[
 c_b^{\rm marked}=86m_b-2:
 \qquad 84\text{ on each simple branch},\quad170\text{ on the cusp}. \tag{3}
\]
In particular the marked union has total delta `(6*84+170)/2=337`.

Now let `f_B` be the actual irreducible source factor containing `b`, with
`F=f_B K_B`, degrees `d,k`, and `d+k=N`. The reviewed full identity on its
projective normalization is
\[
 R_q+A_B+Z_{K_B}=q_B^*[i]+q_B^*[-i]+(N-3)H_B.                    \tag{4}
\]
Here `A_B` is the full plane conductor divisor, `Z_{K_B}` the full homogeneous
cofactor intersection divisor, and `H_B` the full source-infinity divisor.
All points, node multiplicities, poles, and cofactor components remain in (4).
At a mark, `e_b=3` and `ord_b H_B=2m_b`, so
\[
 2+\operatorname{ord}_b(A_B+Z_{K_B})=2m_b(N-3).
\]
The sum `A_B+Z_{K_B}` counts the intrinsic conductor and intersections with
*all* other branches of `F`, independently of which share `f_B`. Its coefficient
is therefore `86m_b-2+I_p(b,W)`. Substitution proves (1). No global RH sum,
arithmetic/geometric genus substitution, or rationality of a retained prime
is used. All divisors away from these marks remain in (4).

## Sharp source-polynomial control, uniformly in the remaining degree

This is one explicit scalar polynomial construction in the original
`C[x,y]`, **not** a pair `P,Q` and not a full-premise counterexample. Put
`t=xy`, `D=x^3 y^2`, and define
\[
 C=x^2(D-1)^2-y,\qquad A_0=(D-1)^2+t^4/8,
\]
\[
 A_1=(D-1-t)^4+\frac{119}{56}t^4(D-1-t)^2+\frac87t^8,
 \qquad F_*=-\frac72(x^4+1)C A_0A_1.                              \tag{5}
\]
It has degree 46 and is squarefree. Exact substitution gives precisely
\[
 F_*|_{M_0}=-\frac7{16}w_0^2(8w_0^2+1),\qquad
 F_*|_{M_1}=-\frac1{16}(56w_1^4+119w_1^2+64).
\]
On `M_0`, after removing a unit, the `C` equation is
`(1+t^2 w)^3 w^2-t^3=0`, the required chart cusp. The six simple branches
come from `A_0,A_1`. At `p` their projective germs are the six factors
\[
 \ell_{r,a}=(1-aV)U^2-rUV^3-V^5,
\]
and the single cusp `(U^2-V^5)^2-U V^11=0`. The `x^4+1` factor is a unit
at `p`. Thus there are exactly the seven marked branches there; (1) is sharp.

For every integer `j>=0` choose distinct nonzero `c_1,...,c_j` and set
\[
 F_j=F_*\prod_{h=1}^j(1-y/c_h).
\]
Each remains squarefree: `F_*(0,c)=7c/2` excludes a common horizontal factor.
It has degree `46+j`, unchanged exact boundary restrictions and marked germs.
Each added line has equation `U-c_h V=0` at `p`, so its intersection with
`b` is `2m_b`. Hence the complete residual in (1) is exactly `2m_b j` for
every mark, for all `j`. This is a uniform proof, not a finite-degree search.
It defeats exclusion from squarefreeness, the two scalar restrictions, the
marked plane germs, and condition (1) alone. It supplies no residue maps,
full normalizer, or complete two-output Jacobian.

## Exact missing source condition: a line factor has quadratic cofactor

A useful full-J discriminator, valid for the same nodal target polynomial in
any source profile, is:

**If an affine line `L` is a factor of an actual `G(P,Q)`, the complementary
factor restricted to `L` has degree exactly two, with two simple zeros.**

Indeed, parameterize `L` by `u`. On it, `z=Q/(P+1)` satisfies `z^2=P`, so
integral closedness of `C[u]` makes `z` polynomial. The map cannot be constant
because the source Jacobian is invertible. Its tangent derivative is
`z'(2z,3z^2+1)`; invertibility makes it nonzero everywhere. Thus `z'` is a
nonzero constant. With `G(P,Q)=l K`, chain rule gives
`K J(P,l)=2 J(P,Q) Q` on `L`. Cancelling `2z` and using the constant tangent
factor of `l` yields `K|_L=constant*(z^2+1)`, proving the assertion.

The control (5) fails this exact condition: on each line `x=a`, `a^4=-1`,
its complementary factor has degree 16 in `y` (degree `16+j` for `F_j`),
not two. Its missing Keller input is therefore independently visible, even
though it is squarefree and saturates the entire marked infinity condition.
This does not prove that an actual unknown source has any line factor.

## First gap, surviving suffix, and next action

The first remaining implication is from one exact two-output polynomial source
to a restriction on the residual germ `W` or its global component maps that
cannot be met by (1). No upper bound on `N`, no prime partition, and no such
component classification follows here. The reviewed full adjunction/RH,
complete pole/contact ledgers, and conditional exhaustive-triplicity cube
contradiction survive unchanged. No m=7 exclusion or JC2 conclusion is claimed.

**Strongest next discriminator:** couple the actual global source factors to
their full normalization maps `z`, including every affine node preimage and
all source-infinity points. If a line factor is forced, its full cofactor
restriction must be quadratic; otherwise a replacement for that restriction
must be proved on the actual nonlinear factor. Another aggregate genus budget
cannot distinguish the explicit arbitrary-degree scalar family above.

**Cross-profile transfer:** the cancellation of same-factor conductor terms
against complementary-factor intersections is general for reduced plane
pullbacks; the quadratic line-factor test uses only constant nonzero J and
this nodal target. The constants 46, 84, 170 and 337 depend on these m=9 charts
and must not be imported into m=7.

Reproducible exact evidence: `oracle.py` and `evidence.json`; run
`timeout 120 python3 oracle.py`. Resultants independently return 12/11/24/22;
a coincident-direction mutation gives 27. The squarefreeness gcd is one.
The oracle uses exact rational arithmetic, polynomial variables `(x,y)` and
`(U,V)`, and the displayed chart localization where `D_i` is a unit. Numerical
local-model choices only calibrate the proof above; no finite computation is
used to universalize intersection orders or exclude degrees. The on-line
Jacobian control is explicitly not a global Keller pair.
`freeze.json` pins all mathematical inputs and the exact artifact patch.
