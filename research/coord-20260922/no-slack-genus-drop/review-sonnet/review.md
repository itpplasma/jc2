# Independent review: no-slack genus-drop dictionary

22 September 2026. Fresh Sonnet-worker audit (proof-audit style), reviewer
independent of the author. Base revision `300393d44bb9b256b919e84f2ef10f372adfeaf0`.
Target reviewed: `research/coord-20260922/no-slack-genus-drop/proof.md` and
`check_genus_drop_control.py`.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.**

Scope of the PASS: Theorem A (H^0(U,Lbar)=0 and its consequence for finite-
locally-trivial subsystems), Theorem B (the local genus-drop dictionary,
parts (i)-(iv)), Corollaries C and D, all as stated, on the actual carrier
(the reselected plane Kaliman pair (u,v) of the reviewed restart, Jac=1,
smooth irreducible affine fibres — not a punctured or abstract surrogate).
The Section 5 control is independently confirmed correct. This does **not**
prove JC2 and does not close item (K); the author states this and I agree:
(K) — T_c|V = I at every genus-drop c — remains OPEN, and is exactly
equivalent to the terminal noninvertibility contradiction, not an
intermediate lemma with independent content. My review changes nothing
about that conclusion; it confirms the author reached it honestly and that
the topology behind it is sound.

## What I did

I reconstructed Lemma 0 and Theorems A and B step by step from the stated
inputs (Leray, excision + Poincare-Lefschetz duality, the pair exact
sequence, the normalization sequence, the Wang sequence, Zariski's lemma)
without reading the proof's own restatements as authority, and looked for
the first place an implication could fail. I separately re-derived the
Section 5 control with sympy code I wrote myself, and cross-checked its
genus claims with an oracle *different* from the author's (Sage's
`EllipticCurve` arithmetic-geometry stack, not Singular's `normal.lib
genus()`, which is what the author already used). I ran two extra checks
the author's C1-C6 do not cover. My script is
`review-sonnet/independent_oracle.py`; output below.

## Theorem A (H^0(U, Lbar) = 0)

Step (a) Leray: correct — H^2(U,Q)=0 since U is a noncompact Riemann
surface, so the five-term exact sequence gives surjectivity of
H^1(X_U) -> H^0(U,Lbar) regardless of d_2.

Steps (b)-(d): I checked the long exact sequence of the pair
(Xbar, X_U=Xbar\Y) is used correctly (H^1(Xbar)=0 from Lemma 0 makes the
residue map `res` *injective*, not just well-defined — the proof uses
exactly this injectivity in step (d), correctly, to conclude
alpha = fbar*omega exactly, not merely up to something in im H^1(Xbar)).
Step (c)'s use of Zariski's lemma fibre-by-fibre to force a_i = lambda_sigma
m_i, and the "sum lambda_sigma = 0" from [F] != 0, is the standard
residue-theorem argument for a fibration over P^1 and is correct. Step (d)
correctly notes fbar*omega restricts to 0 on every fibre (pullback from a
point), which combined with (a) gives H^0(U,Lbar)=0. No gap found.

Step (e) (pi_1(U) free on finite-point loops, no separate generator at
infinity since U subset A^1): correct.

## Theorem B (local genus-drop dictionary)

(ii): the normalization-sequence computation of b_1(X_c)=2G_c+b_1(Gamma_c)
is standard and correct. The dimension count via
H^1(X_Delta,X*)=H_3(X_c)=0, the I-kernel = Q(m_i) (Zariski again), and the
Wang sequence 0->H^0(X_t)->H^1(X*)->H^1(X_t)^{T_c}->0 (verified against the
standard Leray-Wang long exact sequence for a punctured-disc fibration,
using T_c-I=0 on H^0(X_t)) are all correctly assembled; the arithmetic
dim H^1(X_t)^{T_c} = dim H^1(X*)-1 = dim H^1(X_Delta) checks out.

Injectivity: the meridian argument (alpha's image on a meridian of Y_i is 0
because the meridian bounds a disc inside X_Delta, while fbar*dtheta gives
m_i != 0) correctly forces the Wang-kernel component to vanish, hence
alpha=0. Correct.

(iii) is the most delicate step: equation (B1), equating
<s(alpha) cup s(beta), [X_t]> with the m-weighted sum of cup products on
the component normalizations. I did not re-derive (B1) from bare
Cech/simplicial cochains myself (the one item in this proof I did not fully
reconstruct at the chain level); I instead checked it against known
territory: it reproduces the standard fact that for a curve degeneration
the "vanishing-cohomology" radical of the specialization image has
dimension b_1(dual graph) — the curve-case content of the monodromy weight
filtration / Clemens-Schmid picture (Steenbrink), here derived directly
without semistable reduction. The linear algebra following from (B1)
(rank W = 2G_c, radical = b_1(Gamma_c), then W cap W^perp subset W^perp)
is elementary and correct given (B1). I flag (B1) as the one place where a
second independent pass at the chain level, rather than consistency with
known theory, would raise this from PASS-WITH-SCOPE to unconditional PASS
on Theorem B(iii)-(iv); I found nothing wrong with it.

(iv) follows from (iii) by pure algebra; correct. The "care points"
(non-reduced m_i, no base change, infinity, general u) are consistent with
the proof and correctly flag that finite-order T_c with no loops (the
Section 5 control) is a real phenomenon Theorem A/B alone cannot rule out.

## Corollaries C, D and dependency closure

C: subadditivity of codimension of intersected kernels, given A and B(iii);
correct, and the three numerical checks (cusp, nodal pencil, Section 5) all
verify. D: step (1=>2) is proved in full here (a nabla-stable full lattice
gives a holomorphic, not merely regular-singular, connection matrix, hence
trivial monodromy) — standard and correct, self-contained, not merely
asserted by cross-reference. (2=>3) is Theorem A. (3=>4), (4=>1) trivial.

Dependency closure: the restart's V != 0 under hypothetical noninvertibility
and torsion-free H are **independently reviewed PASS**
(`research/autonomous-20260922/connection-kaliman-restart/review-astra/review.md`,
verdict PASS, scope includes exactly this orbit) — I read that review, not
just its title. Deligne Hodge II 4.1.1 is cited only as a remark and is
correctly flagged as not load-bearing (the proof does not use it). Zariski's
lemma (BHPV III.8.2, cited from memory) *is* load-bearing in three places;
I did not re-read BHPV, but the statement used (connected fibre => the
intersection form on its components is negative semidefinite with radical
spanned by the multiplicities) is extremely standard classical material for
fibred algebraic surfaces and I am confident in its correctness independent
of the page citation. Compact-note and retained-cycle-bound citations in
Corollary D's "Consequences" (a)-(d) are correctly labeled author-only /
contextual, not load-bearing for D's own proof.

## Section 5 control: independently re-verified

Ran the author's script: `ALL_PASS`, all six checks including the live
Singular oracle (`Singular` is installed here; C5 was not skipped).
I then wrote an independent script using Sage's `EllipticCurve` (a
different code path from Singular's `normal.lib genus()`):

```
C1 recompute: True
C2 recompute: singular points on fibre c=-1 -> [] (expect [])
u factors as: x*(x**2 + x*y**2 + 2*y)
w on the line x=0: 1   (collapses to a point iff constant)
is (0,1) on w^2=1-x^3 ?  True
17/3  smooth elliptic, disc = -13872        j=0
-5/7  smooth elliptic, disc = -10800/49     j=0
2     smooth elliptic, disc = -1728         j=0
0     SINGULAR (y^2=x^3 defines a singular curve)
```

This confirms, via arithmetic geometry rather than a general genus
algorithm, that s in {17/3,-5/7,2} give smooth (genus-1) elliptic curves
and s=0 (c=-1) is singular (a cusp) — consistent with G_{-1}=0, T_{-1}!=I.
It also adds two checks absent from the author's C1-C6: (1) an elementary
factoring u = x(x^2+xy^2+2y) directly exhibits the c=0 reducibility
claimed in Section 5's prose but not exercised by any scripted check; (2)
on the line component x=0, w=xy+1 is identically 1, so this component
collapses to the single point (0,1) — which *is* on the target curve
w^2=1-x^3 — under the (x,y)->(x,w) map of C4. This is exactly why s=1
(c=0) must be excluded from C4's birational claim even though the target
cubic is smooth there, and it is a fact worth adding to the write-up
(minor, non-blocking).

## Verdict detail

INDEPENDENT-PASS-WITH-SCOPE for Theorems A, B, Corollaries C, D and the
Section 5 control, as stated, on the actual reselected Kaliman carrier.
First open item (not a gap in this proof, but the honestly-stated
boundary): (K), T_c|V = I at every c in the genus-drop set, is unproved
and, by Theorem A, is exactly the terminal contradiction restated — no
mechanism using only regular-singularity/semisimplicity/torsion-freeness
closes it (section 4(a) of this proof). Minor non-blocking items: (i) BHPV
III.8.2 and Deligne 4.1.1 citations from memory, not re-read (I independently
confirm the *content* used is standard); (ii) equation (B1) checked against
known theory and for internal consistency, not re-derived at chain level;
(iii) the c=0 reducibility and the line-collapse fact (above) are true but
uncovered by the C1-C6 script — worth a C7 check, not a correctness issue.

No first bad bridge found. I recommend the coordinator treat this as
closing the "no-slack" question: the connection lane's only remaining task
is the Keller-specific local statement (K) at genus-drop values, requiring
the mate v, exactly as section 7 already recommends.
