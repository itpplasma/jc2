# Quadratic deformations: universal first directions and a second-order obstruction

10 September 2026. Author paper proofs; separate adversarial agent reviews
passed. Not formally verified. Input HC4
`03e8038db38d551139b9be699f29309e23df81f4` and JC2
`52af782547f58309373b468a5a7050e5f35180f7`.

Every Keller pair has nonzero, even generically invertible, quadratic
first-order deformation directions. But the universal constant-shear
construction cannot automatically be integrated: on an explicit plane
automorphism every nonzero such direction fails at second order, including
all permitted corrections. Other polynomial directions remain open.

Let `F=(F1,F2)∈C[x1,x2]²` be an arbitrary Keller pair. Use the row convention

```
J_ia=∂_xa F_i,       j=det J∈C*,
η=(η1,η2)ᵀ,       f0(x,η)=ηᵀF(x).
```

Consider a first variation that remains quadratic in the dual variables:

```
fε=f0+εφ+O(ε²),
φ=ηᵀG(x)η/2+l(x)ᵀη+R(x),                             (1)
```

with `G` symmetric polynomial, `l` a polynomial pair, and `R` polynomial. Put

```
δ_i=Σ_a(J⁻¹)_ai ∂_xa,
C^k=J⁻ᵀ(Hess F_k)J⁻¹.                                 (2)
```

All coefficients in (2) are polynomial because `j` is a unit.

## Exact linearized equations

The normalized derivative of the full Hessian determinant is

```
(1/j²) [∂ε det Hess fε]_(ε=0)
 =2Σ_i δ_i l_i
  +Σ_k η_k [2Σ_i δ_i G_ik−Σ_ij C^k_ij G_ij].            (3)
```

Consequently a determinant that is constant in the source variables to first order requires exactly

```
2Σ_i δ_i G_ik−Σ_ij C^k_ij G_ij=0,       k=1,2,
2Σ_i δ_i l_i∈C.                                        (4)
```

If the prescribed determinant is fixed at `j²`, the last scalar is zero. The base correction `R` is unrestricted at this order and cannot change the equations on `G`.

**Derivation.** In base/dual order, put `A=Σ_kη_k Hess F_k`. Then

```
H0=Hess f0=[[A,Jᵀ],[J,0]],       det H0=j²,
H0⁻¹=[[0,J⁻¹],[J⁻ᵀ,−J⁻ᵀ A J⁻¹]].                     (5)
```

The determinant derivative is `j² tr(H0⁻¹ Hess φ)`. Its two mixed-block contributions are `2Σ_iδ_i(∂η_i φ)`, and its dual-block contribution is `−tr[(Σ_kη_k C^k)G]`. The base-base Hessian of `R`, and indeed the entire base-base block of `Hess φ`, contributes zero because the upper-left block of (5) is zero. Expanding `∂η_i φ=Σ_kG_ikη_k+l_i` proves (3).

## A universal nonzero polynomial solution

For every constant two-by-two matrix `C`, define

```
G_C(x)=J(x)C+CᵀJ(x)ᵀ.                                 (6)
```

With `l=0`, `R=0`, this satisfies (4). It is the exact first variation of the affine shear

```
f0(x+ε Cη,η)
 =ηᵀF(x)+εηᵀJ(x)Cη+O(ε²)
 =f0+εηᵀG_Cη/2+O(ε²).                                  (7)
```

The shear has determinant one as a linear transformation of `(x,η)`. Its full transformed Hessian determinant is therefore exactly `j²` for every `ε`. Differentiating this exact identity proves (4) for (6), with no appeal to a formal inverse of `F`.

There is always a choice making (6) generically invertible. Fix any source point `x0` and take the constant matrix `C=J(x0)⁻¹`. Then `G_C(x0)=2I`, so its determinant is a nonzero polynomial. Thus nonzero, even generically invertible, quadratic-block directions exist universally at first order.

## Exact limitation

The full affine shear (7) need not stay quadratic in `η`. Its second-order term is

```
ε² ηᵀ D²F(x)[Cη,Cη]/2,                                (8)
```

which has dual degree three; later terms can have still higher dual degree. Truncating those terms preserves the determinant identity only to first order unless further equations are proved.

Thus this lemma does not construct an allowed polynomial dual-quadratic deformation. It identifies the first unresolved step: compatibility at second and higher orders after all terms of dual degree greater than two are forbidden. Neither the full shear's exact constant determinant nor the first-order kernel proves that those forbidden terms can be replaced by permitted corrections.

The only inputs are the polynomial Keller equation, the explicit block inverse (5), the determinant derivative, and affine Hessian transport. The calculation is independently derived; no classification or existence theorem is imported.

## The quadratic obstruction that permitted corrections cannot remove

Retain the row convention `J=DF`, the doubled potential `f0=ηᵀF`, its Hessian `H0`, and the linearized operator

```
Lφ=tr(H0⁻¹ Hess φ).
```

Suppose

```
fε=f0+εφ+ε²ψ+O(ε³),
φ=φ2+φ1+φ0,
φ2=ηᵀGη/2,       φ1=lᵀη,       φ0=R,
deg_η ψ≤2.
```

Here all coefficients are polynomial in the original source coordinates. Allow the prescribed Hessian determinant to be any scalar series with constant term `(det J)²`.

Put `M_d=H0⁻¹ Hess φ_d`. The normalized determinant expansion is

```
det Hess fε / det H0
 =1+εLφ
  +ε²[Lψ+((Lφ)²−tr((Σ_d M_d)²))/2]+O(ε³).             (1)
```

First-order compatibility forces `Lφ2=0`, since it is exactly the part of `Lφ` linear in `η`. The degree-two part in `η` of the coefficient of `ε²` is therefore

```
Q_F(G)=−tr(M_2²)/2.                                    (2)
```

It depends only on the first-order quadratic block `G`. In particular neither first-order `l,R` nor ANY allowed second-order correction `ψ` can change (2).

For clarity, this degree assertion can be checked without discarding terms. If `φ_d` is homogeneous of dual degree `d`, the four blocks of `M_d`, in base/dual order, have respective dual degrees

```
[[d−1,d−2],[d,d−1]],
```

with nonexistent negative-degree entries interpreted as zero. Thus `Lφ_d` has degree `d−1`, and `tr(M_d M_e)` has degree `d+e−2`. It follows that `Lψ` has degree at most one, and the only term of dual degree two in the quadratic trace expression comes from `d=e=2`. First-order compatibility removes the corresponding `(Lφ2)²` term. This proves (2), including its independence from every stated correction.

Every permitted deformation with that first-order `G` must satisfy `Q_F(G)=0`. The equation is a necessary second-order condition, not an existence criterion for the whole deformation.

## 2. An exact automorphism on which every nonzero constant-shear direction fails

Take the genuine plane polynomial automorphism

```
t=x+y²,
F(x,y)=(t,y+t²),
F⁻¹(p,q)=(p−(q−p²)²,q−p²),       det DF=1.              (3)
```

Both inverse compositions follow immediately by substitution. In particular any obstruction below concerns the proposed deformation mechanism, not the invertibility of this Keller pair.

For an arbitrary constant matrix

```
C=[[a,b],[c,d]],
```

consider the universally compatible first-order block

```
G_C=JC+CᵀJᵀ.
```

Let the dual variables be `(u,v)` and put

```
r=au+bv,       s=cu+dv.
```

The exact affine-shear family has Taylor expansion

```
f0(x+εr,y+εs,u,v)=f0+εφ2+ε²h2+O(ε³),
φ2=(u,v)JC(u,v)ᵀ,
h2=v(r+2ys)²+(u+2tv)s².                                (4)
```

The last expression follows either by expanding `t` in (3), or by evaluating `ηᵀD²F[Cη,Cη]/2`. Its dual degree is three. The affine shear has determinant one, so its full Hessian determinant is identically one. Comparing its second-order term with (1) gives

```
Q_F(G_C)=−Lh2.                                         (5)
```

Equation (5) computes the obstruction; it does not allow the forbidden cubic term (4) as a repair.

Here the operator in (5) is completely explicit. Define

```
δ1=(1+4yt)∂x−2t∂y,
δ2=−2y∂x+∂y.
```

Then

```
Lh=2δ1(h_u)+2δ2(h_v)
   −2(u+2tv)(∂v−2t∂u)²h−2v h_uu.                      (6)
```

For example, `J⁻¹=[[1+4yt,−2y],[−2t,1]]`, and

```
C^1=2(-2t,1)ᵀ(-2t,1),
C^2=2 diag(1,0)+2t C^1,
```

which give (6) directly from the first-variation formula.

## 3. Four coefficients give the complete obstruction

Apply (6) to (4) and negate. Brackets below mean the coefficient of the exact monomial in `C[x,y,u,v]`, so omitted exponents are zero. The following four coefficient extractions suffice:

```
[x⁴v²] Q_F(G_C)                       =64c²,
[x³v²] (Q_F(G_C)|_(c=0))              =32a²,
[u²]    (Q_F(G_C)|_(a=c=0))           =4d²,
[uv]    (Q_F(G_C)|_(a=c=d=0))         =12b².             (7)
```

These are direct polynomial differentiations. As an additional compact check of the last stage, the full remaining polynomial is

```
Q_F(G_C)|_(a=c=d=0)=12b²v(u+2tv).
```

If (2) vanishes, the first line of (7) gives `c=0`, the second then gives `a=0`, the third gives `d=0`, and the fourth gives `b=0`. Therefore

```
Q_F(G_C)=0  ⇒  C=0.                                    (8)
```

This proves the bounded obstruction: for the actual automorphism (3), NO nonzero constant-shear first-order block extends even through order `ε²` to a constant-Hessian deformation that remains quadratic in the dual variables. Arbitrary first-order changes of the linear and base terms, arbitrary second-order polynomial quadratic corrections, and scalar variation of the prescribed determinant do not repair it, by Section 1.

## 4. Exact replay and scope

The following standalone symbolic replay expands (5) and extracts only the coefficients used in (7). It is supplementary to the displayed determinant and differentiation proof.

```python
import sympy as S
x,y,u,v,a,b,c,d=S.symbols('x y u v a b c d')
t=x+y*y
r,s=a*u+b*v,c*u+d*v
h=v*(r+2*y*s)**2+(u+2*t*v)*s*s
L=(2*(1+4*y*t)*S.diff(h,x,u)-4*t*S.diff(h,y,u)
   -4*y*S.diff(h,x,v)+2*S.diff(h,y,v)
   -2*(u+2*t*v)*(S.diff(h,v,2)-4*t*S.diff(h,u,v)
                                  +4*t*t*S.diff(h,u,2))
   -2*v*S.diff(h,u,2))
Q=S.Poly(S.expand(-L),x,y,u,v)
assert S.expand(Q.coeff_monomial(x**4*v**2)-64*c*c)==0
Q1=S.Poly(Q.as_expr().subs(c,0),x,y,u,v)
assert S.expand(Q1.coeff_monomial(x**3*v**2)-32*a*a)==0
Q2=S.Poly(Q1.as_expr().subs(a,0),x,y,u,v)
assert S.expand(Q2.coeff_monomial(u**2)-4*d*d)==0
Q3=S.Poly(Q2.as_expr().subs(d,0),x,y,u,v)
assert S.expand(Q3.coeff_monomial(u*v)-12*b*b)==0
```

An independent exact matrix calculation also checked `tr(H0⁻¹ Hess φ2)=0` and

```
((tr(H0⁻¹ Hess φ2))²−tr((H0⁻¹ Hess φ2)²))/2+Lh2=0
```

identically in all eight symbols. No numerical sampling, degree cutoff in an unknown polynomial `G`, or failed search is used in (8).

The remaining scope is precise. This does NOT exclude all polynomial first-order matrices `G`; it excludes the entire four-parameter constant-shear kernel (6) of the first-variation calculation above on one actual automorphism. It does not exclude a deformation with another first-order direction, and it does not prove that the general system `Lφ2=0`, `Q_F(G)=0` has only the zero solution. The universal shear construction is therefore retired as an automatic dual-quadratic deformation producer; a different polynomial direction and a proved integration mechanism would be required.

## Review provenance

The first-variation proof was frozen at SHA-256
`77ecae9a585b4571ad5f1ed746700d7d703a526e281b19039c92e943dfd1e0a3`.
The second-order proof was frozen at SHA-256
`875bb5ba7f1162a22aa16c6c22478d465e2cb23dc39e6a87aa1c302511c6b6eb`.
Both passed separate adversarial reviews of the determinant formulas,
allowed correction degrees, exact coefficient argument, and scope.
The controller independently formed the operator from J inverse and the
component Hessians and reproduced all four coefficients. Integration combined
the two proofs and replaced scratch references; no mathematical claim changed.
No external theorem is used beyond the elementary displayed identities.

## Stronger subsequent obstruction for span-seven inputs

The independently reviewed HC4 theorem at
[e3cc55e, nonzero-dual-quadratic-span-six.md](https://github.com/itpplasma/hc4/blob/e3cc55eaa67e947608b81fec3c3847aae1269cba/docs/nonzero-dual-quadratic-span-six.md)
proves that every nonzero dual-quadratic block has varying Hesse span at
most six, including singular blocks and arbitrary polynomial linear terms.
Thus every seven-by-seven coefficient minor vanishes along a polynomial
family whose generic fiber is in that sector. With finitely many source
monomials, those polynomial minors also vanish at the special fiber.

For P=x+y², Q=y+P², the actual automorphism F=(P+Q²,Q) has doubled potential
f0=u(P+Q²)+vQ of span seven. The cited proof exhibits a coefficient minor
4096 and an explicit polynomial inverse. Therefore no bounded-source-degree
polynomial deformation from that input can enter the nonzero-block sector.
This retires that universal deformation route beyond the constant-shear
kernel considered above. It does not assert that every arbitrary polynomial
G fails the infinitesimal equations, or cover unbounded-degree formal series.
Those series cannot be treated as a polynomial family without an additional
algebraization argument. Unrestricted JC2 remains open.
