# A0-09 — Polynomial trace frames and the canonical ramification class

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Authoring route: GPT-6 Astra Pro. Historical novelty: NOVELTY-UNRESOLVED.

Continuation initial main: `5b3ade6a4c51750fed9e1cf408166b041890559a`.
Pre-write main, refreshed twice: `d98ef466c83b52e9cf5dd1ef390681ccaf93be5e`.
This integrates the preceding chat's unpushed canonical-transgression and
first-derivative-pairing proofs. It is a consolidated proof, not a claim that
those earlier attachments were previously committed. A0-05, its review 07,
A0-07 and review 08, and the new A0-04 review were read on live main.
The A3/A1 local bound added under frontier-trace-lattice was also read;
none of its pole bounds is used as an annihilator.

## 1. Claim, exact source, and evidence boundary

For every polynomial Keller pair P,Q in B=C[x,y], J(P,Q)=1, put

    A=C[P,Q]=C[U,V], K=Frac(A), L=Frac(B), mu=[L:K],
    Cbar=integral closure of A in L,
    Cbar^vee={z in L : Tr(z Cbar) subset A}.

Use the ACTUAL finite normalization X=Spec(Cbar) and original open immersion
Spec(B)->X. Let D_U=Q_y partial_x-Q_x partial_y and
D_V=-P_y partial_x+P_x partial_y. They commute, preserve B, and restrict to
target partial derivatives. Set

    H=D_A Cbar,
    Hsat={b in B : b/1 in H_(h) for every height-one h of A},
    Hsat_0=ker(Tr|Hsat), M=B/Hsat.

These are additive differential modules, NOT B-modules or asserted rings.
Our de Rham complexes use the two Keller derivatives in degrees 0,1,2.

Inputs: the actual open-source/codifferent adapter of A0-05, independently
reviewed with scope in 07-luna-review-open-source.md; the tame hull calculation
of A0-04, independently reviewed with scope; finite separable trace duality.
The needed local formulas are reconstructed below. No C0 theorem, A0-07
exceptional-point extension, E input, or holonomicity theorem is needed for
this note's nonvanishing assertion. No CAS or review execution is claimed.

## 2. Finite polynomial frame

The finite normal surface Cbar is Cohen--Macaulay. At a point above the
regular target surface the local dimension equality for a finite dominant
map holds. Miracle flatness therefore makes Cbar finite locally free over A.
Alternatively Cbar is reflexive as an A-module by intersection of all
height-one lattices, and a reflexive module on a regular surface is locally
free. Quillen--Suslin, applied ONLY to this finite projective A-module, gives
an A-basis g_1,...,g_mu. Its trace-dual basis h_1,...,h_mu lies in Cbar^vee:

    Tr(g_i h_j)=delta_ij.

Both g_i and h_i are original source polynomials. Indeed Cbar subset B
follows by integral dependence and normality of B. For h_i, every source
height-one divisor maps dominantly to a target divisor by quasi-finiteness.
Its DVR is a retained normalization DVR, and source etaleness gives different
exponent zero there. The codifferent is therefore regular at every source
height-one divisor. The normal intersection description of B proves
Cbar^vee subset B. This is not the false reverse inclusion B subset Cbar.

Define

    G_ij=Tr(g_i g_j), d=det(G) in A minus {0},
    alpha=sum_i h_i dg_i=p dP+q dQ,
    c=D_U q-D_V p=sum_i J(h_i,g_i).

All of p,q,c belong to B, since the Keller coframe is a polynomial basis.

**Theorem RF.** The following hold for every such source:

    Tr(alpha)=(1/2)d log(d),                         (RF1)
    c in Hsat_0,                                   (RF2)
    gamma=[alpha mod Hsat] in H^1_dR(M),
    eta=[c] in H^2_dR(Hsat_0).                      (RF3)

The two classes, and alpha modulo Hsat itself, are independent of the
A-basis. If d is nonconstant, both classes are nonzero. In particular this
holds for every hypothetical mu>1 polynomial Keller source.

At a missing prime of ramification e, after splitting residue fields, the
ordinary normal component of alpha modulo the local hull is

    ((e-1)/(2e)) dh/h.                              (RF4)

There are f conjugate copies for residue degree f. Thus its scalar trace
residue over h is (1/2) sum_i f_i(e_i-1). Unramified missing primes remain
in M but have zero coefficient in this PARTICULAR ramification class.

### 2.1 Trace calculation

For theta=D_U,D_V write theta(g)=g Gamma over K. Differentiation of trace
commutes with theta, so

    theta(G)=Gamma^t G+G Gamma,
    theta(det G)/det G=2 tr(Gamma)
                      =2 Tr(sum_i h_i theta(g_i)).

This proves RF1. It is a trace identity, not closedness of alpha on B.

### 2.2 Local calculation proving RF2

Fix R=A_(h), and let S=Cbar tensor_A R. The actual open-source adapter gives
B tensor_A R=S[1/a], with a positive exactly at missing primes. After target
completion and finite separable coefficient extension all factors have
h=t^e. A retained factor remains its integral DVR and has e=1. A missing
factor becomes its full fraction field. Write O=k'[[h]], F=k'((h)). The
normal/tangent continuous connection has xi(h)=1 and eta(h)=0, with xi
killing the coefficient field and eta extending its transverse derivation.

The differential span of the integral factor is exactly

    H_e=O plus direct_sum_(1<=r<e) F t^r.             (2.1)

Indeed xi^n(t^r)=product_(j=0)^(n-1)(r/e-j) h^-n t^r, and no coefficient
vanishes for 1<=r<e. Tangential differentiation preserves these sectors.
The codifferent is t^(1-e)k'[[t]], hence lies in H_e. On a retained factor
both the source and the hull are integral. On a missing factor the quotient
is F/O, identified with the ordinary r=0 sector. These statements preserve
all factors and all residue degrees.

An O-basis of the full finite product can be chosen as the vectors t^r on
one factor and zero on the others. The corresponding trace dual is t^-r/e.
In this basis

    alpha_adapted=sum_(r=0)^(e-1) (t^-r/e)d(t^r)
                 =((e-1)/2)dt/t
                 =((e-1)/(2e))dh/h                 (2.2)

on that factor, and it is closed.

Changing an integral basis changes alpha by a sum of products g_i h_j times
regular coefficient one-forms. Each such product lies in S^vee, since S
acts on its codifferent. Thus the correction is hull-valued. Differentiating
it stays hull-valued, proving d alpha belongs to the local hull in every
height-one localization. Faithful completion and coefficient descent detect
this membership. Since d alpha=c dP wedge dQ with c in B, c belongs to Hsat.
Differentiating RF1 gives Tr(c)=0, proving RF2. No implication from trace-zero
alone to hull membership was used.

For a GLOBAL basis change the matrix lies in GL_mu(A), with constant nonzero
determinant. The correction is codifferent-valued and has trace zero by RF1.
It lies in Hsat_0-valued one-forms. This proves canonicity of RF3.

### 2.3 Global nonvanishing on the same complex

A rational exact normal differential has zero residue: differentiation of a
Laurent series never produces an h^-1 coefficient. A regular target one-form
also has zero normal residue.

If gamma=0, lift its primitive to f in B. Then alpha-df has coefficients in
Hsat, whose traces are in A. Taking trace would express (1/2)d log(d) as a
rational exact one-form plus a regular target form. At a component of d its
nonzero residue contradicts that expression.

If eta=0, choose a,b in Hsat_0 with c=D_U b-D_V a. The polynomial form
beta=a dP+b dQ satisfies d beta=d alpha and Tr(beta)=0. Thus alpha-beta is
closed on the ORIGINAL polynomial plane. Polynomial integration supplies
f in B with alpha-beta=df. Its traced equation

    (1/2)d log(d)=d Tr(f)

again contradicts the nonzero residue. This is source H^1, not an invalid
annihilation of H^2 of a submodule by H^2(B)=0.

If d is constant, the finite locally free normalizer has perfect trace
pairing and is etale over A. Its connected analytic finite cover of C^2 has
degree one. Hence mu>1 implies d nonconstant. This uses SOME ramification
on the complete normalizer, not ramification at every missing component.

## 3. First derivatives and a finite ramification pairing

There is a further exact polynomial source interface:

    D_U(Cbar),D_V(Cbar) subset Cbar^vee,
    Tr(a D_U b),Tr(a D_V b) in A for a,b in Cbar.     (3.1)

On h=t^e a regular section is sum_(r=0)^(e-1)t^r f_r(h), with f_r regular.
Its normal derivative has t-order at least 1-e, and its tangent derivative
is integral. This is exactly the codifferent threshold. Intersecting the
target DVRs proves (3.1) globally. It does NOT say D_U(Cbar) subset Cbar.

Define on S/hS

    B_h(a mod hS,b mod hS)=h Tr(xi(a)xi(b)) mod h.

**Theorem RP.** This is a well-defined symmetric k-bilinear pairing and

    rank_k B_h=sum_i f_i(e_i-1)=ord_h disc(S/R).       (3.2)

After splitting, its one-factor matrix in 1,t,...,t^(e-1) is

    B_h(1,t^r)=0,
    B_h(t^r,t^s)=rs/e if r+s=e and r,s>=1,
                 =0 otherwise.                     (3.3)

The product xi(t^r)xi(t^s) has trace only if e divides r+s. In the allowed
range the only polar term has r+s=e and is (rs/e)h^-1. Regular coefficient
terms have integral trace. Hence Tr(xi(a)xi(b)) has at most a simple pole.
Changing a by h a' alters h times that trace by
h Tr(a'xi(b))+h^2 Tr(xi(a')xi(b)), which is zero modulo h using (3.1) and
the simple-pole bound. This proves well-definedness and k-linearity.
The antidiagonal block on r=1,...,e-1 is nonsingular. Different factors pair
orthogonally; all f_i copies give (3.2). Its radical need not be an ideal.

For any finite A-generating set of Cbar, positive rank forces a nonzero
matrix entry. If h_U is a unit, some actual polynomial product
D_U(g_i)D_U(g_j) has trace of h-order exactly -1. Otherwise use D_V in a
transverse direction. No formal branch selector was made into a polynomial.

The finite differential filtration has, on each split factor,

    sum_(j=0)^n O xi^j(S)
      = O plus direct_sum_(1<=r<e) h^-n O t^r.

Its length modulo S is n(e-1), and all factors give n sum_i f_i(e_i-1).
Unbounded torsion and finite differential generation are compatible.

## 4. Annihilation attempts and exact controls

The first failed attempt was to differentiate Tr(a D b) and infer regularity
of Tr((D a)(D b)). The actual identity contains Tr(a D^2 b), which can cancel
the simple pole. A second derivative need not lie in the codifferent.

The materially different attempt used symmetry of the separability tensor

    e=sum_i g_i tensor_A h_i in B tensor_A B,
    e=e^op, sum_i g_i h_i=1.

Differentiation in ONE tensor factor does not respect the A-balanced
relation (a g) tensor h=g tensor (a h): its discrepancy is gh da. Only the
simultaneous derivative is well-defined. In the four-variable polynomial
ring choose E0=sum g_i(x,y)h_i(x',y'). There are polynomial R1,R2 with

    E0-E0^op=(P-P')R1+(Q-Q')R2.

First-factor differentiation before quotienting, then diagonal restriction,
gives exactly

    2 alpha=(R1|diagonal)dP+(R2|diagonal)dQ.

The trace of this correction is d log(d), not zero. Thus tensor symmetry
does not annihilate RF3.

Controls:

* F_2=(x,y+xy^2): w=xy, normalizer w^2+w-PQ=0. The dual of (1,w) is
  ((w+1)/(2w+1),1/(2w+1)). Then alpha=dw/(2w+1) is closed but NOT a
  polynomial source form: 2w+1 is the nonconstant source Jacobian. The
  codifferent-to-B hypothesis fails at retained critical divisors. At P=0
  the missing branch is unramified and RP has rank zero, while Tr(y)=-1/P.
* The localized exact-J=1 control U=(1-x)/x^2,V=x^3y/(x-2), with t=1/x,
  has source C[t,t^-1,(2t-1)^-1,V] and U=t^2-t. Its alpha=dt/(2t-1) is
  regular there but nonexact, having residue 1/2 at t=1/2. The source H^1
  hypothesis fails; this is not C[x,y]. All inverse generators are retained.
* For A=C[a,b], Cbar=C[a,t], b=-t^3-at, the dual of (1,t,t^2) is
  ((t^2+a)/(3t^2+a),t/(3t^2+a),1/(3t^2+a)). Here
  alpha=3t dt/(3t^2+a), d alpha=-3t da wedge dt/(3t^2+a)^2 !=0.
  The separability tensor is still symmetric. This is a non-Keller control.
* An arbitrary polynomial dual row is insufficient: g=(1,x),
  h=(1-xr,r) gives sum gh=1 but alpha=r dx and arbitrary curvature -r_y.
  Such rows are not asserted to be field-trace-dual bases.
* A0-06's exact-volume/all-target-moment family has codifferent element
  1/[n t^(n-1)(2z-1)] outside its polynomial source. It does not refute RF.
* Automorphisms give Cbar=A=B and alpha=c=0. P=x+x^2y alone supplies no
  second Keller component and no such finite trace-dual frame.

These are written exact controls, not executed CAS receipts.

## 5. A limited algebraic exclusion, with its actual hypothesis

If Cbar^vee=z Cbar for ONE global z in L, then z belongs to B and 1=za for
some a in Cbar subset B. Units of B are constants, so z is constant and
Cbar^vee=Cbar. The finite normalizer is etale and mu=1. A globally monogenic
normalizer A[t], with monic minimal polynomial f, satisfies
Cbar^vee=f'(t)^-1 Cbar by Lagrange trace interpolation, so is excluded as a
noninvertible Keller normalizer.

Local principality, Gorensteinness, or a primitive element of L/K is NOT
this global hypothesis. This corollary is not claimed historically new.

## 6. Finite Luna obligations, sources, and remaining red input

RF-L1 reconstruct finite local freeness and polynomiality of BOTH trace bases.
RF-L2 check the Gram derivative identity and factor 1/2.
RF-L3 verify the codifferent-valued basis correction; prove hull membership
rather than infer it from trace-zero.
RF-L4 check global nonvanishing using the exact primitive spaces and all e,f.
RP-L1 check (3.3), quotient well-definedness, and finite polynomial witnesses.
CTRL-L1 replay the cubic and localized controls and the balanced-tensor defect.
CTRL-L2 reject substitutions of finite A-generation for differential finite
generation, or of all missing primes for ramified primes.

Primary HTML rechecked in this continuation:
Stacks 0AVT, reflexive-module characterization and regular dimension <=2
local freeness (currently Lemmas 31.13.13--15),
https://stacks.math.columbia.edu/tag/0AVT ;
Stacks 00R4 (miracle flatness), https://stacks.math.columbia.edu/tag/00R4 ;
Stacks 0BVH (finite locally free trace/discriminant criterion),
https://stacks.math.columbia.edu/tag/0BVH ;
Stacks 0BTC (different/codifferent), https://stacks.math.columbia.edu/tag/0BTC ;
Warren Dicks, arXiv:2112.02272v1 (4 December 2021), Theorem 6 and proof,
https://arxiv.org/html/2112.02272v1 . This is a primary proof exposition of
Quillen--Suslin; original Quillen/Suslin papers are credited, not claimed read.
These imports supply finite algebra interfaces, not Keller annihilation.

This checkpoint publishes an explicit canonical global polynomial class and
its first-derivative companion. It does NOT close A0. The first missing input
is an INDEPENDENT reason forcing a primitive for c inside Hsat_0, or a different
contradiction using the original plane. Its ordinary polynomial primitive
alpha already exists. The next construction must keep unramified components
and cannot infer annihilation from finite frames or tensor symmetry.

Execution: direct git access was attempted and failed on DNS. GitHub connector
write actions are available in this continuation. No repository checkout/gate,
CAS, Lean or independent review was executed. This file changes no dashboard.
