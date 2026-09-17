# R12-08 escape / ramification / geometric degree working packet

Base: `4e547206fa4cb54efb3dbe521851959da1bd8575` (main, rechecked before commit).
Branch: `worker/r12-08-escape-ramification-mu-20260916`.
Status: AUTHOR-PROOF packet delivered; universal terminal exclusion remains OPEN.

## Terminal claim and result
The mission is an all-degree theorem excluding every terminal Keller
nonautomorphism. This run does not establish that terminal claim or mu<=2.
It supplies complete all-degree proofs of the exact cyclic quotient/passport
restriction, the sharpened degree lower bound, and a source-intersection
exclusion, together with a repaired deep-escape theorem.

## Delivered statements
See `01-all-degree-theorems.md` for all notation and hypotheses:

    s=gcd(H,{j>R : A_j!=0}), i=gcd(s,R), q=s/i,
    delta=D/i, o=H/s,
    q | gcd(m,nE-1) OR q | gcd(n,mE-1),
    mu >= delta*mnE/q = DmnE/s,
    oE <= U-1,
    gamma >= E*(o+floor((m+n)*delta/q)+1) >= 3E.

The q=1 bound is gamma>=(m+n+2)E. Every violation excludes that
terminal state in all degrees. The generic escape sheet-loss bound is
unconditionally lambda_Gamma<=mu-1; covered escape rows have H-R=i*e_B.

## First remaining gap
Prove a global opposite strict inequality, or another obstruction coupling
escape and polar-contact divisors, for every actual marked Keller state that
survives these restrictions. No such universal coupling is claimed here.
The all-degree curve controls and the polynomial non-Keller sharpness example
in `02-controls-and-scope-audit.md` identify exactly why the coarser inputs fail.

## Evidence and checks
`python3 check_escape_ramification.py`: PASS, 34 exact checks, including a
separate Fraction-based sparse polynomial oracle. Actual output is in
`verification.json`. These checks are regressions, not the universal proof.
Independent proof review and the full repository gate/freeze were not performed
in this run and remain required before promotion. H9/H10/JC2 remain OPEN.

## Provenance and forbidden inferences
Read main AGENTS/PLAN/graph/integration and the relevant Fable/Sol R11 sources.
Do not equate escape and contact divisors, omit inertia, assume a Galois Keller
extension, assume rational globalization, or replace the literal source ring
by a fraction-field span. Do not treat the non-Keller control as a counterexample
to JC2. Main and sibling branches are not changed by this worker.
