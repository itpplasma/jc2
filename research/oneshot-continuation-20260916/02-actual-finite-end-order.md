# Actual finite-end ramification is a transverse-jet invariant

Date: 2026-09-16. This corrects the informal proposed identification between maximal weight divisibility and finite-end unramifiedness. Neither a proof of JC2 nor exclusion of the entire producer is claimed.

Let n>=2 and use the rational Poisson field C(q,w) with {q,w}=q^n. Suppose {F,G}=1. Work on a formal generic-F branch, with parameter u=F, after an algebraic coefficient extension on which d/du is defined. Assume its uniformizer t has been normalized so that

    q=t^(-a), w=W(t,u), a>=1, F(t^(-a),W)=u.

Derivatives W_u below hold t fixed. This is a local statement for such normalized branches, not an assertion that every missing point has this q-pole form.

## Theorem

If G has a finite value G_0(u) at t=0 and

    G(t^(-a),W(t,u))-G_0(u)=c(u)t^e+..., c!=0, e>=1,

then

    G_t=a*t^(a(n-1)-1)*W_u,
    e=a(n-1)+ord_t(W_u)
     =a(n-1)-ord_t(F_w(t^(-a),W)).                 (1)

PROOF. The bracket identity is equivalent to

    dF wedge dG=q^(-n)dq wedge dw.

In the coordinates (t,u), the left hand side is -G_t dt wedge du. The right hand side is -a*t^(a(n-1)-1)*W_u dt wedge du. This gives the first identity. In characteristic zero ord_t(G_t)=e-1. Differentiating F(t^(-a),W)=u at fixed t gives F_w W_u=1, proving the other two identities. QED.

Thus the finite-end ramification index depends on the transverse u-jet of the ACTUAL generic fibre. The ratio of top weights alone has not computed this jet.

## Exact falsifier to the proposed top-weight identification

For arbitrary integers b,m>=1 set

    F=q^b*w,
    G=F^m+q^(-(b+n-1))/(b+n-1).                   (2)

These are rational functions and {F,G}=1 exactly. Their top weights for wt(q)=1, wt(w)=0 are b and mb, so one divides the other and the reduced top-weight pair is (1,m).

On the generic F=u branch q=1/t, w=u*t^b,

    G=u^m+t^(b+n-1)/(b+n-1).

The missing point t=0 has finite G-value u^m but ramification index

    e=b+n-1>=2.                                  (3)

This proves that top-weight divisibility, even together with the exact local symplectic equation, does NOT imply finite-end unramifiedness. In particular the previously suggested equivalence between e>1 and both reduced top weights being >1 was unjustified.

There is no polynomial counterexample here: the negative-weight coefficient 1/(b+n-1) in (2) is not divisible by T=w(w-1), so G is not in B_n. The example deliberately identifies the unproved missing use of simultaneous global regularity. It does NOT disprove the division assertion for actual F,G in B_n.

## What the top equation really proves

If actual polynomial F,G have maximal weights b,d>0, their top coefficients satisfy

    b H K'-d H' K=0.

Writing g=gcd(b,d), factorization in C[w] gives

    H=alpha R^(b/g), K=beta R^(d/g).

This controls the common-power leading terms. It neither identifies a particular missing point of the generic F-fibre nor computes ord_t(W_u) there. A proof of b|d or d|b would still provide legal triangular target descent and exclude the producer, but no such proof is supplied by (1).

## Relation to the attached original-plane result

The attached other-agent packet characterizes finite affine polar principal parts of rational primitives and explicitly leaves finite-valued missing-point ramification unresolved. Equation (1) concerns the latter invariant. Identifying these two defects requires additional global mathematics; calling both 'boundary data' is not a proof of a bridge.

Exact symbolic checks passed for (2)-(3) for n=2,...,5 and b,m=1,...,4. The direct differential calculation proves the arbitrary-integer statements.
