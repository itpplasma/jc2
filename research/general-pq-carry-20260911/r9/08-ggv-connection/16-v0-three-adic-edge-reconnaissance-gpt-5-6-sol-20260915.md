# R9-08: translated 3-adic edge reconnaissance and conditional easy-edge exclusion

Status: EXACT FINITE RECONNAISSANCE for the Newton polygons `k=2,...,20`, plus an AUTHOR valuation lemma conditional on the stated edge data. The finite pattern is NOT promoted to an all-k theorem here.

Companion checker: `check_16_v0_three_adic_edges.py`. It works exactly in `Q(theta)`, `theta^2=(3k-1)/3`, with `v(3)=2`, and verifies the translated Newton hulls of the scaled contact polynomial `Ctilde(1+w)` and `Btilde(1+w)` for every `2<=k<=20`.

Recall

`s=2k-2`, `n=s+1=2k-1`, `pi=theta^-1`,
`delta=theta(1+w)`.

Checkpoint 15 proved all contact roots satisfy `v(delta)=-1` and `w` has positive valuation.

## 1. Exact finite hull pattern

The checker gives the following systematic pattern.

### k = 0 mod 3

For every tested `k=3,6,9,12,15,18`, the contact hull has two edges:

- length `n-2=s-1`, slope `-2/3`;
- length `2`, slope `-1/2`.

Thus the finite tests split the roots into `s-1` roots with `v(w)=2/3` and two roots with `v(w)=1/2`.

### k = 1 mod 3

For every tested `k=4,7,10,13,16,19`, the contact hull has

- one edge of length `1`, slope `-1`;
- one edge of length `s=n-1`, slope `-2/3`.

Thus one root has `v(w)=1` and the other `s` roots have `v(w)=2/3`.

### k = 2 mod 3

For every tested `k=2,5,8,11,14,17,20`, the contact hull has

- one length-one edge with integral slope `<-1` (the exact integer depends on the finer 3-adic class of k);
- for `k>2`, one length `s-2` edge of slope `-2/3`;
- one length-two edge of slope `-1/2`.

At `k=2` the middle edge has length zero. Thus there is one deep root `v(w)>1`, `s-2` roots with `v(w)=2/3`, and two roots with `v(w)=1/2`.

The corresponding exact finite `Btilde(1+w)` hulls are printed and checked in the companion file. In particular the `1/2` contact edge meets a B-edge of slope `-1/2`, whereas the `2/3` contact edge shares its residual root with the B polynomial and needs a deeper analysis.

## 2. Conditional valuation lemma for the easy edges

The following calculation is uniform and algebraic **provided** a contact root lies on an edge with the listed B valuation. It does not assume that the finite hull classification holds for every k.

At a common hypothetical zero of `C0,O0`, the R8 Laguerre identity is

`3(4k-3) delta B^3 L = 2k`,                              (1)

where

`L=2delta(3k-1)+2k-theta`.

Write

`B=theta^s/s! * Btilde`,
`L=theta Ltilde`,
`Ltilde=2(3k-1)(1+w)-1+2k pi`.                          (2)

Let `f=v_3(s!)`, `a=v_3(4k-3)`. Since `v(theta)=-1`, (1) would force

`2a-3s-6f+3 v(Btilde)+v(Ltilde) = 2v_3(k)`.             (3)

### Edge E1: v(w)=1/2

Here `k=0 or 2 mod 3` in the finite pattern. The w-term in `Ltilde` is uniquely minimal, so

`v(Ltilde)=1/2`.

If the B-edge is also the observed `v(Btilde)=s/2`, then the left side of (3) is

`2a-(3/2)s-6f+1/2`,                                      (4)

which is a half-integer. The right side is an even integer. Hence no such root can satisfy O0.

This exclusion is insensitive to all residue-polynomial details once the two edge valuations are proved.

### Edge E2: k=1 mod 3, v(w)=1

In the finite pattern the unique root has residual `w/pi = -1` and

`v(Btilde)=2s/3`.

The two order-one contributions to Ltilde do not cancel: after division by pi the residue is

`2k + 2(3k-1)(w/pi) = 2 + (-1) = 1` in characteristic 3,

so `v(Ltilde)=1`. Also `a=v_3(4k-3)=0` and `v_3(k)=0`. Equation (3) becomes

`-s-6f+1=0`,                                               (5)

impossible for `s>=6` (the first such case k=4). Thus the isolated slope-one root cannot satisfy O0.

### Edge E3: k=2 mod 3, deep root

For the finite deep edge `v(w)>1`, the term `2k pi` is uniquely minimal in Ltilde, so `v(Ltilde)=1`. The observed B valuation is

`v(Btilde)=(2s-1)/3`.

Again `a=v_3(4k-3)=v_3(k)=0`, and (3) becomes

`-s-6f=0`,                                                  (6)

impossible for every `s>=2`. Thus any all-k proof of these two edge valuations excludes the deep root without needing a formula for its exact slope.

## 3. The sole hard cluster

The slope `-2/3` edge remains. In every finite case where it occurs, the residual contact polynomial and the residual B polynomial share the same root `u=-1` with the full edge multiplicity. Therefore the coarse B valuation is NOT exact at a contact root; B acquires extra valuation. The easy parity argument cannot be applied.

This is the only cluster that needs translated higher-order analysis if the observed hull pattern is proved uniformly.

## 4. Next proof mechanism: reversed Laguerre coefficients

Let

`E_m=L_m^(theta-m)(theta)`.

From the finite formula,

`E_m=[u^m](1+u)^theta exp(-theta u)`
`   =[u^m] exp(theta(log(1+u)-u))`.                     (7)

Differentiating the generating series gives the exact recurrence

`(m+1)E_(m+1)=-m E_m-theta E_(m-1)`,                    (8)

with `E_0=1,E_1=0`. For the integral scaling

`e_m=theta^(-m)E_m`,

this is

`(m+1)e_(m+1)=-pi(m e_m+e_(m-1))`.                     (9)

Likewise

`F_m=L_m^(theta-m-1)(theta)`

has generating function `E(u)/(1+u)`, hence

`F_m+F_(m-1)=E_m`.                                      (10)

The translation formula, obtained directly by regrouping the finite coefficients, expresses every coefficient of `Btilde(1+w)` and `Atilde(1+w)` in terms of these sequences. Equations (9)-(10) are therefore the natural route to an all-k proof of the hulls and to a deeper expansion of the shared `2/3` cluster.

## Persistence decision

**FOLLOW THROUGH.** Next executable step: prove the translated coefficient formulas from (7)-(10), determine `v(e_m)` recursively with all `m mod 3` and higher 3-adic strata retained, and derive the general Newton hull. Only then promote E1-E3 from conditional exclusions to all-k theorems. The terminal remaining target will be the repeated `v(w)=2/3` cluster.
