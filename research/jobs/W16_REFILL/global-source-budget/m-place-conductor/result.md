# M-place conductor: witness kill, local branch structure, sharper obstruction

26 September 2026. **AUTHOR-LEVEL; independent review required.**
Consumer `W16_SCOPE_ASSEMBLY`, mode producer. Outcome: the integer witness of
`../chi-ramification-closure/` is dead for four independent reasons. Two of
them are new constraints valid for every Keller pair with `r>0` (H and VC
below). The local M-place structure is computed: `a_i=e_i`, the M-branch is
smooth when `q_i=1`, and there are an exact M-cluster Bezout identity and a
conductor bound. The amended counting system **still has integer witnesses
for every `mu>=5` and every tested `d>=125`**. So this is a **sharper
obstruction and a scoped no-go, not a proof**.

Notation as in `../all-prime-degree-upper-bound/result.md`. Write
`k_i=f_i deg Gamma_i` for the number of places of `C_l` on `M_i`, and
`A_G = sum_{M_i over G} a_i f_i` for a component `G` of `Gamma`.

## 1. The integer witness (mu=2, d=4) is dead

(a) **mu=2.** A degree-2 field extension is Galois, and by Bass-Connell-Wright
Thm 2.1 (registry `BCW82-T21`, primary text) Galois implies invertible.
Orevkov 1986, Thm 1.1 (local `literature/orevkov-1986-degree-2-3.pdf`, p.1,
read: statement and the topological mu=2 argument) excludes mu=2 and mu=3.
Domrina 2000 Izv. 64:1 (local PDF, p.1 Theorem; registry `AUDIT-DOM00-T1`)
excludes mu=4. **So mu>=5** (proofs of Orevkov and Domrina not re-audited).

(b) **d=4.** For a generic member, `d=max(deg P, deg Q)`. GGHV 2022 Thm 2.1
(`GGHV22-125`) gives `d>=125`, except for the pair (72,108), where `d=108`.
Moh 1983 (`MOH83-DEG100`) gives `d>100`. Heitmann 1990 Thm 2.23 gives
`gcd(deg P, deg Q)>=16`. None of these appears in the counting system, which
sees only `d`.

(c) **New lemma H (every curve of Gamma is hit).** For every component `G`
of `Gamma`, `A_G <= mu-1`.
*Proof.* Suppose a curve `G = {h=0}` misses the image `F(C^2)`. Then `h∘F`
is a polynomial on `C^2` with no zero, so it is constant. Since `F` is
dominant, `h` is constant, a contradiction. Hence a generic `t in G` has
`c_t >= 1` preimages in `X`, and `c_t = mu - A_G`. ∎
The witness has `a f = 2 = mu`, so it violates H. Negative control: the toy
`(a,s^2)` on `C x C^*` in `../chi-ramification-closure/controls.py` has an
empty fibre over `Gamma`, and there the lemma fails exactly because the
unit `s` exists.

(d) **New constraint VC (g(C_l) >= 1).** Nguyen Van Chau, Vietnam J. Math. 42
(2014) 401-406, DOI `10.1007/s10013-014-0088-9` (publisher abstract; registry
`NGUYEN14-RATFIBRES`): a Keller pair `(P,Q)` in which both
`P` and `Q` are rational polynomials is an automorphism. Apply it to
`P'=aP+bQ` and `Q'=a'P+b'Q` for two generic independent directions. Then
`J(P',Q') = (ab'-a'b)kappa != 0`, and the generic fibres of `P'` and `Q'` are
generic `C_l`. If `g(C_l)=0`, both are rational, so the map is an
automorphism and `r=0`. **So `r>0` implies `g>=1`**, that is
`chi(C_l) <= -s`, which is strictly stronger than (U). With (E) this reads

    sum_i (a_i - 1) k_i >= mu + sum_j F_j.                        (VC)

The witness has `g=0` (`C_l = C^*`). Caveat: arXiv v2 claims more: one
rational coordinate would be enough. The journal version states the weaker,
two-rational form, and only that form is used here. The proof and journal/arXiv
comparison have not been audited. The local arXiv v2 PDF is ignored by Git and
is not part of this evidence packet.

(e) Abhyankar-Moh, and Moh's characteristic sequence, need one place at
infinity. `C_l` has `s>=2` places (`s = sum k_i + sum F_j`), so they do not
apply to the pencil member directly. They enter only through the degree
bounds in (b).

## 2. Local structure at an M-place (BGV chart, w16-assembly step 3)

Chart: `x=u^-q`, `y=u^(q+e)(c-beta(1/u))`, `M_i={u=0}`,
`J_(u,c)(A,B) = -q kappa u^(e-1)`. Take generic points of `M_i` in the smooth
part of the chart.

(L1) **`a_i = e_i`.** Near a generic point of `M_i`, the map `V_i -> A2` is
tame cyclic, `(u,v) -> (u^a, v)`, and its Jacobian vanishes to order `a-1`
along `M_i`. Here that order is `e-1` (the unit `-q kappa` does not change
it), so `a=e`. Combined with (A): `c_p = (d-3)q_i - e_i + 1`.

(L2) **Branch of `C_l` at `p=(0,c0)`.** `C_l` is transverse to `M_i`, so `u`
is a uniformizer and `c = c_t(u)` with `c_t(0)=c0`. In the chart of `P2` at
the infinite point, `(v,w)=(y/x, 1/x)`:

    w = u^q,  v = c_t(u) u^(2q+e) - sum_k b_k u^(2q+e-k).

The centre is `xi_i = (v,w) = (-b_(2q+e), 0)`. It does not depend on `c0` or
`t`, so all `k_i` places of every member on `M_i` pass through the **same**
point `xi_i`. When `q=1`, `w=u` and the branch is **smooth** and transverse
to `L_inf`. Then its conductor contribution is purely mixed:
`c_p = sum_{b != B_p at xi_i} I(B_p, b)`. This is the standard conductor of
a multibranch plane point (Casas-Alvero, *Singularities of plane curves*,
§7.5; recalled, not re-read). In general `c_p = c(B_p) + sum I(B_p, b)`.

(L3) **Pair intersection.** Take two M_i-branches with distinct `c0`, either
from the same member or from two members. Two members are disjoint on `V_i`
because `g` is regular there. The two branches have

    I = sum_{zeta^q=1} ord_u(v(u) - v'(zeta u)) >= (2q+e) + (q-1),

with equality `I = 2+e` when `q=1`. The `zeta=1` term is exactly `2q+e`,
because the beta parts cancel and `c0 != c0'`.

(L4) **Exact Bezout at infinity.** On `C_t`, the homogenized `g - t'` equals
`(t-t') z^d`. So for a place `p` with pole `q_p`, the intersection with all
branches of `C_t'` is `d q_p`. Together with L3, this gives the **M-cluster
bound**

    k_i (3 q_i + a_i - 1) <= d q_i,     so a_i <= q_i (d/k_i - 3) + 1,     (MC)

and at `q_i=1` the exact identity `sum_{b' of C_t' at xi_i, b' not on M_i} I = d - k_i(2+a_i)`.
From L2 and L3 the conductor satisfies `c_p >= (k_i - 1)(2+a_i)` at `q=1`.
Together with (A), this gives MC again. MC improves the (A) bound
`a <= (d-3)q+1` by a factor of `k_i`, **but it is still in source units**.

Controls (`m_place_local.py`, `m-place-local-output.txt`). The toys
`X={x!=0}` use the literal chart form with `A=u^e`, `B=c+p(u)`, `q=1`,
`e=1..4` and several `beta`. In every toy the `(x,y)`-Jacobian is constant,
the M-branch is smooth, and the direct intersection of two members at `xi`
equals the pair formula `2+e`. Five out of five pass. The toys are not `C^2`
sources: there the Bezout total is `D-e` instead of `d q`, and the adjunction
has a correction `+e q` from the cleared factor `x^e`. I checked both by hand
on `e=2`, `beta=x^2` (`D=6`, M-branch `c_p=0`, W-branch `(5,6)` with
`c=20=2 p_a`). No `q>1` source control was built. For `q>1`, L3 is the
standard Puiseux resultant formula and was not tested separately.

## 3. The amended system still has witnesses (scoped no-go)

`witness_family.py` adds L1 (mu>=5), L2 (d>=125), H, VC, `a=e` and MC to
every constraint of `../chi-ramification-closure/`. It uses the family
`Gamma` = one curve of degree 2 with normalization A1, one M with `f=q=1` and
`a=mu-1`, and a W part with either one place `(E=mu)` or two places
`(mu-1, 1)` (`m_j >= E_j+1`, `sum EF = mu`). For **every** pair
`5<=mu<=40`, `125<=d<=2000`, a witness exists, with 0 gaps
(`witness-family-output.txt`). For example, `mu=5`, `d=125` gives
`chi=-3`, `g=1`, `s=3`, `c_M=119`, `c_W=15012`. The pattern clearly extends
to all `d`. The old witness fails L1, L2, H and VC (mutated control).

**Why local M-data cannot close.** Every local quantity at an M-place
(`q_i`, `e_i=a_i`, `beta_i`, `c_p`, pair intersections) is bounded only
against `d q_i`, which is Bezout in source units. `mu` enters only through
(E) and the W-places (`sum E_jF_j = mu`, `m_j >= E_j+1`). The only upper
bound on `a_i` in target units is H (`a_i f_i <= mu-1`). H forces
`deg Gamma >= 2` but does not contradict VC.

## 4. Sharper obstruction (what a closure must supply)

With H and VC, `r>0` requires

    mu + sum_j F_j <= sum_i (a_i - 1) k_i,    sum_{M over G} a_i f_i <= mu - 1 for each G,

so `sum_G deg G >= 2`, with a strict surplus of ramification over the
non-proper curve. The missing input is a **target-unit upper bound on the
degree of `Gamma`** of the form `sum_i (a_i-1) f_i deg Gamma_i < mu + sum_j F_j`.
Equivalently, it is a lower bound on the W-cluster intersections that uses
`E_j`: the W analogue of L3/L4, where `ord` of `g-t'` on a W-branch has to be
tied to `E_j` instead of `d`. A candidate source is Jelonek's bound on the
degree of the non-properness set (`literature/jelonek-1993-nonproper.pdf`).
It was not read here, and as recalled it is stated in source degrees
(`deg P deg Q`), so it would have to be converted before it could help.

## Status

- Witness mu=2, d=4: **dead** (BCW/Orevkov/Domrina, GGHV, new H, VC).
- New author-level constraints: H (proved), VC (pencil adapter of
  `NGUYEN14-RATFIBRES`; source proof not audited), `a_i=e_i`, M-branch smooth
  at `q=1`, MC/Bezout identity (controls pass).
- Counting plus local M-data: still satisfiable for all `mu>=5`, `d>=125`
  (scoped no-go). No proof of W16.
- Files: `witness_family.py`, `witness-family-output.txt`, `m_place_local.py`,
  `m-place-local-output.txt`. The journal claim is registered in
  `docs/literature-statements.yaml`; the local arXiv v2 copy is not committed.
