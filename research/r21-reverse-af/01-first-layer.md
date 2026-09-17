# The simplest R_0, the reconstruction system, and the first compatibility layer

17 September 2026. EXACT-COMPUTATION-SCOPED: every claim carrying numbers is
verified by `check_reverse.py` (28/28 PASS, `verification.json`). Everything
else is flagged AUTHOR-derived and unreviewed.

## 1. The simplest allowed R_0 (task 2)

`(r,s) = (2,3)`. Chau's Corollary 1 normal form is
`R_0(p,q) = C(A^s p^s - B^r q^r)^M + sum_{ir+js<Mrs} c_ij p^i q^j`
(renaming Chau's target-plane coordinates `(u,v)` to `(p,q)` throughout this
note, since `(u,v)` already names the RNS monomial `H=x^u y^v` in this
repo's standing ansatz -- see `docs/route-ledger.md` "RNS rectangular
residual").

`M=0` gives `R_0` a nonzero constant, i.e. `A_f` empty -- not what we want.
`M=1` is the smallest nontrivial choice, and the monomials with
`2i+3j < 6` are exactly `(i,j) in {(0,0),(1,0),(2,0),(0,1),(1,1)}`. So

    R_0(p,q) = C(A^3 p^3 - B^2 q^2) + c_20 p^2 + c_11 pq + c_10 p + c_01 q + c_00.

`deg_{p,q} R_0 = 3` (the `p^3` term dominates the ordinary total degree,
since `s=3 > r=2`). Jelonek's bound (JEL93-T15) is
`deg A_f <= (rs g^2 - mu)/(rg) = (7776-mu)/72`; `deg R_0 = 3` needs
`mu <= 7560`, which is satisfied unless `mu` is within `216` of the trivial
Bezout ceiling `deg P * deg Q = 7776` -- i.e. `M=1` is essentially always
inside the Jelonek bound. `mu` itself is not pinned down by anything
computed here (see `02-verdict.md` section 3): this is a plausibility check,
not a proof that `M=1` is admissible for every hypothetical counterexample.

At `M=1` this is a cuspidal-type cubic: the leading part
`C(A^3p^3-B^2q^2)` is exactly the tangent cone of the curve
`p=A xi^2+..., q=B xi^3+...`, i.e. CHAU04-T1's own parameterization at
`m=1` reconstructs the same cuspidal shape Corollary 1 predicts. Consistent,
not new information.

## 2. The reconstruction system (task 3)

RNS ansatz (repo-standard): `H = x^a y^b`, `a+b=g=36`, `a != b`,
`P = H^r + U`, `Q = beta H^s + V`,
`supp(U) subset [0,ra]x[0,rb] minus {(ra,rb)}`,
`supp(V) subset [0,sa]x[0,sb] minus {(sa,sb)}`.

The task: find `(a,b,beta,U,V)` in this family with `J(P,Q)` a nonzero
constant and `Res_y(P-p,Q-q) = R_0(p,q) x^N + ...` matching the `R_0` of
Section 1, for some choice of `C,A,B,c_ij` (not fixed in advance -- any
nonzero `C` with the stated `p^3,q^2` mixed leading form counts).

**Leading-order compatibility is automatic.** Because `P_top = H^r` and
`Q_top = beta H^s` are both powers of the *same* monomial `H` (the RNS
rectangle excludes exactly the corner, so every other lattice point has
strictly smaller total degree -- direct check), CHAU04-LEAD's relation
`P_top^s = const * Q_top^r` holds trivially: `(H^r)^s = H^{rs} = beta^{-r}
(beta H^s)^r`. This is not a real constraint on the RNS shape; it is
automatic for any `(a,b,r,s,beta)`. So it is not the first NONTRIVIAL
equation, and the search below starts past it.

**Making the resultant tractable at the real target degree.** A literal
Sylvester resultant at `(deg P,deg Q)=(72,108)` for generic `(a,b)` has
`deg_y` up to `rb, sb`, which is intractable symbolically for balanced
`(a,b)`. Choosing `a=35, b=1` (still `a+b=36`, `a!=b`) keeps `deg_y P = r =
2`, `deg_y Q = s = 3` -- a 5x5 elimination -- while `deg_x P = 70, deg_x Q =
105` stay at the true target scale. This is one representative corner of
the RNS family, used because it is the only corner where the *exact*
resultant is computable in this budget; it is not shown to be
representative of every `(a,b)` split of `g=36` (see `02-verdict.md`
section 2 for scope).

## 3. The first nontrivial compatibility layer (task 4)

With `H=x^35 y`, the pure pair `P=H^2, Q=beta H^3` gives (verified exactly,
check B1-B4)

    J(P,Q) = 0 identically,
    Res_y(P-p,Q-q) = (q^2 - beta^2 p^3) x^210          -- ONE monomial in x.

So the un-perturbed baseline already realizes `R_0 = q^2-beta^2p^3` exactly
(the `M=1` leading form with `c_ij=0`), but with `J≡0`: it is explicitly
*not* a candidate (mandatory control discipline, Section 4 below). Reaching
a genuine Jacobian pair means turning on `U,V`. The first nontrivial layer
is: **can any RNS-allowed perturbation move `R_0` away from `q^2-beta^2p^3`
toward a nonzero `c_ij`, without breaking `J = nonzero constant`?**

Two general facts, both verified exactly (checks C1-C4, D1-D5):

1. **"Safe" perturbations (confined to the top y-slice, `U=u(x)y^2`,
   `V=v(x)y^3`, any `u,v` of degree below the corner) leave `R_0`
   *untouched* — checked for a 5-parameter generic `u,v`, not just a single
   monomial (check C4): `R_0` stays exactly `q^2-beta^2 p^3`, no `c_ij`
   reachable at all. **And** this same confinement forces `P,Q` divisible
   by `y^2,y^3` respectively, hence `P_x(x,0)=P_y(x,0)=0` and
   `J(P,Q)(x,0)=0` identically (checks C1-C3): the whole line `y=0` is
   critical, so `(P,Q)` cannot have `J = nonzero constant`. This half is a
   clean, degree-independent argument (any `a,b,r>=2,s>=2`), not tied to
   the numeric corner.
2. **Escaping that trap requires a non-top-slice term** (a `y^0` or `y^1`
   monomial in `U`, or `y^0,y^1,y^2` in `V`) — necessary to break the
   `y^r | P`, `y^s | Q` divisibility. Every one of the 5 representative
   RNS-allowed single-monomial choices tested at this corner (checks
   D1-D5: `U` or `V`'s non-top slice, at x-degree 70, 90, 105, spanning
   both `P`- and `Q`-side, both extreme and interior x-degree) **pushes the
   resultant's own degree in x strictly above 210** and collapses the new
   leading coefficient to a monomial depending on *at most one* of `p,q`
   (`beta^2 e^3`, `beta e^3 q`, `f^2`, `-f^2 p`, `f^2 p^2`) — never the
   required mixed `p^3,q^2` pair, let alone a nonzero `c_ij` on top of it.

**Verdict of this layer: obstructed, in both directions tested.** The
branch that keeps `R_0` in Chau's shape kills `J=const`; every tested
branch that could fix `J` kills `R_0`'s shape instead. See `02-verdict.md`
for scope and what this does and does not establish.
