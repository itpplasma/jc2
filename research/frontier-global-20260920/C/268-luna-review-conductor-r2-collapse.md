# Independent audit: conductor collapse and the R1 consequence

VERDICT: PASS (scoped algebraic theorem; with one notation clarification)

## REVIEWED SCOPE

I froze current research `main` at commit
`9200b4c720ce261d2d2eb70fef146a05d18756f8` and reviewed
`C/conductor-r2-collapse-20260921.md`, SHA-256
`b2e2ea8aee660f9907833bbc52f1b91db97049c07c1703fc3a262854f59d55a6`.
The scope is Theorem L, its finite/completed free-basis argument, the
collapsed-fibre denominator contradiction, and the canonical rank-two to R1
consequence.  No member topology, geometry, or Keller composition is
promoted.

The cited completion imports have the stated content: Stacks tag `00MA`,
Lemma 10.97.1, gives exactness/injectivity of completions for finite modules
and `M^ = M tensor_R R^`; tag `0323`, Lemma 10.160.2, gives the product of
complete local factors for a finite algebra over a complete local ring.

## FIRST BAD BRIDGE

None in the substantive algebra.  The phrase in §5 “every polynomial in `p`
of degree below `s`” should be read as every `U(p)` whose degree as a
polynomial in `t` is below `s`; if it means `deg(U)<s`, it is a notation
error (and is stronger than needed).  The displayed conclusion uses the
unambiguous space `R intersect C[t]_(<=s-1)`.

## EVIDENCE: FINITE FREE ALGEBRA AND COMPLETIONS

Since `C(p,q)=C(t)` and `[C(t):C(p)]=r`, the minimal polynomial of `q` over
`K=C(p)` has degree `r`.  The element `q` is integral over `R=C[p]`; its
minimal-polynomial coefficients are integral over the integrally closed ring
`R` and lie in `K`, hence lie in `R`.  Monic division and independence over
`K` give

`A=R[q]=R direct-sum Rq direct-sum ... direct-sum Rq^(r-1)`.

Also `E=C[t]` is finite over `A` because `t` satisfies the monic equation
`p(t)-u`, and the fraction fields agree, so `E` is the actual normalization.
For a finite fibre over `u=c` having one target point `P`, the Artinian
quotient `A/(u-c)` is local.  Its `(u-c)`-adic completion therefore agrees
with the completed local ring at `P`; completion preserves the displayed free
basis and the injection into the completed normalization.  The completion of
`E` is the product of `C[[t-a_i]]` over all roots `p(a_i)=c`, including
ramification multiplicities.  These are precisely the hypotheses needed in
the source's completion paragraph; no smoothness or one-branch assumption is
silently used.

## EVIDENCE: A DENOMINATOR COLLAPSES A WHOLE FIBRE

Take `f in I intersect (K+Kq)` and write, after clearing and removing the
common polynomial factor,

`f=(a(p)+b(p)q)/d(p)`, with `a,b,d in C[u]`, `d` monic and
`gcd(a,b,d)=1`.

If `c` is a zero of `d` and `b(c)=0`, the polynomial identity
`d(p)f=a(p)+b(p)q`, evaluated at any root of `p-c`, forces `a(c)=0`,
contradicting the common-gcd normalization.  Thus `b(c)!=0`.

In the local base DVR at `c`, set

`alpha=-a/b`, `beta=d/b`.

Then `alpha` is regular and `beta` vanishes at `c`, with
`q=alpha(p)+beta(p)f`.  Every root `a_i` of `p-c` maps to the same finite
point `P=(c,alpha(c))`; finiteness and surjectivity of normalization show
that this is the only target point above `u=c`, not merely a selected subset.

Put `e_i=ord_(t=a_i)(p-c)`, so `sum e_i=r`.  Since `f` is a polynomial,
both `alpha(p)-alpha(c)` and `beta(p)f` have order at least `e_i`; the first
coordinate has order exactly `e_i`.  Hence branch `i` has multiplicity
`e_i`.  If some `e_i>=2`, a branch is singular; if all `e_i=1`, there are
`r>=3` distinct branches at `P`.  Either way `P` is not an ordinary node,
so `P` lies in `Bad`, including every ramified and multibranch case.

## EVIDENCE: COMPLETED FREE-BASIS CONTRADICTION

By definition of `I`, the tuple of germs of `f` at this `P` lies in
`Ahat_P`.  The completion is free over `C[[u-c]]` on
`1,q,...,q^(r-1)`.  After tensoring with `C((u-c))`, these basis vectors
remain independent in the completed total fraction algebra.  But the same
element has the unique coordinates `a/d` on `1`, `b/d` on `q`, and zero on
the higher basis vectors.  The coefficient `b/d` has a genuine pole because
`b(c)!=0` and `d(c)=0`, impossible for an element of the completed free
module.  Therefore `d` has no root and is constant.  The reverse inclusion
`R+Rq subset I` follows from `A subset I`, proving

`I intersect (K+Kq)=R+Rq`.

This argument uses the full tuple in the actual completed local algebra; it
does not replace a multibranch germ by one chosen branch.

## EVIDENCE: CANONICAL RANK-TWO CONSEQUENCE

For `L=q+L0`, `L0=I intersect C[t]_(<=s-1)`, assume `deg q=s>r`,
`r` does not divide `s`, and `dim_K span_K(L)<=2`.  Since `1` and `q` are
K-independent, the span is `K+Kq`, so Theorem L gives `L0 subset R+Rq`.

If `U,V in C[u]` and `V!=0`, then `deg_t U(p)` is divisible by `r`, while
`deg_t(V(p)q)=r deg(V)+s` is congruent to `s` modulo `r` and is at least
`s`.  They cannot cancel.  Hence an element `U(p)+V(p)q` of degree below
`s` must have `V=0`, proving

`L0=R intersect C[t]_(<=s-1)`.

Thus the canonical rank-two case is R1, and the R2 alternative is excluded
under exactly `r not-divides s`; no coprimality or 3-transitivity is used.

## R=2 CONTROL

The stated control is correct: with `p=t^2-1` and `q=(t^2-1)t`, the implicit
equation is `q^2=p^2(p+1)`.  Its only affine singular point is `(0,0)` and
the tangent cone `q^2-p^2` has two distinct lines, so it is an ordinary node;
`Bad` is empty and `I=C[t]`.  The polynomial `t=q/p` lies in
`I intersect (K+Kq)` but not in `R+Rq`, since its `q` coefficient is
`1/p`.  Therefore the `r>=3` hypothesis is essential.  The supplied
`r>=3` controls correctly exhibit, respectively, a non-nodal multibranch
collapsed fibre and a non-nodal unibranch fibre blocking the same quotient.

## CONDITIONAL SUFFIX THAT SURVIVES

Theorem L and the canonical rank-two to R1 implication are valid at their
stated algebraic scope.  Any use for a member adapter, delta bound, source
Euler equation, or Keller exclusion still needs its separately reviewed
geometric/source hypotheses.

## UNNECESSARY DEPENDENCIES / NON-CLAIMS

No monodromy, coprime-degree assumption, infinity profile, finite template,
or computation is needed for this proof.  The result does not extend to
`r=2`, arbitrary minimal-jet spaces, or unrelated canonical replacements.

## REOPENING CONDITION

Reopen if `I` is weakened from full completed-local membership to selected
branches, if the denominator fibre is not shown to be a single target point,
if completion is taken without the finite/free basis hypotheses, or if the
rank-two consequence is used when `r` divides `s`.
