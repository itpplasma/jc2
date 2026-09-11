# Universal endpoint-order trichotomy in the primitive lambda=0 square core

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This abstracts the endpoint-order mechanism of `primitive-zero-lambda-beta5-s14-endpoint-orders.md`. It is not a continuation of the falsified higher-row recursion. Instead it proves, uniformly in `alpha,beta,d` and the square-core degree band, that every signed-strip leading order is either a bracket-balance order, one single constant-tail resonance, or a scalar-order resonance. In particular it removes the entire delayed beta5,s14 branch `a>=20`.

## 1. Setup

Keep a primitive 2:3 lambda=0 square-core branch

    p=2d, q=3d,
    g=beta*d,
    Delta=beta-alpha>0,

with

    A=H^2+N,
    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,

and `deg_t N=s<g`, `deg_t R<g`.

Put

    delta=d*Delta,
    x=z^beta,
    w=z^Delta*t,

and use the actual signed-strip hatted data

    Hhat=x^delta H,
    Nhat=x^(2delta) N,
    Qhat=x^(3delta) Q,
    Rhat=x^(4delta) R.

Original polynomial descent and monic division give polynomial hatted data. At the primitive endpoint

    Hhat(0,w)=G(w),

where `G` is monic, primitive (not a proper power), and `deg G=g`.

Assume `Rhat` is nonzero and write

    a=ord_x Rhat,
    rho=ord_x Nhat,

with leading remainder coefficient

    Rhat=x^a r(w)+higher x-order,
    r!=0,
    deg r<g.

The hatted scalar-bracket equation has right side of x-order

    **5delta.**

Thus every bracket coefficient strictly below order `5delta` must vanish.

For leading terms `x^A f(w)`, `x^B h(w)`, the weighted bracket coefficient is

    A f h' - B f' h.

## 2. The unique N,Q leading bracket is universally impossible

Suppose first

    2rho<a.

Then the leading square equation gives

    Nhat=x^rho n(w)+...,
    Qhat=x^(2rho) q(w)+...,
    **n^2=G q.**

If also

    3rho<a

and `3rho<5delta`, the N,Q bracket is uniquely leading below scalar order. Its coefficient is

    (rho-2delta)n q' +(3delta-2rho)n' q=0.              (1)

Substitute `q=n^2/G` and divide in the function field. Equation (1) becomes

    delta*n'/n=(2delta-rho)*G'/G.                       (2)

Because `3rho<5delta`, one has `rho<2delta`, so the exponent on the right is positive. Integrating (2),

    **n^delta=c G^(2delta-rho)**                         (3)

for `c in C*`.

Let

    e=gcd(delta,rho)=gcd(delta,2delta-rho).

Unique factorization in `C[w]` applied to (3) shows that every irreducible multiplicity of `G` is divisible by `delta/e`. Since `G` is primitive,

    delta/e=1,

hence

    delta | rho.                                         (4)

But `0<rho<5delta/3`, so the only positive possibility is

    rho=delta.

Then (2) gives `n'/n=G'/G`, hence `n` is a nonzero constant multiple of `G`. This contradicts

    deg n<=deg_t N=s<g=deg G.

Therefore:

**a uniquely leading sub-scalar N,Q bracket never occurs.**

This replaces the tuple-specific beta5 checks `rho=5,6` by one UFD/primitivity theorem.

## 3. The unique H,R leading bracket has one exceptional resonance

The H,R leading coefficient at order `a` is

    -delta G r' +(4delta-a)G' r.                        (5)

Suppose it must vanish below scalar order.

If `a>4delta`, equation (5) says

    d/dw [r^delta G^(a-4delta)]=0,

impossible because both factors are nonzero polynomials and `a-4delta>0`.

If `a=4delta`, equation (5) reduces to

    r'=0.

Thus the only cancellation at this order is

    **a=4delta and r in C*.**                            (6)

If `a<4delta` and `r` is nonconstant, (5) gives

    r^delta=c G^(4delta-a).                              (7)

Let `e=gcd(delta,a)`. As in Section 2, primitivity of `G` forces `delta/e=1`, hence `delta|a`. Therefore

    a=m delta,  m in {1,2,3}.

Equation (7) then gives

    r=c_0 G^(4-m),

which has degree at least `g`, contradicting `deg r<g`.

A constant `r` with `a<4delta` also makes (5) a nonzero multiple of `G'`.

Hence (6) is the **only** unique-H,R cancellation below scalar order.

## 4. Universal sub-scalar trichotomy

Assume

    a<5delta.

If `2rho>=a`, the N,Q bracket starts strictly after the H,R order, so Section 3 forces the exceptional case (6).

If `2rho<a`, the leading square relation `n^2=Gq` holds. Section 2 excludes `3rho<a`; Section 3 excludes `a<3rho` except for (6). Therefore every nonexceptional survivor satisfies

    **a=3rho.**                                          (8)

At a balance order the exact leading equation is

    **(rho-2delta)n q' +(3delta-2rho)n' q
      +2delta G r' -2(4delta-3rho)G' r=0,**              (9)

with

    n^2=Gq.                                               (10)

Thus all sub-scalar endpoint orders are reduced universally to:

1. balance orders `a=3rho<5delta`, with equations (9)-(10); or
2. the single exceptional resonance `a=4delta` with constant leading `r`.

No coefficient recursion beyond the leading signed-strip data is used.

## 5. Delayed orders are possible only at one scalar resonance

Now assume

    a>=5delta.

We first rule out `2rho>=a`. If `2rho>a`, the square equation forces `ord_x Qhat=a` in order to cancel the leading R term. Then the N,Q bracket starts at order at least `rho+a>a>=5delta`, so it cannot supply the scalar term. If `a>5delta`, neither bracket reaches scalar order, contradiction. If `a=5delta`, the H,R scalar coefficient is

    -delta(Gr)',

which cannot be a nonzero constant because `deg G=g>=2` and `r!=0`. The case `2rho=a` is no better: the N,Q bracket begins at order at least `rho+a>5delta` and the same H,R conclusion applies when `a=5delta`.

Hence every delayed survivor has

    2rho<a,

so `Qhat` starts at order `2rho` and the N,Q bracket starts at order `3rho`.

If `3rho<5delta`, it is a uniquely leading sub-scalar N,Q bracket, impossible by Section 2. If `3rho>5delta`, no bracket contributes at scalar order when `a>5delta`; for `a=5delta`, H,R alone would have to give the scalar and was just excluded. Therefore necessarily

    **3rho=5delta.**                                     (11)

Consequently:

**Delayed-order theorem.** A branch with `a>=5delta` can exist only if

    3 | delta,

and then its first normal order is forced to the single value

    rho=5delta/3.                                        (12)

In particular, whenever `3` does not divide `d(beta-alpha)`, **the entire delayed remainder branch is empty.**

## 6. Consequences for the recorded minimal-degree tuples

For the eight recorded `(72,108)` tuples, `delta=d(beta-alpha)` is

    (1,2,24,36): 12,
    (1,3,18,27): 18,
    (1,5,12,18): 24,
    (1,8,8,12): 28,
    (1,11,6,9): 30,
    (2,7,8,12): 20,
    (4,5,8,12): 4,
    (5,7,6,9): 6.

Thus the delayed branch is excluded outright at

    (1,8,8,12),
    (2,7,8,12),
    (4,5,8,12),

and at every other recorded tuple it has only the single possible normal order `rho=5delta/3`.

For the current beta5,s14 frontier, `delta=4`. Therefore:

- every nonexceptional sub-scalar survivor has `a=3rho`, reproducing the finite balance orders of the beta5 note;
- the only unique-H,R resonance is `a=16` with constant leading remainder coefficient;
- **the formerly open delayed case `a>=20` is impossible.**

This is a genuine mathematical deletion of one entire beta5 frontier branch, not a further coefficient row.

## 7. Relation to the falsified higher-row recursion

The game control `250cb5a` correctly records that continuing the beta5 coefficient recursion through `j=2,j=3,...` does not produce a uniform integrable ladder: a Wronskian remains and `r0` survives.

The present theorem does not repair or assume that recursion. It changes mechanism completely: it works in the endpoint valuation/UFD layer and uses only the leading square identity, the scalar-bracket order, and primitivity of `G`.

## 8. Non-claims and next universal target

This theorem does not solve the balance equations (9)-(10), the exceptional `a=4delta` next jet, primitive `lambda!=0`, or nonprimitive endpoints. It does not assert that the scalar resonance (11) actually exists when `3|delta`.

The next universal target is therefore sharply defined:

> combine (9)-(10) with the marked factor of `G` and the opposite endpoint to exclude all balance orders at once, and analyze the single constant-tail resonance `a=4delta` by its next nonconstant jet.

That target is finite in endpoint type and uniform in the degree parameters; it avoids returning to an unbounded higher-row campaign.
