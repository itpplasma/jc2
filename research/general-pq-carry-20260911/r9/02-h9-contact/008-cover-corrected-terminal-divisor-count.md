# R9-02: cover-corrected terminal divisor count on the original defect normalization

Status: **PROVED HERE.** This repairs the root-counting error blacklisted in the R10 normalization attempt: distinct radial B-roots may coalesce downstairs, but their total contribution to the divisor of the ORIGINAL coordinate y does not disappear.

## Setup

Use the actual final radial chart already proved on this branch:

`x=A(t)+z*t^R, y=t^(-H)`,

with `H>=1`, and

`[C(z,t):C(x,y)]=H`.

Let the terminal contact be

`F=h(z)t^(mD)+lower`, `G=k(z)t^(nD)+lower`,

and let

`B(z)=k(z)^m-Lambda*h(z)^n`.

Packet 004 proves that B is squarefree and

`I=deg B=(mn-m-n)E+1`.

Let `Delta=Q^m-Lambda P^n` be the SAME global polynomial. Normalize the radial pullback of `Delta=0` and the original defect curve. Every root alpha of B gives a distinct radial boundary place `w_alpha` with

`w_alpha(t)=-1`, hence `w_alpha(y)=H`,

and with cusp parameter `s` satisfying `w_alpha(s)=-D`.

The induced extension of function fields over any original defect component has degree at most H, because it is obtained by restricting the degree-H ambient chart extension.

## Theorem 1: terminal roots contribute at least I zeros of y downstairs

Let `v_1,...,v_r` be the distinct ORIGINAL boundary valuations obtained by restricting the I radial places. For each v_j let `r_j` be the number of radial B-root places restricting to it, and let e_j be their ramification index over v_j. Then

`sum_j r_j=I`,

`r_j*e_j <= H`,

and

`v_j(y)=H/e_j >= r_j`.

Consequently

`sum_j v_j(y) >= I`.                                      (1)

Thus the terminal contact contributes at least I, with multiplicity, to the zero divisor of the original rational function y on the projective normalization of the global defect curve. No assumption that the I roots remain distinct downstairs is used.

### Proof

The relation between normalized discrete valuations in a finite extension is

`w(f)=e(w/v)*v(f)`

for every downstairs function f. Since every selected radial place has `w(y)=H`, all radial places above one fixed v_j have the same ramification index

`e_j=H/v_j(y)`.

Over C all residue degrees are one. The fundamental inequality for the restricted finite extension gives

`sum_(w|v_j) e(w/v_j) <= H`.

Keeping only the r_j selected B-root extensions gives `r_j e_j<=H`. Therefore `v_j(y)=H/e_j>=r_j`. Summing over j proves (1). QED.

The same argument is valid if the radial pullback is reducible: apply the fundamental inequality component by component and then sum the selected places. The total degree of the selected component extensions is at most the ambient H.

## Theorem 2: cusp-parameter pole-degree lower bound

At each selected radial place `w(s)=-D`. Hence

`-v_j(s)=D/e_j >= D*r_j/H`.

Therefore the total pole contribution of s at the original terminal boundary points obeys

`sum_j -v_j(s) >= D*I/H`.                                (2)

Since the left side is integral, it is at least `ceil(D*I/H)`.

This is the correct cover-divided replacement for the false bound `D*I` that ignored deck identifications.

## Corollary 3: unavoidable opposite y-pole budget

On every smooth projective component, a nonzero rational function has zero divisor and pole divisor of equal degree. Summing over all original components carrying the selected terminal places, (1) forces at least I total pole multiplicity of y elsewhere on those same projective components.

Those compensating poles are genuine opposite-end boundary data of the SAME global defect normalization. They cannot be deleted by identifying B-roots under the chart cover.

This statement does not say whether the compensating points lie over finite or infinite cusp parameter and does not identify them with a particular H6 endpoint without an additional marked-chart argument.

## Relation to polynomial degree

If a component C of `Delta=0` is not contained in `y=0`, the degree of the map `y:Cbar->P^1` equals the generic number of roots in x on that component. Hence the terminal contribution on C is bounded by that x-degree. Globally this gives the coarse but unconditional inequality

`I <= deg_x(Delta)`

for any contact whose selected terminal roots meet all their original components as above; in every case (1) is the sharper componentwise statement. No claim is made that this coarse inequality alone excludes H9.

## Route decision

**FOLLOW THROUGH on the two-end divisor route, but do not root-count naively.** The terminal contact consumes at least I units of the y-zero divisor and therefore forces an equal opposite y-pole budget. The next step is to identify, using the transported original E_- mark rather than generic compactification, which H6 boundary faces can carry those poles and compare their exact multiplicities with I. If the existing endpoint data do not bound that budget, this route is insufficient and the proof returns to the full Poisson/source incidence.
