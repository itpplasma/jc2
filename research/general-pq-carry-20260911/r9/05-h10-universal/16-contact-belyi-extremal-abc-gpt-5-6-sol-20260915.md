# R9-05: every positive source contact is an extremal three-branch Belyi map

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF.** This is a classification invariant of the exact contact face; it is not yet an exclusion of marked completions.

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## 1. Exact contact input

Use the complete contact theorem of `r7-h9-contact-divisor-cut-astra-20260915.md`.  Thus

    H=delta^epsilon t^i f(X),
    K=delta^(1-epsilon) t^j g(X),
    X=delta^b t^a,                                        (1)

with `epsilon in {0,1}`, `f(0)g(0)!=0`, `f,g in C[X]`, and

    nD X f' g - mD X f g' + c0 f g = C,                 (2)

where `C!=0` and

    c0=epsilon*j-(1-epsilon)*i.                           (3)

Every nonzero root of `f` or `g` is simple and the two root sets are disjoint.

It is enough to write the proof for `epsilon=1`; the other orientation is obtained by interchanging `(H,m,f,i)` and `(K,n,g,j)` and reversing signs where appropriate.

For `epsilon=1`, contact arithmetic gives

    b | n,
    j=nD/b,
    r:=deg f=(mE-1)/b,
    s:=deg g=nE/b.                                        (4)

Put

    c=n/b in Z_(>0).                                      (5)

Then

    n*r+c=m*s=:N1.                                        (6)

## 2. Strip off the common power D

Define

    A0=X^c f(X)^n,
    B0=g(X)^m.                                             (7)

Equation (2), divided by `D`, becomes

    X f'g-(m/n)X f g'+(1/b)fg=C/(nD),                    (8)

and a direct logarithmic derivative gives

    d/dX log(A0/B0)= C0/(X f g),                          (9)

for one nonzero scalar `C0`.

Equivalently

    A0' B0-A0 B0' = C0 X^(c-1) f^(n-1) g^(m-1).          (10)

The original contact ratio is

    H^(nD)/K^(mD)=(A0/B0)^D.                              (11)

Thus `D` is pure power content; the essential rational map already occurs at the coprime exponents `(m,n)`.

## 3. The third branch value and exact degree drop

Let

    lambda=lc(A0)/lc(B0) in C*.                           (12)

Both `A0,B0` have degree `N1`.  From (9),

    (A0/B0)'/(A0/B0) = O(X^(-r-s-1))                     (13)

at infinity.  Therefore

    A0-lambda B0                                          (14)

has degree exactly

    N1-r-s.                                               (15)

To see exactness rather than only an upper bound, (9) has leading coefficient `C0/(lc(f)lc(g))` at order `X^(-r-s-1)`, which is nonzero.  Integration at infinity gives a nonzero coefficient at order `X^(-(r+s))` in `A0/B0-lambda`.

Write

    H0=A0-lambda B0.                                      (16)

At a root of `H0`, neither `A0` nor `B0` vanishes.  If the root were multiple, `(A0/B0)'` would vanish there, contradicting (9).  Hence `H0` is squarefree and is coprime to `X f g`.

## 4. Extremal Mason-Stothers equality

We have the pairwise coprime polynomial equation

    X^c f^n - lambda g^m = H0,                            (17)

with

    deg H0=N1-r-s.                                        (18)

The radical of the product of its three terms has degree

    deg rad(X^c f^n g^m H0)
      =1+r+s+(N1-r-s)
      =N1+1.                                              (19)

Thus polynomial Mason-Stothers is attained with equality:

    max(deg A0,deg B0,deg H0)
      =N1
      =deg rad(A0 B0 H0)-1.                               (20)

This is not a dimension count; it is an exact consequence of the sourced contact identity.

## 5. Belyi passport

Let

    R(X)=A0/B0.                                           (21)

Equation (9) shows every critical point of `R` lies among

- `X=0`,
- the `r` simple roots of `f`,
- the `s` simple roots of `g`,
- `X=infinity`.

Their ramification indices are respectively

    c,
    n  at each root of f,
    m  at each root of g,
    r+s at infinity.                                      (22)

The corresponding values are

    0, 0, infinity, lambda.                               (23)

All other points over `lambda` are simple; their number is `N1-r-s`.  Riemann-Hurwitz is saturated exactly:

    (c-1)+r(n-1)+s(m-1)+(r+s-1)
      =2N1-2.                                             (24)

Hence there are no hidden critical points.  The terminal contact is therefore a genus-zero three-branch cover with passport

    over 0:        [c, n^r],
    over infinity: [m^s],
    over lambda:   [r+s, 1^(N1-r-s)].                    (25)

The opposite orientation has the symmetric passport with `(m,n)` and the special order-zero block interchanged.

## 6. Restore D

For the literal ratio in (11),

    A0^D-lambda^D B0^D
      =prod_(zeta^D=1) (A0-zeta*lambda B0).               (26)

Only the `zeta=1` factor has the degree drop (15); every other factor has full degree `N1`.  Thus the contact's effective index `D` introduces no new essential branch geometry: it composes the extremal map (21) with the power map `z -> z^D`.

This explains why `D<=p` and nonprimitive effective-root content can be retained without creating a new local family.

## 7. What this does and does not solve

The theorem rigidifies the terminal H9 contact enormously: its angular data are not arbitrary polynomials satisfying one ODE but an extremal `abc`/Belyi object with the exact passport (25).

It does **not** yet imply the whole marked pair factors rationally through `(H,K)`, and it does not by itself contradict the opposite endpoint.  Explicit contact families show such Belyi maps genuinely exist.

The next valid global attack must therefore force one of:

1. the transported opposite-end/source marking is incompatible with passport (25);
2. the distinguished algebraic inverse branch selected by the contact valuation has degree one (giving the forbidden rational whole factorization);
3. the finite reconstruction equations force the inverse branch to acquire a forbidden pole/ramification at the opposite endpoint.

No local coefficient enumeration can replace one of these global steps.

## 8. Persistence decision

**FOLLOW THROUGH.**  Push the passport through the actual translated two-endpoint data.  In particular, the full ratio `F^n/G^m` has finite nonzero limits at both translated endpoints, whereas the contact inverse angular coordinate is a branch of the fixed three-branch map (21).  The next calculation is the valuation/monodromy of that distinguished branch at both endpoints, retaining the H6 deck character.
