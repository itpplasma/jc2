# R14-X2 status

Terminal objective: OPEN. No native polynomial plane Keller counterexample.
External worker: R14-X2 / GPT-6 Astra Pro; only the assigned branch is written.
All new unbounded arguments are AUTHOR-PROOF, independent review pending.

Current claims:
- Checked 3D seed; affine-section exclusion is explicitly AS/DC2-FE REPLAY.
- Every fibre of f2+H(f3), for arbitrary polynomial H, fails to be A2.
- A rational degree-three J=2/3 plane model retains three generic QQ collisions.
  Its explicit polynomialisation has nonconstant Jacobian.
- The translated-monomial source/monomial target class is excluded exactly.
- A separated primitive with two distinct critical points cannot have a
  polynomial Jacobian mate, even after arbitrary rational source changes.
- Changing to a single-critical-point power cover defeats the last premise and
  changes the exceptional residue to a constant: cancellation really occurs.
- This produces native polynomials phi_n=(q,w,r), not an A2 identification,
  mapping to the smooth surface q^n r=w(w-1) with degree n and explicit volume.

First gap / active calculation: find F,G in B_4=C[q,w,r]/(q^4 r-w(w-1))
with {F,G}=1. This is a SUFFICIENT constructive family, not universal coverage.
For any such pair, P=F(phi_4)/4,Q=G(phi_4) have J=1 and preserve the exact
collision (1,0)!=(-1,-2). No polynomial parametrization of the intermediate
surface is required or claimed. Section 04 gives all native coefficient equations.

Falsifier: a valid constant-bracket pair would immediately supply the terminal
counterexample; a finite support failure does not exclude unbounded F,G.
Changed downstream implication: a concrete non-corner producer system is now
available for X1. The unit being a SUM of two brackets is checked, but is NOT
asserted to be a SINGLE bracket. No H9/H10 assumption is imported.

Focused evidence: 31 seed + 28 construction + 65 obstruction/family checks,
plus four candidate classifications, all commands exit 0 (SymPy 1.14.0).
Pushed checkpoints: 24b28cbd85589cc7ae31f0901f1b82f6fe9f10fe,
35614391eb25ca670c3308a57d694bee7d5b3ba5.
Initial main: 4e547206fa4cb54efb3dbe521851959da1bd8575. At checkpoint 3,
main advanced to 88df95a7f703675c31be71a02058e1f9b0e0a06b, changing only the
HC1 status in PLAN.md. Its exact PLAN blob is retained through a non-destructive
merge parent, without editing that dashboard. R13 remains pinned at
a6cede08440a6866ac2bd4dc5ed11027ed151336.
Connector-only retrieval/push after git DNS error 128. The local packet is not
a full checkout/worktree. Repository gate and Lean build have NOT run; no
promotion or main/max/sibling ref changes. No authored changes to the global
PLAN or proof graph; the upstream PLAN status change is merged verbatim.
