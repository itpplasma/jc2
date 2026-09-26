# Endpoint gcd test on the complete pair

**Disposition: precise block.** The complete exact-J equations turn an endpoint common root into an ordinary affine critical point, but do not decide whether either specialized gcd is nontrivial. The endpoint-supported resultant factors therefore remain undecided on the full same-source system.

Retain the actual finite pair (P,Q\in I=\mathbb C[s,t]\cap\mathbb C[u,c]), (J(P,Q)=\kappa\ne0), every power and Jacobian row, and every literal membership row. Let (H=Q^2-P^3-P\in I), with its forced degree (d+1) and exceptional correction. Its exact differential identity is
\[
 dH=2Q\,dQ-(3P^2+1)\,dP.
\]
Because (dP,dQ) are independent at each affine point, an affine critical point of this unchanged (H) is equivalent to (Q=0, P=r_+\) or (r_-), where (r_\pm^2=-1/3). Thus at (i=0,1), endpoint critical points are decided exactly by the finite univariate tests
\[
 \gcd_{\mathbb C[t]}(Q(i,t),P(i,t)-r_\pm)\ne1.
\]
These are the appropriate tests even though the fixed-degree Sylvester resultant vanishes at the endpoints from degree loss at infinity.

At a hypothetical common root (t_0), the full Jacobian equation specializes to
\[
 P_s(i,t_0)Q_t(i,t_0)-P_t(i,t_0)Q_s(i,t_0)=\kappa.
\]
This imposes transverse intersection and is consistent with an isolated affine common root; no endpoint contradiction follows. The endpoint specializations have degrees at most (3d-1) and (2d-1), but their lower coefficients are not fixed by the forced leading term of (H), the first forced rows, or the exceptional residue equation. Literal membership couples coefficients globally without, in the arguments available here, evaluating either gcd.

For the fixed-degree resultants (D_\pm=\operatorname{Res}_t(Q,P-r_\pm)), exact (J\ne0) gives (D_\pm\not\equiv0); the retained leading coefficients force (s^{2d+2}(s-1)^{2d-2}\mid D_\pm). The all-row bound leaves a residual degree cap but no positive lower bound. Hence it does not exclude a nonzero constant residual or residual roots supported at the endpoints. Such resultant behavior is not itself an exhibited Keller source, and no formal/rational or zero-J control is used as source evidence here.

**Unresolved bridge:** evaluate one of the endpoint gcds from the complete finite arrays, exhibit an affine common root and verify every source row, or derive a new identity from those same complete rows that excludes endpoint-supported residuals. No such evaluation, identity, or actual pair is obtained here. This packet yields no source exclusion, chart transfer, integrality result, W16 conclusion, or JC2 conclusion.
