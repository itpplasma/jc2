# The generic fiber of a Keller polynomial over C(r): units, Picard group and the boundary count

9 September 2026. PROVED HERE means a complete author argument below; no
independent review, formal verification or historical-priority claim is made.
Original unrestricted JC2 remains OPEN. Base input: `17e5e6f`.

## Source correction needed for the rank producer — 9 September 2026

The archived producer B, Section 2.1, and the former dashboard conflated two
elliptic families. This changes which attempted rank bounds have actually
been excluded. The archive is preserved as an attempt record, with this
correction controlling its use.

For `m=6k`, substitution `x=r^(2k)X`, `y=r^(3k)Y` transforms
`y^2=x^3+r^m` into `Y^2=X^3+1` over `C(r)`. Thus this family is constant
over the stated field. Every `C(r)`-point of the constant elliptic curve
defines a morphism `P1_C -> E` by properness, and this morphism is constant:
a nonconstant one contradicts Riemann-Hurwitz (`-2` would be a nonnegative
ramification degree). Consequently `E(C(r))=E(C)`. This full group is not
finitely generated; its quotient by the constant trace is zero. It cannot
be used as a rank-68, trace-free member of the displayed family.

The primary source actually inspected is T. Shioda,
[*Some remarks on elliptic curves over function fields*](https://numdam.org/item/AST_1992__209__99_0.pdf),
Astérisque 209 (1992), Example 1, equation (3.3), printed p.109, and the
remark on p.110. Its family is `Y^2=X^3+t^m+1`. The characteristic-zero
remark bounds its rank over `C(t)` by 68, with equality when `360|m`.
It supplies neither unbounded ranks in characteristic zero nor the former
claim of three rational finite branch points for this corrected family.
The positive-characteristic construction on p.109 has different hypotheses
and is not an input for complex JC2.

The rank-bound route is therefore OPEN, not refuted by the archived
example. This correction supplies no new upper bound for the actual Keller
Jacobian. The exact Picard identity and the need for a genuinely independent
bound remain. The same paper's Section 4, equation (4.2), p.110, records the
rational elliptic-surface cap 8 under its rational elliptic-surface
hypotheses; it does not supply a bound independent of genus for the
unrestricted case.

This paper couples the banked same-map normalization boundary (the N disjoint
affine lines `E_j` of `docs/normalization-boundary-budget.md`) to the
polynomial ring structure of the ORIGINAL source `S=C[x,y]` through the
generic fiber of `P` over the function field `k=C(r)`. The new exact global
identity is

    rank Pic^0(Xbar_eta) = N + n_inf - nu_P - 1 >= 0,               (MW)

where `n_inf` counts the places at infinity of the generic fiber of `P` up to
Galois conjugation over `k`, and `nu_P` counts the excess irreducible
components of the fibers of `P`. It is a theorem for every plane Keller map
and every generic choice of target coordinates. It uses `U=A^2` twice:
`S` is a UFD with `S^*=C^*`, and `H^1(U)=H^2(U)=0`. It does not by itself
force `N=0`; Section 8 records the exact first missing implication.

## 0. Notation and banked inputs

`F=(P,Q):U=A^2->Y=A^2`, `det JF=kappa in C^*`, `R=C[P,Q] subset S=C[x,y]`,
`K=Frac R`, `L=Frac S`, `mu=[L:K]`. `A` is the integral closure of `R` in
`L`, `X=Spec A`, `pi:X->Y` finite flat of rank `mu`, `j:U->X` an open
immersion with `F=pi o j` (docs/proof.md, Theorems 3 and 4). The boundary
`Z=X\U` is a disjoint union of smooth affine lines `E_1,...,E_N`
(docs/normalization-boundary-budget.md Theorem BUDGET 1; smoothness from QS in
docs/ramification-controls-normalization-singularities.md, not needed below).
`pi(E_j)=D_{i(j)}` is an irreducible affine target curve with normalization
`A^1_{t_i}`; `psi_j:E_j=A^1_{w_j}->A^1_{t_i}` is a polynomial of degree
`f_j`; `e_j` is the divisorial ramification index of `pi` along `E_j`;
`m_i=sum_{j->i} e_j f_j`. The exact budget is
`mu-1=sum_j e_j f_j+sum_{j,t} b_j(t)` with `b_j(t)>=0`. `mu=1` gives all
four polynomial inverse identities (docs/proof.md Theorem 2), and `N=0`
forces `mu=1` (budget, Section 6).

Coordinates are called generic when no `D_i` is contained in a vertical line
`r=c`. This holds after a generic linear change of the target coordinates,
transported as in docs/proof.md Section 2. All statements below are for such
coordinates; nothing depends on the choice beyond that.

## 1. The generic fiber of P

**Lemma 1.1 (P is not composite; the generic fiber of P is geometrically
irreducible).** Let `k'` be the algebraic closure of `k=C(P)` in `L`. Then
`k'=k`.

Proof. `k'` is a finite extension of `k` inside `L`. The integral closure
`B'` of `C[P]` in `k'` is contained in `S`, because `S` is normal and
`C[P] subset S`. Thus `Spec B'` is a smooth affine curve `C'` with
`C[P] subset B' subset S`, and `P` factors as `U -> C' -> A^1`. The first
map is dominant, so `C'` is unirational, hence rational (Lüroth), and
`B'^* subset S^*=C^*`, so `C'` has exactly one place at infinity:
`C'=A^1=Spec C[P']` and `P=p(P')` with `deg p=[k':k]`. Then
`dP wedge dQ=p'(P') dP' wedge dQ=kappa dx wedge dy`, so `p'(P')` is a unit of
`S`, hence a nonzero constant, hence `deg p=1` and `k'=k`. QED

Since `k` is algebraically closed in `L` and characteristic zero, the generic
fiber of `P` is geometrically integral (Stacks 020I / 0CDW: a variety over
`k` with `H^0` equal to `k` and separable function field is geometrically
integral).

**Definition 1.2.** Put

    X_eta = X x_{A^1_r} Spec k = Spec(A tensor_{C[P]} k),
    U_eta = U x_{A^1_r} Spec k = Spec k[x,y]/(P(x,y)-r),

with `k=C(r)` acting through `r=P`. `X_eta` is a normal affine curve over
`k` with function field `L`, finite of degree `mu` over `A^1_{k,s}=Spec k[s]`
through `Q` (base change of the finite flat `pi`). `U_eta` is open in
`X_eta`. Let `Xbar_eta` be the smooth projective model of `L/k`; `X_eta` is
an open subscheme of it (a normal curve is regular), and

    Xbar_eta \ X_eta = B_inf := { closed points where s=Q has a pole },

because `A tensor k` is the integral closure of `k[s]` in `L`. Write `g` for
the genus of `Xbar_eta`; it is the genus of the smooth compactification of
a generic fiber `{P=c}`.

**Lemma 1.3 (the boundary of U_eta).** The closed points of `X_eta` not in
`U_eta` are exactly the `N` points `E_j` (the generic points of the lines
`E_j`), with residue fields `kappa(E_j)=C(w_j)` and

    [kappa(E_j):k] = d_j := f_j delta_{i(j)},   delta_i := [C(D_i):C(r)] = deg_s d_i(r,s),

where `d_i` is an irreducible equation of `D_i`. Every `E_j` is horizontal,
that is, `P|E_j` is a nonconstant polynomial `P_j(w_j)` of degree `d_j`.

Proof. Closed points of `X_eta` correspond to prime divisors of `X`
dominating `A^1_r`; those not in `U_eta` are the components of `Z`, i.e. the
`E_j`, each of which dominates `A^1_r` since `pi(E_j)=D_i` is not vertical.
The residue field is the function field of `E_j`, and
`[C(w_j):C(t_i)]=f_j`, `[C(t_i):C(r)]=delta_i`. QED

## 2. Units of the generic fiber of U

**Theorem 2.1 (U).** `O(U_eta)^*/k^*` is a free abelian group of rank

    nu_P := sum_{c in C} (m_c - 1),

where `m_c` is the number of irreducible components of the fiber `{P=c}`.
Generators are the classes of the prime factors `h_{c,l}` of `P-c` in `S`,
subject only to the relations `prod_l h_{c,l} = P-c in k^*` (fibers of `P`
are reduced because `dP` never vanishes).

Proof. `O(U_eta)=S[T^{-1}]` with `T=C[P]\{0}`. A unit is `f/p(P)` with
`f in S` and `f g = q(P)` for some `g in S`, `q in C[P]\{0}`. Factor `q(P)`
into the primes `h_{c,l}` of `S`: `S` is a UFD, so every prime factor of `f`
is some `h_{c,l}`. Conversely each `h_{c,l}` divides `P-c in T`. Hence
`O(U_eta)^*` is generated by `C^*`, `T` and the `h_{c,l}`; modulo `k^*`
(which contains `T` and `C^*`) it is generated by the `h_{c,l}` with the
displayed relations. Independence: a monomial `prod h_{c,l}^{a_{c,l}}` lies
in `k^*=C(P)^*` iff for each `c` all `a_{c,l}` are equal (unique
factorization in `S` and the fact that `P-c` is the only prime of `C[P]`
below the `h_{c,l}`). This is exactly the relation module, of rank
`sum_c 1`, leaving rank `sum_c (m_c-1)`. QED

The sum is finite because the generic fiber is irreducible (Lemma 1.1). All
fibers of `P` are smooth, so a reducible fiber is a disjoint union of smooth
curves. For an automorphism `nu_P=0`.

## 3. The Picard group of the generic fiber is generated by the boundary

Choose a smooth projective surface `Wtilde` containing `U` as an open subset
such that `P` extends to a morphism `Ptilde:Wtilde->P^1`: start from
`P^2 supset A^2` and resolve the indeterminacy of the pencil `P` by point
blowups (Zariski; finitely many steps). Put `Dtilde=Wtilde\U`, a projective
curve with irreducible components `Dtilde_1,...,Dtilde_rho`. Call a
component horizontal if `Ptilde` is nonconstant on it, vertical otherwise.

**Lemma 3.1.** `Pic(Wtilde)=H^2(Wtilde;Z)` is freely generated by the classes
of `Dtilde_1,...,Dtilde_rho`.

Proof. `Wtilde` is rational, so `H^1(O)=H^2(O)=0` and `c_1:Pic->H^2(Z)` is
an isomorphism. `U=A^2` is contractible, so `H^1(U)=H^2(U)=0`, and the
long exact sequence of the pair gives `H^2(Wtilde,U)=H^2(Wtilde)`. Lefschetz
duality for the compact oriented 4-manifold `Wtilde` and the closed subset
`Dtilde` gives `H^2(Wtilde,Wtilde\Dtilde)=H_2(Dtilde)`. For a compact
complex curve, `H_2(Dtilde;Z)` is free on the irreducible components: the
normalization is a homeomorphism off finitely many points, and
`H_2(Dtilde)=H_2(Dtilde,F)=oplus_l H_2(Dtilde_l,F cap Dtilde_l)=Z^rho` for
the finite singular set `F`. The composite isomorphism sends the class of
`Dtilde_l` to the corresponding generator (Lefschetz duality is compatible
with the fundamental classes of the components). QED

**Lemma 3.2.** The generic fiber of `Ptilde` is `Xbar_eta`. Restriction
`Pic(Wtilde)->Pic(Xbar_eta)` is surjective, with kernel generated by the
vertical prime divisors of `Wtilde`.

Proof. The generic fiber of `Ptilde` is a projective curve over `k` with
function field `L`, smooth because `Wtilde` is smooth, and it contains
`U_eta`; so it is `Xbar_eta`. Divisors on `Xbar_eta` are the horizontal
prime divisors of `Wtilde`; principal divisors are restrictions of
principal divisors of `Wtilde`. Hence
`Pic(Xbar_eta)=Div(Wtilde)/(vertical+principal)=Pic(Wtilde)/(vertical)`. QED

**Lemma 3.3.** The horizontal components of `Dtilde` are exactly: the
closures `Ebar_j` of the `N` lines `E_j`, and one curve `Sigma_b` for each
`b in B_inf`. Their restrictions to `Xbar_eta` are the closed points `E_j`
and `b` respectively.

Proof. A horizontal component `Dtilde_l` meets `Xbar_eta` in its generic
point, a closed point of `Xbar_eta` not in `U_eta` (else `Dtilde_l` would
meet `U`). By Lemma 1.3 and Definition 1.2, `Xbar_eta \ U_eta={E_j} cup B_inf`.
Conversely the closure in `Wtilde` of any point of `Xbar_eta\U_eta` is an
irreducible horizontal curve disjoint from `U`: if it met `U`, its generic
point would be a closed point of `U_eta`. Distinct points have distinct
closures. QED

**Theorem 3.4 (G).** `Pic(Xbar_eta)` is generated by the classes of the
closed points `E_1,...,E_N` and `b in B_inf`.

Proof. Combine Lemmas 3.1 to 3.3: `Pic(Wtilde)` is generated by all boundary
components, vertical ones die in `Pic(Xbar_eta)`, and the horizontal ones
restrict to the listed points. QED

## 4. The exact rank identity

**Theorem 4.1 (MW).** Let `n_inf=#B_inf` be the number of closed points of
`Xbar_eta` at infinity. Then

    rank Pic(Xbar_eta) = N + n_inf - nu_P,
    rank Pic^0(Xbar_eta) = N + n_inf - nu_P - 1,

and `Pic^0(Xbar_eta)` is a finitely generated abelian group. In particular

    nu_P <= N + n_inf - 1.                                        (4.2)

Proof. By Theorem 3.4 the map `Z^{N+n_inf}->Pic(Xbar_eta)` sending the basis
to the classes of the points is surjective. Its kernel consists of the
divisors `sum a_j E_j+sum a_b b` that are principal, `=div(phi)` with
`phi in L^*`. Such `phi` has no zero or pole on `U_eta`, so
`phi in O(U_eta)^*`; conversely every unit of `U_eta` has divisor supported
on `{E_j} cup B_inf`. The map `O(U_eta)^*->Z^{N+n_inf}`, `phi->div(phi)`, has
kernel `H^0(Xbar_eta,O)^*=k^*`, since `Xbar_eta` is projective and
geometrically integral. Hence the kernel of `Z^{N+n_inf}->Pic(Xbar_eta)` is
`O(U_eta)^*/k^*`, free of rank `nu_P` by Theorem 2.1. This gives the first
identity and finite generation. The degree map `Pic(Xbar_eta)->Z` has
nonzero image (a closed point has positive degree) and kernel
`Pic^0(Xbar_eta)`, giving the second identity and (4.2). QED

**Remark 4.3 (Tsen).** `k=C(r)` is a `C_1` field (Tsen's theorem), so
`Br(k)=0` and `Pic^0(Xbar_eta)=Jac(Xbar_eta)(k)`, the Mordell-Weil group of
the Jacobian of the generic fiber of `P` over `C(r)`. Theorem 4.1 therefore
computes this Mordell-Weil rank from the same-map boundary count `N`, the
places at infinity of `P` and the reducible fibers of `P`. The identity is
consistent with the Shioda-Tate formula for the fibration `Ptilde` (Section
9 records the independent check), but its proof above does not use that
formula.

## 5. Genus zero: the exact count and a Razar-type criterion

**Theorem 5.1.** If the generic fiber of `P` is rational (`g=0`) then

    nu_P = N + n_inf - 1.

Proof. A smooth projective curve of genus zero over the `C_1` field `k` has
a rational point (a conic over a `C_1` field has a point), hence is `P^1_k`,
so `Pic^0(Xbar_eta)=0` and Theorem 4.1 gives equality. QED

**Corollary 5.2.** If the generic fiber of `P` is rational and every fiber of
`P` is irreducible, then `N=0`, hence `mu=1` and `F` is a polynomial
automorphism with all four inverse identities.

Proof. `nu_P=0` and `n_inf>=1` force `N=0` in Theorem 5.1; the budget
Section 6 then gives `mu=1`, and docs/proof.md Theorem 2 finishes. QED

Criteria of this shape (rationality plus irreducibility of the fibers of one
component) are attributed in the literature to Razar (1979) and Heitmann
(1990); their exact statements were NOT checked in this run and no priority
is claimed. The point here is that the criterion falls out of the banked
same-map boundary with a three-line proof, and that (4.2) survives for
every genus.

## 6. Riemann-Hurwitz for Q on the generic fiber

**Proposition 6.1 (H).** `Q:Xbar_eta->P^1_k` is finite separable of degree
`mu`, étale over `A^1_k` minus the closed points `[D_i]` (whose residue field
is `C(D_i)=C(t_i)`), with

    2g-2 = -mu - sum_{b in B_inf} deg(b) + sum_j (e_j-1) f_j delta_{i(j)},
    sum_{b in B_inf} e_b deg(b) = mu.

Proof. Degree `mu` is the degree of `A tensor k` over `k[s]`. Over `U_eta`
the map is étale (base change of the étale `F`). The closed points of
`X_eta` outside `U_eta` are the `E_j`, whose local rings are the DVRs
`O_{X,E_j}` over `O_{Y,D_i}`, with ramification index `e_j` and residue
degree `f_j` by definition; `[kappa([D_i]):k]=delta_i`. Tame ramification
in characteristic zero gives the Hurwitz formula
`2g-2=-2mu+sum_x (e_x-1)[kappa(x):k]` (Hartshorne IV.2.4 over an arbitrary
field of characteristic zero; the residue-degree factor is the degree of the
closed point). The fiber over `s=infinity` has total degree `mu`. QED

Combining with Theorem 4.1 gives, for every plane Keller map,

    2g = 2 - mu - sum_b deg(b) + sum_j (e_j-1) f_j delta_{i(j)},
    rank Pic^0 = N + n_inf - nu_P - 1,

with `n_inf <= sum_b deg(b) <= mu`. Both are exact; neither forces `N=0`.

**Proposition 6.2 (genus one; QUOTED-AND-ADAPTED input).** If `g=1` then

    N + n_inf - nu_P - 1 <= 8.

Proof. `Jac(Xbar_eta)` is an elliptic curve `E/k`. Let `W_min` be a
relatively minimal model of the genus-one fibration `Ptilde` and `J->P^1`
the relatively minimal elliptic surface with section whose generic fiber is
`E` (the Jacobian fibration). It has the same Euler number as `W_min`,
namely `12 chi(O_{W_min})=12`, so `chi(O_J)=1`; the canonical bundle formula
then gives `K_J=-F`, so `p_g(J)=P_2(J)=0` and `q(J)=0`, and `J` is a
rational elliptic surface with section, `rho(J)=10`. The Shioda-Tate formula
for elliptic surfaces with section gives `rank E(k)=8-sum_v(m_v-1)<=8`
(Shioda, Comment. Math. Univ. St. Pauli 39 (1990), Theorem 1.3 and Section
10 for rational elliptic surfaces). Theorem 4.1 and Remark 4.3 identify the
left side. QED

The inputs (Noether's formula for elliptic fibrations, invariance of the
Euler number under passage to the Jacobian fibration, the canonical bundle
formula) are standard and were not re-proved here. The bound is exact but
does not force `N=0`; it caps the boundary count by `8+nu_P+1-n_inf` when the
fibers of `P` are elliptic. For `g>=2` the Picard number of a pencil on a rational surface is
unbounded, but the slope inequality still gives a cap in terms of `g`.

**Proposition 6.3 (genus at least two; QUOTED-AND-ADAPTED input).** If
`g>=2` then

    N + n_inf - nu_P - 1 <= 4g + 4,

hence, with Proposition 6.1,

    N + n_inf <= nu_P + 9 - 2mu - 2 sum_b deg(b) + 2 sum_j (e_j-1) f_j delta_{i(j)}.

Proof. Let `W_min` be a relatively minimal model of the fibration `Ptilde`
(contract `(-1)`-curves in fibers). The rank of `Pic^0(Xbar_eta)` depends
only on the generic fiber, and the Shioda-Tate count on `W_min` gives
`rank<=rho(W_min)-2`. `W_min` is rational, so Noether's formula gives
`rho(W_min)=10-K^2`. Xiao's slope inequality for a relatively minimal
fibration of genus `g>=2` over `P^1` (Xiao, Math. Ann. 276 (1987), Theorem
2: `K_f^2>=(4-4/g) chi_f`) with `chi_f=chi(O)+(g-1)=g` and
`K_f^2=K^2+8(g-1)` gives `K^2>=4-4g`, so `rho(W_min)<=4g+6` and
`rank<=4g+4`. QED

This is the only `N`-free upper bound found in this wave (producer B). It
is not terminal: `g` is controlled by the target degrees `delta_i` through
Proposition 6.1, and no bound on `delta_i` or on `nu_P` in terms of `mu`
alone is available; each attempt reintroduces `N`.

## 7. The retained companion is an étale replica of the target curve

**Proposition 7.1 (E).** Let `C_i=F^{-1}(D_i) subset U` be the retained
companion of `D_i`. Then:

1. `C_i->D_i` is étale, so `C_i` is étale-locally isomorphic to `D_i` at every
   point; singular points of `D_i` reappear with the same analytic type at
   each of their retained preimages.
2. The normalization of `C_i` is `C_i x_{D_i} A^1_{t_i}`, and it is étale
   over `A^1_{t_i}`.
3. Let `Cbar_i` be the closure of `C_i` in `X` and `Chat_i` the normalization
   of `Cbar_i`. Then `Chat_i->A^1_{t_i}` is finite of degree `mu-m_i`, and it
   is ramified only at points `xi` lying over boundary points `z in E_j`,
   `j->i`.
4. For a boundary point `z=nu_j(t)` and the branch `t` of `D_i` selected by
   `psi_j(t)`, the point correction of the budget is

       b_j(t) = sum_{xi in Chat_i : xi -> z, xi -> t} e_xi,

   the total local degree of `Chat_i->A^1_{t_i}` at the points of `Chat_i`
   above `z` on the branch `t`. In particular `b_j(t)=0` iff no branch of the
   retained closure passes through `z` above the branch `t`.

Proof. 1. `F` is étale on `U` (docs/proof.md Theorem 1), and `C_i->D_i` is
its base change along `D_i->Y`. 2. `A^1_{t_i}->D_i` is finite birational;
its base change `C_i x_{D_i} A^1_{t_i}->C_i` is finite birational with normal
source (étale over the regular `A^1`), hence the normalization. 3.
`Cbar_i` is the union of the retained components of `pi^{-1}(D_i)`; `pi`
restricted to it is finite of degree `mu-m_i` (docs/normalization-boundary-budget.md
(B7)); normalization of a finite map of curves is finite; off the boundary
it coincides with 2. 4. In the local conservation (B5) of the budget paper,
`b_j(t)` counts the retained points over a generic point `w` of the branch
`t` near `v=pi(z)` that converge to `z`. Those points lie on `C_i`, and
their number equals the sum of the local degrees over the branch `t` of the
branches of `Cbar_i` through `z` above that branch, i.e. the displayed sum.
QED

**Proposition 7.3 (per-line Euler characteristic; QUOTED input).** For
every value `c`, with `U_c={P=c}` and `X_c=pi^{-1}(r=c)`,

    chi(U_c) = mu - sum_{z in X_c cap Z} ell(z),

where `ell(z)` is the local fiber length of `pi` at `z`. For generic `c`
this reads `chi_gen=mu-sum_j e_j d_j`. Suzuki's inequality
`chi(U_c)>=chi_gen` for every fiber of a primitive polynomial on `C^2`
(Suzuki, J. Math. Soc. Japan 26 (1974), the nonnegativity of the Milnor
number at infinity; also Hà-Lê 1984; QUOTED, not re-proved here) then gives,
for every `c`,

    sum_{z in X_c cap Z} [ e_j k_j(t_z) (m_z - 1) - b_j(t_z) ] >= 0,      (7.4)

where `z=nu_j(t_z)` and `m_z` is the intersection multiplicity at `pi(z)`
of the line `r=c` with the branch of `D_{i(j)}` selected by `psi_j(t_z)`.

Proof. Integrate the constructible function `ell` over the finite flat
`X_c->A^1_s` as in docs/normalization-boundary-budget.md Section 6:
every fiber sums to `mu`, `ell=1` on `U_c` because `F` is étale, and
`chi_c=chi` for complex varieties. For generic `c` the boundary points of
`X_c` are the `d_j` generic points of `E_j`, where `ell=e_j`. For arbitrary
`c`, `ord_z(P|E_j-c)=k_j(t_z) m_z` and `ell(z)=e_j k_j(t_z)+b_j(t_z)`; sum
over `z` and compare with `sum_j e_j d_j=sum_j e_j sum_z k_j(t_z) m_z`. QED

**Corollary 7.5 (pointwise bound on the corrections).** Fix a target point
`v` and choose the direction of the pencil generic among lines through `v`.
Then every other intersection of that line with the nonproper curves is a
transverse smooth point with `b=0`, and (7.4) localizes to

    sum_{z in pi^{-1}(v) cap Z} b_j(t_z) <= sum_{z in pi^{-1}(v) cap Z} e_j k_j(t_z) (m_z - 1),

where now `m_z` is the multiplicity of the selected image branch at `v`.
In particular, if every selected branch over `v` is smooth then all
corrections over `v` vanish (a cheap partial form of ZC), and a singular
selected branch of multiplicity `m` with `k=1` alone over `v` has
`1<=b<=e(m-1)`. SR (`b=m-1`, `e=2`) and QSE (`b=n(m-1)-1`, `e=n+1`) satisfy
the bound with slack `m-1` and `m` respectively.

REFUTED (producer A, Section 4, Corollary 4.3): the stronger claim that
`b` vanishes at EVERY boundary point. Its argument assumed that a generic
line through `v` meets every selected branch with multiplicity one; a
singular branch of multiplicity `m>=2` meets every line through `v` with
multiplicity at least `m`, and by ZC the points with `b>0` are exactly the
singular selected branches. The corrected statement is Corollary 7.5.

**Corollary 7.2 (Hurwitz on the companion).** Write `Chat_i=sqcup_l Chat_{i,l}`
with genera `g_{i,l}` and degrees `n_{i,l}` over `A^1_{t_i}`,
`sum_l n_{i,l}=mu-m_i`. For every boundary point `z in E_j`, `j->i`, and
every branch `tau` of `D_i` at `pi(z)`, let `B(z,tau)` be the total local
degree and `beta(z,tau)` the number of points of `Chat_i` above `(z,tau)`.
Then

    sum_l (2g_{i,l}-2) = -2(mu-m_i) + sum_{z,tau} (B(z,tau)-beta(z,tau)) + sum_{xi over t=infinity} (e_xi-1).

The own-branch terms are `B(z,t)=b_j(t)`; the cross-branch terms
`B(z,tau)`, `tau != t`, are NOT counted by the budget and are the retained
sheets that reach `z` along another branch of `D_i`. Nodal
self-intersections of `D_i` produce such terms with `B=e_j`, as the local
model `u^{e_j}=w-w_0` shows.

## 8. What is and is not proved; the first missing implication

PROVED HERE for every plane Keller map in generic coordinates: Lemma 1.1,
Theorems 2.1, 3.4, 4.1, 5.1, Corollary 5.2, Propositions 6.1, 7.1 and
Corollary 7.2. The inputs used from outside the repository are: Lüroth;
Zariski resolution of a pencil by point blowups; Lefschetz duality and the
homology of compact curves; `Pic=H^2` on rational surfaces; Tsen's theorem;
the Hurwitz formula over a field of characteristic zero. None of the
local classification theorems ZC/SR/QS is a premise.

The identity (MW) is a genuine same-map global constraint: it ties the number
`N` of boundary lines of the actual normalization to invariants of the
polynomial `P` alone (`n_inf`, `nu_P`, and the Mordell-Weil rank of its
generic fiber). It uses `U=A^2` through unique factorization and trivial
units of `S` (Theorem 2.1) and through `H^1(U)=H^2(U)=0` (Lemma 3.1). For a
smooth affine surface with nontrivial `Pic` or `H^2` (Danielewski surfaces,
Orevkov-type étale non-`A^2` sources) the formula changes, which is why the
identity is not a mere topological bookkeeping of the finite map.

FIRST MISSING IMPLICATION. Theorem 4.1 gives only the sign constraint
`rank Pic^0>=0`, i.e. `nu_P<=N+n_inf-1`. To conclude `N=0` one needs an
INDEPENDENT upper bound on `rank Pic^0(Xbar_eta)` in terms of the same data
that is smaller than `N+n_inf-nu_P-1` whenever `N>=1`, or an independent
lower bound on `nu_P`. Neither is supplied here. In particular:

- the Hurwitz formula of Section 6 determines `g` but not the Mordell-Weil
  rank;
- the étale structure of `Q` on `U_eta` (branching only over the rational
  closed points `[D_i]` and infinity) has not been turned into a rank bound;
- the specialization of `Pic^0(Xbar_eta)` at special values `c` has not been
  related to the reducible fibers, and reducible fibers can be irreducible
  in every direction except finitely many.

The genus-zero case is the sharp form of the gap: there (MW) is an equality
`nu_P=N+n_inf-1`, so a nontrivial boundary forces reducible fibers of `P`,
but reducible fibers are not excluded by any banked theorem.

Producer results of this wave (archived in
`research/checkpoints/2026-09-09-fibration/`, attempt records):

- A: a fiber component whose closure in `X` meets no ramified boundary line
  is a smooth closed curve isomorphic to `A^1` on which `Q` is an
  isomorphism (PROVED, using UR); if it is closed in `U` it is an embedded
  line, and finishing from there is equivalent, for the given map, to the
  injectivity-on-a-line theorem of Gwoździewicz (QUOTED-UNCHECKED). The
  existence of such a component is therefore a reformulation of the target,
  not a producer; moreover the Picard datum `ord_{E_j}(h)` of a fiber
  component does not determine whether its closure meets `E_j`.
- B: the identity was re-derived by the Shioda-Tate count with no
  discrepancy; on the Danielewski surface `xz=y^2-1` it fails by exactly
  `rank Pic=1`, isolating Theorem 2.1 as the plane input. The only `N`-free
  cap is Proposition 6.3.
- C: at the unique point where the closure of `E_j` meets the preimage of
  the target line at infinity, adjunction gives
  `e_j Ebar_j^2 + a_{G_j} + sum a_{C_l} = -2` with `Ebar_j^2<=-1`, and
  `e_j-1` is the source discrepancy of `Ebar_j`; a numerical tree satisfying
  every identity with `e_j=2` shows these identities cannot force `e_j=1`.

## 9. Controls

- Automorphism: `N=0`, `n_inf=1`, `nu_P=0`, `g=0`: `rank Pic^0=0`. Consistent.
- Non-Keller `P=x^2y+x` on `A^2` with no map (only the fibration statements
  apply): generic fiber `{x^2y+x=c}` is `C^*`, so `g=0`, two places at
  infinity, and the fiber `c=0` is `{x=0} cup {xy=-1}`, so `nu_P=1`. Here the
  horizontal boundary components in the resolved pencil number `n_inf=2` and
  the count reads `1=0+2-1`. Lemma 1.1's Keller step (`p'(P)` a unit) is not
  available, but `P` is primitive anyway; Theorem 2.1 and 3.4 hold for any
  primitive polynomial. The identity therefore does not by itself see the
  Keller condition; it sees `U=A^2`.
- `P=xy`: generic fiber `C^*`, `nu_P=1` (fiber `0` has two lines),
  `n_inf=2`: `1=0+2-1`. Consistent.
- The three-variable control of docs/control-normalization.md is not a plane
  map; Theorem 2.1 holds for `C[x,y,z]`, but Lemma 3.1 and the curve
  arguments of Sections 3-7 are genuinely two-dimensional. No claim is made
  in dimension three.

Producer reports for this framework are archived in
`research/checkpoints/2026-09-09-fibration/`; they are attempt records,
not additional proved inputs, unless promoted into this file.
