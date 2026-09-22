# Publication source pin

The first atomic packet is based on main@e2ced7f265e611b8bf5cbb530523ca3d7ff65ada.
Relative to the checkpoint's 4defacbe pin, the only added files are the
SI full-source-extension packet under its existing owner's directory.
None is a dependency of this explicit global-etale control, and all are
preserved. AGENTS.md and the cited Route-A proofs/reviews are unchanged.
research/AGENTS.md was also read at this pin.

The three proof/intake/checkpoint blobs were prepared against the earlier
pin, then grafted onto the new complete main tree without replacing any
existing path. The exact checker blob is
c9dace1ed79704a4d1b0595cd3baf407047ab25d; its SHA-256 and real execution
receipt are recorded alongside it. The net ramification determinant was
also checked exactly: det(dQi/dXj)=-36 R_h.

Publication uses a new commit with the live main parent and a non-forced
refs/heads/main update. It is a GitHub API publication, not a claimed shell
git push, repository-gate execution, Lean run, or independent review.
