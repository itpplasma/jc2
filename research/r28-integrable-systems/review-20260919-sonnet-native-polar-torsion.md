# Cross-model independent review — R28_COMPLETE_NATIVE_POLAR_TORSION

19 September 2026. Model: **Claude Sonnet 5**. Cross-model independent review
by Claude Sonnet; the Luna Max review is recorded separately in the node's
`review:` field. Repository policy (2026-09-19): reviews target the live
dependency set; this is a working review, not the final publication-gate
review. Does not touch `status`.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: check the extension of `R19_FIBRE_TORSION`'s first
torsion layer to the full `C[P]`-torsion module of `M_P`, and the exact
polynomial-time/annihilator criterion (eqs. 5-6).

ESTABLISHED FACTS USED: `R19_FIBRE_TORSION` (reviewed separately, PASS);
the note's own checker replay; a fresh instance outside the checker's grid.

FIRST OPEN STEP (unchanged): no rational time is constructed for a general
RNS survivor; nonzero torsion does not decide whether `[1]` itself is
nonzero for an arbitrary noncoordinate `P`.

FAILURE CRITERION: an exact instance where a supplied rational `R` with
`delta R = G` fails the stated iff-criterion (5), or where the claimed
annihilator (6) is wrong on an instance.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: checker replay plus an independent fresh-instance script.

## Frozen inputs

Base: research worktree commit `487014800e3b27c5afc04bff05a3b4a8efaeba83`.

```text
sha256                                                             file
8bfb66679c6bb296b8e76cae4dfd6bf4048cf5da9755871dd457734be9a740e  research/r28-integrable-systems/02-native-polar-torsion.md
4affc6550820f4f803c53d075991b180cfa34ed54db6574ae28577c3dff9cb9  research/r28-integrable-systems/check_native_polar_torsion.py
```

## 1. Existing-review search

`grep -ril` for `native-polar-torsion` and `fibre-torsion` under `research/`
and `docs/` found only `integrate_checkpoint.py` (a controller log, not a
review) and this task's own new files. No prior review for this node.

## 2. Checker replay

`timeout 300 python3 research/r28-integrable-systems/check_native_polar_
torsion.py` — **exit 0, PASS, 196 assertions** (fixed-source towers to pole
depth 8, 20 `(d,k)` rational-time controls, 9 branch resultants, all exact
SymPy `cancel()`/`simplify()` checks). Replay matches the note's own
reported count.

## 3. Independent derivation

The checker's 20 `(d,k)` rational-time controls (section 5 of the note)
only cover `d in 1..5`, `k in 1..4`. I picked a **fresh pair outside that
grid**, `(d,k)=(6,5)`, and directly recomputed `J(P,R)=1` for

```text
h=x^k*y,  P=x*(1+h^d),  I(h)=sum_j binom(k-1,j) h^(dj+1)/(dj+1),  R=I(h)/P^k
```

Script: `review_20260919_sonnet_native_polar_torsion.py` (same folder). It
independently re-verifies `delta(I') = (1+h^d)^(k-1)` and `J(P,R)-1=0` by
direct Jacobian differentiation (own `jac()` implementation, not calling
the checker's code), and confirms the polar coefficient
`C(6,5) = 31104/43225 != 0`, consistent with formula (10)'s general
non-vanishing claim (`C_{d,k} = d^{k-1}(k-1)! / prod_j(dj+1) != 0`, manifestly
nonzero as a ratio of nonzero integers for any `d,k >= 1`). Run: exit 0.

This confirms the note's family-wide claim (11), `Ann([1])=(P^k)`, is not
an artifact of the specific small `(d,k)` values checked in-repo.

I also independently re-derived the module-theoretic core (section 2 of
the note) via the SAME method as `R19_FIBRE_TORSION`'s snake-lemma
re-derivation extended to a filtered/graded version: the principal-part
map of section 2.2 is exactly the associated-graded description of the
snake-lemma connecting map applied iteratively to `f^m = (P-c)^m` for
increasing `m`, which is the standard way an `f`-adic filtration's
associated graded module identifies with a direct limit of `f^m`-torsion —
consistent with (1)-(2) and not a new independent proof technique beyond
what `R19_FIBRE_TORSION` already supplies as its base case.

## 4. Hunt for gaps

- **Quantifiers**: section 1 states the hypothesis `ker(delta on B)=C[P]`
  explicitly as inherited from `R19_FIBRE_TORSION`'s source packet "rather
  than by assuming all fibres irreducible" — correctly flagged, not smuggled
  in as a free assumption.
- **Illegal divisions**: the CRT construction (section 2.3, eq. 4) requires
  the fibre components to be pairwise comaximal, which the note derives
  from smoothness (distinct components of a smooth fibre do not meet in the
  affine plane) rather than assuming it.
- **Omitted strata**: the boundary explicitly retains disconnected fibres
  (no Kaliman/RNS all-irreducible normalization is silently inserted); this
  matches the node's `boundary:` field.
- **Scope vs. R19**: the extension from first layer (`m=1`) to `m>=1` (eq. 2,
  `dim M_P[(P-c)^m] = m(n_c-1)`) is a genuine strengthening, correctly
  attributed as new content rather than restated from R19.

No omitted stratum, illegal division, or quantifier drift found.

## Verdict: PASS

The module isomorphism (1), the annihilator criterion (5)-(6), and the
explicit unbounded-torsion example (section 4) hold as stated and are
correctly scoped as conditional on `ker(delta)=C[P]`. No Lean module
formalizes this node directly (the formal repository's Newton-edge
arithmetic descends from `R28_GENERIC_TIME_DICHOTOMY`/`R28_RNS_FACE_TIME_
RESIDUE_SILENT`, reviewed separately, not from this node).

## Exact scope

PASS is for: the direct-sum decomposition (1) and annihilator formula (6)
conditional on `P` nonsingular, `ker(delta)=C[P]`, and the stated fibre
smoothness/comaximality. Not covered: existence of a rational time for a
general RNS `P`, or non-vanishing of `[1]` for a general noncoordinate `P`
(explicitly left open by the node's own `boundary:`).
