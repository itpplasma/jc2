# Row-8c split root versus Q54: placement remains open

Status: scoped compatibility audit; no complete marked Q54 extension or no-go follows from the frozen inputs.

## Proved same-source allocation

On the literal split E face, RM gives at each `p_i` the vector
`(2,3)=sum_Z a_Z f_Z (n_P(W_Z),n_Q(W_Z)`. With the same-coordinate menu `(2,3)/(3,2)`, `n_P>=2` makes the P equality select one prime at each root; the Q equality then fixes its type as `(n_P,n_Q)=(2,3)`. The first-blowup calculation makes the p1 prime FIRST with `e=3`; the marked p0 prime also has `e=3`, `f=1`. Their valuation centers differ, so `M != N` in the same actual normalizer. At their common D0 center the full vector is exhausted exactly:

    M: (a,f,e;nP,nQ)=(1,1,3;2,3)
    N: (a,f,e;nP,nQ)=(1,1,3;2,3)
    total: (4,6) = (2,3)+(2,3).

Thus no third D0-centered prime can contribute. This allocation is algebraic same-source evidence; it is not a map from either valuation to a Q54 cap. See `application.md` §§1,3 and the reviewed scope in `review-astra/review.md`.

## What the Q54 data constrain

The exact 54-sheet witness has one P2 cable-piece cover and the specified inner `R9,R9,M36` menu. Its cap arithmetic gives the allowed index sets

    Q54: {9,18,36}; T neighbor: {3,6,12};
    boundary-2 neighbor: {72}; boundary-3 neighbor: {27,54,108}.

So an index-three prime cannot sit on Q54 or the distance-one neighbors at 2 or 3. T is the only distance-one placement, with complete V1-leaf menu `R3,R3,M3`. If the algebraic M is identified with that particular M3 cap, then N cannot use that same leaf; it must be at distance at least two. These are conditional placement facts, not a complete-cover obstruction. The witness's unknot and trefoil fillings complete the 3-manifold topologically, but neither supplies the complementary marked P1/P2 covers or a Keller-source normalizer (`row8c-two-level-transport-low/proof.md` §§4–5).

The algebraic facts `e=3`, `f=1`, and projection degrees `(2,3)` do **not** establish that M is this T-leaf cap, nor that both M and N occupy the same Q54 frame. Equal degrees and the common name M do not identify a divisor, a covering coset, or a JSJ piece. If a source-preserving complete cap decomposition is supplied and it maps both primes to missing `(2,3)` caps in that frame, they must occupy two distinct cap slots; the supplied packet proves only the one-slot menu on the T leaf. It gives no global bound on additional depth-two M3 caps.

## Strongest compatible constraint model; exact missing bridge

At the level of every stated local constraint, assign M to the T-leaf M3 cap and place the distinct N in a new, otherwise unspecified depth-two M3 cap. The D0 vector remains `(4,6)`, and no existing Q54/2/3 menu is altered. This is an exact bookkeeping counterconfiguration to a claimed contradiction using only the displayed root sums and distance-one cap arithmetic. It is **not** an exact covering witness: the depth-two piece, its boundary lattices, and its gluing to the 54-sheet cover have not been constructed. The Q54 proof explicitly leaves those complementary P1/P2 covers open. Therefore it cannot answer actual existence in a complete marked extension.

The first missing implication is a source-preserving adapter from an actual valuation `Z in Y` centered at `p0` (or `p1`) to a marked cap in the Q54 decomposition, preserving the same target coordinates, peripheral meridian, sheet action, and cap type. To prove impossibility after that adapter, one would additionally need a complete-extension bound excluding any depth-two cap of index 3 with vector `(2,3)`; no such bound is in the witness. The existing trefoil completion has the pinned boundary fibre but no marked cover carrying N.

Original carrier: one original polynomial Keller pair and its actual finite normalizer Y. Dimension-two input beyond the topological controls: the Keller two-form/P-pencil root identity on the same Y, followed by the first blowup and exact regularity of both outputs, which fixes `e_N=3` and the full coordinate vector. Consumer: decide whether this exact split face can be excluded or retained on the Q54 row-8c route. Scope: no complete extension, no split-face exclusion from Q54, no arbitrary row-8c admission, and no JC2 conclusion.

An independent Luna Max pass reached the same OPEN verdict. No repository authority or tracked file was changed.
