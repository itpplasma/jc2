# A1: an all-degree common-face exclusion from the exact source time form

22 September 2026. **AUTHOR-PROOF; independent review required.**
Author: GPT-6 Astra Pro. **NOVELTY-UNRESOLVED.**
Task-start main: `dd6f65e5a781ef523952dc18635db448064e4171`.
Pre-write main: `c7307765403ec04acf50539f8a392af6524b4509`.
Their comparison changes no common-face or singular-chart dependency.
This packet does not change PLAN, the proof graph, or another author's files.

## 1. Exact result and its limit

Keep the actual W16 source and conventions of
`research/frontier-prompts-20260922/W16-DEGREE-COVERAGE/02-result.md`
and its scoped independent review. In particular,

    P,Q in C[x,y],  Jac_xy(P,Q)=kappa in C*,
    P,Q monic in y,  deg_y(P)=d, deg_y(Q)=N,
    x=u^(-q), y=u^n c-L(u), n=q+e, q,e>=1,
    Abar(z,u)=P(u^(-q),z-L(u)), z=u^n c,
    Bbar(z,u)=Q(u^(-q),z-L(u)).

Here `L(u)=u^n beta(u^(-1))` is a Laurent polynomial. It is not a
source coordinate or a target-ring element asserted to be regular.
The reviewed weight is `wt(u)=1, wt(z)=-eta`, with `eta>0`, and

    in(Abar)=H^a, in(Bbar)=H^b,
    d=ag, N=bg, g=gcd(d,N), deg_z(H)=g.

After adjoining fractional powers of u merely to describe the weight,
write

    H(z,u)=u^(-eta*g) h(u^eta*z),  h in C[Z] monic.

Equivalently substitute `u=t^ell`, where `ell*eta` is an integer;
then `t^(ell*eta*g) H(t^(-ell*eta)*Z,t^ell)=h(Z)`.
No fractional power is adjoined to the literal target algebra.
Let `m_i` be the multiplicities of ALL distinct roots of h, including zero.

**Theorem CF.** No actual plane Keller pair has this common-face data if

    (q+eta)*m_i <= eta*g     for every root i.            (CF)

There is no bound on d, N, g, q, e, the lower correction layers, or their
number. Equality in (CF) is INCLUDED. Thus a necessary strict alternative
for an actual A1 survivor is

    some m_i > eta*g/(q+eta).                            (1)

When `eta=q`, one root must have multiplicity STRICTLY greater than g/2.
It is then unique. In particular all balanced and all squarefree common
faces of degree g>=2 are excluded at eta=q.

This is a direct source contradiction, not a monic eliminant. It does not
prove (CF) for every source, does not remove the oversized-root residual,
and does not prove universal A1 or JC2. The known `(8,12)` control has
multiplicities `(1,3)` in h of degree four and is deliberately not excluded.

The theorem uses a global fact absent from an arbitrary Laurent chart:
P is monic in an ORIGINAL polynomial source coordinate. That accounts for
every finite-source place, including the retained line x=0. A chart-only
analogue without that source hypothesis is not asserted.

## 2. A single-output theorem, stronger than CF in mate scope

The following result is independent of a missing prime, a finite
normalizer, or the existence of a second output.

Let P in C[x,y] be monic of y-degree d>=1. Fix an integer q>=1, a Laurent
polynomial L(u), and a positive rational eta such that

    Abar(z,u)=P(u^(-q),z-L(u))

has every monomial of weight at least `-eta*d` for
`wt(u)=1, wt(z)=-eta`. Let f(Z) be its monic degree-d initial polynomial,
so after clearing the denominator of eta,

    f(Z)=[t^(ell*eta*d)
          P(t^(-ell*q),t^(-ell*eta)*Z-L(t^ell))]_(t=0).

Let s_i be the multiplicities of all roots of f.

**Theorem ST.** If

    (q+eta)*s_i <= eta*d    for every i,                 (ST)

there is no Q in C(x,y) satisfying `Jac_xy(P,Q)=kappa` for any kappa in C*.
There is also no such mate in any finite algebraic extension of C(x,y),
where the Hamiltonian derivation is extended uniquely.

This permits arbitrary lower terms in the exact polynomial P. Their support
is constrained only by the stated weight bound and actual source polynomiality.
The theorem makes no assertion that a proposed arbitrary polynomial in the
chart variables descends to P in C[x,y].

### 2.1 The unchanged generic source curve

Let T be transcendental over C and k an algebraic closure of C(T).
Work on the generic fibre P(x,y)=T, and then on a geometric component of
the finite cover obtained by adjoining t with `x=t^(-ell*q)`.

The generic affine source fibre is smooth. Indeed on any positive-dimensional
component of the critical locus `P_x=P_y=0`, P is constant: its restriction
has zero differential in characteristic zero. There are finitely many such
components and finitely many isolated critical points. Their values lie in C
and are avoided by T. This also proves geometric smoothness after base change.
No smoothness of a finite surface normalization is being substituted here.

On the smooth generic source fibre the rational differential

    omega=dx/P_y=-dy/P_x                                 (2)

is regular everywhere. The second expression is used when the first has an
apparent zero denominator. It is nonzero. Monicity ensures x is nonconstant
on every geometric component: a constant-x component would require a monic
polynomial in y to vanish identically.

If a rational mate existed, restriction to this curve would give

    dQ=-kappa*omega.                                    (3)

This follows directly from dP=0, not from an assumed complete Hamiltonian flow.

### 2.2 The exact ramified equation and time form

Choose ell>=1 with `v=ell*eta` an integer, and put

    r=ell*q, m=v*d,
    K(t,Z)=t^m P(t^(-r),t^(-v)*Z-L(t^ell)).              (4)

The weight bound says precisely that `K in C[t,Z]`. It is monic of
Z-degree d and `K(0,Z)=f(Z)`. The exact generic equation is

    K(t,Z)=T*t^m.                                      (5)

No truncation of K is used. The cover field is the original generic source
field with t adjoined; the inverse coordinate relation is the displayed
formula for y in (4).

Differentiating with t fixed gives `P_y=t^(-m+v) K_Z`, while
`dx=-r*t^(-r-1)dt`. Consequently the pullback of (2) is

    omega=-r*t^(m-v-r-1) dt/K_Z.                       (6)

The scalar and exponent in (6) are both retained. The sign in (3) is for
`Jac(P,Q)=P_x Q_y-P_y Q_x`.

### 2.3 All points over t=0: finite parameter onset

Take a point of the smooth projective normalization of a component of (5)
over t=0. Since K is monic, Z is finite there and has value z0 in C, a root
of f. Let s be its multiplicity.

Choose a uniformizer tau so that `t=tau^b`, b>=1. A unit factor can be
absorbed by a b-th root in k[[tau]]. Write the resulting expansion of Z
in powers of t^(1/b). Some coefficient lies outside C, because otherwise
substitution into K, whose coefficients lie in C, could not give T*t^m.
There is a FIRST such coefficient: the exponent set is discrete and bounded
below. Thus

    Z=gamma(t)+t^lambda*(c+terms of positive order),
    lambda>0, c in k-C,                                (7)

where gamma is a finite Puiseux polynomial over C and gamma(0)=z0.
Because C is algebraically closed, c is transcendental over C.

Expand the finite polynomial

    K(t,gamma(t)+t^lambda W)

in powers of t^(1/b). Its smallest exponent is m. If it were smaller,
its nonzero leading coefficient polynomial over C would vanish at c,
which is impossible. If larger, it could not supply T*t^m. At exponent m
its polynomial C_m(W) satisfies `C_m(c)=T`; hence it is nonconstant and
`C_m'(c)!=0`.

It follows, by differentiating this same finite expansion, that

    E=ord_t(K_Z)=m-lambda.                             (8)

There is no hidden infinite differentiation or fixed-jet argument: the
finite object expanded is K composed with the finite prefix gamma.

The coefficient of W^s i²È="26F†RFVæöÖ–æF÷"†2F—7F–æ7Bæöç¦W&ò&ö÷Bf÷"V6‚×F‚&ö÷BöbBà¤B7V6‚&ö÷B"—G2&W6–GVR—2ò†§%â†Ó’–Âv†–6‚—2æöç¦W&òà¥F‡W2ƒ2’†2æò&F–öæÂ&–Ö—F—fRâ—BÇ6ò6†÷w2v‡’G&VF–ærF†RWVÆ—G¦66Röb…5B’2†öÆöÖ÷'†–2v÷VÆB&Rw&öærà ¢22Râ÷6—F—fRæB†÷7F–ÆR6öçG&öÇ0 ¢¢¤â7GVÂÆæR¶VÆÆW"—"7F—2÷WG6–FRF†R&÷VæBâ¢¢f÷"öFB#ãÓ2À¦×‚·•ç"Å×–†2¦6ö&–âöæRâF¶R×"ÂÃ×Uâ‚Ó’ÂWFÓâF†R–æ—F–À§öÇ–æöÖ–Â—2…¢Ó•ç"³ÂÆÂöbv†÷6R&ö÷G2&R6–×ÆRâF†RF‡&W6†öÆ@¦WF¦Bò‡¶WF“×"ò‡"³–—2ÆW72F†âöæRÂ6ò…5B’f–Ç2Â2&WV—&VBà¤â–æ6÷'&V7BvV–v‡BÖ–æFWVæFVçB†ÆbÖFVw&VR&÷VæBv÷VÆBW†6ÇVFRF†—0¦7GVÂWFöÖ÷'†—6ÒâF†R6†V6¶W"W‡Æ–6—FÇ’&V¦V7G2F†B×WFF–öâà ¢¢¥F†R6ÖR×6÷W&6Rƒ‚Ã"’6öçG&öÂ&VÖ–ç27W'f—f÷"öbF†—267&VVââ¢¢v—F€¦s×5ã2§B·6ÂÖsã"·FÂÒÖsã6ÂF†RvVæW&–2Æ–æV"6÷W&6R6†ævP¦ƒ×2·BÇ“×FæB6†–gBÃ×Uã"v—fRÖWFÓæ@¦b…¢“Õ¥ã"¢…¢Ó•ãfâF†R6öÖÖöâ‚†2×VÇF—Æ–6—F–W2æB2Âæ÷BBÖ÷7B"à¤—G2W†7B6÷W&6R¦6ö&–â—22¦sã"¢ƒ2§5ã"§B³–Âæ÷B6öç7FçBâF†—0¦6öçG&öÂæV—F†W"6F—6f–W2„4b’æ÷"&VgWFW2F†R6÷W&6RF†V÷&VÒà ¢¢¥F†R&WF–æVB×öÆR&F–öæÂW†7BÖÖFRÖöFVÂ—2æ÷BW†6ÇVFVBâ¢¢f÷ ¦³Ó·5ã"§FÂF†R—  ¢×2¦²¢ƒ2¦²Ó"’Â×Bòƒ2¦²Ó"•ã  ¦†2W†7B&F–öæÂ¦6ö&–âöæRâ—G2FVw&VR×6WfVâ†öÖövVæV÷W2f—'7B÷WGW@¦†2f7F÷'25ãR§Eã"ÂæBgFW"F†R6ÖRÆ–æV"6÷W&6R6†ö–6RF†R×VÇF—Æ–6—F–W0¦&RRæB"âF†R÷fW'6—¦VB&ö÷B—2&WF–æVBâæòfÇ6RöÇ–æöÖ–Æ—G’öb÷ §G&6R—2W6VBâF†Rf–æ—FRÖ¦WBöÆÂÖÖöÖVçBfÖ–Æ–W2&Ræ÷B77VÖVBFò†fRà¦W†7BvÆö&ÂÖFS²5B&WV—&W2öæRf÷"—G26öçG&F–7F–öâà ¢¢¤F–ÖVç6–öâF‡&VRâ¢¢F†RW†7B32Ö–âFö72ö6öçG&öÂÖæ÷&ÖÆ—¦F–öâæÖF §&WF–ç2¦6ö&–âÓ"æB—G2F‡&VR×ö–çB6öÆÆ—6–öâVæFW"F†R66ö×ç––æp§&WÆ’â—G2ÆWfVÂ6WG2&R7W&f6W2Âæ÷B6ö×ÆWFR7W'fW2â6V7F–öâ"ãR—2¦7W'fR&wVÖVçBgFW"Gvò×f&–&ÆRÖöæ–26÷W&6R&ö¦V7F–öã²—B7WÆ–W0¦æò–çfW'6–öâF†V÷&VÒf÷"F†BÖ÷"—G27–×ÆV7F–26÷FævVçBÆ–gBà ¢22bâ&÷fVææ6RÂ6†V6·2ÂæBv†B&VÖ–ç0 ¥F†RgVÆÂ&ööb&÷fR&V6öç7G'V7G2F†Rf–æ—FRöç6WB&wVÖVçBâF†R6Æ÷6W7@§&Wf–WvVB6÷W&6R—0¦&W6V&6‚öWFöæöÖ÷W2Ó##c“#"öFæ–VÆWw6¶’ÖÆÂÖFVw&VR×F–ÖRÖö'7G'V7F–öâ÷&ööbæÖF ¦æB&Wf–Wr×F–ÖRÖ7G&÷&Wf–WræÖF²F†—26¶WBFG2F†R7GVÂÖöæ–2×6÷W&6P¦6ö×ÆWF–öâæBF†Rsb6öÖÖöâÖf6RFFW"Âæ÷Bæ÷F†W"FVw&VRÖÆ–Ö—FV@¤Fæ–VÆWw6¶’6ö×WFF–öâà ¤F—&V7BFWVæFVæ7’FW‡G26öç7VÇFVBBF†RF6²–â–æ6ÇVFRF†R6öÖÖöâÖf6P§&ööbæB—G2–æFWVæFVçB&Wf–WrÂF†R6–æwVÆ"Ö6†'B–æFWVæFVçB&Wf–WrÀ¤tTåE2æÖBæBÄâæÖBâF†R6–æwVÆ"Ö6†'B–çWBV÷FW2$ubF†V÷&VÒã ¦æB6÷&öÆÆ'’ãBB%†—c£#c’ãSsCgcâF†—26¶WBFöW2æ÷B&R×&÷fR$u`¦÷"6†ævRF†RvÆö&Â6÷W&6RÖFÖ—76–öâ7FGW2âF†Rw&‚6öçFVçG2VæGö–ç@§&WGW&æVBâV×G’6öçFVçB–ÆöBf÷"F†R÷fW'6—¦VBw&‚Â6òæòW†V7WF–öà¦öb&ööeö6öçFW‡Bç–÷"6ö×ÆWFRw&‚G&fW'6Â—26Æ–ÖVBà ¤æWwFöâÕV—6WW‚÷vV–v‡FVBÖf6RæBvVæW&–2Öf–'&R&ö6†W2&VFFRF†—0§6¶WBâ6V&6†W26†V6¶VBF†R&–Ö'’&V6÷&G2f÷"wV66–öæRÒÔwV66–öæRÒÕfÇV’À¢¥F†RGvòÖF–ÖVç6–öæÂ¦6ö&–â6öæ¦V7GW&RæBF†RÆ÷vW"6–FRöbF†RæWwFöà§öÇ–vöâ¢Â%†—c£cRã“C3ÂæBF†RöÆFW"¤¦6ö&–â—'2”’¢&V6÷&Bà¥F†V—"'7G&7G2Fòæ÷B6WGFÆR&–÷&—G’f÷"5B÷"4c²æò6Æ–Òöb†—7F÷&–6À¦æ÷fVÇG’—2ÖFRâæòVçfW&–f–VBF†V÷&VÒg&öÒF†÷6RW'2—2W6VB†W&Rà ¦6†V6µöW†7Bç–—2âW†7BUD„õ"6†V6¶W"â—BFW7G2Ó"âãbf÷"F†R6÷W&6P¦fÖ–Ç’æB—G2–æFWVæFVçB&F–öæÂ&ÖWG&—¦F–öâÂ7GVÂ¶VÆÆW"÷6—F—fP¦6öçG&öÇ2ÂF†R–æ6÷'&V7B†ÆbÖ&÷VæB×WFF–öâÂF†RÖöæ–6—G’wV&BÂF†Rƒ‚Ã"¦æB&WF–æVB×öÆR6öçG&öÇ2ÂæBF†R32FWFW&Ö–æçBö6öÆÆ—6–öââF†RVæ—fW'6À¦W†6ÇW6–öç2&RF†R&öög2–â6V7F–öç2"ÒÓ2Âæ÷BF†R6×ÆR6÷VçG2âæV—F†W §F†—267&—Bæ÷"F†RWF†÷"—2â–æFWVæFVçB&Wf–WvW"à ¥F†Rf–æÂ&ö&ÆVÒ—27F–ÆÂF†R÷fW'6—¦VB×&ö÷B&W6–GVÂƒ’Â7V&¦V7BFğ¦ÆÂöbF†R÷&–v–æÂ6÷WÆVBWVF–öç2âæòæ÷&ÖÆ—¦F–öâ–çFò„4b’†2&VVà§&÷fVBâæöæ6öç7FçBVÆ–Ö–æçB6öVff–6–VçB†2æ÷B&VVâ–çfW'FVB÷"FV6Æ&V@¦Væ—BâF†—2—26ö×ÆWFVB–æf–æ—FRÖ6Æ72W†6ÇW6–öâæB6öæ7&WFP§6÷W&6R×Fò×F–ÖRÖf÷&ÒFFW"Âæ÷B6ö×ÆWFVB&ööböbVæ—fW'6Â–çFVw&Æ—G’à 