# D0-21: terminal pseudo-plane equivalence and exact construction handoff

20 September 2026. **AUTHOR-PROOF source adapter plus primary-literature
boundary; fresh independent Luna review required.**

No polynomial Keller counterexample is produced in this packet and unrestricted
JC2 remains open. This file finishes the present D0 construction investigation
by identifying the exact surviving problem after the preceding all-degree
constructor exclusions.

## 1. Live checkpoint and literal source

Pre-write live `main` was refreshed immediately before this packet. The
relevant D0 files 17--20 are already on `main`; no shared dashboard or other
lane is edited here.

Work with

    X_n = Spec R_n,
    R_n = C[u,q,r]/(q^n-u-u^2 r),   n>=2,

and Poisson bracket

    {u,q}=u^2,
    {u,r}=n q^(n-1),
    {q,r}=1+2ur.                                      (1)

The original polynomial decoder is

    D=1+x^n y,
    u=x^n,
    q=xD,
    r=sum_(j=1)^n binom(n,j)x^(n(j-1))y^j.            (2)

It gives the exact chain rule

    J_xy(F(phi_n)/n,G(phi_n))={F,G}(phi_n).            (3)

For every nontrivial n-th root of unity epsilon, the distinct source points

    (1,0),
    (epsilon, epsilon^(-1)-1)

have the same (u,q,r)=(1,1,0). Therefore any regular F,G in R_n with
{F,G}=kappa in C* immediately produce a characteristic-zero polynomial Keller
nonautomorphism, with an exact collision certificate.

No converse from an arbitrary plane counterexample to this fixed decoder is
claimed.

## 2. X_n is the standard pseudo-plane S(n,n,1)

Dubouloz--Palka, *The Jacobian Conjecture fails for pseudo-planes*,
arXiv:1701.01425, equation (5.1), writes

    S(k,bar_r k,1)
      = { u(1+u^(bar_r)v)=w^k }.

Setting

    k=n, bar_r=1, v=r, w=q

gives exactly

    u(1+ur)=q^n,

hence X_n=S(n,n,1) in their notation. Their Theorem C constructs large
families of nonproper etale ENDOMORPHISMS of these pseudo-planes. Those maps
are X_n->X_n. They are not the missing map X_n->A2 and therefore do not solve
the present problem.

The same source states that these surfaces have fundamental group Z/nZ. The
hypersurface X_n is smooth: if u!=0 then the r-derivative of
q^n-u-u^2r is nonzero, while at u=q=0 its u-derivative is -1.

Its canonical bundle is trivial directly by hypersurface adjunction: the
nowhere-zero residue two-form is equivalent to the symplectic form encoded by
(1). Thus the elementary nontrivial-canonical-class obstruction to etale maps
from other pseudo-planes is silent here. No stronger theorem excluding an
etale X_n->A2 was found in the checked primary sources.

## 3. The Poisson equation is exactly an etale pseudo-covering problem

**Theorem EP.** If F,G in R_n satisfy

    {F,G}=kappa in C*,

then

    H=(F,G):X_n -> A2                                  (4)

is an etale affine pseudo-covering: its image misses at most finitely many
target points.

Proof. The Poisson bivector in (1) is nowhere zero. If u!=0 this follows from
{u,q}=u^2. If u=0, the surface equation gives q=0 and then {q,r}=1. Thus
{F,G}=kappa says precisely that dF,dG form a cotangent basis everywhere, so
H is etale.

It remains to prove the unit hypothesis needed for Miyanishi's
affine-pseudo-covering lemma. Localizing at u gives

    R_n[u^(-1)] = C[u,u^(-1),q].

Hence every unit of R_n is c u^j for c in C* and j in Z. At the generic point
of the irreducible line L={u=q=0}, the factor 1+ur is a unit in the local
ring, so q^n=u(1+ur) gives ord_L(u)=n. A global unit must have zero
valuation, hence j=0. Therefore

    R_n^*=C*.                                          (5)

Miyanishi, *Lectures on Geometry and Topology of Polynomials -- Surrounding
the Jacobian Conjecture*, arXiv:1504.07179, Lemma 2.5.1, states that an etale
morphism Y->X of smooth affine varieties is an affine pseudo-covering when
Pic(X)=0 and O(Y)^*=C*. Apply it with X=A2, for which Pic(A2)=0, and with
(5). Thus H is almost surjective, i.e. A2\H(X_n) has codimension at least
two. On a surface this complement is finite. QED.

This is stronger than merely saying H is generically finite. Every surviving
D0 candidate must be an almost-surjective etale map from this exact
pseudo-plane to A2.

## 4. H cannot be proper

If H were proper, then etale plus quasi-finite would make H finite etale.
Over C, A2 has no nontrivial connected finite etale covers. Hence H would be
an isomorphism X_n~=A2.

But Dubouloz--Palka's description gives pi_1(X_n)=Z/nZ for n>=2, whereas
A2(C) is simply connected. Equivalently one may use the standard
A1-fibration u:X_n->A1 with unique multiple fibre n A1 to obtain
Pic(X_n)=Z/nZ. Therefore H is necessarily NONPROPER.

So a D0 solution must be a nonproper etale affine pseudo-covering
X_n->A2, not a hidden finite map.

## 5. The second map is necessarily nonbirational

Let

    K_n=Frac(R_n),
    L=C(x,y).

The decoder (2) gives a degree-n cyclic field extension

    L/K_n,

with Kummer generator D satisfying

    D^n=1+ur,

and the n-th roots of unity act by D->epsilon D. This is the field-level
cyclic symmetry already used in the decoder analysis.

Let

    m=[K_n:C(F,G)]                                      (6)

be the generic degree of H.

**Theorem NB.** Every bracket-one pair has

    m>=2.                                               (7)

Proof. Suppose m=1. Then C(F,G)=K_n. The decoded plane Keller map from (3)
has function-field extension exactly L/K_n, which is cyclic Galois of degree
n. Campbell's classical Galois case of the Jacobian Conjecture says that a
complex polynomial Keller map whose induced function-field extension is
Galois is a polynomial automorphism.

That is impossible here because the decoded map has the explicit two-point
collision following (3). Hence m!=1. Since H is dominant, m is a positive
integer, proving (7). QED.

Consequently the decoded plane map has geometric degree

    [L:C(P,Q)] = n m >= 2n.                            (8)

For n=2, the smallest possible decoded geometric degree in this construction
is therefore four. No assertion is made here that degree four is realizable or
that all larger degrees survive other known plane restrictions.

## 6. Exact equivalence of the remaining D0 construction task

Combining the preceding statements gives the terminal D0 construction problem:

> Find a nonproper etale affine pseudo-covering
>
>     H:X_n=S(n,n,1) -> A2
>
> of generic degree m>=2 whose two coordinate functions lie in R_n and whose
> symplectic Jacobian is the prescribed nonzero constant.

This is not a reformulation with lost polynomiality: a morphism X_n->A2 is
literally a pair F,G in R_n, and etaleness with respect to the global
symplectic form is literally {F,G} in C*.

Conversely any such H, composed with the explicit degree-n affine-plane
pseudo-covering phi_n in (2), gives the required plane polynomial Keller
counterexample and retains the displayed collision. Thus within this D0
decoder there is no further source-adapter gap.

The checked Dubouloz--Palka constructions prove that X_n itself admits many
nonproper etale SELF-maps. D0/04 checked an explicit lift of one such map into
the plane chart and found an unavoidable rational pole. D0/06--20 then exclude
large exact classes of attempted repairs. None of those theorems excludes
every etale pseudo-covering X_n->A2.

## 7. What the completed D0 search actually established

The following mechanisms have exact all-degree or all-parameter failure
criteria in the accumulated D0 packets:

- old B_n two-layer and balanced-three-layer repairs;
- reflection-odd asymmetric repair;
- rational pole repair by quasi-finite etale self-maps;
- all-degree monic-r and broad nonmonic leading sectors;
- high-multiplicity affine-r and q-linear repairs;
- joint transverse-affine frames;
- character-homogeneous and first-normal-jet families;
- finite straight-normal maps and their exact algebraic completions;
- curved nonfinite quartic and arbitrary polynomial-curvature outer maps;
- ramified polynomial contracting modifications;
- full leading-divisor gcd-one target descent;
- the nonlinear mixed-character family
  (1+lambda u^s q)r^m+mu q;
- monic outer equations with nondivisible source pole depth;
- their divisible-depth survivors unless an actual Keller fibre carries the
  required nonconstant unit power;
- intermediate branch curves violating polynomial-parametrization,
  singularity, one-place-at-infinity, or coordinate-degree-ratio conditions.

D0/20 additionally shows that a unit-power surviving fibre Q|_(P=0)=z^d
forces d to divide the full decoded geometric degree and imposes d-divisible
local monodromy cycles at the omitted value. It also supplies an automatic
collision once such a global pair exists.

These are genuine exclusions and controls, but their union is not a theorem
that every F,G in R_n belongs to one of the listed families.

## 8. Why the lane stops here rather than claiming a false completion

The primary literature check gives two important boundaries:

1. Miyanishi's Lemma 2.5.1 explains why every hypothetical H above is an
   affine pseudo-covering; it does not say such a pseudo-covering is impossible.
2. Dubouloz--Palka prove abundant nonproper etale endomorphisms of the exact
   surfaces S(n,n,1). Their maps demonstrate that nonproper etale behavior on
   X_n is real, while not providing the missing target A2.

Therefore claiming that the accumulated family exclusions prove
POISSON_BRACKET_ONE impossible would be unjustified. Producing H would be a
plane Jacobian counterexample; excluding every such H would itself be a
substantial theorem at essentially the unresolved frontier.

The D0 lane is thus finished as a construction investigation with an exact
terminal object, not with a fabricated solution.

## 9. Fresh-review and future-reopening contract

Before graph promotion, a fresh Luna review should:

1. reconstruct smoothness, the global Poisson nondegeneracy and the unit
   calculation (5);
2. verify the precise hypotheses/application of Miyanishi Lemma 2.5.1;
3. verify the identification X_n=S(n,n,1) against Dubouloz--Palka (5.1);
4. reconstruct the cyclic field extension L/K_n and Campbell application;
5. verify the collision after the 1/n target scaling;
6. audit the list of excluded constructor families against their actual review
   statuses, keeping AUTHOR-PROOF packets conditional;
7. check current literature for any theorem specifically ruling out a
   nonproper etale affine pseudo-covering S(n,n,1)->A2 before treating this as
   the exact open endpoint.

Reopen D0 only with one of:
- an explicit pair F,G in R_n with full constant bracket;
- a theorem excluding every etale pseudo-covering X_n->A2;
- a genuinely new constructor not reducible to an already excluded mechanism;
- a source-global invariant applying to all regular F,G in R_n.

Executed in this packet: live GitHub synchronization, targeted primary
literature checks, and exact algebraic/source-adapter reasoning.
Not executed: CAS, repository gate, Lean, independent Luna review, or
publication-level novelty audit.
