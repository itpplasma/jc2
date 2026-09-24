# Actual-prime admission of the split m=9 ledger

24 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Starting commit: `f919c23a5ff251ec2f6b5044d0e6aa06644e3408`.
This note does not promote any parent claim. It excludes the ledger's actual
finite marked incidences, not the m=9 carrier or degree-three primes without
those incidences. The two proofs below are independent of the provisional
local-rings draft and of any upper bound for the field degree.

## Claim, source, and scope

Use the same original polynomial Keller pair, with
\[
R=\mathbb C[P,Q]\subset S=\mathbb C[x,y],\quad
K=\operatorname{Frac}R,\quad L=\operatorname{Frac}S,\quad
\mu=[L:K],\quad A=\overline R^{\,L}.
\]
Let \(X=\operatorname{Spec}S\) be the original open plane in the actual
finite normalizer \(Y=\operatorname{Spec}A\). Every use of a missing prime
below means a prime contained in \(Y\setminus X\); it never means a retained
prime or merely a target curve. Distinct primes may have the same target image.

**Claim.** Under the reviewed literal split-chart hypotheses, no actual
missing prime \(B\ne M_i\) meets \(M_i\) on \(Y\). On the common resolved
source, their strict transforms cannot meet over the affine target. In
particular, if \(\pi(B)=\Gamma_3\ne\Gamma_i=\pi(M_i)\), a finite row requiring
\(I_p(C_B,M_i)=1\) is impossible. Either marked row of the degree-three split
ledger already has this forbidden incidence.

The first proof uses the exact admitted chart and proves an open neighborhood
of the entire actual \(M_i\) inside the same \(Y\). The second proves
separation for all distinct missing primes using the complete boundary.
It reconstructs the geometric argument from the older budget note rather
than taking that note's pending-review statement as an established premise.

## Proof 1: the first-exceptional chart is an open part of the normalizer

Fix \(r\in\{0,1\}\). Put
\[
d_r=1+rt+t^2w,\qquad
U_r=\operatorname{Spec}\mathbb C[t,w,d_r^{-1}],\qquad M=(t=0).
\]
The source substitutions are exactly those of the reviewed chart \(s=r+tw\):
\[
x=d_rt^{-2},\qquad y=t^3d_r^{-1},\qquad
t=xy,\qquad w=\frac{x^3y^2-1-rxy}{(xy)^2}.
\tag{1}
\]
Thus \(\operatorname{Frac}\mathcal O(U_r)=L\), with the original marking,
and \(U_r\setminus M\) is precisely the original torus \(xy\ne0\).
The prime \((t)\) is the actual first-exceptional valuation \(M_r\).

Every original source polynomial, after (1), lies in
\(\mathbb C[t,t^{-1},w,d_r^{-1}]\). The admitted finite-target prime
\(M_r\) gives \(\operatorname{ord}_tP,\operatorname{ord}_tQ\ge0\).
This implies \(P,Q\in\mathbb C[t,w,d_r^{-1}]\), not just formal regularity:
write either as \(N/(t^a d_r^b)\), with \(N\in\mathbb C[t,w]\) and
\(a,b\ge0\). Since \(d_r\bmod t=1\), nonnegative \(t\)-valuation says
\(t^a\mid N\). Cancel it. Consequently the same pair defines a morphism
\(F_r:U_r\to\mathbb A^2_{P,Q}\) at every finite \(w\).

This morphism is quasi-finite. A positive-dimensional fiber would contain an
irreducible curve. A curve different from \(M\) meets \(U_r\setminus M\),
where the map is the original etale Keller map, so cannot be contracted.
The remaining possibility is \(M\) itself, but its actual restriction has
\[
P|_M=w^2+\sigma_rR(r)w+F(r),\qquad \sigma_r=2r-1,
\tag{2}
\]
and is nonconstant. Here \(R(r),F(r)\) are the reviewed chart coefficients;
the letter \(F(r)\) in (2) is that scalar, not the map.

The ring \(\mathcal O(U_r)\) is normal. Every element of \(A\subset L\) is
integral over \(R\subset\mathcal O(U_r)\), so lies in \(\mathcal O(U_r)\).
This defines \(h_r:U_r\to Y\) with \(\pi h_r=F_r\). It is birational in
the identical field \(L\), separated and quasi-finite. Zariski's Main
Theorem factors it as an open immersion followed by a finite morphism;
the reduced closure of the source is finite birational over normal \(Y\),
hence equals \(Y\). Therefore \(h_r\) is an open immersion. These are the
standard [Zariski Main](https://stacks.math.columbia.edu/tag/082K) and
[finite birational normalization](https://stacks.math.columbia.edu/tag/0AB1)
statements, with all hypotheses checked here.

Moreover \(h_r^{-1}(X)=U_r\setminus M\). The inclusion from right to left
is the original torus identification. If a point with \(t=0\) mapped into
\(X\), then the original coordinate \(x\) would be regular there, whereas
the identity \(t^2x=d_r\), with \(d_r\) a unit, forbids this.
Thus the entire reduced missing set inside \(h_r(U_r)\) is exactly \(M\).

There is no unexamined affine endpoint of \(M_r\). Equation (2) is monic
in \(w\), so \(\mathbb C[w]\) is finite over the image of \(A\) in it.
Hence \(h_r|_M\) is finite; its image is closed in \(Y\) and contains the
generic point of the actual \(M_r\). Its image is the whole \(M_r\).
Since \(h_r\) is an open immersion, \(M_r\simeq\mathbb A^1_w\) and has
an open smooth neighborhood whose only missing component is \(M_r\).
A distinct missing prime cannot meet this neighborhood: its nonempty open
intersection would have to be a one-dimensional subset of \(M\), forcing
equality of the primes. This proves the claim on \(Y\).

For the common source resolution, its morphism to \(Y\) maps strict
transforms of actual missing primes to those same primes. A finite
intersection of the two strict transforms would therefore give a common
point of \(B\) and \(M_r\) in \(Y\), which has just been excluded. This
also explains why a later blowup centered at finite \(w\) cannot produce
a new prime dominating \(\Gamma_3\): the already regular map sends that
exceptional curve to the image of its center.

## Proof 2: the complete infinity support separates dicriticals

Resolve the actual projectivized map by point blowups supported on the
original source line at infinity, and refine so that the full boundary is
SNC. Denote the resulting morphisms by
\[
p:W\to\mathbb P^2_{x,y},\qquad q:W\to\mathbb P^2_{P,Q},\qquad
D=W\setminus X.
\]
Every component of \(D\) is a rational curve, and the full dual graph is a
tree: a smooth-boundary blowup adds a leaf; a crossing blowup subdivides
an edge. This statement is about every boundary component, including all
contracted exceptional curves. Let \(H_\infty\) be the target line at
infinity, \(N=q^*H_\infty\), and \(D_\infty=\operatorname{Supp}N\).

The effective divisor \(N\) is nef and \(N^2=\mu>0\), by the projection
formula for the actual generically finite map. Its support is connected.
Indeed, a disconnected support would split \(N=N_1+N_2\) into nonzero
effective divisors of disjoint support with their actual positive
multiplicities. Then \(N_1N_2=0\), and
\[
N_i^2=N N_i\ge0,\qquad N_1^2+N_2^2=\mu>0.
\]
The intersection form on \(W\), in the source-line and total-exceptional
basis, is \(\operatorname{diag}(1,-1,\ldots,-1)\). One \(N_i\) has positive
square; its orthogonal complement is negative definite. The other \(N_i\)
is numerically nonzero because a nonzero effective divisor intersects an
ample divisor positively. Its square must then be negative, a contradiction.
Thus \(D_\infty\) is a connected subtree of the full boundary tree.

A dicritical means a boundary component \(C\not\subset D_\infty\) whose
image is a curve. Its projective image meets \(H_\infty\), so the
surjective morphism \(C\to q(C)\) gives \(C\cap D_\infty\ne\varnothing\).
This uses the full pullback of infinity: a point mapping to infinity lies
in its support, even if that point lies on a curve mapped generically
to the affine target. A boundary component contracted to an affine point
cannot meet \(D_\infty\), since the common point would have two incompatible
target images.

Deleting a nonempty connected subtree from a tree leaves components with
exactly one edge attaching them to the deleted subtree. Every dicritical
must be at that attaching edge. Consequently each component of
\(D\setminus D_\infty\) contains exactly one dicritical; its other
components are contracted to affine points. Distinct dicriticals lie in
different components. In particular, their strict transforms cannot meet
over the affine target \(W^\circ=q^{-1}(\mathbb A^2)=W\setminus D_\infty\).

For completeness the transfer to \(Y\) also preserves this separation.
Integrality in the same field gives a morphism \(\rho:W^\circ\to Y\).
It is proper (use its closed graph over the finite separated target map)
and birational, and \(\rho^{-1}(X)=X\): compare \(p\) with the morphism
to the source plane given by \(x,y\) on \(\rho^{-1}(X)\); they agree on
dense \(X\), whereas all points of \(D\) have \(p\)-image at infinity.
Proper birational maps to a normal integral target have connected fibers;
the source is integral and the generic fiber is \(\operatorname{Spec}L\),
exactly the hypotheses of
[Stacks Lemma 37.53.6](https://stacks.math.columbia.edu/tag/03GX).

Each actual missing prime has one strict dicritical transform, whose map to
that prime is proper and surjective. If two missing primes met at \(y\),
the connected fiber \(\rho^{-1}(y)\subset D\setminus D_\infty\) would
meet two different components of that forest. This is impossible. This
proves pairwise separation on the actual \(Y\), including at singular
points and after contraction of every exceptional fiber.

## Check of the provisional divisor-restriction argument

For the exact marked simple roots the short local contradiction is also
sound, provided it is written on the final resolved source. The selected
target branches \(\Gamma_i,\Gamma_3\) are smooth and transverse there, and
the actual \(M_i\) has residue degree one onto \(\widetilde\Gamma_i\).
Consequently, for a reduced local equation \(f_3\) of \(\Gamma_3\),
\[
\operatorname{ord}_p((f_3\circ q)|_{M_i})=1.
\]
If an actual \(C_B\) met it there, the effective local divisor is
\(\operatorname{div}(f_3\circ q)=\epsilon_B C_B+\sum_{D'\ne C_B}n_{D'}D'\).
Its restriction to \(M_i\) gives
\[
1=\epsilon_B I_p(M_i,C_B)
  +\sum_{D'\ne C_B}n_{D'}I_p(M_i,D')\ge\epsilon_B.
\]
The reviewed source-order adapter gives \(\epsilon_B\ge4\), a contradiction.
All terms are effective because the target point is affine; no pole at
infinity is being dropped. No residue ramification \(e_b(q_B)\) has been
identified with the transverse index \(\epsilon_B\).

For the given target control, \(\Gamma_3\) has equation
\(y^2-x(x+1)^2=0\), with normalization \((z^2,z^3+z)\). Its only finite
singularity is \((-1,0)\), corresponding to \(z=\pm i\); these are not
roots of either displayed \(\varphi_i\). At a selected simple root,
\(\varphi_i'\ne0\) proves smoothness of \(\Gamma_i\) and transversality.
The degree-one \(M_i\) normalization maps are unramified. Thus the target
and residue hypotheses used in this short inequality are supplied here.

A caution about the provisional jet computation: at a final crossing with
parameters \(u=0\) for \(M_i\), \(v=0\) for \(C_B\), the source form is
\[
\Omega=u^2v^{r_{C_B}}\cdot\text{unit}\,du\wedge dv,
\]
not \(u^2\cdot\text{unit}\,du\wedge dv\). The latter is the earlier
first-blowup chart, before the new boundary neighbor has been created.
For \(r_{C_B}\ge3\), the displayed unit coefficient equation in that draft
cannot be transported to the final crossing. The effective-divisor
inequality above does not make that transport and survives independently.

## Complete sums, first gap, and consumer

The exact split profile requires a finite \(M_0\)-incidence on its first
degree-three slot and a finite \(M_1\)-incidence on its second. Either
violates the claim. Splitting the slots into distinct actual primes does
not repair the source-admission failure. The equation-level curve maps,
their root fibers, and their RH identities remain valid controls.

For every actual missing \(B\) over \(\Gamma_3\ne\Gamma_i\), the named
finite incidence term is now zero:
\[
I_{i,B}(Z_i)=0,\qquad
\delta_B d_i=T_{i,B}(Z_i)
=\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}
 \sum_{D'\ne M_i}c_{i,D'}I_b(C_B,D').
\]
This is still the entire residual sum. Retained-source curves and contracted
exceptional curves can contribute; separation does not set them to zero or
bound them. Their full multiplicities, the signed boundary orders in
\(\rho_b\), the branch residual \(\beta_b\), actual polar orders \(k_i\),
all finite nonroot ramification, and all infinity terms remain necessary.
No prime is discarded from
\[
\mu=\sum_{\text{all }B\mid\Gamma_3}\epsilon_B\delta_B.
\]
Here “all” includes retained and missing primes. The separation theorem
applies to missing primes only, and provides no upper bound for this sum.

**First gap:** an actual-source constraint on those remaining complete
\(T,\rho,\beta,k\) data, for every actual prime, strong enough to exclude
every remaining m=9 profile. The two-slot profile is not forced by the source,
so rejecting it cannot exclude the carrier.

**Falsifier:** either exhibit a distinct missing prime in the open chart
\(h_r(U_r)\), defeating a stated ring/quasi-finiteness step, or exhibit two
dicriticals in one component of the complete boundary after deleting
\(q^{-1}(H_\infty)\), defeating a stated connectedness/tree step. An abstract
curve map or a target intersection does neither.

**Consumer:** NORMALIZER_DIVISOR_BRIDGE / ROW8C_CONTACT, after independent
review, may remove finite marked-prime incidences from admissible missing
prime profiles. No source realization, m=9 exclusion, m=7 full residual
bound, unrestricted JC2 conclusion, or historical novelty is claimed.
Sharpness remains L3 for the lane; information removed is the exact marked
split profile and, more generally, finite incidences of distinct missing
primes. Wall status is unknown.

**Next Luna-sized tests:** independently audit Proof 1's ring inclusion,
quasi-finiteness, and coverage of the entire \(M_i\); independently audit
Proof 2's connected infinity support and contraction transfer; then classify
the remaining retained/contracted contacts over one selected root without
reintroducing a missing-prime crossing or discarding other primes.

## Provenance and review boundary

Every input used below is unchanged from the starting commit; exact hashes
and the uncommitted result/patch digest are in the sibling freeze.json.
The actual charts and their two output restrictions are the independently
reviewed ROW8C-MULTICHART-GLUING result. The split ledger and source-order
adapter retain their original independent reviews.

The older docs/normalization-boundary-budget.md is unchanged since commit
`aefe00365db9bca5362ea36f7b8d8eb8d5db5ca8` and has SHA-256
`c6d4358394230a4d23f9919827508f2a47bb49ba2f956743865994fd8a965b74`.
Its own statement still says **independent review pending**. The recent
normalizer-ruling review does not certify its separation theorem. Proof 2
above reconstructs only the source separation part, with every hypothesis;
it does not import the budget identity or promote that larger note.

There is separate reviewed corroboration: Theorem A(A3) in
research/coord-20260922/genus-drop-attack/proof.md has an explicit
INDEPENDENT-PASS-WITH-SCOPE in review-theoremA-sonnet/review.md. The review
adds the density/irreducibility hypothesis, automatic for the normalization
of R in the single field L. That different homological proof is not a
dependency of Proof 1 or Proof 2. It does mean the separation conclusion is
not claimed here as new. The new source-chart application and the exact
ledger exclusion still await their requested fresh Luna review.
