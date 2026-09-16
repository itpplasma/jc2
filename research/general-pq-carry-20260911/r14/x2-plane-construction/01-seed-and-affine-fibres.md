# Verified seed and affine-section REPLAY

Evidence: exact identities PASS; geometric argument AUTHOR-PROOF, not independent
review. Novelty: REPLAY, not a new obstruction. The bounded read of
`docs/obstructions.md`, section 6, already records exhaustion of affine target
sections by AS / DC2 FE. This independent calculation is retained for the seed
and the nonlinear continuation, not advertised as new JC2 progress.

## Pins and execution

Main: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
R13: `a6cede08440a6866ac2bd4dc5ed11027ed151336`.
Gao: arXiv:2608.00222v1, sections 3.1--3.4, retrieved as HTML on
2026-09-16. No appendix is needed for the explicit point substitutions.
Git CLI `ls-remote` failed with DNS resolution, exit 128. Sources and remote
branch are handled through the authorized GitHub connector. This local directory
is a partial reproducibility packet, NOT a checkout or Git worktree. No full
repository gate or Lean build has been run.

## Seed and independent determinant calculations

Put u=1+xy and gamma=2-3xy-x^2 z. Over Q,

    f1 = u^3 z + y^2 u(4+3xy),
    f2 = y + 3x u^2 z + 3xy^2(4+3xy),
    f3 = 2x-3x^2 y-x^3 z.

Direct differentiation gives det J(F)=-2. Direct substitution sends
(0,0,-1/4), (1,-3/2,13/2), (-1,3/2,13/2) to (-1/4,0,0).
These are three-dimensional points, NOT a plane counterexample.

For w=gamma u, p(w)=-3w^2+4w, q(w)=-w^3+w^2, one has q'=wp'/2 and

    f3=gamma x,
    f2 f3=p(w)+2gamma,
    f1 f3^2=q(w)+gamma w.

The Jacobian chain in component order (f1,f2,f3) is

    (gamma*x^3) * (2gamma^2) * (-(gamma*x)^(-3)) = -2.

It is initially a rational identity on x*gamma!=0. All final components are
polynomials, so their determinant identity extends to the whole source. The
polynomial substitution check, not the rational formula with a zero denominator,
is used for the displayed collision.

A second useful birational chart on x!=0 is

    v=1/x, t=y+1/x, C=f3,
    x=1/v, y=t-v, z=5v^2-3tv-Cv^3.

Both inverse identities hold in the rational function field. In these variables

    F=(t^2+tv-Ct^3, 4t+2v-3Ct^2, C),
    dx wedge dy wedge dz = -v dt wedge dv wedge dC,
    det dF/d(t,v,C)=2v.

The chart requires v!=0. It does not identify any fibre with A2.

## Exact affine-fibre equation

For (a,b,c)!=0 and a level lambda let h=a f1+b f2+c f3. Write h=Lz+M,

    L=a(1+xy)^3+3b x(1+xy)^2-c x^3, M=h(x,y,0).

For a root r of ell(t)=a t^3+3b t^2-c, the divisor
D_r: 1+x(y-r)=0 is C*, with parameter x, and

    M|D_r = (a r+2b)/x + a r^2+4b r.                 (1)

All distinct D_r are pairwise disjoint. When a=0,b!=0, L has in addition the
component x=0, disjoint from every D_r, and M|x=0=b y. For a=b=0 the sole
component of L=0 is x=0 and M vanishes there.

## Replay theorem

For every nonzero (a,b,c) and EVERY lambda, the entire fibre h=lambda is not A2.
This is an affine-linear TARGET-fibration statement only.

Proof. Project the surface to the (x,y)-plane. Outside L=0 there is exactly the
graph z=(lambda-M)/L. Above a point of L=M-lambda=0 there is an affine z-line;
above all other points of L=0 the fibre is empty.

On a D_r for which a r+2b=0, (1) is constant. If lambda differs from this
constant, the nonconstant function 1+x(y-r) is a unit on the fibre, so it cannot
be A2. If lambda equals the constant, h-lambda has this divisor as a factor;
the cofactor has nonzero z coefficient and is nonconstant, so the fibre is
reducible (or nonreduced), again not A2.

If a r+2b!=0, (1) assumes every complex value except a r^2+4b r, once each.
At the omitted value the same nonconstant-unit argument applies. At all other
values there is one centre over D_r and its inverse image is A1. The use of a
unit is exact: a regular function with no zero on this finite-type complex
surface is a unit by the Nullstellensatz. It is nonconstant because the graph
over the dense complement of L=0 dominates the base plane.

It remains to consider the case where every D_r contributes one centre. Let N
be the number of distinct roots. For a!=0, N>=1 and the base complement has
compactly supported Euler characteristic 1, since each removed D_r is C*.
Adding the N affine lines gives chi_c=1+N, not 1. For a=0,b!=0, there is also
the removed line x=0 and its unique centre y=lambda/b. The base complement has
chi_c=0, and adding N+1 affine lines again gives chi_c=N+1>=2. Multiplicities
of roots of ell do not change this constructible decomposition.

Finally a=b=0,c!=0 gives x a nonconstant unit for lambda!=0; for lambda=0,
f3=x(2-3xy-x^2z) has two nonconstant factors. This finishes all cases. QED.

This argument excludes the whole fibre, not every component of every reducible
fibre. In particular x=0 in f3=0 is A2 and its restriction is the polynomial
automorphism (z+4y^2,y), with inverse (y,z)=(second,first-4 second^2).

## What was NOT proved

There is no exclusion here of nonlinear polynomial coordinates k on the target,
or of arbitrary rational source/target modifications. No H9/H10 statement is
used. The next calculation is k=f2+H(f3), for arbitrary polynomial H, and a
collision-preserving rational plane chart on f2=0.

## Replay

    python check_seed_fibres.py

Python 3.13.5, SymPy 1.14.0; exit 0; 31 exact checks. The companion JSON records
the script digest and individual checks. These verify the displayed finite
identities; the unbounded classification is the proof above, not a CAS sweep.
