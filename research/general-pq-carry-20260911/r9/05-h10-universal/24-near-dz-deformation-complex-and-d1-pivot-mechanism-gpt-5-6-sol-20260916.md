# R9-05: the source-free deformation complex of a near-Davenport--Zannier pair

16 September 2026. GPT-5.6 Sol. **AUTHOR PROOF.** The D1 application identifies the local pivot mechanism but does not yet prove the full global `Res_j` condition.

Branch: `worker/r9-05-h10-universal-20260915`.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.

## 1. General weighted principal pair

Let

    f,g in C[z],
    deg f=m, deg g=n,
    1<m<n,
    W(z)=m*f*g'-n*f'*g !=0.                              (1)

Fix a positive integer `D` and form the weighted leading pair

    F0=f(z)*sigma^(mD),
    G0=g(z)*sigma^(nD).                                   (2)

Its Jacobian is

    J(F0,G0)=D*W(z)*sigma^((m+n)D-1).                    (3)

Put

    T=(m+n)D.                                              (4)

At radial drop `r>=1` consider

    delta F=a(z)*sigma^(mD-r),
    delta G=b(z)*sigma^(nD-r).                            (5)

The source-free linearized coefficient is

    L_r(a,b)
      = nD*g*a'-(mD-r)*g'*a
        +(nD-r)*f'*b-mD*f*b'.                            (6)

This is the same operator as note 18, but the determinant W is now an arbitrary nonzero polynomial rather than a scalar.

## 2. Closed one-form and rational classification

Define

    alpha_r
      =sigma^(T-r)*(a*g'-b*f') dz
       +D*sigma^(T-r-1)*(n*a*g-m*b*f) d sigma.            (7)

Direct differentiation gives

    d alpha_r=-L_r(a,b)*sigma^(T-r-1) dz wedge d sigma.   (8)

For `r!=T`, closedness gives a rational primitive

    H=sigma^(T-r)*q(z),                                   (9)

with

    q'=a*g'-b*f',
    ((T-r)/D)*q=n*a*g-m*b*f.                             (10)

Solving the two-by-two system using determinant `-W` gives

    a = ( ((T-r)/D)*f'*q - m*f*q' )/W,
    b = ( ((T-r)/D)*g'*q - n*g*q' )/W.                   (11)

Conversely every rational q for which (11) is polynomial gives a polynomial source-free deformation.

At `r=T`, the closed Laurent form is

    alpha_T=dq+c*d sigma/sigma,                            (12)

and

    a=(-m*f*q'+(c/D)*f')/W,
    b=(-n*g*q'+(c/D)*g')/W.                              (13)

Thus all local deformation freedom is one rational Hamiltonian plus the single Laurent flux at r=T. No generic root or squarefree assumption is used in the rational classification.

## 3. Polynomiality is a finite divisibility condition

For `r!=T` put

    A_r=(T-r)/D.                                          (14)

A polynomial q gives a polynomial pair `(a,b)` iff

    W | A_r*f'*q-m*f*q',
    W | A_r*g'*q-n*g*q'.                                 (15)

Suppose `beta` is a simple root of W with `f(beta)g(beta)!=0`. Since W(beta)=0,

    m*g'(beta)/g(beta)=n*f'(beta)/f(beta).                (16)

Therefore the two conditions in (15) are equivalent at beta to the single first-order jet condition

    m*f(beta)*q'(beta)=A_r*f'(beta)*q(beta).              (17)

For squarefree W coprime to fg, the entire polynomial kernel is therefore cut out by exactly `deg W` independent-or-dependent linear jet equations (17), one per source-critical point. There is no denominator involving a root separation after the equations are imposed.

At `r=T`, the exact part has conditions

    W | f*q',  W | g*q',                                 (18)

and when W is squarefree/coprime to fg this is simply `W|q'`; the additional scalar c supplies the unique flux class.

## 4. The D1 equality family

Now take

    m=2j+1,
    n=3j+1,
    j>=2.                                                  (19)

Normalize the tied principal polynomial of the reviewed equality family by its nonzero leading scale:

    f(z)=z*p(z^j),
    p(y)=y^2+y+x,                                         (20)

and let

    g(z)=z*q_3(z^j)                                       (21)

be the polynomial part of `f^(n/m)`.

Write `nu=n/m`. Expanding

    (1+u+x*u^2)^nu=sum a_k u^k                           (22)

at infinity gives

    q_3(y)=y^3+nu*y^2
       +(nu*x+binom(nu,2))*y
       +(2*binom(nu,2)*x+binom(nu,3)).                    (23)

The coefficient

    a_4=binom(nu,2)*x^2+3*binom(nu,3)*x+binom(nu,4)       (24)

is exactly the reviewed equality polynomial `c_4(nu;1,x)`.

If a_4=0, then note 22's gap/source theorem gives `deg W=1`. The cyclic form (20)--(21) makes W transform by character one under `z->zeta*z`, `zeta^j=1`; hence necessarily

    W(z)=c*z, c!=0.                                       (25)

The two roots of (24) are explicitly

    x_+/- = [j+1 +/- sqrt((j+1)/3)]/[2(2j+1)].           (26)

They are nonzero. Consequently p(0)=x and the constant term of q_3 is nonzero (otherwise f and g would have a common-root multiplicity making W vanish to order at least two, contradicting (25)). Thus both f and g have a simple common factor z and no further W-root.

## 5. Universal local pivot mechanism on D1

Because W=c z, formulas (11) have only one possible denominator.

For `r!=T`, evaluate the numerator of a at z=0. Since

    f=z*f1, f1(0)=x!=0,

it is

    A_r*f'(0)*q(0).                                      (27)

If `A_r!=0`, polynomiality forces

    q(0)=0.                                                (28)

The b numerator gives the same condition because g has a simple z factor. Once q=z*q1, both numerators in (11) are automatically divisible by z. Hence

**Theorem 1 (D1 nonresonant deformation kernel).** At every row with

    r!=T and r such that A_r!=0,

all polynomial source-free deformations are given by (11) with

    q in z*C[z].                                          (29)

There is no additional root-dependent pivot condition.

At r=T, the exact numerators in (13) already contain f or g and are divisible by z for arbitrary polynomial q; the flux term proportional to `(f',g')` is also polynomial after division by z because f'(0),g'(0) are nonzero only if c is chosen compatibly with the common flux equation. This is the unique Laurent/cohomological resonance.

The apparent all-j local pivot coefficients in the historical equality elimination are therefore coordinate expressions of these elementary facts plus target/source gauge directions. Any genuinely new obstruction must come from the finite Laurent/polynomial descent constraints, not from a hidden zero of the local source-free operator at one of the two roots (26).

## 6. Relation to `(Piv_j)`

The reviewed equality note reports one expected rank loss at the degree corresponding to lawful constant translation of F and otherwise found nonzero pivots for j=2,3. Formula (29) explains why no root-dependent local rank loss is available: outside the explicit coordinate/target resonances, the source-free deformation space has the fixed codimension-one condition q(0)=0.

To convert this into a formal proof of the exact historical `(Piv_j)` statement one still has to match its graded coordinate list `(d_{i,p},c_k,H,alpha,a_i)` to a basis of:

- Hamiltonians q in z*C[z];
- source-coordinate changes;
- target translations/compositions;
- the single r=T flux.

That basis matching is finite triangular bookkeeping, but it is not written here and is not silently claimed. The important mathematical uncertainty is removed: the local operator itself has no unexplained j-dependent determinant.

## 7. What remains: `(Res_j)` is global descent

After quotienting by the local deformation/gauge directions, the remaining historical residue forms enforce that the formal deformation actually belongs to the original polynomial source image and satisfies the other endpoint. Note 20 already proves that local near-DZ pairs exist, so this is necessarily where the contradiction must live.

Thus the exact next target is no longer 'prove mysterious pivots nonzero'; it is:

> identify the historical free modes after `(Piv_j)` with the finite quotient of global marked descent modulo the Hamiltonian/gauge image, and prove the affine source row is zero on that quotient.

This is the `Res_j` content in coordinate-free form and is compatible with the complete raw adjoint/mark matrix of R10-09.

## 8. Persistence decision

**FOLLOW THROUGH to the marked quotient.** The all-j local deformation complex is solved. Next match the remaining j free modes to original-source coefficient characters and use the exact source rectangle/opposite endpoint to kill the quotient, instead of computing larger fixed-j resultants.