# Two-axis leading obstructions for a deck-even surface output

23 September 2026. **AUTHOR-PROOF; independent review required.**
Original carrier: the exact surface
`S = Spec C[x,v,w]/(x^2w-v(v-1))`, with its reviewed Poisson bracket.
Source base: `fd30339722cd4d58ae066729ee6525f19fec1655`.
No arbitrary-output normalization or unrestricted JC2 conclusion is claimed.

## Statement and consumer

Put `z=2v-1`, so `z^2=1+4x^2w`. Let

    F = f_M(x)w^M + ... + f_0(x) in C[x,w],
    M>=1, f_M!=0.

Set `a=1+nu_2(M)`. If a regular `G` in `C[S]` satisfies
`{F,G}=1`, then

    f_M(x)=c h(x)^(2^a),  c in C*, h in C[x], h(0)=0.       (1)

In particular, the leading coefficient is a square divisible by `x^2`;
for even `M` it is a fourth power divisible by `x^4`. A coefficient
with a simple root anywhere, or with `ord_0(f_M)<2^a`, excludes *every*
regular mate, irrespective of the mate's degree or lower terms of `F`.
More precisely, if the deck-odd part of `G` has `w`-degree `N` and
`g=gcd(2M,2N+1)`, there are `H in C[x]` with `H(0)=0` and nonzero
constants `c_1,c_2` such that

    f_M=c_1 H^(2M/g),  x d_N=c_2 H^((2N+1)/g).        (1a)

There is a second necessary condition. Write

    F=x^L a_L(w)+...+a_0(w),
    D=x^J b_J(w)+...+b_0(w),
    L>=1, J>=0, a_L b_J!=0.

Then

    a_L(w)^(2(J+1))=c_3 (w b_J(w)^2)^L, c_3 in C*.  (1b)

In particular `L` is even and `w` divides `a_L`. The first condition
already forces `L>=2`, so this second condition applies to every
hypothetical pair in the statement. It excludes an odd `x`-degree
even when the leading `w`-coefficient passes (1).

This is a pair-level necessary condition on an actual element of the F
surface. Its consumer is the reviewed cubic decoder and the F-surface
bracket-pair route: it removes deck-even candidate first outputs that
survive the existing rational-time entrance `f_M(0)!=0`. It does not
exclude rational mates, genuinely deck-mixed `F`, or all deck-even `F`.
The decisive two-dimensional datum is the surface's quadratic deck
involution together with its exact symplectic bracket. The three-variable
normalization control in `docs/control-normalization.md` has neither this
deck decomposition nor this two-dimensional leading equation; (1) is
not inferred from smoothness or finite freeness and is not transferred to
that control.

## Exact bracket equation

Every element of `C[S]` has a unique expression `C(x,w)+zD(x,w)`, since
`z^2=1+4x^2w` is monic in `z`. Write a hypothetical mate in this form.
The surface bracket is

    {x,z}=2x^2,  {x,w}=z,  {z,w}=4xw.

For `J(A,B)=A_x B_w-A_w B_x`, direct Leibniz expansion gives

    {F,C+zD}
       = z J(F,C)
         +(1+4x^2w) J(F,D)
         +(2x^2F_x-4xwF_w)D.                              (2)

The even and odd summands in the free `C[x,w]` basis `(1,z)` must match
the corresponding summands of `1`. Therefore `J(F,C)=0` and the *odd
part of the mate by itself* obeys

    (1+4x^2w)J(F,D)+(2x^2F_x-4xwF_w)D=1.                 (3)

No polynomial-centralizer theorem is used. In particular `D!=0`.
Write `D=d_N(x)w^N+...+d_0(x)`, with `N>=0,d_N!=0`.
The coefficient of `w^(M+N)` on the left of (3) is

    4x^2(N f_M' d_N-M f_M d_N')
       +(2x^2 f_M'-4Mx f_M)d_N.                            (4)

It must vanish because `M+N>=1`. After division in `C(x)` by
`2x f_M d_N`, this is the exact logarithmic-derivative equation

    (2N+1) f_M'/f_M - 2M d_N'/d_N = 2M/x.                (5)

Integration inside `C(x)` gives

    f_M^(2N+1) = c (x d_N)^(2M),  c in C*.              (5a)

For a nonzero root `alpha` of `f_M`, residues of (5) give

    (2N+1) ord_alpha(f_M) = 2M ord_alpha(d_N).           (6)

At zero they give

    (2N+1) ord_0(f_M) = 2M (ord_0(d_N)+1).              (7)

Because `2N+1` is odd, the `2`-adic factor `2^a` of `2M` divides
the multiplicity of *every* root of `f_M`, including zero. Equation
(7) also makes the zero multiplicity positive. Over `C`, factorization
of `f_M` into linear factors now gives exactly (1). The stronger
relation (1a) follows from (5a) by unique factorization and coprimality
of `(2M)/g` and `(2N+1)/g`; `x|H` follows because `x d_N` vanishes at
zero. This proof uses no degree cutoff and does not replace a polynomial
mate by a rational one.

## The independent highest-x equation

The coefficient of `x^(L+J+1)` in (3) is

    4w(L a_L b_J'-J a_L' b_J)
       +(2L a_L-4w a_L')b_J.                             (8)

The right side of (3) has lower degree, so (8) vanishes. Dividing in
`C(w)` by `2w a_L b_J` and integrating gives (1b). Taking the order at
`w=0` gives

    2(J+1) ord_0(a_L)=L(2 ord_0(b_J)+1).              (9)

The rightmost factor is odd. Hence `L` is even (indeed
`nu_2(L)>=1+nu_2(J+1)`), and `ord_0(a_L)>0`. This uses the opposite
degree filtration of the same exact pair equation. No assumption that
the two leading coefficients come from a common monomial is needed.

## A branch-compatible class beyond the closest controls

For any even `r>=4`, let

    K=1+4x^2w,
    H=w^3+x+x^r w^2,
    F=x^3+K H.                                           (10)

Here `M=4`, `f_M=4x^2`, and (1) would require an eighth power whose
root vanishes at zero. Hence no regular bracket-one mate exists.
Nevertheless `F(0,w)=w^3` on *both* retained lines, so the reviewed
degree-at-most-one boundary exclusion does not apply. On the actual
branch `K=0`, the restriction is `F=x^3`, which passes the branch
derivative test. Also `F_x(0,w)=1`, so there is no critical point on
either retained line. Its `x`-degree is `r+2>=6`, outside the
reviewed quadratic-in-`x` submersion theorem. The existing VL-B
rational-time theorem requires `f_M(0)!=0`, while (10) has `f_M(0)=0`.
No claim is made that (10) is a surface submersion; an interior critical
point may give a separate exclusion. Its role is to isolate the
highest-`w` implication from the closest published scopes. The
highest-`x` degree is `r+2`, which is even, and its leading coefficient
is `4w^3`; the full relation (1b) is compatible with, for example,
`J=r/2`, `b_J=w` (the constant can be absorbed into `c_3`).

Conversely, set

    F=x^5 w+K(w^2+x).                                   (11)

It has `M=3`, `f_3=4x^2`, which satisfies (1), and even the full
relation (1a) is compatible with `N=1`, `H=2x`, `d_1=2`. But its
highest `x`-degree is `L=5`, so (1b) excludes every regular mate.
Again `F(0,w)=w^2` on both retained lines, `F_x(0,w)=1`, and the branch
restriction is `-x^3/4`. Thus neither the retained-line degree check
nor the branch derivative check sees this obstruction. No claim that
(11) is a surface submersion is needed.

The calculation was also checked in the actual chart
`v=x^2u, w=x^2u^2-u, z=2x^2u-1`: an independent Jacobian computation
of `F(x,u)` and `zD(x,u)` agrees with (2) for a nontrivial polynomial
`D`, and exact substitutions confirm the branch and retained-line
claims in (10)--(11). This is a sign and carrier check; the proof of
(1), (1a), and (1b) is the symbolic coefficient and valuation argument
above. The exact checker
is `check.py` (SHA-256
`51dc3c7cc2175a5aa43380177c277da25a52a88937a6f7cb2f4202141c4746dd`),
run with Python 3.14.6 / SymPy 1.14.0; it passed, including a
leading-cancellation fixture and a mutated fixture that fails it.
The first run after adding a numeric fixture exited 1 because the
checker called `.subs` on a Python integer; `sympify` fixed that test
input, and the complete run then exited 0.
