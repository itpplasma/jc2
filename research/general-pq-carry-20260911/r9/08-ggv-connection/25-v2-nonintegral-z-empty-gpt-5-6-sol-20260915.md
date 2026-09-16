# R9-08 theorem: the nonintegral v=2 z branch is empty

Status: AUTHOR PROOF. Combined with checkpoints 22-23, this leaves only the collision disc `z=1 mod pi` before the entire next-band v=2 family is closed.

Retain the exact accessory-free scalar equation of checkpoint 24:

`3 z^3 B^3 R [C-2z]^2`
` = k(4k-3)(zR-1) pi^4`,                                  (1)

where

`R=B/A`,
`C-2z=4/R+1+2z(3k-2)-2kpi`,                              (2)

and

`s=2k-2`, `pi=theta^-1`, `v(pi)=1`.                       (3)

Assume

`v(z)=-tau<0`, `tau>0`.                                    (4)

## 1. Large-z Laguerre valuations

Use the integral scaled polynomials

`Btilde(z)=s!theta^-s B(theta z)`,
`Atilde(z)=s!theta^-s A(theta z)`.                          (5)

Both are monic degree-s polynomials with integral coefficients at the ramified place. Therefore for `v(z)<0` their leading monomials uniquely dominate:

`v(Btilde)=v(Atilde)=-s tau`.                              (6)

Consequently

`v(R)=0`.                                                   (7)

Moreover Btilde and Atilde have the same leading coefficient, so

`R=1+O(z^-1)`; in particular `zR` has valuation `-tau`, and hence

`v(zR-1)=-tau`.                                            (8)

The original Laguerre value has

`B=theta^s Btilde/s!`,

so, writing `F=v_3(s!)`,

`v(B)=-s-s tau-2F=-s(1+tau)-2F`.                          (9)

## 2. The contact factor is also led by z

In (2), `3k-2` is a 3-adic unit. The term

`2z(3k-2)`

has valuation `-tau`, while `4/R+1` has valuation at least zero and `2kpi` has positive valuation. Thus the z-term uniquely dominates:

`v(C-2z)=-tau`.                                            (10)

## 3. The scalar equation has incompatible valuations

Put

`a=v_3(4k-3)`, `c=v_3(k)`.                                 (11)

The left side of (1) has valuation

`2 -3tau +3[-s(1+tau)-2F] -2tau`
` =2-5tau-3s(1+tau)-6F`.                                  (12)

The right side has valuation

`2a+2c-tau+4`.                                             (13)

Their difference is

`-2-4tau-3s(1+tau)-6F-2a-2c`,                             (14)

which is strictly negative because `tau>0`, `s=2k-2>=2`, and all other displayed quantities are nonnegative.

Therefore the two sides of (1) cannot be equal.

## Theorem

No full corrected next-band v=2 solution has

`v(delta/theta)<0`.                                        (15)

No residue polynomial, finite cutoff, or genericity assumption is used.

## Current v=2 frontier

The exact scalar reduction plus checkpoints 22,23,25 excludes:

- every nonintegral z;
- integral `z=0 mod pi`;
- the integral generic unit branch, necessarily `z=2 mod pi`.

The only remaining residue class is

`z=1 mod pi`.                                               (16)

This is precisely the Laguerre collision disc where Atilde and Btilde have the common residual factor `(1-z)^s`.

## Persistence decision

**FOLLOW THROUGH.** Next executable step: insert `z=1+w`, `v(w)>0` into the scalar equation (1). Use the already-proved translated Newton hull of Btilde and the exact derivative identity

`A/B=1-s pi+pi z(Btilde'/Btilde)`

to compute `v(R)`, `v(zR-1)` and `v(C-2z)` on each w-valuation region. If a region coincides with a B-root edge and cancellation raises these valuations, switch to the derivative-ratio recurrence used in checkpoint 18 rather than assuming generic dominance.
