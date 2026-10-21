Read base: 3d36234b3e951ed398cc4c7fac2bf6577b51497f
Verdict: NEW RESTRICTION, author-VERIFIED; independent review/promotion pending.

VERIFIED: PR #38 alone gives whole-curve singularity, which can be nodal.
The support cone extends to formal selected-branch equations: that branch
is singular at gamma(0). At its actual normalizer point, b>=1 and
ell>=e*k+1>e. The sharp chart identifies the actual germ as zs=t^d,
an A_(d-1) singularity, by regular membership and finite Zariski main.

VERIFIED BEFORE/AFTER: relative to PR #38 and the inspected adapters,
a smooth selected branch at a singular marked point was permitted;
it is now excluded. Example removed: (M,a,e)=(2,6,5), a marked node,
k=1,ell=5,b=0. Numerical (M,a,e) profiles remain unchanged.

VERIFIED archive comparison: live graph and c63b7036 graph searched;
exact adapter proofs/reviews read. For C=(a-M)/d=1, the stronger
Puiseux pair (r,dr-1), k=1,ell=dr,b=d(r-1)-1 is already archived as
R30_Y2_MAXIMAL_CYCLIC_INDEX_BOUND. It is credited, not claimed new.
Archived CYCLIC_CHART_LOCAL_SURPLUS uses a DIFFERENT b convention.

VERIFIED: 82 exact checks pass, including literal non-Keller polynomial
hosts, positive-correction cusps with k=1 and k=2, an independent
Groebner fibre length, original-source differentiation, nodal and
finite-double-cover negative controls, automorphisms, and mutations.
Local exact-J cusp germs permit arbitrary r>=2 at fixed d and e;
neither r<=d nor r>=d follows from these local hypotheses.

HYPOTHESIS / first gap: exact SAME global polynomial J=kappa forces
an obstruction to the remaining singular-branch, positive-correction
hosts. No such global obstruction is proved here; JC2 remains open.

Files / SHA-256 (all relative to this owned directory):
- result.md: 5506e1ad4a98fd1937de0fd55c7966db993c682bf5c1409cfcdd92c7367d9fae
- check.py: dc3386973a83687b08c54e496d9ad8c4d051797710da8e61c2673deb57d95ff1
- checks.json: f4bdf25dac3f0cbf0c558ec55b46d6652ed0a82659f9f6f6efd59d147da8d231
- sources.json: dcfb7883309314ec4cc126aa763232b0eb3f0c1d9ce2c794635e6c149bc88960
- freeze.json: dafc62cfbd002fe4f9ff3132beee05cd05c05da38ecb15f5c1c1176fad2b6864

Re-run from /Users/ert/proj/jc2:
/Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/marked-singularity-fibre-length-20261021/check.py

Recommended next step: independently reconstruct result.md Sections 2
and 4.1, then bank only this marked restriction. Further work needs a
global Keller premise that the explicit cusp hosts fail.
No agents/models, cluster jobs, Git mutations, or outside writes used.
