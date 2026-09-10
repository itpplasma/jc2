# Companion shears expose a limit of critical data

AUTHOR PROOF, independent review pending. The 24-case pilot is an exact
control scan, not independent review or a JC2 search.

## A named strengthening and its refutation

Consider the proposed assertion: fixing P and the multiplication operator
of Q_y on C(x)[y]/(P_y) determines, or bounds independently of deg Q,
the pole order of Q on each normalized P-critical branch.

This assertion is false even for polynomial automorphisms. If [P,Q]=c,
replace Q by Q+F(P). Its y derivative equals Q_y+F'(P)P_y, so the
multiplication operator, its norm, and its cokernel are unchanged. Every
P-critical branch and its P-contact is unchanged as well. If P has a pole
of order k on that branch, and deg F=d with dk greater than the old Q
pole order, the new Q pole order is exactly dk. No cancellation is possible
between unequal orders. Use the monic critical polynomial for the norm:
the unnormalized resultant includes a leading-coefficient power depending
on the degree of its second argument.

For a concrete universal family take b>=2, sigma in C*, h in C,

    H=x+y^b+h, P=H^2+y, Q_d=H+sigma P^d, d>=1.

The Jacobian is -1. Given target values U,V, recover H=V-sigma U^d,
y=U-H^2, and x=H-y^b-h; thus these are genuine plane automorphisms.
Their P-critical equation is

    2b y^(b-1)(x+y^b+h)+1=0.

Set x=t^(-(b-1)), y=t Z. At t=0 this equation becomes
2b Z^(b-1)+1=0. Each root C is nonzero and simple. The formal implicit
function theorem supplies Z=C+O(t); the branch is primitive because y
has order one. Therefore its ramification is e=b-1, and its pole orders
are P:2e, H:e, Q_d:2de. This proves unbounded companion pole order for
fixed b,h and fixed critical algebra. The source escapes at x=infinity;
P and Q both have poles. These are not finite-target boundary branches.

## What automorphism controls cannot test

For ANY polynomial automorphism with polynomial inverse, finiteness of
both target coordinates on a Laurent branch implies finiteness of both
original source coordinates by substituting into that inverse. Thus no
such control can realize the missing escaping finite-target branch.
Further, if P is monic in y, P_y/deg_y(P) is monic with coefficients
regular at every finite x. Its roots are integral over the local x ring,
so its critical branches there have finite y. Consequently our monic
family cannot even realize finite-x source escape on P_y=0. An infinity
calculation must not be relabeled as the residual zero-end geometry.

## Pilot and computation limits

`scan.py` checks b=2,3; d=1,2; sigma=+/-1; h=0,+/-1: 24 cases,
all exact. It independently differentiates the original polynomials,
checks the critical remainder identity, computes the norm after remainder
reduction, checks inverse substitution on these small cases, and verifies
the Puiseux leading equation. `pilot.json` records actual supports and
orders. The Puiseux existence and order claims rely on the paper proof,
not a finite truncation.

The universal shear proof makes a massive repetition scientifically
unnecessary. No cluster jobs were submitted. A useful next scan requires
a separately stated hypothesis that survives shears and can be realized
by the selected control family. No such unresolved hypothesis is claimed
here. A proposed 30-minute execution envelope, once that prerequisite is
met: disjoint deterministic shards, 25 minutes computation per worker,
external per-case timeout, five minutes for checkpointing and independent
replay of retained witnesses, and explicit unresolved records. Increasing
`--max-b`, `--max-d`, and `--shards` already partitions this pilot, but
running those shards now would only repeat a proved refutation.
