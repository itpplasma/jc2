# Type I pole exclusion at active gcd two: a moving-chart resonance

13 September 2026. **PROVED HERE at the Type I scope relative to the two
banked source theorems (pole equivalence and the valuation ratio): Astra
one-shot, self-reviewed; controller arithmetic check PASS; independent
Astra-max audit PASS (lane R5, 90 fresh oracle checks, recorded in
`chris-wave-independent-reviews-20260913.md`).** Claim at the stated scope: in the g=2, Delta=2,
Type I family ((alpha,beta)=(1,3)) the retained pole coefficient a of the
effective root R=D^2+Axy^2+Bxy+Cx+a*y+b must vanish, for every even p,q with
p not dividing q. Consequently every Type I model has polynomial chart
transforms and the remaining Type I obstruction is the cusp of the boundary
parametrization, exactly as for the cubic model. Type II is not touched.
Original unrestricted JC2 remains OPEN.

Frozen candidate SHA256 `0432218d97a8d59ca5877caf367170ae61f99e21766fcb3e122e82a14ba20266`. Companion checker:
`check_type_one_pole_exclusion.py` (56 exact symbolic checks).

**Result: AUTHOR PROOF of the Type I polar exclusion.** Under the banked
all-polar source theorem, the complete Jacobian forces `kappa*a^2=0`, hence
`a=0`. The proof for arbitrary even p,q is in “Complete author proof” below.
The two low w rows alone leave a free. Type II and Type I cusps remain OPEN.
This single-run self-review is not an independent audit or project promotion.

Started 2026-09-13 17:38 UTC. Hard deadline: 18:33 UTC (55 minutes).
Repository read-only base: branch `chris`, commit
`b48be233c12c782a7749afa31aa955003c475d46`. The older packet reference
`2aecffc` is not the checked-out base. No repository files may be modified;
no state-changing git command, web access, model invocation or delegation.
All artifacts remain in this scratch directory.

## Frozen initial packet

**MODE:** DISCOVER; then FALSIFY the resulting candidate personally.

**TERMINAL CLAIM:** unrestricted plane JC2 over C, with all four polynomial
inverse identities, remains OPEN. This lane concerns only the actual active
`g=2, Delta=2`, higher-root family described in the MC-1 packet.

**ESTABLISHED (pending source verification):** Type I has
`r=xy^3-cy`, `w=1/y`, `x=cw^2+rw^3`, and
`R=(r+d0)^2+Ac+b+a/w+(Ar+Bc)w+(Br+Cc)w^2+Crw^3`.
Here `c != 0` and every other constant, including zero values, is retained.
The transformed actual pair is monic in `r`, with degrees `p,q`, and
`J_(r,w)(P,Q)=-kappa*w`. If `a != 0`, the pole bounds are
`v_w(P)>=-p/2`, `v_w(Q)>=-q/2`. The precise proof and meaning of those bounds
will be checked. The finite Magnus window has only even active exponents;
no later row or Magnus constant may be dropped.

**FIRST GAP:** exclusion of the Type I polar boundary (`a != 0`), or an
actual polynomial quotient with strict degree loss and separately proved
noninvertibility; Type II remains in scope only if this mechanism transfers.

**FALSIFIER:** Jacobian-zero composition pairs `P=R^6+1`,
`Q=R^9+R^8` and `Q=R^9+R^4`; the rational Keller pair
`P=x^3*y^6-x^2*y^3`, `Q=1/(x*y^2)`; polynomial automorphisms when residual
hypotheses are omitted. A control is compared only against the hypotheses
it actually satisfies.

**FORBIDDEN INFERENCES:** no immersion from root form, no polynomial descent
from function-field coordinates, no target subtraction of the pole, no
cyclic auxiliary invariant promoted to an original-plane polynomial, no
zero-stratum saturation, no deletion of Magnus constants or later tails.

**CHECK:** exact symbolic derivations valid for arbitrary allowed even
`p,q`; a SymPy oracle differentiating the actual displayed functions; a
frozen candidate SHA256 recorded in `report.md`. Finite checks are evidence,
not universal proof.

## Named prediction recorded before computation

For `P=sum_j F_j(r) w^j`, `Q=sum_k G_k(r) w^k`, the `w^-1` and `w^0`
Jacobian rows by themselves leave `a` **free**: they do not force `a=0` or
a nonzero algebraic relation involving only `a,A,B,C,d0` and the retained
Magnus constants. They constrain mixed polar and positive rows instead.
This is a prediction about the two rows, not yet a theorem about the full
actual-pair hypotheses. The first test is to derive the rows without dropping
any term, and then produce or rule out exact hostile local realizations.

## Source audit and exact low rows

The repository source statements have been checked at the frozen base:
`g2-delta2-higher-root-reduction.md` §§4–5 gives the complete Type I root,
monicity in r, and the determinant; `all-polar-window-and-effective-root.md`
§§2–4 supplies the stronger, load-bearing statement that on every algebraic
Puiseux source path above x=0 the poles of P and R coincide and
`R=P^(1/N)+O(1)`, with an appropriate local root, when P has a pole.
Here `N=p/2`. Its full-window estimate also gives `v(Q)=(q/p)v(P)`.
Quantitative pole orders are justified by this stronger pole-equivalence
statement, not by bare integrality alone. No external theorem is imported.

For arbitrary finite Laurent rows (or fixed-index locally finite sums),

    [w^m]J = sum_(j+k=m+1) (k F_j' G_k-j F_j G_k').

Thus the first possible row, for actual pole orders N and M, is

    [w^(-N-M-1)]J = N F_(-N) G_(-M)' - M F_(-N)' G_(-M).

For the actual polar Type I pair the pole-equivalence theorem gives
`F_(-N)=a^N`, `G_(-M)=a^M`, so this row vanishes identically. In particular
it cannot serve as an immersed zero-row base. The requested two rows are

    [w^-1]J = -d/dr sum_j j F_j G_(-j) = 0,
    [w^0]J = sum_j ((1-j)F_j'G_(1-j)-j F_j G_(1-j)') = 0.

The sums retain every polar/positive coupling. The composition controls
satisfy them for arbitrary a and all retained root coefficients, but have
kappa=0; this alone does not settle the full nonzero-determinant question.
The initial prediction therefore remains scoped to these two rows.

## New named prediction — moving chart resonance (before computation)

**Candidate mechanism:** the actual all-polar theorem permits the additional
source rescaling

    r=z/t, w=t^2,
    x=c*t^4+z*t^5, y=t^-2.

If `a!=0`, the normalized functions

    A(t,z)=t^p P(c*t^4+z*t^5,t^-2),
    B(t,z)=t^q Q(c*t^4+z*t^5,t^-2)

are polynomials in t,z, monic in z of degrees p,q, and

    A(0,z)=(z^2+a)^(p/2), B(0,z)=(z^2+a)^(q/2).

This is to be proved using full moving-path pole equivalence, not inferred
from the fixed-r pole bound. Their exact Jacobian equation is

    t J_(t,z)(A,B)-p A B_z+q A_z B = 2*kappa*t^(p+q+3).

Put `T=A^(1/p)` and invert `z=Z(t,T)` at z=infinity. Monicity gives every
coefficient of Z and of `Btilde=B(t,Z(t,T))` in C[t]. The exact equation is

    (t*d_t+T*d_T-q) Btilde
      =-(2*kappa/p)*t^(p+q+3)*T^(1-p)*Z_T.

**Prediction:** at the resonant monomial
`t^(p+q+3)*T^(-p-3)`, the left coefficient is zero. The right coefficient is
`-(3*kappa*a^2)/(4*p)`, since

    Z(0,T)=sqrt(T^2-a)=T-a/(2*T)-a^2/(8*T^3)+...,
    [T^-4]Z_T(0,T)=3*a^2/8.

Consequently the complete actual hypotheses force `a=0`, for every allowed
even p,q, if the source transfer and coefficient-ring claims survive review.
No late row is deleted: the resonance annihilates an arbitrary coefficient
of Btilde at that one monomial. This is a change of mechanism from the two
fixed-w rows to an exact moving-source obstruction.

**Falsification targets before computing:** composition controls must retain
a and give zero obstruction because kappa=0; the rational Keller control
must fail polynomiality/monicity of B in z or the asserted leading model;
regular cusp chart controls must have zero residue rather than be excluded.
A Type II transfer is not claimed: its different leading polynomial may
have a zero resonant coefficient.

## Complete author proof: Type I forces a=0

**Status:** AUTHOR PROOF, self-reviewed in this single run. The repository's
source theorems are used at their recorded proved scopes. No independent
review or project promotion is claimed. The symbolic checks below supplement,
and do not replace, this proof.

**Claim.** Under the actual Type I hypotheses in the packet, with arbitrary
even p,q and actual active g=2, the coefficient a in the full effective root
is zero. In particular a Type I pair in the stated residual family cannot
have the nonzero simple chart pole. No statement about Type II or Type I
cusps is part of this claim.

### 1. A precise moving-source consequence of the banked pole theorem

Write N=p/2 and M=q/2. Suppose a is nonzero, and use the finite source cover

    x=c*t^4+z*t^5,  y=t^-2,
    r=z/t,         w=t^2.

This is a substitution in the ORIGINAL polynomial pair. No assertion that
t or z is an original-plane polynomial is needed. The source determinant is

    J_(t,z)(x,y)=2*t^2.

The full Type I root gives the exact identity

    t^2 R = z^2+a +2*d0*z*t +(d0^2+A*c+b)*t^2
            +A*z*t^3+B*c*t^4+B*z*t^5+C*c*t^6+C*z*t^7.       (1)

All retained constants occur here, without any nonvanishing requirement
except c!=0 and the temporary assumption a!=0.

For each fixed complex z0 with z0^2+a!=0, this is an algebraic Puiseux
source path above x=0: x(t)=t^4(c+z0*t) has order four, since c!=0,
and y(t)=t^-2 is algebraic over x(t). Consequently the proved pole-equivalence
lemma in `all-polar-window-and-effective-root.md`, §§3–4, applies. R has order
-2, so P has order -2N=-p, and its leading coefficient is
`(z0^2+a)^N`. This uses the exact statement

    R=P^(1/N)+O(1)

with an appropriate root on that path. Raising to the integer N removes
any root-choice issue. It is not an exchange of two Laurent expansions.

Before invoking the pole theorem, the original polynomial substitution
already writes P as a FINITE Laurent polynomial in t with coefficients in
C[z]. If it had a nonzero coefficient of t^k for k<-p, that coefficient
would be nonzero for a generic constant z0, contradicting the preceding
path calculation. The coefficient of t^-p must agree with `(z^2+a)^N`
because it agrees at infinitely many z0. Therefore

    mathcalP(t,z):=t^p P(c*t^4+z*t^5,t^-2) is in C[t,z],
    mathcalP(0,z)=(z^2+a)^N.                            (2)

For Q use a valuation of the original two-variable field, as required by
§2 of the same source note. The substitution with z transcendental defines
an injective map `C(x,y) -> C(z)((t))`: y=t^-2 is transcendental, and x has
the independent linear parameter z. Restrict ord_t to C(x,y). This is a
discrete valuation with v(x)=4 and value group Z, since
`r=xy^3-cy=z/t` has valuation -1. Equation (2) gives v(P)=-p. The banked
full-window valuation theorem therefore gives `v(Q)=(q/p)v(P)=-q`.
Since the actual Q substitution is a finite Laurent polynomial with
coefficients in C[z], this proves

    mathcalQ(t,z):=t^q Q(c*t^4+z*t^5,t^-2) is in C[t,z]. (3)

Thus the fixed algebraic paths are used only for the P/R path theorem;
the Q:P valuation theorem is applied on C(x,y) itself. No valuation on a
fixed algebraic curve is confused with a valuation of that function field,
and no theorem over an enlarged constant field is assumed.

The actual pure x-leading edges give monicity with no normalization of a
coefficient field: `[x^p]P=y^(3p)` becomes `z^p*t^-p` in the top z row;
thus mathcalP is monic of z-degree p. Similarly mathcalQ is monic of
z-degree q. This also follows from the already proved monicity in r.

These are the essential new uses of the full moving-path theorem. The
fixed-r estimates `v_w(P)>=-p/2`, `v_w(Q)>=-q/2` by themselves would NOT
justify (2)–(3): a mixed r,w monomial could have a larger rescaled pole.

### 2. Exact normalized determinant, retaining the full pair

The original equation `J_xy(P,Q)=kappa` and the coordinate determinant give

    J_(t,z)(t^-p mathcalP,t^-q mathcalQ)=2*kappa*t^2.

Multiplying out, without a truncation, yields

    t J_(t,z)(mathcalP,mathcalQ)
       -p mathcalP mathcalQ_z+q mathcalP_z mathcalQ
       =2*kappa*t^L,  L=p+q+3.                       (4)

Although not needed below, its t=0 row and monicity show
`mathcalQ(0,z)=(z^2+a)^M`: the zero row says
`p mathcalP_0 mathcalQ_0'=q mathcalP_0' mathcalQ_0`, and the rational-function
quotient with `(z^2+a)^M` has derivative zero and leading coefficient one.
This also justifies the leading polar constants stated in the low-row
calculation: the moving degree bound makes the w^-N and w^-M coefficients
constant in r, and they are a^N and a^M, respectively.

### 3. Formal inverse with coefficients in C[t]

Take the unique monic Laurent root

    T=mathcalP(t,z)^(1/p)=z+O(1) at z=infinity,

and its formal compositional inverse

    z=Z(t,T)=T+z0(t)+sum_(j>=1) zj(t)*T^-j.

Every zj belongs to C[t]. Indeed the monic root and inverse recursions use
only finitely many additions and multiplications of coefficients of
mathcalP for each coefficient, and division by nonzero complex integers.
No polynomial in t is inverted. Composition with the finite polynomial
mathcalQ consequently gives

    Btilde(t,T)=mathcalQ(t,Z(t,T))
              =sum_(j<=q) bj(t)*T^j,   bj(t) in C[t]. (5)

These Laurent series are bounded above in T; multiplication and every
individual coefficient extraction are well defined. Specializing t=0
commutes with these finite coefficient recursions.

Since `mathcalP_z*Z_T=p*T^(p-1)`, the chain rule transforms the COMPLETE
identity (4) into

    (t*partial_t+T*partial_T-q) Btilde
      =-(2*kappa/p)*t^L*T^(1-p)*Z_T.                 (6)

For example, differentiating Btilde at fixed T gives
`Btilde_t=mathcalQ_t-mathcalQ_z*mathcalP_t/mathcalP_z`, and differentiating
at fixed t gives `Btilde_T=mathcalQ_z*Z_T`; these formulas reconstruct every
sign and coefficient in (6).

### 4. A single exact resonance forces a=0

Take the coefficient of `t^L*T^(q-L)` in (6). On the left the coefficient
is exactly

    (L+(q-L)-q)*[t^L]b_(q-L)(t)=0.                  (7)

This holds for the unknown, retained coefficient; it does not assume that
it vanishes. Since `q-L=-p-3`, the corresponding right coefficient is

    -(2*kappa/p)*[T^-4]Z_T(0,T).                    (8)

There are no discarded later rows here. The explicit factor t^L makes
only the t=0 inverse coefficient enter this one coefficient equation.
All of Z and Btilde continue to exist, with every higher row retained.

By (2) and the monic choice of the root,

    T=(z^2+a)^(1/2) at t=0,
    Z(0,T)=(T^2-a)^(1/2)
          =T-a/(2*T)-a^2/(8*T^3)+O(T^-5).

The formal binomial identity is valid with indeterminate a, and gives

    [T^-4]Z_T(0,T)=3*a^2/8.

Equations (7)–(8) therefore give the exact obstruction

    0=-(3*kappa*a^2)/(4*p).                         (9)

We work over C, p is a positive integer, and kappa!=0. Thus a=0,
contradicting the temporary assumption. This proves the claim.

The proof uses neither immersion nor gcd(p,q)>2 once the banked source
hypotheses have supplied (2)–(3). No Magnus coefficient is divided out or
set to zero. Their complete retained window is used through the established
all-polar theorem, which already treats the actual gcd and all zero strata.
No inverse, quotient plane, target-field membership of R, or ordinary degree
reduction has been claimed or used.

### 5. Independent reconstruction as a Laurent-residue obstruction

The same argument can be reconstructed directly in the original r,w chart.
This section is a cross-check, not a second required hypothesis.

For any monic F in C((w))[r] of degree p and polynomial G in that ring,
write its inverse monic root as

    X=F^(1/p), r=Zeta(w,X)=X+rho0(w)+sum_(j>=1) rhoj(w)*X^-j,
    G(w,Zeta(w,X))=sum_j gammaj(w)*X^j.

Each coefficient is in C((w)). If `J_(r,w)(F,G)=-kappa*w`, differentiation
at fixed X gives

    partial_w G(w,Zeta)=-(kappa/p)*w*X^(1-p)*Zeta_X.  (10)

A derivative of a Laurent series has zero w^-1 coefficient. Taking the
X^(-p-3) coefficient of (10) yields

    gamma_(-p-3)'(w)=(3*kappa/p)*w*rho3(w),
    (3*kappa/p)*[w^-2]rho3(w)=0.                    (11)

The rescaling in (2) gives the exact inverse relation

    Z(t,T)=t*Zeta(t^2,T/t),
    [T^-3]Z(t,T)=t^4*rho3(t^2).

Its t=0 value is `-a^2/8`. Consequently
`[w^-2]rho3=-a^2/8`, and (11) gives
`0=-3*kappa*a^2/(8*p)`, the same obstruction (9) after the change w=t^2.
It is the impossibility of a logarithmic antiderivative in C((w)).

For a finite-coordinate check, after depressing F in r, write

    F=r^p+u(w)*r^(p-2)+v(w)*r^(p-3)+s4(w)*r^(p-4)+... .

Direct formal inversion gives

    rho3=(p-3)*u^2/(2*p^2)-s4/p.

The moving initial form fixes `u_(w^-1)=p*a/2` and
`s4_(w^-2)=p*(p-2)*a^2/8`, with no more polar terms of those weighted
orders, so `rho3_(w^-2)=-a^2/8`. The inverse recurrence shows why later
r-coefficients cannot affect this particular coefficient; it does not
set those later coefficients to zero. Depression is unnecessary for the
main proof and makes no claim about the original plane.

## Falsification results and exact scope

### The two requested rows really leave a free at their stated scope

For every N>=2, M>N, a!=0, and kappa!=0, put

    S=r^2+a/w,
    F=S^N+1,
    G=S^M+S^(M-1)-kappa*r*w^(N+2)/(N*a^N).

Direct differentiation gives the FULL identity

    J_(r,w)(F,G)
      =-kappa*w*(1+r^2*w/a)^(N-1)
                    *(1+2*(N+2)*r^2*w/a).           (12)

Thus the w^-1 and w^0 rows vanish, the w^1 coefficient is -kappa, and the
first failed determinant row is

    [w^2]J=-3*kappa*(N+1)*r^2/a.

These are exact infinite controls for the low-row proposal. For example
N=2d, M=3d, d>=2 gives p=4d, q=6d, with `2<gcd(p,q)` and p not dividing q.
They have the monic r-degrees and exact half-degree polar orders. They are
NOT controls satisfying all the packet inputs: the later determinant rows
are nonzero, and the added term is generally rational in original x,y,
not an original polynomial Q with the full source Magnus expansion.
This distinction reconciles the initial low-row prediction with (9).

The low-row freedom extends to every displayed source-root coefficient:
replace S by the full `R=a/w+H(r,w)` from the packet, where H is polynomial,
and keep the same added term. Its determinant is

    -(kappa/a^N)*w*(a+w*H)^(N-1)
        *(a+(N+2)*r*w*H_r-w^2*H_w).

This has no w^-1 or w^0 term and has w^1 coefficient -kappa, with arbitrary
A,B,C,d0,b,c. No algebraic independence theorem for the entire actual
Magnus-coefficient tuple is asserted by this control.

### Required and additional controls

- For the full all-parameter Type I root, `P=R^6+1` and
  `Q=R^9+R^8` or `Q=R^9+R^4` have determinant zero. They retain a and
  pass the root/shape tests; the resonance is zero because kappa=0. The
  new proof does not exclude them. Their known negative modes and later
  tails are not truncated in the differentiation.
- The required rational Keller control has
  `P=x^3*y^6-x^2*y^3`, `Q=1/(x*y^2)`, and `J_xy=1`. In the moving chart
  its second component is `1/(c+z*t)`, which is not polynomial in z over
  C((t)). It cannot supply (3) or the polynomial leading-edge hypothesis.
  Its first component is regular in t and has a different leading model.
- The automorphisms `P=x+y^n`, `Q=y+P^k` retain determinant one. Their
  x-leading edge is not `y^(3p)`, and they do not meet the Type I root and
  normalized initial-form assumptions. No exclusion is inferred.
- The entire cusp family
  `F=r^m+lambda*w`,
  `G=r^(m+1)+lambda*(m+1)/m*r*w`, `m>=2`, has
  `J=-(m+1)/m*lambda^2*w`. Its rescaled initial first component is z^m;
  there is no a!=0 quadratic polar face. It is not excluded.
- Replacing r by `r+e/w` in that cusp family retains the complete
  determinant and polynomial r-dependence, but gives `v_w(F)=-m` when
  e!=0, violating the half-degree pole bound. This infinite meromorphic
  Keller family guards against falsely claiming that all chart poles
  are impossible.

### Type II does not inherit this exclusion

Under `u=z/t`, `v=t^2`, the Type II initial effective root is

    H_II(z)=(z^3-3*c*z)^2-4*c^3.

It has degree six. Solving `H_II(z)=T^6` at infinity gives

    z=T+c/T+0/T^2+0/T^3+...,

so the corresponding `[T^-4]z_T` is zero. This is also the resonance
selected by its actual normalization: p,q are the t-pole orders,
the first normalized component has z-degree 3p, and the source determinant
is 2. The root-coordinate operator is
`t*partial_t+(T/3)*partial_T-q`, with scalar order `L=p+q+1`;
its resonant exponent is `3*(q-L)=-3p-3`, again testing `[T^-4]z_T`.
The leading Type II computation is a checked neutral control, not a claim
that later obstructions vanish or that a Type II pair exists. Type II
remains OPEN; this lane has supplied only the Type I polar exclusion.

## Current verification record

The first run of `check_candidate.py` used SymPy 1.14.0 and returned
`PASS: 51 exact symbolic checks; 0 failures` (exit 0). It differentiates
explicit original polynomials and complete Laurent pairs, reconstructs the
inverse coefficients from the initial polynomials by substitution, tests
the resonance for (p,q)=(8,12),(12,18),(12,20),(20,28), and checks all named
hostile controls. These finite instances do not prove the all-p,q claim;
sections 1–4 above do so by symbolic identities for arbitrary p,q.

The final run additionally checked the exact first failed row and complete
determinant of the low-row control, and retained every source-root coefficient
in that control. It returned `PASS: 56 exact symbolic checks; 0 failures`,
SymPy 1.14.0, exit 0. No further mathematical script changes followed this run.

## Final self-audit of the candidate

**MODE / RESULT:** DISCOVER -> FALSIFY -> REVIEW; AUTHOR PROOF of the Type I
polar exclusion, with no unsupported bridge found relative to the cited
banked source theorem. This is a personal audit, not an independent review.

**Frozen mathematical statement for review:** actual Type I hypotheses of
`g2-delta2-higher-root-reduction.md`, with actual g=2 and arbitrary allowed
even p,q, imply a=0. The first remaining Type I question is the cuspidal
a=0 stratum. All Type II remains outside the new conclusion.

**Critical transfer checked:** the finite moving-source polynomials (2)–(3)
are produced by the banked pole-equivalence theorem and the full-window
Q:P valuation ratio. Bare integrality or a fixed-r pole bound would leave
this step unsupported. That weaker attempted inference is expressly not
used. Fixed complex z0 paths suffice for the P/R leading-form comparison;
Q's bound uses the discrete valuation of C(x,y) induced by the generic z
chart, with value group Z because v(r)=-1. No extension-of-constants version
of either theorem is needed.

**Coefficient and cover audit:** t^2=w is used only as a finite source cover.
No target component is altered. Monicity comes from the actual pure x edges.
The inverse and composed Laurent coefficients belong to C[t] by finite
recursion; the argument does not replace C((w))[r] by C[r]((w)). The resonant
coefficient exists in the complete root-coordinate tail and is annihilated
by its scalar weight, rather than presumed zero. All r and t degree bounds
needed in the proof have been stated where they enter.

**Parameter and quantifier audit:** the proof retains a=0 as the conclusion;
it divides only by the positive integer p and uses the given kappa!=0. All
A,B,C,d0,b zero strata remain in (1). The nonzero c hypothesis is used to
make the generic paths have x-order four. The argument is independent of
a degree cutoff or a bounded sample of p,q. It does not claim algebraic
independence of Magnus constants, source-root target membership, a quotient,
noninvertibility of a new map, or terminal JC2.

**Adversarial checks:** the required composition controls have kappa=0;
the rational Keller control lacks polynomial z-dependence; the automorphism
controls lack the Type I edge and initial form. Actual polynomial cusp
controls and meromorphic translated cusp controls are retained. The exact
infinite low-row family demonstrates the failure of the original two-row
mechanism even with the prescribed first scalar coefficient. The Type II
leading resonance is zero, preventing an unjustified transfer of the result.

**First unsupported inference:** none found in the stated Type I author
proof when the repository's all-polar theorem is accepted at its proved
scope. If that theorem is withheld, the precise missing premise is (2)–(3),
not the resonance calculation; the resonance remains a complete conditional
lemma for any monic polynomial pair satisfying (2)–(4).

**Review handoff:** the controller should independently audit the
moving-path transfer and the monic inverse resonance against the frozen
candidate digest in report.md. No authoritative repository state has been
edited, no integration is attempted, and no historical-priority claim is
made. The branch/base is the actual b48be23 checkout, not the older packet
reference 2aecffc.

## Freeze provenance and concurrent repository activity

The proof base remains `b48be233c12c782a7749afa31aa955003c475d46`, observed
at the start. A final read-only check at 18:01 UTC found the shared branch
externally advanced to `808bb34aadb672705e35091bd6167c4d690655e0`, with a clean
working tree. This run issued no state-changing git command and made no
repository edits. A read-only commit comparison confirmed that
`g2-delta2-higher-root-reduction.md`, `all-polar-window-and-effective-root.md`,
`full-window-left-face-power.md`, and `immersed-source-cyclic-keller-reduction.md`
are unchanged between those commits. The concurrent cusp-note change is an
audit/status and standing-hypothesis clarification; this proof uses only its
elementary row identity and explicitly differentiated controls. No concurrent
result is silently added to the frozen premises.
