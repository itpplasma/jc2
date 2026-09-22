# The secant control has no polynomial source primitive

22 September 2026. Astra Max, `backward_collision_inverse_max`.
Status: **AUTHOR-PROOF**, independent review pending. This continuation does
not modify the frozen `proof.md` or `exact_oracle.py`. Its source is the
control in that proof, based on
`4bf6992e6c5577dfd34301ce336bffeda775a045`.

## Exact conclusion

Retain the original polynomial source coordinates `(u,Y)`, with
`X=u+Y^2`, and

    U={u(u^2-1)!=0},
    h(u)=u^2+u^(-2)+u^2/(u^2-1)^2,
    tau(u,Y)=(1/u, -u^2 Y+(1+u^2)h(u)),
    G(u)=u^3/3+u-u^(-1)-u^(-3)/3-u/(u^2-1).

The original control satisfies

    tau*(-Y du)-(-Y du)=dG.

**Theorem.** There is no `H in C[u,Y]=C[X,Y]` such that

    H-tau*H=G.                                     (1)

The same holds with a nonzero constant multiple of `G`, with the opposite
sign, or with equality of differentials in place of equality in (1).
There is no restriction on the degree of `H`.

For the last assertion, a function with zero differential on the connected
smooth `U` is constant. Both `G` and `H-tau*H` are anti-invariant under
`tau`, so their constant difference must be zero. Rescaling `H` handles
the nonzero constant and sign.

## 1. A local leading-coefficient lemma

Let `s` be a formal parameter and let an involution act by

    tau(s)=-s,
    tau(Z)=C(s)-Z,

where `C(s)` is even and has expansion

    C(s)=a s^(-2)+O(1),  a!=0.

Suppose

    K(s,Z)=sum_(j=0)^m k_j(s) Z^j,
    k_j(s) in C[[s]],  k_m!=0,

and `K-tau*K` is a function of `s` alone with pole order at most one.
Then

    ord_s(k_m)>=m.                                 (2)

Proof. For each nonzero coefficient let `v_j=ord_s(k_j)` and put

    r=min_j(v_j-2j).

After substituting `Z=T/s^2`, the leading coefficient in `s` is a
nonzero polynomial `K_0(T)` of degree at most `m`. It is divisible by

    T^k,  k=ceil(-r/2),                            (3)

when `r<0`, because every coefficient has `v_j>=0`.

If `r<-m`, then `m>=1` and `r<=-2`. The scalar right side has no term of
order `r`. The coefficient of that order in the transformed polynomial
is `(-1)^r K_0(a-T)`: a term with `v_j-2j=r` has
`(-1)^(v_j)=(-1)^r`, and the lower terms in `C(s)` do not contribute at
this order. Consequently

    K_0(T)=(-1)^r K_0(a-T).

Together with (3), this makes `K_0` divisible by both `T^k` and
`(a-T)^k`. Since `a!=0`, these factors are coprime. Therefore

    m>=deg K_0>=2k>=-r>m,

a contradiction. Thus `r>=-m`, and
`v_m-2m>=r>=-m`, which proves (2). QED.

The bound is sharp. For `C(s)=a/s^2`, the regular polynomials `sZ` and
`s^2 Z^2-aZ` have respective coboundaries `a/s` and zero. Their top
coefficients have valuations one and two. Thus (2) does not incorrectly
impose twice the degree or discard cancellation between powers of `Z`.

## 2. Two finite source divisors force the top coefficient to be even

Suppose (1) holds and let `m=deg_Y H>0`, with leading coefficient
`f_m(u) in C[u]`. Comparing coefficients of `Y^m` gives

    f_m(u)=(-1)^m u^(2m) f_m(1/u).                 (4)

Since the left side is polynomial, (4) implies

    deg_u f_m<=2m.                                 (5)

Apply the local lemma at each of the actual finite source divisors
`u=epsilon`, for `epsilon=1,-1`. Use

    s=u-1/u,  t=u+1/u,  Z=uY.

The derivative `ds/du` equals two at either divisor, so `s` is a local
parameter there, and multiplication by `u` is a unit change in `Y`.
The involution acts exactly by

    tau(s)=-s,
    tau(Z)=t h(u)-Z.

Moreover

    t^2=s^2+4,
    h(u)=s^2+2+s^(-2),
    G(u)=s^3/3+2s-s^(-1).

On the branch centered at `u=epsilon`, `t=2epsilon+O(s^2)`. Thus the
reflection coefficient is even, with

    t h(u)=2epsilon s^(-2)+O(1),

and the scalar coboundary has a simple pole. All coefficients of
`H(u(s),Z/u(s))` are regular formal power series. The local lemma yields

    ord_(u=1) f_m>=m,
    ord_(u=-1) f_m>=m.                             (6)

Combining (5)-(6), every positive-degree polynomial solution of (1)
would necessarily have

    f_m(u)=c (u^2-1)^m,  c!=0.                    (7)

In particular its leading coefficient in `Y` is even in `u`.

## 3. Parity gives the contradiction for every degree

Let `rho(u,Y)=(-u,Y)`. Because `h` and `(1+u^2)h` are even, `rho`
commutes with `tau`. The displayed `G` is odd under `rho`. Therefore any
polynomial solution `H` of (1) would give another polynomial solution

    H_odd=(H-rho*H)/2,

all of whose coefficients in `Y` are odd polynomials in `u`.

If `H_odd` has positive degree in `Y`, its nonzero leading coefficient
must be even by (7) and odd by construction. This is impossible.
If it has degree zero, then it is a polynomial in `u` alone. Its
coboundary has poles only at `u=0` or infinity, whereas `G` has a
nonzero simple pole at each of `u=1,-1`. This too is impossible. The
theorem follows. QED.

## 4. The genuine source invariant exposed by the control

Write `A=C[U]` and embed the original source ring `S=C[u,Y]` in `A`
through the first projection. The anti-invariant vector space is

    A^-={a in A : tau*a=-a}.

The theorem says the class of `G` is nonzero in the **vector-space**
quotient

    A^- / {H-tau*H : H in S}.                      (8)

This is not an ideal quotient or a claim about a quotient coordinate
ring. Rational anti-invariance alone gives the solution `H=G/2` in
`A`; the actual whole-plane polynomial subring in (8) prevents that
solution. Likewise, the exact differential `dG` alone does not remove
this obstruction.

For an actual polynomial Keller pair, put `lambda=-Y du` and use a
polynomial primitive of the closed polynomial one-form

    kappa lambda-P dQ=dH.

On an actual collision relation where `P,Q` agree, pullback gives

    kappa(tau*lambda-lambda)=d(tau*H-H).

Thus an actual polynomial pair forces the corresponding primitive class
in (8) to vanish. The sign convention is immaterial by the theorem.
In particular, **no** polynomial pair with nonzero constant Jacobian can
have both components invariant under this `tau`: even containing all
pairs of `D` in its collision relation would already force the impossible
polynomial coboundary. Equality with the full relation is unnecessary
for this exclusion.
The frozen secant control fails this necessary source condition in all
polynomial degrees. It therefore cannot serve as a control against an
argument that genuinely uses the polynomial source primitive.

A remaining possible proof route would have to use this vanishing,
together with the actual global polynomial pair, to obstruct a
surjective collision-secant map. No such implication is proved here.
This continuation identifies a source-global invariant that separates
the control; it does not produce an injective line or recover `X,Y`
from `P,Q` for an unrestricted Keller pair.

## Verification and scope

Exact rational-function checks in the project's SymPy environment
verified the signed-coordinate identities, both involutions and their
commutation, the two double poles, and the two sharp local-lemma
controls. The proof above is degree-independent and does not rely on a
bounded coefficient search. The original frozen proof and oracle were
left unchanged. No authority files, Git state, or external services
were changed.
