# Exact all-c theorem behind the massive truncated survivors

11 September 2026. AUTHOR PROOF; independent review pending. This note explains
the two modular records in `massive-survivor-report.md` by an exact
characteristic-zero identity. It is a control theorem, not a Keller pair and
not a new JC2 exclusion.

## Statement

Let `c` be an arbitrary element of a characteristic-zero field and put

    L=t^2+c,
    D=t L=t^3+c t,
    E=0,
    A=D^6+L D.

Retain only the normalized Magnus coefficients

    a_9=1,
    a_4=-9c/16,
    a_-4=1/16,

and put

    S=A^(3/2)-(9c/16)A^(2/3)+(1/16)A^(-2/3),

using the formal branches at infinity. Then

    [t^-1]S=...=[t^-24]S=0,
    [t^-25]S=-7/384.                                    (1)

In particular the first nonzero negative coefficient is independent of `c`.
The massive modular records at c=525 and c=606 modulo 1009 are reductions of
this exact one-parameter truncated-tail family; they are not isolated modular
phenomena and are not full scalar survivors.

## Proof

Since D=tL,

    A=D^6(1+x),        x=L/D^5=t^-5 L^-4.                (2)

Hence

    S=t^9 L^9(1+x)^(3/2)
      -(9c/16)t^4 L^4(1+x)^(2/3)
      +(1/16)t^-4 L^-4(1+x)^(-2/3).                     (3)

We only need the finitely many binomial terms that can reach order 25.

The order-one contribution comes from j=2 in the first column and j=1 in the
second column. Since

    binom(3/2,2)=3/8,       binom(2/3,1)=2/3,

these terms have negative parts

    (3/8)t^-1 L  -> (3c/8)t^-1,
    -(9c/16)(2/3)t^-1 = -(3c/8)t^-1,                    (4)

so they cancel.

The next entire rational block consists of j=3 in A^(3/2), j=2 in A^(2/3),
and j=0 in A^(-2/3). Using

    binom(3/2,3)=-1/16,       binom(2/3,2)=-1/9,

its sum is exactly

    -(1/16)t^-6 L^-3
      +(c/16)t^-6 L^-4
      +(1/16)t^-4 L^-4

    =(1/16)t^-6 L^-4(-L+c+t^2)=0,                       (5)

because L=t^2+c. Thus every Laurent coefficient contributed by this whole
block vanishes identically, not merely the finitely many rows searched on the
cluster.

Nothing else can enter before order 25. At order 25 there are exactly two
leading contributions: j=4 in A^(3/2), with

    binom(3/2,4)=3/128,

and j=1 in A^(-2/3), with coefficient

    (1/16)binom(-2/3,1)=-1/24.

Indeed

    t^9 L^9 x^4=t^-11 L^-7=t^-25+O(t^-27),
    t^-4 L^-4 x=t^-9 L^-8=t^-25+O(t^-27),               (6)

whereas the next term from the middle column begins at order 27. Therefore

    [t^-25]S=3/128-1/24=-7/384,                          (7)

proving (1).

## Interpretation

This theorem explains why a bounded tail search can report exact consistency
without producing a scalar survivor. The cancellation has three layers:

1. the first negative row cancels between two Magnus columns;
2. the following infinite Laurent block cancels because of the composition
   relation D=tL and the affine identity L=t^2+c;
3. a universal binomial mismatch survives at order 25.

The obstruction coefficient -7/384 is therefore structural and independent of
the sampled parameter `c`.

The result is useful as a regression control for future p,q-independent
recursions: any proposed theorem that promotes finite-row consistency to a full
scalar branch must reject this family at the first omitted block. It gives no
source-descent or original-plane conclusion because the scalar tail already
fails.
