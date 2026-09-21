# Weighted Jacobian identities reach the same logarithmic obstruction

21 September 2026. AUTHOR DERIVATION / LOCALIZED CONTROL; review required.
Frozen source: `75bb57826125a4f2f0a4ff333660d36b38668f21`.

This is the bounded continuation of reviewed SF and TA. It tests whether
weighted identities for the pointwise Keller Jacobian, combined with the
collar recurrence, annihilate the explicit centered-power class. The direct
calculation does not: its first nonregular weighted trace form is precisely
the logarithmic representative of that class. The argument below locates
the threshold and supplies a constant-Jacobian localized control with every
collar coefficient free. No actual Keller source is excluded.

## 1. Source and exact weighted identity

Retain SF's actual `R=C[P,Q] subset B=C[x,y]`, `J(P,Q)=kappa in C*`, field
extension `L/K` of degree `mu`, finite normalization `S subset B`, and one
missing prime `M`. Its normal index is `a` and its residue degree is `f`;
`f` is not set equal to one. Use the reviewed simple-pole coordinates

    t=1/x,
    y=g(t)+t^(a+1) Z,
    g(t)=sum_(j=2)^a c_j t^j,
    Z=x^(a+1)y-sum_(j=2)^a c_j x^(a+1-j) in S,
    m=min{j:c_j!=0},             2<=m<=a.                    (1)

Here `Z` has nonconstant residue and the missing valuation is the Gauss
valuation on `C(Z)(t)`. Write `Tr` for unnormalized field trace and
`E=Tr/mu`. The source derivation is `delta=partial_x` with `y` fixed.

For every source polynomial `b`, the pointwise Keller equation gives

    partial_U Tr(b P_x)+partial_V Tr(b Q_x)=Tr(b_x).          (2)

Indeed the source polynomial one-form

    lambda_b=kappa b dy=-b Q_x dP+b P_x dQ

satisfies `d lambda_b=b_x dP wedge dQ`. Trace commutes with the lifted
target derivatives, which proves (2). This keeps the actual whole-plane
Keller coframe; it is not an inference from Hamiltonian trace averaging.

For a general generically finite pair with Jacobian `J!=0`, the right side
of (2) would be

    Tr(b_x+b delta(J)/J).

Thus (2) is exactly the weighted divergence identity obtained by applying
TA's volume formula to `b delta`. Vanishing of `E(b delta(J)/J)` for all
`b` recovers `delta(J)=0` by trace nondegeneracy. Once `J=kappa` is imposed,
that recovery contains no additional coefficient equation. The issue is
whether the remaining polynomial-source information can be consumed.

## 2. The first pole occurs at exactly the obstructing weight

For `0<=r<=a-1`, reviewed SF gives `T_r=Tr(x^r) in R`. Choose a polynomial
`H_r(U,V)` with `(H_r)_U=T_r/mu`, and put

    b_r=x^r-T_r/mu,
    beta_r=kappa*x^(r+1)/(r+1)*dy-H_r(P,Q)dQ,
    theta_r=Tr(beta_r).                                    (3)

Then `d beta_r=b_r dP wedge dQ`, and (2) says exactly that `theta_r` is
closed. Its coefficients are

    theta_r=-Tr(x^(r+1) Q_x)/(r+1)*dU
             +(Tr(x^(r+1) P_x)/(r+1)-mu H_r)*dV.            (4)

**Theorem W.** Under these actual-source hypotheses:

1. For `0<=r<=m-2`, (4) is a polynomial closed form and hence polynomial
   exact.
2. For `r=m-1`, both coefficients of (4) have at most a simple pole on the
   complete nonproper curve `D=(d=0)`, and no other finite pole. In fact

       theta_(m-1)=kappa f c_m dlog(d)+dG,   G in R.        (5)

   In particular this form is not regular and not rationally exact.
3. Its connecting class is the reviewed nonzero SF class

       [b_(m-1)]=kappa f c_m eta_D !=0.                     (6)

This is a saturation statement for this weighted calculation, not a new
annihilation theorem.

**Proof of the coefficient bounds.** In the exact collar (1),

    delta(t)=-t^2,
    delta(Z)=sum_(j=2)^a j c_j t^(j-a)+(a+1)t Z.

The second expression has valuation `m-a`. Differentiation in `Z`
preserves the Gauss valuation, and `-t^2 partial_t` raises it by at least
one. Since `P,Q` are integral at `M`,

    v_M(P_x),v_M(Q_x) >= m-a.

Consequently `x^(r+1)P_x` and `x^(r+1)Q_x` have valuation at least
`m-a-r-1`. For `r<=m-2` this is at least `-(a-1)`, so these polynomials
belong to the actual codifferent: at every retained prime they are regular,
and the Keller source is etale. Their traces therefore belong to `R`.

At `r=m-1` the bound is `-a`. Since `v_M(d)=a`, both
`d x^m P_x` and `d x^m Q_x` belong to `S`: they are also regular at every
retained prime, and normality applies. Their traces lie in `R`, proving the
simple-pole bound. This retains arbitrary residue degree `f` and uses the
unique missing prime; no multiple-prime extension is asserted.

**Proof of the class and the sharper formula.** Compare the primitive in
(3) with SF's primitive `-kappa x^r y dx-H_r(P,Q)dQ`. Their difference is

    kappa/(r+1) * d(x^(r+1)y).                             (7)

It is an exact polynomial source differential. Thus their traced forms
represent exactly the same class. Directly, the collar residue of
`kappa x^(r+1)dy/(r+1)` is `kappa c_(r+1)`; differential trace multiplies
this by `f`, not `af`. The target correction in (3) is regular. This gives
the SF class, including (6).

At the first nonzero coefficient, subtract `kappa f c_m dlog(d)` from
`theta_(m-1)`. The difference is closed with zero divisorial residue and
has no finite pole outside `D`. The reviewed rational de Rham calculation
in A0/13 makes it `dG` for some `G in R[1/d]`. If `G` had a pole of order
`q>=1` along `D`, its differential would have a normal pole of order `q+1`,
in characteristic zero. That contradicts the simple-pole bound already
proved. Hence `G in R`, which proves (5). The lower-weight assertion follows
from polynomial de Rham exactness. QED.

Equation (2) supplies closedness at weight `b=x^m/m`. It does not supply
exactness or regularity: (5) displays the remaining logarithmic term.
Using trace nondegeneracy on `delta(J)/J` cannot remove that term, because
the latter function is already identically zero in the derivation above.

## 3. A constant-Jacobian collar control with all coefficients free

The following is a collar extension of the reviewed rational Kummer control
in CA/02 Section 5, item 5. The Kummer mechanism is credited to that input;
the new comparison retains arbitrary SF coefficients and shows where its
trace-kernel conclusion changes after localization.

Choose any `a>=2`, `kappa!=0`, and any nonzero
`g(t)=sum_(j=2)^a c_j t^j`, with first nonzero coefficient at `m`. On the
localized original-coordinate source set

    Bcirc=C[x,x^(-1),y],
    Z=x^(a+1)y-sum_(j=2)^a c_j x^(a+1-j),
    P=x^(-a),                 Q=-kappa Z/a.                (8)

Direct differentiation gives `J(P,Q)=kappa` identically. With `t=1/x`,
the same field has `y=g(t)+t^(a+1)Z`, and the actual finite normalization
is

    S0=C[t,Z],             pi(t,Z)=(t^a,-kappa Z/a).        (9)

This is finite free of degree `a`. Its localized source is `t!=0`, its
unique missing prime is `t=0`, its normal index is `a`, and its residue
degree is ONE. There are no other missing primes and no retained sheets
over `U=0`. The last fact is part of the control, not an actual Keller
source assertion. In particular the entire target line `U=0` is omitted.

Every weighted identity `E(b delta(J)/J)=0` holds, for every polynomial
`b in C[x,y]` and indeed every element of `Bcirc`. All the coefficients
`c_2,...,c_a` remain arbitrary. The full trace for (9) gives, for
`1<=r<=a-1`,

    Tr(x^r)=0,
    Tr(kappa*x^(r+1)/(r+1)*dy)=kappa c_(r+1) dlog(U).       (10)

To verify (10), use `t^a=U`, `Z=-aV/kappa` and trace all `a` Kummer
embeddings. In the `dU` coefficient only the term with `j=r+1` survives;
the `dV` coefficient and the terms containing `Z` have nontrivial Kummer
character. Equivalently `Tr(dt/t)=dU/U`.

Thus even the pointwise Jacobian identity, all its polynomial weighted
trace moments, the entire exact collar recurrence, and this finite
normalization leave the first logarithmic residue nonzero.

They also do not force target descent in this localized category:
`delta(P)=-a t^(a+1)` is not invariant under `t->zeta t`, so it is not in
`K=C(t^a,Z)`. Even when `m=a` and `delta` preserves `S0`, it is not locally
nilpotent there: `delta^j(t)=(-1)^j j! t^(j+1)`. The actual SF implication
from `S subset B` to local nilpotence cannot be applied to this `S0`.

## 4. Why the control does not contradict the actual SF class

The lost premise is explicit: `P=x^(-a)` does not extend across the
original plane's retained line `x=0`. The source is `G_m times A1`, not
`A2`, and `S0` is not a subring of `C[x,y]` because it contains `t=1/x`.
It is therefore not a polynomial Keller counterexample.

There is a second exact way to see the distinction. On `Bcirc`, the
nonzero source cohomology class `dt/t=-dx/x` has trace `dU/U`. Thus the
localized source itself supplies the logarithmic correction missing from
the actual whole-plane source. At `r=m-1`, the regular localized form

    kappa*x^m/m*dy-kappa c_m*dt/t                            (11)

has zero trace and derivative `x^(m-1) dP wedge dQ`.
Its coefficients in the Keller coframe are in the localized trace kernel.
The correction in (11) has a pole at `x=0`; it is not a polynomial source
form on `A2`.

More formally the trace image here is `R[1/U]`.
`H1_dR(Bcirc)=C[dt/t]` maps surjectively to
`H1_dR(R[1/U])=C[dlog U]`, and `H2_dR(Bcirc)=0`. Hence the localized
trace kernel has zero second de Rham cohomology. Applying SF's whole-plane
connecting isomorphism to this source would be invalid. The control has a
nonzero traced logarithmic residue, but does NOT have the nonzero actual
SF kernel class.

## 5. Exact consumer and remaining source step

The consumer is the current post-TA weighted-Jacobian experiment. Theorem W
shows where the direct calculation stops: at the first collar weight it
constructs the already reviewed logarithmic obstruction, with no residue
left uncomputed. The control (8)--(11) falsifies an implication from the
pointwise Jacobian plus local collar and weighted-trace data alone to
`c_m=0` or target descent. It does not falsify a theorem using the full
polynomial extension of `P,Q` across every retained divisor.

The remaining implication is therefore still a global one: use that exact
extension, on the same plane source and normalizer, to contradict (5) or
construct a polynomial trace-zero primitive. More multiplier powers or
trace-pairing nondegeneracy applied only to `delta(J)/J` do not provide that
step. No assertion is made that every possible use of the Keller equation
is exhausted.

No source class is excluded, and no target descent, trace regularity,
universal coverage, or JC2 theorem is claimed. No new literature theorem is
imported. Novelty of the explicit threshold comparison is unresolved.
