# JC2 project map and research rules

The immutable target is original unrestricted JC2 over C, with all four
polynomial inverse identities, or an exact genuine plane Keller counterexample.
The target remains OPEN. `PLAN.md` is the sole live dashboard.

Every new paper argument is an AUTHOR PROOF until an explicitly independent
review says otherwise. A finite calculation, formal/localized inverse,
conditional criterion or normalized-tail certificate is not terminal progress.

## Working rules

1. Read `PLAN.md`, `docs/target.md`, and the relevant proof-graph node before
   extending a route. Record the first unsupported inference when a route fails.
2. Refresh remote `main` before every write; preserve concurrent work; use only
   ordinary fast-forward writes; never force-push.
3. Keep PROVED HERE, QUOTED/CHECKED, CONDITIONAL, REFUTED and OPEN separate.
   Symbolic replay is not independent mathematical review.
4. Do not claim historical novelty beyond the scoped comparison in
   `research/general-pq-carry-20260911/LITERATURE.md` and `PROVENANCE.md`.
5. Retain every Magnus constant and zero-coefficient stratum unless a proved
   equation removes it. Keep source-root, coefficient and Keller covers distinct.
6. Original polynomial descent must be explicit. Finite normalization over a
   fraction field is not pole regularity over an integral base.
7. External papers/repositories may be read and cited, but unlicensed prose,
   code, tests or figures must not be copied. Follow
   `docs/external-source-and-copyright-policy.md`.
8. Do not start formalization/Palomar work before a paper-level unrestricted
   producer exists and has been independently reviewed.

## Current universal p,q toolkit

Reader map: `research/general-pq-carry-20260911/README.md`.

For

    A=D^p+LD+E,   S=sum_r a_r A^(r/p),

the repository currently has exact author proofs for:

- block placement `k=(p-1)i+p j-r`;
- the universal generating function for all block numerators `F_k`;
- `partial_L F_k=partial_E F_(k+1)`;
- `F_p=-(L/p)F_1`;
- the mixed higher ladder operator;
- Euclidean quotient/Hankel defect recursions;
- a safe actual-Laurent first-tail lower bound;
- the post-scalar differential recursion, in particular `T'_n=0`.

The old leading-degree first-tail proxy is REFUTED and remains only as a control
in `actual-first-orders.md`.

The massive finite-field campaign is complete: 4,089,600 sampled systems and
1,704 verified artifacts produced exactly two modular finite-row survivors.
Exact replay shows both fail at tail order 25 with coefficient `-7/384`.
`search/truncated-survivor-theorem.md` proves the corresponding all-c
characteristic-zero family. These are controls, not counterexamples.

## Current p=6,q=9 frontier

The earlier low-remainder and source-character exclusions remain valid at their
recorded hypotheses. The first open campaign family is beta=9, deg R=16
(s=7), followed by beta=11, deg R=20.

Active files are in `research/next-69-remainder-20260911/`.

### Mandatory correction

The first version of the next-remainder continuation incorrectly set
`[D^6 S_-]_+` and `[D^7 S_-]_+` to zero. That crosses the prescribed scalar
row. The correction is `forced-scalar-correction.md`; the former `s-1` degree
claim in `degree-drop.md` is explicitly RETRACTED.

For n=6 beta the true target is

    T_1=...=T_(n-2)=0,   T_(n-1)=sigma!=0,

so

    [D^6 S_-]_+=sigma t+rho.

Do not reuse any argument that calls the sixth or seventh polynomial part zero.

### Surviving structure

At beta=9,s=7:

    deg Pi=5, deg N=3, deg Q=1,
    R1=(3/8)L^2-DPi,
    R2=LPi-DN,
    R3=LN-DQ.

The valid first-five equations express R1,R2 in the old finite state and express
J linearly in R3, so R3 is the only new Euclidean remainder at this level.

The corrected sixth carrier

    E6=18 Omega D+LH+E Pi+X1+Y1-18Z7
      =-18(sigma t+rho)

forces `B!=0` and gives a triangular long-division system. It determines
coefficients r8,...,r2 of R3 successively, and r1 from sigma. Only r0 remains as
a coefficient-field scalar carry.

The universal post-scalar differential recursion gives `rho=T_n in C` because
A is depressed. This does not yet force r0 to be constant: the other
constant-in-t terms may still vary in the source invariant field.

### Next paper task

Close r0 without renaming the residual hard core. Preferred attempts:

1. combine `rho in C` with source-root characters and the original
   support/descent bounds on the constant-in-t terms;
2. derive a differential equation for r0 from the post-scalar tail recursion;
3. force exact composition/degree reduction before introducing another quotient.

A proof must preserve the deeper correction-series tails: they are not zero;
the Jacobian equation constrains their derivatives.

## Other routes

The actual finite-normalization/boundary route remains an independent second
line. Its unresolved issue is simultaneous control of the actual retained
boundary; coefficient-cover cyclicity is not Keller-sheet monodromy.

The universal original-coefficient radical certificate remains a valid terminal
consumer but has no proved general producer. Closed CX/property-mining,
resultant-squeeze and vacuous Hilbert lanes should not be reopened without a new
theorem or exact falsifier.

## Integration rule

One controller owns claim promotion and the dashboard. Workers and cluster jobs
return evidence only. Preserve marked data, endpoints, boundary components and
residue degrees. If a proposed next lemma merely restates global properness or
normalization regularity, record that and stop instead of calling it technical.

## Executable math-frontier game

`research/game/` is an executable backend for the existing research workflow.
It is not a second proof graph, a replacement for `PLAN.md`, or mathematical
certification. When asked to **play the frontier game**, use the repository's
DISCOVER / FALSIFY / REPAIR / REVIEW / INTEGRATE cycle and the authoritative
current state rather than a prompt-specific snapshot of yesterday's blocker.

Start every executable cycle with:

    python3 research/game/run.py status
    python3 research/game/run.py fast

Candidate mechanisms should make falsifiable predictions before new
computation. Replay them against every applicable frozen control. If two
mechanisms survive, prefer the cheapest exact case on which they disagree over
a generic parameter sweep. A passing finite replay never upgrades evidence to
a universal theorem.

Retracted claims are permanent negative controls. In particular never restore:

- the beta=9 `R3` `s-1` degree-drop claim;
- zero sixth/seventh post-scalar polynomial parts;
- the immediate top-endpoint linear transversality detector corrected in
  `primitive-endpoint-tail-transversality.md`.

Current routes are priorities, not a whitelist. New mechanisms from any
mathematical area are explicitly encouraged if they attack a load-bearing gap,
preserve the unrestricted terminal quantifiers and original descent data, avoid
recorded forbidden inferences, and survive the applicable controls. The
repository should constrain known errors, not imagination.

**Mandatory diversification:** after two serious cycles on the same mechanism
ending in `NO_DELTA`, `RETURNS_TO_HARD_CORE`, or the same uncontrolled premise,
stop extending it. Generate at least three genuinely different mechanisms or
abstractions, state discriminating consequences, and use the cheapest exact
test or theorem check to choose among them. Reopen the incumbent only when a
new prerequisite directly addresses its recorded obstruction.

**Persistent mission loop:** a theorem, scoped obstruction, counterexample to
one route, successful experiment, commit, or push is a checkpoint, not a stop.
After every genuine mathematical delta: integrate it, run applicable checks,
commit/push, recompute the first unresolved dependency from the terminal JC2
mission, and continue. Stop only at a fully integrated proof of original JC2,
a verified genuine Keller counterexample, or a precisely identified external
input that is unavailable and leaves no executable mathematical route.

If execution/session limits end the run before terminal closure, push all sound
progress and leave the authoritative frontier with the exact restart action.
