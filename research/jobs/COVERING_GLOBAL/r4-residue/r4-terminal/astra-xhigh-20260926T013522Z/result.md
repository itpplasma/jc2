# Tangent-fibre genus forced by an index-three residue-two prime

**AUTHOR-LEVEL — genuine conditional narrowing; independent review required.**
Consumer: `COVERING_R4_RESIDUAL`. Base:
`8d79d4c75b1371c08145689836c485408e20c8ab`.
Exact input and output hashes are in `freeze.json`. The one worktree
input absent from that commit is preserved byte-for-byte in `input.patch`;
its independently reviewed scope is retained, without promoting it.

The new implication is a lower bound for the genus of the **same source's
tangent-coordinate fibre**, obtained from an embedded local smoothing.
It is not another boundary-budget identity. On the reviewed degree-eleven
carrier it removes two of the five two-output profiles:

\[
 (g_v,k_v)\in\{(2,5),(3,3),(4,1)\}.
\]

The earlier per-component residue calculation and the R6/R7 entrance
mismatches are already covered by reviewed results. Repeating either
would not advance this capsule. No remaining node-only passport, complete
source, or R4 parent is excluded here.

## Exact source and uniform statement

Fix one polynomial Keller pair on `U=Spec C[x,y]`, with nonzero constant
Jacobian, and its full finite normalizer `pi:Y -> A2`. Suppose an actual
missing prime `E` has `(e,f)=(3,2)`. Use C3 and its named source inputs at
their current conditional status. At its unique residue-critical point
`p`, C3 gives smoothness of `Y`, rank zero of `pi`, and a selected image
branch of type `(m,2m-1)`, `m>=2`, with `(k,ell,b)=(2,4m,4m-6)`.

Let `w` be a nonzero affine-linear target function vanishing on the
tangent line of that branch at `pi(p)`. The global polynomial on the
original plane is `w o F`; use the same notation for its extension to Y.
Let `g_w` be the genus of its completed geometric generic fibre. Then

\[
                  g_w\ge 2m-2.                         \tag{T}
\]

More precisely, the germ of this actual function at p is analytically
equivalent, by changes of **source coordinates only**, to
`z^2+s^(4m-2)`. In particular its zero fibre has an `A_(4m-3)` singularity.
For distinct such points in **one common level of one fixed w**, the
lower bounds add. They cannot be added across different levels without
an additional argument.

All other primes, retained sheets, finite marks and infinity points remain
on this unchanged source. No generic-fibre model is substituted for U.

## 1. The tangent coordinate retains the C3 weighted leading term

Set `l=2m-1`. C3 §4 supplies a generic linear target coordinate `f` and
analytic coordinates `(a,b)` at p with

\[
 f=ab,\qquad E:(a=H(b)),\qquad H(b)=c b^l+O(b^{l+1}),\quad c\ne0.
\]

After removing a convergent diagonal series in f from a complementary
target coordinate, its remaining expression `g` has no terms below
weight `2l`, for `wt(a)=l, wt(b)=1`, and has leading part

\[
 A\left[-\frac{a^2}{2}-\frac{2c}{l-1}ab^l
                    +\frac{c^2}{2l}b^{2l}\right],\quad A\ne0.       \tag{1}
\]

This is the actual C3 identity, not a finite-jet approximation to a
proposed Keller pair. On E the orders of f and g are `l+1` and `2l`.
Consequently the actual **linear** tangent coordinate has expression

\[
                  w=\alpha g+h(f),\qquad \alpha\ne0,
                  \quad \operatorname{ord}h\ge2.                   \tag{2}
\]

Indeed its linear f coefficient must cancel, since f has strictly
smaller order on the branch; all remaining diagonal terms start with
f squared. Their weight is at least `2(l+1)>2l`. Thus (1), multiplied
by alpha, is also the weighted leading part of the fixed global w.
The analytic subtraction in C3 has **not** replaced w by a nonlinear
global target coordinate.

## 2. Exact analytic type, with a nonzero coefficient

Write `A'=alpha A`. Since `w_aa(0)=-A' !=0`, the implicit-function
theorem gives its unique local critical section in the a direction:

\[
 a_*(b)=-\frac{2c}{l-1}b^l+O(b^{l+1}).
\]

Substitution into the whole convergent germ, using the strict weighted
order of the remainder, gives

\[
 w(a_*(b),b)=C b^{2l}+O(b^{2l+1}),\qquad
 C=\frac{A'c^2(l+1)^2}{2l(l-1)^2}\ne0.                 \tag{3}
\]

Taylor expansion in `a-a_*(b)` factors the remainder as its square times
an analytic unit. Absorbing the unit by an analytic square root yields
`w=z^2+q(b)`. Equation (3) allows an analytic change of b, using a
`2l`-th root of `q(b)/b^(2l)`, giving **exactly**

\[
                         w=z^2+s^{2l}.                         \tag{4}
\]

Both operations preserve the actual function w and its level parameter.
They are computations in the same smooth normalizer germ; no polynomial
termination, Jacobian condition or endpoint is dropped from the source.

## 3. A local subsurface gives the global genus bound

For small nonzero epsilon, take the part of (4) over a small closed
s-disc containing all `2l` roots of `s^(2l)=epsilon`. It lies inside
the coordinate neighborhood. Projection to s is a connected double
cover of the disc with `2l` simple branch points. Its Euler characteristic
is `2-2l`; its boundary has two circles, since the boundary monodromy
is the product of an even number of transpositions. Hence this compact
oriented surface has genus `l-1`.

Choose epsilon outside the finite exceptional set for the global
polynomial w. This surface embeds in the completion of the **same**
fibre of Y. Completing the original U-fibre fills its finitely many
missing points and gives that same smooth projective curve; it does not
discard the local surface. Generic connectedness follows from the
Keller non-composition argument in `docs/generic-fiber-mordell-weil.md`,
Lemma 1.1. Equivalently, a nontrivial polynomial composition of w would
make its derivative have a nonconstant factor, contradicting the
nonzero constant Jacobian of a linear coordinate pair containing w.

An embedded genus-h subsurface has 2h interior cycles with nonsingular
symplectic intersection pairing. Their pairing remains unchanged in the
closed ambient fibre, so its genus is at least h. This proves (T).
Disjoint neighborhoods of points in the same w-level give disjoint
subsurfaces in the same nearby fibre, proving the stated additive form.
No assumption on how their boundary circles connect at infinity is used.

## 4. Application to the reviewed degree-eleven carrier

Use precisely the carrier of
`research/lane-depth/COVERING_GLOBAL/source-geometry-imports/two-output-geometry/result.md`
and its independent review: complete missing support `E(3,2),E'(2,1)`,
image `D:v^2=u^3`, partner normalization degrees `(4,6)`, and `mu=11`.
The cusp has m=2 and tangent line v=0, so the **existing** v-coordinate
satisfies `g_v>=2`. Its same-source directional count is unchanged:

\[
 R_v=12+6=18=11+2g_v+k_v-2,\qquad 2g_v+k_v=9.
\]

Together with `k_v>=1`, this leaves exactly `(2,5),(3,3),(4,1)`.
The excluded profiles `(0,9),(1,7)` require no assumption about the
uncomputed infinity gluing. This does not alter the u-direction's
reviewed genus zero or its three surviving node-only passports: u is
transverse to the cusp tangent and the argument does not apply to it.

## Controls and reproducible check

C3 §7's full finite polynomial controls, for every m>=2 and l=2m-1,
are `r=U^2-2UV^l/(m-1)-V^(2l)/l`, `s=UV`, with
`Jac(r,s)=2(U+V^l)^2`. For the tangent coordinate r,

\[
 r=(U-V^l/(m-1))^2-\frac{m^2}{(m-1)^2(2m-1)}V^{2l}.
\]

Its generic completion has genus `l-1=2m-2` and two infinity points:
the new bound is sharp on this hostile non-Keller family. For the
transverse coordinate s, the generic fibre is a hyperbola of genus
zero, falsifying any unqualified extension to all linear directions.
These controls have nonconstant Jacobian and do not realize U or the
degree-eleven source contract.

`oracle.py` checks (3) symbolically, checks the control's Jacobian and
completed-square identity for m=2,...,8, and rejects a mutated leading
coefficient that cancels (3): that mutation destroys the required
double critical-divisor identity. It also checks the resulting five-to-
three profile reduction. The finite checks are regressions; the proof
above is uniform and has no degree cutoff.

## First gap, surviving suffix, and changed next action

**First open source-level implication:** none of the supplied inputs
determines the v-infinity pole count or excludes its remaining three
profiles. C3's imported source theorems retain their stated conditional
status; this packet is not an independent audit of them.

**Surviving suffix:** all complete-support bookkeeping, the C3 map and
marks, the reviewed directional identity, the three u-side node-only
passports, and the R6/R7 scope mismatches survive. The result supplies
a new genus constraint, not a new full-carrier inventory.

**Next discriminator:** compute the actual v-infinity ledger on this
unchanged carrier; only k_v=5,3,1 remain. A source-derived `k_v>=6`
would now contradict the ledger. Alternatively, local smoothings in
one common v-level whose genus sum exceeds four would exclude it.
Neither missing assertion is supplied here. Transfer (T), with its
specified tangent direction and common-level restriction, to other
index-three residue-two profiles through the controller.
