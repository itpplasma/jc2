# R9-02: corrected finite asymptotic cusp branch from a terminal contact

Status: **PROVED HERE**, conditional only on the exact global defect-normalization base-change construction reconstructed below. This repairs, but does not reinstate, the false omitted-value claim refuted in packet 006.

## Setup

Let `P,Q in C[x,y]` satisfy `J(P,Q)=kappa in C*`. Fix coprime `1<m<n`, `Lambda in C*`, choose `mu^m=Lambda`, and put

`Delta=Q^m-Lambda P^n`.

Let

`X_all=Spec C[x,y,s]/(P-s^m,Q-mu*s^n)`.

The projection `pi:X_all->A^1_s` is etale: it is the base change of the etale polynomial map `(P,Q):A^2->A^2` along the cusp normalization `s |-> (s^m,mu*s^n)`. The forgetful finite map to `Delta=0` is the normalization componentwise: the source is regular/normal, the cusp normalization is generically one-to-one away from `s=0`, and `Delta=0` is reduced because `dDelta=0` would force `P=Q=0`, a zero-dimensional locus for the etale map.

Now let an actual globally marked positive-contact chain reach the radial chart

`x=A(t)+z*t^R, y=t^(-H), R>H>=1`,

with terminal contact degree `D>0`. For any simple root of the terminal defect polynomial `B=k^m-Lambda h^n`, the corresponding radial-cover valuation restricts to a boundary point `p` of some connected component `X` of `X_all`. If `e_chart` is the restriction ramification index, then

`ord_p(s)=-D/e_chart<0`,

`ord_p(y)= H/e_chart>0`.

These are integer orders because `s,y` lie in the original component function field. No distinctness or count of different B-roots downstairs is assumed.

## Theorem

The smooth projective completion `Xbar` contains at least one boundary point `q in Xbar\X` with **finite** cusp-parameter value

`a=pi_bar(q) in C`.

Equivalently, the original Keller map has a finite asymptotic branch whose target limit lies on the SAME cusp

`(P,Q) -> (a^m,mu*a^n)`.

The value `a` is not claimed omitted: another affine point of X, or another sheet, may map to the same value.

## Proof

Let

`pi_bar:Xbar->P^1_s`

be the finite extension of `pi|_X`, of degree `d>=1`. Since `pi` is etale on X, every ramification point of `pi_bar` lies in the boundary.

Assume for contradiction that every boundary point lies over `s=infinity`. Then there is **no finite ramification point at all**: a finite ramification point would be a boundary point over a finite value, contrary to the assumption.

Let the points over infinity have ramification indices `e_1,...,e_r`. They satisfy `sum e_i=d`, so the total ramification is at most

`sum(e_i-1)=d-r<=d-1`.

Riemann-Hurwitz gives

`2g(Xbar)-2 = -2d + sum(e_i-1) <= -d-1`.

Since the left side is at least `-2`, this forces `d=1`, `r=1`, and `g=0`. Hence `pi_bar` is an isomorphism `Xbar=P^1_s`. Under our assumption there is no finite boundary point, so

`X=A^1_s`.

The original coordinate `y` is regular on X, therefore `y in C[s]`. But the terminal boundary point p is the unique point over infinity and satisfies `ord_p(y)>0`. A nonzero polynomial in s has order `<=0` at infinity: constants have order zero and positive-degree polynomials have a pole. Therefore `ord_p(y)>0` would force `y=0` in the component function field, impossible because in the radial cover `y=t^(-H)` is nonzero.

This contradiction proves the existence of a finite boundary point q.

Along q, x or y (indeed the source point in A2) leaves every compact set because q is not an affine point of X, while the defining equations on X give

`P -> a^m`, `Q -> mu*a^n`.

Thus `(a^m,mu*a^n)` is a finite asymptotic/nonproper value of the original polynomial map. QED.

## Why packet 006 is not contradicted

The cubic control

`X=A^1\{1,-1}`, `s=z^3-3z`

is etale and surjective. It has exactly the finite boundary points required by this theorem, at `z=+/-1`, over `s=-2,+2`. Those values remain attained by other affine sheets (`z=-2,+2`). The repaired theorem asks only for a finite boundary/asymptotic branch, never for an omitted target value.

## Route decision

**FOLLOW THROUGH via fallback D coupled back to the full source marks.** The terminal contact now forces a finite nonproper value on the same global cusp without any false sheet-counting. The next question is whether the minimal-counterexample/nonproper-set degree structure allows such a finite cusp branch with the scalar Lambda fixed by the actual H6 common-power chain. If that does not exclude it, return to the exact all-row Poisson incidence rather than strengthening this theorem by an unproved omission claim.
