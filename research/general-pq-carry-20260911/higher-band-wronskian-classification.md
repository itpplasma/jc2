# Higher-band Wronskian classification

12 September 2026. PROVED-HERE scoped classification. Original unrestricted
JC2 remains OPEN.

At the `beta=5,s=14` higher-band slice, the corrected `j=2` row is

    E2'=(40/3)(u^3 h2)'+(9/5)h2 L'-(1/5)L h2'.             (1)

Put

    U=u^3,
    A=200U-3L,
    B=200U'+27L'=A'+30L'.                                (2)

Then (1) is exactly

    A h2'+B h2=0.                                        (3)

## Polynomial solvability

If `A!=0`, cancel `D=gcd(A,B)` and write `A0=A/D`, `B0=B/D`. A nonzero
polynomial solution exists exactly when:

1. `A0` is squarefree;
2. `-B0/A0` has no polynomial part;
3. every finite residue `m_xi=-Res_(z=xi)(B/A)` is a nonnegative integer.

In that case the solution is unique up to a scalar:

    h2=C product_(A0(xi)=0)(z-xi)^(m_xi),

and `deg h2=-Res_infinity(B/A)`. This is the exact logarithmic-derivative
criterion; it does not assume a generic root pattern.

Under the beta=5 source character, `zeta^5=1`, source symmetry gives

    A(zeta*z)=zeta^(3alpha) A(z),
    h2(zeta*z)=zeta^(2alpha) h2(z).

Thus `A=z^r a(z^5)` with `r=3alpha mod 5`, and `h2=z^e p(z^5)` with
`e=2alpha mod 5`. Nonzero roots occur in complete fifth-root orbits with equal
residue multiplicities; the root at zero has multiplicity congruent to
`2alpha mod 5`. Any independent degree bound excluding that class removes the
resonance.

## Actual beta5,s14 consequence

For the actual slice `(alpha,beta,d,g,s)=(4,5,4,20,14)`, the source action
places `u` in character `4`, hence `U=u^3` and `L` in character `2`, while
`h2` is in character `3`.

If a fixed coefficient `c_l` is nonzero, let
`r_* = max{l in {5,10,15}: c_l != 0}`. The established higher-band degree
bound gives

    deg_t H_z <= 3s-g-r_* = 22-r_* <= 17.

But a nonconstant `h2` contributes `h2' t^18` to `H_z`. Therefore `h2'=0`,
and its nontrivial character forces `h2=0`. This covers every nonempty fixed
column stratum, including arbitrary combinations of `c5,c10,c15`.

If `c5=c10=c15=0`, then `L=0` and (3) is `(U h2)'=0`. A nonzero leading
coefficient `u` has character `4`, so `U=u^3` is nonconstant. In
characteristic zero, a nonzero polynomial product with nonconstant `U` cannot
have zero derivative. Hence `h2=0` here as well. Thus the degree bound and
source action remove the nonzero Wronskian solutions on this beta5,s14 slice;
they do not close the later rows or the full square/endpoint descent.

If `A=0`, then `L=(200/3)U` and (3) becomes `2000U'h2=0`. A nontrivial source
character therefore leaves the full zero/fixed-column stratum
`u=L=0` with arbitrary `h2` of character `2alpha`.

The `j=3` row is `r0`-free, and the exact combination
`E4-(9/10)h2 E2` eliminates `r0'` without division. These facts expose the
remaining bridge: full square division plus both endpoint/original-plane
constraints must exclude the classified Wronskian solutions while preserving
the zero stratum. No such exclusion is claimed here.

Replay: `check_higher_band_wronskian_classification.py`.
