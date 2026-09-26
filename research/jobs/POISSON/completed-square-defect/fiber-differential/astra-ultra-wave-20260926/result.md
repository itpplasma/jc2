# Generic-fiber rational exactness obstruction for section 4A

MODE / RESULT: DISCOVER / exact whole-family no-go, pending independent review.
Consumer: POISSON_CANDIDATE_ADMISSION. Worker: fiber-differential.

## Frozen claim and scope

Use the frozen proposal section 4A, base
`fee96b67c543684cac7a329bba8dca8c3d714fb7`, proposal SHA256
`d209784b7d5745dd93eeb301cbf77397416de316ace4f27ed58a77b820cf9eab`.
Its author theorems are not premises. Let

    F = H/q² + (qA+B)² + C,
    H = λw³(w−1), A=w−v, B=aw+b,
    C=c₀+c₁w+c₂w²+c₃w³.

All parameters are complex constants. Assume λ≠0. This includes the exact
requested stratum λbv≠0, v≠1, C nonconstant; the proof needs no additional
restrictions on a,b,v,C. The native bracket is
`{F,G}=q²(F_qG_w−F_wG_q)` on C(q,w).

**Claim.** There is no G in C(q,w) satisfying {F,G}=1. Thus, in particular,
there is no native polynomial mate in
`B₂=C[q,w,r]/(q²r−w(w−1))`.

The proof constructs the actual time differential on a normalized generic
fiber. It has exactly one double pole and zero residues, but is not exact.
The geometric reason is a separate nonzero holomorphic differential on the
same connected component. No finite-support bound or critical resultant is
used, and no theorem in the proposal is assumed.

## 1. Exact differential and component choice

Let k be an algebraic closure of C(t), with t transcendental, and put

    P=q²(F−t)=A²q⁴+2ABq³+(B²+C−t)q²+H.

On P=0, **P_q=q²F_q**, not qF_q. Consequently the time differential is

    η = dw/P_q = −dq/P_w.

For a rational mate, restriction to a generic-fiber component gives dG=η.
The differential used as a holomorphic witness below is instead

    ω=qη=q dw/P_q=−q dq/P_w.

The factor q is essential: ω is not the time differential.

The generic fiber is smooth on q≠0. Indeed, on the smooth surface
Spec C[q,q⁻¹,w], the critical locus dF=0 has finitely many irreducible
components. On each positive-dimensional component the restriction of F has
zero differential and is constant in characteristic zero; isolated critical
points also have constant complex F-values. Thus the critical values form a
finite subset of C and cannot equal t. This argument also proves generic
reducedness there. At q=0 the two points are treated explicitly below.

Let X be the smooth projective normalization of the irreducible component
of P=0 containing the unique branch over (q,w)=(0,0). The local calculation
below proves uniqueness of that branch and proves ω≠0 on X. Geometric
irreducibility of the entire generic fiber is not needed.

## 2. Finite points, including both native endpoints

At smooth points with q≠0, the two displayed expressions for η show that
η and ω are regular: P_q and P_w do not vanish simultaneously.

At (0,1), P_w=H′(1)=λ≠0. Thus q is a uniformizer,
η=−dq/(λ+O(q)) is regular and ω has a zero.

At (0,0), set D=b²+c₀−t≠0. The initial terms are

    P = Dq²−λw³ + terms of cusp weight at least 8,

where wt(q)=3 and wt(w)=2; in particular there is no weight-7 term.
This is an ordinary irreducible cusp. Its normalization can be written

    w=u², q=κu³(1+O(u²)), κ²=λ/D.

For completeness, substituting w=u² and q=u³z gives, after division by
u⁶, Dz²−λ+O(u²)=0. The implicit-function theorem gives the two choices of
κ, interchanged by u↦−u, hence one branch. It also gives the asserted
absence of a linear correction. It follows that

    η=(Dκ)⁻¹ u⁻²(1+O(u²)) du,
    ω=D⁻¹ u(1+O(u²)) du.

Therefore η has one pole of order exactly two here and residue zero;
ω is regular and nonzero as a differential.

## 3. Exhaustion of infinity branches

At a point with w a pole but q finite or zero, H/q² has strictly greater
pole order than all other terms of F. This is impossible on F=t. Thus w
can have a pole only if q does too.

If q has a pole and w is finite, its limit must be v: otherwise q²A² is
the unique most singular term. If both q,w have poles, write
ord(q)=−m, ord(w)=−n with m,n>0. The possible leading orders in F are

    2m−4n, −2m−2n, and −3n (the last if c₃≠0).

All cross terms have strictly higher order than their corresponding
square term. Unless n=2m, exactly one of the first two orders is strictly
smallest, even after including the third. Hence n=2m. These alternatives
exhaust the points of X not already considered.

For q→∞, w→v, put s=1/q and w=v+sk. The equation divided by its leading
s² is

    (k+B(v+sk))² + C(v+sk)−t + s²H(v+sk)=0.

At s=0 its roots are k=−B(v)±√(t−C(v)), two distinct roots. Thus both
branches are smooth with uniformizer s. Writing E=s⁴P, one has
P_w=s⁻⁴E_w and
E_w=2s(k+B(v))+O(s²), with nonzero leading coefficient. Therefore
η has order 1 and ω has order 0 at each of these branches.

For simultaneous infinity put s=1/q and z=w/q². Direct substitution gives

    Q=s⁸P
     = λz⁴+c₃z³+z² + 2az²s
       +[(a²+c₂)z²−λz³−2vz]s²
       +2(b−av)zs³ +[(2ab+c₁)z+v²]s⁴
       −2bvs⁵ +(b²+c₀−t)s⁶.

Here z has finite nonzero limit. Since P_w=s⁻⁶Q_z, the exact forms are

    η=s⁴ ds/Q_z,     ω=s³ ds/Q_z.

The allowed limits are the roots of R(z)=λz²+c₃z+1. If R has distinct
roots, Q_z is a unit and s is a uniformizer. The orders of η,ω are 4,3.

## 4. Every repeated-root infinity stratum

The only remaining case is c₃²=4λ, when R has a double nonzero root z₀.
Write Q=Q₀(z,s)−ts⁶ with Q₀ over C. At (z₀,0), Q_z=0 but Q_zz≠0.
Since Q_z is independent of t, its unique formal critical center
z_c(s), defined by Q_z(z_c(s),s)=0, lies in C[[s]]. Taylor expansion gives

    Q=V(u,s)u²+f(s)−ts⁶, u=z−z_c(s),

where V is a unit and f(s)=Q₀(z_c(s),s) is independent of t. Choosing a
square root of V and setting y=u√V gives an invertible formal coordinate,
with y_z a unit, in which

    Q=y²−h(s), h(s)=ts⁶−f(s), Q_z=2y y_z.

The integer d=ord_s h satisfies 1≤d≤6: if f has order less than 6 it
determines d; otherwise the nonzero transcendental coefficient t−[s⁶]f
forces d=6. This retains every lower-coefficient cancellation stratum.

Over k, if d is even there are two branches with e=ord(s)=1; if d is odd
there is one branch with e=2. This follows by extracting a square root
of the unit in h=s^d·unit. On each normalized branch,

    ord(Q_z)=ed/2, ord(ds)=e−1,
    ord(ω)=e(4−d/2)−1≥0,
    ord(η)=e(5−d/2)−1≥1.

In particular the maximal cancellation d=6 gives ω order 0 and η order
1, not a pole. No branch at the degenerate edge is discarded.

## 5. Exactness contradiction

On X, η has precisely one double pole, at the cusp, and no other poles;
ω is a nonzero everywhere regular differential. Suppose η=dG for some
rational function on X. In characteristic zero, a pole of order m>0 of
G gives a pole of order m+1 of dG. Thus G has exactly one pole, of order
one, at the cusp. The map G:X→P¹ has degree equal to the total pole
order, namely one, so X is isomorphic to P¹. But P¹ has no nonzero
everywhere regular differential, contrary to ω. Hence η is not exact.

All rational native mates would restrict to such a primitive on X.
Restriction is defined because a denominator independent of t cannot
vanish on a generic-fiber component: an algebraic curve in the original
surface on which F is constant has a complex, not transcendental, value.
This proves the stated rational no-mate claim.

## 6. Decoder and finite-extension consequence

For the supplied decoder Dₓ=1+x²y,
q=xDₓ, w=Dₓ², r=2y+x²y², direct calculation gives q²r=w(w−1) and
J(q,w)=2q². Thus J(FΦ,GΦ)=2{F,G}Φ for rational native functions.
The source function field is a degree-two separable extension:

    C(x,y)=C(q,w)(Dₓ), Dₓ²=w,
    x=q/Dₓ, y=w(Dₓ−1)/q².

Let δ={F,−} on K=C(q,w). It has a unique extension to this separable
field extension L. The source derivation J(FΦ,−) equals 2δ on K, hence
equals 2δ on L by uniqueness. If any rational source H satisfied
J(FΦ,H)=c≠0, then δH=c/2. Derivation commutes with the field trace
(sum over embeddings in a normal closure, to which δ extends uniquely),
so δ Tr(L/K)(H)=[L:K]c/2=c. Dividing the trace by c gives a rational
native mate, impossible. Consequently FΦ has no rational plane mate
with nonzero constant Jacobian, and in particular is not a coordinate.
This consequence uses no line-injectivity theorem or decoder collision.

## Evidence, controls, and limits

`certificate.py` checks the exact differential and compactification
identities, decoder identities, and elementary controls over exact symbolic
fields. Its assertions are ancillary arithmetic checks, not a replacement
for the all-branch argument above. A unique double pole alone is not an
obstruction: d(1/u)=−du/u² on P¹ is exact. The cusp y²=x³ is another
positive exactness control: x=u²,y=u³ gives dx/y=d(−2/u), while y dx/y
is not holomorphic at infinity. The extra holomorphic witness is essential.
The deliberately mutated qη is rejected as the time differential by the
exact P_q identity and by the explicit rational mate F=w,G=1/q.
An additional exact scope control is F₀=H/q², which has rational mate
G₀=−q/(λw²). Thus the bottom profile alone does not give this rational
no-mate theorem: the completed-square rows and the infinity argument are
substantive extra hypotheses. This control lies outside section 4A.

FIRST GAP: no mathematical gap identified; fresh independent Luna review
is required before controller promotion. NON-CLAIMS: no unrestricted JC2
claim, no classification of arbitrary Laurent families, and no assertion
that residue-free forms in general are exact. NEXT DISTINCT TEST: review
the completeness of the valuation split, formal Morse branch orders, and
restriction/trace steps on this frozen packet. Root alone owns promotion.
