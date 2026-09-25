# Local Gamma expansion at a normalized branch

**Disposition: NARROWED.** The exact local order reduces the sign question to a comparison between the Q-ramification order and the marked P-contact; the comparison is not supplied by the local expansion.

## Frozen scope

Base: `89c38626386f21f571971dd9279c9006487d414e` (`HEAD`). Let `A` be a fixed multiplicity-one affine component in a resolved fibre of an actual Keller source, and let `z` be a point on its normalization. All boundary terms are retained as in the reviewed branchwise adapter.

## Local calculation

Choose a uniformizer `u` at `z`. If `q_A=Q|A` is finite and has ramification index `r`, then

`q_A=q_A(z)+a u^r+O(u^(r+1))`, `a!=0`, so `rho_A(z)=ord_z(dq_A)=r-1`.

If `I=I_z(D0,A)` and `k=k_D0`, the exact residual definition and branchwise identity give

`Gamma_A(z)=r-1-k I`.

At a pole of order `n>=1`, write `q_A=a u^(-n)(1+O(u))`; then `rho_A(z)=-(n+1)` and

`Gamma_A(z)=-(n+1)-k I`.

These are local equalities, not inequalities. At a finite value, nonnegativity would require the extra estimate `r>=kI+1`. The complete local divisor identity supplies no such comparison. At a pole, the signed differential order is negative; this is why pole points must remain in the complete ledger even though they do not enter finite-value RH-p.

## Scope and missing input

The normalized-branch expansion isolates the exact term that would need control. It proves no relation between `r` and `kI` on an actual source, and it cannot discard other horizontal, polar, vertical, or fibre-intersection terms when summing over branches. The independently reviewed rational full-J control has mixed residual signs, but fails polynomial extension and therefore is only a hostile control against aggregate-only inference. A source theorem comparing `Q|A` ramification with `P|D0` contact is still required.

## Provenance

The complete identity, including the `A intersection V` correction, is independently reviewed in `research/coord-20260924/queue/ufc/source-contact-ramification/`. This local expansion is not independently reviewed as a new source-level sign theorem.
