# An invariant missing set and a low-index neighbourhood obstruction

21 September 2026. Codex discovery worker `h_c_cycle_source`.
**AUTHOR-PROOF; independent reconstruction required.** Assignment base
`41549a0b358faa84c9c36f643debe11e5bdc1215`; dependencies checked unchanged
through `50a346aed8722b648a039132a11b873bd5a0cb40`.

## Contract and result

The initial target was a source bound on closing-edge leakage in the exact
frame of a based local-core construction. No universal leakage bound or
actual-carrier counterexample to it is proved here. The repair is a weaker
consumer: at a smooth distinguished branch, the **entire missing set** is
invariant under the full local group. It need not have a common fixed sheet.

This gives the following geometric sufficient condition, including finite
incidence cycles and intrinsic multibranch points.

**Theorem.** Let `F:X=A2_C -> A2_C` be an actual polynomial Keller map of
degree `mu>1`, with complete reduced nonproper divisor `D`. Its components
have their actual finite birational `A1` normalizations. Suppose one
component `C` is immersed at every finite normalization point. Choose a
smooth projective compactification `S` of the TARGET affine plane, obtained
by blowups only at infinity, with full boundary `B=S\A2`, such that:

1. The strict transform `Cbar` is smooth at infinity and meets `B` at one
   smooth transverse point.
2. That point lies on no other strict component of `D`; no other boundary
   component passes through it.

All infinity separation costs, including terminal centres, enter
`c=Cbar^2`. Put

    delta = sum of the intrinsic finite delta invariants of C,
    v = c - 2 delta.

If

    c > (8/3) delta,                                      (T)

then this is impossible. Other components may have arbitrary finite
singular branches, and arbitrary mutual tangencies or multiple contacts
with `C` are allowed. No condition that the finite incidence graph is a
forest is imposed.

More generally, whenever `v>0`, the same source supplies an integer `n`
with

    1 <= n <= floor(c/v),        mu divides n e_C,          (I)

where `e_C` is the original missing degree along `C`. Its neighbourhood
group preserves a literal subset of `mu` sheets of size `e_C`. The proof
below rules out `n<=3` using the original ledger; it does not rule out all
larger indices. Condition (T) makes `floor(c/v)<=3`.

## 1. Source data which are actually used

Let `pi:Y -> A2` be the finite normalization in `C(x,y)` and
`X=Y\M` the original open plane. Work with its connected complement cover,
one sheet carrier `Omega`, and its transitive action `rho:G->Sym(Omega)`,
where `G=pi_1(A2\D)` and `|Omega|=mu`.

The reviewed C/201--202, C/126, C/287--288 and C/299 interfaces supply:

    e_i > 0,
    Delta_y >= 0,
    sum_i e_i + sum_y Delta_y = mu-1,                     (1)
    supp(rho(m_i)) subset E_i,       |E_i|=e_i.             (2)

Here `E_i` is the actual missing set at a positive normal meridian `m_i`;
order-one missing sheets are included. The retained complement has size
`mu-e_i>0`, so every component meridian fixes a sheet. All positively
oriented component meridians normally generate `G`: contract a loop in the
affine plane and puncture a transverse contraction disk at its finitely
many intersections with the smooth divisor.

At a point with at least two branches from `C`, the reviewed local count
also gives

    2 e_C <= mu.                                          (3)

No Euler characteristic is assigned to a quotient action or to an auxiliary
surface. Only (1) for the original plane is used.

## 2. Full local groups preserve a smooth branch's missing set

Fix a finite point `y`, one intrinsically smooth analytic branch `beta` of
`C` there, and a local basepoint on its normal circle. Let `L_y` be the full
local complement group and `E_beta` the missing set tested on this branch.

**Lemma 1.** `E_beta` is a union of full `L_y`-orbits, including missing
singleton orbits. In particular `rho(L_y) E_beta=E_beta`.

Proof. Local orbits correspond to points of the normal finite fibre. On a
retained orbit, etaleness gives a retained singleton. On a missing orbit
owned by a different branch, C/126 says every sheet is retained along
`beta`. Neither type meets `E_beta`. On an orbit owned by `beta`, all
other branch normal subgroups act trivially. The reviewed cyclic-extension
lemma in C/299 identifies the connected normal extension with
`(u,v)->(u^a,v)` and its missing axis with `u=0`. Every sheet of that orbit
is missing along `beta`, also when `a=1`. These are all the orbits. QED.

Only the distinguished branch needs to be smooth. Other branches at `y`
may be singular, may belong to `C` itself, and may have arbitrary contact.
In particular this argument does not replace two intrinsic branches by one
retained set.

Choose one actual normal-circle tube `P_C` over
`C^o=C\Sing(D)`, one reference whisker, and its transported missing set
`E_C subset Omega`. C/284--285 transports `E_C` as a SET along every path
in this tube. For each selected branch occurrence `(y,beta)` choose a
connector through `P_C` to that branch, then an internal local-ball path.
Use precisely that connector for the full local group and its sheet labels.
Lemma 1 proves that every resulting based group preserves the SAME `E_C`.
So does the tube group `Gamma_C`. Thus

    <rho(Gamma_C), rho(K_(y,beta))> <= Stab(E_C).            (4)

The two sides of this invariant partition are nonempty by (1). Internal
local-path changes are harmless because the full local group already
preserves `E_beta`. Tube-path changes conjugate by the actual tube image,
which preserves `E_C`. Arbitrary complement-path changes are not allowed.

This is a full-local-group consumer, not a claim that independently based
branch-normal groups reconstruct a common full local group. The known
branch-normal packet gives fixed sheets for separately transported normal
subgroups; (4) gives an invariant set for the FULL groups, at the stated
smooth-branch scope.

## 3. Source arithmetic upgrades index one to index three

Let `J<=G` preserve `E_C`, and suppose `[G:J]=n<infinity`. Average the
indicator functions of `g E_C` over the `n` left cosets `gJ`. The sum is
`G`-invariant, hence constant on the transitive carrier. Consequently

    n e_C = mu t,       t a positive integer.              (5)

When `n e_C=mu`, these coset translates partition `Omega`: their indicator
sum is one. Thus they form a block system, not just equally sized subsets.

**Lemma 2.** Indices one and two are impossible. Index three is also
impossible when `C` has an intrinsic multibranch point.

For `n=1`, invariance contradicts transitivity directly.

For `n=2`, (5) and `0<e_C<mu` force `e_C=mu/2` and two equal blocks.
Every component meridian fixes a source sheet by (1)--(2); it therefore
fixes that sheet's block. A permutation of two blocks fixing one is the
identity. All component meridians act trivially on this block system; their
normal generation makes the whole block action trivial, contradicting
transitivity.

For `n=3`, the intrinsic multibranch hypothesis gives (3).
Equation (5) now forces `e_C=mu/3`, and gives three equal blocks of size
`e_C`. The meridian of `C` has support inside its one block `E_C`, so its
block action is trivial. For any other component `C_j`, (1) gives

    |supp(rho(m_j))| <= e_j <= mu-1-e_C = 2 e_C-1.          (6)

A nonidentity permutation of three blocks moves at least two whole blocks,
hence at least `2e_C` sheets. Therefore these meridians also act trivially
on blocks. Normal generation again contradicts transitivity.

This proves the abstract lemma. An immersed `C` with no finite singularity
has `delta=0`; in the geometric application below its index bound is already
one. No abstract index-three conclusion for a smooth component is asserted
without that geometric input.

## 4. Produce the finite-index subgroup in the actual frame

Let `h:H=P1 -> Cbar subset S` be the normalization of the immersed
component. The chosen infinity resolution makes `h` an immersion everywhere.
Nori's neighbourhood construction gives a smooth complex surface `U`, an
embedded Cartier curve `H subset U`, and a locally biholomorphic
`q:U->S` restricting to `h`.

Write `q^*Cbar=H+Z`. At a finite intrinsic singularity, every pair of smooth
branches contributes its intersection multiplicity once at each of its two
normalization preimages. There is no remaining self-intersection at
infinity. Since the delta invariant of a union of smooth branches is the
sum of these pair intersections,

    Z.H=2delta,     H.q^*Cbar=c,     H^2=c-2delta=v.        (7)

When `v>0`, `O_U(H)|H` is ample. Put

    R = B union (all strict components of D),
    J = image[pi_1(U\q^*R) -> pi_1(S\R)=G].              (8)

Nori WLT(A,C) gives finite index and

    [G:J] <= (Div h)^2/H^2 = c/v.                         (9)

Here `Div h=Cbar`, because `h` is generically degree one. The cited theorem
permits the arbitrary removed divisor `R` to contain the image of `H`.
It does not replace the original source cover by a cover of `U`.

It remains essential to show `J` preserves `E_C`; the numerical bound alone
is insufficient. Remove small disjoint parameter disks about every finite
preimage of `Sing(D)` and about infinity. A small punctured normal bundle
over the remaining compact part of `H` maps into the actual tube `P_C`.
At each finite deleted parameter disk, `q` identifies its neighbourhood with
the full local target germ, entered through that ONE smooth branch of `C`.
Its image group preserves `E_C` by Lemma 1 in the tube frame.

Each such chart has one attaching collar in this normalized neighbourhood.
Even when several parameter disks lie over the same multibranch target
point, their charts remain distinct in `U`; there is no second-collar
comparison loop to add. Van Kampen therefore generates the image by the
tube group and these based local images. At infinity, hypotheses 1--2 make
the divisor germ exactly the transverse pair `Cbar union B`; its two torus
generators are the tube meridian and the lifted infinity loop already in
`Gamma_C`. It introduces no additional generator. Hence `J` satisfies (4).

Equations (5), (7)--(9) prove (I). Under (T), `v>0` and `c/v<4`.
If `delta=0`, (9) forces index one; otherwise an intrinsic multibranch point
exists and Lemma 2 excludes every possible index one, two, or three. This
proves the theorem.

**Infinity guard.** Resolving only `C` while leaving another component at its
infinity point is insufficient: the final chart then contains extra
branches, and its image need not preserve `E_C`. Resolve those incidences
and charge their full self-intersection loss before using (7)--(9).

## 5. Consequences, controls, and the remaining cycle problem

This removes the source sector with one immersed component satisfying (T)
in a literal separated infinity compactification. It supplies the required
subgroup geometrically and consumes the original action; no P3 hypothesis
or favourable leak minimization is added. It is not a claim that the
previously open low-contact cycle residual has positive `v`.

The reviewed `(3,5)` root-unity control has `c=5`, `delta=4`, hence `v=-3`.
It remains outside this theorem. Dropping its extra infinity contact cost
would falsely turn this failed geometric hypothesis into a usable bound.

For a two-node cycle entered through one smooth component tube, (4) holds
for both full local groups even when their common source-sheet set is
empty. The degree-five control in `check_controls.py` has precisely this
behaviour: two invariant orbits of sizes two and three, but no fixed sheet.
The wrong-frame mutation generates `S5`. Neither datum is represented as an
actual global curve cover.

The same checker gives an index-four permutation control satisfying the
abstract normal-generation, support, scalar-ledger and invariant-set
conditions. Thus the low-index arithmetic alone does not justify replacing
three by four. It is not an actual-carrier counterexample to a Keller theorem.

A target-only mixed-contact calibration is

    C: (t^2-1, t^3-t),
    C': ((u^2-76)/81, (u^3-64)/243).

`C` has one ordinary intrinsic node; `C'` has a cusp. They have an ordinary
mutual tangency at `(-8/9,-8/27)` and four further transverse intersections.
The three infinity centres separate their leading slopes 1 and 9, giving
`c=6`, `delta=1`, `v=4`, index bound one. This checks the theorem's allowance
for a nonimmersed other component and nonnodal finite contact. No assertion
that this example is absent from every earlier handled family is made.

The general closing-edge leak bound, arbitrary same-frame acquisition, and
coverage of components with nonpositive or too small `v` remain OPEN. No
actual global carrier satisfying the combined curve-group/local-source/Euler
conditions and violating the proposed universal leak bound was constructed.

Primary import: M. V. Nori, *Zariski's conjecture and related problems*,
Ann. Sci. ENS 16 (1983), WLT(A,C), pp. 305--306; neighbourhoods §§1.8--1.12,
pp. 313--314; `Div h`, §3.16, p. 322.
[Primary PDF](https://www.numdam.org/article/ASENS_1983_4_16_2_305_0.pdf).
The theorem statements and construction were read directly. The new
source/frame adapter and low-index composition are unreviewed;
publication-level novelty is unresolved.
