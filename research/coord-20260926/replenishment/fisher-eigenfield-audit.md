# Fisher eigenfield: an all-degree exclusion candidate

2026-09-26. **AUTHOR PROOF; fresh independent Luna review required.**
Frozen base: `b40d35e92681870a364a9853e769bdd6fec36fcc`.
No authoritative status, queue, source-admission claim, or JC2 theorem is
promoted. This proves an exclusion for the exact normalized field below;
transfer to the selected sextic source still depends on the audited
compression and its original chart, full-pair, and support hypotheses.

## 1. Exact field and rational adapter

Use the normalized residual field from `euler-jumpstart.md`, with the
original root/scalar restored by its stated polynomial coordinate adapter:

    V=U∂x+Z∂t, A=3x⁶/8,
    b=3x⁴/8−x³+3x²/2−x+1, c=1−3x/8,
    U=At+b, Z=−9x⁵t²/8+(5−b')t+c.

In its function field L=C(x,t), put

    r=1+x^(−2), p=−2U/x³, q=p−2r.

Direct differentiation gives

    V(r)=p, V(p)=5p−6r+6r²,
    V(r)=2r+q, V(q)=3q+6r²,
    J_(x,t)(r,p)=3/2.                                (1)

Thus r,p (equivalently r,q) are algebraically independent and
K=C(r,q) is a V-stable subfield. The extension is exactly quadratic:

    x²=1/(r−1),
    q=−(3tx⁶+3x⁴+12x²+8)/(4x³),
    t=−(4qx³+3x⁴+12x²+8)/(3x⁶).

These formulas prove L=K(x); `1/(r−1)` is not a square in K because
its valuation at the prime r−1 is odd. No polynomial coordinate change
or regularity of this adapter at x=0 is asserted.

The base derivation and its graded decomposition are

    D=E+δ,
    E=2r∂r+3q∂q, δ=q∂r+6r²∂q,
    H=q²−4r³, δH=0, DH=6H.                          (2)

Under the exact field inclusion, H is the polynomial

    H6=9x⁶t²/16+(9x⁴/8+9x²/2+3)t+9x²/16+1/2,
    V(H6)=6H6.                                      (3)

In particular `H6(0,t)=3t+1/2`: the polynomial extends across the
entire exceptional affine line, although r,p do not.

## 2. Two elementary identities controlling every degree

Give r weight two and q weight three. Then E multiplies a homogeneous
polynomial by its weight, while δ raises weight by exactly one when
its image is nonzero. The following statements are uniform:

    ker(δ:C[r,q]→C[r,q])=C[H],
    im δ ∩ C[H]={0}.                                (4)

Proof: every polynomial has a unique expression
`g=A(r,H)+q B(r,H)` with A,B in C[r,H], using `q²=4r³+H`.
Differentiation gives

    δg=q A_r+(4r³+H)B_r+6r²B.

If δg belongs to C[H], uniqueness forces A_r=0. If B is nonzero with
r-degree n≥0 and leading coefficient B_n(H), the remaining expression
has leading r-term `(4n+6)B_n(H)r^(n+2)`. It cannot lie in C[H].
Thus B=0 and δg=0, proving both assertions, without an elliptic-curve
theorem, formal-series assumption, or finite coefficient cutoff.

## 3. All polynomial Darboux factors and rational first integrals

Suppose a nonzero polynomial f satisfies `Df=kf` with polynomial
cofactor k. If k≠0, weighted degrees give
`deg_w(k)+deg_w(f)=deg_w(Df)≤deg_w(f)+1`.
There is no nonconstant polynomial of weight at most one; therefore k is
constant, say λ. This includes the λ=0 case separately when Df=0.

Let f_d be the highest weighted component of an eigenpolynomial
`Df=λf`. The weight d+1 equation says δf_d=0, so by (4)
`f_d=cH^n`, c≠0, d=6n, n≥0. The next equation is

    δf_(d−1)=(λ−d)cH^n.

The second part of (4) forces λ=d. Subtract cH^n from f. Any nonzero
remainder would be an eigenpolynomial of the same λ with smaller top
weight, contradicting the argument just given. Consequently

    Df=λf, f∈C[r,q]\{0}
      ⇔ f=cH^n, λ=6n, c≠0, n≥0.                    (5)

Now let P/Q∈K be a nonzero rational first integral, with coprime
polynomials P,Q. From `(DP)Q=P(DQ)`, coprimality implies
`DP=kP`, `DQ=kQ` for the SAME polynomial k. The preceding argument
makes k constant, and (5) makes P,Q equal-degree powers of H up to
scalars. Their ratio is constant. Hence

    K^D=C.                                          (6)

In fact the same reasoning classifies rational eigenfunctions as
`cH^n`, n∈Z, but only (6) is needed for the pair exclusion.

## 4. Finite extension, x=0, and the polynomial-pair contradiction

Constants cannot grow in this finite algebraic extension. If f∈L and
V(f)=0, differentiate its monic minimal polynomial over K. The derivative
of its coefficients gives a polynomial of smaller degree vanishing at f.
Minimality makes every coefficient D-constant, hence in C by (6).
Thus f is algebraic over the algebraically closed field C and belongs to C:

    L^V=C.                                          (7)

Suppose nonzero rational functions F2,F3 in L satisfy
`V(F2)=2F2`, `V(F3)=3F3`. Their ratio `F2³/F3²` is a nonzero first
integral, so equals a constant a0. Differentiating `F2³=a0 F3²`
and wedging with dF2 gives `dF2∧dF3=0`. Therefore they cannot have
a nonzero Jacobian in (x,t). This applies in particular to polynomial
eigenfunctions of any degree. A zero member cannot give a nonzero Jacobian
either. No existence of a common zero or equilibrium is assumed here.

For the specific shortcut posed by the controller, (3),(7) also prove

    {f∈L:V(f)=6f}=C·H6,
    {f∈C[x,t]:V(f)=6f}=C·H6.                        (8)

Indeed f/H6 is a first integral. These are field identities applied to the
injective embedding C[x,t]⊂L; no polynomial supported only on x=0 can
escape them. We never delete that line and then assume a regular inverse.

An optional stronger corollary is also exact: H6 is irreducible in
C[x,t]. It is primitive as a quadratic in t and has discriminant
`9(x²+1)³`, not a square in C(x). Thus (8) applied to F2³ or F3²
already excludes an individual nonzero polynomial eigenfunction of
weight two or three. The pair contradiction does not require this corollary.

## Review and stopping boundary

The result is an all-degree author proof for this exact field, not bounded
eigenspace evidence or an imported Fisher classification. To promote a
selected sextic exclusion, fresh independent Luna must audit (4)–(7) and
the SAME-source passage to this field in `euler-jumpstart.md`, including
the no-equilibrium cases, quadratic extension and original chart transport.
The earlier quartic proof remains an independently required source result;
no broader chart coverage or W16/JC2 closure follows from this packet alone.

`fisher-eigenfield-check.py` verifies (1)–(3), the inverse adapter,
polynomial decomposition controls, H6 irreducibility inputs, and mutations.
The universal argument is the proof above. Exact input/output hashes and
the uncommitted worktree-patch digest are in `fisher-eigenfield-freeze.json`.
No further eigenfunction search, new worker, host call, Git mutation, or
shared-state edit was performed.
