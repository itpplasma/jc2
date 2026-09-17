# Verdict: the repeated first-face branch, reduced to one named gap

17 September 2026. Status: OPEN. First unsupported step named in section 3.
Checker: `check_dicritical.py`, 81/81 independent checks PASS
(`verification.json`).

## 1. What is proved here

Take any nonzero root `alpha` of `C(X)=H_E(X,1)` (the shared-face factor of
`research/r17/repeated-face-global-closer/03-signed-face-adapter-and-prior-
art.md`), multiplicity `mu`, giving `k=r*mu` on the first mixed Newton face
`G=C^r`. **If** the branch at `alpha` is totally ramified — one Puiseux
series of index `k`, not several of smaller index (hypothesis (H-gen) of
`00-branch-construction.md`) — **then**:

1. the branch is dicritical for P by direct construction (P=p exactly along
   it) and Q converges to a finite limit `q0(p)` unconditionally
   (`01-degrees-and-comparison.md` section 2, eq. 8: `ord_sigma(dQ/dsigma) =
   k*M0 >= 0` always, for every repeated root, not just a nondegenerate
   subcase);
2. sweeping `p` over C, the resulting component of A_f is the graph
   `{(p,q0(p))}`, properly parameterized `xi->(xi,q0(xi))` with degrees
   `(1, deg q0)`, **independent of k**;
3. CHAU04-T1 forces `(1,deg q0)=(mr,ms)`, i.e. `mr=1`, impossible for `r>=2`
   (or, if `q0` is constant, CHAU07-LINECOMP forbids the resulting affine
   line directly).

So **every totally-ramified repeated-root branch is excluded**, by the same
DERIVED-NOGRAPH mechanism note 12 uses for simple roots — extended here to
cover the entire class the task calls "the open gap," minus the one named
exception below. Since `r>=2` forces `k=r*mu>=r>=2` at EVERY nonzero root
(section 1 of note 00), note 12's own simple-root case is in fact vacuous once
the shared-face theorem is imported; the task's framing ("the open gap is the
repeated face") is now known to be the ONLY case that ever occurs.

## 2. The r|k conjecture: CONFIRMED, but not load-bearing

`k=r*mu` makes `r|k` true for every nonzero root, unconditionally — this
follows immediately from the shared-face theorem alone (no branch
construction needed). The degree comparison that actually excludes the branch
compares `1` (not `k`) against `m*r` (section 1.3 above); `r|k` is true but
plays no role in that exclusion. **The programme's proposed mechanism in
`research/literature/01-nonproper-value-set.md` section 3 — parameterize the
image as `xi -> (xi^k, q(xi))` and compare `(k, deg q)` to `(mr,ms)` — is
CORRECTED, not confirmed as stated**: that ansatz conflates the source
Puiseux ramification `k` with the image curve's own proper-parameterization
degree. The construction actually carried out here parameterizes the image by
the target coordinate `p`, giving degree 1 regardless of `k`, and that is what
does the excluding.

## 3. First unsupported step (repo-wide)

**(H-gen): the branch at a repeated root is totally ramified**, i.e. the
`tau^1`-coefficient of `Phi=tau^{-n}F_p` at `X=alpha` is nonzero for generic
`p`. This is not a consequence of any imported fact (CHAU04-T1, CHAU04-C2,
CHAU07-DICRIT, CHAU07-LINECOMP, JEL93-T15) or of any established repo result;
it is new information about the hypothetical counterexample's coefficients
beyond the first face, and nothing here supplies it.

**It is not vacuous.** `check_dicritical.py` exhibits a fully concrete
counter-instance: `P=x^2y^4-6xy^3+(9+x^3)y^2` (`r=2`, `ru=2`, `d=rv=4`,
face weight `(A,B)=(1,1)`) has first face `G(X)=(X-3)^2` (`alpha=3`, `mu=1`,
`k=2`), and the `tau^1` coefficient of `Phi` at `X=3` vanishes IDENTICALLY —
the two-fold cluster splits into two ramification-1 branches
`X=3 +- sqrt(p)*tau + O(tau^2)` instead of one ramification-2 branch. So
splitting genuinely happens, even in small examples.

**What is not decided:** whether the SAME exclusion (P held exactly to `p`,
Q converging to a finite `q0_i(p)`, image a forbidden graph) goes through
separately for each sub-branch when the cluster splits. The mechanism of
section 1 used total ramification only to get a clean closed form for `H`'s
order and hence for `ord_sigma(dQ/dsigma)`; it was not redone for a split
cluster of several smaller-index branches. Plausibly each sub-branch admits
an analogous (smaller-`k`) version of the same computation and the same
DERIVED-NOGRAPH contradiction, since nothing in section 1's argument used
`k>=2` beyond `k>=1` — but this is a genuine gap, not carried out here, and is
the correct next target: redo `00-branch-construction.md` section 2 without
assuming (H-gen), using the actual Newton polygon of the local Weierstrass
polynomial `W(X,tau)` at `(alpha,0)` (whose edges give the true ramification
indices `e_1,...,e_l` with `sum e_i=k`) in place of the single-slope
assumption.

## 4. Controls (all PASS in `check_dicritical.py`)

- Identity map `P=x,Q=y`: `J=1`, `r=s=1` fails the `r,s>1` gate, construction
  vacuously inapplicable, consistent with the known `A_f=empty`.
- `mu=1` (mildest repeated case, `k=r`): the general `H`-order formula
  `k-1` correctly reduces, at the formal boundary `r=1,mu=1` (`k=1`), to
  note 12's own `H(X0)!=0` simple-root conclusion.
- `r=1`: `G=C` can have a genuine simple nonzero root (`mu=1` gives `k=1`);
  the repetition forced in section 1 is specifically an `r>=2` fact and does
  not also hold at `r=1`, as the task requires.

## 5. Terminal verdict

OPEN. Proved: every totally-ramified repeated-root branch is excluded by
DERIVED-NOGRAPH/CHAU07-LINECOMP, with degrees `(1,deg q0)` independent of `k`
(section 1). Confirmed but non-load-bearing: `r|k` (section 2). First named
gap: total ramification (H-gen) is unverified and demonstrably fails on a
concrete toy instance (section 3); the split-cluster case is the precise
remaining target for the next worker.
