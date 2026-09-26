# Independent proof audit: nonlinear alternating shears and conditional pair degree

**VERDICT: REPAIR.** The two load-bearing arguments pass at the frozen scope. One edge sentence needs the identity case added if finite words include the empty word.

**Reviewer route:** direct gpt-6-luna, reasoning effort max, via agent routing; no model wrapper.

## Frozen candidate

- Base commit: 2ea28830635fb6ad9b5c69d73004a268e487e998.
- Candidate: research/coord-20260924/queue/source-normalization/full-stabilizer/result.md.
- Candidate SHA-256: 337a52ad0d78b73aa422d6e26d9d9d56edb42fca65925c4507d91ea22fa30412.
- Candidate patch SHA-256: ed866773ec12df8f450b5692410434d66d06bcdfb4d03418f062b2539e8eaeec.
- Both hashes match the packet's freeze.json. Its listed input hashes match the pinned base files or the hash-matching worktree-only inputs.

## REVIEWED SCOPE

(A) Every finite alternating word of one-variable additive shears U_f, L_g, with coefficients in C and each factor nonzero of degree at least two, containing a lower factor, evaluated by v=ord_D0 in the literal chart t=xy, B=x^3y^2, x=B/t^2, y=t^3/B. (B) The conditional whole-pair total-degree formula and one legal decreasing inverse-shear step for an actual S17 source satisfying its stated pole and mark hypotheses. No arbitrary Jung-word extension was reviewed or inferred.

## FIRST BAD BRIDGE

No unsupported load-bearing bridge occurs in (A) or (B). The first repairable imprecision is the subsequent sentence that the remaining all-upper word “is a single upper shear.” If the empty word is admitted, the identity is another case.

## EVIDENCE

### (A) Valuation recurrence

At the generic point of D0, v(x)=-2, v(y)=3, with v(c)=0 for every nonzero c in C. Before the first lower factor, alternation permits at most one upper factor. Such a factor leaves v(x)=-2: every term of f(y) has valuation at least zero, so it cannot cancel the pole of x. It also leaves v(y)=3.

If the first lower factor has degree m≥2, then its g(x) has valuation -2m<3=v(y), so v(y+g(x))=-2m, with no cancellation. Thus both coordinates have negative valuation and (a,b)=(-v(x),-v(y))=(2,2m), so b>a>0.

Inductively, before an upper factor b>a; its degree d≥2 gives db>a, hence v(x+f(y))=-db and (a,b) maps to (db,b). Before a lower factor after an upper one, a≥2b; its degree e≥2 gives ea>b, hence v(y+g(x))=-ea and (a,b) maps to (a,ea). Each dominance is strict. Lower-degree terms have strictly larger valuation than the top-degree term, and nonzero scalar leading coefficients are units, so neither coefficient choices nor cancellation change these recurrences. Both valuations remain negative; therefore v(XY)=v(X)+v(Y)=-(a+b)<0. This contradicts the necessary v(XY)=1 for preservation of the ordered D0 mark. The conclusion also excludes preservation of the full jet containing that mark.

The recurrence covers a word starting with a lower factor and one starting with an upper factor, degree two, arbitrary larger degrees, constants and linear terms below the leading term, and every finite length. It uses the literal C-valued chart and does not cover affine interleavings or other Jung factors.

### (B) Conditional whole-pair degree and descent

The exact S17 source proof assumes an existing polynomial Keller pair with the specified split chart, actual selected primes and restrictions, both stated E-poles, and complete active-projection condition. The chart gives v_E(y)>0, so an output with an E-pole cannot lie in C[y]; hence d_T=deg_x(T)>0 for each T=P,Q. The shear sigma_N=(x+y^N,y) and inverse sigma_-N=(x-y^N,y) are polynomial automorphisms of determinant one. They preserve the whole Jacobian pair conditionally on the source existing. The S17 chart calculation fixes the two selected valuations and their actual residue parameters; its order estimates preserve any fixed finite jets for sufficiently large N. This is source transport over the same target, not source existence, and it makes no claim about unrelated primes' xy-signs.

For T=sum_i x^i p_i(y), let d=deg_x(T), r=deg_y(p_d)≥0, and D_y=deg_y(T). For N>max(1,D_y), the pure-y term from x^d p_d(y) has total degree Nd+r. Terms with x-power k>0 from that summand have degree at most Nd-(N-1)k+r<Nd+r. Terms from i<d have degree at most N(d-1)+D_y<Nd+r. The top coefficient is nonzero and unique, so cancellation cannot remove it or create a tie. Thus deg_tot(T(x+y^N,y))=N*d+r. Applying this to P and Q gives D(F_N)=N*(d_P+d_Q)+r_P+r_Q, where d_P=deg_x(P), d_Q=deg_x(Q), and r_P,r_Q are the y-degrees of their respective leading x-coefficient polynomials. Since both x-degrees are positive, D(F_N) tends to infinity; choose N also large enough that D(F_N)>D(F). The legal inverse move satisfies F_N composed with sigma_-N equals F and strictly lowers the whole-pair integer degree. This is a conditional decreasing step from these shear-inflated representatives only. Because the forward shear is legal too, it gives no rule selecting a decreasing move from an arbitrary representative.

## REPLACEMENT ARGUMENT

Replace the all-upper sentence with: “If the word has no lower factor, alternation makes it either the empty word (the identity) or a single upper shear.” For nonempty words the original single-upper-shear conclusion follows. This correction is exact and does not change (A) or (B).

## CONDITIONAL SUFFIX THAT SURVIVES

The all-length, all-degree exclusion of lower-containing alternating nonlinear additive shears from the ordered D0 stabilizer survives. The whole-pair degree formula and the legal inverse-shear descent survive conditional on an actual S17 source and its exact hypotheses and transported marks.

## UNNECESSARY DEPENDENCIES

The recurrence in (A) is direct and needs no Keller-source hypothesis or G05/G05b/G05c calculation. In (B), the only imported source input is the exact S17 split-source and mark-transport statement; the degree formula is direct polynomial expansion. Earlier review files were treated as controls for scope, not as verdicts.

## NON-CLAIMS

No arbitrary Jung-word or full-stabilizer theorem; no affine-factor transport; no actual S17 source construction; no globally decreasing normalization from every representative; no numerical complexity bound or JC2 conclusion. Other prime xy-sign sectors need not be preserved.

## REOPENING CONDITION

A claim beyond this scope needs a separate argument for affine/linear-factor interleavings or arbitrary reduced Jung words. A global descent claim additionally needs a legal selection rule yielding a decreasing move from each relevant representative.
