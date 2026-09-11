# Zero-end parity obstruction from the square resultant

11 September 2026. AUTHOR PROOF; independent review pending. This applies the
resultant-square invariant to the actual signed-strip zero endpoint in the
primitive lambda=0 square branch. It gives a genuine scoped exclusion, not an
unrestricted JC2 proof.

## 1. Inputs

Keep the primitive lambda=0 finite system

    A=H^2+N,
    N^2=HQ+R,

with

    deg_t H=g=beta*d,
    R in C[t^beta],
    r:=deg_t R>0.

Assume

    Res_t(H,R) !=0.                                       (1)

The preceding resultant-square theorem proves

    Res_t(H,R)=U(x)^2,
    U in C(x),
    x=z^beta.                                             (2)

Hence every x-valuation of Res(H,R) is even.

At the source zero endpoint use

    Delta=beta-alpha,
    w=z^Delta t,
    Hhat=x^(d Delta) H(z,w/z^Delta).                      (3)

The proper-power endpoint gives

    Hhat(0,w)=G(w),                                       (4)

where G is the common endpoint square root of degree g.

## 2. Exact zero-end valuation when G(0) is nonzero

Assume in addition

    G(0) !=0.                                             (5)

Factor R over C, with roots tau_1,...,tau_r counted with multiplicity and
leading coefficient c. By the standard root formula for the resultant,

    Res_t(H,R)=(-1)^(g r)c^g prod_(i=1)^r H(z,tau_i).     (6)

For each fixed tau_i, (3) gives

    H(z,tau_i)
      =x^(-d Delta) Hhat(x,z^Delta tau_i).                (7)

As z->0, the second factor tends to G(0), which is nonzero by (5). Therefore

    ord_x H(z,tau_i)=-d Delta                             (8)

for every root tau_i, including multiplicities. Substituting into (6),

    **ord_x Res_t(H,R)=-d Delta r.**                      (9)

No generic-root or simple-root assumption on R is used.

## 3. Parity obstruction

Equation (2) requires the valuation (9) to be even. Hence every branch under
(1),(5) must satisfy

    **d Delta r ==0 mod 2.**                              (10)

Consequently:

> If d*Delta*deg_t(R) is odd and G(0)!=0, the primitive lambda=0 branch is
> impossible.

This is an actual exclusion of those endpoint strata.

Because R lies in C[t^beta], write r=beta*k. Then (10) becomes

    d*Delta*beta*k even.                                  (11)

For odd beta and odd d this excludes exactly the cases with Delta and k both
odd, subject to G(0)!=0 and the nonzero-resultant branch.

## 4. Example: beta=7,d=3

Here g=21 and every nonconstant remainder degree is r=7k. The parity condition
is

    Delta*k even.                                        (12)

Thus, whenever G(0)!=0:

- a degree-7 remainder (k=1) is impossible for odd Delta;
- a degree-14 remainder (k=2) passes this parity test and requires the next
  obstruction.

This removes half of the slope classes in the degree-7 remainder branch before
any coefficient-by-coefficient tail calculation.

## 5. Complementary branches

The theorem deliberately separates two cases not covered by (10):

1. G(0)=0. Then the leading constant in (7) vanishes and the zero-end
   resultant order gains additional contributions from the w-order of G and
   higher x-slices. Those contributions should be computed using the marked
   factor G=(w-kappa)^(Delta*d)E(w).
2. Res(H,R)=0. Then H and the fixed polynomial R share a nonconstant factor;
   this is the fixed-factor branch identified in
   `primitive-zero-lambda-resultant-square.md` and should be attacked by degree
   reduction/composition rather than valuation parity.

## 6. Scope and next target

This is the first direct contradiction obtained from the new square-resultant
invariant. It does not finish the lambda=0 branch. The next global step is to
compute ord_x Res(H,R) when G(0)=0 from the marked endpoint multiplicity and to
compare the infinity valuation with the same even-divisor condition.
