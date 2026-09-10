# Zero-weight boundary alignment when the component powers are coprime

10 September 2026. Author proof, independent review pending. This is separate from the frozen outer-face theorem. It includes a direct zero-weight completion argument; the positive-weight theorem is not silently extended to weight zero. No unrestricted JC2 claim.

## 1. Statement

Assume a,b,p,q are positive integers, gcd(a,b)=gcd(p,q)=1, a≠b, and a polynomial Keller pair has monic ordinary top forms

 Ptop=x^(ap)y^(bp),            Qtop=x^(aq)y^(bq).

The outer-face theorem gives support inside the respective southwest rectangles. Then there are constants r_x,r_y such that the simultaneous source translation x→x+r_x, y→y+r_y puts the pair in the form

 P=x^(ap)y^(bp)+Σ_(0<=i<ap,0<=j<bp) p_ij x^i y^j,
 Q=x^(aq)y^(bq)+Σ_(0<=i<aq,0<=j<bq) q_ij x^i y^j.             (1)

Thus both outermost horizontal and vertical boundary rows are removed except their common northeast corner. This does not claim that the strictly interior remainders themselves form a Keller pair.

## 2. Highest-y rows share a polynomial root

Let U(x)=[y^(bp)]P and V(x)=[y^(bq)]Q. Their degrees are ap and aq and their leading coefficients are one. The coefficient of y^(b(p+q)−1) in [P,Q]=c≠0 is zero, giving

 qU'V−pUV'=0.

Since gcd(p,q)=1, factor valuations show that U=h^p and V=h^q for one monic polynomial h of degree a. Let H=h(x)y^b. It is primitive: any common divisor of its factor multiplicities divides both deg h=a and b, hence is one.

## 3. Direct zero-weight rational slice

Use y-degree as weight, with coefficient field C(x). The bracket remains the FULL x,y bracket; x derivatives of coefficient functions are retained. In particular its constants are not arbitrarily enlarged to C(x).

For a rational homogeneous function R=f(x)y^r satisfying [R,H]=0, the equation is

 b f' h−r f h'=0.

Equivalently f^b/h^r is a complex constant. Since the gcd of b and all root multiplicities of h is one, valuations imply b|r, and therefore R=γH^(r/b) with γ∈C*. This is the needed centralizer statement, including all resonant and negative degrees.

In C(x)((y^-1)) define T=H(1+(Q−H^q)/H^q)^(1/q). Then T^q=Q and [T,Q]=0. Starting from P, subtract the leading centralizer term γT^k whenever the current remainder has y-degree r>1−bq. Each step strictly lowers an integer y-degree and preserves bracket c with Q. The process is finite and must end at degree exactly 1−bq, because lower degree could not produce a constant bracket. For its leading term R_(1−bq), set S=R_(1−bq)H^q. Then S=A(x)y with A∈C(x), and

 [S,H]=(c/q)H,

or explicitly

 bA'−A h'/h=λ,                    λ=c/q≠0.                    (2)

If A has a pole at x=r of order k<0 and h has multiplicity e>=0 there, the leading pole term on the left has nonzero factor bk−e and order k−1. This cannot equal a constant. Thus A is polynomial. This proof treats weight zero directly and requires no finiteness of the C-vector spaces of fixed y-degree.

## 4. Equation (2) forces h to be a pure shifted power

Let ℓ=deg A. At infinity the leading term of the left side of (2), unless its coefficient cancels, is (bℓ−a)A_lead x^(ℓ−1).

If b>=2, coprimality of a,b makes bℓ=a impossible. Hence ℓ<=1. Degree zero cannot produce the nonzero constant λ, so ℓ=1. At every root of h, absence of poles in A h'/h forces A to vanish. Thus h has only one distinct root, and h=(x−r_x)^a.

If b=1, the only possible degree ℓ>1 is ℓ=a. In that case subtract a suitable constant multiple of h from A. This preserves (2), because h'−h h'/h=0, and reduces its degree below a. Applying the same infinity argument now forces degree one. Again every root of h is a root of this linear polynomial, so h=(x−r_x)^a. The resonant homogeneous solution is therefore explicitly removed, not discarded.

Consequently

 U=(x−r_x)^(ap),                V=(x−r_x)^(aq).

The symmetric argument with x-degree gives highest-x rows (y−r_y)^(bp) and (y−r_y)^(bq). Translation in x preserves the highest-x coefficient polynomial in y; translation in y preserves the highest-y coefficient polynomial in x. Thus the two translations simultaneously give (1), without reintroducing a removed boundary row.

The translations can be read directly from original coefficients:

 r_x=−[x^(ap−1)y^(bp)]P/(ap),
 r_y=−[x^(ap)y^(bp−1)]P/(bp).

These are polynomial coefficient functions over Q, involving only fixed integer denominators. Pointwise boundary conclusions therefore yield corresponding radical consequences in the original fixed-leading-form coefficient ideal. No stronger statement about nilpotents or ordinary ideal membership is asserted.

## 5. Exact scope and the noncoprime-power resonance

The argument needs gcd(p,q)=1 at the root-extraction step. If p=d p0 and q=d q0 with d>1, the highest-y rows instead have a common root h0 of degree ad and y factor y^(bd), before primitive extraction. The ratio of its x-degree to y-degree remains a/b, but the two individual numbers need not be coprime. The reduction in Section 4 can then fail.

A concrete algebraic control is

 h0=(x−1)(x+1)^3,       b0=2,       A=x²−1.

Then H0=h0 y² is primitive and

 2A'−A h0'/h0=2≠0.

Thus this zero-weight eigenform has two distinct x-roots and satisfies the exact polynomial-slice equation. For example its boundary powers H0²,H0³ have ordinary top monomials (x²y)^4,(x²y)^6. This is a control for the boundary argument only, not an actual Keller pair. It shows that the zero-weight eigenform equation alone does not justify extending the pure-shift conclusion to noncoprime component powers.

Even under the coprime hypothesis, (1) leaves the full strictly interior coefficients. Applying the theorem to P−H^p,Q−H^q would lose the constant-Jacobian hypothesis because of the mixed brackets. No all-degree interior cancellation or r_D nilpotence follows from the boundary alignment alone.
