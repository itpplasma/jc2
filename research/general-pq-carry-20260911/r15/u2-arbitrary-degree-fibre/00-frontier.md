# R15-U2 working packet and first falsifier

Date: 2026-09-16. Assigned writable branch: worker/r15-u2-arbitrary-degree-fibre-20260916.
Evidence status: AUTHOR-PROOF / NEGATIVE CONTROL, independent review pending.
PLAN.md remains the project dashboard; this is the requested lane working packet.

## Immutable terminal claim

For arbitrary P,Q in C[x,y] with J(P,Q)=kappa in C*, prove C(x,y)=C(P,Q), produce polynomial A,B, and prove A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V; alternatively produce an independently verified genuine Keller counterexample. Neither terminal outcome is established by this checkpoint.

## Startup provenance

The GitHub connector fetched main and the complete live R15 ref collection before mathematics. Shell git ls-remote failed because the container cannot resolve github.com; repository writes therefore use the authorized contents API on this branch, not an unperformed shell push.

main: 9bd51e109b338c28a14d238d07b578861360f882
U1: 4a64a1fbac5f9e8bdc2a9ec6f3a64fad7b785993
HC2: 5f3e63293b7c8fababd4f3609978ca9780dfba6b
P1: b91484183ef88ad999f395a528b1a02dda18b2c6
P2: 2fd3e4eb3de015eceb3ce58624512eb6134c6e3a
X1: 777467962092a1060b9a8e94de28f9f89c12368c
C0: 51e93e7afc81f0ff425fe56f6544ddeacbfe24f7
X1-ert: da530c0c49c6e9aafc3f435f3049a62bd85b0c95

All eight mandatory files were read at these pins, plus AGENTS.md. U1 and X1 had advanced from the prompt anchors. No historical archive sweep was performed. No sibling branch or main is writable in this assignment.

## First exact falsifier

For every integer d>=2 take P=x+y^d and Q=y. Then J(P,Q)=1 and on the actual generic fibre x=p-y^d,

    [C(x,y):C(P,x)]=d,
    dx/P_y=(-d*y^(d-1)dy)/(d*y^(d-1))=-dy.

The degree statement follows either from the degree-d rational map y -> p-y^d or Eisenstein at x-p for Y^d+x-p over C(p)[x]. This cover has actual ramification of index d at y=0, although the primitive -y is an original polynomial. The inverse is A(U,V)=U-V^d, B(U,V)=V; all four compositions are identities by substitution.

Thus BOTH proposed assertions 'polynomial primitive implies projection degree one' and 'polynomial primitive rules out genuinely ramified generic x-cover' are false in their literal formulation, including degree two. U1 instead bounds the x-degree of its branch polynomial; it never proves that the x-projection has degree one.

An infinite Puiseux expansion is likewise not a polynomiality obstruction: an algebraic coordinate y itself can have an infinite Puiseux expansion while Q=y is polynomial.

## Current question and guards

ESTABLISHED: original-fibre identity dQ=-kappa dx/P_y; smoothness of the affine generic fibre from the unit Jacobian; the exact falsifier above; mandatory packet at the stated scopes.
FIRST GAP: turn the coupled higher-rank connection plus original polynomial lattice into a LEGAL source-coordinate reduction, rather than prohibit ramification itself.
FALSIFIERS: shears, composed shears, arbitrary-index affine branch points, nonconstant-leading-coefficient charts, and P1's unbounded moment ladders.
FORBIDDEN INFERENCES: finite support implies finite local series; branch discriminant equals Keller discriminant; generic linear monicization preserves a minimizing y-degree; finite many punctures bounds polynomial pole orders; source-coordinate minimization already supplies a reducing transformation.
CHECK: derive the connection symbolically, solve its local branch equation exactly, isolate the cubic infinity resonance, and test every scoped result by exact polynomial arithmetic. A computation prediction must precede its execution.
