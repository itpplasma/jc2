# R17 RNS terminal solver: working packet

Prepared 17 September 2026 from current main `8176093b`.
Assigned branch: `worker/r17-rns-terminal-solver-20260917`.
Mode: DISCOVER, with exact falsifiers before any promotion. `PLAN.md` remains
the dashboard. The integrated U5/C0 reduction is taken at its recorded scope;
this run attacks its full remaining equation without repeating the fan or
literature audit. No sector exclusion or proof of JC2 is asserted at startup.

## Frozen question and predictions before computation

TERMINAL CLAIM: prove that the complete RNS system has no complex polynomial
solution for all integer parameters below, or produce one exact solution and
independently verify the resulting native Keller map and its noninvertibility.

ESTABLISHED INPUTS: U5's explicit positive-face/root, radial and guarded source
shear arguments, with the written C0 checkpoint-7 review; the exact Jacobian
identity; the degree theorem for actual plane polynomial automorphisms. C0's
review and bounded regressions do not prove the missing RNS assertion.

FIRST GAP: control simultaneous polynomial termination of the nonlinear
coefficient rows, with every resonant kernel coefficient retained. Neither the
congruence modulo a monomial nor exactness of every formal coefficient closes
this gap. The transfer from RNS to U2's one-unsaturated-row class is also absent.

FALSIFIER: a missed edge/axis coefficient, a discarded primitive-root kernel
mode, a false polynomial-descent implication, or an exact RNS solution defeats
the corresponding reduction or no-solution mechanism.

FORBIDDEN INFERENCES: a finite support calculation is not an unbounded theorem;
one prime is not characteristic zero; common powers are not coordinates;
formal/rational primitives are not polynomial mates; U2's divisibility guards
are not consequences of rectangular support; no unknown coefficient may be
divided out without keeping its zero stratum.

CHECK: consume the integrated reduction without replaying its fan/literature
audit; reconstruct each sparse coefficient independently by differentiating
the full native P,Q; check edge/axis and nonprimitive-root modes; preserve the
known nonconstant-Jacobian and rational-pole controls. Expected outcome is a
faithful compiler and bounded PASS reports, not an emptiness certificate.
Before elimination, record the reductions, census and precise prediction.

## Exact input and the support correction

Let `u,v >= 1`, `u != v`, `1 < r < s`, `gcd(r,s)=1`, and
`beta,kappa in C*`. Put `H=x^u*y^v` and

    P=H^r+U, Q=beta*H^s+V.

The allowed supports are the **closed** integer rectangles

    supp U subset {0,...,ru} x {0,...,rv} minus {(ru,rv)},
    supp V subset {0,...,su} x {0,...,sv} minus {(su,sv)}.

Edges and axes are included. "Strictly below every positive weight" removes
only the top corner, not the boundary of the rectangle. No condition
`gcd(u,v)=1` is imposed. Source exchange permits an optional `u<v` convention;
the compiler accepts either orientation.

Target translations remove the two constant coefficients without loss:
`U(0,0)=V(0,0)=0`. The first leading coefficient is already normalized to one
by the reduction. Keep beta and kappa as variables, with separate exact unit
equations `beta*beta_inv-1=0` and `kappa*kappa_inv-1=0`. This avoids any further
source scaling, algebraic-root choice or unrecorded division.

After these translations the variable count is exactly

    (ru+1)(rv+1) + (su+1)(sv+1).

This is a baseline census, before sparse elimination. Expected Krull dimension
is unknown; emptiness is the target, not an input assumption. Further source
normalizations or target shears require explicit inverse maps and support
checks before they can reduce the census.

## Diagonal Hamiltonian operator and complete rows

Define `E=u*y*partial_y-v*x*partial_x` and
`K=r*V-beta*s*H^(s-r)*U`. The exact equation is

    x^(ru-1)*y^(rv-1)*E(K) + J(U,V) = kappa.           (1)

It follows directly from `J(H,x^i*y^j)=(u*j-v*i)*x^(u+i-1)*y^(v+j-1)`.
This identity is a useful representation of the existing full defect, not a
new no-solution theorem.

Writing absent coefficients as zero, the coefficient at `x^a*y^b` is

    (u*(b+1)-v*(a+1))
      * (r*V[a-ru+1,b-rv+1] - beta*s*U[a-su+1,b-sv+1])
    + sum_{i+k=a+1,j+l=b+1} (i*l-j*k)*U[i,j]*V[k,l]
    - kappa*delta[a=0,b=0] = 0.                      (2)

Keep all nonzero rows through `a=(r+s)u-1`, `b=(r+s)v-1`.
The top-top contribution is identically zero and may be omitted only as that
identity. Every equation has degree at most two in the coefficient variables,
including both unit equations.

For fixed P and fixed nonzero kappa, the unsaturated mate equations are affine
linear in the full Q block, including beta. A left-null vector against a
nonzero right-hand side is an exact fixed-P obstruction. Failure for finitely
many P does not exclude the simultaneous family. Rank-drop strata and beta=0
solutions of the linear relaxation must be treated before saturation.

If `g=gcd(u,v)`, the kernel is

    ker E = C[x^(u/g)*y^(v/g)].

The resonant rows in (2) have `u*(b+1)=v*(a+1)`. Their linear term vanishes,
but the mixed bracket still constrains them. Keep all kernel constants and
primitive-root powers, including those that are not powers of H itself.
Equation (1) also forces `J(U,V)-kappa` to be divisible by
`x^(ru-1)*y^(rv-1)`. After division, all resonant coefficients of the quotient
must vanish. These are necessary image conditions; K must still be the SAME
combination of U,V in (1), so free solvability for K is not sufficient.

## Why this is the preferred route

RNS retains both completeness (through the scoped U5/C0 minimal-pair reduction)
and an exact negative terminal outcome. The support bounds force degrees
`r(u+v)` and `s(u+v)`, neither dividing the other. A solution therefore cannot
be a polynomial automorphism by the actual-automorphism degree theorem:
Bonnet--Venereau, section 5 of
https://arxiv.org/html/0808.1821v1. This theorem is applied only to rule out
automorphy of a candidate after the constant-Jacobian identity is verified.

The best positive attack is a uniform obstruction in (2), combining the two
axis-strip congruences, the resonant channels and highest-row termination.
The first concrete obligation is a normal form or syzygy valid with several
unsaturated rows, including their interactions. It must either force a
nonzero unit coefficient to vanish, or give an explicit legal degree-lowering
operation on every hypothetical survivor. There is no such theorem yet.

U2's multiple-row/trace-dual route is the useful secondary input: consume it
only after proving its literal hypotheses from surviving RNS components.
Generic positive-weight navigation is exhausted in this form. The Poisson
surface remains a sufficient counterexample source, but its exclusion would
not by itself cover arbitrary plane Keller maps; its original two-root,
two-sided surviving classes remain open. Local residue/different or boundary
data alone already have documented controls, so these are supporting tools.

No credible time-to-proof estimate follows from this reduction. It isolates
the remaining difficulty; a reformulation equivalent to JC2 may remain hard.

## Bounded preparation and next execution

Calibration parameters: `(u,v;r,s)=(1,2;2,3),(2,3;2,3),(2,4;2,3),(1,2;3,4)`.
They check different orientations, primitive-root modes and exponent ratios.
The smallest `(1,2;2,3)` has a quadratic coordinate in x; once the recorded
quadratic theorem is independently accepted it is already excluded. It is a
compiler control, not evidence of counterexample discovery potential. Do not
assume a low-degree theorem outside its audited scope.

Next execution starts with symbolic sparse reductions and rank strata. Only
after recording the reduced system census, exact equations, predicted outcome
and certificate format should modular geometry go to the clusters. Reconstruct
and verify characteristic-zero certificates separately. A candidate immediately
switches to independent polynomial/Jacobian/noninvertibility verification.
Repeated finite emptiness switches to extracting a parameter-uniform identity.
No degree escalation is justified merely by access to more cores.

Cluster access and existing Slurm wrappers are inherited from the HC1/X1-ERT
archives. The relay is mailuefterl (`192.168.178.28`), then faepmac1 as transit,
then the cluster; keys remain on the user's hosts. Preparation must report any
connectivity limitation without representing unsubmitted jobs as running.

## Direct-attack predictions, registered before the R17 checks

1. The bracket shifts resonance by `v-u`: the product of sectors lambda,mu
   contributes to lambda+mu+v-u. The resonance projection of `E(U)*V` must
   vanish as a polynomial in the primitive monomial. The compiler should
   agree with independent native differentiation for every retained row.
2. The low x-rows satisfy a Bezout recurrence. Its unrestricted polynomial
   map is surjective once the axis derivatives are coprime; free kernel
   polynomials remain, so bounded support is an essential further condition.
3. For all allowed parameters, `U=x,V=y,kappa=1` passes every Hamiltonian
   cokernel test but fails the full equation with its prescribed W. Thus
   quotient-image tests alone cannot be the universal no-solution proof.
4. For the fixed-P family `P=x+H^r`, a chain of native coefficients forces
   an infinite nonzero ray in Q. A rational left-kernel certificate should
   exclude every permitted rectangle uniformly in u,v,r,s. More generally,
   for coprime positive A,B and nonconstant f, `P=x*f(x^A*y^B)` has no
   polynomial Keller mate by its signed-weight sector. This is a scoped
   no-mate theorem, not coverage of arbitrary U.
5. Search for a broader obstruction only after testing the multiple-sector
   terms that break the fixed-P chain. A surviving full component is kept,
   rather than deleted by a convenient normalization.
