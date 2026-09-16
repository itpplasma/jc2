# R16-G1: original-plane finite-end ramification

Date: 2026-09-16. Assigned branch: `worker/r16-g1-finite-end-ramification-20260916`.

## Terminal claim

For arbitrary P,Q in C[x,y] with J(P,Q)=kappa in C*, prove every finite-Q missing end of the normalized geometric generic P-fibre unramified, then prove original field degree one and all four polynomial inverse identities; alternatively produce an exact polynomial Keller counterexample.

The universal FE statement and unrestricted JC2 remain OPEN at this checkpoint. No local model is a counterexample unless BOTH coordinates are global polynomials and the Jacobian is the same nonzero constant on the entire plane.

## Live provenance

The authorized GitHub branches collection was fetched. The named branch did not exist and was created from current main `9da00616268507be84b6c548bdf1ef222c43dde5`.

Observed heads:
- R15-P1: b91484183ef88ad999f395a528b1a02dda18b2c6.
- R15-P2: 2fd3e4eb3de015eceb3ce58624512eb6134c6e3a.
- U2 continuation: 041f533d5d13027f2395a35e04ce250125de9e8d.
- One-shot boundary/cokernel: 22d4f70d076d5e85e0618c957a982adfb118cffd.

Main PLAN.md, AGENTS.md, docs/proof-graph.yaml and docs/r15-integration-20260916.md were read. Mathematical packet reads are being completed at the pinned heads. The connector fetched remote refs/files; no shell git fetch, local full checkout, repository-wide gate or independent review is claimed.

## Established inputs retained at their scope

P1 notes 01-05: individual-place principal parts, ordinary residue as the unrestricted local differential cokernel, exact transverse residue image and finite-P boundary-value restriction, higher-moment transgression, and elementary rational-to-polynomial inverse assembly conditional on original field degree one. None gives FE.

P2's actual-source boundary/puncture dictionary and exit constraints and U2's original-field continuation are inputs to read, not assumed terminal theorems.

## First gap

At a true uniformizer z with Q=Q(v)+a z^e+..., a nonzero, the equation dQ=-kappa dx/P_y only gives ord_v(dx/P_y)=e-1. A contradiction must use global polynomiality of this SAME Q, not formal integration, finite jets, aggregate residues, or the ramification of the x-projection.

## Exact predictions before computation

For every integer e>=1, put U=1+x^e y, P=xU=x+x^(e+1)y, H=U^e/e and q0=1/(e*x^e). Predict:

1. P has no critical point on A2; J(P,q0)=1 and J(P,H)=P^e.
2. On P=p with p transcendental, z=1/x is a TRUE uniformizer, y=p*z^(e+1)-z^e, q0=z^e/e. The missing finite-q0 end z=0 has index e in the ORIGINAL field C(p)(x), not an auxiliary cover.
3. Every rational solution J(P,q)=1 is q=q0+h(P), h in C(P). No choice is polynomial: along the two distinct components x=0 and U=0 of P=0, the leading P-pole data cannot be canceled by one h(P).
4. More precisely J(P,C[x,y]) intersect C[P]=P^e C[P], so the class of 1 in C[x,y]/J(P,C[x,y]) has exact annihilator (P^e).
5. For N>=0, T_N(p)=sum_{j=0}^N (-1)^j binom(e+j-1,j)(p-1)^j and Q_N=T_N(P)H are global polynomials with J(P,Q_N)=P^e T_N(P), congruent to 1 modulo (P-1)^(N+1), while the fibre P=1 retains the ramified finite end of index e. This is NOT an exact global Keller pair.

The proposed model is a falsifier for local/localized/finite-transverse-jet shortcuts, not for FE itself. A universal implication from a ramified missing end to a nonzero global obstruction must still be proved.

## Planned exact checks and evidence limits

Symbolic differentiation, independent Laurent substitution, explicit special-fibre component reductions, and binomial-convolution checks will calibrate unbounded written proofs. Finite ranges will never be promoted to universal evidence. The FE-to-inverse consumer must distinguish finite missing punctures from poles of Q: Riemann-Hurwitz alone does not erase unramified finite holes before polynomial inverse assembly.
