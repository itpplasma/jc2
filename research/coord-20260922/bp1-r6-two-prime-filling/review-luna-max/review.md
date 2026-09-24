# Independent audit: R6(c) Q3 two-prime filling packet

Date: 2026-09-24.  Fresh audit of the exact packet named by the controller.  I
did not edit the author packet, PLAN, proof graph, route ledger, or any
authoritative status file.

## Freeze

The review base is `578b8dcd95a5a1691793f8d6edc6cd1216dbfb2c`.
The tracked worktree patch digest at freeze is
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(empty tracked diff).  The two uncommitted author files are frozen as:

```text
d7e27be6a31ea10380abd19ef53b9ecb9ddae770a0bbb9e090f47024427ca1bc  proof.md
ae637697e02c64f82f5b303a326985cd253d66fea128e27c46ff384083c53222  receipt.txt
```

The key dependency hashes checked at the same freeze are: bb5 proof
`e4996939af13d734abe4b187e2913ad0358eb32fb99900986452f708e3f44dcb`, bb5
review `daa6d656a7cbd9c2f7df7c529225ca4dda1d99bf9c6cbabeb1a9b48e1a8c9eff`,
bb7 proof `b48982645fc6353cc7cb00f66617193cdbb09195acc0f9360512216e865580ea`,
Q3 factorisation proof `8e3d772e44a733fd4361abeb566fa605ad77d768c9929dc7bd768d08d4852f06`,
I=2 proof/review `ca90540eeb06e7a79f251338f9952810d76b6ee07ce74061942814002c136d67` /
`bb1ad6d15becc40f0cae446bb643c17c94bec46728e60222182f712b97381da3`, and
Bridge-B result `2d88a69e005ccebc755ec90099eb60f7374f5bc480bfe4fdf84e6e12f6bef7cb`.
The independent replay summary is in `oracle_q3_triple.log`
(`8dc696fd5c7676dcae05b492984a8db06087baaaeb5ca33b7720ccdd2f140532`).

## Verdict

```text
VERDICT: FAIL WITH SCOPE
REVIEWED SCOPE: the Q3 alpha carrier, the e=4,c=2,J=2,L=0,mu=9 ledger,
                the signed cap substitutions, and the conditional
                Reidemeister--Schreier template.
FIRST BAD BRIDGE: identifying the Q3 alpha carrier with that actual-source
                   I=2 two-prime contract.
REPLACEMENT ARGUMENT: the reviewed I=2 source count excludes this carrier
                      at the finite triple point.
CONDITIONAL SUFFIX THAT SURVIVES: the abstract cable arithmetic and the
                                  RS matrix recipe, assuming a valid carrier,
                                  a supplied action, and a valid cap contract.
```

The packet's overall `OPEN` label is appropriate for the unrestricted R6
problem, but its claim that this is the first open two-prime marked end is
not valid for the selected Q3 root.  The finite-singularity-to-end adapter is
therefore not the first missing bridge.

## 1. Q3 and the scalar ledger are not the same source contract

The primitive polynomial printed in the packet is exactly the Q3 factor.  I
rebuilt the resultant directly over `K=Q(alpha)`, with `alpha` the real root
near `6.483598610204998`, rather than using the packet's orbit code.  For

```text
F(x,y)=Res_T(p(T)-x,q_alpha(T)-y)
```

the exact `disc_y(F)` factor degrees and multiplicities are

```text
(1,1), (1,6), (2,3), (7,2).
```

The multiplicity-six linear factor is `x-x0`, with
`x0=-2.57610801017836...`.  Exact substitution in the number field gives

```text
F(x0,y)=(y-y_simple)(y-y_triple)^3,
y_simple=70.4690567659418...,
y_triple=-23.4896855886545....
```

The exact checks give `x0 != -3` and `x0^2-3*x0+9 != 0`.  These are all the
critical x-values of `p=t^4+4t`, so `p` is unramified over `x0`; the triple
y-root comes from three distinct smooth parameter branches over one finite
target point.  Thus that point has `b_y=3`.  The separate calculation
`gcd(p',q'_alpha)=t^2-t+1` still gives the two ordinary cusps and `I=2`.

The reviewed scalar identities used by the ledger are

```text
mu-1 = e + I*J - L,
n_y = mu - b_y*e - Delta_y,
```

with `Delta_y >= 0`; for three smooth branches `Delta_y=0`.  At the packet's
`e=4, mu=9` this gives

```text
n_y = 9 - 3*4 - 0 = -3,
```

which is impossible.  More generally the reviewed I=2 bound `mu<3e`
already excludes every `b_y >= 3` point.  The I=2 review's surviving ledger
explicitly assumes two isolated cusps and smooth double points otherwise;
the Q3 alpha curve has a finite triple point.  The coefficient-gcd check in
the receipt proves birationality, but it does not remove this finite triple
point.

This is a source-admission obstruction, not an uncomputed end action.  No
degree-nine transitive action with the packet's two prime labels can be the
monodromy of an actual Keller source on this carrier under the reviewed
source contract.

## 2. Signed cap maps: arithmetic passes, source scope does not

Conditionally, the packet's numerical substitutions are consistent:

```text
a_2=13, g(K_inf)=12, c_inf=24, kappa=15, B=2;
gcd(e_i,B)=2, N_i=1, A_i=1;
pi_*(m_i)=2*mu_K,
pi_*(lambda_i)=-(lambda_K+24*mu_K),
pi_*(m_i-lambda_i)=lambda_K+26*mu_K.
```

The signs agree with the reviewed one-prime Bridge-B lemma when its
hypotheses are supplied.  That review, however, scopes the lemma to one
omitted prime and explicitly leaves source applicability outside its pass.
The independently reviewed multi-prime cap adapter is for a primitive
coprime `(r,s)` end; it does not establish this nonprimitive two-pair
`(4,14)` two-prime extension.  Applying the one-prime/nonprimitive lemma
separately to `M_1` and `M_2` is therefore an additional unsupported source
bridge.  The displayed slopes may be retained as conditional local data, but
they are not a reviewed actual-source conclusion here.

## 3. Reidemeister--Schreier matrices

Given an actual degree-nine action `rho` of the complete end group, a fixed
right-action convention, and a transversal whose endpoint of `t_j w` is
written `j·rho(w)`,

```text
Sh_j(w)=t_j w t_(j·rho(w))^(-1)
```

is the standard Schreier rewrite.  Abelianising all rewritten Wirtinger and
closure relators does give the displayed `A_H`; adding one relation for each
retained peripheral orbit and one relation for each actual cap component gives
the displayed `M_R`, `M_Y`, and `M_X`, conditionally.  The Hermite-kernel
description of the edge lattices is likewise a valid recipe once the action
and all peripheral words are supplied.

Two limits matter.  First, the packet's notation `rho(w)j` must mean the
right-action endpoint; under the usual left-action convention the displayed
word need not lie in `H`.  Second, the assertion that the other member of a
two-cycle is redundant requires the two lifted meridians to lie on the same
connected peripheral cover; it is not a numerical consequence of the cycle
type alone.  Neither issue changes the earlier Q3/ledger mismatch, and no
matrix rank or filling survivor has actually been computed because `rho` is
not supplied.

## 4. First missing bridge and surviving conditional work

The packet names a transitive finite-singularity-to-end adapter as its first
missing datum.  That datum cannot exist for the selected Q3 alpha under the
reviewed I=2 source identities: the finite triple point fails before the end
action is constructed.  The genuine next step is to either (i) reclassify Q3
as source-inadmissible using the displayed branch-count calculation, or (ii)
replace it by a carrier with no finite three-branch point and prove a
multi-prime, nonprimitive cap lemma for that carrier.  Only after those two
checks would the proposed adapter and `M_X` filling become the first open
bridge.

The formal cable peripheral identities, the signed arithmetic, and the
Reidemeister--Schreier presentation remain useful as a conditional template
for a corrected carrier.  They do not constitute a homology obstruction,
an actual source action, an `S^3` filling, or a conclusion for R6 or JC2.

## Non-claims

This audit does not claim a number-field Zariski--van Kampen verdict for Q3,
does not close all six Q3 values as plane-complement groups, and does not
promote any source or cap theorem.  It records only the exact finite
branch-count incompatibility of the chosen Q3 root with the packet's actual
I=2 two-prime source contract.
