# Task 3 (nonzero constant E_{s-1}), task 4 (composite implies reducible
fibres), and the overall R20 verdict

## Task 3: can E_{s-1} be a nonzero constant?

Status: **OPEN**. First unsupported step named below.

A constant `E_{s-1}=beta_1` trivially satisfies `J(D,E_{s-1})=0` (Jacobian
against any constant vanishes identically), so the *exact* centralizer
condition of `01-classification.md` gives it zero information either way —
and, per `00-top-equation.md`, the exact condition is not even what is
established; the real condition, `deg_y(J(D,E_{s-1}))<v`, is satisfied
trivially by any constant too (`J(D,beta_1)=0` has `deg_y=-infinity<v`). So
neither derived equation constrains a constant `E_{s-1}` at all — a genuinely
different, further argument is needed to decide the question, exactly as
`research/literature/04-top-dadic-coefficient.md` already flagged before
retraction ("One further equation must then kill that constant... Not yet
proved").

**Candidate argument (Tschirnhausen shift), pushed as far as it goes.**
Consider the one-parameter family `D_t := D+t` for a scalar `t`. Expand
`D^j=(D_t-t)^j` and re-collect `R=sum A_j D^j` and `Q=sum E_i D^i + beta D^s`
in powers of `D_t`. To first order in `t`:

    A_{r-1}(t) := [top digit of R in base D_t] = -r*t + O(t^2)
    E_{s-1}(t) := [D_t^(s-1) coefficient of Q in base D_t] = E_{s-1} - s*beta*t + O(t^2)

(checked symbolically to first order in the checker, `check_tschirnhausen_
linearization`, by literal binomial expansion of `(D_t-t)^r` and
`(D_t-t)^{s}` and comparison against direct re-substitution). At `t=0`
(the actual `D`), `A_{r-1}(0)=0` **by definition** of `D` as *the* r-th
approximate root (AM73-APPROXROOT-DEF gives existence and **uniqueness**, so
no other constant shift of `D` can also satisfy the defining degree bound).
If one could show `A_{r-1}(t)` is *exactly* `-r*t` (linear, no higher-order
terms) and that its unique root is `t=0`, one could choose
`t^* = E_{s-1}/(s*beta)` to make `E_{s-1}(t^*)=0` to first order — suggesting
a normalization that "uses up" the constant. **This is not a proof**: it only
establishes the *first-order* sensitivity; the full functional form of
`A_{r-1}(t)` for finite `t` (needed to argue `t=0` is really forced, rather
than merely being *a* solution among several) has not been derived, and
`AM73-GADIC`'s own caveat in `docs/literature-statements.yaml` — "the exact
edge convention of the digit range is the most OCR-damaged part of the scan
and should be re-read if a boundary case becomes load-bearing" — is exactly
the kind of primary-source detail this step would need.

**First gap:** the exact (all-order, not first-order) dependence of `R`'s top
digit on a constant Tschirnhausen shift of `D` has not been computed, so
uniqueness of `D` has not been shown to force `E_{s-1}=0`. No attempt was
made to construct an explicit genuine Keller-pair counterexample with
`r,s>1` and nonzero constant `E_{s-1}`, since that is at least as hard as
finding an actual JC2 counterexample structure; per the discipline rule, a
missing counterexample is not evidence either way. **Status: OPEN, not
REFUTED, not AUTHOR-PROOF.**

## Task 4: composite implies reducible fibres of D

Status: **AUTHOR-PROOF** (self-contained algebraic fact about `D` alone, not
about `P`).

**Claim.** If `D=Phi(h)` with `h` nonconstant and `deg(Phi)=m>=2`, then
`D-c` is reducible in `C[x,y]` for every `c in C`.

**Proof.** `C` is algebraically closed, so `Phi(T)-c` factors completely:
`Phi(T)-c = a * prod_{l=1}^{k} (T-a_l)^{e_l}` with `a_1,...,a_l` the
*distinct* roots, `k>=1`, `e_l>=1`, `sum e_l = m`. Substituting `T=h`:

    D - c = a * prod_{l=1}^{k} (h-a_l)^{e_l},   sum e_l = m >= 2.

Each `h-a_l` is nonconstant (`h` is nonconstant). Two cases, both giving a
nontrivial factorization of `D-c` into two non-unit factors of `C[x,y]`:

- **`k>=2` (at least two distinct roots).** `D-c = a*(h-a_1)^{e_1} *
  [(h-a_2)^{e_2}*cdots]`; both bracketed factors are nonconstant (each
  built from at least one `h-a_l`), so `D-c` is a nontrivial product.
- **`k=1` (a single root of multiplicity `e_1=m>=2`, the "repeated root"
  case flagged in the task).** `D-c = a*(h-a_1)^m = a*(h-a_1) * (h-a_1)^{m-1}`.
  Since `m>=2`, `(h-a_1)^{m-1}` is itself nonconstant. So `D-c` is again a
  nontrivial product of two non-unit factors (a proper repeated factor, but
  reducibility only requires a nontrivial factorization — it does not
  require the factors to be pairwise non-associate).

Either way `D-c` is reducible. `m=1` is excluded by hypothesis (that would
make `Phi` affine, i.e. `h` and `D` interchangeable up to affine change —
not a genuine decomposition). **QED.**

**Contrapositive**, as requested: if `D-c` is irreducible for even one `c`
(a fortiori for all `c`), then `D` admits no decomposition `D=Phi(h)` with
`deg(Phi)>=2`, i.e. `D` is primitive (up to the trivial affine
reparametrization of its own generator).

Checked on both worked examples of `01-classification.md`: `D=(xy+1)^2+
3(xy+1)`, `Phi(T)=T^2+3T`, tested at a generic `c` (distinct roots) and at
the discriminant-zero point `c=-9/4` (repeated root: `Phi(T)+9/4 =
(T+3/2)^2`, so `D+9/4=(xy+5/2)^2`, a perfect square — reducible by the
`k=1` branch above) — both factor nontrivially via `sympy.factor_list`. A
second, structurally different example (`Phi(T)=T^3-2T`, `h=x+y^2`) is also
checked, including its own repeated-root locus (discriminant zero), for
robustness beyond one family. `D=y^2+x` is checked irreducible at several
`c` (linear-in-`x` polynomials are always irreducible: `C[x,y]/(x-g(y)) iso
C[y]`, a domain), confirming it is primitive, matching
`01-classification.md`'s primitive worked example.

### The transfer is refuted, not just untried

The coordinator's falsifier is reproduced and verified independently:
`P = x + (y^2+y)^2`, `Q=y`. `J(P,Q) = P_x*Q_y - P_y*Q_x = 1*1 - (...)* 0 = 1`
(an actual polynomial automorphism). Every fibre `P-c = x + (y^2+y)^2 - c`
is linear in `x` (irreducible, same argument as `D=y^2+x` above) — so
Kaliman's free hypothesis (every fibre of `P` may be assumed prime) holds
here in the strongest possible sense. Yet `delta_2(P) = y^2+y = Phi(y)`,
`Phi(T)=T^2+T`, is genuinely composite (`h=y`, `deg_y h=1 < 2 = deg_y D`,
checked: `deg_y(P-D^2)=deg_y(x)=0<2`, matching AM73-APPROXROOT-DEF's defining
property exactly). **So "every fibre of `P` is irreducible" does NOT imply
"`delta_r(P)` is primitive."** No mechanism in this session, or in the
retired claim, supports that transfer, and this example kills it outright.

Per the standing discipline control, this witness has `deg Q = 1`, i.e.
`s=1` in the ambient `(r,s)` bookkeeping — exactly the classically reducible
case the task's mandatory control forbids relying on, and which `r,s>1`
excludes from the RNS setup by hypothesis. So the counterexample does not
contradict task 4's *proved* lemma (about `D` alone); it only kills the
*separate, further* claim (transfer from `P` to `D`) that this session was
never asked to prove and does not claim. It is recorded here as a verified
control, per the coordinator's explicit instruction.

## Overall R20 verdict

| Task | Result | Status |
|---|---|---|
| 1 (top equation) | `deg_y(J(D,E_{s-1}))<v` at channel `r+s-1`, uncontaminated for `r=2` or `v<=3`; general `r>=3,v>=4` open | AUTHOR-PROOF (restricted) / OPEN (general) |
| 2 (classification) | `J(D,E)=0`, `deg_y E<deg_y D` `<=>` `E in C[h]`, degree `<m` in `h`; primitive `D` forces `E` constant | AUTHOR-PROOF (kernel fact imported, not reproved) |
| 3 (nonzero constant) | Tschirnhausen heuristic suggestive, not conclusive; premise itself (exact vanishing) not established by task 1 | OPEN |
| 4 (composite implies reducible fibres) | Proved for `D` directly, repeated-root case included; transfer from `P`'s fibres to `D`'s fibres refuted by explicit example | AUTHOR-PROOF (core lemma) / REFUTED (transfer) |

**The crux finding of this session is the correction to task 1**: the top
D-adic channel is not where the retracted note (and the original task
framing) placed it, and the condition that survives careful carry-tracking
(`deg_y(J(D,E_{s-1}))<v`) is weaker than exact vanishing. Tasks 2 and 4 are
delivered as correct, self-contained classical/algebraic facts because they
were asked for directly and are true, but **their load-bearing role in the
R20 programme is now open**, not established: nothing here shows the
degree-bound condition of task 1 reduces to the centralizer condition that
tasks 2-4 classify. The transfer needed for the fibre-irreducibility route
(Kaliman's hypothesis on `P` to a compositeness statement about `delta_r(P)`)
is dead, per the verified counterexample. The next step for this programme,
not attempted here, is either (a) closing the `r>=3,v>=4` gap in task 1's
carry analysis, or (b) finding whether the weaker degree-bound condition has
its own useful classification, independent of the (now unsupported) exact
centralizer route.
