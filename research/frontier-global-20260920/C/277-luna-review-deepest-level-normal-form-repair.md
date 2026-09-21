# Independent proof audit: deepest-level normal-form repair

## Verdict

**VERDICT: PASS (scoped repair).** The normalized normal form, dimension
count, nonbirational counterexample and gcd test, corrected contact-degree
bound, projection-rank warning, and rank/triple falsifier are all sound. No
source or Keller conclusion is proved or imported. The companion checker
named by the packet was not present in the shared filesystem; I independently
checked the displayed polynomial controls over `Q(t)`.

Frozen repair:

    research/frontier-global-20260920/C/deepest-level-normal-form-repair-20260921.md
    SHA-256 ac533e70b26506b42b8d5429528aa7ec86c910cdeca3fd36de4adea6018d850b

Frozen source claimed by the repair:

    torsion/42-deepest-special-infinity-normal-form.md
    commit c98bfa88725045a932c818320cd9f08effd9bd5b
    blob ce78345cbafd0d89a8bed18c66809bf59f3c750d

## 1. Normal form and dimension

Set (N=m'r), (M=m's), (z=p^{1/N}), and (w=z^{m'}=p^{1/r}) in
the chosen monic formal branch. The deepest equations retain exactly the
positive (z)-exponents (m'j), (1\le j\le s), and kill every positive
exponent not divisible by (m'). Therefore the retained positive part is

    Q(w)=w^s + sum_(j=1)^(s-1) a_j*w^j,

with no constant term. The remainder has (z)-degree at most zero. Since
(z=xi+O(1)) and the inverse formal change also has the form
(xi=z+O(1)), nonpositive Laurent degree is preserved in either coordinate.
Thus the polynomial q differs from the positive xi-part of (Q(w)) only by
a constant (c), giving (NF). Conversely the same coordinate-change fact
shows every displayed (NF) member satisfies all deepest equations.

The normalization (Q(0)=0) is necessary: otherwise a constant can move
between Q and c. Once imposed, the distinct leading degrees (m'j) of
`Pol_(>=1)(w^j)` and the separate constant direction prove uniqueness.
There are (s-1) free lower Q coefficients plus c, hence fixed-p dimension
(s), not (s+1). Equivalently, the (M)-dimensional monic q-space has
(M-s) independent killed coefficients, exactly the nonmultiples of (m')
in (1,\ldots,M-1).

## 2. Nonbirational control and the exact gcd test

For

    p=t^4+t^2,
    q=t^6+(3/2)t^4+(3/8)t^2,

the binomial expansion of (p^{3/2}) has positive part
(t^6+(3/2)t^4+(3/8)t^2), so this is a normalized deepest member with
(r=2,s=3,m'=2). The polynomial p is not a square, since
(p=t^2(t^2+1)) has simple roots at (\pm i), while both coordinates factor
through (g=t^2). Direct computation gives

    gcd_T(p(T)-p(t),q(T)-q(t)) = T^2-t^2

over (C(t)), so the extension degree is two. This directly refutes the
old assertion that nonbirational deepest members are exactly (p=g^r), and
also refutes the converse inference from “p is not an exact r-th power.”

The corrected formula (BF) is valid: common roots are precisely images of
the separable (C(p,q))-embeddings of (C(t)), and characteristic zero
makes the minimal polynomial separable. It is an exact degree test, not a
classification of common polynomial right factors. The sufficient condition
(p=g^r) remains valid, but no whole nonbirational-locus codimension is
claimed by the repair.

## 3. Contact degree

For (R=q-Q(w)\ne0), let δ be its Laurent degree in xi. The k=0 factor
of

    F_Q(p,q)=product_(zeta^r=1) (q-Q(zeta*w))

is R and has degree δ<=0. For k≠0, the leading term is
((1-zeta^(ks))w^s), of degree (M); it is nonzero because
(gcd(r,s)=1). Therefore

    deg_xi F_Q(p,q) = (r-1)M + δ <= (r-1)M,

with equality only when δ=0. If R is identically zero, the product is
zero and has no finite polynomial degree. Thus the former fixed contact
deficit equality cannot be inferred from an upper bound. Adjusting the
constant c can cancel the Laurent constant and make the inequality strict.

The control

    p=t^4+t,
    q=t^6+(3/2)t^3+3/8

has (p^{3/2}=q-(1/16)t^{-3}+\cdots), while

    q^2-p^3=(1/8)t^3+9/64.

So its contact degree is 3 rather than ((r-1)M=6). Independent gcd
calculation gives `gcd_T(p(T)-p(t),q(T)-q(t))=T-t`, and the elementary
coefficient argument rules out a nontrivial quadratic composition of the
quartic p. Hence neither birationality nor indecomposability repairs the
old equality.

## 4. Projection rank and the triple falsifier

Here (C(t)/C(p)) has degree (N=m'r). The directions

    1, Pol_(>=1)(w), ..., Pol_(>=1)(w^(r-1))

have leading xi-degrees (0,m',\ldots,(r-1)m'), distinct modulo N. Clearing
denominators in a putative C(p)-linear relation gives distinct leading
residue classes, so they are K-independent. This proves only rank at least
r; it neither proves rank N nor bounds rank by r.

For the displayed control (p=t^4+t), (q_0=t^6+(3/2)t^3), the fixed-p
deepest direction space is

    L0=span_C(1,t^2,p),

whose K-span has rank 2 although N=4. The squarefree fibre p=0 has the
three nonzero roots satisfying (t^3=-1); all have (q_0=-1/2). Thus the
evaluation of (L=q_0+L_0) on that triple is spanned by the constant vector
and the (t^2)-vector, of rank exactly 2, not 3. Directly,
(gcd(p,p')=1), so this is genuinely a squarefree fibre. This falsifies the
old every-squarefree-fibre triple claim even for indecomposable p.

The failure is a special-fibre control, not a claim about generic
certificates. It does show that the actual N-point fibre, not merely the r
formal directions, governs any line-arrangement condition; for r=2 and
(N=2m'\ge4), triple concurrence conditions do not disappear.

## Scope and reopening

The repair safely retains only the normalized deepest template, dimension s,
the upper contact bound, the exact nonbirational gcd test, and the rank/triple
countercontrol. It removes the exact-power classification, fixed contact
equality, full-rank deduction, and any universal cyclicity conclusion. No
Keller-source or JC2 conclusion follows. Reopen if a consumer silently
restores one of those deleted implications, treats a special fibre as a
generic one, or applies the template to decomposable/nonbirational members
without a new argument. No repository or authoritative research file was
edited.
