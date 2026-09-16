# R10-10 predictions: selected-factor discriminant norm

Status: frozen before symbolic/resultant experiments.
Decision: FOLLOW THROUGH from notes 07 and 09.

On the selected factor `H`, note 07 gives

    Delta(P) = 4*xi^4*C^2 * J                 mod H,

where

    J = S0^2 + (12/xi)*z*C*R',
    S0=6z^3+6u z^2-5z+3u,
    R'=H'K                                  mod H.

The complete differential row says `Delta=L^2+6yD'` is a square modulo
`A`; via `S[z]/(H) ~= S[y]/(A/lambda)`, `J` is therefore a square in
`S[z]/(H)` because `2*xi^2*C` is a unit there.

## Predictions to test

1. `J` should admit an intrinsic expression in terms of the multiplier of
   the rational fixed-point map `phi`; in particular the `H'K` term should
   be exactly the selected fixed-point derivative contribution, with no
   discarded discriminant stratum.

2. The norm

       N_H(J)=Res_z(H,J)

   should factor into explicit source units times a parity-sensitive power
   of one or more of `Disc(H)`, `Res(H,K)`, or a low-degree source
   polynomial.  If a discriminant/resultant occurs to odd valuation on a
   retained stratum while `J` must be a square, that stratum is impossible.

3. If Prediction 2 is false, record the failure: local squareness in the
   finite algebra may allow the norm to be a square with no universal
   discriminant factor.  In that event pivot to the selected fixed-index
   sum or to the exact q-root differential factor instead of assuming a
   norm obstruction.

4. Repeated roots are not inverted.  Any experiment using generic roots is
   only reconnaissance; a theorem must be rewritten polynomially with
   resultants/subresultants before use.

5. Both paired source roots remain symbolic through `xi` and `u=m/xi`.
   No reality or sign of roots is used.
