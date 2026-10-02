# Axis-frame inference falsifier: unbounded light sheets on a rational carrier

2 October 2026. EXACT SCOPED NO-GO, NOT an all-Phi or full-polynomial-source
falsifier. No source exclusion, global allocation or mu upper bound.
Fresh independent review and controller promotion pending.

## Freeze and public capsule

Observed initial HEAD: `a85f42fba21617d29fa86724766b9cb65f26665a`.
Initial full staged-plus-unstaged `git diff --binary HEAD` SHA256:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(empty tracked patch). Read public `proof_context.py status`, then job
`B0/whole-source-completion-sol-20261002/all-phi-axis-globality`.
The job requires the COMPLETE actual all-Phi source, all remaining
extensions, all residue degrees and every cancellation. This control
falsifies only its named axis-globality inference, never those premises.
Input SHA256, all paths beneath `research/jobs/B0/sol-global-descent-20261002/`
unless named otherwise:

- mathematical contract (`docs/agent/mathematical-contract.md`):
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- `sol-20261002-general-n-algebra.md`:
  `06b44ebab675140401412a93e9a05a0fcee61a58a942f6f0383685d76bea23a0`.
- `sol-20261002-general-n-support.md`:
  `4f0780564b7032e1e5a256d1a9afd2cb117fc3c0296604f0c5fca63d9245be1b`.
- `sol-20261002-general-n-algebra-review.md`:
  `25aba9a08af81c5bfa9c3b5c7cf77b15637b7f8a12390fdb7c5646a54bde285f`.
- `sol-20261002-general-n-support-review.md`:
  `7d9e7f7385f8ccf5daa073ed8930e8d6b3ff7478dcd3e9507a030154a5db6dc1`.
- `sol-20261002-general-n-dual.md`:
  `52091210fb9dabe2c85013dd9de4262c5d1ba892329b9fcedd7cad3e5415310d`.
- `sol-20261002-opposite-corner.md`:
  `745a48b608b4a42c488fbce127ed66633a73a9c69ac285f979818a9072114829`.

## Actual source hypotheses and precise inference tested

Use ONE actual polynomial Keller pair S=C[x,y], R=C[P,Q], K=Frac R,
L=Frac S, J(P,Q)=kappa!=0, ALL g>=3, arbitrary canonical N, coprime
1<r<s, d=rg,e=sg, coprime p>q>=2, with the reviewed COMPLETE coupled-Phi
source gap, finite key algebra and strict coordinatewise supports.
The reviewed field is Frac(gr R)=C(M^h,xy), M=x^p y^q, and the ordinary
extension contribution is e0*f0=h(p-q). Every OTHER extension is y-pole,
x-ZERO. Their full sum is the open original-source obligation.

The inference tested here is narrower:

    finite axis map + etale normal direction + ENTIRE polynomial axis
    jets of BOTH commuting dual fields => bounded/excluded light-sheet sum.

The uniform rational family below retains these axis hypotheses and has
unbounded light-sheet sum. It deliberately loses global polynomiality,
finite support, and the all-Phi monomial/key structure. No isolated profile,
single-key derivative, cyclic P-root cover, scalar different or Fitting
rewrite is used as a producer.

## 1. Both actual polynomial axis rows

Write P=sum_(i>=0) x^i P_i(y), Q=sum_(j>=0) x^j Q_j(y). For an actual
polynomial source these sums terminate. Constant Jacobian gives EVERY row

    sum_(i+j=n+1) [i P_i Q_j' - j P_i' Q_j]
        =kappa if n=0, and 0 if n>=1.                    (1)

In particular P_1 Q_0'-P_0' Q_1=kappa, so gcd(P_0',Q_0')=1.
Both complete dual fields are

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(P_x partial_y-P_y partial_x)/kappa.             (2)

They preserve original S, act as the target coordinate derivations, and
commute. Their commutator kills P,Q and therefore kills the finite
separable field extension L/K. On x=0 their coefficient rows are
(Q_0',-Q_1)/kappa and (-P_0',P_1)/kappa. Neither one is discarded.

The axis map y->(P_0(y),Q_0(y)) is finite and birational onto its image.
Finiteness follows from any nonconstant polynomial coordinate. Its image
normalization is A1: a finite map from A1 gives a rational projective
normalization with only the one infinity point in its complement. Thus
factorization through that normalization is a polynomial h(y). Then h'
divides both P_0',Q_0'; gcd=1 forces h linear. This does not prove an
embedding: an immersed nodal axis can identify two finite points.
It does not count valuations centered at the CLOSED infinity flag
(x=0,Y=1/y=0), which is distinct from the generic axis prime.

## 2. Uniform rational control with the complete commuting frame

For ANY integer m>=1 define, over Q,

    A_m(T)=T-sum_(j=1)^m 1/(T-j)-sum_(j=1)^m 1/j,
    f_m(T)=A_m'(T)=1+sum_(j=1)^m 1/(T-j)^2,
    a_m=f_m(0)=1+sum_(j=1)^m 1/j^2 !=0.

Use the ORIGINAL rational function field C(x,y), with no cyclic source
cover or added key root. Set

    T=x^2 y,
    P=x f_m(T),
    Q=A_m(T)/P^2 = y [A_m(T)/T]/f_m(T)^2.               (3)

A_m(0)=0. Consequently P,Q lie in C[y][[x]], and every x-jet is a
polynomial in y. All their rational denominators are units along the
ENTIRE affine axis x=0. They are regular on a Zariski open neighborhood
containing that axis. Every coefficient of BOTH fields (2), with kappa=1,
also lies in C[y][[x]] and is polynomial in y at every x order.

The Jacobian proof is uniform, exact and independent of m. Since

    dP=f_m d x+x f_m' dT,
    dQ=P^(-2) f_m dT-2 A_m P^(-3) dP,
    dx wedge dT=x^2 dx wedge dy,

one obtains dP wedge dQ=P^(-2) f_m^2 x^2 dx wedge dy=dx wedge dy.
Thus J=1; the two full rational fields commute exactly, not merely to
finite jet order. Their formal axis carrier is preserved by both fields.
This is stronger than a single derivative or one-field control.

Normalize by the constant target change

    P_tilde=P/a_m,       Q_tilde=a_m Q.

For EVERY m the axis and first normal rows become IDENTICAL:

    P_tilde(0,y)=0,       Q_tilde(0,y)=y,
    (P_tilde_x,P_tilde_y,Q_tilde_x,Q_tilde_y)|axis=(1,0,0,1).

The axis is therefore an embedded A1, its map degree is one, and the
normal dual frame is exactly (partial_x,partial_y). Every higher row (1)
is retained as well, although the x-series generally do not terminate.
The target scaling changes neither K nor any extension degree.

## 3. Exact field degree and COMPLETE ordinary-target extension census

The inverse rational formulas are

    x=P/f_m(T),       y=T/x^2.

Hence L=C(P,T), K=C(P,Q)=C(P,A_m(T)). The rational map A_m:P1->P1 has
m simple finite poles and one simple pole at infinity, degree m+1.
Therefore [L:K]=m+1. This is an exact rational-function degree, not a
search, degree cutoff, anonymous cover or hypothetical polynomial pair.

At ordinary source infinity v0=-deg, T=x^2 y has pole order three,
f_m(T)=1+lower degree, A_m(T)=T+constant+lower degree. Thus

    P=x+lower degree,       Q=y+lower degree.

The restricted target valuation w is ordinary infinity on C(P,Q);
e0=f0=1. In its completed field use

    tau=1/P,       zeta=Q/P,
    K_w_hat=C(zeta)((tau)),       A_m(T)=zeta*tau^(-3). (4)

The poles of A_m give EVERY root branch of (4). At T=infinity the
inverse expansion is unique and gives T~zeta*tau^(-3), x~tau^(-1),
y~zeta*tau^(-1). This is the ordinary source extension, e=f=1.

At the j-th finite pole, put u=T-j. Exactly A_m=-1/u+regular and
f_m=1/u^2+regular. Local inverse expansion in (4) is unique:

    u~-zeta^(-1)tau^3,
    x~zeta^(-2)tau^5,
    y~j*zeta^4*tau^(-10).                               (5)

Thus EVERY finite-pole branch is LIGHT: v_j(x)=5>0, v_j(y)=-10<0.
The target values v_j(P)=v_j(Q)=-1 normalize e_j=1. All coefficients
of the inverse expansion lie in C(zeta), so f_j=1; equivalently the
completed extension at each pole is already K_w_hat. The order-three
u and order-five x also confirm that v_j is normalized.

There are exactly m+1 poles, all simple, hence m+1 distinct completed
branches and no remaining extension. Their degree sum is m+1=[L:K].
The COMPLETE census is therefore

    ordinary contribution =1,
    sum_ALL light extensions e_j f_j =m.                (6)

Every cancellation at T=j is retained in (5). The leading ordinary
forms alone would miss it. This is not an isolated example: (3)-(6)
hold uniformly for arbitrary m, with no bound on the number of sheets.

## 4. Small exact control and precisely lost source rows

At m=1, write T=x^2y, B=T^2-2T+2. Then

    P=x B/(T-1)^2,
    Q=y(T-2)(T-1)^3/B^2.

An independent exact rational calculation gave zero for J-1,
D_P(P)-1,D_P(Q),D_Q(P),D_Q(Q)-1, and BOTH coordinate components of
[D_P,D_Q]. Its unscaled axis rows were (0,y/2,2,0,0,1/2).
The uniform differential and local-pole proofs above are the decisive
certificate; this one-case check tests signs and normalizations only.

Rows RETAINED: P_0,Q_0 polynomial; axis finite and embedded; normal
Jacobian unit; all orders of (1); every coefficient jet polynomial in y;
both full dual derivations; complete commutation on the original L;
and the entire ordinary-plus-light valuation census with all e,f.

Rows LOST: P,Q are NOT global polynomials; their full axis series do
not terminate. P has actual poles on T=j, and Q has poles at zeros of
f_m. These curves avoid every finite point of x=0 but approach its
infinity flag. The rational dual coefficients likewise need not extend
polynomially over all A2. Their regular formal axis carrier is smaller
than the complete original polynomial source contract.

The reviewed all-Phi finite support, northeast monomial structure,
Frac(gr R)=C(M^h,xy), strict key supports and source parameter entrance
are also absent. In this control gr R=C[x,y], with ordinary contribution
one. No claim equates that with h(p-q) in the actual all-Phi source.
Formal expansions near x=0 cannot be evaluated as convergent valuation
identities at T=j: x^2y has value zero there, and the denominators develop
poles. This identifies the exact finite-polynomial/globality row that
axis regularity and all-order commutation do not supply.

## Gain, first gap and bounded verdict

GAIN: an exact unbounded falsifier of a light-sheet bound based only on
the finite axis map, etale normal direction, and the ENTIRE commuting
polynomial axis-jet frame. Even identical embedded-axis and first-normal
rows coexist with arbitrarily large total light contribution.

FIRST GAP for the actual source: exploit global polynomial termination
TOGETHER WITH the reviewed all-Phi strict finite supports and full actual
coefficient rows to control every light-axis infinity flag. None of the
retained axis facts bounds that allocation. The existing compatible
light derivative inequality is not repeated as a contradiction.

No actual all-Phi or polynomial Keller falsifier, source-wide upper bound,
legal descent or inverse theorem was obtained. No shared-state edits,
commit, push, child agent, external host or cluster operation was used.

Final freeze observation: HEAD advanced concurrently to
`71ee03fef92c6170a1cfb046ac8cf2dbf0798586`; full tracked staged-plus-
unstaged HEAD diff remains empty, SHA256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
All six source/review packet hashes were independently rechecked and
are unchanged. The initial and final HEAD observations are distinct;
this worker did not commit or change shared state. The final untracked
packet content hash is supplied separately to the reviewer/controller.
