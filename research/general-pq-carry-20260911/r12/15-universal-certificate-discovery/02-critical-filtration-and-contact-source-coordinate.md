# Critical filtration, first-escape cancellation, and a universal contact source coordinate

Date: 16 September 2026.
Status: **AUTHOR PROOF; independent review pending.**
Unrestricted H9/H10 and JC2 remain OPEN.

This note replaces the too-strong strict escape conjecture in `01-escape-row-attack.md` by exact statements that survive the known fixed-contact source-face descendants. It consumes the radial adapter identities of R10-03 and the literal-ring contact identities of R10-01. No generic rank, reduced fibre, root separation, or coefficient fraction field is used.

## 1. Exact leading-center filtration from the whole radial chain

Use the complete radial chain of R10-03. Before the first radial adapter write

    x=c+u*t0^rho,   y=t0^-h,

and let the radial adapters be

    u_(i-1)=alpha_i+u_i*t_i^-a_i,
    t_(i-1)=t_i^b_i,

with `a_i,b_i>=1`. Slides do not change coordinates. Put

    B_i=product_(q=1)^i b_q,
    A_0=c, R_0=rho, H_0=h,
    A_i(t)=A_(i-1)(t^b_i)+alpha_i*t^(b_i*R_(i-1)),
    R_i=b_i*R_(i-1)-a_i,
    H_i=b_i*H_(i-1).

R10-03 proves that every selected radial center is nonzero and that every nonconstant exponent of `A_i` is greater than `R_i`.

### Theorem 5 (leading center is inherited from the first radial center)

For every `i>=1`,

    H_i=B_i*h,
    deg A_i=B_i*rho,

and the leading coefficient of `A_i` is the nonzero first radial center `alpha_1`. In particular at terminal contact, with

    B=B_N, L=deg A=B*rho, H=B*h,
    ell=L-R>0,

one has the exact inverse relation

    u=t^-L*(A(t)-c) + z*t^-ell.                       (15)

The Laurent polynomial `U0=t^-L(A-c)` has only nonpositive `t` exponents and has nonzero constant coefficient `alpha_1`.

**Proof.** The formula for `H_i` is immediate. At the first adapter, the only nonconstant term of `A_1` has exponent `b_1*rho` and coefficient `alpha_1!=0`. Suppose `deg A_(i-1)=B_(i-1)rho`. R10-03 gives `deg A_(i-1)>R_(i-1)`, hence after `t -> t^b_i` the inherited leading exponent `b_i B_(i-1)rho` is strictly larger than the new-center exponent `b_i R_(i-1)`. Thus it cannot cancel and remains leading, with the same coefficient. Induction proves the claim. Substituting `t0=t^B` into `x=c+u*t0^rho=A(t)+z*t^R` gives (15). QED.

### Corollary 5.1 (exact weighted transport bound)

Give a terminal monomial `z^q t^k` weight

    wt(z^q t^k)=k+ell*q.

Under the complete coordinate change, every term arising from one initial spectral monomial `u^a t0^j` satisfies

    wt <= B*j.                                         (16)

Equality is obtained precisely from the constant term of `U0` in every non-`z` factor. Consequently the top weighted part of the image of an initial polynomial row is obtained by the literal substitution

    u -> alpha_1 + z*t^-ell

in its initial top `t0` row, followed by `t0^j -> t^(Bj)`.

**Proof.** Expand (15). A term using `q` copies of `z*t^-ell` and `a-q` copies of `U0` has `t` exponent at most `Bj-ell*q`, since all exponents of `U0` are nonpositive. Equality requires the constant term in every selected `U0` factor. QED.

This identifies the global highest weighted terminal face with the original H6 top common-power face. It also explains why strict inequality relative to the *terminal contact* is false in general: old common-power face descendants may survive on the equality line or above the terminal-contact line.

## 2. Additivity of contact excess

Now work only in the terminal contact chart

    F=t^(mD)*(h(z)+sum_(r>=1) f_r(z)t^-r),
    G=t^(nD)*(k(z)+sum_(r>=1) g_r(z)t^-r),

with

    deg h=mE, deg k=nE,
    h0=lc(h), k0=lc(k) prescribed units,
    J(F,G)=C*t^((m+n)D-1), C in A^*.

Let `ell>0` be any positive integer; in the radial application use `ell=deg A-R` from Theorem 5. For a monomial of degree `p` in `f_r` define

    eps_F=ell*(p-mE)-r,

and similarly for a degree-`q` monomial in `g_s`,

    eps_G=ell*(q-nE)-s.                               (17)

The leading monomials of `h,k` have excess zero and their lower monomials have negative excess.

A Jacobian convolution between such two monomials occurs at drop `r+s` and angular degree at most `p+q-1`. Relative to the formal contact degree `(m+n)E-1` its excess is exactly

    ell*(p+q-1-((m+n)E-1))-(r+s)
      =eps_F+eps_G.                                    (18)

Thus the excess filtration is multiplicative/additive for every coefficient of the exact source recurrence. There is no estimate or genericity in (18).

The actual constant source has angular degree zero at drop zero, hence it lies at excess

    -ell*c,   c=(m+n)E-1.                              (19)

All associated-graded source equations at excess strictly greater than `-ell*c` are therefore homogeneous zero equations.

## 3. First nonnegative escape is a common-power tangent

### Theorem 6 (first-escape top relation)

Fix `r>=1`. Assume every positive row with index `<r` has strictly negative excess. Suppose row `r` has a monomial of nonnegative excess in `f_r` or `g_r`. Let `e>=0` be the largest excess in that row.

Then both `f_r` and `g_r` have top monomials of the same excess `e`. There is an integer `delta>=1` such that

    deg f_r=mE+delta,
    deg g_r=nE+delta,
    e=ell*delta-r,                                    (20)

and, writing their leading coefficients `f0,g0`,

    n*k0*f0 = m*h0*g0.                                (21)

Moreover the contribution of row `r` to the same highest-excess coefficient of the global binomial defect

    Delta=G^m-Lambda*F^n,
    Lambda=k0^m/h0^n,

vanishes identically. In particular the row-`r` coefficient of `Delta` has no term of excess `e`.

**Proof.** By (18), every nonlinear source term involving two earlier positive rows has negative excess. At excess `e>=0`, only the current row paired with the leading contact monomial can contribute. If `p=deg f_r`, the coefficient multiplying `k0*f0` is

    nD*p-(mD-r)*nE
      =n*(D*(p-mE)+E*r),                               (22)

which is a nonzero positive integer whenever the `f_r` excess is nonnegative. The analogous coefficient multiplying `h0*g0`, for `q=deg g_r`, is

    (nD-r)*mE-mD*q
      =-m*(D*(q-nE)+E*r).                              (23)

Therefore one side cannot occur at strictly larger excess than the other; otherwise its nonzero top coefficient could not cancel. Equal excess forces `p-mE=q-nE=delta`, giving (20), and the zero source equation reduces to (21).

At this drop the highest possible defect contribution is linear in the current row. Its leading coefficient is

    m*k0^(m-1)*g0 - Lambda*n*h0^(n-1)*f0,

which is zero after substituting (21) and `Lambda=k0^m/h0^n`. Every nonlinear defect term uses earlier negative-excess rows and therefore has negative excess. QED.

**Interpretation.** A first escape is not itself a source-class obstruction. Its highest term is tangent to the common-power orbit and is invisible to the highest corresponding defect grade. This is an exact negative control against attempting to turn the inverse-image escape row alone into a universal H9/H10 contradiction.

The fixed `(m,n)=(3,4)` source sector from R10-07 gives the intended control: its prescribed face is generated by `Q=z^3 t*(1+z t^-5)`. In `Q^3,Q^4`, every forced descendant has `ell=5` and excess zero. At the first descendant, drop `5`, the leading coefficients are `3` and `4`, and (21) reads `4*3=3*4`.

## 4. The terminal contact itself has a universal affine source coordinate

The preceding negative control still leaves a useful exact universal certificate inside the terminal contact coefficients.

Put

    c=(m+n)E-1,
    d=(mn-m-n)E+1=mnE-c.                              (24)

R10-03/R10-01 gives

    Bc(z)=k(z)^m-Lambda*h(z)^n,
    deg Bc=d,
    lc(Bc)=C*k0^(m-1)/(D*h0*c).                       (25)

Set `x=z^-1` and normalize

    Hbar(x)=h(z)/(h0*z^(mE)),
    Kbar(x)=k(z)/(k0*z^(nE)).                          (26)

These are finite unit polynomials in `x` with constant term one. Equation (25) is equivalent to

    Kbar(x)^m-Hbar(x)^n
      = b_c*x^c + O(x^(c+1)),
    b_c=C/(D*h0*k0*c).                                (27)

There are no terms of orders `1,...,c-1`.

For a finite unit series `U(x)=1+sum u_i x^i` and rational exponent `a`, define coefficients `A_r(a;U)` by

    A_0=1,
    r*A_r=sum_(i=1)^r (((a+1)*i-r)*u_i*A_(r-i)),       (28)

with missing `u_i=0`. This is exactly `[x^r]U(x)^a`, by `U(U^a)'=a U'U^a`; only nonzero integers are divided by.

### Theorem 7 (fractional-power source coordinate)

In the literal contact coefficient algebra,

    [x^r] Hbar(x)^(n/m) = [x^r] Kbar(x)^(m/n)
                           = the common-power jet,      for 1<=r<c,

in the precise sense that there is a unique unit series `R(x)` modulo `x^c` with

    Hbar=R^m mod x^c,
    Kbar=R^n mod x^c.                                  (29)

At the first non-common order one has the exact identities

    A_c(n/m;Hbar) = -C/(m*D*h0*k0*c),                  (30)
    A_c(m/n;Kbar) =  C/(n*D*h0*k0*c).                  (31)

Equivalently,

    m*D*h0*k0*c*A_c(n/m;Hbar) = -C,
    n*D*h0*k0*c*A_c(m/n;Kbar) =  C.                    (32)

For the actual radial source convention `C=-H*kappa`, these become literal polynomial identities whose right sides are unit integer multiples of `kappa`.

**Proof.** Let `R=Hbar^(1/m)` as a formal unit series, constructed by (28). From (27),

    (Kbar/R^n)^m = 1+b_c*x^c+O(x^(c+1)).

The unique unit `m`-th root with constant term one gives

    Kbar/R^n = 1+(b_c/m)*x^c+O(x^(c+1)).

Since `c>nE`, the finite polynomial `Kbar` has zero `x^c` coefficient. Therefore

    [x^c]R^n=-b_c/m,

which is (30). The equality modulo `x^c` proves (29). Interchanging `Hbar,Kbar` gives (31). Every operation is the finite recurrence (28), so the proof works over arbitrary commutative Q-algebras and retains nilpotents. No algebraic root is adjoined. QED.

### Why (30)-(32) are useful but not yet exclusion

Equations (30)-(32) are a universal symbolic source-class remainder pattern at arbitrary `m,n,E,D`. They exhibit a finite coefficient functional whose value is exactly a prescribed-unit multiple of `kappa`, and the recurrence (28) is all-depth and division-safe over nonreduced coefficient rings.

They do **not** by themselves prove H9: the terminal contact equations require this affine coefficient to be nonzero rather than forcing it to vanish. A downstream consumer must show that the complete original marks/descent put this coefficient into an ideal whose appropriate power is zero, or construct the corresponding augmented-minor/Fitting identity. R12-10 Theorems 7-8 then convert such a nilpotent/source witness into a literal `kappa`-saturation certificate.

## 5. Consumers and next exact target

- **R12-10 / source-class saturation:** use (28)-(32) as an explicit affine `kappa` source coordinate before applying its nilpotent-separator or aggregate-Fitting consumers.
- **R12-02 / H9:** the excess filtration (17)-(19) is compatible with the complete canonical/direct ideal equality; any marked nilpotence of the first non-common coefficient can be transported without radicalization.
- **R12-03 / H10:** Theorem 6 is a negative control: the first escape top term is not automatically a raw-`T` separator. Theorem 7 is nonlinear and needs an explicit block/chain-map before use in the raw linear system.
- **R12-07 / key descent:** (29) identifies the entire pre-source terminal contact jet as one common-power jet and isolates the first affine failure at exactly `c=(m+n)E-1`.

The next discovery question is now exact: determine whether the complete original source-image/endpoint marks force the scalar in (30) or (31), or a Fitting multiple of it, into a nilpotent ideal uniformly over every actual radial contact record. If yes, R12-10 already supplies the literal saturation mechanism. If not, produce a countercontrol and move to the next coefficient rather than asserting a false separator.
