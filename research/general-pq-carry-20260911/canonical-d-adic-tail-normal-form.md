# Canonical D-adic normal form of the forced Laurent tail

11 September 2026. AUTHOR PROOF; independent review pending. This theorem converts the high-tail conditions into a triangular statement about canonical D-adic coefficients. It is valid for the full approximate-root remainder state and does not set any post-scalar tail to zero.

## 1. Canonical expansion

Let K be a characteristic-zero coefficient field, let D in K[t] be monic of degree beta>=2, and let

    F in K((t^-1))

be a formal Laurent series which is strictly negative in t.

There is a unique expansion

    **F=sum_(k>=1) R_k(t) D^-k,**                         (1)

with

    deg_t R_k < beta                                     (2)

for every k.

One way to see this is to put u=t^-1. Since

    D=t^beta(1+O(u)),

D^-1=u^beta times a unit of K[[u]]. The u-adic valuation classes modulo beta give a unique base-D expansion with residue representatives 1,t,...,t^(beta-1). Equivalently, repeated monic Euclidean division carries every coefficient of a raw D-Laurent expansion downward until all D^-k coefficients have degree <beta. Uniqueness follows by comparing the least k and highest t-degree in a nonzero difference of two such expansions.

Call (1) the canonical D-adic negative-tail expansion.

## 2. High-tail vanishing is triangular in the canonical coefficients

Now let

    n=beta*p

and suppose

    F=S_-=sum_(ell>=n-1) T_ell t^-ell,

with

    T_1=...=T_(n-2)=0,
    T_(n-1)=sigma !=0.                                   (3)

A nonzero term R_k D^-k with deg R_k=d<beta begins at t-degree

    d-beta*k.                                            (4)

For k<p, even the most negative allowed leading exponent from a nonzero R_k occurs strictly ABOVE the prescribed first tail degree -(n-1). More directly, if R_k is nonzero then its highest monomial gives a term of degree

    d-beta*k >= -beta*k > -(beta*p-1)

when d>=0 and k<=p-1. No other canonical term can cancel it because the pair (k,d) is unique modulo beta.

Hence

    **R_1=...=R_(p-1)=0.**                               (5)

For k=p, condition (3) allows only degrees d<=1 in R_p: any d>=2 would give a forbidden tail before t^(1-n). Therefore

    R_p=sigma t+rho                                      (6)

for some rho in K.

If D is depressed, then D^p has no t^(n-1) coefficient. Comparing the first two Laurent coefficients in

    (sigma t+rho)D^-p

shows

    T_(n-1)=sigma,
    T_n=rho.                                             (7)

Thus on an actual normalized branch, the post-scalar differential theorem gives

    **rho=T_n in C.**                                    (8)

## 3. Converse at the root-block level

Conversely, if the canonical expansion satisfies

    R_1=...=R_(p-1)=0,
    R_p=sigma t+rho,

then its first possible t-degree is 1-n with coefficient sigma. Therefore

    T_1=...=T_(n-2)=0,
    T_(n-1)=sigma.                                       (9)

So the forced high-tail boundary is EQUIVALENT to the triangular canonical-D statement (5)-(6).

## 4. Relation to root polynomial parts

Multiplying (1) by D^j gives

    [D^j S_-]_+
      =sum_(k=1)^j R_k D^(j-k),                          (10)

because for k>j the numerator R_k has degree <beta while the denominator D^(k-j) has degree at least beta.

Thus (5) is equivalent to

    [D^j S_-]_+=0,       j=1,...,p-1,                    (11)

and at j=p,

    [D^pS_-]_+=R_p=sigma t+rho.                          (12)

This rederives `forced-scalar-root-blocks.md` and identifies the exact canonical coefficients carried by those equations.

## 5. Carry normalization of the raw universal blocks

The full block compiler gives a raw D-negative series

    N_raw=sum_(k>=1) F_k D^-k.                           (13)

Its polynomial part is absorbed into the polynomial target B; its strictly negative part is S_-.

To obtain the canonical coefficients R_k, repeatedly divide raw coefficients by the monic D and carry quotients one denominator step toward zero:

    G_k = F_k + Q_(k+1),
    G_k = D Q_k + R_k,
    deg R_k<beta,                                        (14)

where the recursion is read downward from sufficiently large k and stabilizes coefficientwise in the t^-1 topology. The eventual Q_0 is precisely the polynomial part absorbed into B.

For any fixed root block j only finitely many raw F_k can affect R_1,...,R_j by degree, so (14) is a finite computation at every pre-scalar level.

## 6. Genuine (4,5,8,12) frontier

For

    beta=5, p=8,

all seven pre-scalar equations reduce to

    **R_1=...=R_7=0,**                                   (15)

and the eighth canonical coefficient is

    **R_8=sigma t+rho,
       sigma=eta z,
       rho in C.**                                       (16)

The corrected finite raw-block cutoff in `frontier-812-finite-block-cutoff.md` shows that R_1,...,R_8 depend only on F_1,...,F_20. Hence the complete pre-scalar carry for the cheapest genuine (72,108) tuple is a finite triangular monic-division problem.

## 7. Scope

The coefficients R_k for k>p are NOT zero. They contain the genuine post-scalar tail and are constrained by the differential/source-character constant ladder. This theorem only identifies the exact boundary between the zero high tails and the nonzero scalar carrier.
