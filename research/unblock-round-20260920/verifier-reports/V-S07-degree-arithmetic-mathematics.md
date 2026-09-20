# V-S07 — adversarial verification of P-S07-degree-arithmetic (mathematical correctness)

Fresh Opus verifier, did not author the packet. 20 September 2026. Target
`P-S07-degree-arithmetic.md` (claimed PARTIAL); repository read-only; scripts
`V-S07-check.py`, `V-S07-check2.py`.

## Verdict: **CONFIRMED-WITH-SCOPE**

- **Lemma 1 core** (`mu <= K r s (K - M')`, `M' <= K-1`,
  `deg S_F = s M' <= deg Q - s`, `mu <= (1-1/K) deg P deg Q <= (15/16) deg P deg Q`):
  **CONFIRMED.** Re-derived from the registry statements of JEL93-T15 and
  CHAU04-T1 without using the packet's prose; no error. Two written steps are
  under-justified but repairable in one line each (section 3).
- **Corollary `M <= K-1`** (Chau's normal-form exponent): **CONFIRMED ONLY UNDER
  `R_0` REDUCED.** Stated in the body of 3.1, dropped in the "What is new" header
  and in section 7 item 1. Without reducedness it reverses to `M >= M'` (4).
- **Proposition 3:** **CONFIRMED as an identity, but a definitional tautology,
  not a theorem**; its consequence ("the triangle is closed and cannot yield a
  contradiction") holds only while `corr` is left unevaluated — precisely what
  `00-framework.md` line 52 declares open, and its content is already in that
  line (5).
- **Lemma 2, Lemma 4, section 4 enumeration:** no error; small attribution
  defects (6). **No counterexample found** (7).

## 1. What I checked independently

Registry statements re-read at source: `docs/literature-statements.yaml:19`
(JEL93-T15), `:38` (CHAU04-T1), `:49` (CHAU04-C1), cross-read against the
primary-text quote of Jelonek Thm 15 in
`research/general-pq-carry-20260911/nonproper-curve-singularities-20260913.md`
lines 18-24. The packet transcribes them faithfully. **Frame check the packet
does not perform:** CHAU04-T1 lives in a frame with `deg = deg_y`, reached by a
generic linear change of the *source*; `deg P`, `deg Q`, `mu`, `A_f`, `deg A_f`
are invariant under it (the registry caveat records `A_f, d, e` invariant under
right automorphisms), so combining CHAU04-T1 with JEL93-T15 in one frame is
legitimate. The packet gets this right without saying why; add one sentence.

## 2. Independent re-derivation of Lemma 1

Let `h` be a component of `S_F`, `phi: A^1 -> h` the Chau parametrization with
`deg phi_1 = mr`, `deg phi_2 = ms`, `m >= 1` (`m = 0` gives a point, excluded:
`S_F` is pure of codimension 1 by JEL93-T15).

1. `phi_2` is non-constant, so `C[xi]` is finite over `phi^*O(h)` and `phi` is
   finite onto its image. `A^1` is normal, so `phi` lifts to `g: A^1 -> h^nu`
   finite of degree `nu >= 1`; the completion of `h^nu` is dominated by `P^1`
   with at most one point at infinity, so `h^nu = A^1`, `g` is a polynomial of
   degree `nu`, and the proper `psi` has `deg psi_i = deg phi_i / nu`.
2. `nu | mr`, `nu | ms`, `gcd(r,s)=1` give `nu | m`, so `m' := m/nu` is a
   positive integer and `deg psi = (m'r, m's)`. **This is the step whose written
   justification is wrong** (3.1). Brute force (`V-S07-check.py` block B,
   `m<=39, r,s<=11, nu<=59`): `B  counterexamples to nu|m : 0`.
3. For a generic line `L`, `Lbar` avoids the points at infinity of `hbar` and the
   finite set `h \ psi(A^1)` and meets `hbar` transversally (Bertini), so
   `deg h = #{xi : alpha psi_1 + beta psi_2 + gamma = 0} = max(m'r,m's) = m's`
   (uses `s > r`, `B != 0`). Cross-check: the `(r,s)`-weighted leading form of
   the defining polynomial is `(A^s u^s - B^r v^r)^{m'}`, total degree `m's`.
4. `deg S_F = sum_i deg h_i = s M'` (`S_F` is a set, hence reduced).
5. JEL93-T15 with `min(deg P, deg Q) = Kr` (uses `r < s`): `KrsM' <= K^2rs - mu`,
   i.e. `mu <= K r s (K - M')`. Symbolic check (`V-S07-check.py` block A):
   `A1 K*r*(JEL - sM') = K**2*r*s - K*Mp*r*s - mu`; `A2 True`;
   `A3 K r s (K-1) == (1-1/K)*degP*degQ : True`; `A4 s*(K-1) == degQ - s : True`;
   `A5 Bezout - Jelonek-max == K r s : True`.
6. `mu >= 1` forces `K-M' >= 1`, so `M' <= K-1`; `M' >= 1` gives `mu <= Krs(K-1)`.

All six steps reproduce the packet's claims. **Lemma 1 core: CONFIRMED.**

**Positive control that Lemma 1 is not vacuous.** At `K = 1` it gives `M' <= 0`
against `M' >= 1`, i.e. it re-proves the classical "`gcd(deg P, deg Q) = 1`
implies the Keller pair is invertible" — a true statement (subsumed by
HEIT90-T223). Lemma 1 passes a true-theorem test, not only an arithmetic one.

## 3. First under-supported step (repairable, not fatal)

**3.1 Integrality of `m'_i = m_i/nu`.** Packet 3.1 writes: "both entries are
integers because `nu` divides the degree of the map onto the image, hence
divides both coordinate degrees". That is circular and, read literally, yields
only `nu | mr` and `nu | ms`, which does **not** give `nu | m`. The correct
reason is `gcd(mr, ms) = m gcd(r,s) = m` — a hypothesis available and never
invoked. **Repair:** "`nu | mr` and `nu | ms`, and `gcd(r,s)=1`, so
`nu | gcd(mr,ms) = m`." Add the line that `h_i^nu = A^1`, assumed silently by
"factor it through the normalization". The step is load-bearing and the trap is
real: `V-S07-check.py` block C implicitizes the non-proper `xi -> (xi^4, xi^6)`
(`m=2, nu=2, (r,s)=(2,3)`) and returns `deg(image,reduced)=3` against
`max(deg p, deg q)=6`. Without the reduction, `deg S_F` is overstated by `nu`,
the Jelonek substitution runs the wrong way, and the conclusion is unsupported.
The packet is right to make the reduction; only its justification is defective.

**3.2 "number of preimages of a generic line".** Asserted flat; it needs
transversality and avoidance of the points at infinity of `hbar` and of
`h \ image(psi)`. Standard Bertini (section 2 step 3), and true. Neither 3.1 nor
3.2 changes a conclusion; there is **no** step in Lemma 1 that I could refute.

## 4. Scope defect: `M <= K - 1` for Chau's exponent

The body states the hypothesis ("`M = M'` when `R_0` is reduced"); the header
bullet and section 7 item 1 drop it. The hypothesis is not cosmetic. From
CHAU04-C1, `deg_u R_0 = s M` exactly (the lower monomials obey `ir + js < Mrs`,
hence `i < Ms`). If `R_0 = C prod_i f_i^{a_i}` with `a_i >= 1`, then
`sM = deg_u R_0 = sum_i a_i deg_u f_i = sum_i a_i m'_i s`, so

    M = sum_i a_i m'_i  >=  M',   equality iff every a_i = 1.

`R_0` is the leading `x`-coefficient of `Res_y(P-u,Q-v)` and nothing in the
registry makes it reduced. **Scope repair:** state "`M <= K-1` provided `R_0` is
reduced; in general `M >= M'` and no upper bound on `M` follows", and carry the
caveat into the header and section 7.

## 5. Proposition 3: correct, tautological, and over-read

`corr` is *defined* as the residual in `lambda_P = sum_i m_i(m'_i r - 1) + corr`,
i.e. `corr := lambda_P - (rW - Sm)`. (ESC)+(SUZ) give `mu - 1 = rW - lambda_P`,
hence `mu - 1 = Sm - corr` (`V-S07-check2.py`: `E2 ... = Sm - corr : True`) and
`Sm <= mu-1 <=> corr <= 0`. **Correct**, but forced by the definition of `corr`;
no geometry enters. Two scope items:

1. **Not new.** `00-framework.md` line 52 already writes "`mu - 1 = sum_i m_i -
   corr`, which must be compared with (E2): `corr = -sum_q epsilon_q <= 0`".
   Proposition 3 is that sentence rearranged, yet is presented as a PROVED-HERE
   structural negative of the packet's own.
2. **"Cannot yield a contradiction" is about the present state of knowledge, not
   a theorem.** It holds exactly while `corr` is an unevaluated free residual.
   (E2) as recorded (`00-framework.md` line 19) is not merely `Sm <= mu-1`; it is
   the identity `mu - 1 = sum_j e_j f_j + sum_q epsilon_q` with *locally defined*
   `epsilon_q >= 0`. If the singular-point corrections are computed independently
   — which line 52 names as "the part to be worked out exactly" — the triangle
   becomes an equation between two independently computed quantities and a
   contradiction is again possible. **Scope repair:** restate as "no contradiction
   can be extracted from the triangle *while `corr` is carried as an unevaluated
   residual*; an independent exact evaluation of the singular-point corrections
   reopens it"; drop "Any genuine contradiction must come from an input *outside*
   the triangle" from 3.3 and the word "retirement" from section 7 item 2.

## 6. Minor defects (no verdict impact)

- `(S9)` attributes `n_P >= 2` to "genus formula + (FRI)"; neither gives it, the
  real input is Abhyankar-Moh-Suzuki; Lemma 4 inherits the uncited hypothesis
  (it is anyway confined to `r = 1`, excluded by `(S0)`).
- Section 3.2's check of (FIB) silently sets `d_C = mu`, so it verifies (FIB)
  only for an *irreducible* generic fibre; the Riemann-Hurwitz bookkeeping
  itself (`E = mu + 2g - 2 + n = mu - chi(C)`) is correct, verified by hand.
- Section 7(b) credits Keller to "(JEL)/(CHAU)"; JEL93-T15 needs only dominance.
  "`binds` is `J` in every row" is arithmetically forced, not evidence:
  `K^2 r s - K r s (K-1) = K r s > 0` always (`V-S07-check.py` A5).

## 7. Counterexample attempts (all failed to refute)

Lemma 1's hypothesis is conjecturally empty, so no direct counterexample can be
built. I attacked the imported inequality on the standing controls instead
(`V-S07-check2.py` block D; `mu = deg_x Res_y(P-u,Q-v)` with `u,v` symbolic, an
oracle independent of the claim):

```
F_m=(x,xy^3+y): mu=3, S_F={u=0}, deg S_F=1, JEL bound=(1*4-3)/1=1   holds, TIGHT
G_N=(xy,y^3):   mu=3, S_F={v=0}, deg S_F=1, JEL bound=(2*3-3)/2=3/2 holds
(x,y^2):        mu=2, S_F empty, JEL bound=0                        holds
(x,y^3+xy):     mu=3, S_F empty, JEL bound=0                        holds
shear (x,y+x^2):mu=1, S_F empty, JEL bound=1                        holds
```

The Kummer rational pair and `P=H^3,Q=H^5` are not polynomial Keller sources;
the Kulikov surface has source `!= A^2`, outside CHAU04-T1. The non-proper
parametrization of block C is the one construction that breaks a *step*, and the
packet already guards against it. No counterexample to Lemma 1 in my reach.

## 8. Replication log

```
python3 -c "import sympy; print(sympy.__version__)"   -> 1.14.0
cd <scratchpad>/unblock && python3 V-S07-check.py     # A symbolic Lemma 1, B nu|m, C implicitization
cd <scratchpad>/unblock && python3 V-S07-check2.py    # D controls, E Proposition 3
```
Outputs quoted in 2, 3, 5, 7. Repo greps: `literature-statements.yaml`,
`route-ledger.md` (no matching retirement), `proof-graph.yaml` blocked_inferences
(nearest `polynomiality_degree_bounds_for_target_eliminant_do` and
`finite_target_limits_source_index_one_chau`; both say degree bounds do *not*
exclude, neither refutes Lemma 1).

## 9. Novelty note

The packet's novelty claim is **too strong as written**. "No repository file
contains the expression `K r s (K - M')`" is literally true, but
`research/r21-reverse-af/01-first-layer.md` lines 23-27 already performs the
identical substitution at `(K,r,s) = (36,2,3)` with Chau's `M = 1`:

> "Jelonek's bound (JEL93-T15) is `deg A_f <= (rs g^2 - mu)/(rg) = (7776-mu)/72`;
> `deg R_0 = 3` needs `mu <= 7560`"

and `7560 = 36*2*3*35 = K r s (K-1)` is exactly the packet's own first table row.
The *mechanism* is therefore already in the repository as a one-shape
plausibility check; the packet's grep list (section 7(d)) missed it. Genuinely
new in the repository: (i) the general `mu <= K r s (K - M')`; (ii) the
corollaries `M' <= K-1` and `deg S_F <= deg Q - s`, which r21 does not state and
which are the only outputs usable by a non-numerical route; (iii) the reduction
of Chau's `m` to the *proper* `m'`, without which `deg S_F = s M'` is false.
Proposition 3 is **not new**: it restates `00-framework.md` line 52. Against the
primary literature novelty remains **unverified**, as the packet says: Jelonek's
later non-properness papers are not in `literature/` and the
substitution is elementary; no priority claim should be made.
