# Depressed cubic: exact source adapter and native-map obstruction

Status: author proof and scoped no-go, awaiting fresh independent Luna review.
Consumer: `POISSON_CANDIDATE_ADMISSION`; assigned capsule only. No promotion.
Base: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.

## Frozen frontier

Work over C in R=C[q,w,r]/(q²r−T), T=w(w−1), with {q,w}=q².
Its q-localization is C[q,q⁻¹,w]. Set A=w−v, H=λw³(w−1),
B=aw+b, deg C≤2, deg E≤3, and λvC(0)≠0. The assigned family is

    F = H/q² + S,
    S = q³A³ + q²A²B + qAC + E.

TERMINAL LOCAL CLAIM: characterize when S is literally a polynomial in one
positive q-monomial and determine whether the proposed depressed-coordinate
change is a native automorphism. FIRST GAP: “constant depressed defects imply
the excluded one-positive-monomial form.” FALSIFIER: native boundary-regular
constant-defect data with nonconstant B. FORBIDDEN INFERENCE: equality in
C(q,w), or regularity of one coordinate, does not give an automorphism of R.

No section-3 exclusion theorem from the input proposal is assumed reviewed.
Section 5 below proves the narrow exclusion needed here independently.

## 1. Completion and the exact literal criterion

Define

    U = qA+B/3,
    D2 = C−B²/3,
    D3 = E−BC/3+2B³/27.

Direct expansion gives S=U³+D2 U+D3 in R itself; U is a native function.
The identity is algebraic, not merely formal at q=∞. Thus D2=d,D3=e constant
is equivalent to

    C=B²/3+d,    E=B³/27+dB/3+e,

and gives S=U³+dU+e. It puts no restriction on the slope a of B.

**Literal criterion.** For the displayed family, the following are equivalent:

1. F=q^(−α)H0(w)+P(q^β K(w)), with α,β positive integers, H0,K nonzero
   polynomials, P a nonconstant polynomial with constant complex coefficients.
2. B,C,E are constants.
3. B is constant and D2,D3 are constants.

Proof. Uniqueness of Laurent coefficients forces α=2 and H0=H. The largest
positive q-exponent gives β deg P=3. If β=1, write the cubic leading
coefficient of P as p3. Then p3K³=A³, so K=cA for c∈C*. Coefficients at
q²,q¹,q⁰ force B=p2c², C=p1c, E=p0 to be constants. If β=3 then deg P=1,
so B=C=0 and E is constant; this case is in fact incompatible with C(0)≠0.
Conversely constant B,C,E give P(z)=z³+Bz²+Cz+E and K=A, β=1.
The equivalence with item 3 follows directly from the defect formulas. ∎

Consequently the exact additional hypothesis in the constant-defect corner is
a=0. Even D2=D3=0 does not remove that hypothesis.

## 2. Two tested variants and the failed repair

All following controls use λ=1 and v=2. They lie in R because H/q²=rw².

| Control | B | C | E | (D2,D3) | −vC(0) |
|---|---|---|---|---|---|
| Constant defects | 3w | 3w²+1 | w³+w | (1,0) | −2 |
| Zero defects | 3(w+1) | 3(w+1)² | (w+1)³ | (0,0) | −6 |
| Regular-shift repair | 3(w−2) | 3(w−2)²+1 | (w−2)³+(w−2) | (1,0) | −26 |
| Corrected positive control | 3 | 4 | 2 | (1,0) | −8 |

At q=0 the surface relation forces w=0 or 1, and its differential forces
dw=0. Along the whole line L0={q=w=0}, dF/dq=−vC(0), the nonzero last
column. Along the whole line L1={q=0,w=1}, dF/dr=λ=1. Thus every control
is regular along both native boundary lines, with r arbitrary.

Variant 1 replaces an unsupported normal-form conclusion by literal coefficient
comparison. The first two controls refute respectively constant-defect and
zero-defect sufficiency for item 1 above. They do not assert mate existence.

Variant 2 substantively repairs the rational shift by requiring A|B, so the
new q-coordinate is regular. The third control has q'=q+1. Section 3 proves
that even this repaired map cannot be a native automorphism. The last control
confirms that the corrected condition B constant succeeds without shifting q.

## 3. Complete obstruction to the proposed q shift

**Proposition.** For B=aw+b, the rational function

    q' = q+B/(3A)

can be the image of q under an automorphism of R only if B=0. For B=0 the
identity map works. This assertion allows the putative automorphism to move w.

Proof. If B(v)≠0 then q' has a genuine pole at w=v in C[q,q⁻¹,w], so it
does not belong even to R[q⁻¹], and hence does not belong to R.
If B(v)=0 then B=aA and q'=q+c, c=a/3. For c≠0 the quotients are

    R/(q) ≅ C[r] × C[r],
    R/(q+c) ≅ C[w],        r=w(w−1)/c².

The former has a nontrivial idempotent and the latter is a domain, so they
are not isomorphic. Any automorphism taking q to q+c would induce such an
isomorphism, contradiction. The remaining case a=0 gives B=0. ∎

If one insists additionally on w'=w, the relation forces r'=T/(q')².
For the repair q'=q+1 this has a pole at the genuine native point
(q,w,r)=(−1,2,2). Moreover {q',w}=q², whereas the target bracket relation
would require (q')². Equality forces B=0. Thus both native membership and
Poisson compatibility have explicit obstructions; regularity of U gives
neither of them.

## 4. An intrinsic obstruction for the completed root

There is also an obstruction independent of the particular rational map.
If a≠0, no automorphism of R sends U to c q(w−s)+d for any c∈C*, s,d∈C.
In particular nonconstant B cannot be erased from the completed root by an
unspecified native coordinate change to this linear positive monomial.

Proof. Put β=a/3, γ=(av+b)/3, so

    U=(q+β)(w−v)+γ.

Use k=C(t), τ=t−γ, and the generic fiber U=t. Its equation gives
w=v+τ/(q+β), so q+β is invertible, with inverse (w−v)/τ. The surface
relation becomes

    q²r(q+β)² = v(v−1)q²+Lq+K,
    L=2v(v−1)β+(2v−1)τ,
    K=(vβ+τ)((v−1)β+τ) ∈ k*.

Hence q is invertible too, with

    q⁻¹ = [qr(q+β)²−v(v−1)q−L]/K.

Conversely the displayed rational formulas recover w and r from q. Therefore
the generic fiber ring is exactly k[q,q⁻¹,(q+β)⁻¹]. Since β≠0, its group of
units modulo k* is free of rank two, generated by q and q+β. This follows
directly from unique factorization in k[q]: only the two inverted linear
factors can occur in a unit's numerator or denominator.

For V=cq(w−s)+d the generic fiber has q invertible from q(w−s)=(t−d)/c;
w=s+(t−d)/(cq) and r=T/q². Its ring is k[q,q⁻¹], whose units modulo k*
have rank one. A native automorphism sending U to V would give an isomorphism
of these k-algebras, contradicting the unit ranks. ∎

This does not classify all automorphisms or exclude equivalence of the whole
F to every possible excluded profile. Arbitrary higher-degree K after an
unrestricted change of coordinates is not covered by this fiber comparison.

## 5. The corrected corner is excluded without importing an author theorem

Suppose B,C,E are constant, so F=H/q²+P(qA), where
P(z)=z³+Bz²+Cz+E. This F has a native critical point with q≠0.

Indeed put

    Rv(w)=6w²−(5+4v)w+3v,
    AH'+2H=λw²Rv(w).

If v≠0,1, then Rv(0)=3v, Rv(1)=1−v and Rv(v)=2v(v−1) are all nonzero.
Any complex root w* of this degree-two polynomial avoids 0,1,v, so H(w*)
and A(w*) are nonzero. If v=1 use w*=1/2, which has the same properties.
(The standing boundary condition already excludes v=0.) Choose a root q* of

    q³ A(w*) P'(q A(w*)) = 2H(w*).

This is a degree-five equation with nonzero leading coefficient 3A(w*)³ and
nonzero constant term −2H(w*), so it has a complex root and every root is
nonzero. The equation is exactly Fq=0. At such a root,

    Fw = [A(w*)H'(w*)+2H(w*)]/[q*² A(w*)] = 0.

Taking r*=T(w*)/q*² gives a point of the native surface. In the q≠0 chart,
{F,G}=q²(Fq Gw−Fw Gq) vanishes there for every native G. Thus no G∈R has
{F,G}=1. This proof is uniform in the cubic coefficients and uses neither a
mate-degree cutoff nor the proposal's section-3 theorem. ∎

The surviving conditional suffix is therefore precise:

    D2,D3 constant AND a=0
       ⇒ literal one-positive-monomial form
       ⇒ native critical point
       ⇒ no native bracket-one mate.

## 6. Evidence, logical status, and handoff

The exact symbolic oracle `check.py` passed in 0.15 seconds with SymPy 1.14.0.
Its information targets are the cube identity, deliberately mutated defect
coefficient, four rational controls, native boundary differentials, the repaired
shift's pole, generic-fiber inverse formulas, and the critical-polynomial
factorization and exceptional v=1 value. Its independent algebra operations
are expansion, coefficient extraction, exact cancellation, and evaluation; it
does not check whether repository text matches this packet. The universal
arguments are the proofs above, not the finite controls. No numerical root or
bounded mate search is used. Computation is over rational functions in the
displayed symbols; geometric claims and root existence are over C.

Review inputs are frozen by exact base, file SHA-256 values, and the digest of
`frozen.patch` in `freeze.json`. The patch contains only this packet's
`result.md`, `check.py`, and `check-output.json`; all were new, uncommitted files.
The original proposal hash matches its supplied freeze. No unrelated state,
shared rule, script, configuration, index, commit, or remote was changed.

MODE / RESULT: FALSIFY then REPAIR; exact normal-form characterization and
native-map obstruction, with scoped retirement of “constant defects alone
produce the required one-positive-monomial normal form.”

FIRST GAP: no implication from mate existence to defect constancy or a=0 is
proved here. The lead reports separate family-wide bottom and boundary no-mate
proofs under review. If either is established for this family, then “a mate
forces constant defects” is logically true vacuously and supplies no parameter
normalization or source adapter. This packet does not assume either proof.

NON-CLAIMS: none of the controls has a constructed mate; boundary regularity
does not assert torus regularity. The full family is not excluded by this
packet, except for the corrected literal corner. There is no unrestricted
Aut(R) classification, all-native-pairs conclusion, source-global Keller
statement, or terminal JC2 result. A ring automorphism obstruction is stronger
than a Poisson one in the stated scope, but does not by itself classify whole
F-orbits. No fresh reviewer verdict or controller promotion is presumed.

NEXT DISTINCT TEST: independently audit the two universal arguments (literal
coefficient comparison and generic-fiber units), then let the controller decide
whether a reviewed family-wide obstruction closes the mate question. If the
depressed-root mechanism is reused with a different negative profile, it needs
an actual-source condition forcing a=0, or an explicit whole-F automorphism
with all Laurent rows checked. Recomputing more constant-defect examples cannot
supply that missing hypothesis. This worker performs no further lane work.
