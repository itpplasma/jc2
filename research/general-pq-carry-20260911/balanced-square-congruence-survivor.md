# Balanced square-congruence survivor

12 September 2026. PROVED-HERE scoped exact obstruction. Original unrestricted
JC2 remains OPEN.

Write `c=3/gamma`, so

    c^2=gamma/4,       c^3=3/4.

For the saturated first syzygy, put

    M=T L-c S A.

The next-square row requires

    D T | D S^3-M^2.                                  (1)

## A conditional degree exclusion

Assume `D,T,S` are pairwise coprime and squarefree, `D S` is nonconstant, and

    deg T > max(deg(D S), 2 deg A).                    (2)

Then (1) is impossible. Squarefreeness of `D` gives `D|M`; write `M=D N`.
After cancellation, (1) gives `T|S^3-DN^2`. Modulo `T`, using
`DN=-cSA`, this gives

    T | S^2(D S-c^2 A^2).

Since `gcd(T,S)=1`, `T|D S-c^2A^2`. The degree bound (2) forces
`D S=c^2A^2`, impossible because `D S` is nonconstant and squarefree.

A second exact exclusion is simpler: if `D` is squarefree, `deg M<deg D`,
and `T` is nonconstant, then `D|M` forces `M=0`, after which (1) gives
`T|S^3`, contradicting `gcd(T,S)=1`.

## Squarefree/coprime survivor outside the recorded family

The hypotheses above are not enough without the degree bound. Take

    D=1,       T=w,       S=w^2+c^2,
    A=1,       L=0,
    a=T,       u=cS,      v=0,

and

    b=-(w^4+3c^2w^2+3c^4)/2.                         (3)

Then `T` and `S` are nonconstant, squarefree and coprime, and

    M=-cS,
    D S^3-M^2=T^2S^2,

so the next-square divisibility (1) holds. The next-square coefficient has an
actual polynomial lift

    n=2cT^2S,
    N_2=(c^2/3)S,
    H_2=Q_2=0,

because `2nN_2=T^2S^2`. On the resonance `2delta=3h`, the full reduced first
bracket row is

    3h T (T^2 b + S^3/2)'.                            (4)

For (3), `T^2b+S^3/2=c^6/2` is constant, so (4) vanishes. But tangent removal
would require `T^2|a`, which fails since `a=T`. This survivor is not of the
recorded `D=T^2 S E^2` form. It is only a local square/bracket lift: higher
rows, scalar coupling, both endpoints and original-plane descent remain open.

Replay: `check_balanced_square_congruence_survivor.py`.
