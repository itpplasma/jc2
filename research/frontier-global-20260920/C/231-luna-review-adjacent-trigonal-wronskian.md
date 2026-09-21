# Independent audit: asymmetric iterated-cubic Wronskian theorem

VERDICT: PASS (scoped to the target-curve and real-corridor claims)

REVIEWED INPUT:

- `/home/ert/proj/jc2-scratch.WuqWEE/sol-asymmetric-iterated-cubic-v2.md`
- SHA-256 `fb88d271a595488e04ab81712e3574fa515b0c8971122733584dc640ce805da3`

I audited the endpoint/non-branch calculations, the sign-Wronskian
single-valuedness and polynomial saturation, tangency/triple exclusion,
delta count, and the real corridor.  The normal-form producer and all group
or source exclusions are outside scope.

FIRST BAD BRIDGE: none in the reviewed scope.

## Endpoints and delta budget

The integration-by-parts formula is correct for `Q_0' = 2(t-1)`.  At
`u=-1/6`, both `p+1/6` and `t-1` have fixed sign on `(-1/2,1)`.  At `u=0`,
putting `t=3x/2` leaves the positive weight
`x^(2m)(1-x)^m`; its beta mean is

    E[t] = 3(2m+1)/(2(3m+2)) < 1.

Thus the weighted integral of `t-1` is nonzero, so neither endpoint image
has the third normalization preimage.

The claimed local orders are also valid.  A concise justification for the
nonzero leading coefficients is to use a local analytic Morse coordinate
`r` at each critical point with `p-p(c)=constant*r^2`.  If
`H_j(r)=Q_j(t(r))`, then `H_(j+1)'` is a nonzero constant times `r H_j`.
At `t=0`, the odd part of `H_0=(t(r)-1)^2` begins in order one; induction
puts the first odd term of `H_m` in order `2m+1`.  At `t=1`, the local
inverse has a nonzero quadratic term (from the cubic term of p), so the odd
part of `H_0=(t(r)-1)^2` begins in order three; the same induction gives
order `2m+3` for `H_m`.  These are exactly the two branch differences in
the packet, yielding `A_(2m)` and `A_(2m+2)` with deltas `m` and `m+1`.

With `n=3m+2`, the unique infinity point has local valuations `n-3` and
`n`, whose gcd is one.  The one-place branch delta is therefore
`(n-4)(n-1)/2`; subtracting from the degree-n arithmetic genus gives finite
total delta `n-1=3m+1`.  This leaves `m` after the two endpoint deltas.

## Wronskian residual argument

The pair differences satisfy `Y12+Y23=Y13`.  Under a permutation of the
three inverse branches, the two-dimensional difference space is the standard
S3 representation, whose determinant is the permutation sign.  Hence the
Wronskian changes by sign and `W^2` is single-valued rational on the x-sphere.
At ordinary finite x all inverse branches and Q-values are analytic, so no
finite pole occurs there.

At `u=0`, the coalescing difference has order `m+1/2` and the third-branch
difference has nonzero limit.  The derivative term therefore gives
`ord(W)=m-1/2`.  At `u=-1/6`, writing one noncoalescing difference as the
coalescing difference plus `Y23` gives `ord(W)=m+1/2`.  Consequently `W^2`
has endpoint zeros of orders `2m-1` and `2m+1`, with nonzero coefficients.

At infinity, `t_i=O(u^(1/3))` and `deg(Q_m)=3m+2`, so
`A_i=O(u^(m+2/3))`, `A_i'=O(u^(m-1/3))`, and
`W^2=O(u^(4m+2/3))`.  Since the single-valued rational function has no
finite poles and polynomial degrees are integral, its degree is at most
`4m`.  The endpoint zeros already have total degree `4m`, forcing

    W^2 = C u^(2m-1)(u+1/6)^(2m+1),  C != 0.

Thus W is nonzero at every finite ordinary base value.  This is the repaired
load-bearing step; it does not use the withdrawn fourth-order annihilator.

## Singularities and birationality

If a finite ordinary collision has equal tangent slopes, then the relevant
`Y_ij` and its derivative vanish, forcing `W=0`; hence every pair collision
is transverse.  A triple collision makes two independent pair differences
zero and likewise forces `W=0`.  Therefore there are no tangencies or triple
points.

The independent field-degree check is sound: the generic degree of the
finite map divides `[C(t):C(p)]=3`.  Degree three would make
`Q_m in C(p)`; because `Q_m` is polynomial and p is surjective, the rational
function of p would in fact be polynomial, whose t-degree is divisible by
three, contradicting `deg(Q_m)=3m+2`.  Hence the map is birational.  The
delta remainder then counts exactly `m` ordinary nodes.

## Real corridor

For `u in (-1/6,0)`, the left adjacent difference
`L=Q_m(t_0)-Q_m(t_-)` is nonzero directly from (3): both `t-1` and
`p(t)-u` have fixed sign between the adjacent roots.  With
`R=Q_m(t_+)-Q_m(t_0)`, the determinant `LR'-L'R` is the same Wronskian up
to a fixed sign.  It is real and nowhere zero on the interval, so
`(R/L)'` has constant nonzero sign.  At the left endpoint, `R/L` tends to
zero while `L` tends to the nonzero third-branch difference established
above.  Strict monotonicity therefore keeps `R/L` nonzero in the open
interval.  Neither middle-root pair can collide; every real corridor node is
the outer-root pair.

## CONDITIONAL SUFFIX THAT SURVIVES

The full stated target-curve theorem and the uniform real corridor hold for
all `m>=1`.  No source/group conclusion is inferred here.

## NON-CLAIMS / REOPENING CONDITION

This report does not audit the separate normal-form theorem, a marked
vanishing-path construction, Keller realization, or JC2.  Reopen if the
endpoint odd-leading coefficient vanishes, a finite pole of `W^2` appears,
the infinity valuations change, or the real branch order/endpoint limit is
not as stated.  No repository or Git state was edited.
