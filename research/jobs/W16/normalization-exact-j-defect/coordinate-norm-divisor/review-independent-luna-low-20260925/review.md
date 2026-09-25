# Independent Luna review

Disposition: **PASS WITH SCOPE**.

The retained zero curve has residue degree `f_0=1`: its normalization is
`A^1`, and the induced finite map to the normalized target image is
everywhere unramified, hence finite étale of degree one.

The full divisor and signs are correct:
\[
\operatorname{div}_Y(x)=[H]-\sum_i q_i[M_i],\qquad
\operatorname{div}_R\operatorname{Norm}(x)
=[\Gamma_0]-\sum_i q_i f_i[\Gamma_i],
\]
and
\[
\Delta_\pi=\sum_i f_i(e_i-1)[\Gamma_i].
\]
Thus
\[
\operatorname{div}\!\left(\delta_\pi/\operatorname{Norm}(x)\right)
=\sum_i f_i(q_i+e_i-1)[\Gamma_i]-[\Gamma_0].
\]
Residue degrees, including unramified missing primes, are handled correctly;
coincident target images aggregate as stated.

The no-contradiction boundary is sound: `R` is factorial, so principality of
this signed divisor supplies no restriction. The calculation gives no bound
at target infinity or further same-source relation among the image curves and
their invariants.

The frozen base exists, all 19 input hashes and the recorded result, patch,
and reproduction-output hashes match. The reproduction agrees with its
arithmetic ledger. The checkout contains unrelated uncommitted work, which I
left untouched. No graph, queue, or promotion changes were made.
