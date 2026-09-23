# Retained tangency and cusp fibres: the full finite vertical-line extension

23 September 2026. **AUTHOR-PROOF; independent review pending.**
Base and exact input hashes: `freeze.json`.

## Theorem RCF, carrier, and removed hypothesis

Let

    C1: y²=x(x+1)²,       C2: (y−1)²=(x+2/3)³,       D=C1 union C2.

For EVERY finite subset A of C, the union

    W_A = D union (union over a in A of {x=a})

cannot be the complete ramified target support of a plane Keller map.
The degree is unrestricted; affine images and inactive decorations are
allowed at exactly the reviewed RNF/VLN purity scope. This removes RNF's
hypothesis A disjoint from {0,−2/3}. Other extra active curves and other
cubic pairs are not addressed.

The original carrier is the finite normalization of C[P,Q] in the
original source function field, containing the retained source X=C².
The only new input beyond RNF is a source-preserving identification of
the section lasso at a retained fibre with the local line meridian.
Actual OB, not an abstract commuting-meridian assumption, then restores
the half-twist at 0 and the cusp braid at −2/3. The consumer is RNF's
marked pair centrality and C1 self-node contradiction.

Pinned inputs are RNF and its fresh Luna review, VLN and its fresh Luna
review, and their OB/marked-pair sources, listed in `freeze.json`.
RNF supplies the complete common based F4 presentation, the exact
critical-value list, and restoration at all retained nodal values.
The nearest control is its unquotiented three-concurrent-line action:
local topology alone does not imply commutation. We add the actual OB
constraint with explicitly matched meridians; we neither delete the
retained lines nor identify different line lassos.

## 1. One based presentation

Use exactly RNF's global section, one basepoint, one geometric lasso
system, and one F4 basis. Put

    M(x)=−4x³−(71/9)x²−(362/81)x+361/729,
    B={−1,0,−2/3} union roots(M).

For every finite A, including the two previously forbidden values, the
complete affine presentation is

 G_A = <F4, t_a (a in A) |
        beta_b(v_i)=v_i                   (b in B minus A),
        t_a^(-1) v_i t_a=beta_a(v_i)       (a in A), i=1,...,4>.
                                                               (1)

The monic degree-four equation has no finite escape of roots. The
section is defined over all the base, so filling a fibre kills its
section lift exactly. There is no affine infinity relation and no
relation between distinct retained base lassos. These facts do not
require the restriction on A in RNF's final theorem.

At b=0 the two C1 roots collide at y=0, while the two C2 roots are
distinct and nonzero. Locally C1 is smooth with x-projection of degree
two; its braid is a half-twist. At b=−2/3 the two C2 roots collide at
y=1, while the two C1 roots are distinct and different from 1. The C2
cusp has braid the cube of a half-twist. In each case a sufficiently
small base disc and small collision disc isolate these two roots from
the other two, whose motions can be trivialized in disjoint discs.

Thus in a local fibre basis (p,q,r,s), transported as a WHOLE along the
chosen lasso tail, beta_b is respectively sigma or sigma³ on p,q and
fixes r,s. This notation includes the based transport; it never declares
that separate local bases are the same words in F4.

## 2. The exact section-to-local-meridian bridge

Here b is 0 or −2/3 and is retained. Let w=(b,c) be its collision point.
Choose a local point z=(b,c+epsilon) on the vertical line, away from D,
inside a sufficiently small neighbourhood of w. In the central fibre
x=b, choose a path gamma from the global section point to z avoiding
ALL the finitely many points of D on that fibre. Such a path exists in
a punctured complex line. Its compact image has positive distance from
those points. Equivalently the monic defining polynomial is nonzero
on the path; compactness and continuity keep it nonzero on the same
path for every x in a sufficiently small closed disc Delta about b.
The section can first be made constant over Delta through a homotopy
outside the common root bound, so that the first endpoint also agrees.
The endpoint c+epsilon stays fixed. Shrink Delta again so that the loop
(x,c+epsilon), x in boundary Delta, lies in the chosen local neighbourhood
and bounds a disc transverse to the vertical line and disjoint from D.

Consequently the family of paths gamma over boundary Delta gives a
cylinder in the complement of D and of the retained line. Its boundary
identifies the section loop with the loop (x,c+epsilon), conjugated by
gamma at the lasso endpoint. The latter is a positive LOCAL MERIDIAN ell
of the line. The equality is an equality of based loops up to homotopy;
there is no extra fibre word. In conventions, t_b=gamma ell gamma^(-1),
with the common external lasso tail also included on both sides.

Choose the local puncture loops p,q from this very endpoint and carry
them through this very same gamma and external tail. These are genuine
local meridians of the smooth C1 branch (b=0) or of the single cusp C2
branch (b=−2/3). Both live in the local complement with ell. Complete
them to an adapted four-puncture fibre basis by r,s. Changing gamma
changes the based transport and beta simultaneously; it does not alter
any of the ensuing equations. The standard local braid calculation in
section 1 therefore applies in precisely this transported basis.

Notice why merely saying that t_b and ell are conjugate meridians
would not suffice: the images of the conjugating paths matter. The
cylinder constructs the conjugation used also for p,q, so OB and (1)
refer to the same words.

## 3. OB restores both missing braids

Let rho be an actual source monodromy. Apply reviewed OB to the two
analytic branches of W_A at w: the vertical line and the one analytic
branch of D. At the cusp, p and q are two meridians of ONE analytic
branch, not two analytic branches and not assumed disjoint from one
another.

On every orbit of the local complement group, either the vertical
branch alone may act, or the D branch alone may act, or neither acts.
This is the full extension argument behind OB: over an original-source
point the cover is trivial, and over a missing point its unique missing
analytic branch maps into only one target analytic branch. The cover
extends across every other target branch. Thus on a line-active orbit
both p and q act trivially; on a D-active orbit ell acts trivially.
It follows, after their COMMON transport in section 2, that

    [rho(t_b),rho(p)]=[rho(t_b),rho(q)]=1.                 (2)

The map beta_b already fixes r,s, so (1) also gives commutation of
rho(t_b) with rho(r),rho(s). Hence rho(t_b) commutes with the entire
fibre image. Substituting into (1) gives

    rho(beta_b(v_i))=rho(v_i) for every i.                (3)

These are exactly the previously omitted pair-complement relations:
the half-twist fixing relations at b=0 and the cusp-braid fixing
relations at b=−2/3. There is no assertion that a cusp alone has abelian
local monodromy. Equation (2) only commutes the extra line with it.

For reference, an Artin convention is sigma(p)=p q p^(-1), sigma(q)=p.
The normal closure of its fixing relations is <<p q^(-1)>>. The fixing
relations of sigma³ are the usual braid relation p q p=q p q. Both
statements can alternatively be bypassed: equation (3) restores the
same beta_b that already defines the pair group, with no rewriting.

## 4. Marked quotient and all-degree contradiction

At every retained nodal b, use RNF's actual-OB relation [p_b,q_b]=1;
this restores its full twist. At every retained generic value beta is
already the identity. At the retained values 0 and −2/3 use (2).
These relations together turn (1) into

    Q_A = G_D × F(A),                                    (4)

with EVERY fibre word mapping into G_D and EVERY t_a mapping to its
own freely independent generator. To check equality rather than only
an epimorphism: restoration supplies exactly all filled pair-group
relations and centralizes each t_a against the fibre group. Conversely
these pair relations and centralizations satisfy all original and
added relations. No added relation contains two distinct line lassos.
The marked maps in both directions are identity on these generators.
Actual rho factors through (4); no t_a is killed.

At the C1 self-node (−1,0), both local C1 branch meridians are fibre
words. By the reviewed marked pair theorem they both map to the same
central C1 meridian m in G_D, and have trivial F(A) coordinate. Their
rho-images are consequently equal. Actual OB at this point says their
supports are disjoint, whether or not the line x=−1 is retained.
Equal permutations with disjoint supports are identity. Every generic
C1 meridian is conjugate to either one, so C1 is unramified, contrary
to its stipulated activity. This proves RCF for all degrees and every
finite A, including either or both of the two new fibres.

## Scope, controls, and review obligations

This is a positive actual-source support exclusion. No permutation
census or bounded computation supports the quantifier; the argument is
topological and uses reviewed OB and marked pair centrality. No new
computer algebra is needed. RNF's independent finite-action controls
continue to show that (4) is not the unquotiented complement and that
F(A) cannot be replaced by an abelian group for |A|>1.

Review must first check the corridor of section 2, then its compatibility
with the adapted braid basis, then OB for the two meridians of a single
cusp branch. If that bridge fails, (3)–(4) remain a visibly conditional
suffix, not an unconditional group decomposition. No polynomial Keller
counterexample or JC2 claim is made. Dimension two enters through the
actual missing-curve unibranch theorem and the plane punctured-fibre
presentation; the three-dimensional normalization control supplies
neither and is not proved invertible.
