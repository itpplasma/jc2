# Uniform continuation: source transport, aggregate polars, and actual mate data

19 September 2026. AUTHOR-SYNTHESIS / REVIEW PENDING.
Research snapshot inspected: `515122095f70e43cec7381d4fa332ddb9abf1cb6`.
This is mathematical task guidance subordinate to PLAN.md, not a second
live dashboard, a new JC2 theorem, or an independent review. Identities below
are proposed derivations from classical results; their application to the full
native RNS family remains OPEN. No novelty is claimed for classical identities.
The companion `check_uniform_bridge_guidance.py` checks small examples and
algebraic eliminations only, not geometry or unrestricted source coverage.

## 0. What the coordinator should change

The instructions already settle model routing and evidence discipline. The
missing guidance is the intermediate mathematics between the large goals.
Work on four concrete objects rather than another catalogue of partitions:

- U1: aggregate relative-polar intersection and delta, including ramification;
- U2: a component-count-free polar/ramification identity for the actual mate;
- U3: prefix-retaining native source-to-chart maps and their true jet image;
- U4: local finite-algebra norms and native compatibility certificates.

Use one geometry agent for U1/U2, one source-transport agent for U3, and one
native-algebra agent for U4, with an integrator and fresh reviewers. Run existing
base/evidence repairs alongside these, not as an indefinite research embargo.
AUTHOR-PROOF remains usable for explicit conditional exploration. Preserve the
owner's separate Luna and live-set cross-model review policy; Astra is never a
reviewer. Do not rerun completed tasks when newer main has already solved them.

Every assignment ends in a proved lemma, an exact counterexample to its stated
hypotheses, or an explicit first missing implication. A standard identity is a
useful interface, but is not a new JC2 restriction merely because it is uniform.
A single genuinely decisive uniform inequality could suffice: do not require
an unbounded *number* of independent equations as a necessary form of proof.

## U1. Replace branchwise Morse guesses by an aggregate polar formula

### Hypotheses and exact target

Work over C. Let `f_c(s,v)=Psi(s,v)-c*s^M` define a reduced curve germ through
(0,0), with M>=1 and `s` not dividing f_c. Set

    F = partial_v Psi = partial_v f_c,
    m = i_0(f_c,s) = ord_v Psi(0,v),
    J_c = i_0(f_c,F),
    b_c = number of local irreducible branches of f_c.

The transverse order m is NOT necessarily the total multiplicity. Require
finite intersections; include the regular case F a unit, when J_c=0.
The classical relative-polar identity, with g=s, gives

    J_c = mu(f_c) + m - 1.

Combining it with the characteristic-zero Milnor formula gives

    2*delta(f_c) = J_c - m + b_c.                 (U1)

This works for ramified/non-Morse curves. It is NOT the invalid assertion
`delta=floor(N_gamma/2)` for an individual ramified polar branch.

### Connect the existing branch-labelled lemma

For all normalized nonvertical branches gamma of F=0, retain the polar
multiplicity e_gamma, ramification n_gamma, finite Euler contact N_gamma,
and resonant value K_gamma from R30 notes 44/45. Define

    nu_gamma(c) = N_gamma             if N_gamma < M*n_gamma;
    nu_gamma(c) = N_gamma             if N_gamma > M*n_gamma and c=K_gamma;
    nu_gamma(c) = M*n_gamma           if N_gamma > M*n_gamma and c!=K_gamma.

Then the proposed adapter is

    J_c = sum_gamma e_gamma * nu_gamma(c),
    sum_gamma e_gamma * n_gamma = m-1,
    2*delta(f_c) = sum_gamma e_gamma*nu_gamma(c) - m + b_c.    (U1a)

Prove the normalization/intersection identities, not just the arithmetic.
There is no extra division by n_gamma in J_c. The conjugate Puiseux sheets
and the normalized parameter valuation already account for one another.
Infinite N, a vertical/common component, nonreduced f_c, and missing boundary
charts are separate cases; do not give them a finite intersection number.

### Mandatory controls

1. `f=v^2+s^k`: J=k, m=2, b=gcd(2,k), so delta=floor(k/2).
2. Existing ramified control `f=v^4/4-s^2*v`: J=8, m=4, b=2,
   hence delta=3, NOT floor(8/2)=4.
3. Family `f=v^m/m-s^k*v`: J=m*k, b=1+gcd(m-1,k).
   Compare against binomial-curve delta plus its intersection with v=0.
4. Smooth germ, reducible germ, a repeated polar factor, nonreduced f, and
   a forbidden s-component. Explain which hypotheses apply or fail.

Deliver a general local lemma and a source-adapter checklist. Do not describe
all ramified delta conversion as an entirely new conjecture: (U1) is classical
once its hypotheses and the all-branch adapter are actually established.
Neither U1 nor its controls establish a global native contact-capacity bound.

## U2. Eliminate genus and boundary branch counts before estimating them

### Precise setup

Take an actual polynomial Keller pair and a fiber C={P=c}. Let its reduced
closure in a chosen smooth projective surface be Cbar, with no components
contained in the boundary. The affine curve is smooth; justify this from the
Keller condition. Write B=Cbar\C, a finite set. Normalize all components.

For each p in B choose regular local coordinates (s_p,v_p) and a reduced
local equation f_p with s_p not dividing f_p. Define

    J_p = i_p(f_p, partial_(v_p) f_p),
    m_p = i_p(f_p,s_p),
    b_p = number of local branches of f_p,
    p_a = 1-chi(O_Cbar).

At each boundary point one needs the polar of its ACTUAL reduced local fiber
equation. At a corner where the fiber is `Phi-c*s^A*v^B`, its v-derivative
can depend on c. Do not substitute the fixed Psi_v from a different chart.

Q restricts to a nonconstant function on each affine component because dQ is
nonzero along the tangent direction. Let d_c be the sum of its projective map
degrees. At every normalized boundary point q with finite Q-value put
`e_q=ord_q(Q-Q(q))`; at a pole use `e_q=-ord_q(Q)`. Keep the two sets separate.
Do not identify d_c at every special c with a global field degree without a
separate conservation argument.

### Derivation to review

For R global components, normalization gives

    sum_j g_j = p_a + R - 1 - sum_p delta_p.

If n_B=sum_p b_p and E_fin=sum_(finite Q boundary points) e_q, pole degrees
sum to d_c, and summed Riemann-Hurwitz gives

    2*sum_j g_j - 2*R
      = -2*d_c + (d_c + E_fin - n_B).

Insert U1 at every boundary point. Since the affine curve is smooth, there
are no omitted affine delta terms. The component and branch counts cancel:

    d_c = 2 - 2*p_a + sum_(p in B)(J_p-m_p) + E_fin.          (U2)

This exact candidate interface may avoid separately bounding every b_p or R
in an initial necessary-condition test. It does NOT eliminate the need to
prove reducedness, include all boundary points, or determine the actual data.
For a non-Keller control with smooth affine C and nonconstant Q, add
`+R_aff`, the sum of affine ramification e-1, on the right. If the affine
curve is singular, the corresponding normalization/delta corrections are
also required; do not use the smooth-affine formula.

### Controls and useful next question

- Coordinate fiber P=x,Q=y: p_a=0, one smooth boundary point with J-m=-1,
  E_fin=0, so d=1.
- Smooth hyperbola xy=1, Q=x^k: p_a=0, two smooth boundary points,
  sum(J-m)=-2, E_fin=k, so d=k. This is a curve control, not a Keller pair.
- P=x,Q=y^k for k>1: R_aff=k-1 is essential; omitting it gives a false result.
- Common-power Q on a P-fiber is constant: the map-degree formula is
  inapplicable, not a contradictory control.

Compare U2 symbolically with existing R19 Euler arithmetic and R27 trace
relations. It is a recombination of classical identities, not presumed
independent information. Its value is that U1 supplies the P-side terms and
actual Q expansions supply E_fin and d_c. The next discovery task is to obtain
an independent native restriction on those quantities, or prove that this
route is redundant and move on.

A sharper experiment is VARIATION across a generic fiber and a labelled
special fiber: subtract U2. On a proved flat fixed-divisor compactification,
p_a is constant. Retain changes in d_c, E_fin, the boundary points and J-m;
never silently set the degree defect to zero. Ask whether native coefficients
can realize the polar jump and the mate-ramification jump simultaneously.
If this adds nothing beyond the known exactness relations, stop calling it a
new obstruction. Reuse the adapter in the R28/trace programme instead.

## U3. Keep the common prefix instead of wishing it away

The live normalization review proves a diagonal scaling under a maximal-span
face/direct-row hypothesis. It does not remove a nonconstant common prefix.
Do not repeat diagonal scaling or identify a formal chart change with an
original-plane polynomial automorphism.

In the primitive (1,2) chart use, literally,

    x=T*Z, y=T^(-2)*Z^(-1), Z=h(T)+T^Delta*W,
    x^i*y^j = T^(i-2j) * (h(T)+T^Delta*W)^(i-j).     (U3)

Here h(0)!=0. Negative powers of Z are valid in this local Laurent/formal
calculation, not automatically in C[x,y]. Keep the original source rectangle
and linked coefficients attached to this map. Its Jacobian is

    J_(T,W)(P,Q) = kappa*T^(Delta-2)/(h(T)+T^Delta*W).

Re-derive the sign and power independently. Thus the full source equations
can be transported with h retained. For finite coefficient calculations,
derive the needed precision of h from the smallest Laurent T-exponent of
the actual support, adding the precision loss of any derivatives. Never set
uncomputed prefix coefficients to zero.

Two prefixes differing by O(T^Delta) can be related by a formal W-translation
at this scale. A lower-order difference would require negative T-powers in
W and does NOT define that formal chart automorphism. This is exactly the
normalization obstruction to check, not a reason to discard those sources.

Return one of three outputs:
A. a legal global source/target operation with inverse and support transport;
B. a prefix-retaining extension of the source family with a faithful local
   map and a theorem valid uniformly in the extra coefficients;
C. an exact source showing the prefix-free hypothesis is genuinely special,
   with the first downstream inference that needs enlargement.

B is often preferable to forcing A. A valid local transformation may preserve
an intersection number while changing the accessible coefficient image: prove
both facts separately. Test every proposed generalization against the existing
arbitrary-depth shadows without treating them as full Keller pairs.

## U4. Native compatibility over the real coefficient ring; all-branch CAS

### First reconcile the literal cofactor notation

At the inspected snapshot note 44 prints the last factor of A0 as
`u^2-S*(u-a)+Pi`. The original note 24 instead uses
`t^2-S*t+Pi`, with t=u-a. These are different for a!=0. The matrix below
uses the latter: its quadratic coefficients at the two marked roots are Pi
and R=1-S+Pi. Using the former would give a^2+Pi and (a+1)^2-S+Pi.
Have Luna repair the note's source spelling, audit its review and refresh the
appropriate evidence after checking nonzero-a controls. The abstract local
valuation identity does not depend on this typo, and the actual note-24
matrix should not be discarded. Do not silently translate the global source.

### Stop using a generic rank count as an obstruction

The actual q3 lower-contact matrix in note 44 has determinant
`b*(1-S)/(2*Pi*(1-S+Pi))`. It is invertible on the generic chart. There is
NO lower-order Hermite cokernel there. Later nonlinear contacts or global
fiber restrictions, not a wished-for left-null vector, carry the information.
The nonempty g5 controls are mandatory regression tests.

For a general source, build the coefficient ring R with earlier equations
I_<, native support, prefix data and the legal divisor D. Only when the next
system really is affine in unused native coefficients write

    A_j*z_j + b_j = 0 over (R/I_<)[1/D].

Find an exact left syzygy ell*A_j=0 and evaluate ell*b_j. A useful certificate
has ell*b_j equal to a legal unit times a nonzero power of the native residual
scalar, modulo I_<. Clear all denominators and record the actual identity.
If no affine block exists, use the honest polynomial system instead.
Generic rank over Frac(R) says nothing about omitted rank-drop strata.

If compatibility vanishes identically, retain the residual locus; do not
create extra jet demands unsupported by the source. If an added equation
vanishes identically on a surviving component, there was no descent.
Noetherian stabilization proves eventual stabilization at fixed support,
not a useful all-degree contact bound. Need an explicit support-dependent
bound and a global consumer, or a genuinely uniform structural identity.

### Finite local algebra instead of repeated Puiseux expansions

On a chart where F=Psi_v is v-regular of order m-1, prepare
`F=unit*W_F`, with W_F distinguished and monic over C[[s]]. Then

    A = C[[s]][v]/(W_F)

is finite free of rank m-1. Multiplication by f_c has a matrix M_(f_c), and

    det M_(f_c) = Norm_A(f_c) = Res_v(W_F,f_c),
    ord_s(det M_(f_c)) = i_0(F,f_c)                 (U4)

when finite. This counts all local polar branches, including multiplicities.
Prove the local-factor/Weierstrass adapter; the raw resultant of a larger
polynomial can also count unrelated roots or a leading-degree degeneration.

For fixed source data, expand this determinant in s with coefficients in c.
The roots of its first nonzero coefficient in c identify candidates where
intersection order jumps; specialize there and recompute. This stores fiber
labels algebraically instead of solving separately for every Puiseux branch.
The degree in c is at most the finite algebra rank. Handle identically zero
coefficients and common components explicitly. A determinant zero modulo
s^N proves only order >=N, not infinite contact.

Use multiplication matrices/sparse truncated series for discovery; export
factorization, Bezout or ideal-membership identities for independent checking.
For complete-intersection tests retain all source parameters and avoid a full
lexicographic basis until dimension and suitable low-degree pivots are known.
Do not remove repeated factors when their multiplicities carry intersection
length. A finite-field unit ideal does not certify characteristic-zero
emptiness without rational reconstruction and exact replay.

## 5. What to do when these identities remain compatible

Do not turn U1/U2/U4 into an ever-growing list of identities with no consumer.
The real target remains a restriction that legal native data cannot satisfy.
If all numerical genus/ramification constraints are compatible, return to the
existing R28 relative differential on the generic P-fiber:

    eta_P = -dx/P_y = dy/P_x,       d_(relative) Q = kappa*eta_P.

Residues detect only one obstruction to exactness. Identify whether an actual
second-kind/de-Rham class or polynomial descent obstruction remains; do not
claim zero residues produce a primitive. Reuse the existing R28 interfaces.
If tracing functions via Q, keep principal parts grouped by the SAME finite
Q-value; do not assume Tr(x) or Tr(y) is polynomial unless integrality has
been proved. Otherwise polynomial trace would smuggle in properness.

The required next experiment is small and exact: derive one new native
condition not implied by the current equations, or exhibit compatible native
control data and state why this proposed condition cannot close the route.
Do not invent a polynomial mate for an already-excluded P-only packet.

## 6. CAS execution contract and senior-review checks

Predict what each result would prove before running it. Analyze low-degree
variables, positive-dimensional components, legal slices and saturation first.
Return-code semantics, real versus complex solutions, parser canonicalization,
degree-drop specialization and transitive input hashes are separate tests.
Freeze a completed computation, not a guessed PASS. Export exact identities
for Lean; a source-to-identity implication remains a separate theorem.

The previously reported sixfold failure has already been repaired in the
inspected tree: direct Hensel expansion gives gamma_2=P2/4, and the script now
asserts gamma_2-P2/4=0. Its final cubic relation is reduced by polynomial
remainder rather than structural substitution. Do not assign that old fix
again. This observation is not a new review of the entire sixfold theorem.

On an alleged new result ask: which exact source hypothesis did the decisive
step use? Could the same proof also exclude a known submersion or a truncated
shadow? Are different fibers being summed? Were ramification and multiplicity
interchanged? Does an ideal contain one in the correct coefficient ring? Is a
family example being mistaken for a uniform applicability proof?

## 7. Ledger entries, progress tests and escalation

Use PLAN.md for live priority; record mathematical outcomes in the canonical
graph/ledgers after their actual derivation. Suggested outcome records:

- U1 relative-polar delta adapter: hypotheses, classical source, ramified test,
  local-to-global scope still absent; useful even if the global route changes.
- U2 branch-count cancellation: exact conditional identity; novel restriction
  OPEN until native independence is established. Retire as a discovery lane
  if it merely reproduces the R19 identity, while retaining the adapter.
- U3 prefix transport: explicitly identify which native hypotheses were proved
  rather than built into the parameterization.
- U4 native coefficient image/norm: actual coefficient ring, localization,
  rank strata, target residual and source reconstruction certificate.

Each record states success, first unsupported implication, tested controls,
consumer, verification command and evidence scope. Do not introduce proved
nodes for this guidance. Classical facts, author deductions, exact controls,
and open uniform restrictions are different evidence layers.

After two materially different serious Luna approaches to the SAME missing
implication and a repair cycle yield no productive continuation, send Astra
the compact mathematical packet; do not keep raising CAS timeouts. Replan
immediately if a control defeats the central implication. Astra proposes new
mathematics or architecture, never certifies it. Fresh Luna reviews follow,
and the separate cross-model publication review policy stays unchanged.

Scaffolding in ../jc2-formal may proceed in parallel: U1/U2 arithmetic adapters,
finite-algebra norm identities and prefix substitution are stable targets.
Keep geometric/source hypotheses visible. Neither more Lean modules nor one
non-laboratory example establishes a uniform theorem. No completion probability
or publication-novelty estimate is part of this guidance.

## 8. Primary-source interfaces checked for this handoff

- Gwozdziewicz--Lenarcik--Ploski, arXiv:0901.1552v1, Lemma 2.1 and
  Property 2.4; Section 7 concerns pencils f-t*l^N. Read the actual prescribed-
  polar statement, not only a generic-polar reformulation. U1 uses g=s.
- Hong Duc Nguyen, arXiv:1412.5007, abstract: characteristic-zero
  mu=2*delta-r+1 and the distinction from positive-characteristic corrections.
  Abstract-level confirmation here; consult the full primary argument before
  adding a new imported theorem entry requiring a proof-level audit.
- Stacks Project tag 0C1R: normalization quotient supported at singularities,
  with its lengths equal to local delta. U2 applies Euler characteristic to
  that sequence, allowing a disconnected normalization.
- Stacks Project tag 0C1B: Riemann-Hurwitz for nonconstant generically etale
  maps of smooth projective curves; characteristic zero gives e_q-1.

These supply classical inputs, not native RNS applicability or a JC2 theorem.
The finite-algebra norm argument follows by multiplication matrices and
length over the DVR; have Luna prove that adapter rather than treating a CAS
resultant order as a geometry proof.
