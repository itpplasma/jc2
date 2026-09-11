# Endpoint-order resonances for nonprimitive common roots

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This extends the primitive endpoint-order trichotomy to a maximal nonprimitive endpoint root

    G=J^e,

with J not a proper power. Nonprimitivity does not restore an arbitrary order search. It replaces the two primitive impossibilities by finite arithmetic power-resonance sets controlled by `gcd(delta,e)`.

## 1. Setup

Keep the 2:3 signed-strip square-core endpoint equations whenever the normalized positive Magnus part has reached the square-core form. Put

    delta=d*(beta-alpha),
    a=ord_x Rhat,
    rho=ord_x Nhat,

and write

    Hhat=G+...,
    G=J^e,                                               (1)

where `e>=1` is maximal and J is monic and not a proper power. Let

    g=deg G,
    delta0=delta/gcd(delta,e).                           (2)

At a leading square order with `2rho<a`, write

    Nhat=x^rho n+...,
    Qhat=x^(2rho)q+...,

so

    n^2=Gq.                                               (3)

The scalar bracket occurs at x-order `5delta`.

## 2. Unique N,Q resonance

Assume the N,Q bracket is uniquely leading below scalar order. Its coefficient vanishes only if

    delta*n'/n=(2delta-rho)*G'/G.                        (4)

Integrating and using (1),

    n^delta=C G^(2delta-rho)
           =C J^(e(2delta-rho)).                         (5)

Because J is not a proper power, the gcd of its irreducible multiplicities is one. Equation (5) has a polynomial solution n only if

    delta | e(2delta-rho),

or equivalently

    **delta0 | rho.**                                    (6)

Moreover (5) gives the exact degree

    deg n=g*(2delta-rho)/delta.                          (7)

Since `deg n<g`, one must have

    rho>delta.                                           (8)

From (3),

    deg q=2 deg n-g
         =g*(3delta-2rho)/delta >=0,                     (9)

so

    rho<=3delta/2.                                       (10)

Therefore a unique N,Q cancellation is possible only at the finite arithmetic set

    **delta < rho <= 3delta/2,
      delta0 | rho.**                                    (NQ-RES)

At such an order its leading polynomials are forced onto the exact power relation (5).

For a primitive root e=1, `delta0=delta`, and there is no multiple of delta strictly between delta and 3delta/2. This recovers the primitive impossibility.

## 3. Unique H,R resonance

Assume instead that the H,R bracket is uniquely leading below scalar order. Its coefficient is

    -delta G r' +(4delta-a)G'r=0.                        (11)

For `a<4delta`, integration gives

    r^delta=C G^(4delta-a)
           =C J^(e(4delta-a)).                           (12)

Polynomiality requires

    delta | e(4delta-a),

or equivalently

    **delta0 | a.**                                      (13)

The exact degree is

    deg r=g*(4delta-a)/delta.                            (14)

Since the Euclidean remainder has `deg r<g`, (14) forces

    a>3delta.                                            (15)

Thus the only nonconstant unique-H,R resonances are

    **3delta<a<4delta,
      delta0|a.**                                        (HR-RES)

At

    a=4delta

one recovers the separate constant-tail resonance `r in C*`.

For primitive e=1 there is again no multiple of delta strictly between 3delta and 4delta, recovering the primitive theorem.

## 4. General sub-scalar endpoint classification

Assume

    a<5delta.                                             (16)

Compare the N,Q order `3rho` with the H,R order `a`.

Every survivor belongs to exactly one of the following endpoint types:

1. **balance**

       a=3rho;

2. **N,Q power resonance** `NQ-RES`, with (5);
3. **H,R power resonance** `HR-RES`, with (12);
4. **constant-tail resonance**

       a=4delta, r in C*.

There is no continuous family of endpoint orders outside these types.

## 5. Delayed orders remain finite

Now assume

    a>=5delta.                                            (17)

If `2rho>=a`, the square equation makes Q begin too late for the N,Q bracket to contribute at scalar order. For `a>5delta` neither bracket can supply order `5delta`; for `a=5delta` the H,R scalar coefficient is `-delta(Gr)'`, which cannot be a nonzero constant because `deg G>=2`. Thus

    2rho<a.                                               (18)

The N,Q bracket begins at `3rho`.

- If `3rho<5delta`, its coefficient must vanish. Section 2 shows that this is possible only at one of the finite N,Q power-resonance orders `NQ-RES`.
- If `3rho=5delta`, the N,Q bracket itself can carry the scalar.
- If `3rho>5delta`, no bracket supplies the scalar order.

Therefore every delayed nonprimitive branch has

    **rho in { m*delta0 : delta<m*delta0<=3delta/2 }
       union {5delta/3 if integral}.**                   (19)

This is a finite set determined arithmetically by `(delta,e)`.

For e=1 the first set is empty and (19) reduces to the primitive delayed theorem `3rho=5delta`.

## 6. Interaction with the nonprimitive positive-mode lattice

`nonprimitive-endpoint-mode-lattice.md` gives a second independent arithmetic parameter

    d0=d/gcd(d,e),

which controls the positive Magnus indices `d0|r_index`. The present theorem uses instead

    delta0=delta/gcd(delta,e),

which controls endpoint-order power resonances.

Thus a nonprimitive endpoint is governed by two finite lattices:

1. a finite positive-mode lattice indexed by `gcd(d,e)`;
2. a finite endpoint-order resonance lattice indexed by `gcd(d*(beta-alpha),e)`.

This replaces the former undifferentiated `G=J^e` branch by a finite arithmetic stratification.

## 7. Scope

The theorem does not assert that every arithmetic resonance is realized by a full branch. It classifies the only orders at which the one-end leading equations can avoid the primitive contradiction. Full hatted recursion, opposite-end proper-power data and global polynomial descent remain to be imposed.

The next valid universal target is to show that simultaneous membership in the mode lattice and order-resonance lattice forces either a further common power (contradicting maximality of e / minimality) or vanishing of all extra modes.
