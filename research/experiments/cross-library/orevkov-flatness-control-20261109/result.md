# Orevkov's index-one non-flat immersion as a flatness control

2026-11-09. Read base: `38a2637f268f2a979c5cba48d8c3c4235529c1b2`.
Author-only; independent review not run. Exact checks: `check.py`
(32/32 pass, output in `check.log`).

Source: S. Yu. Orevkov, *Counter-examples to the "Jacobian Conjecture at
Infinity"*, author-hosted `jci-e.pdf` (32 pp., SHA256
`da63bd42c81bb62e7165dec9d948c1939129ac0e2c8e947374428118082b6b67`, the same
file as the 23 Sep triage), listed in [literature](../../../../docs/literature.md)
line 35. Read in full, sections 1-5. Section 3 coverings (3.3-3.4) and the
explicit curve of Lemma 3.1 were read, not recomputed. Section 4.3 is
labelled nonrigorous by the author and is not used.

**VERIFIED verdict.** Every boundary-only law of the repository that I could
evaluate holds on Orevkov's example, because the resolved boundary of his
non-flat (+1)-pair has the same graph, the same canonical class and the same
output orders as a flat compactification. The reviewed restrictions that the
example's data fail are the ones that read the valuations of the source
coordinates x,y at the dicritical: balanced exclusion C1 (reviewed) and
GGV's slope-one corollary B8 (literature) when the blow-up position
alpha2 is nonzero, and Theorem B (e>a-M) when alpha2=alpha3=0. In the
remaining position alpha2=0, alpha3!=0 the dicritical is a sharp
noncoprime mixed prime (M,a,e)=(3,6,4). It passes C1, B8 and Theorem B.
The sharp-layer rows C4 (PR #38) and Cc10 (author-only) remove it unless
the point of D~ on E5 is one of Orevkov's eight singular parameters. I did
not decide this, so it is open whether the repository rows recover all of
Orevkov's Proposition 4.1.

**BEFORE/AFTER: unchanged.** No hypothetical Keller source is removed. The
packet calibrates which existing rows use flatness, and refutes the uniform
version of Orevkov's composition step on genuine automorphisms (section 5).

## 1. Data of the example

Notation of the paper. U is a surface with a smooth rational curve l, l^2=+1;
f: U\l -> C^2 is a holomorphic immersion, meromorphic on U, of index one, and
not injective (Proposition 0.2). After blowing up points of l the map is a
morphism from X~ to a compactification X of the target plane.

- Topological degree mu = mu_inf f* = 21 (p. 20).
- One dicritical component D~ (d=1), mapping birationally (m=1) onto the
  affine branching curve D = f(D~). Branching order n=4: the Jacobian of f
  vanishes to order 3 on D~ (Prop. 2.2). In JC2 language D~ is a missing
  prime with e=4, residue degree f=1. m=1 follows from m1 = m x d1 d2 R1
  (proof of Prop. 2.5) with m1=21, x=a+n=7, d1=1, R1=3.
- D is parametrized by polynomials of degrees 60 and 9 (Lemma 3.1); it has an
  A4 point at t=0, seven A2 cusps at t1..t7, two characteristic pairs at
  infinity (splice weights (20,3),(112,3)), and nodes (section 4.3 mentions a
  simple double point; the number is not stated).
- Index formula (7): 1 = 21 - (4 + 8*(6-4)): at the eight singular parameters
  the local degree of f* is 6 > n.
- Splice solution (end of section 2.4): R1=3, D1=D1~=20, m1=21, n1=1,
  Q2~=17, n=4, R2=112, D2=D2~=3, m2=4, n2=2, Q2=68, a=3. If realized by
  polynomials: deg P=600, deg Q=90 (formula (16), equation (24)).
- Common resolution (Fig. 17): 20 curves E0..E19 over P^2 (Fig. 20), E0 the
  strict source line, D~=E6. Pole orders (p_j,q_j) of (P,Q), with
  (P)=(P)aff-sum p_j E_j:

  | E | 11 | 17 | 19 | 18 | 16 | 15 | 14 | 13 | 12 | 10 | 9 | 8 | 7 | 0 | 1 | 2 | 3 | 6=D~ | 5 | 4 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | E^2 | -7 | -3 | -1 | -2 | -3 | -2 | -2 | -2 | -2 | -3 | -2 | -2 | -4 | -1 | -2 | -2 | -4 | -1 | -2 | -2 |
  | p | 1 | 7 | 20 | 20 | 20 | 40 | 60 | 80 | 100 | 120 | 80 | 40 | 180 | 600 | 420 | 240 | 60 | 0 | -20 | -40 |
  | q | 0 | 1 | 3 | 3 | 3 | 6 | 9 | 12 | 15 | 18 | 12 | 6 | 27 | 90 | 63 | 36 | 9 | 0 | -3 | -6 |

**VERIFIED (check.py).** The graph is unimodular and contracts to one
(+1)-curve; the generic level curves of P meet E19 seven times and D~ sixty
times, those of Q meet E11, E19 once and D~ nine times, exactly the arrows of
Fig. 17. The q column off {E11,E17} equals 3 times the pole order of
Orevkov's polynomial rho=sigma^2 tau^3 (section 4.2). On E17, rho is
finite while Q has a simple pole.

**VERIFIED anomaly.** Read literally, the E4,E5 entries say that P and Q both
vanish on curves contracted to one target point. Then P=0 meets E4 sixty
times, and a point (0,c) near that target point would have at least 360
preimages, more than mu=21. The entries agree with 3*v(rho) and are probably
container bookkeeping rather than orders of an actual pair. Nothing below
uses them; generic level curves are computed with those values set to zero.

## 2. Boundary-only laws on the example

The boundary of the blown-up non-flat pair has the same dual graph,
self-intersections and canonical class (Props. 1.3-1.4 hold for any (+1)-pair)
as the flat X19. Every law computable from those data therefore takes the
same value on the example and on a hypothetical flat realization.

| Law | Value on the example | Check |
|---|---|---|
| Log discrepancy (V) a(D)+ord_D J = o_D a(D') ([cr1](../../../coord-20260922/cr1-valuative-tree-jacobian/proof.md)) | at D~: a=1+3=4 = e*a(D)=4*1; at all 20 curves ord(dx^dy) from the flat charts satisfies adjunction K.E_j=-2-E_j^2 | computed |
| Residues along boundary curves (PLAN s5 item 2): (P).E_j=(Q).E_j=0 | holds on all 20 curves for generic levels, with the arrow counts above | computed |
| Riemann-Hurwitz on level curves (items 1, 4; [transport](../../source-first/boundary-defect-transport-20261021/result.md) chi=mu-R_aff-B) | Q=c: genus 3, 11 punctures, chi=-15=21-9*4; P=c: genus 77, 67 punctures, chi=-219=21-60*4, both from adjunction on the boundary data | computed |
| Euler additivity / genus-drop budget F2, mu-1=sum m_i+sum(d_x-m_i) (item 3) | 20=4+8*2; it is the index-one identity (7), which Orevkov's remark on p. 10 identifies with the Euler computation in the flat case | arithmetic computed; identification read |
| [Reciprocity ledger](../../source-first/reciprocity-ledger-20261021/result.md) chi(C)=2-(d-1)(d-2)+2Delta_inf-r | right side as above; the plane form needs a degree d and holds formally with d=600 only for a flat realization | not separately computed |
| [Parshin ledger](../../source-first/parshin-infinity-ledger-20261021/result.md) M E^2=sum v_D(x) at mixed E | with x of the flat frame: 3*(-1)=-1+(-2); for P,Q it is the residue row above | computed |
| A2 d>=2mu+5, mu<=floor((d-2-r tau ceil(3/tau))/2) | 600>=47; 21<=289 (tau=20, r=1) | computed |
| Nonproper budget d=mu+eta+S, deg Gamma in tau Z | S=3*1*60=180, eta=399>=1; deg D=60=3*20, parameter degrees (60,9) proportional to (600,90) as Chau's theorem requires | computed |
| B5-B7, mu>=5 | g=30, max degree 600, mu=21 | computed |

None of these fails. They cannot separate the example from a flat source.

## 3. Restrictions the example violates

Put Orevkov's flat frame on a hypothetical realization: x,y with the centres
of sigma1,sigma2 at the infinite point of y=0, those of sigma7,sigma8 at that
of x=0, and free centres alpha2 on E2 and alpha3 on E3 (section 4.1). With
t=1/x, u=x^2y-alpha2 x-alpha3 the curves E4,E5,E6 are the toric divisors of
weights (1,1),(2,1),(3,1) in (t,u), forced by the chain E3-E6-E5-E4 and its
self-intersections. Since y=alpha2 t+alpha3 t^2+u t^2 and dx^dy=-dt^du,
the dicritical D~ has v(x)=-3, v(dx^dy)=3=e-1, and

| Position | v(y) on D~ | Profile (M,a,e) | Repository verdict |
|---|---|---|---|
| alpha2!=0 | 3 | (3,3,4), res(xy)=alpha2 | excluded by C1, balanced exclusion ([packet](../../source-first/balanced-missing-prime-exclusion-20261007/result.md), reviewed); also by B8: v_E3(P)=-60 with v_E2(P)=-240 forces the E2-initial form c x^240 (xy-alpha2)^180, an edge of slope 1 (GGV16 Cor. 1.6) |
| alpha2=0, alpha3!=0 | 6 | (3,6,4), sharp e=a-M+1, gcd 3, res(x^2y)=alpha3 | passes C1, Theorem B, C3. C4/Cc10 apply: the marked point is q0=f(D~ cap E5) (the residue coordinate of the sharp chart is s=u^3/t, with s=0 on E5). They require D to have a singular branch at q0 with local fibre length >=5. This holds iff D~ cap E5 is one of Orevkov's eight special parameters (local degree 6). I did not determine that |
| alpha2=alpha3=0 | 7 | (3,7,4), e=a-M | excluded by Theorem B ([packet](../../source-first/unconditional-realization-20261021/result.md) section 3, PLAN row C2) |

The frame cannot be improved by triangular automorphisms: x+h(y) keeps
v=-3, and y+g(x) with deg g>=1 creates a second pole. Orevkov's Lemma 4.2 is
uniform in alpha2, alpha3; nothing I read fixes alpha2.

**What these rows consume.** C1, B8 and Theorem B all need the global source
coordinates x,y (weighted tops of polynomials, Newton edges, absence of
negative-weight monomials). On U there are no such coordinates, so they do
not apply to the example. They are the existing rows that use flatness.
The middle position is left to the sharp-layer rows C4/Cc10, whose verdict
depends on where D~ meets E5.

## 4. Where section 4 uses polynomials in the same x,y

1. Section 4.1: P and Q are regular on the same C^2 = X19 minus the boundary
   E0..E19, a blow-up of P^2 at its line. This is the flatness hypothesis.
   It turns the immersion's boundary orders into (24) and Newton polygons
   of P and Q in (x,y) and in the charts (x2,y2), (x3',y3')=(t,u) and
   (x10',y10')=(x,z) (Lemma 4.1, Figs. 21-22).
2. The frame (x,y) and the centres are fixed by both pencils jointly (common
   resolution, Fig. 17).
3. Lemma 4.2 and section 4.2 use only Q: a single polynomial whose supports in
   the three charts satisfy the containments. Subtracting rho^3, then rho^2,
   then rho, the propagation inequality deg_z b_m - ord_z b_m >= (3/2)(m+6a)
   forces Q=rho^3+c2 rho^2+c1 rho. That contradicts the required nonzero
   coefficient of x^-1 z (Fig. 22), the term giving Q a simple pole on E17,
   where rho is finite. The Jacobian enters only through the boundary data
   (orders, canonical class), not in section 4.2.

## 5. Generalisation attempt and the first gap

**HYPOTHESIS tested.** For every hypothetical Keller pair with a mixed-sign
missing prime E, the boundary orders of P and Q on a common resolution give
simultaneous Newton-support constraints which force a composition form
Q in C[rho] for a polynomial rho, or a contradiction.

**First unproved implication:** boundary data of E => the space L of
polynomials whose poles are bounded by Q's divisor at infinity is contained
in C[rho] for some rho with k*div_inf(rho)=div_inf(Q) away from a set Sigma
of boundary curves. In the example Sigma={E11,E17} and Lemma 4.2 proves
this containment for that fixed graph and every alpha2, alpha3. No
source-forced producer of the containment exists for an arbitrary E.

**VERIFIED falsifier of the uniform form (automorphisms).** For
P=x+y^m, Q=y+P^k (m,k>=2, checked for (2,2),(2,3),(3,2),(5,7)): J=1, the
pole orders of Q are k times those of P except on the dicritical of the
P-pencil, where P is finite and Q has a simple pole. That is the pattern of
E17, yet the remainder Q-P^k=y is nonzero and Q is not in C[P]. A uniform
"divisor of Q equals k*div(rho) off Sigma => Q in C[rho]" is false on genuine
automorphisms. Orevkov's contradiction comes from the emptiness of the
remainder support in his three charts. That emptiness is specific to the
graph, as Lemma 4.2's slope 3/2 shows.

**Non-Keller control (by reading).** The
[residue-curve packet](../../source-first/residue-curve-function-field-20261021/result.md)
states that non-Keller polynomial maps realize every positive-sum sharp
mixed profile with gcd(M,a)>1 to any finite Keller order, which includes
(3,6,4). Finite data at E therefore cannot exclude the surviving position.
Excluding it needs data from all 20 boundary curves, as in Lemma 4.2. Not
recomputed here.

**Stop.** The next step would be a Lemma 4.2 for an arbitrary graph. It
needs a source-forced bound on L, and none is available. No conditional
suffix is developed.

## 6. Archive search

`grep -rIl -E 'jci-e|Jacobian Conjecture at Infinity'` hits: `docs/literature.md`;
`research/autonomous-20260923/row8c-literature-history-low/triage.md`;
`research/jobs/W16_BRIDGES/.../global-source-low-multiplicity-orevkov-audit-20260926.md`;
the `big-picture-after-bl2-max` strategy, source and patch files; and
`research/coord-20260924/row8c-global-active-support/review-luna-low/run.jsonl`.
All of them read only the introduction, Prop. 0.2 and sections 4.1-4.2. They
use the paper as a historical mechanism or to warn that the section 2.4
equations hold only under its hypotheses. None used the example as an
admission test, and none checked a repository restriction against it. No
other file mentions (+1)-pairs or non-flat immersions.

## 7. Limits

- The flat-frame valuations in section 3 assume a hypothetical realization
  in Orevkov's normalized frame; they describe what a flat source would have
  to satisfy, not a property of U.
- Open item that would settle section 3: is D~ cap E5 one of the eight
  special parameters? This needs the graph of Fig. 7 (upper part)
  reconstructed near D~. The contracted chains over the cusps are blown down
  in Fig. 17 and leave no trace there. Local fibre length ell in Cc10 is
  identified with Orevkov's local degree mu_x f* without proof.
- The P values on E11..E19 from Fig. 22 were checked by hand only (E11, E12,
  E17, E19); the Q values are checked by the script through rho.
- The coverings of section 3.3-3.4, the curve of Lemma 3.1 and the node count
  of D were not recomputed. Rows A3, A4 and the E/G library rows were not
  evaluated.
- Fig. 20 at E4,E5 (section 1) and the label (0,-1) of P10' in Fig. 22, which
  reproduces Fig. 20 only as (-1,0), were read as typographic.
- Review status: author-only, no independent reconstruction.

## 8. A short proof of Proposition 4.1 by an elliptic pencil (added 2026-11-09)

Independent review of this section only: `review-section8.md` (PASS, no
proof-graph node). Author's exact checks: `genus.mpl`, output `genus.log`
(Maple `algcurves`).

**Claim.** No polynomial pair realizes Orevkov's boundary data, for every
position alpha2, alpha3. This recovers his Proposition 4.1 without Lemma 4.2.
It covers every position, including alpha2=0!=alpha3 (profile (3,6,4)), by an
argument outside the repository rows. Whether C4/Cc10 remove that position
stays open (section 7). Independent review: `review-section8.md`, PASS with
these two wording repairs applied.

**Proof.** Suppose P,Q in C[x,y] realize the data in the frame of section 3,
and let rho=sigma^2 tau^3 as in section 4.2 of the paper.

1. By the valuations of rho on E0..E19 (section 1 and `check.log`) and the
   boundary graph, the closure of a generic level curve L_c={rho=c} meets the
   boundary of X19 only in one point of E17 and three points of D~=E6, and
   rho has no base point on the boundary. By adjunction K.F=0 and F^2=0, so
   L_c is a smooth curve of genus one.
   VERIFIED independently: for alpha=(0,5),(2,5),(0,0) and c=3/7 the curve
   rho=c is irreducible of genus 1; for the first two it has one place at
   [0:1:0] and three at [1:0:0], and no affine singular point.
2. Q has pole order 0 on D~ and at most 1 on E17 (Fig. 20). So the restriction
   of Q to the compact elliptic curve has at most one simple pole. A function
   on a curve of genus one with at most one simple pole is constant.
3. Hence Q is constant on the generic level curve of rho, so J(rho,Q)=0 and,
   the generic fibre of rho being irreducible, Q lies in C[rho]. Then Q is
   regular on E17, contrary to its simple pole there (alternatively, using P
   and the Jacobian, deg Q=90
   and J(P,Q) constant would force Q linear in rho, of degree 30).

Only the orders of Q on D~ and E17 and the divisor of rho are used. The
orders of Q on the other 18 curves, the Jacobian and P are not used.

**The general statement behind it (trivial, for any polynomials).** For
rho,Q in C[x,y] with rho of irreducible generic fibre, put

    s(Q,rho) = sum over dicritical curves C of rho of
               deg(rho|C) * max(0, -v_C(Q)).

This is the pole degree of Q on a generic level curve of rho. If
s(Q,rho) is smaller than the gonality of that curve, then Q is in C[rho].
On a genuine automorphism (x+y^m, y+P^k) with rho=P the curve is rational
and s=1, so nothing follows, as it must.

**What it is and is not.** It is a consumer of flatness: rho exists only as
a polynomial in global x,y, and the argument needs the compact level curve.
It needs the orders of Q on the dicriticals of rho, which here come from the
whole boundary tree, not from the missing prime alone. BEFORE/AFTER for the
Keller class: unchanged; Orevkov had excluded this example. Candidate use:
the open one-pole rows of the mu=5 rung (PLAN section 6), where a
polynomiality obstruction at a known boundary tree is exactly what is
missing. Not attempted.
