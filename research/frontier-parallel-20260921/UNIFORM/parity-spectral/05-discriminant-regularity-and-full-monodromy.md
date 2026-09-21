# Discriminant regularity supplies the FULL nodal-pair monodromy

2026-09-21. AUTHOR-PROOF, primary imports explicit, independent review required.
Pin: 0bbc46a669244f389de778c87246aa56a55841fc. Unrestricted JC2 OPEN.
Complementary handoff to PLAN item 3: supply the previously missing finite-
versus-infinity monodromy bridge without guessing an infinity open book.
Codex retains connectedness/filling and canonical integration; Astra retains
exact based E6/spider source marking. No live files of those producers are edited.

## 1. Exact output and the nonclaim

Let D0,D1 be disjoint irreducible affine plane curves whose normalizations
are A^1. They belong to a common polynomial pencil H. Then either H is a
coordinate up to polynomial target automorphism and affine parameter change,
or the following hold for an integer N>=1:

(a) every H-fibre is reduced, irreducible, and has one place at infinity;
(b) D0,D1 each have exactly N ordinary nodes and no other finite singularity;
(c) the regular fibre has genus N and one puncture;
(d) EVERY finite value is regular at infinity, and the only finite critical
    values are the two values c0,c1 of D0,D1;
(e) in the mapping class group of the once-punctured regular fibre, geometric
    monodromy about a large positive base circle is T_A T_B, up to common
    conjugacy and the consistent convention for ordering the two paths.
    Here T_A and T_B are the products of the N positive node twists belonging
    to D0 and D1 along those distinguished paths.

The product is not being inferred from homology. In particular no extra
infinity-monodromy factor is suppressed. This packet does not prove the
intersection graph connected or supply any based node-meridian identities.
It is a theorem about the ACTUAL target polynomial pencil, not a replacement
of a Keller source by an abstract surface action.

## 2. Common pencil, and the reducedness hypothesis supplied directly

Choose reduced irreducible equations f,g for D0,D1. Restrict g to the
polynomial normalization of D0. It has no zero, so it is a nonzero constant
c. Consequently f divides g-c. Similarly g divides f-c' for a nonzero c'.
Total-degree additivity in C[x,y] shows deg(f)=deg(g) and the quotients are
constants. Thus g=a f+c with a,c nonzero. Set H=f and rescale g if desired.

In fact EVERY H-lambda is irreducible, not merely the selected two. For
lambda!=0, suppose H-lambda=pq with p,q nonconstant. Restriction to D0 makes
p and q nowhere-zero polynomials on its normalization A^1, hence constants.
Write p|D0=b. Then H divides p-b, but deg(p)<deg(H); this forces p=b,
contradiction. At lambda=0 irreducibility is the choice of f. This also
excludes nonreduced fibres. The proof uses the polynomial normalization of
D0; no unsupported claim about generic units is needed.

There are only isolated finite critical points: a positive-dimensional
critical component would lie in one fibre and divide H-lambda with
multiplicity at least two in characteristic zero. This contradicts the
irreducibility and reducedness just proved.

D0 has one place at infinity. In a common invertible linear coordinate change
its unique infinity point is [1:0:0], so the highest homogeneous part of H
is a scalar multiple of y^d. Divide by that scalar. We have

    H=y^d+a_1(x)y^(d-1)+...+a_d(x),    deg_x a_k < k.

This is precisely the monic, one-infinity-point setting of the primary
result below; all members are reduced by the preceding elementary argument.

## 3. Classical input at its exact scope

Assi, Rational curves with one place at infinity, arXiv:1206.6189v2,
Proposition 2.1: for a one-place polynomial in the above setting every
translate has one place and the leading x-coefficient of

    R(x,t)=Res_y(H(x,y)-t,H_y(x,y))

is a nonzero constant. Its x-degree is mu+d-1, where
mu=dim_C C[x,y]/(H_x,H_y). If mu=0, H is equivalent to a coordinate.
Theorem 3.1 and Proposition 3.3: otherwise two rational fibres each have
mu/2 nodes, and their nodes exhaust all finite critical points.

These are CLASSICAL-IMPORTED statements, not new classification claims.
The primary PDF https://arxiv.org/pdf/1206.6189 was read throughout; pages
2--5 (including the stated propositions and their hypotheses) were also
inspected as screenshots. The total finite Milnor number mu in this section
is NOT a Keller covering degree.

## 4. Discriminant bound -> actual topological regularity at infinity

Here is the additional bridge, proved rather than presumed from the term
'd-regular'. Fix ANY compact parameter disk Delta. Write

    R(x,t)=a x^m+b_1(t)x^(m-1)+...+b_m(t),    a!=0 constant.

On Delta all b_j are bounded. The elementary monic root bound gives R0
such that R(x,t)!=0 whenever |x|>R0 and t in Delta. If m=0, take any R0.
Over this region the finite map

    q:(x,y) |-> (x,H(x,y))

is unramified: H is monic in y, and its y-derivative never vanishes at a
root of H-t because the resultant is nonzero. Therefore q is a finite
smooth covering over {|x|>R0} times Delta. A finite covering over the
product of an exterior annulus and a contractible disk is the pullback of
its restriction at the disk centre. Lifting a disk contraction gives a
smooth trivialization over Delta. This is an ACTUAL end trivialization.

To check compactness, not just a noncompact-strip assertion, choose R>R0.
The monic root bound for H(x,y)-t, now in y and uniform for |x|<=R and t in
Delta, gives M with |y|<M for all these roots. For the compact polydisk

    K={|x|<=R, |y|<=M},

we then have

    H^(-1)(Delta) minus K = {H in Delta, |x|>R}.

The covering trivialization applies to exactly this complement. Thus H
is topologically regular at infinity over Delta. Since Delta was arbitrary,
EVERY finite value is regular at infinity. No Euler-zero-to-isotopy inference,
ambient plumbing identification, guessed cap, or zero-framing rule is used.

## 5. Genus and exhaustive nodal monodromy

In the noncoordinate case put N=mu/2. By the classical input, the two
selected rational fibres carry N nodes each, exhausting the total finite
Milnor number. There is no further finite critical point or value. By
section 4 there is no additional irregular value at infinity either.

For completeness, the genus follows directly from the same discriminant
count. On a smooth fibre, the finite projection x has degree d and total
finite ramification int(H-t,H_y)=mu+d-1. There is one point over x=infinity,
with ramification index d. Riemann--Hurwitz on the smooth projective
normalization gives

    2g-2=-2d+(mu+d-1)+(d-1)=mu-2,

hence g=N. Its affine complement is that single point, so b1=2N.
The integral basis lemma 03 now applies WITHOUT needing C/211 section 3 as
an additional genus premise. Its Neumann--Norbury import still needs the
separate review recorded there.

Choose a regular base value, disjoint distinguished paths to c0,c1, and
small disjoint Milnor balls at their nodes. The end trivialization of
section 4 and the nonsingular compact core trivialize the family outside
these balls near each selected value. The local holomorphic node model
uv=t-c_i contributes exactly one positive Dehn twist about its annular
core. Thus local geometric monodromy is precisely T_A or T_B. A positive
large circle in C minus {c0,c1} is the ordered product of these two based
positive meridians. Applying the geometric monodromy representation proves
(e). The choice of order changes the displayed product by the usual common
basepoint convention, not by an unaccounted irregular-value factor.

## 6. Explicit controls and remaining consumer

An exact local SymPy calculation gave:

* H=y^3-3y-x^2: R=27(t+x^2-2)(t+x^2+2), leading x coefficient 27;
* C/211's E6 H=x^3-9x/4+y^4+6(x-3/2)y^2:
  R=4(-4t+4x^3-9x)(-4t+4x^3-36x^2+99x-81)^2,
  leading x coefficient 256;
* the Broughton control in monic coordinates H=y^3+xy^2+y:
  R=27t^2-4tx^3+18tx-x^2+4, leading x coefficient -4t.
  It fails the uniform hypothesis at t=0. Checking only generic t would
  wrongly pass this control. No one-place premise is asserted for it.

These are algebraic calibration calculations, not the all-parameter
trivialization proof or an independent review. A replay script will be
committed with the next exact-checkpoint artifact. No full-repository gate
was executed in this API-only session.

Downstream: apply an actual geometric zero-entropy theorem at the base
point infinity to T_A T_B, then the nonfilling component reduction and 01.
Do not replace that geometric statement by quasi-unipotence on H1: 04 is an
exact countercontrol. Connectedness and exact based source/spider marking
remain distinct, owned producer tasks. Canonical PLAN/graph intake is left
to Codex under the live ownership rules; this is AUTHOR evidence only.
