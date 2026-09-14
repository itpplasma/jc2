Route (A), chart side: exact nonlinear coefficient kernels and support tests.

14 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed**, for the
coefficient constructions below, under the reviewed chart hypotheses,
r-collapse and (Piv_j); the scalar algebra is independent of those
hypotheses. Both leading roots and every parameter stratum are retained.
The full (Res_j) theorem is not established at this checkpoint.

```
TERMINAL CLAIM: for every j>=2, at both roots of b4((3j+1)/(2j+1);x),
  every common zero of ALL surviving post-pivot constraints has P1=0.
ESTABLISHED: [F] sections 1--4 (uniform pivots); [D] sections 1--4 and
  its independent review (the polynomial dictionary, including converse);
  [E] sections 1--4 with both review corrections (finite pole caps).
FIRST GAP: vanishing of the explicit residual polynomials below must
  force b=0, equivalently P1=0. The constructions alone do not prove this.
FALSIFIER: a full residual zero with b!=0. Failure of ideal membership
  without taking a radical is not a counterexample to this target.
FORBIDDEN INFERENCES: finite j as uniform proof; dropping lower modes,
  constants, a leading root or a zero stratum; replacing radical membership
  by membership; identifying different pivot presentations off their zeros.
CHECK: check_r3_resj_uniform_gpt_6_astra_pro_A.py, <58 s hard cap,
  independent power recurrence, original-square and direct-bracket oracles.
```

## 0. Provenance and scope

All cited notes are in this directory. Read through the GitHub connector:
AGENTS.md, the preamble, packet r3-resj-uniform, docs/target.md, PLAN.md,
`docs/b16-proof/b16-proof.md`, and the following necessary inputs:

[F] `h2ii-family-uniform-fable-20260914.md`.
[E] `h2ii-family-equality-endgame-opus-20260914.md`.
[D] `h2ii-family-resj-astra-20260914.md`, with
`controller-uniform/reviews/h2ii-resj-astra-opusreview.md` read first as
its review. There was no round-3 Route-A delivery on the assigned branch.
[B] `r3-resj-uniform-astra-20260914.md`, sections 1--4, and its C1/C2
continuations, read to avoid mistaking mu0-rigidity for mu2-rigidity.

The original branch was c09e1f03c191df93f38511f0521f05470eaaefde;
this delivery is based on merged main c9b3a901048750c4a06e1f9a63c4aaafbd90d10f.
No earlier note, checker, dashboard or proof graph is edited.

## 1. An exact nonlinear moment kernel

Write m=2j+1, n=3j+1, F=s^m Phi(1/s),
Phi(u)=1+sum_(l=2)^m f_l u^l, with f_l=D_(m-l).
Use every Laurent coefficient permitted by [E] section 2, including
D1=x delta^2 z^2+d_(1,-1)z+d_(1,0), D_(j+1)=delta z+d_(j+1,0),
z=1/v; delta!=0 is not divided out in this section.
For any a and h>=0 put

 H_h(a)=sum_(beta: sum l beta_l=h)
       (a)_(sum beta_l)/prod beta_l! * prod f_l^(beta_l).       (1)

Here (a)_r is the falling factorial; H_0=1. This is a finite polynomial
in every coefficient, not a formal approximation. Binomial expansion
proves H_h(a)=[u^h]Phi(u)^a exactly.

**Lemma 1 (all m, all modes).** For 1<=i<m, k>=1,

 I_i^((k)) = m/(m-i) sum_(h=0)^k (h-k)
             H_h(k/m) H_(k+m-i-h)((m-i)/m).                 (2)

Proof. The polynomial projection of F^(k/m) is
sum_(h=0)^k H_h(k/m)s^(k-h). Also
F_s F^(-i/m)=m/(m-i) d_s(F^((m-i)/m)).
In the product the residue condition sets the second coefficient index
to k+m-i-h; its derivative factor is then h-k. This proves (2).
Summing c_k times (2), with c_n=1 and every admissible lower c_k,
gives I_i. Taking [z^q] gives every row coefficient as an explicit finite
multinomial sum, including all nonlinear terms. QED.

Composing (1)--(2) with the polynomial pivots of [F] gives every R_e
in the original free modes, without changing the exceptional row at
(j,x)=(2,1/5). This is an exact coefficient prescription, not a claim
that its common zero locus has already been determined. The constants
a_i are the z^0 moments; none was set to zero. No truncation beyond
the coefficient indices in (2) is needed.

## 2. A compact coefficient presentation of the complete zero locus

For the remainder of the note use the dictionary variable y and put
**d=j+1**, q=B, m=mu3, b=mu2, c=[y^2]A; this m is NOT the chart degree.
The reviewed dictionary, including its converse, gives
b=(3x/tau)P1, where tau=b3(nu;x) and x*tau!=0 on both leading roots.
No additional translation of the marked variable y is made.

All monic q satisfying the two initial conditions have the form

 q=y^d+sum_(r=1)^(d-2) p_r y^(d-r)+m.                      (3)

The remaining initial conditions and the low residue identity are
A(0)=-m^2/4, A'(0)=b, mu1=-mc/3, mu0=bc/3, with no division by m.
The original corrected square equation expands to E=0, where

 E=H(A,q)-2byA+(3/2)byq^2+mc y^2q+2bc y^3,
 H(A,q)=6A^2-4yAA'-3q^2A+3mqA+3q^4/8-3mq^3/4.            (4)

Let lambda be E's leading coefficient parameter:

 (6-8d)lambda^2-3lambda+3/8=0,
 theta=1/2-1/(8lambda), theta^2=d/3,
 lambda=1/(4(1-2theta)).                                  (5)

These retain BOTH signs theta=+-sqrt(d/3). The map to the chart roots is
x=((4d-3)lambda+3(2d+1)/4)/(3(2d-1)), as checked in [D].

**Theorem 2 (finite polynomial construction, all d>=3).** Starting with
A=lambda y^(2d), perform the following finite descending recursion:

 a_r=-[y^(2d+r)]H(A_>r,q)/alpha_r,  r=2d-1,...,2,
 alpha_r=(12-8d-4r)lambda-3,
 A_>r=lambda y^(2d)+sum_(r<k<2d)a_k y^k.                  (6)

Then set

 beta=(6-8d)lambda-3/2,
 b=-[y^(2d+1)]H(A_>=2,q)/beta,
 c=a_2, A=A_>=2+b y-m^2/4,
 S_k=[y^k]E, 4<=k<=2d.                                   (7)

Every coefficient is a polynomial in (p_1,...,p_(d-2),m) over the
chosen root field. Every normalized full solution occurs in (6)--(7),
and the construction is a full solution iff all 2d-3 polynomials S_k
vanish. Thus its complete zero locus is equivalent, via [D], to the
chart residual zero locus, and its target is b=0.

Proof. At row y^(2d+r), r>=2, the source terms in (4) have smaller
degree. In H, a new a_r has coefficient alpha_r; lower a_k cannot
occur. The leading row is (5). At row 2d+1, substituting A'(0)=b
adds the two source contributions to the a_1 pivot, giving beta.
There are no other undetermined positive coefficients. Explicitly,

 alpha_r=(r+6theta^2-6theta)/(2theta-1), beta=3theta.        (8)

For theta>=1 the numerator of alpha_r is >=r>0; for theta<=-1
it is positive as well. Neither denominator nor beta is zero.
Consequently (6)--(7) use only nonzero scalars, not divisions by
any parameter. All rows above 2d vanish. Directly in the ORIGINAL
square equation, the rows 0,1 vanish from q0=m,q1=0,A0=-m^2/4,A1=b;
the rows 2,3 are -m(mc+3mu1) and 6mu0-2bc, respectively, hence
also vanish. Exactly the stated residual window remains. QED.

Weights are wt(p_r)=r, wt(m)=d, wt(a_r)=2d-r,
wt(b)=2d-1, wt(c)=2d-2, wt(S_k)=4d-k. This follows inductively
from (4), assigning wt(y)=1 and wt(A)=2d, wt(q)=d.
In particular there are d-1=j parameters and 2d-3=2j-1 constraints
of the same weights as the chart presentation. This count alone does
not establish a polynomial change between the two presentations off
their zero loci. No such off-locus claim is made or needed here.

## 3. A failed variational shortcut, not a theorem failure

I tested whether bc lies in the residual ideal, as a possible low-weight
identity underlying a weighted Euler/critical-value argument. At d=4
(j=3), with parameter weights (1,2,4), degree 13 contains 16 monomials
and the products of S_k with all allowed monomials span rank 13.
Adjoining bc raises the rank to 14 at BOTH roots. Thus

 bc NOT in (S_4,...,S_8), d=4, both roots.                  (9)

The checker constructs the coefficient matrices over Q(sqrt(12))
and computes exact ranks. Gradedness proves nonmembership from
this single degree: arbitrary nonhomogeneous multipliers cannot help.
Similarly b^2 gives ranks (18,19) at weight 14, consistent with [D]'s
independent original-chart quadratic-certificate control.
These are falsifiers of ideal-level shortcuts only. They say nothing
against radical membership, and supply no residual solution with b!=0.
The proposed bc certificate succeeded at d=3 in exploration and failed
at d=4; it must not be extrapolated. No gradient representation is used.

## 4. Checkpoint checks

The first standalone run after correcting an empty-series implementation
case gave **116 PASS, 0 FAIL in 26.887 s**. The checker recomputes moments
by an independent power recurrence and direct Laurent multiplication,
at j=2..5 with every allowed coefficient and lower mode populated.
It checks (8) symbolically, then replays the original square equation
at d=3,4 with generic coefficients and d=5..8 with dense exact inputs,
both roots, retaining the m=0 stratum. Those finite cases are regression
checks, not the proof of Theorems 1--2. The direct-bracket jet identity
is checked separately from the expanded formula used by the recursion.
The initial binomial-series implementation needed its zero-input case
handled explicitly; after that repair no identity prediction failed.
The mathematical prediction failure is precisely (9).

## First gap

For general d>=7, prove all S_k=0 implies b=0 on the entire complex
parameter space, both roots. The repository's smaller-degree decisions
are retained; no new complete degree decision is claimed here.
A high-row construction, a low-weight rank test, or the dictionary
alone does not prove this implication.

## Controls

The d=3 family q=y^3+m,A=-q^2/4 and the degree-zero family
q=m,A=-m^2/4+by survive the checker. The latter is outside d>=3
and forbids any degree-free b-rigidity claim. Both homogeneous branches
and every m/p zero stratum are retained by the scalar-only pivots.
All chart lower modes and a_i are retained in (1)--(2) and in [D]'s
polynomial converse, including the lawful p2-linear and integration gauges.
No perfect-power inference occurs: the Abhyankar pair has J(C,D)=C,
Jacobian-zero compositions have J=0, and triangular automorphisms have
J=1, all directly checked. The upstream exclusions of the completion
control (wrong top form), finite-row control (leading-form/source failure),
(32,48) control (J_11 failure), extreme-row control (row 2 failure), and
automorphisms (different top forms) remain exactly [D] Controls and the
B16 audit A.4,8; no new map purports to put them in this residual system.
No repository-wide gate or independent model review was run: only the
packet files are locally mounted. No graph registration or promotion
is claimed; integration and its gate belong to the controller.
