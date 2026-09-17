# Resolution: (a) generalizes and subsumes (b); no contradiction

17 September 2026. **STATUS: AUTHOR-PROOF.** Checker: `check_tension.py`
(independent oracle per sub-claim, PASS, exact sympy, no genericity claimed
beyond what each check computes). Independent mathematical review pending.

## Verdict

Type **(i) with a correction to the naive reading**: (a) does make (b)'s
"nontrivial condition" *vacuous in a precise, restricted sense* — but this is
not because (a) shows the condition is false, empty, or that b's formula is
wrong. It is because (a) proves a **strictly stronger, more general** fact by
an independent method, and in doing so identifies and repairs an actual
algebra bug that was the entire reason b's derivation stalled at `r=2` or
`v<=3`. Once repaired, b's formula holds for all `r,s,n` and becomes an
instance of (a)'s theorem. b's own text already anticipated the outcome (it
never claimed the top channel alone decides anything); (a) closes off the
*strategy* of trying harder on more high channels, not b's specific result.

## The proof, in four lemmas (all independently re-derived and checked)

**Lemma A** (= a's note 02 eq. 1, re-derived by hand and checked
numerically). For monic `F` of `y`-degree `d>=2` and `Theta_m=(F^{m/d})_+`
(`0<=m<=d`, each monic of degree `m`): `deg_y J(F,Theta_m) <= d-2` for every
`m`. *Proof*: `J(F,Theta_m)=-J(F,H_m)` where `H_m=F^{m/d}-Theta_m=O(y^{-1})`
formally; `F_x` has degree `<=d-1` (monic `F` kills the `X`-derivative of the
leading term), `(H_m)_y=O(y^{-2})`, `F_y` has degree exactly `d-1`,
`(H_m)_x=O(y^{-1})`; the polynomial `J(F,Theta_m)` equals a Laurent series
with no term above degree `d-2`, hence has that degree bound. Checked
(`check_tension.py::check_lemma_A`) for `F` monic degree 4 in `y`, all five
`Theta_0..Theta_4` computed by an independent series method (substitute
`y=1/t`, expand `(t^d F(1/t))^{m/d}` in `t`, read off `t^0..t^{-m}` back into
`y`-powers): `Theta_4==F` exactly (sanity), and every intermediate
`J(F,Theta_m)` has `deg_y<=2=d-2`.

**Lemma B** (= a's note 02 eq. 5/9, sufficiency direction). For *arbitrary*
scalars `c_m in C` (not required to make `J(F,G)` constant, or even to
satisfy any other equation), `G=sum c_m Theta_m` gives `deg_y J(F,G)<=d-2`,
since `q_m'=0` identically kills the second sum in `J(F,G)=sum q_m
J(F,Theta_m) - F_y sum q_m' Theta_m` (product rule for `J`, re-derived:
`J(F,uv)=v J(F,u)+u J(F,v)`). Checked directly: `F` degree `N=4` (`r=2,n=2`),
five *unengineered* random integer scalars `c_m`, `deg_y J(F,G)` computed
independently by `sympy.diff` came out exactly `2=N-2`, matching the bound
with no slack used up. `J(F,G)` itself is **not** a constant here (no
Keller-ness assumed) — this is the point: the bound is a property of the
scalar family, not of being an actual solution.

**Lemma C** (D-adic transport, elementary, does not need a's Sections 3-4).
For *any* monic `D` of degree `n` with `N=rn`, if `deg_y H<=N-2` then the
canonical digit `pi_l(H)=0` for every `l>=r`. *Proof*: if `pi_L` is the
highest nonzero digit, uniqueness of the base-`D` expansion forces
`deg_y H = Ln+deg_y(pi_L) >= Ln`; combined with `deg_y H<=N-2=rn-2<rn`,
`L<=r-1`. Checked: applying this to `H=J(F,G)` from Lemma B's example (with
an *unrelated* auxiliary monic `D` of degree `n=2`) gives digit list of
length 2 (indices 0,1 only) — index `>=r=2` is vacuously absent, matching
the prediction exactly.

**Lemma D** (necessity, = a's note 02 section 2, re-derived independently).
If `J(F,G)=kappa` is literally constant and `d=deg_y F>=2`, every `q_m` in
`G=sum q_m(X)Theta_m` is a complex scalar. *Proof*: if `M*` is the largest
`m` with `q_m'!=0`, the term `-F_y q_{M*}'(X) Theta_{M*}` has `y`-degree
exactly `d-1+M*` with leading `X`-coefficient `d*q_{M*}'(X)!=0`; every other
term in the full expansion has strictly smaller `y`-degree (first sum:
`<=d-2<d-1`; other second-sum terms: `<d-1+M*`), so this term cannot cancel,
forcing `deg_y J(F,G)=d-1+M*>=d-1>=1>0`, contradicting `J(F,G)` constant.
Hence no such `M*` exists.

**Chaining B+D**: an actual Keller mate `Q` of `P` (`J(P,Q)=kappa`,
`d=N=rn>=4` since `r>=2,n>=2`) is, by D, forced into the scalar-Faber-of-`P`
family; by B (or directly by the same computation with `q_m` all constant),
every canonical D-adic digit index `>=r` of `J(P,Q)` — in particular index
`r+s-1` — vanishes **automatically**, i.e. without needing any separate
carry computation. This is the exact sense in which b's condition is
"forced with no content beyond Keller-ness itself": it is not an
*additional* cut on the parameter space once Faber-scalarity is used; it is
implied by it.

## The bug in (b), confirmed independently

`check_tension.py::check_product_rule_bug` derives, by direct symbolic
Leibniz expansion of `J(A*D^j, E*D^i)` for concrete `A,D,E` (not the ones in
either packet, to make the check independent), the exact identity
`J(A D^j,E D^i)=D^{i+j}J(A,E)+D^{i+j-1}[j*A*J(D,E) + i*E*J(A,D)]`. b's
`00-top-equation.md` section 1 displays the bracket as
`j*A_j*E_i*J(D,E_i) + i*E_i*J(A_j,D)` — an **extra factor of `E_i`** on the
first term. The checker confirms the corrected bracket matches the direct
computation exactly (residual `0`) and b's literal bracket does **not**
(nonzero residual). This is precisely the bug (a)'s note 01 section 0 names
("the extraneous `E_i` produces its degree `4n-4` and fictitious third
carry"). With the fix, the offending family's generic degree drops from
`4v-4` to `3v-3`, closing b's own "first open gap" (`00-top-equation.md`
section 4) for all `r,s,n`, not just `r=2` or `v<=3`.

## Mandatory controls

**Identity map.** `J(x,y)=1`, `J(y,x)=-1` — basic sanity of the `J` used
throughout, consistent.

**Carry falsifier** (`D=y^2+x,r=2,s=3,R=xy,E_2=-3y`, from
`research/literature/check_dadic_carry.py`), reproduced independently: `P,Q`
built as stated; `J(D,E_2)=-3`, a genuine nonzero constant (`deg_y=-inf<v`,
trivially inside the classified family since a constant is the `k=0`-only,
`b_0` = constant, `c_k=0` case of a's note 03 classification); actual
highest D-adic digit of `J(P,Q)` is index **2**, not `r+s-1=4` — channel 4 is
absent. The formula `r*carry_D(J(D,E_2)) = 2*pi_1(-3) = 2*0 = 0` matches
exactly. This is consistent with **both** claims and with this resolution:
the falsifier refutes the *retracted* naive top-degree guess
(`J(D,E_{s-1})=0` at raw index `r+s-2`), not (a) or (b), and every quantity
this resolution's mechanism predicts (channel 4 absent, formula value `0`)
matches the independent computation exactly.

**The `r=1` trap.** Checked explicitly (`check_tension.py::check_r1_trap`):
at `r=1`, `N=n`, so Lemma C's bound `deg_y H<=N-2=n-2<n` forces `H` to be a
**single digit** (`pi_0` only) by bare Euclidean division — true for *any*
`H` of that degree, Faber structure or not (checked: a random, non-Faber
`H=x^3+7` of `deg_y=0<n-2`-consistent bound trivially has only `digit_0`).
At `r=1` the "index `>=r` vanishes" statement is therefore **content-free**:
it never invokes Lemma A/B/D, only the definition of Euclidean division. By
contrast at `r=2` a random `H` of the *same* degree bound (`deg_y H<=N-2=2`,
`N=4`) that is **not** built from a Faber-scalar `G` generically has nonzero
digits at low index only by luck of its low degree, but the *interesting*
claim — that `H=J(P,Q)` specifically avoids index `>=r=2` — genuinely needs
Lemma A/B; picking `Q` outside the scalar-Faber family breaks the bound (not
separately re-tested here beyond Lemma A/B's role, since Lemma B is exactly
the load-bearing step this control interrogates: it does not hold for
arbitrary, non-scalar `Q`). This resolution's chain (B+D) is therefore
**not** an argument that would "also work at `r=1`" for a nontrivial reason;
it degenerates there for the trivial reason b's own `00-top-equation.md`
section 4 discipline check already names for a different but analogous
collapse (`R=0` when `r=1`).

## First unsupported step (discipline)

None found in the chain above under the stated hypotheses (`r>=2`, `n>=2`,
`D` monic). Not independently re-verified here: the classical foundation
that `Theta_m` are genuine *polynomials* (not just formal Laurent series)
for monic `F in C[X][Y]` — this is imported machinery both (a) and (b)
already rely on throughout the project (AM73-GADIC-type fact); spot-checked
computationally on the Lemma A/B example (`Theta_4==F` exactly, all
`Theta_0..Theta_4` came back polynomial with no residual `t`-dependence) but
not reproved. Also not verified: (a)'s note 02 sections 3-4 detailed
transport formulas (eq. 3,5,6) connecting specific `b_k(X)` to specific
`q_m` — not needed for this resolution, since Lemma C reaches the same
headline conclusion by a shorter, self-contained route.

## Strategic consequence

The high-channel direction — using D-adic digits at index `>=r`, reached by
successive careful carry-tracking, as an *independent* source of new
constraints on `E_{s-1}` (or any higher `E_i`) beyond what Faber-scalarity
already gives — is **retired**. Every such channel is automatically zero for
any actual Keller mate, and by (a)'s note 03 classification the most any of
them can ever pin down is that `E_{s-1}` lies in `b_0(X) + span_C{Psi_1,...,
Psi_{n-1}}` (the free-`b_0` Faber-of-`D` family), never that `E_{s-1}` is a
genuine constant — so this route cannot settle the primitive/composite
dichotomy for `D` regardless of how many further channels are computed.
Finishing b's `r>=3,v>=4` case (now closed by the bugfix) or computing
channel `r+s-2` and beyond adds no new leverage. Any further progress on
compositeness must come from the **low** channels `C_0,...,C_{r-1}`, from
the native RNS support constraints, or from a genuinely different mechanism
(b's own Tschirnhausen-shift attempt in `02-verdict.md` Task 3, still OPEN,
not touched here) — not from more high-channel algebra.
