# Chris-wave handoff and route audit — 13 September 2026

**Role:** route-selection and execution handoff for the next wave on `chris`,
subordinate to `PLAN.md` (the sole live dashboard) and `docs/proof-graph.yaml`.
It promotes nothing, changes no evidence class, and must not be read as a
parallel status system. Written after the seven-lane Astra wave was
integrated at main `2aecffc`; every status label below repeats the repository
label at that commit. Companion: `obstruction-catalog-20260913.md` (same
directory) and `enumerate_residual_tuples.py`.

The literature constants in section 4 are the ones already recorded in
`research/resonance-regularity-reformulation-20260910/reformulation.md`
section 4; their primary-source verification is a separate pending audit and
they are marked as unverified placeholders here.

## 1. Repository state at preparation time

- 18:21: the Codex controller committed and pushed `2aecffc` ("Prove
  higher-root Keller reduction and source-boundary restrictions") to both
  `chris` and `main`; 24 files, +3954/-42; working tree clean; the controller
  session is idle. `chris` = `main` = `origin/main` = `2aecffc`.
- PLAN.md now carries the controller's 11-item "Numbered inventory of
  remaining hard work" and the instruction "Work on chris, reconcile latest
  main, promote independently reviewed useful advances to main; do not
  update, merge or push max under the user's current branch instruction".
- `origin/max` = `a7a4d2e`, 63 non-merge commits ahead of the merge base,
  +4.8k lines, and it deletes the two immersed-reduction notes present on
  main. Local `max` ref is stale at `2c60be7`.
- Two stashes (`stash@{0}` all-polar checkpoint, `stash@{1}` left-face wave)
  whose contents are already committed under the same filenames; a temp
  worktree `/tmp/jc2-main-cluster.76KSvQ` on `main`. Housekeeping only.
- Environment: Python 3.14.7, SymPy 1.14.0, PARI/GP 2.17.4. Baseline run of
  the 22 relevant checkers at `2aecffc`: all exit 0, longest 39 s
  (`check_nonmonic_immersed_reduction.py`).
- `jc2-formal` (Lean v4.33.0, last commit 2026-09-11) has its direct route
  complete up to the unrestricted producer slot. The immersed cyclic
  reduction is a finite, self-contained candidate for that repository.

## 2. The proved chain, in dependency order

Notation: minimal counterexample (P,Q) with J(P,Q)=kappa; chart
x=z^beta, y=z^(-alpha)t; n=beta p, m=beta q; Delta=beta-alpha; d=gcd(p,q);
Y=P^(1/p) with leading term x^alpha y^beta; g=gcd(p,{r: a_r!=0});
N=p/g; R=(P^(g/p))_+.

1. Front end (`unrestricted-minimal-source-front-end.md`, audited): a
   degree-sum-minimal counterexample enters the chart with
   0<alpha<beta coprime, q>p>=2, p not dividing q, gcd(p,q) free,
   top forms (x^alpha y^beta)^p, (x^alpha y^beta)^q, full rectangles,
   signed strip j-i<=p Delta, A=P monic depressed in t, B=Q monic,
   J_zt(A,B)=kappa beta z^(Delta-1). Ordinary degrees N=(alpha+beta)p,
   M=(alpha+beta)q.
2. Source residue (`logarithmic-root-trace-primitive-elimination.md` sec. 4,
   audited): kappa0=0; Ahat(0,w)=w^n, Bhat(0,w)=w^m.
3. Finite Magnus window (`finite-magnus-transverse-packet.md` sec. 2, now
   reviewed): Q=sum_(r=1-p)^q a_r Y^r + sigma t^(1-n)+..., a_r in C,
   sigma=kappa z^Delta/(p Delta) != 0; integral packet V=P U_box on Y^p=P;
   detector K=floor(q/p)+2, regularity of D_P^K(V) at one divisor over P=0
   iff V in C[P] iff sigma=0 (impossible). So G1 = prove that regularity.
4. Attachment (`zero-endpoint-source-consequences.md`,
   `integral-characteristic-magnus-contact.md`, audited): every generic P=s
   root at x=0 has ord_x y>-1, Q regular there; C(x,s,T)=prod(T-Q(x,y_i))
   in C[x,s,T]; Q integral over C[x,P]; P(0,y) nonconstant; escaping
   branches attach to actual boundary divisors of the finite normalization
   dominating the P-line.
5. Active gcd (`universal-finite-contact-active-gcd.md`, audited; final step
   QUOTED Makar-Limanov 2021 sec. 8): contact q0(s)-U_eta(s) below s^(-1);
   inertia over s=infinity divisible by p/g; budget
   sum e_E ell_E = beta g-ell0, sum h_E ell_E = alpha g,
   g Delta-ell0 = sum (e_E-h_E) ell_E >= 1; g=d excluded. Hence
   1<=g<d, g Delta>=2, in particular d>=2.
6. Left face (`universal-left-face-slope-obstruction.md`, audited): maximal
   left face slope h/e has 1<=K=beta h-alpha e<=Delta-1, so Delta>=2;
   g Delta=2 forces g=1, alpha=1, beta=3. Full-window face power
   (`full-window-left-face-power.md`): F=P_w=H_w^N; at Delta=2 exactly two
   face types (I: one level, II: two levels), delta=e-h odd, delta|g.
7. Effective root (`all-polar-window-and-effective-root.md`, audited):
   R in C[x,y], deg_y R=beta g, deg_x R<=alpha g, deg_y R(0,y)=ell0;
   R integral over C[x,P], P,Q integral over C[x,R];
   [L:C(x,R)]=beta g < beta p=[L:C(x,P)]; (Q^(g/q))_+=R+a_(q-g)/(q/g).
   Candidate-novel per the prior-art audit, high overlap with
   Makar-Limanov--Trakhtenberg radical/polynomiality lemmas.
8. Horizontal corner (`horizontal-corner-comparison.md`, audited):
   alpha>1 or g>1 forces [x^(alpha p)]P=y^(beta p), [x^(alpha q)]Q=y^(beta q).
9. g Delta=2, the cubic (`active-gap-two-finite-source-model.md`,
   `rational-cubic-right-factor-reduction.md`, `horizontal-cubic-double-root-exclusion.md`,
   the two immersed reductions; all audited): R=x(y^3+Ay+B)-cy+C, c!=0;
   C(R,P,Q)=C(x,y); double-plus-simple stratum excluded (rank-zero
   Y^2=X^3+1); immersed squarefree and immersed triple-root strata give a
   strictly smaller Keller counterexample (contradiction with minimality);
   no polynomial slice for R; R not in C(P,Q) (period functional).
10. This wave (`g2-delta2-higher-root-reduction.md`,
    `low-leading-root-budget-and-balanced-squarefree.md`,
    `canonical-cusp-field-exclusion.md`, `affine-sheared-...`,
    `cubic-source-period-and-target-moments.md`,
    `cubic-actual-field-trace-polynomial.md`,
    `opposite-terminal-cluster-and-simple-face-exclusion.md`,
    `rank-one-gaussian-defect-bound.md`; all reviewed by other lanes):
    g=2, Delta=2 has only (1,3) Type I and (3,5) Type II; Type I a=0
    immersed reduces; squarefree d=2 leading data forced to (0,3/2,3/2);
    complete canonical cusp fields cannot contain the target field;
    Nguyen's nonproper-component theorem is now QUOTED/CHECKED and gives
    p/d | (residue P-degree of any first-bounded finite-Q chart) plus the
    simple-root trichotomy at the opposite end.
11. Suffix (`docs/proof.md`): mu=1 gives all four identities. Global
    geometry banked but unused by the producers: finite normalization,
    boundary budget mu=1+sum e_j f_j+sum b_j (`normalization-boundary-budget.md`),
    Picard identity rank Pic^0(Xbar_eta)=N+n_inf-nu_P-1 for the generic fibre
    of P (`generic-fiber-mordell-weil.md`, AUTHOR PROOF).

## 3. Live gaps after the wave (exact)

Proof graph at `2aecffc`: 69 nodes; 38 PROVED-HERE-scoped, 3 with
independent-audit label, 8 AUTHOR-PROOF-review-pending, 5 OPEN
(`direct-multimode-euler-source-ideal-producer`,
`direct-coupled-source-digit-producer`,
`direct-residual-transverse-regularity-producer`, `global-producer`,
`direct-terminal-leverage`), 5 REFUTED-SCOPED, 1 CONDITIONAL (`terminal-consumer`).

G-A. g Delta=2 cubic, cuspidal strata: triple-root with a common zero of
     (F_r(r,0),G_r(r,0)); squarefree with a common zero, where for d=2 the
     leading data are the balanced (0,3/2,3/2) stratum and d>2 is untouched.
G-B. g=2, Delta=2: Type I with a!=0 (simple chart pole a/w); Type I a=0
     cuspidal; all of Type II (compulsory pole -4c^3/v).
G-C. Every other (g,Delta) with g Delta>=3: only items 5-8 are known.
     No chart theorem, no reduction, no exclusion of any stratum.
G-D. G0 (universal multimode producer): show the explicit multimode source
     ideal is empty or forces degree loss, with all a_r, moving D, zero
     strata retained; the exact forcing identity is
     H(N z u'-Delta(n-k)u)=Delta S_force, S_force=sum beta(q-r)lambda_r C_r.
G-E. G1 (transverse regularity / plane descent): v_E(D_P^K(V))>=0 at one
     generic divisor over P=0, using residual hypotheses absent from the
     automorphism control P=x+y^n, Q=y+P^k.

The controller's own inventory (11 items) is the same list with the
alternatives (global geometry, operator route, doubled Hessian) added.

### 3a. Shape of the g Delta>2 sector at Delta=2 (derived from proved facts)

From `full-window-left-face-power.md` sec. 6 and `g2-delta2-higher-root-reduction.md`
sec. 1: at Delta=2 the maximal face has K=1, delta=e-h odd with delta|g,
alpha*delta=2h-1, beta*delta=2e-1, and h*ell0<=g. Hence for every g:

- alpha and beta are both odd, alpha<=2g-1, beta=alpha+2;
- the admissible (alpha,delta,h) are: delta an odd divisor of g, h<=g,
  2h-1 divisible by delta, alpha=(2h-1)/delta;
- alpha=1 occurs for every g (delta=2h-1 with 2h-1 | g), giving the chart
  (1,3) with maximal-face slope h/(3h-1): slope 1/2 for delta=1, 2/5 for
  delta=3, 3/8 for delta=5.

So the Delta=2 part of G-C is combinatorially small: per g a finite list of
odd alpha. The primitive root D=(P^(1/p))_+ is polynomial there (strict
slope theorem), and when alpha=1 it is linear in x, D=x C(y)+B(y), so the
chart (D,1/y) is birational exactly as in the cubic. The Delta>=3 part of
G-C has no polynomial primitive root in general and only the effective root
R; that is where nothing at all is known beyond items 5-8.

For the published survivor (72,108) at (2,7,8,12), Delta=5: entirely in
the unstructured part. The cubic chart at d=4 (GGV's B=16) has g=1 only
(g<d, g|p with p=4m: g in {1,2}; g=2 would need Delta*g=4 with alpha=1,
beta=3, Type I), so B=16 is covered by the cubic model plus the g=2 Type I
family.

## 4. Calibration against the literature

Mapping: N=(alpha+beta)p, M=(alpha+beta)q, gcd(N,M)=(alpha+beta)d with d>=2
proved here. Verified at primary sources in `literature-calibration-20260913.md` (same
directory): with d=gcd(p,q), GGV's corner is A0=(alpha*d,beta*d),
B=gcd(N,M)=(alpha+beta)*d, B>=16, B=16 or B>20, B not p or 2p, alpha*d>=4,
beta*d<=alpha*d*(alpha*d-1), d>=3; Moh max(N,M)>100, Nguyen 2025 >104, GGHV
>=125 unless {N,M}={72,108}; Orevkov/Domrina mu>=5. The enumeration script
still uses the older placeholder flags (gcd>=16, gcd!=2*prime, max>100).

Consequences (see `enumerate_residual_tuples.py` output, section 4a):

- cubic model (alpha,beta)=(1,3): gcd(N,M)=4d, so Heitmann needs d>=4 and
  GGV is automatic; Moh needs q>=26. The smallest cubic tuple surviving all
  three placeholder bounds is recorded in 4a.
- (72,108): GGHV's surviving subcase is A0=(8,28), i.e.
  (alpha,beta,p,q)=(2,7,8,12), Delta=5, d=4, g in {1,2}, so g*Delta in
  {5,10}, entirely in G-C; the cubic subcase (1,3,18,27) was discarded by
  GGHV (Cor. 5.7), and the Delta=1 chart (4,5,8,12) is not admissible there.
- The cubic chart (1,3) is GGV's B=16 corner (4,12) at d=4; GGV Cor. 7.13
  fixes its opposite face x^m*(x*y^4-lambda0)^(3m), m=p/4. Closing the
  cuspidal cubic strata for all p,q would prove gcd(N,M)!=16, hence
  gcd(N,M)>20, which is beyond the published bounds.
- (75,125): the manuscript cited in `literature-transfer-audit-20260912.md`
  could not be located; do not use it as a premise or stress model. Its
  arithmetic chart (1,4,15,25) is nevertheless an admissible G-C tuple.

Reading: the repository's family exclusions and the published degree
bounds are complementary, not nested. Neither implies the other. PLAN.md
should carry this mapping so that progress can be measured in both
languages.

### 4a. Enumeration output (placeholder literature constants)

```
smallest 40 admissible tuples by max ordinary degree:
maxdeg alpha beta  p  q  d  g gDelta   N   M gcd  literature-flags
   24     1    3   4   6  2  1     2   16   24   8  Heitmann gcd<16; Moh max<=100
   30     1    4   4   6  2  1     3   20   30  10  Heitmann gcd<16; GGV gcd=2*prime; Moh max<=100
   32     1    3   6   8  2  1     2   24   32   8  Heitmann gcd<16; Moh max<=100
   36     1    3   6   9  3  1     2   24   36  12  Heitmann gcd<16; Moh max<=100
   36     1    3   6   9  3  2     4   24   36  12  Heitmann gcd<16; Moh max<=100
   36     1    5   4   6  2  1     4   24   36  12  Heitmann gcd<16; Moh max<=100
   40     1    3   4  10  2  1     2   16   40   8  Heitmann gcd<16; Moh max<=100
   40     1    3   6  10  2  1     2   24   40   8  Heitmann gcd<16; Moh max<=100
   40     1    3   8  10  2  1     2   32   40   8  Heitmann gcd<16; Moh max<=100
   40     1    4   6   8  2  1     3   30   40  10  Heitmann gcd<16; GGV gcd=2*prime; Moh max<=100
   42     1    6   4   6  2  1     5   28   42  14  Heitmann gcd<16; GGV gcd=2*prime; Moh max<=100
   42     2    5   4   6  2  1     3   28   42  14  Heitmann gcd<16; GGV gcd=2*prime; Moh max<=100
   45     1    4   6   9  3  1     3   30   45  15  Heitmann gcd<16; Moh max<=100
   45     1    4   6   9  3  2     6   30   45  15  Heitmann gcd<16; Moh max<=100
   48     1    3   8  12  4  1     2   32   48  16  Moh max<=100
   48     1    3   8  12  4  2     4   32   48  16  Moh max<=100
   48     1    3   9  12  3  1     2   36   48  12  Heitmann gcd<16; Moh max<=100
   48     1    3  10  12  2  1     2   40   48   8  Heitmann gcd<16; Moh max<=100
   48     1    5   6   8  2  1     4   36   48  12  Heitmann gcd<16; Moh max<=100
   48     1    7   4   6  2  1     6   32   48  16  Moh max<=100
   50     1    4   4  10  2  1     3   20   50  10  Heitmann gcd<16; GGV gcd=2*prime; Moh max<=100
   50     1    4   6  10  2  1     3   30   50  10  Heitmann gcd<16; GGV gcd=2*prime; Moh max<=100
   50     1    4   8  10  2  1     3   40   50  10  Heitmann gcd<16; GGV gcd=2*prime; Moh max<=100
   54     1    5   6   9  3  1     4   36   54  18  Moh max<=100
   54     1    5   6   9  3  2     8   36   54  18  Moh max<=100
   54     1    8   4   6  2  1     7   36   54  18  Moh max<=100
   54     2    7   4   6  2  1     5   36   54  18  Moh max<=100
   56     1    3   4  14  2  1     2   16   56   8  Heitmann gcd<16; Moh max<=100
   56     1    3   6  14  2  1     2   24   56   8  Heitmann gcd<16; Moh max<=100
   56     1    3   8  14  2  1     2   32   56   8  Heitmann gcd<16; Moh max<=100
   56     1    3  10  14  2  1     2   40   56   8  Heitmann gcd<16; Moh max<=100
   56     1    3  12  14  2  1     2   48   56   8  Heitmann gcd<16; Moh max<=100
   56     1    6   6   8  2  1     5   42   56  14  Heitmann gcd<16; GGV gcd=2*prime; Moh max<=100
   56     2    5   6   8  2  1     3   42   56  14  Heitmann gcd<16; GGV gcd=2*prime; Moh max<=100
   60     1    3   6  15  3  1     2   24   60  12  Heitmann gcd<16; Moh max<=100
   60     1    3   6  15  3  2     4   24   60  12  Heitmann gcd<16; Moh max<=100
   60     1    3   9  15  3  1     2   36   60  12  Heitmann gcd<16; Moh max<=100
   60     1    3  10  15  5  1     2   40   60  20  Moh max<=100
   60     1    3  10  15  5  2     4   40   60  20  Moh max<=100
   60     1    3  12  15  3  1     2   48   60  12  Heitmann gcd<16; Moh max<=100

smallest admissible tuples surviving Heitmann+GGV+Moh placeholders:
  maxdeg=105 (alpha,beta)=(1,4) (p,q)=(14,21) d=7 g=1 gDelta=3 (N,M)=(70,105) gcd=35
  maxdeg=105 (alpha,beta)=(1,4) (p,q)=(14,21) d=7 g=2 gDelta=6 (N,M)=(70,105) gcd=35
  maxdeg=105 (alpha,beta)=(1,6) (p,q)=(6,15) d=3 g=1 gDelta=5 (N,M)=(42,105) gcd=21
  maxdeg=105 (alpha,beta)=(1,6) (p,q)=(6,15) d=3 g=2 gDelta=10 (N,M)=(42,105) gcd=21
  maxdeg=105 (alpha,beta)=(1,6) (p,q)=(9,15) d=3 g=1 gDelta=5 (N,M)=(63,105) gcd=21
  maxdeg=105 (alpha,beta)=(1,6) (p,q)=(10,15) d=5 g=1 gDelta=5 (N,M)=(70,105) gcd=35
  maxdeg=105 (alpha,beta)=(1,6) (p,q)=(10,15) d=5 g=2 gDelta=10 (N,M)=(70,105) gcd=35
  maxdeg=105 (alpha,beta)=(1,6) (p,q)=(12,15) d=3 g=1 gDelta=5 (N,M)=(84,105) gcd=21
  maxdeg=105 (alpha,beta)=(1,6) (p,q)=(12,15) d=3 g=2 gDelta=10 (N,M)=(84,105) gcd=21
  maxdeg=105 (alpha,beta)=(2,5) (p,q)=(6,15) d=3 g=1 gDelta=3 (N,M)=(42,105) gcd=21
  maxdeg=105 (alpha,beta)=(2,5) (p,q)=(6,15) d=3 g=2 gDelta=6 (N,M)=(42,105) gcd=21
  maxdeg=105 (alpha,beta)=(2,5) (p,q)=(9,15) d=3 g=1 gDelta=3 (N,M)=(63,105) gcd=21
  maxdeg=105 (alpha,beta)=(2,5) (p,q)=(10,15) d=5 g=1 gDelta=3 (N,M)=(70,105) gcd=35
  maxdeg=105 (alpha,beta)=(2,5) (p,q)=(10,15) d=5 g=2 gDelta=6 (N,M)=(70,105) gcd=35
  maxdeg=105 (alpha,beta)=(2,5) (p,q)=(12,15) d=3 g=1 gDelta=3 (N,M)=(84,105) gcd=21
  maxdeg=105 (alpha,beta)=(2,5) (p,q)=(12,15) d=3 g=2 gDelta=6 (N,M)=(84,105) gcd=21
  maxdeg=108 (alpha,beta)=(1,3) (p,q)=(18,27) d=9 g=1 gDelta=2 (N,M)=(72,108) gcd=36
  maxdeg=108 (alpha,beta)=(1,3) (p,q)=(18,27) d=9 g=2 gDelta=4 (N,M)=(72,108) gcd=36
  maxdeg=108 (alpha,beta)=(1,3) (p,q)=(18,27) d=9 g=3 gDelta=6 (N,M)=(72,108) gcd=36
  maxdeg=108 (alpha,beta)=(1,3) (p,q)=(18,27) d=9 g=6 gDelta=12 (N,M)=(72,108) gcd=36
  maxdeg=108 (alpha,beta)=(1,5) (p,q)=(12,18) d=6 g=1 gDelta=4 (N,M)=(72,108) gcd=36
  maxdeg=108 (alpha,beta)=(1,5) (p,q)=(12,18) d=6 g=2 gDelta=8 (N,M)=(72,108) gcd=36
  maxdeg=108 (alpha,beta)=(1,5) (p,q)=(12,18) d=6 g=3 gDelta=12 (N,M)=(72,108) gcd=36
  maxdeg=108 (alpha,beta)=(1,5) (p,q)=(12,18) d=6 g=4 gDelta=16 (N,M)=(72,108) gcd=36
  maxdeg=108 (alpha,beta)=(1,5) (p,q)=(15,18) d=3 g=1 gDelta=4 (N,M)=(90,108) gcd=18

decompositions of (72,108):
   (1, 3, 18, 27, 9, 1, 2, 72, 108, 36)
   (1, 3, 18, 27, 9, 2, 4, 72, 108, 36)
   (1, 3, 18, 27, 9, 3, 6, 72, 108, 36)
   (1, 3, 18, 27, 9, 6, 12, 72, 108, 36)
   (1, 5, 12, 18, 6, 1, 4, 72, 108, 36)
   (1, 5, 12, 18, 6, 2, 8, 72, 108, 36)
   (1, 5, 12, 18, 6, 3, 12, 72, 108, 36)
   (1, 5, 12, 18, 6, 4, 16, 72, 108, 36)
   (1, 8, 8, 12, 4, 1, 7, 72, 108, 36)
   (1, 8, 8, 12, 4, 2, 14, 72, 108, 36)
   (2, 7, 8, 12, 4, 1, 5, 72, 108, 36)
   (2, 7, 8, 12, 4, 2, 10, 72, 108, 36)
   (5, 13, 4, 6, 2, 1, 8, 72, 108, 36)
   (7, 11, 4, 6, 2, 1, 4, 72, 108, 36)
decompositions of (75,125):
   (1, 4, 15, 25, 5, 1, 3, 75, 125, 25)
   (1, 4, 15, 25, 5, 3, 9, 75, 125, 25)
```

Observations from the enumeration:

- Under the proved restrictions alone the smallest admissible tuple has
  ordinary degrees (16,24); with the placeholder bounds the first survivor
  has max degree 105. GGV's stronger corner list (Remark 7.14, B<=50) admits
  (1,3)-type corners only at d in {4,7,8,10,11,12}; GGHV discarded the
  (1,3,18,27) subcase of (72,108).
- The repository's historical (72,108) tuple (alpha,beta,p,q)=(4,5,8,12)
  has beta-alpha=1 and is excluded by the left-face theorem; GGHV list it as
  not admissible anyway. Every corner in GGV's list has beta-alpha>=2, so
  Delta>=2 is consistent with the literature but not new; Delta>=3 would be.
- (75,125), the public Strinz frontier, has a single admissible chart
  family (alpha,beta)=(1,4), (p,q)=(15,25), d=5, with g=1 (g Delta=3) or
  g=3 (g Delta=9). Both are in G-C, untouched by every cubic result.

## 5. Obstructions and falsifiers the next wave must respect

See `obstruction-catalog-20260913.md`. The five that bite hardest on any g Delta>2
attempt:

- B1: the automorphism P=x+y^n, Q=y+P^k passes every local test and has a
  transverse pole; a producer must use nondividing degrees and both ends.
- A9/B2: the affine Kummer divisor Y=0 and the horizontal escaping divisor
  E are different divisors on different models; no valuation transfer.
- A15/A16: the moving-D rows absorb S_force; marked ideals do not kill it.
- A47/A48: approximate-root polynomiality erases nothing later; corner
  squares do not descend.
- A50: C(R,P,Q)=C(x,y), integrality over C[x,R], projection-degree drop and
  conductor data are not contradictions.

## 6. Max branch

(pending; a separate `max-branch-audit-20260913.md` will record the
file-by-file audit of `origin/max` at `a7a4d2e`)

## 7. Frozen packet for the chris wave

TERMINAL CLAIM: original unrestricted plane JC2 over C with all four
polynomial inverse identities, or a genuine counterexample.

ESTABLISHED (only what the step below uses): items 1-8 of section 2 at
their audited scopes; for Delta=2 additionally the polynomial primitive root
D=(P^(1/p))_+ with deg_x D<=alpha, deg_y D=beta and the two face types;
Nguyen's nonproper-component theorem at its checked scope.

FIRST GAP: for a residual family with g Delta>2, produce from R (and D when
Delta=2) either a strictly smaller genuine Keller pair, or a contradiction,
or a canonical complete retained object with exact character data that
feeds G1. Nothing of this kind exists for any (g,Delta) with g Delta>=3
except the g=2, Delta=2, Type I, a=0, immersed stratum.

FALSIFIERS: B1 (automorphism), the Jacobian-zero composition controls
P=R^6+1, Q=R^9+R^8 and P=R^6+1, Q=R^9+R^4 (which retain the source shapes,
g<d, negative modes and infinite tails), the rational Keller pair
P=x^3y^6-x^2y^3, Q=1/(xy^2), the moving-D and collision controls B7-B14,
and the (75,125) carrier model.

FORBIDDEN INFERENCES: everything in AGENTS.md plus A1-A50; in particular
never infer immersion from a root form, never infer chart polynomiality
from a function-field isomorphism, never identify E with Y=0, never
promote a source-projection drop to a Keller reduction.

CHECK: a complete symbolic argument covering every zero and discriminant
stratum, with a prediction stated before any computation, an independent
review by a lane that did not write it, and behavioral oracles that
differentiate actual polynomials rather than replay repository state.

## 8. Mechanism candidates for g Delta>2, ranked

Each entry: what it uses, the first gap, the cheapest separating test.

MC-1 (momentum) Chart poles at g=2, Delta=2. Uses the full root normal
forms of Type I (a!=0) and Type II with their single compulsory pole, the
integrality of P,Q over C[x,R], and J_(r,w) or J_(u,v) exact. First gap:
turn the nonzero polar coefficient into either a quotient construction
(as in the immersed cyclic theorem) or a contradiction with the retained
Magnus window. Test: compute the exact first two polar rows of P in the
chart for symbolic (p,q,c,d0,A,B,C,a) and check whether J_(u,v)(P,Q)=const
forces a=0 or a linear relation among retained constants. Risk: this is
the same hard core as the cusp (item 3 of the inventory).

MC-2 (representation change) Delta=2, alpha=1, arbitrary g. For Delta=2
the face classification gives alpha delta=2h-1 with delta|g odd and
h ell0<=g, so alpha<=2g-1 is a finite list per g, and alpha=1 occurs for
every g (delta=1,h=1 or delta=3,h=2,...). When alpha=1 the primitive root
D=x C(y)+B(y) is linear in x and (D,1/y) is a birational chart. First gap:
the chart transforms of P,Q are only known Laurent in w; regularity needs
R regular in the chart, which fails exactly at the Type I a!=0 pole.
Test: for g=3, alpha=1, beta=3 (delta=3, slope 2/5) write the maximal
face, D and R normal forms and locate the chart poles.

MC-3 (materially different: global two-ended dictionary) Express the
boundary-budget data (e_j, f_j, psi_j, b_j) of `normalization-boundary-budget.md`
and the Picard identity rank Pic^0(Xbar_eta)=N+n_inf-nu_P-1 in terms of the
source-chart data now proved at both ends: at x=0 the escaping places E
have (e_E, h_E, ell_E) with residue degree (p/g) ell_E, target ramification
computable from the first s-dependent coefficient (in the gap-two model it
equals e_E); at x=infinity,y=0 the first-bounded finite-Q charts have
residue P-degree divisible by p/d. Nguyen's theorem makes every nonproper
component's P-projection degree a multiple of p/d, so the residue degree
f_j of an x=0 escaping line over its image satisfies
f_j * M_i = (d/g) ell_E with M_i the parametrization index. (Correction
from lane MC-3: the exact dictionary is delta_i=(p/g)m_i, f_i*m_i=ell_i,
M_i=(d/g)m_i, so ell=1 forces f=1; the inequality f_j M_i>=2 does not
yield f_j>=2.) First gap: the interior boundary lines seen at neither end,
and nu_P (reducible fibres of P). Test: for the cubic model and for
g=2, Delta=2 Type I/II, assemble mu=1+sum e_j f_j+sum b_j and the
generic-fibre Hurwitz identity symbolically from the source data and check
consistency; any forced inequality on N or mu is new. This is the only
candidate that uses U=A^2 globally, which no local Magnus argument does.

MC-4 (representation change, literature-guided) Meromorphic Jacobian pair:
(A,B) in C((z))[t] with J_(z,t)=kappa beta z^(Delta-1), a unit of C((z)).
Abhyankar--Assi study exactly such pairs. First gap: whether their
theorems constrain deg_t A=beta p versus deg_t B=beta q with p not dividing
q, or the characteristic sequences at t=infinity. Test: read the verified
statements (literature agent items 16, 20); if they only rename the
gcd/contact facts, close the lane, as the transfer audit instructs.

MC-5 (G0 direct) Apply the source-Euler rigidity argument to the
effective-root expansion. All active modes are multiples of g, so
U=sum_j mu_j Y_eff^j with Y_eff=P^(1/N). The single-mode theorem used the
source exponent N-Delta(p+q)=alpha(p+q)-1>0. First gap: the same
homogeneity argument with N replacing p changes e=N'/gcd(N',Delta) and the
divisibility (8); check whether the smaller lattice makes the
contradiction survive more modes. Test: redo section 2-3 of
`source-euler-single-mode-exclusion.md` with p->N, q->q/g, n->beta g, and
see whether two active modes are excluded. Cheap, symbolic, decisive
either way.

Assessment of MC-5 after a first look: rewriting the packet in
Y_eff=P^(1/N) does not create a single homogeneous weight; the multimode
forcing S_force is unchanged, so the source-Euler contradiction does not
extend by itself. Keep MC-5 as a one-hour symbolic check, not a lane.

Recommendation: MC-3 first (cheap consistency computation on the cubic and
the two g=2,Delta=2 types, genuinely global), MC-1 as the momentum lane for
one Astra worker, MC-2/MC-4 as reading tasks with a stop rule, MC-5 as a
short check.

## 9. Execution plan on chris once the controller has pushed

1. `git fetch`; confirm main advanced past 5d422e4; fast-forward chris.
2. Port from max only what section 6 marks (A); keep (B) as controls.
3. Put the calibration mapping of section 4 into PLAN.md in one paragraph
   and add the verified constants with URLs to `notes/literature.md`.
4. Open one research directory `research/general-pq-carry-20260911/` note
   per mechanism actually attempted; scratch stays in the scratchpad.
5. Run MC-5 and the MC-3 consistency computation myself; hand MC-1 to one
   worker with the exact packet of section 7 and the falsifier list.
6. Integrate only at a durable checkpoint: one commit, gate of AGENTS.md,
   PLAN.md and proof graph updated once, checkers for changed claims run.
7. Proof map: generate a dependency PDF from `docs/proof-graph.yaml` with
   the proof-map skill after the wave, not before.

## 10. Open questions for the user

- Whether the cubic cusp lanes should keep running in parallel or be parked
  in favour of g Delta>2.
- Whether to formalize the immersed cyclic reduction (candidate-novel,
  self-contained, finite) as the first Lean/human-checkable piece.

## 11. Appendix A: worker packet MC-1

Base: `itpplasma/jc2` main/chris `2aecffc`. Read `AGENTS.md`, `docs/target.md`,
`PLAN.md` sections "Active gcd two: full higher-root shapes and a produced
reduction" and "Numbered inventory", proof-graph node
`direct-g2-delta2-higher-root-reduction`, then the source note
`research/general-pq-carry-20260911/g2-delta2-higher-root-reduction.md` and
its dependencies `immersed-source-cyclic-keller-reduction.md`,
`all-polar-window-and-effective-root.md`, `full-window-left-face-power.md`.

Mode: DISCOVER, then FALSIFY on your own candidate before reporting.

TERMINAL CLAIM: original unrestricted JC2 over C with all four polynomial
inverse identities. This packet is one family step, not the terminal claim.

ESTABLISHED (use nothing else without citing the repository note):

- A degree-sum-minimal counterexample (P,Q), J_xy(P,Q)=kappa!=0, in the
  literal chart with actual active gcd g=2, Delta=2, and g<gcd(p,q); p,q
  even, q>p>=2, p not dividing q.
- Exactly two slope types. Type I: (alpha,beta)=(1,3),
  D=(P^(1/p))_+=xy^3-cy+d0 and R=(P^(2/p))_+=D^2+Axy^2+Bxy+Cx+a*y+b with
  c!=0 and every displayed constant retained, including zero values. In the
  original birational chart r=xy^3-cy, w=1/y (x=cw^2+rw^3, y=1/w):
  R=(r+d0)^2+Ac+b+a/w+(Ar+Bc)w+(Br+Cc)w^2+Crw^3. The entire nonpolynomial
  part is a/w.
- Type II: (alpha,beta)=(3,5), D=x^3y^5-3cxy^2+x^2(a3y^3+a2y^2+a1y+a0)
  +x(b1y+b0)+d0, R=D^2-4c^3y+E(x,y) with deg_x E<=5, deg_y E<=4,
  2j-3i<=1 on every monomial x^i y^j of E. In the original symplectic chart
  u=xy^2, v=1/y (x=uv^2, y=1/v, J_xy(u,v)=-1): R=-4c^3/v+H(u,v) with H
  polynomial, H(u,0)=(-3cu+d0)^2+e12*u+e00.
- P,Q are integral over C[x,R]; R is integral over C[x,P]; both have the
  same integral closure in C(x,y); [C(x,y):C(x,R)]=beta*g and
  [C(x,y):C(x,P)]=beta*p, i.e. 6 and 3p in Type I, 10 and 5p in Type II.
- The finite Magnus window Q=sum_(r=1-p)^q a_r Y^r+sigma t^(1-n)+...,
  a_r in C, all active r even, sigma=kappa z^2/(2p)!=0 in the chart
  x=z^3, y=z^(-1)t (Type I) with the analogous chart for Type II.
- Pure opposite leading edges: [x^(alpha p)]P=y^(beta p),
  [x^(alpha q)]Q=y^(beta q) (alpha>1 or g>1 applies here).
- On Type I with a=0 and immersed boundary parametrization the cyclic
  reduction already gives a smaller Keller pair; that stratum is closed.

FIRST GAP: on Type I with a!=0, and on all of Type II, the chart transforms
of P,Q are only known to be Laurent in w (resp. v) because R has the
displayed simple pole. Produce ONE of:

1. a proof that the constant Jacobian together with the retained Magnus
   window forces a=0 (Type I) or forces a contradiction with the
   compulsory pole (Type II);
2. an explicit polynomial quotient construction in the presence of the
   pole (a different invariant ring than C[r+E(w),w^2]) with strict
   ordinary degree loss and a separate noninvertibility proof;
3. an exact infinite hostile family showing that neither is forced by the
   listed inputs, in which case name the missing input precisely.

Named prediction before computing: in Type I, the coefficient of w^(-1) in
J_(r,w)(P,Q)=-kappa w must vanish identically; write P=sum_j F_j(r)w^j,
Q=sum_j G_j(r)w^j with the lowest w powers allowed by integrality over
C[x,R], and check whether the w^(-1) and w^0 rows force the polar
coefficient a to enter a nontrivial relation with A,B,C,d0 and the a_r.
State the outcome (forced a=0, forced relation, or free) before running
any script.

FALSIFIERS: the Jacobian-zero composition controls P=R^6+1, Q=R^9+R^8 and
P=R^6+1, Q=R^9+R^4, which retain the source shapes, g=2<gcd, negative
modes and infinite tails (`g2-delta2-higher-root-reduction.md` sec. 7);
the rational Keller pair P=x^3y^6-x^2y^3, Q=1/(xy^2); the automorphism
P=x+y^n, Q=y+P^k on any chart where the residual hypotheses are dropped.
A candidate that also "proves" something on these controls is wrong.

FORBIDDEN INFERENCES: immersion from a root form; chart polynomiality from a
function-field isomorphism; a source-projection drop as a Keller reduction;
subtracting a/w or 4c^3/v from a target component; an auxiliary cyclic
invariant treated as an original-plane polynomial; discarding a zero
stratum by saturation; deleting any a_r or later tail row.

CHECK: full symbolic argument for arbitrary even p,q; SymPy behavioral
oracle that differentiates actual polynomials (not repository state);
frozen candidate with SHA256; do not edit PLAN.md or the proof graph. Return
the proof or the first unsupported inference with a checked control.

## 12. Appendix B: worker packet MC-3

Base: `itpplasma/jc2` main/chris `2aecffc`. Read `AGENTS.md`, `docs/target.md`,
`PLAN.md`, then `docs/proof.md`, `docs/normalization-boundary-budget.md`,
`docs/generic-fiber-mordell-weil.md` (AUTHOR PROOF, sections 1-6 and 8),
`docs/plane-boundary-and-fibers.md`, and the source-side notes
`zero-endpoint-source-consequences.md` sec. 2-3,
`universal-finite-contact-active-gcd.md` sec. 4-5,
`active-gap-two-finite-source-model.md` sec. 1-3,
`opposite-terminal-cluster-and-simple-face-exclusion.md`,
`cubic-actual-field-trace-polynomial.md` sec. 1-2 and 6
(all under `research/general-pq-carry-20260911/`).

Mode: DISCOVER with a mandatory FALSIFY pass.

TERMINAL CLAIM: original unrestricted JC2. This packet seeks a global
constraint on the fixed original map that uses U=A^2, which no local Magnus
argument uses.

ESTABLISHED:

- Global (docs/): R=C[P,Q] subset S=C[x,y]; A=normalization of R in
  L=C(x,y); X=Spec A finite locally free of rank mu over the target; U open
  in X; boundary Z=X\U is a disjoint union of curves E_j with normalization
  A^1; each E_j maps to a nonproper-value curve D_(i(j)) with normalization
  A^1 by a polynomial psi_j of degree f_j; divisorial ramification e_j;
  budget mu=1+sum_j e_j f_j+sum_(j,t) b_j(t), b_j(t)>=0 supported on
  finitely many points; some e_j>=2 unless mu=1.
- Generic fibre of P over k=C(r): boundary points of X_eta\U_eta are
  exactly the E_j with [kappa(E_j):k]=d_j=f_j*delta_i,
  delta_i=[C(D_i):C(r)]; rank Pic^0(Xbar_eta)=N+n_inf-nu_P-1>=0 with N the
  number of boundary lines, n_inf the Galois-conjugacy classes of Q-poles
  on the generic fibre, nu_P the excess reducible-fibre components of P;
  Hurwitz 2g-2=-mu-sum_(b in B_inf) deg(b)+sum_j (e_j-1) f_j delta_(i(j)).
- Source side at x=0: escaping places E of the generic fibre P=s with
  e_E=v_E(x)>h_E=-v_E(y)>0, residue field degree [F_E:C(s)]=(p/g) ell_E,
  budget sum e_E ell_E=beta g-ell0, sum h_E ell_E=alpha g,
  g Delta-ell0=sum (e_E-h_E) ell_E>=1; Q is finite on every such E with
  q0(s)-U_eta(s) below s^(-1); each E is an actual boundary divisor of X
  dominating the P-line.
- Source side at x=infinity, y=0 (opposite end): any first-bounded
  constant-prefix chart with finite Q on one generic branch is regular on
  the whole chart and its residue P-degree is divisible by p/gcd(p,q)
  (Nguyen input, QUOTED/CHECKED); Nguyen: every nonproper component has a
  polynomial parametrization with degrees (M p/d, M q/d), so its
  P-projection degree delta_i is a multiple of p/d.
- Cubic model (g=1, alpha=1, beta=3): one escaping E with e=2, h=1,
  ell_E=1, f=1, target ramification e_j=e=2; the two-chart surface N is
  open in X; if N=X then mu=3+deg gcd(f',g') and
  n_Q+2 g_P=p-deg gcd(f',g')-1.

FIRST GAP: the same divisor E_j is described twice, by (e_E,h_E,ell_E) at
the source end and by (e_j,f_j,psi_j,b_j) in the budget, and nobody has
written the dictionary. Deliver:

1. exact formulas e_j=e_j(e_E,h_E, first s-dependent coefficient of the
   escaping branch), f_j*delta_i=(p/g) ell_E, and hence f_j*M_i=(d/g) ell_E
   with M_i the nonprimitivity index of the nonproper component, for every
   x=0 escaping divisor; the analogous formulas at the opposite end;
2. the resulting lower bound on sum_j e_j f_j over the divisors visible at
   the two ends, as a function of (alpha,beta,p,q,g,d);
3. the budget, the Hurwitz identity and rank Pic^0>=0 assembled with these
   values for the cubic model and for the g=2, Delta=2 Types I and II,
   including the unknown number N_int of interior boundary lines seen at
   neither end and the unknown nu_P; report every inequality on (mu, N_int,
   nu_P, g_P) that follows, and whether any is violated.

Named prediction before computing: for the cubic model with N=X the
assembled identities are consistent (the field-trace note already found
mu=3+H); the first nontrivial content, if any, appears when N_int>=1 or when
g>1, through the divisibility f_j M_i=(d/g) ell_E>=2 entering
sum e_j f_j<=mu-1 together with mu<=p+2 from Hurwitz.

FALSIFIERS: the identities must hold for the automorphism P=x+y^n,
Q=y+P^k with N=0, n_inf=1, nu_P=0; for the non-Keller fibration P=xy
(nu_P=1, n_inf=2) the fibration statements alone must hold; the
Jacobian-zero composition controls P=R^6+1, Q=R^9+R^8 must not be excluded
by a step that does not use the constant Jacobian. Any inequality derived
without the determinant is suspect.

FORBIDDEN INFERENCES: identifying the affine Kummer divisor Y=0 with a
boundary line E; assuming N=X (finiteness) for a cubic model with a cusp;
assuming Nguyen's parametrization is primitive (keep M_i); inferring
transverse regularity from any budget identity; promoting a bound on mu to
a JC2 claim.

CHECK: exact algebra with all residue degrees retained; a SymPy oracle on
the cubic model with symbolic p; frozen candidate with SHA256; no PLAN or
graph edits. Return the dictionary, the assembled identities, and either a
new inequality with its proof or the exact reason none follows.

## 13. Appendix C: worker packet MC-6 (added after the literature calibration)

Base: `itpplasma/jc2` chris `a17f351`. Read `AGENTS.md`, `docs/target.md`,
`PLAN.md` (sections on the cubic model, the immersed reductions, the
opposite boundary, the numbered inventory, and the calibration paragraph
that begins "Read `research/general-pq-carry-20260911/chris-wave-handoff-20260913.md`"),
then in `research/general-pq-carry-20260911/`:
`literature-calibration-20260913.md` items 7, 9, 23 (GGV 2017 Corollaries
7.9, 7.12, 7.13 and Remark 7.14; GGHV Prop. 4.3), `active-gap-two-finite-source-model.md`,
`immersed-source-cyclic-keller-reduction.md`, `nonmonic-immersed-squarefree-keller-reduction.md`,
`low-leading-root-budget-and-balanced-squarefree.md`,
`opposite-terminal-cluster-and-simple-face-exclusion.md`,
`cubic-actual-field-trace-polynomial.md`, `dc2-full-moment-boundary-transfer.md`
sections 5-6, `horizontal-corner-comparison.md`, and the obstruction
catalog entries A6-A11, A49, A50, B1, B5.

Mode: first a LITERATURE-DICTIONARY step, then DISCOVER, then FALSIFY.

TERMINAL CLAIM: original unrestricted JC2. The concrete target of this lane
is the family statement "no polynomial Keller counterexample has
gcd(deg P, deg Q)=16", equivalently: the cubic chart (alpha,beta)=(1,3) with
d=gcd(p,q)=4 is empty for all p=4m, q=4n, gcd(m,n)=1, including every
cuspidal stratum. GGV 2017 prove B=16 or B>20 (Cor. 7.12), so this would
be a new published-level statement; Zoladek's claimed B>16 has a known gap.

ESTABLISHED (repository, at their audited scopes): for the actual cubic
model, R=x*C(y)-c*y+d0 with C=y^3+A*y+B, c!=0; P,Q integral over C[x,R];
R integral over C[x,P]; C(R,P,Q)=C(x,y); the source end has one escaping
place E over x=0 with e=2, h=1, ell_E=1, residue field C(r_E),
s=K0(r_E), q_E=L0(r_E), deg K0=p, deg L0=q, C(K0,L0)=C(r_E); deg_y P(0,y)=p;
double-plus-simple C excluded; immersed squarefree and triple-root strata
give a smaller counterexample; for d=2 the squarefree leading data are
(0,3/2,3/2); the trace Tr_{C(x,y)/C(P,y)}(R^(p-1)y^2 dQ)=kappa*dy/y in the
triple-root stratum forces a missing place with x=infinity, y=0; in any
first-bounded constant-prefix chart at the opposite end with finite Q on
one generic branch the whole chart is regular and p/d divides the residue
P-degree (Nguyen input); deg_x P(x,0)<=p-2, deg_x Q(x,0)<=q-2; for alpha=1,
g>1 the leading edges are pure; y is primitive over C(P,Q) with the
primitive equation Gamma*Y^mu+A_2*Y^(mu-2)+...+A_mu=0.

QUOTED INPUT TO RE-CHECK FIRST (do not use before re-reading it): GGV,
J. Algebra 471 (2017), arXiv:1401.1784 v3, Corollary 7.13: for a standard
(m,n)-pair with B=16 (their B=gcd(N,M)), Dir(P)=Dir(Q)={(4,-1),(-2,1),(-1,0),(0,-1)},
l_{4,-1}(P)=lambda_P*R0^m with R0=x*(x*y^4-lambda0)^3,
l_{-2,1}(P)=lambda_P*R1^(4m) with R1=y*(x*y^2-lambda1), en(F)=(3,9).
Fetch the arXiv text (WebFetch) and confirm the exact statement,
hypotheses and the normalization ("standard (m,n)-pair in L^(1)") before
translating. FIRST TASK: prove or refute the dictionary between GGV's
standard-pair normalization and the repository's literal chart
(front-end note `unrestricted-minimal-source-front-end.md`): which source
and target transformations relate them, whether the repository's cubic
model at d=4 satisfies GGV's B=16 hypotheses, and what Cor. 7.13 then
says in repository coordinates. Expected translation (to be verified, not
assumed): P has Newton polygon with vertices (0,0),(m,0),(4m,12m),(0,4m),
m=p/4; the lower-right edge from (m,0) to (4m,12m) has face polynomial
x^m*(x*y^4-lambda0)^(3m); so P(x,0) has degree exactly p/4 with a nonzero
leading coefficient, and the opposite end x=infinity, y=0 carries ONE
cluster xy^4=lambda0 of multiplicity 3m together with the axis factor x^m.

FIRST GAP (after the dictionary): combine the opposite-edge structure
(a repeated cluster of multiplicity 3m at x*y^4=lambda0, plus x^m) with the
trace-forced missing place and the field/trace equation, and either
(1) exclude the cuspidal cubic strata at d=4 outright, or (2) construct a
genuine smaller Keller pair there (with polynomiality, constant Jacobian,
strict ordinary degree loss and noninvertibility all proved), or (3)
identify the exact first unsupported inference and a hostile control that
realizes the opposite-edge shape with a cusp and no contradiction.

Named predictions to state before computing: (i) in the opposite chart
x=lambda0*y^(-4)+..., the residue P-polynomial of the cluster has degree 3m
and Q is either finite on it (then p/d=m divides 3m, consistent) or polar;
(ii) the missing place forced by the trace lies on this cluster; (iii) if
Q is finite on the cluster the whole chart is regular and the pair
restricted to the cluster gives a polynomial parametrization of a nonproper
component with degree ratio m:n.

FALSIFIERS: the strengthened non-Keller control P0=r^p+r*w, Q0=x-r^q
(max-branch audit), which satisfies ring membership, bidegrees, the finite-Q
polar branch and C(R,P,Q)=C(x,y); the rational Keller pair
P=x^3y^6-x^2y^3, Q=1/(xy^2); the Jacobian-zero composition controls; the
automorphism P=x+y^n, Q=y+P^k wherever residual hypotheses are dropped.
Any step that also "excludes" these is wrong.

FORBIDDEN INFERENCES: assuming N=X (finiteness of the two-chart surface);
inferring a right factor or a smaller pair from ring membership and
valuations without the determinant (A6-A11, max-branch control); treating
GGV's Newton polygon as ours without the proved dictionary; discarding a
zero stratum; assuming the opposite cluster is simple (it is not).

CHECK: complete argument at its exact scope; SymPy oracle on explicit
controls (differentiate actual polynomials; never replay repository state);
frozen candidate with SHA256; no repository edits. Deliverables in
the lane's scratch directory::
`dictionary.md` (GGV normalization vs repository chart, with the re-read
statement of Cor. 7.13 quoted), `candidate.md` (working-packet header,
predictions, argument or first unsupported inference), `check_candidate.py`,
`report.md` (at most 600 words).
