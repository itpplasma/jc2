# Consumer: full-normalizer source projection on the split E face

24 September 2026. Focused DISCOVER/FALSIFY consumer; no authoritative state
changed. Inputs: `docs/full-normalization-ruling.md` and its Luna review;
the reviewed split-primes application and Astra review; the same-normalizer
node-meeting control and its Luna review. Checkout at read: `c4152216`.

## Finding

There is a same-source divisor relation, but it adds no relative placement
information for the two split primes. Write `t0=xy` for the E-chart
parameter and `ell=alpha*x+beta*y` for the generic linear coordinate in the
normalization ruling. At either first blowup, put `s=i+t0*w`, for `i=0,1`.
The exact source chart gives

    x=(1+t0*s)/t0^2,   y=t0^3/(1+t0*s),
    1+t0*s = 1+i*t0+t0^2*w.

Thus the unit in the last expression has valuation zero, and
`v_M(t0)=v_N(t0)=1` gives

    v_M(x)=v_N(x)=-2,   v_M(y)=v_N(y)=3.

For a generic direction with `alpha != 0`, there is no cancellation between
the two summands of `ell`, so

    m_M=-v_M(ell)=2=m_N.

The projection theorem therefore puts both distinct primes in the same
Cartier fiber `D_infinity=tau^*([infinity])`, with coefficient two on each:

    D_infinity = sum_(Z missing) m_Z Z,  m_Z>0,  m_M=m_N=2.

For every finite `c`, the principal divisor of `ell-c` is
`L_c-D_infinity`, where `L_c={ell=c}` is the original affine source line.
This is the exact global divisor equivalence supplied by the projection.
The theorem explicitly allows this infinity fiber to be disconnected or
nonreduced. Since `tau` sends every missing point to infinity by construction,
it does not separate the centers `p0,p1`, force the corresponding curves to
meet, or order them in a target cable graph.

## Comparison with the reviewed vector and Q54 placement

The RM/D0 vector uses `a_M=a_N=1` for the `t0`-contacts and
`(e,f)=(3,1)`, `(n_P,n_Q)=(2,3)`. The new projection coefficient `m=2`
measures a different function, the generic linear source coordinate `ell`;
there is no equation in the ruling connecting `m` to `a,e,f,n_P,n_Q`.
Here its value is already forced locally by the displayed E chart. It does
not turn the distinct chart centers into a single center or provide a new
relation between their target image curves.

Under the existing literal smooth-Y, residue-one marked-cap contract, the
cap fibre order for `N` remains `o=e/gcd(e,4)=3`. The source projection has
no map to that cap graph, so it neither identifies `M` with the distinguished
`M3` leaf nor changes the conditional conclusion: if that identification is
made in one complete Q54 extension, `N` cannot occupy the exhausted leaf and
must lie deeper. There is no Q54 contradiction from the projection.

The closest row-8c hostile control, `m-node-isolation.md`, realizes a
connected cubic Kummer normalizer with two distinct `(3,1)` primes, both
projection vectors `(2,3)`, and one image through the other's node. Its fresh
review confirms the local vectors do not force node isolation. The control
does not have the literal E chart, global polynomial source `A^2`, or a
Q54 marking, so it is a calibration of the remaining gap, not a counterexample
to a stronger actual-source theorem.

## Disposition

No exact contradiction found. The projection contributes the common
`P^1`-valued source projection and the exact coefficients `m_M=m_N=2`; these
are compatible with the reviewed split face and do not refine its Q54
placement. Retain the existing open adapters: arbitrary row-8c admission,
the same-coordinate active projection menu, and identification of marked
`M` with the Q54 `M3` cap. No proof promotion or route-ledger change follows.
