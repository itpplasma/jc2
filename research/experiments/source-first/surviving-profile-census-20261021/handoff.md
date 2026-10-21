Read base: 99051f12edcdfd4173782f9a3c349bbb71d68738
Verdict: VERIFIED scoped census; full reviewed class unchanged; mu=51 scalar endpoint contradicted twice.

All files are in research/experiments/source-first/surviving-profile-census-20261021/.
Files / SHA-256:
result.md: a063074209321868a3cbe59d60c686396b86eabf28cc974762870f2b6b1f9e9a
check.py: 7b337c974bfc1b7a03971d64a51430c2205d8bd0a241a8eb2f96cb9bf02966d5
checks.json: 21aaef936fb3efe34a1a57f84846ba6a669314d868c0f8167f095b044f72db60
census.json: 3632b49f4b5323f32ddb34a4d621e24e9bc8b74e002eae1665a46538953b7e10
freeze.json records these hashes, this handoff hash, and all read mathematical input hashes.

VERIFIED results:
- For max(deg P,deg Q)<=124 the recorded literature leaves only (72,108), up to swap.
- Exact scalar projection: 73,780 (mu,r,S,H) tuples, initially 4<=mu<=51.
- Full mixed-top constraints contradict mu=51: one W has e=51,m=105;
  its regular valuation is 1 or 2, hence p=105 and deg h>=106>72.
- Refined necessary envelope: 4<=mu<=50. An exact local row survives at mu=50.
- Minimal infinity row: weights (4,-1), Z=XY^4, h=XY^2(Z-1), D=2,
  T=XY(Z-1)(2Z-1), H_h(T)=h; deg h=8, j=2, e=1.
- Minimal negative resonant row: weights (1,-2), h=X(Z-1), Z=X^2Y,
  T=XY(1-Z/2)/(Z-1); constant leading residue requires affine e>=2.
- Local cutoff M<=12,e<=6,deg h<=12: 96 single-root integer skeletons,
  exactly 54 polynomial row solutions; coefficients checked exactly.
- 101 exact controls PASS, including positive, negative, mutated and automorphism controls.

Re-run from /Users/ert/proj/jc2:
.venv/bin/python research/experiments/source-first/surviving-profile-census-20261021/check.py

Limits: scalar tuples are projections, not full simultaneous Keller profiles.
result.md gives the exact finite refinement schema, one constraint table and frame warnings.
No exhaustive multi-root coefficient solution or full-source realization is claimed.
The census is not a fresh independent review or a proof of JC2.

First unproved implication: couple one surviving local row and every marked boundary
budget to the SAME two global polynomial outputs and constant Jacobian on C[x,y].
Recommended next step: fix one explicit minimal row with its actual-prime adapter;
seek a new restriction on its lower-weight output parts. For negative sum, consume
resonance and e>=2; do not copy the positive-sum pole-removal conclusion.

No delegation, commits, pushes, shared-file edits or cluster work were performed.
