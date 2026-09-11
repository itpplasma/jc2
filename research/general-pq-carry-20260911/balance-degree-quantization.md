# Degree quantization of every primitive higher-band balance

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

The exact leading saturation not only fixes factorization type; it quantizes the degrees of the leading normal, quotient and remainder polynomials. Consequently every higher lambda=0 band has a finite BALANCE DEGREE LADDER, and fixed high-t remainder modes cannot lead a balance.

## 1. Saturated degree equations

At every primitive pre-scalar balance, after the harmless constant shift at the sole leading resonance if needed, `balanced-leading-first-integral.md` gives

    q^3=36 G r^2,                                        (1)
    n^2=Gq.                                              (2)

Put

    g=deg G,
    e=deg r,
    j=deg q,
    m=deg n.                                             (3)

All polynomials are nonzero. Degree comparison in (1) gives

    3j=g+2e,                                             (4)

hence

    **j=(g+2e)/3.**                                      (5)

Equation (2) gives

    2m=g+j,

so using (5),

    **m=(2g+e)/3.**                                      (6)

Thus the leading degrees are determined by the single integer e.

## 2. Higher-band variable-tail bound becomes a balance bound

Keep the global square-core degrees

    deg_t H=g,
    deg_t N=s<g.

The endpoint leading normal polynomial n is an associated-graded face of N, so

    m<=s.                                                (7)

Using (6),

    e<=3s-2g.                                            (8)

Put

    **h=3s-2g.**                                         (9)

Therefore

    **0<=e<=h.**                                         (10)

This is important: even if the full remainder R contains fixed constant-coefficient modes of degrees beta,2beta,... above h, NONE of them can be the leading polynomial r of a primitive balance. Every balance is led entirely inside the low variable-tail degree range.

This conclusion follows from saturation and degrees; it does not assume the higher-row coefficient recursion.

## 3. Congruence gives a finite degree ladder

Equation (4) requires

    g+2e ==0 mod 3.

Equivalently

    **e==g mod 3.**                                      (11)

But from (9),

    h=3s-2g==g mod 3.                                    (12)

Thus every allowed e has the form

    **e=h-3k**                                           (13)

for one integer

    **0<=k<=floor(h/3).**                                (14)

Substitute (13) into (5)-(6):

    **deg n=s-k,**                                       (15)
    **deg q=2s-g-2k,**                                   (16)
    **deg r=h-3k.**                                      (17)

This is the universal higher-band BALANCE DEGREE LADDER.

For fixed `(g,s)`, there are exactly

    floor(h/3)+1                                         (18)

possible leading degree types, irrespective of how many fixed beta-step modes occur in the full remainder.

## 4. Beta5,s14 collapse

For

    g=20,
    s=14,

one has

    h=3*14-40=2.

Therefore (14) allows only

    k=0.

Every primitive balance has exactly

    **deg r=2,
      deg n=14,
      deg q=8.**                                         (19)

Consequences:

1. the previously contemplated balance `a=15,rho=5` cannot be led by the fixed `t^5` mode, because a degree-five leading r contradicts (19); if a balance exists at that x-order its first nonconstant coefficient must still have degree two;
2. all remaining beta5 balances `a=6,9,12,18` (with `a=3` already closed) lie on the SAME quadratic-defect/cubic-core model;
3. the UFD parametrization simplifies universally to

       G=r T^3,
       q=gamma r T,
       n=(gamma^2/6) r T^2,
       deg r=2, deg T=6,

   because `deg r<3`.

Thus beta5 higher-band balance casework no longer has separate remainder-degree branches.

## 5. Beta7,s15 collapse

For

    g=21,
    s=15,

one has

    h=45-42=3.

Equations (13)-(17) leave exactly two degree types:

### k=0

    deg r=3,
    deg n=15,
    deg q=9.                                             (20)

### k=1

    deg r=0,
    deg n=14,
    deg q=7.                                             (21)

So the next beta7 higher band is a two-type problem at the leading balance level, not an arbitrary degree-four tail problem.

## 6. General consequence for the research game

After first-intermediate closure, a higher band with `h=3s-2g` should NOT be split by all possible fixed remainder degrees. Its primitive balance frontier has only the finite ladder (13)-(17).

A universal proof can therefore proceed by the ladder index k, while tuple-specific computation should only be used to discriminate which k-values reveal distinct mechanisms.

The falsified higher-row recursion does not affect this theorem: no j>=2 coefficient integration is used.

## 7. Scope

This theorem classifies primitive PRE-SCALAR BALANCE degrees. It does not apply directly to `c_*>1` branches carrying extra positive Magnus columns, and it does not by itself rule out any k on the ladder.

The next target is to combine the finite k-ladder with the twisted-cubic UFD parametrization, odd-balance ramification parity and the two-ended support polytope.
