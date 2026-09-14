# Signed-strip mixed-residue obstruction after the scalar residue silence

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This sharpens the `lambda=0` limit of the signed-strip post-scalar hostile
family. Keep coprime `2<=alpha<beta`, `Delta=beta-alpha>=3`, and put

    T=X^alpha(Y^beta+Y^(beta-2))+Y^Delta,
    P=T^p+uX,
    Q=T^q+vY.                                          (1)

For the descending Laurent residue `Res=[X^(-1)Y^(-1)]`, every scalar moment
below the first coupled index is silent:

    Res(Q^k P^(s/p))=0       for every s>=1, 0<=k<beta-1. (2)

At the first coupled index, set `r=alpha-1-1/p`. Exact expansion gives

    Res(Q^(beta-1)P^r)
      =c*u^(alpha-1)v^(beta-1),
    c=binom(alpha-1-1/p, alpha-1) != 0.                    (3)

The unique contributing term has `i=alpha-1`, `h=beta-1`, `R=-1`, and no
lower `T` factors. A general term `X^iY^hT^R` with lower-factor counts
`j,ell` can contribute only when

    j=R+(i+1)/alpha,
    h=i-Delta*R+2*ell.                                    (4)

For `R>=0` it is polynomial; for `R<0`, (4) forces `h>=beta-1`, with equality
only at the displayed term. This proves both the silence and the sharp first
coupling without discarding zero coefficient strata.

The raw scalar diagonal of (1) requires `uv=1`. The full Keller residue
certificate requires the mixed residue (3) to vanish. These two requirements
contradict the exact division-free identity

    1=(u^Delta/c)Res(Q^(beta-1)P^r)
      -(uv-1)sum_(j=0)^(beta-2)(uv)^j.                    (5)

Indeed the right side is identically one after substituting (3), so it becomes
zero under the two required conditions. Thus this family, including its
`u=v=1,lambda=0` member, cannot admit a polynomial Keller mate. It does not
close the general `lambda=0` or opposite-end/later-defect problem: additional
coefficients can alter the mixed residue.

Replay: `check_signed_strip_mixed_residue_obstruction.py`.
