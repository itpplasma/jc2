# Signed-strip post-scalar residue obstruction

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This is a hostile control for the remaining post-scalar compatibility step.
Take coprime `2<=alpha<beta` with `Delta=beta-alpha>=3`, coprime `2<=a<b`,
and `p=a*d`, `q=b*d` with `d>=2`. Put

    T=X^alpha (Y^beta+Y^(beta-2))+Y^Delta,
    P=T^p+lambda X^(alpha-1)Y^(beta-1)T^(p-2)+X,
    Q=T^q+Y.                                             (1)

In signed-strip coordinates `x=z^beta`, `w=z^Delta*t`, the hatted pair is

    K=w^beta+x^2 w^(beta-2)+w^Delta,
    A=K^p+lambda*x^Delta*w^(beta-1)K^(p-2)+x^(p*Delta+1),
    B=K^q+x^(q*Delta-1)w.                                 (2)

For every `lambda`, this family has explicit plane descent and source
symmetry, endpoint powers

    A(0,w)=G_0^a,  G_0=(w^beta+w^Delta)^d,
    B(0,w)=G_0^b,

and the chart’s lower-row divisibilities. Its raw scalar diagonal is also
exactly the normalized one:

    [x^((p+q)Delta)] ((x*A_x-p*Delta*A)B)=w.               (3)

For `Delta>=3`, all other products have smaller x-degree, so (3) is not a
truncated cancellation claim.

The first post-scalar block nevertheless detects `lambda`. The approximate
p-root starts

    P^(1/p)=T+(lambda/p)X^(alpha-1)Y^(beta-1)/T+...

and therefore

    [X^(-1)Y^(-1)]P^(1/p)=lambda/p.                        (4)

For a scalar tail `s=eta*z^Delta`, the inverse-coordinate differential
recursion gives a coefficient `W` with

    W'=s'(z)[t^(-1)]A^(1/p),
    Res_(z=0)(W' dz)=eta*Delta*lambda/p.                   (5)

Under Keller normalization `eta=(p*Delta)^(-1)`, this residue is
`lambda/p^2`. A rational derivative has zero residue. Hence every
`lambda!=0` member is excluded from having a polynomial Keller mate, even
though its endpoint powers, chart divisibilities, source symmetry and raw
scalar row all survive. The allowed integration constant and Magnus
constants cannot remove a residue.

At `lambda=0` the residue obstruction is silent; no Keller branch or
completion is claimed. This control blocks the inference that a finite
constant ladder is automatically rationally compatible. Replay:
`check_signed_strip_post_scalar_residue_obstruction.py`.
