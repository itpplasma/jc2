# Independent Luna review: K_flat value-algebra control

20 September 2026. **PASS WITH SCOPE.** This is an independent review of
`docs/strategy-control-kflat-20260920.md`. It is a negative control for a
value-algebra shortcut, not a source theorem, an E closure, or a JC2 result.

Frozen repository base: `2dbc314378aad99caf6fd7eb84ff129325e554b6`.
Candidate SHA-256:

    docs/strategy-control-kflat-20260920.md
      3aba7b8535b7c347e626d721f98a68beedc3f341cb70cd2193aa91cb22f18daa

The independent replay is
`research/frontier-parallel-20260920/C0/e-residue-transport-20260920/check_kflat_control.py`.
It computes traces from Newton power sums rather than the author's
multiplication-matrix routine. Its SHA-256 is

    ca8d35d7ac494dfac865610eb13dd797afd75ad862380b3f321e1462ed2a911e

Command and output:

    PYTHONDONTWRITEBYTECODE=1 python3 research/frontier-parallel-20260920/C0/e-residue-transport-20260920/check_kflat_control.py
    PASS: independent K_flat value-algebra control

## Reviewed claims

The exact quotient algebra

    V = C(t)[T]/(T^4+tT^2-t^3)

has the connection

    c = -Delta_t/Delta_T
      = T(T^2+6t^2+2t)/(2t^2(1+4t)),
    nabla = partial_t + c partial_T.

Newton sums `p_0=4`, `p_1=0`, `p_2=-2t`, `p_3=0` independently reproduce
the trace pairing. For `r=T^2+t/2`, the replay verifies

    Tr(r)=Tr(Tr)=Tr(cr)=Tr((nabla c)r)=0,
    nabla(r)=((1+6t)/(t(1+4t)))r,
    Tr(r^2)=t^2(1+4t).

The coefficient vectors of `1,T,c,nabla(c)` have rank three. Hence the
orthogonal complement of

    H = span{1,T,nabla(T),nabla^2(T)}

is one-dimensional, and the nonzero vector `r` lies in it; therefore
`K_flat=H^perp=C(t)r`. This is the claimed nonzero connection-stable flat
line. The nonzero trace square also rules out confusing `r` with the zero
class.

The replay separately verifies the polynomial relation under

    t=w^4-w^2,  T=w^3-w,

the rational inverse `w=t/T` on the dense chart `T != 0`, the absence of a
common differential zero, and the discriminant
`-16t^7(4t+1)^2`. These establish the stated irreducible rational curve
control and its affine-line normalization at the level used by the note.

For the four roots ordered as `alpha,-alpha,beta,-beta`, put
`s=alpha beta`, so `s^2=-t^3`. The squared cross-ratio is

    R=(t+2s)/(t-2s),

and the symmetric invariant is `R+R^{-1}+2=4/(1+4t)`, whose derivative is
nonzero in `C(t)`. Thus the branch configuration is not projectively
constant. The replay checks this identity by reduction modulo `s^2+t^3`,
not by numerical specialization.

## Scope and first gap

The control correctly refutes only the value-algebra implication

    K_flat != 0  =>  projectively constant branch configuration.

It does not realize the curve as a missing component of an original
polynomial Keller source, does not prove source residue-surjectivity, and
does not refute the separate packet-02 theorem with its generic-projection,
simultaneous-monodromy and legal-initial-direction hypotheses. The note also
correctly distinguishes a single flat vector from stability of the whole
balanced space `W`: by trace-duality, `W` is stable exactly when
`span{1,T}` is stable, equivalently when `c` lies in `span{1,T}`.

No mathematical repair is required for the stated control. The open E
obligation remains a source-global restriction on the actual image of the
pole-bounded residue space (or on the nonflat quotient `W/K_flat`). This
review therefore promotes the diagnostic control only at its recorded scope;
it does not change `R30_E_GENERIC_KELLER_COMPATIBILITY` or any JC2 node.
