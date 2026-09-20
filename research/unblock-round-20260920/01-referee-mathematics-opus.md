# Adversarial referee report on packet F1 (quasi-homogeneous nonproper set)

Referee: Opus 5, 20 September 2026. Read-only on the repository. Independent
derivations plus four controls; the script and its exact output are in
`check_trefoil_covers.py` next to this file.

## VERDICT

**CONFIRMED-WITH-SCOPE, BUT SUBSUMED.** The topology of Theorem F1 survives
every attack I could mount, and two independent controls reproduce its counting
exactly. Two gaps are real but routine (REPAIRABLE, fixes in section 3).

The decisive objection is not correctness but **content**. Every
quasi-homogeneous curve with positive weights is *contractible* (the weighted
flow `t.(u,v)=(t^a u,t^b v)`, `t -> 0`, is a contraction of `C` inside `C`,
because `C` is invariant and `0 in C`). The repository already holds, at
imported/QUOTED-CHECKED status and already consumed by
`R30_FINITE_CYCLE_STABILIZER_FILTER` (INDEPENDENT-PASS):

> (C1) Chau, *Two remarks on non-zero constant Jacobian polynomial maps of
> C^2*, Ann. Polon. Math. 82 (2003) 39-44, Corollary 3: a nonempty
> exceptional-value curve of a polynomial Keller map of A^2 **cannot be simply
> connected**. With (C3), exceptional-value set = nonproper set. (Packet 04 of
> `frontier-survivor-gluing-20260919`, lines 9-23.)

Quasi-homogeneous ⇒ contractible ⇒ simply connected ⇒ excluded by (C1), in one
line, with no 3-manifold theory, no automorphism reduction and no Lemma 2.1/2.2.
**Theorem F1 is a strictly weaker special case of a theorem the repository
already owns.** Corollary F1.1 clause 1 is (C1) restricted to irreducible
curves; clauses 2-3 (concurrent lines, one line) are sub-cases of the imported
(C2)/CHAU07-LINECOMP "no component isomorphic to A^1", which is *stronger*: it
kills an `A^1` component inside an arbitrary `S_F`, not only an `S_F` that is a
line.

**The surviving new content is Corollary F1.2 alone** (abelian
`pi_1(T\S_F)`): correct, not implied by (C1)/(C2)/(C4) (e.g. a nodal union of
two conics has abelian complement and is not simply connected), and a strict
strengthening of `R30_Y2_CYCLIC_COMPLEMENT_RAMIFIED_SHEET_OBSTRUCTION` (cyclic
+ a missing sheet of transverse index `e>1`) to arbitrary abelian complements
with no ramification-index hypothesis. **Extract and register it on its own;
the rest of the packet should not be advertised as new.**

**First step that is not fully justified:** Lemma 2.1, second sentence
(`rho(l_i)` preserves retained sheets) together with the sentence of Lemma 2.2
that the monodromy of `Sigma^o -> h_i^o` "is the restriction of rho ... along
pushed-off loops (same local trivializations as in Lemma 2.1)". No neighbourhood
of `h_i^o` carrying a *uniform* product structure is constructed; the argument
is stated only at one smooth point. Repair in section 3(R1).

## 1. Step-by-step check

**(I3) — correct, with one wording fix.** The weight vector is forced
proportional to `(a,b)`. Use the *weighted* sphere `|u|^{2b}+|v|^{2a}=eps`,
homogeneous of degree `2ab` under `t.(u,v)=(t^a u,t^b v)`, `t>0`: every flow
orbit meets it once transversally, it bounds a star-shaped domain hence is
`S^3`, `C\{0}` is a union of orbits so `K` is a 1-manifold, and the flow gives
a strong deformation retraction of `C^2\C` onto `E(K)`. Correct. "Link of the
singularity" should read "link of the germ": with `a=1` or `b=1` the origin is a
smooth point and with `a=b=1` the curve is a union of lines, but the unknot
exterior is a solid torus and the Hopf-link exterior is `T^2 x I`, both compact
with torus boundary, so nothing changes. Axes are invariant and unibranch at
`0`; distinct components `u^b=lambda_i v^a` are disjoint off the origin, each
irreducible since `gcd(a,b)=1`, each meeting the sphere in one knot. So
**components of C <-> boundary tori of E(K)** holds. Positive weights are
load-bearing: `{uv=1}` is invariant for `(1,-1)` and its complement is not a
link exterior (it is also not a polynomial curve).

**Cover, compactness, boundary count — correct.** `F` is proper over `T\S_F` by
definition and etale, so `X\Sigma -> T\C` is finite etale of degree `mu` and
`X\Sigma = A^2\Sigma` is connected. A strong deformation retraction of the base
lifts to a covering's total space, so `X\Sigma` retracts onto
`M = p^{-1}(E(K))`, *compact* orientable with `partial M` a union of tori, one
per orbit of `rho(P_i)` over `K_i`. The conjugacy ambiguity in `P_i` (path to
the basepoint) conjugates `rho(P_i)` in `S_mu`, changing neither the orbit count
nor the retained/missing partition. Several components only make `b` a sum.

**Lemma 2.1 — first half correct, second half under-proved.** At a generic
`p in h_i` and `s in Sigma` over `p`, `F` is a local analytic isomorphism, so a
small meridian at `p` lifts at that sheet to a closed loop: retained sheets are
fixed by `rho(m_i)`. Correct, and etaleness is used exactly here. The objection
raised in the task is real but harmless: *missing unramified sheets* (`e_j=1`)
are also fixed by `rho(m_i)`, so `Fix(rho(m_i))` is strictly larger than the
retained set in general. This does not break Lemma 2.2, because Lemma 2.2 only
needs the *implication* "orbit contains a retained sheet ⇒ orbit is retained",
which follows from `rho(m_i)|retained = id` plus invariance of the retained set
under `rho(l_i)`. It never claims `Fix(rho(m_i)) = retained`. The second half
(`rho(l_i)` preserves retained sheets) is the gap: see 3(R1).

**Lemma 2.2 — conclusion correct, one step to be written.** `Sigma -> S_F` is a
local homeomorphism (etale preimage of a reduced curve) and the fibre count is
constant on `h_i^o` by construction; a local homeomorphism with constant finite
fibre is a covering, so `Sigma^o -> h_i^o` is a `d_i`-fold covering. The two
sub-claims the task flags both hold, and I verified them:
*(a) special points create no extra components.* In local coordinates `(z,w)` at
a smooth `q in C` with `C cap B = {w=0}`, the pushed-off loop
`theta -> (delta e^{i theta}, eps)` bounds `{|z|<=delta, w=eps} subset B\C`,
so it is null-homotopic in `pi_1(T\C)` and `rho` of it is the identity on *all*
`mu` sheets. Hence `pi_1(h_i^o)` acts through the single element `rho(l_i)`, and
changing the radius of the pushed-off origin loop changes it only by such
trivial loops and by meridian powers.
*(b) components of `Sigma` over `h_i` <-> components of `Sigma^o`.* Two distinct
components of `Sigma` can meet only over a *singular* point of `C` (`F` is a
local isomorphism, so branch counts at `s` and `F(s)` agree), and for
quasi-homogeneous `C` that is only the origin, which is removed; an irreducible
curve minus a finite set is connected; every component of `Sigma` dominates its
`h_i`. So `sum_i #{retained rho(P_i)-orbits} = c` exactly.

**Lemma 2.3 and the inequality chain — correct.** `b = c + #{purely missing
orbits}`, and every component of `S_F` is by definition the image of a missing
divisor, so `m_i >= 1` for all `i` and `b >= c+1`. (I1) is the standard
`H_1(C^2\D;Z) = Z^c`, free on the meridians, torsion-free, for any curve `D`
with `c` components; `Sigma` is reduced with no isolated points because `F` is
etale and `S_F` reduced. (I2) applies to compact orientable `M` with
`dim H_1(partial M;Q)=2b`. Chain: `c = b_1(X\Sigma) = b_1(M) >= b >= c+1`.
Note both `b_1(M)=c` and `b_1(M)>=b` are needed; `b_1(M)>=b` alone is never
contradictory (my table has `b_1(M)=3, b=1`).

**Target automorphism and `mu=1`.** `phi o F` is Keller with the same `mu`,
`Sigma` and retained/missing data, and `S_{phi o F}=phi(S_F)`: sound. The
`mu=1`/`S_F` empty branch is vacuous as stated, and `Sigma=empty` is handled
(`c=0<b`). Note simple connectivity is automorphism-invariant, so (C1) needs no
such reduction at all.

**Corollary F1.2 — correct, and the only new item.** Transfer `p_* o tr = mu`
puts `mu[m_i]` in `image(p_*: H_1(X\Sigma) -> H_1(T\S_F)=Z^k)`. `H_1(X\Sigma)`
is generated by meridians of components of `Sigma` (I1), and `F` etale sends the
meridian of a component over `h_j` to `[m_j]` (index 1). So the image is the
span of `{[m_j]: j in I}`, `I` = components of `S_F` carrying a component of
`Sigma`; the `[m_i]` being a **basis** of `Z^k` and `mu != 0` force `i in I` for
every `i`. That gives a retained sheet over every `h_i`, fixed by `rho(m_i)`
(Lemma 2.1, first half only). A transitive abelian permutation group is regular
(stabilizers coincide, their common value acts trivially, the action is
faithful), so a fixed point forces `rho(m_i)=1`; meridians normally generate
`pi_1(T\S_F)` since `pi_1(A^2)=1`, so `rho` is trivial and `mu=1`. Clean.

## 2. Controls I ran (attempts to make the method fire falsely)

**(P) Positive control, exact, new: `F=(x, y^3+xy)`, a FINITE map with
quasi-homogeneous discriminant.** `mu=3`, branch curve `{4u^3+27v^2=0}`, a cusp
of weights `(2,3)`, link = trefoil; pullback
`4x^3+27(y^3+xy)^2 = (x+3y^2)^2(4x+3y^2)`, so `c=2` and `b_1(A^2\Sigma)=2`; the
monodromy is the standard `B_3 ->> S_3`, giving `b=2` and `b_1(M)=2`. All four
numbers agree, validating (I1), (I2), (I3), the boundary-torus count and the
orbit/component dictionary at once on a real example. It also isolates where
etaleness bites: the orbit `{1,2}` has **no** meridian-fixed sheet yet still
corresponds to a component of `Sigma` (the ramification curve `x+3y^2=0`),
because those sheets collide in `X` instead of escaping. Keller forbids that, so
such an orbit contributes to `b` but not to `c`.

**(a) Trefoil control of section 6(a) — reproduced and extended.**
`check_trefoil_covers.py` builds the aspherical presentation complex of
`<x,y|xyx=yxy>` (a `K(G,1)` spine of the trefoil exterior), covers it by every
transitive `rho: G -> S_mu`, `mu <= 6`, and computes `b_1(M)` from the cover's
chain complex and `b` as the orbit count of `P=<rho(x),rho(Delta^2)>`,
`Delta^2=(xyx)^2`:

```
mu=3: (b1,b,|Fix m|) = (1,1,0), (2,2,1)<-packet's case;  mu=4: (1,1,0),(2,2,1)
mu=6: (1,1,0), (2,2,0), (2,2,1), (3,1,0), (3,3,0), (3,3,2)
```
`b_1(M) >= b` in every one of the 2326 transitive representations found, as (I2)
requires. For the packet's `rho` the retained set is at most `Fix(rho(x))`, one
sheet, so `c<=1 < 2 = b_1(M)`: the contradiction the packet claims is real. I
cross-checked `b_1(M)=2` there by hand through the Seifert structure (base
orbifold of the cover is an annulus with one order-2 cone point).

**(c) Non-Keller quasi-finite control `(x, xy^2+y)`.** `mu=2`, `S_F={u=0}`,
`Disc = (2xy+1)^2 -> {1+4uv=0}`. `D = S_F u Disc` is a line plus a smooth conic
that are **disjoint in A^2**, hence `D` is not a cone: (I3) fails outright, and
so does Lemma 2.1 over the conic (ramified, no fixed sheet). The naive
bookkeeping would give `b=3` against `c=2` and `b_1(A^2\Sigma)=2`; no
contradiction is produced because there is no compact `M` to apply (I2) to. So
etaleness *and* (I3) are both load-bearing, and the packet's claim (c) holds.

**(7) Kulikov surface.** `X_K = Bl_p(P^2)\(R~ u C~)`, `chi=4`, `H^1=0`,
`dim H^2_dR=3` (`R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL`, INDEPENDENT-PASS).
**Two** hypotheses fail, not one. (i) (I1), as the packet's Remark says: for a
smooth affine `S`, `H_2(S) -> Z^c -> H_1(S\Sigma) -> H_1(S) -> 0` gives
`b_1(S\Sigma) = c - rk(H_2(S) -> Z^c)`, `< c` when `b_2=3`. (ii) (I3) too: the
displayed net `U=Q_1/q, V=Q_2/q` degenerates on `L=4U+2V-1=0` with
`Disc_t = -243 Delta/L^4`; the map being etale, `{Delta=0}` must also lie in the
nonproper set, and `Delta` is normalized by `U=(t-1)^2/E, V=t^2(t-1)^2/E`,
`E=2t^4-4t^3+6t^2-2t+1` — a **rational, not polynomial** parametrization, so it
is not a cone and `{L=0} u {Delta=0}` is not quasi-homogeneous. `S_F` cannot be
the line alone: connectedness would force `rho(m)` to be a 3-cycle, hence
`Sigma=empty` and `pi_1=Z` finite. No false contradiction; the packet's Remark
under-states the margin by naming only (I1).

**Rational `J=1` pairs.** Not polynomial: no `A_f`, no `X=A^2`; inapplicable,
as `research/literature/01-nonproper-value-set.md` already records.

## 3. Scope repairs (required before any use)

**(R1) Uniform product neighbourhood (the first under-proved step).** State and
prove: *there are open `W subset T` with `W cap C = h_i^o` and `V subset X`
containing `Sigma^o` with `F: V -> W` a `d_i`-fold covering compatible with
`Sigma^o -> h_i^o`.* Construct it from bidiscs `B_p = Delta_p x D_p`,
`B_p cap C = Delta_p x {0}`, small enough that the finitely many points of
`Sigma` over `p` have disjoint neighbourhoods each mapped isomorphically onto
`B_p`; the retained sheets over `B_p\Delta_p` are exactly those `d_i` copies, so
monodromy along a path in `Delta_p` equals `rho` of its push-off. Lemma 2.1's
second sentence and Lemma 2.2's "same local trivializations" follow. Record also
that `Sp_i` is finite (contained in `pi(Z\X)`, `Z` = closure of `Sigma` in `Y`,
plus `Sing(C)`), and that `pi: Y -> T` is finite **flat** (`Cbar` is a depth-2
finite module over the regular 2-dimensional `A`, hence free), which is what
makes local multiplicities add to `mu` at every point.

**(R2) Basepoint bookkeeping.** Say that "retained" is a subset of the global
fibre only after a choice of path to a point near `h_i`, that `P_i` uses the
same path, and that neither the orbit count nor the partition depends on it.

**(R3) Statement of (I3).** Replace "link of the singularity at the origin" by
"link of the germ of `C` at 0", use the weighted sphere `|u|^{2b}+|v|^{2a}=eps`,
and record that `alpha,beta>0` is essential.

**(R4) Novelty and registration.** Theorem F1 and Corollary F1.1 are a
*second, independent proof* of a special case of Chau 2003 Corollary 3 (C1) and
of (C2), not new results; NOVELTY-UNRESOLVED closes to NOT-NOVEL for those two
on the repository's own imported record, with no external search needed.
Extract Corollary F1.2 as the standalone claim: its proof needs only etaleness,
(I1) in source and target, the transfer and `pi_1(A^2)=1` — no
quasi-homogeneity, no (I2), no (I3), no Lemma 2.2. Section 5's "two sub-cases
now proved" should read "one".
