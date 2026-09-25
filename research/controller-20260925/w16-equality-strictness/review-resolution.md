# W16 all-r equality result: controller disposition

25 September 2026. Candidate SHA-256
`bc684b0404a95068a39320fdd4724ab635b2dbd1173ad7e97c2109c583c54382`.

## Accepted coefficient theorem

For a fixed pair `P,Q in C[s,t]` with `J(P,Q)=kappa != 0`, suppose
`deg_t(P)=d h`, `deg_t(Q)=d k`, with `d>=1`, `h,k>=2`, `gcd(h,k)=1`, and
leading coefficients `[t^(dh)]P=alpha*r^h`, `[t^(dk)]Q=beta*r^k` for
nonzero constants `alpha,beta` and any nonzero `r in C[s]`. With
`lambda=beta^h/alpha^k` and `L=hk-h-k`, the equality
`deg_t(Q^h-lambda*P^k)=dL+1` is impossible.

The fresh review in `independent-proof-2/review.md` independently derives the
Wronskian and differential identities and checks all four special-fibre cases.
It includes the constant common factor `R` (`m=0`) and arbitrary nonzero `r`.
The separate hostile-algebra packet passes its 48 bounded exact checks; that
computation supports the algebra audit but is not the universal proof.

## Review mismatch retained

The first review in `independent-proof/review.md` alleges that the frozen
candidate infers `r(s0)=0` in the both-nonzero fibre case. That assertion is
absent from the frozen candidate. The candidate explicitly permits
`R=c*z^m` for `0<=m<=d`, including `m=0`, and says this case does not assume
`r(s0)=0` (candidate lines 100-110). Its proposed `m=0` repair is already in
the frozen text. The review is preserved as an audit mismatch; it does not
refute the candidate. The second fresh reconstruction is the accepted review.

## Scope and effect

This is a fixed-pair coefficient theorem. Together with the separately
reviewed lower floor, it raises the equality floor to `deg_t(W)>=dL+2` under
these hypotheses. It supplies no actual normalizer-chart admission, no
`q_chart>1` transfer, no literal target-ring integrality, and no JC2 result.
The W16 integrality and source-coverage parents remain open; only the lower
equality branch is discharged at the stated scope.
