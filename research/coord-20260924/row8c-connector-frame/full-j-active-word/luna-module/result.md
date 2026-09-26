# Relative-module audit of the ROW8C connector consumer

24 September 2026. **AUTHOR NOTE; bounded consumer analysis, not independently
reviewed.** This tests only whether the reviewed fixed-core consumer or a
relative permutation module supplies the missing action/cost for actual
connectors. It proves no source-level connector identity and excludes no
ROW8C source.

## Frozen frame and claim

Use the literal split first-free original-plane source, with output coordinates
`X=P,Y=Q`, the same basepoint and source-sheet labels `Omega`, and the actual
full-complement action `rho: pi_1(A^2 minus D,b) -> Sym(Omega)`. Keep the
complete reduced nonproper divisor, every inactive component, and every
index-one missing prime; `u` counts those index-one primes. Keep the same
paths defining the based local groups `K_y` and their matching transported
sets `A_y`. Under the reviewed affordability condition (FC), put

```text
H0 = <K_y : y in T0>,       A_* = intersection_(y in T0) A_y,
|A_*| >= 1+u,                H0 fixes A_* pointwise.
```

No path, label, prime, or coordinate is changed here. A candidate
`c_j=alpha_j*tau_j^(-1)` is a conjugating comparison unless explicitly
adjoined as a generator; those roles remain distinct.

**Finding.** A relative permutation module exactly records the action of a
specified connector word, but it cannot infer that action from (FC), normal
generation, or linking data. Its factorwise zero criterion is precisely the
missing transported-set certificate. The reviewed budget also supplies no
upper bound charging added connector costs.

## Exact module statement

Let `V=Z[Omega]` with basis `e_omega`, and `E=Z[A_*]` (not presumed invariant
under the full group). For a based word `g`, define its displacement map

```text
D_A(g) = (rho(g)-I)|_E : E -> V.
```
Then `D_A(g)=0` if and only if `rho(g)` fixes every member of `A_*`.
For a left-action factorization `g=g_1...g_n`,

```text
D_A(g) = sum_(k=1)^n rho(g_1...g_(k-1)) (rho(g_k)-I)|_E.       (1)
```
If `g_k=a_k b_k^(epsilon_k) a_k^(-1)`, its individual summand vanishes
exactly when `rho(b_k)^(epsilon_k)` fixes
`rho(a_k)^(-1)(A_*)` pointwise. Thus the factorwise transported-set test
implies `D_A(g)=0`, and is equivalent to vanishing factor by factor. Vanishing
of the total map in (1) does **not** imply each factor vanishes: terms may
cancel (already `q q^(-1)=1`). A module formulation of the whole-word test is
therefore an exact repackaging of the missing word action, not a new reason
that the word fixes the core.

The six-sheet control is the hostile check on replacing this certificate by
normal generation or linking. With `S={1,2,3}`, `T={4,5,6}`, its meridian
`n=(4 5 6)` fixes `S`, while the conjugate `c n c^(-1)=m=(1 2 3)` moves
`S`; inverse transport sends `S` to `T`, where `n` acts nontrivially. The
reviewed action is transitive and retains the stated `(6,5)/(6,6)` linking
comparison and peripheral relation. This is an abstract control, not a
counterexample satisfying the actual Keller/C/126 source contract.

## Connector costs and the budget boundary

If the loops `c_1,...,c_s` are adjoined and
`H=<H0,rho(c_1),...,rho(c_s)>` is transitive, every `a in A_*` must be moved
by at least one added loop. Counting moved labels gives the reviewed bound

```text
sum_j |supp(rho(c_j)) intersect A_*| >= |A_*| >= 1+u.         (2)
```
If `H0` has `b` orbits, orbit joining also requires

```text
sum_j ind(rho(c_j)) >= b-1.                                  (3)
```
Since `|supp(g)| <= 2 ind(g)` for every permutation, (2) also gives
`sum_j ind(rho(c_j)) >= ceil((1+u)/2)`. These are necessary added-loop costs;
(2)--(3) do not bound connectors used only to choose local paths.

None of these costs is charged by (FC), whose left side counts repeated
supports of selected generic active-fibre meridians and whose right side is
the selected branch-defect sum `Delta`. The same-normalizer identity
`sum_i w_i + Delta = mu-1-u` contains no term for an independent connector
word. A strict lower bound on an uncharged word cannot contradict (FC).
To use a module cost, one still needs an actual full-`J` word and a source
argument placing its displacement/index in a budget with a matching upper
bound. The six-sheet control forbids deriving that placement from linking or
normal generation alone.

Projection-base lassos are the one settled suffix: on the frozen carrier the
reviewed no-go proves `rho(J_X)=1`. A connector in `J_X` has zero displacement
and cannot join orbits. A connector outside `J_X` can contain active fibre
meridians and needs its exact action or factorwise transported-set checks.

## Surviving conditional suffix and next test

- If final based local groups themselves act transitively, the reviewed subset
  inequality applies and (FC) is impossible. Rewhiskering alone adds no
  generator to that subgroup.
- If all added loops fix `A_*` (whether by a full-word identity or certified
  factorwise), the augmented subgroup remains intransitive.
- If added loops make it transitive, (2)--(3) hold, but a consumer must charge
  their movement/index or prove a surviving common fixed sheet. Current (FC)
  does neither.
- For each concrete `c_j`, first reduce in the retained full-`J`
  presentation. If it lies in `J_X`, use the zero-action result. Otherwise
  freeze its factors, the same `Omega` labels and `A_*`, test the whole
  displacement `D_A(c_j)`, and separately test each factor on
  `rho(a_k)^(-1)(A_*)`. A nonzero factor displacement falsifies the
  factorwise route but not a possible whole-word cancellation; nonzero
  `D_A(c_j)` means this core is not fixed by that connector.

**First gap:** no actual source-marked active-meridian connector word or
factorwise action on the inverse-transported `A_*` is supplied. **Cheap
falsifier:** one retained factor moving a point of its inverse-transported
`A_*` disproves the factorwise certificate; a nonzero whole-word displacement
disproves pointwise core preservation. **Next test:** freeze one nonempty
proper `T0`, the existing paths `alpha_j,tau_j`, all matching sets and
retained/missing labels, then perform the full-`J` reduction and module tests
above; only after that can an upper cost be compared with a consumer budget.

**Disposition:** the relative-module proposal is a diagnostic/reformulation,
not a replacement consumer. The arbitrary active-word connector claim remains
open; this does not identify Q54 or exclude row 8c/JC2. No graph or queue
state is changed.

## Frozen source bytes

Project base requested for this lane: `1bf19dc05989d338dc28c557f72a7259b8966e86`.
The exact read packet bytes are additionally listed in adjacent `freeze.json`;
the source packets have their own freezes/reviews. In particular, the
projection-lasso review is PASS WITH SCOPE, the connector-frame review is
PASS, the multi-active fixed-core review is PASS in its stated consumer scope,
and the six-sheet correction-word review is PASS-WITH-SCOPE.
