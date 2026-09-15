# R7-H9 nonprimitive termination: positive-defect descent

15 September 2026. GPT-6 Astra Pro. Checkpoint 1: **AUTHOR PROOF**, unreviewed,
for the arithmetic lemma below. Termination and universal collapse are not
claimed at this checkpoint. No status on main/max is changed.

## Working packet and provenance

TERMINAL CLAIM: finite exact continuation of a nonabsorbable strict first
edge to a primitive obstruction or an explicitly classified source contact,
with the SAME complete F,G and all original polynomial-image/endpoint marks.
ESTABLISHED INPUTS: main R3-H9 Theorem 1 (complete rational source extraction)
and its three Opus reviews; the complete-pair formal category of Theorem 5.
FIRST GAP AT THIS CHECKPOINT: prove that an actual strict edge always has
an admissible positive-defect next vertex/root, rather than assuming one.
FALSIFIER: a positive-defect transition violating the identity or its tie
stratum; a source-soluble edge with no admissible next choice.
FORBIDDEN: gcd(m,n)=1 implies primitive vertex; rational remainder inherits
G's endpoint; finite tests prove universality; selecting a generic root/minor.
CHECK: check_r7_h9_nonprimitive.py. P1--P4 were frozen before execution.

Base main=max: 62278980268ee769e6295d32f57037064457132f. Read AGENTS.md,
PLAN.md, packets/preamble.md, packets/r3-h9-universal-pole-lemma.md and the
H9 route-(b) material. The requested R6 coupled-lattice appendix is a
21-line summary on worker/r6-h9-coupled-universal-gpt-5-6-sol-20260915, not
on main. The full argument is r6-h9-coupled-atlas-gpt-6-astra-pro-20260915.md
on worker/r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914. No main R6-H9
review was present. Neither artifact is silently promoted to reviewed status.
Also inspected r7-h9-contact-index-gpt-6-astra-pro-20260915.md on the separate
r7 fractional-contact branch and r7-h9-contact-divisor-cut-astra-20260915.md
on the r3 H9 branch; their contact bounds are not presented as new here.
The other current r7 lanes concern bc-squarefree, finite colength, and mixed
origin rows. Only this worker's new note/checker are written.

## 1. The defect and the complete physical edge

At a common normalized vertex (W,E), let p>=0 be the CURRENT source degree.
Set Z=(p+1)E-W. Source degrees must be updated after every chart transition.
For a positive primitive normal (-a,b), a,b>=1, write the actual common
homogeneous root as

    Q(delta,t)=delta^k*t^l*q(delta^b*t^a),
    q(0)!=0, R=deg q>=1, k>=0, l>=1,
    W=l+aR, E=k+bR,
    D=bW-aE=bl-ak>0, T=(p+1)b-a>0.                 (1)

This is the entire physical exponent lattice, not an F-only face ansatz.
It applies after the strict source gap has forced the two faces to be
Q^m,Q^n by coprimality and unique factorization. Missing interior terms
of q and all its multiple roots are allowed.

The lower vertex of the same edge is (l,k). Under the exact substitution

    delta=tau^(-a), t=tau^b*v,                       (2)

Q=tau^D*v^l*q(v^a). At a nonzero root gamma of q(v^a) of multiplicity r,
1<=r<=R, the recentered complete pair has normalized vertex (D,r) and
source degree p'=T-1. Negative t rows are pulled back in full, not deleted.

**Lemma 1 (well-founded defect).** Put Z0=(p+1)k-l and Z'=Tr-D. Then

    Z-Z0=TR,
    Z-Z' = ((b-1)D+Tk)/b + T(R-r).                   (3)

Thus Z0>0 gives 0<Z0<Z. Whenever Z'>0, the lexicographic pair (Z',D)
is strictly smaller than (Z,W). Equality Z'=Z occurs exactly when
b=1, k=0, r=R; in that case D=l<W. No coprimality of W,E or squarefreeness
of q is assumed.

Proof. Substitute W=l+aR and E=k+bR into Z. This gives Z=Z0+TR.
Subtract Z'=Tr-D and use bl-ak=D to obtain (3). Every term in its right
side is nonnegative. Equality requires b=1,k=0,R=r since D,T>0, and then
W=l+aR>l=D. All quantities used in the lexicographic order are integers.
This is a universal arithmetic proof, not induction inferred from a table.

The source transport is direct: det d(delta,t)/d(v,tau)=a*tau^(b-a-1),
so c(delta)t^p becomes a*c(tau^-a)*v^p*tau^(T-1). At gamma!=0 its leading
coefficient is a*c(0)*gamma^p!=0. In particular p' is not left equal to p.

## 2. Scope and controls at checkpoint 1

The lemma does NOT assert that q, gcd(W,E), or divisor content decreases.
It proposes a different ranking function and leaves the next-choice lemma
as a real obligation. It never assigns the original opposite endpoint E_-
to a commuting subtraction or to a face. An actual marked pair remains
unchanged, with all constraints transported through the recorded maps.

COMPUTATIONAL EVIDENCE: 56,767 exact checks PASS in 0.286 seconds (SymPy).
They include 24,733 positive-root transitions, 286 equality/tie strata,
7,272 positive lower-vertex transitions, direct coordinate determinants,
injective negative-row exponent transport, and physical rational companions
at every r=2,...,6. These finite checks support no extra universal claim.

Rational hostile controls are those of R6 section 14.1: for r>=3,
B=t*(delta^r*t-1)^(r-1) and its rational U have J(B,U)=1; for r=2 use
B=t*(delta^2*t-1)^3 and U=delta/(delta^2*t-1)^2. Their actual poles at
nonzero angular roots survive. They are not regular complete marked pairs
and are not falsely excluded by a source-only assertion.

FIRST GAP: the admissible-next-choice lemma for the same complete pair,
including a proof that the positive-defect region cannot end silently at
a zero-degree boundary. After that, classify and continue source contacts.
No repository-wide gate or independent review has been run.
