# Independent review: target-infinity norm ledger

Disposition: **PASS WITH SCOPE**.

I audited the frozen packet at base `833717f0135066a6b0e11a473b77b2f3be62327a`. The result, candidate patch, and freeze SHA256 values match the requested digests. All 19 input hashes recorded in `freeze.json` match blobs at that exact base (details in `provenance.md`). The checkout contains unrelated uncommitted work; it was left untouched.

## Reconstructed ledger

For the retained zero prime, (f_Hv_H(x)=1). The three missing-prime norm contributions are (-q_if_i=(-2,-2,-4)), with (M_1) over (Gamma_0) and (M_2,M_3) over (Gamma_1). Aggregating the coincidence gives

\[
\operatorname{div}N(x)=(1-2)[\Gamma_0]+(-2-4)[\Gamma_1]
=-[\Gamma_0]-6[\Gamma_1].
\]

The discriminant contributions are (f_i(e_i-1)=(2,0,3)); hence
\[
\Delta_\pi=2[\Gamma_0]+3[\Gamma_1].
\]
The unramified (M_2) contributes zero to the discriminant but remains in the norm divisor. Subtraction gives
\[
\operatorname{div}(\delta_\pi/N(x))=3[\Gamma_0]+9[\Gamma_1].
\]
The different/volume orders (e_i-1=(2,0,3)) agree with these entries.

The fiber rank sums are (1+3+1+1=6) over (Gamma_0) (the retained (H), (M_1), and (C_1,C_2)) and (2+4=6) over (Gamma_1) ((M_2,M_3)). The latter fiber needs no extra retained prime. Other fibers are stipulated as six retained degree-one unramified primes. These are internally consistent rank-bookkeeping constraints; they do not establish existence of a finite morphism with these fibers.

The source divisor relation has class zero by construction: setting ([H]=2m_1+m_2+4m_3) makes ([H]-2[M_1]-[M_2]-4[M_3]=0). In the stipulated free group, every nonzero effective boundary combination and (2m_1+3m_3) are nonzero, so the stated nonprincipality condition is respected. This is an abstract compatibility check, not a realization of the class group of an actual normalizer.

## Infinity check and scope

For the model lines (P=0), (P-1=0), the displayed functions have orders at (L_\infty) respectively (+7,-5,-12): their affine degrees are (-7,+5,+12), with the infinity order the negative of each. The quotient order also balances affine degree (3+9=12). In general the quotient affine divisor has degree (sum_i f_i(q_i+e_i-1)d_i-d_0), so its forced infinity coefficient is (d_0-\sum_i f_i(q_i+e_i-1)d_i), including coincident images by addition. No finite-over-infinity or degree bound is among the stated inputs.

The conclusion is correctly limited to what the norm/discriminant divisor identities and stated nonprincipality data alone imply. The packet expressly says its fibers and divisor/class ledger are formal and do not realize (R\subset A\subset S) or a Keller source. I found no contradiction or unstated actual-map claim within that scope.
