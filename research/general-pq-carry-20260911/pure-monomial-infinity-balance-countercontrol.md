# Pure-monomial infinity balance countercontrol

12 September 2026. AUTHOR PROOF / EXACT HOSTILE CONTROL; independently
audited by the Sol sidecar; independent paper review pending. Original
unrestricted JC2 remains OPEN.

The two-ended support, endpoint-order trichotomies and spectral Kummer class do
not, by themselves, collapse the bounded defect in the pure-monomial infinity
stratum. There is an infinite family of exact one-step square lifts satisfying
the saturated leading equations, both endpoint degree patterns and the
componentwise Kummer identity. The first intermediate bracket row rejects the
lift before the scalar row. This isolates the missing bridge: a universal
transport theorem for intermediate bracket rows, including zero-resultant
components.

## 1. Infinite balanced family

For every integer `M>=1`, take

    (alpha,beta,d)=(4,5,4M),
    p=2d=8M,  q=3d=12M,
    delta=d*(beta-alpha)=4M,  g=beta*d=20M,
    rho=2M,  a=3rho=6M,  s=18M.                       (1)

Thus `a=3rho<5delta`; this is an ordinary pre-scalar balance family, not a
single fixed degree pair. Fix `gamma` with `gamma^3=36`, put
`c=gamma^2/6`, and define

    T=w^(2M)-1,
    E=w^(2M)(w^(3M)-2),
    D=T^2 E^2,
    S=1.                                                 (2)

The saturated leading data are

    G=D T^3=T^5 E^2,
    r=D,
    q=gamma D T,
    n=c D T^2.                                          (3)

They satisfy

    q^3=36G r^2,
    n^2=Gq,                                              (4)

and have degrees

    (deg G,deg D,deg n,deg q)=(20M,14M,18M,16M).          (5)

The factors `T` and `E` are coprime: at a root of `T`, `E=-1`. The multiplicity
pattern of `G` contains both five and two, so `G` is not a proper power. At the
marked root `w=0`, `T(0)=-1` and `E` has exact order `2M`; hence

    w^(4M) | G,

which realizes the marked multiplicity `delta=4M`.

## 2. Exact one-step square lift

Set

    L=T E,
    K=(gamma^2/3)E,
    H=G,
    U=n+x^M L,
    Qbar=q+x^M K,
    V=r.                                                (6)

The identities

    L^2=r,
    2nL=G K,

together with (4) give

    **U^2=H Qbar+x^(2M)V.**                              (7)

Therefore the hatted square-core variables

    Nhat=x^(2M)U,
    Qhat=x^(4M)Qbar,
    Rhat=x^(6M)V,
    Hhat=H                                             (8)

satisfy the exact normalized square equation

    Nhat^2=Hhat Qhat+Rhat.                               (9)

At `x=0` this is the saturated primitive endpoint. At the opposite endpoint,
the `sigma=alpha=4` filtration is total degree in `(x,w)`: the leading terms
have degree `20M` in each hatted lower variable, while the displayed `x^M`
corrections have strictly smaller degree. Consequently

    A_*=w^(40M),
    B_*=w^(60M),
    G_*=w^(20M),                                        (10)

so the infinity root is genuinely pure monomial. This is not the nonmonomial
infinity stratum disguised by a factor cancellation.

## 3. Kummer degeneracy is retained, not saturated away

On every irreducible component of `H=G`, both `U` and `V` vanish:

- a `T`-root divides `n`, `L` and `r`;
- an `E`-root divides `n`, `L` and `r`.

Thus on the spectral curve `H=0`, (7) reduces to

    U^2=x^(2M)V=0.                                     (11)

The componentwise Kummer condition is therefore exactly the retained
zero-resultant identity `0=0`. No division by `H`, `U` or `V` is used, and no
zero stratum is discarded.

## 4. The first intermediate bracket row rejects the lift

For `delta=4M`, `rho=2M`, use the normalized bracket

    B=(xU_x-6M U)Qbar_w
      -U_w(xQbar_x-8M Qbar)
      -2((xG_x-4M G)r_w-G_w(xr_x-10M r)).               (12)

Its leading row vanishes:

    [x^0]B=M(-6nq'+8n'q+8Gr'-20G'r)=0.                  (13)

The next row is exactly

    **[x^M]B=7M gamma T^3 E^2(7E T'+2T E').**            (14)

This is nonzero. Indeed, if the parenthesis vanished, then

    (T^7E^2)'=T^6E(7ET'+2TE')=0,

forcing the nonconstant polynomial `T^7E^2` to be constant. Restoring the
common factor in (12), the nonzero row occurs at actual order `x^(7M)`, before
the scalar Jacobian order `x^(20M)`.

Hence the family survives the leading saturated balance, endpoint support and
Kummer tests but is not a full Keller branch: the first intermediate bracket
row already rejects this natural one-step square lift.

## 5. Exact frontier effect

This family is an infinite hostile control for the implication

    UFD saturation + two-ended support + endpoint trichotomies + Kummer class
      => bounded-defect collapse.                             (15)

Those structural outputs can all coexist with a pure-monomial infinity root,
including the fully retained zero-resultant components. The first missing
bridge is the universal control of intermediate bracket rows for arbitrary
saturated lifts, with the scalar row and all four inverse identities still
retained. This note does not provide a Keller counterexample and does not
weaken any producer that uses those full equations.
