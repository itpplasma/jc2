Route (B), GGV side — R3 uniform residue rigidity; terminal status **OPEN**.

14 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed**, for the
lemmas and the explicitly restricted sector theorem below. No uniform or
new fixed-degree decision is claimed; the terminal status is OPEN.

```text
TERMINAL CLAIM: for every d>=3, every polynomial solution of the corrected
  normalized GGV system has b=mu2=0, at BOTH leading roots; equivalently
  (Res_j) for every j=d-1>=2 under the reviewed dictionary.
ESTABLISHED: the dictionary [D], sections 1--4; corrected equation, degree
  cascade and residue identities [O], sections 0--3; full-Laurent and
  formal-origin controls [L], sections 1--4; middle block [U], sections 1--3.
  The packet's j<=5 decisions are inputs/controls, never extrapolated.
FIRST GAP: on the entire high-row/IC matching locus prove R!=0 when b!=0.
  Its bc!=0 part remains open. For c=0 the shared-root contact case below
  remains open, as does the separated case m!=0,d=3r^2,r>=3.
FALSIFIER: a complete normalized polynomial solution with b!=0, not a
  solution of a subset of rows. The syzygy control below only falsifies
  the proposed automatic gcd-divisibility step, not the terminal claim.
FORBIDDEN INFERENCES: mu0=0=>b=0; g^2|h without proof; dropping WK/g^2
  at a shared root; A|V without the high rows; local formal=>polynomial;
  omitting a leading root, mu3=0, lower mode or constant; translating y;
  Groebner bases over Q; fixed-degree checks as a uniform proof.
CHECK: check_r3_resj_uniform_astra.py, original square and bracket oracles,
  symbolic identities and d=3..8 controls, full-Laurent resonances and
  explicit non-solutions; no external CAS or Groebner computation.
```

## 0. Frozen sources and scope

Base read: `chris = main @ 00bccfb3d283f8450b05c0f2bdab99510fd2cc56`.
AGENTS.md, the worker preamble/packet, target, main's status and the lane
comparisons were read through the connected GitHub access. No files on
main/max/chris were changed. References below are files in this directory:

- [D] `h2ii-family-resj-astra-20260914.md`, sections 1--4, especially (14).
- [O] `ggv-b16-ode-opus-20260914.md`, sections 0--3.
- [L] `ggv-ode-all-d-astra-20260914.md`, sections 1--4.
- [U] `u4-ode-dense-termination-astra-20260914.md`, sections 1--6.
- Chart inputs: `h2ii-family-equality-endgame-opus-20260914.md`, Theorem 4.3;
  `h2ii-family-uniform-fable-20260914.md`, Theorem 4.1;
  `h2ii-family-res-certificates-sonnet-20260914.md`, sections 2--4.
- Controls: `../../docs/audits/b16-two-route-audit-20260914.md`, A.4, B, 8.

Primary source checked in HTML: Guccione--Guccione--Valqui,
*A differential equation for polynomials related to the Jacobian conjecture*,
[arXiv:1310.8249v3](https://arxiv.org/html/1310.8249v3), (3.8), sections 3.1--3.5.
We use the corrected necessary system, not the printed third IC.
The small-degree certificate note at this base still labels cofactor
certificates PENDING. No new cofactor replay or status promotion is claimed.

## 1. Exact target, including the zero-c stratum

Put m=mu3, b=mu2, c=[y^2]A, q=q1. Throughout q is monic of degree d>=3,
q(0)=m, q'(0)=0, deg A=2d, A(0)=-m^2/4 and A'(0)=b. Set

    mu1=-mc/3, mu0=bc/3, B=mq/4-by/6,
    E=6(A-q^2/4+B)^2-4yAA'-6B^2+byq^2-3mu1 y^2q+6mu0 y^3. (1)

The corrected last IC is m A''(0)=-6mu1. The substitutions for mu1
and mu0 are exactly [O], section 2, also when m=0; the checker obtains
[y^2]E=-m(mc+3mu1), [y^3]E=6mu0-2bc from independent generic jets.

[D], (14), identifies (Res_j) with b=0, NOT just mu0=0. Therefore
excluding bc!=0 alone leaves b!=0,c=0. No converse of the residue
identity is supplied by [D], which explicitly warns against that converse.
The note treats both strata. It does not assert they have equal difficulty.

Let a=[y^(2d)]A. For both roots of

    f_d(a)=(6-8d)a^2-3a+3/8=0,                             (2)

[D], section 4, gives nu=(3d-2)/(2d-1), tau=b_3(nu;x),

    x=((4d-3)a+3(2d+1)/4)/(3(2d-1)),  x*tau!=0.           (3)

This is a bijection onto both chart roots; b=(3x/tau)P_1.
No new coordinate change of the marked variable y is performed.

## 2. The middle block as a cofactor problem

Use the factorization proved in [O], section 1:

    L=3q^2-3mq+2by,
    V=3q^4/8-3mq^3/4+3byq^2/2+mc y^2q+2bc y^3,
    M=4yA'-6A+L,                  E=V-AM.                 (4)

**Lemma 1.** On the full high-row/IC locus of [U], section 1,
M is the Euclidean quotient of V by A and E is its remainder.
Thus E=0 there iff A|V, with multiplicities, not just common roots.

Proof. The low rows through 3 vanish, while the high rows 2d through
4d vanish. Consequently E=y^4R with deg R<=2d-5, hence deg E<deg A.
Equation (4) and uniqueness of Euclidean division prove the claim.
No root is assumed simple. Without the high rows the converse fails:
q=y^3,A=y^6,mu=0 has A|V and all IC but f_3(1)!=0. QED.

For bc!=0, [L], section 4, excludes nonzero common roots of A and q.
More precisely gcd(A,q)=1 when m!=0 and gcd(A,q)=y when m=0:
V at a zero of q is 2bc y^3; at m=0, ord_0 A=1 and ord_0 q>=2.
This refinement is a necessary condition, not a parity exclusion.

**Lemma 2 (a global, nonreduced factor representation).** For a solution
with bc!=0 define D=A if m!=0 and D=A/y if m=0. Put N=deg D and

    G(t)=2m-4bt-(8mc/3)t^2-(16bc/3)t^3, f(t)=tG(t),
    H(t)=q(f(t))-G(t).                                    (5)

There is a monic polynomial a_*(t) of degree N (2d or 2d-1, respectively)
with a_*|H, a_*|D(f), and gcd(a_*,tG)=1. Moreover, modulo a_*,

    3G^2 H' = 8 A'(f)(4f A'(f)+3G^2-3mG+2bf).            (6)

Proof. In the finite algebra C[y]/(D), both q and y are units. Set t=y/q.
The identity V=(3/8)q^3(q-G(y/q)) gives q=G(t), y=f(t).
Thus C[t] surjects onto this algebra; its kernel is generated by a monic
polynomial a_* of degree dim C[y]/(D)=N. This proves the divisibilities
and the unit assertion even for nonreduced D. Differentiating E=0 gives
V'=A'M modulo D. Direct differentiation of the displayed expression for V,
then substitution (y,q)=(f,G), gives V'=(3/8)G^2(q'(f)f'-G'). This proves
(6), without differentiating a quotient-ring equality. QED.

At m=0, f=-4bt^2-(16bc/3)t^4; that branch is not removed. The factor
representation makes the full L-dependent slope condition explicit but
does NOT prove that the required factor a_* cannot occur. No simple-root
count or equation-only parity argument is being substituted for that gap.

## 3. The c=0 branch: the exact primitive obstruction

Assume b!=0,c=0. Use the polynomial reconstruction [D], section 4:

    2(p-y p')=m+q-3yq',       p1=(A+qp-3q^2/4)/y,
    3y q0'=b-2pq'-p1+qp'+2y p1',
    2y p0'=2p q0'+p1 q'-qp1'.                             (7)

Here p=p2. Its free linear coefficient may be fixed to zero; adding it
back replaces p1 by p1+lambda*q and changes none of g or K below.
Both integration constants in q0,p0 are retained. With
P=X^3y+X^2p+Xp1+p0, Q=X^2y+Xq+q0, the last bracket row is

    p1 q0'-q p0'=0.                                      (8)

The checker constructs P,Q and differentiates their bracket directly.
From [D]'s leading coefficients, deg(p,p1,q0,p0)=(d,2d-1,2d-1,3d-2).
Write g=gcd(p1,q) monic, r=deg g, q=gv, p1=gu, gcd(u,v)=1.
Then v is monic, deg v=s=d-r, deg u=d+s-1. Equation (8) gives
q0'=hv, p0'=hu for a nonzero polynomial h of degree d+r-2.
Also g(0)!=0: m!=0 suffices, and when m=0 one has p1(0)=b!=0.

**Lemma 3.** Set K=pv-yu. There is a polynomial W, deg W<=2r-1, with

    g^2v'-2yh=vW,        g^2u'-2ph=uW,                    (9)
    g^2(K'-p'v+u)=WK,                                    (10)
    2yg^2K'-2(yW+g^2)K=g^2v(3yq'-q-m).                   (11)

Proof. The X row is 2hK+g^2(uv'-u'v)=0. Coprimality of u,v gives (9);
degree comparison in its first equation gives the bound on W. Differentiate
K to get (10), then use the X^3 row of (7) to get (11). These are polynomial
identities; no division by g at a root is permitted. QED.

Among these full solutions, the following three conditions are equivalent:

    W=0;                    g^2|h;               gcd(g,K)=1. (12)

Indeed W=0 implies g^2|h by (9) and gcd(g,y)=1. Conversely put h=g^2 l;
necessarily s>=2 and deg l=s-2. The X row implies
u(v'-2yl)=v(u'-2pl). Since deg(v'-2yl)<deg v, both parentheses vanish,
so W=0. From (10), gcd(g,K)=1 implies g^2|W, hence W=0 by its degree bound.
Finally W=0 gives h=0 at every root alpha of g, and the X^2 row at that
root is b=2g'(alpha)K(alpha). Thus each such root is simple and K(alpha)!=0.

**What happens at the contacts omitted by (12).** If g(alpha)=K(alpha)=0,
the X^2 row instead gives b=3alpha h(alpha)v(alpha)!=0. Thus alpha,h(alpha),
v(alpha),W(alpha) are nonzero. If k=ord_alpha g and
ell=ord_alpha(3yq'-q-m), equation (11) gives

    ord_alpha K=2k+ell.                                  (13)

The polynomial in ell is not identically zero, since q has degree d.
Indeed (10) first gives ord K>=2k; on the left of (11) the unique lowest
term is -2yWK, and the right has order 2k+ell. When m=0 this reads
ord K=3k-1. It does NOT force k>=2 or a critical-root condition when m!=0.
In particular WK/g^2 need not vanish at alpha.

## 4. A uniform exclusion in the separated-gcd sector ONLY

**Theorem 4.** A solution with b!=0,c=0 and gcd(g,K)=1 must have
m!=0, d=3r^2 with r>=3, and a=-1/[4(2r-1)] (the negative leading root).
Consequently this separated sector is empty
for m=0 at every d, and for m!=0 except possibly d=27,48,75,... .
This is not an exclusion of the shared-root contact sector.

Proof. By (12), v'=2yl, u'=2pl, deg l=s-2. Let

    gamma=(3d-1)/(2(d-1)),       ell0=a+gamma-3/4.

The leading coefficients of p and p1 are gamma and ell0, respectively
([D], section 4, or the leading rows of (7)). Comparing u'=2pl and
v'=2yl gives ell0(2d-r-1)=gamma(d-r), hence

    a=(3r+1)/(4(-2d+r+1)),
    f_d(a)=-(3r^2-d)(3d-1)/(2(-2d+r+1)^2).               (14)

The denominator is nonzero since r<=d-2. Equation (2) yields d=3r^2;
in particular r>=1. Substituting d=3r^2 in a gives -1/[4(2r-1)].
These equalities are symbolic in d,r, not a finite scan.

For the remaining assertions put D0=g-2yg', D0'=-g'-2yg''. The X^2
and X^3 equations, with v'=2yl,u'=2pl, yield

    b=(3/2)g^2vv'+2g'K-gK',
    2D0 K=mgv+g(g-3yg')v^2-2by.                          (15)

Differentiate the second identity and eliminate K,K' using (15). Clearing
the nonzero polynomials g,D0 gives

    Z=2gD0(m-gv)v'+(g^2D0'-3D0^2g')v^2
                  -2m(gD0)'v+4byD0'=0.                 (16)

For an explicit check of the elimination, put F=mgv+g(g-3yg')v^2-2by,
K*=F/(2D0), K'*=[(3/2)g^2vv'+2g'K*-b]/g. Then
(2D0 K'*+2D0'K*-F')gD0=-g Z/2, verified by expansion. Neither g nor
D0 is the zero polynomial; D0 has coefficients (1-2i)[y^i]g.

If m=0, (16) says v|yD0'. But deg v=3r^2-r>r>=deg(yD0'), so D0'=0.
Characteristic zero then forces g constant, contradicting r>=1.
If m!=0, v'(0)=0 and q'(0)=0 imply g'(0)=0. Write
 g=g0+g2 y^2+..., v=m/g0+v2 y^2+... . The y coefficient of Z is
-4m^2g2. Hence g2=0. A nonconstant g with g'(0)=g''(0)=0 has r>=3. QED.

## 5. A falsifier of the tempting shortcut, and prediction record

Take g=y-1, v=1, u=y, h=1, p=y^2+(y-1)^2/2, and integrate
q0'=1, p0'=y. Directly [X^0][P,Q]=[X^1][P,Q]=0, while

    [X^2][P,Q]=-3y(y-2),   [X^3][P,Q]=-3y^2+2y+2,
    K=(y-1)^2/2,          W=-2y.                         (17)

Thus the first two rows do NOT force g^2|h. This is not a normalized
solution and not a counterexample to C_d. At alpha=1, K'=0 but
p'v-u=1 and WK/g^2=-1: they cancel, rather than separately vanish.
This refutes the attempted intermediate contact cancellation as well.

The predicted conditional factorization (14), the curve identities and
bracket identities passed. Two hoped-for deductions were rejected before
being used: automatic g^2|h, and disappearance of WK/g^2 at a contact.
An exploratory oracle also used the wrong sign for the X^3 row in the
second identity (15); its nonzero output was corrected to
2D0K-F+2y(B2-b)-gv(B3-m)=0, where Bi=[X^i][P,Q].
No failed deduction is a hypothesis silently imported into Theorem 4.
The final checker reports **122 PASS, 0 FAIL, under 4 seconds** locally. Its
finite controls are not new fixed-degree decisions or a uniform proof.

## First gap

Under all high rows and all corrected IC, prove R!=0 whenever b!=0,
for every d>=7 and both leading roots; d<=6 are packet controls only.
For bc!=0, Lemmas 1--2 provide no exclusion of the necessary factor with
its L-dependent slope condition. For c=0, neither the contact case
(9)--(13) nor the separated m!=0,d=3r^2,r>=3 case is excluded.
For example, the c=0 problem at d=7 is forced into the contact case,
but that is NOT a decision of d=7 or (Res_6).
No solution of the complete normalized system with b!=0 was found.
The terminal claim remains OPEN, not CONDITIONAL on a proved producer.

Delivery: the two packet files are published in one commit through the
connected GitHub Git-data API on
`worker/r3-resj-uniform-astra-b-20260914`, based on the frozen chris commit
above. No main, max or chris ref is updated. The delivery rerun produced
122 PASS, 0 FAIL in 3.071 seconds. DNS still prevents a local clone;
the repository-wide gate was not run, and no independent review is claimed.

## Controls

- Both leading roots are checked at d=3..8. No statement divides by m.
  The homogeneous family survives for every d; the d=3 family
  q=y^3+m,A=-q^2/4 survives. Full-Laurent resonances at d=12,27 are retained.
- The U4 rational d=3 high-row/IC match is reconstructed exactly and still
  has E=-6y^4(2255y+538)/47265625!=0. Euclidean division independently
  reproduces that remainder. Its failure does not prove a uniform failure.
- The degree-zero arbitrary-b solution survives outside d>=3. GGV 3.1
  satisfies E with mu0=2 but fails A(0); the checker tests both facts.
- Lower modes and constants are not discarded: the polynomial converse
  [D] is the only chart dictionary used, and (7) retains its kernel and
  integration constants. H/alpha zero strata are not divided away.
- Abhyankar J(C,D)=C, Jacobian-zero compositions, and the triangular
  automorphism with degree gcd 16 are differentiated directly. No new
  perfect-power inference or untracked map to (1) is used.
- Completion f+alpha*w, the finite-row family, (32,48) near-Keller and
  extreme-row controls remain outside the asserted normalized ODE input
  unless the full dictionary applies. Their missing descent/top form,
  J_11 and row-2 conditions are not dropped. No new ODE incarnation of
  those chart controls is asserted or numerically replayed; see audit 8.
