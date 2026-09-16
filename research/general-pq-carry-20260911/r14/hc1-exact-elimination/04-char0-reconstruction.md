# HC1 characteristic-zero reconstruction

No algebraic point was reconstructed from modular data. The modular run is
discovery-only, and no modular solution or rank statement is promoted to
characteristic zero. The characteristic-zero conclusions below come from
literal rational identities and exact polynomial divisibility.

## Fixed-P native mate system

For

    P = x + lambda*x^16*y^56 + mu*x^8*y^20

and an arbitrary Q supported in `0 <= i <= 24`, `0 <= j <= 84`, the full
coefficient ideal of `J(P,Q)-1` is formed over `Q[lambda,mu,q_ij]`. The
compiler eliminates only the 2,100 nonzero integer derivative pivots. It
does not invert `lambda`, `mu`, a determinant minor, a corner unit, or a
leading coefficient. All 2,125 Q-columns, all 4,341 Jacobian rows and all
zero rows are retained by the independent verifier.

The exact dual identities in
`research/general-pq-carry-20260911/r14/x1-exact-constructor/certificates/002-native-degree72-exclusion.md`
give, in the literal coefficient ideal,

    lambda^2 = 0,
    mu^4 = 0.

These are identities over `Q`, so they remain valid after base change to
`C`. At a complex point they force `lambda = mu = 0`. The remaining equation
is then `Q_y = 1`, hence `Q = y + g(x)` with `deg(g) <= 24`. This is an exact
complex-fibre conclusion for this fixed sparse-P family; it is not a
complete exclusion of the full degree-(72,108) sector or of H6.

The remote replay used Python `3.11.2` and SymPy `1.11.1`, completed in
`0.399712` seconds for `test_mate.py`, and independently checked both duals.
The compiled input digest is
`c8e53e01abca4a554499f2e699c0b47faee49338174247d484dcacc29eb57674`; the
dual certificate digest is
`d98bab57d0bd973f8c4594ad6a1a313cbc432c6327a787815a31d1a1b59d7137`.

## Fixed-A X2 correction problem

For the polynomialized first component

    A(T,Y) = 4*(Y-1)*(Y+2)^2/27,

the exact identity for every polynomial mate Q is

    J(A,Q) = A_Y Q_T,
    A_Y = 4*Y*(Y+2)/9.

If `J(A,Q)=kappa` with `kappa` a nonzero constant, then the nonunit
`4*Y*(Y+2)/9` must divide a unit in `Q[T,Y]`, which is impossible. This is
already a characteristic-zero proof for the fixed-A mate problem, and the
finite cap checks at `(1,1)`, `(3,3)`, `(8,8)`, and `(24,84)` replay the same
support obstruction exactly.

It does not prove that every polynomial correction of A fails. In
particular, there is no characteristic-zero reconstruction, full saturated
H6 ideal, or universal polynomialization theorem in this packet.
