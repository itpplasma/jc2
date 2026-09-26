# First Jacobian row on the onto zero-J family

**Scoped mechanism no-go.** Consumer: `W16_INTEGRALITY`. This tests whether
the explicit onto family for complete power compatibility can meet the
required fixed-nonzero-Jacobian condition by varying its membership correction.
It cannot. The result does not compute the projection of the separate
nonzero-Jacobian finite locus.

Keep `d>=4`, `M=3d`, `A0=R^2`, `B0=R^3`, and the same literal intersection
`I=C[s,t] intersect C[u,c]`, where `u=1/s` and `c=s^3*t+s`. For every
`S` with `deg S<=3(d-2)`, take the complete membership lifts
`C0=L_d(R)` and `V=L_(d-2)(S)` and set

    U=C0+V,  a^2=-4/3,
    P=U^2+a,  Q=U^3+(3a/2)U.

Both polynomials lie in `I`; no endpoint or tail is dropped. Exact polynomial
multiplication gives

    Q^2-P^3=U^2-a^3,

so all power rows are retained. The correction varies the order-two coefficient
by `(Delta A2,Delta B2)=(2RS,3R^2S)`, which spans the one-dimensional
zero-infinity quotient in the three-root case under the previously proved
membership bound.

But the first exact Jacobian equation is already incompatible with
`kappa!=0`. Direct differentiation gives

    P_s=2U*U_s,       P_t=2U*U_t,
    Q_s=(3U^2+3a/2)*U_s,
    Q_t=(3U^2+3a/2)*U_t,

and hence

    J_(s,t)(P,Q)=P_s*Q_t-P_t*Q_s=0

identically as a polynomial in `(s,t)` for every `S`. Thus its constant
Jacobian row forces `kappa=0`; changing `S` cannot enter the required
`kappa in C*` locus. This exact failure is earlier than, and independent of,
any omitted higher power row: those rows do hold for the displayed family.

The failed implication is precise: surjectivity of the correction scalar on
the complete power-plus-membership locus does not imply surjectivity on the
complete power-plus-Jacobian-plus-membership locus. This family supplies no
point of the latter locus, so its scalar image says nothing about that image.
No exact row here constrains other finite pairs with `kappa!=0`; therefore the
three-root full-locus projection remains undetermined by this mechanism. The
two-root first-return quotient remains zero-dimensional as already recorded.
