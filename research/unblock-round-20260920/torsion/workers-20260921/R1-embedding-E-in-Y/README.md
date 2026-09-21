# R1-embedding-E-in-Y (lane H_A, one-bad equality sector)

Fable/Claude worker (Opus 5), 21 September 2026, under
`docs/agent/worker-preamble.md`. AUTHOR/EVIDENCE scope. No file outside this
directory was edited. No git commands were run.

## Provenance

- LIVE SHA at start: `e01a523571fefeb1acf1472e1abd0c607eb3ab60` (main, dirty
  worktree with unrelated untracked files, none touched).
- Dependency blobs: `deps_blobs.txt` (source-equality proof.md `a8558e4c`,
  review-source-index `72afc79a`, review-global-line `9137717c`,
  retained-cover.md `9da557ca`, boundary-reduction.md `e2da81d2`,
  peripheral-index proof.md `1ae7d568`, R1-no-fixed-sheet/02-result.md
  `ac1f4a9a`, C/immersed-source-extension `be44ed7b`, C/201 `6b172e8f`,
  C/202 `e6c76373`, C/291 `6d8ba2eb`, C/126 `ee7313cd`, RED-cycle-linking
  `c4576e15`; BGV PDF untracked, read pp. 5--10, 51--55 through helpy_pdf).
- Coordinator addenda (BGV dossier `research/literature/bgv-2026-
  endomorphisms-dossier.md`, q=1 torsor thread) were received mid-task and
  are answered in `02-result.md` Parts A.6--A.7 and B.

## Files

- `01-target-and-bridge.md`: EXACT TARGET, FIRST UNSUPPORTED BRIDGE,
  falsification phase.
- `02-result.md`: Part A sphere-like normal form `Y(q, q+e, beta)`, chart
  map `Pi` with `Jac = -q u^{e-1}`, resultant identity, q=1 torsor model,
  Keller contraction of `S`; Part B the q=1 intersection system (E1)--(E7)
  with the 2-form recursion and structural consequences; Part C controls;
  SCOPE / CONSUMER / MUTATION CONTROLS / RESIDUAL / NON-CLAIMS.
- `check_normal_form.py`, `check_mu.py`: exact sympy checks (chart identity,
  classical control, non-Keller controls `F_2`, `F_3`, `F_2'`, resultant
  identity and coordinate mutation).
- `torsor_diophantine.py`, `torsor_diophantine2.py`, `torsor_chains.py`:
  bounded searches of (E1)--(E7); all empty at their bounds; not exhaustive.
- `receipt.txt`: commands, environment, outputs, hashes, unrun checks.

## Handoff

    LIVE SHA: e01a523571fefeb1acf1472e1abd0c607eb3ab60
    TARGET: equality-sector embedding exclusion (one A_{2h} point, N>=1 nodes,
      mu=2e, one residue-one missing prime M=A^1 of index e, E ~ -eM):
      prove no (Y, M, E, pi) exists.
    STATUS: NOT proved; not refuted. Bridge isolated (stopping rule 4).
    NEW RESULT (author level): (A) normal form: a coordinate x with
      M = {x=infinity}_red of multiplicity q, chart y = u^{q+e}(c - beta(1/u))
      (n = q+e forced by Keller + index e), Pi = F o theta polynomial with
      Jac Pi = -q u^{e-1}, lc_x Res_y(P-U,Q-V) = const c^q; q=1: Y = F_m \ S,
      S^2 = e+1, e = 2k-m-1, S contracted by the Keller leading forms.
      (B) exact q=1 system (E1)-(E7) with rho-recursion; all base points on
      the transform of S are contracted; leaves are horizontal; t >= e+2;
      bounded searches (exhaustive t<=4; satellite-free chains n0<=10) empty.
    FIRST OPEN IMPLICATION: infeasibility of (E1)-(E7)+PROX over ALL
      base-point trees (satellites included) for q=1, and the q>=2 analogue;
      equivalently no polynomial Pi with Jac = -q u^{e-1} satisfying (A.4.1).
    DOWNSTREAM CONSUMER: reviewed one-bad reduction + PLAN H_A; the
      CA_TWO_TRACE_ENDPOINT (Tr(x) regular along C automatically when q<e,
      local computation only); QS2 templates (n_z=1 case).
    EXACT CONTROLS: (x, xy^2-y) fits with (q,e)=(1,1); F_e=(g1^2+y, g1^{2e-1}),
      g1=x^{e+1}y+x: index e, residue 1, cusp (2,2e-1), mu=9 (e=2), 20 (e=3),
      nonconstant Jacobian; F_2' adds a node with F^{-1}(node) nonempty.
    RESIDUAL CLASS: (q>=1, e>=3, beta) with n=q+e, gcd(q,{k-n})=1, nontrivial
      torsor, polynomial Pi with monomial Jacobian, F = Pi o theta^{-1}
      polynomial, deg F = 2e; for q=1 a base-point tree solving (E1)-(E7)
      with t >= e+2.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/
      R1-embedding-E-in-Y/{01-target-and-bridge.md, 02-result.md,
      check_normal_form.py, check_mu.py, torsor_diophantine.py,
      torsor_diophantine2.py, torsor_chains.py, receipt.txt, deps_blobs.txt,
      README.md}
    COMMITS: none (handed to coordinator).
    REVIEW REQUEST: fresh Luna on A.1-A.4 (BGV import scope, chart
      normal form, n=q+e, polynomiality of Pi), A.7 and (E2)/(E5)/(E6)
      derivations; then a satellite-inclusive solver or an analytic proof
      of infeasibility of (E1)-(E7); the controls need no review.
