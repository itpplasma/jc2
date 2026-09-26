# Independent audit: quintic-root delta-one survivor

**VERDICT: PASS WITH SCOPE.**

**Reviewed scope:** Internal consistency of the same-pair finite power and Jacobian arrays, the displayed `R1`, `R2`, `E2`, complete literal membership formulation, lowest-`t` rows, and first-row compatibility for the selected carrier and the source-filtered quintic branch with even `d>=6` and coprime `h,k>=2`. The imported ODE/root-order conclusion is accepted only in the already reviewed scope recorded by the candidate. No full-system closure is inferred.

**Frozen provenance:** Base `bb3bd1a3ab9a2deb78917c37715110999ae7828f`; candidate patch SHA-256 `f6012881080a210795299458cd7db4b8fdf4c294c5c81a712ceb0b074ebdb56f`. See `freeze-provenance.json`.

## Audit findings

- The power identity `B^h-lambda*A^k=z^D G` is coefficientwise consistent with `D=p+q-2` and total degree `dhk`; zero padding as stated retains the top and bottom coefficients. Since `D=d(h+k)-2>=28`, `R1` and `R2` are indeed zero-shift rows.
- The displayed `R1` solves to `B1=(k*beta/(h*alpha))*x^(5d(k-h)/2)A1`; if `k<h`, its meaning is exactly polynomial divisibility for `B1`. It does not select a degree range or license treating the first coefficients independently.
- The `E_m` formula follows by expanding `A_zG_s-A_sG_z` after factoring `t`-powers; the coefficient on the right is `h*kappa[z^(m-1)]B^(h-1)`. `E2` has the stated three convolution terms and right side. The last potentially nonzero row is at `m=p+w-1=q(h-1)+1`; at `m=p+w` all left factors vanish, as claimed.
- Membership rows are the carrier's exact triangular coefficient conditions in the unchanged chart coordinate `s`, and they act on the same `A,B` arrays. Closure of `I` makes membership of `W` follow. The lowest power row is `G_w=B_q^h-lambda*A_p^k`. In the last Jacobian row only `(i,j)=(p,w-1)` and `(p-1,w)` survive, yielding the stated equation and index identity `p+w-2=q(h-1)`.
- The first-row compatibility is correctly reduced to `s^2 A_0G_0 Z`. With `A_0G_0=alpha*c0*x^(5(p+w)/2)`, the RHS is `-(alpha*c0*eta/(3*sigma))*s^2*x^(5(p+w)/2-4)`. The exponent equals `(5*d*h*k-5*d*k+2)/2`; it is an integer for even `d`, and is nonnegative for the retained `d>=6,h,k>=2` (indeed `h*k-k=k(h-1)>=2`). Thus the pole at `x=0` is canceled in this compatibility equation. This only defeats that immediate divisibility test; it proves no solution to the degree-bounded polynomial equation and no compatibility with the remaining `Q` rows.

**First invalid bridge:** None within the stated formulation and scope.

**Surviving conditional conclusion:** The candidate records genuine additional same-pair constraints and correctly notes that the ODE pole alone yields no divisibility contradiction in the displayed first-row compatibility. `R2`, `E2`, the remaining coefficient equations and membership rows, including their lower-`t` boundary, are not solved or eliminated.

**Non-claims:** No existence or nonexistence of a full polynomial pair, all-degree nonzero-J contradiction, chart admission, other-chart transfer, literal target integrality, or JC2 conclusion follows.
