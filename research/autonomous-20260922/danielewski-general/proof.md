# Punctured-plane covers of every BGV Danielewski surface

22 September 2026. AUTHOR-PROOF; not independently reviewed or promoted.
This note proves an explicit construction over `C`.  It answers the existence
question in BGV Remark 25.5 for every positive exponent, but neither constructs
a map back to `A2` nor proves or refutes JC2.

The source is A. Borisov, O. Gabber and A. Vasiu,
[*On endomorphisms of affine spaces and the Jacobian problem*,
arXiv:2609.05746v1](https://arxiv.org/pdf/2609.05746v1): the surface definition
on printed p. 13 and the characteristic-zero question in Remark 25.5 on
printed p. 115. The assertion concerns that exact question and version;
broader priority is not claimed.

## The theorem

For every integer `ell>=1`, put `n=ell+1`.  There are `a in C^*` and a
polynomial etale morphism

    phi:A2_(s,t) -> Y_n={P^n W=V(V-a)}

whose image is exactly

    Y_n - {(0,a,0)}.                                    (1)

It has generic degree `2ell+1` and is not generically Galois.  Under

    x=V/a,       y=P,       z=-W/a^2,

the target is precisely

    S^2_(t-1,t^ell,C)
      = Spec C[x,y,z]/(x(x-1)+y^(ell+1)z).

Thus (1) supplies, for every `ell>=1`, a characteristic-zero etale map from
the affine plane to the surface in the question, with one-point complement.

## 1. The one-variable polynomial

Set

    F(u)=integral_0^u x^ell(x-1)^ell dx.

It has the form `u^n G(u)`, where `deg G=ell` and `G(0)!=0`.  Choose any root
`r` of `G`.  This root is nonzero.  It is simple: a repeated nonzero root of
`F` would also be a root of `F'(u)=u^ell(u-1)^ell`, hence would equal `1`,
whereas

    F(1)=(-1)^ell (ell!)^2/(2ell+1)! != 0.

In particular `r!=1`.  Put

    b=r^-1,
    p(k)=k(k-b),
    f(k)=integral_0^k p(x)^ell dx,
    a=f(b).

The homogeneity identity `f(k)=b^(2ell+1)F(k/b)` gives

    f(0)=f(1)=0,       f(b)=a!=0,       f'=p^ell.       (2)

Moreover, `f` has order `n` at `0`, and `f-a` has order `n` at `b`.
Consequently

    H(k)=f(k)(f(k)-a)/p(k)^n                            (3)

is a polynomial.  At the two cancelled points its limiting values are
nonzero.  Also `H(1)=0` is a simple zero: `p(1)!=0`, `f'(1)!=0`, and
`f(1)-a=-a!=0`.

## 2. The map and its Jacobians

Define

    k=s^n t+1,       P=s p(k),       V=f(k),
    W=s^-n H(k)=t H(k)/(k-1).                         (4)

The second expression proves that `W in C[s,t]`, because `k-1` divides
`H(k)`.  Equations (3)--(4) give

    P^n W=V(V-a).                                      (5)

Directly,

    J_(s,t)(P,k)=s^n p(k),
    J_(s,t)(P,V)=s^n p(k)f'(k)=P^n.                    (6)

The smooth surface `Y_n` carries the brackets

    {P,V}=P^n,       {P,W}=2V-a,
    {V,W}=n P^(n-1)W.                                  (7)

These follow from (5), first where `P!=0` and then everywhere by polynomial
identity.  At `P=0`, equation (5) gives `V=0` or `a`, so `2V-a!=0`.
Thus the brackets in (7) never vanish simultaneously.  Their pullbacks are
the corresponding source Jacobians, and (4) defines an etale morphism.

Equivalently, the globally symplectic form restricts on `P!=0` to
`dP wedge dV/P^n`; no assertion about an etale map in the reverse direction
is made.

## 3. Exact image

Let `(P_0,V_0,W_0)` be a point of `Y_n` with `P_0!=0`.  Some root `k_0` of
`f(k)=V_0` has `p(k_0)!=0`.  Indeed the only bad roots are `0,b`, with values
`0,a`.  If `V_0=0`, the good root `k_0=1` is available.  If `V_0=a`, the
degree-`2ell+1` polynomial `f-a` has the root `b` with multiplicity `n` and
therefore has `ell>=1` other roots; all are good.  Taking

    s=P_0/p(k_0),       t=(k_0-1)/s^n

recovers the prescribed point, including `W_0` by (5).

If `P_0=V_0=0`, take `s=0`; then `k=1` and

    W=t H(k)/(k-1)=t H'(1),

so every `W_0` occurs.  If `P_0=0,V_0=a,W_0!=0`, take `k=b` and choose
`s!=0` with `s^n=H(b)/W_0`, then put `t=(b-1)/s^n`.  This gives every such
point.

Finally `(0,a,0)` is impossible.  A preimage would have `f(k)=a` and
`s p(k)=0`.  If `s=0`, then `k=1` and `f(k)=0`.  Otherwise `p(k)=0`; the
value `a` forces `k=b`, and then `W=s^-n H(b)!=0`.  This proves (1).

## 4. Degree and failure of generic Galoisness

The identities `s=P/p(k)` and `t=(k-1)/s^n` show

    C(s,t)=C(P,k).

Since `f(T)-V` is irreducible over `C(P,V)` (it is primitive and linear in
the indeterminate `V`),

    [C(s,t):C(P,V)]=deg f=2ell+1.                       (8)

The only finite critical points of `f` are `0,b`; each has ramification
index `n=ell+1`.  Hence the local monodromy at each corresponding branch
value is one `n`-cycle and `ell` fixed points.  If (8) were Galois, every
ramification index would divide its degree.  But `ell+1` does not divide
`2ell+1=2(ell+1)-1`.  Therefore the cover is not generically Galois.

The case `ell=0` is deliberately excluded: there are no residual roots from
which to choose `r`, and the exceptional-fibre argument uses `ell>=1`.

## Scope

This is an explicit family of finite-complement etale maps `A2 -> Y_n`; the
maps are not finite because of the omitted point.  It generalizes the cubic
model (`ell=1`, generic degree three).  It does not produce a bracket-one
pair on `Y_n`, a map `Y_n -> A2`, or a polynomial Keller counterexample.
