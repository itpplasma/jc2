# All-pencil canonical periods and integral topology

MODE / RESULT: FALSIFY / precise global topology block with two exact controls.
Consumer: B0_NEW_GLOBAL_INPUT. Worker evidence only; no promotion or independent review.

## Frozen input

Base commit: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Tracked working patch SHA256 (`git diff HEAD --binary`): `fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
This includes the controller's staged changes; no shared state was edited.
Input file SHA256:
- `docs/agent/mathematical-contract.md`: `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`
- `docs/queue/b0.yaml`: `665137fda3d5240cee44a6af85c2c1bd0dc9b972fce44ec6a8fac3fbd77077e1`
- `research/jobs/B0/joint-factor-divisors/residue-cross/astra-ultra-wave-20260926/result.md`: `79ab920943790b5e9f10919d9477f10abc73bf26e8bb6666e816d0bdcde487b4`

TERMINAL CLAIM: For arbitrary P,Q in C[x,y] with J(P,Q)=kappa nonzero,
obtain an inverse obstruction from simultaneous canonical exactness of
all fibers aP+bQ=c, including integral cycles, infinity and omitted sheets.
FIRST GAP: zero canonical periods do not annihilate integral homology,
and no source-polynomial theorem currently converts those periods into
control of the finite omitted boundary.
FALSIFIER: same-source all-direction exactness with nonzero cycles on a
localized rational Keller surface; and one polynomial plane submersion
with exactness on every fiber but atypical infinity.
FORBIDDEN INFERENCES: localization is not A2; area and canonical exactness
are different; zero de Rham class does not mean H1=0; critical points at
infinity remain possible for a polynomial submersion.
CHECK: exact differential identities and complete parameterized fibers.

## 1. Exact full-pencil statement on the original polynomial source

Choose (a,b) nonzero and (u,v) with Delta=av-bu nonzero. Put
f=aP+bQ and g=uP+vQ. Then J(f,g)=kappa Delta, so f has no
critical point anywhere in A2. Every fiber is a smooth affine curve,
possibly disconnected. On every connected component C of every value c,
its globally regular canonical differential is

    eta_f = dx/f_y = -dy/f_x = -dg/(kappa Delta).

The displayed quotients are chart formulas; at least one chart exists
everywhere on the fiber. Hence:

* eta_f is nowhere zero on C, and g:C -> A1 is etale.
* Integral periods vanish for ALL gamma in H1(C,Z), not just vanishing
  cycles or puncture loops: integral_gamma eta_f=0.
* On the complete smooth compactification Cbar every residue of eta_f
  vanishes. This includes retained/missing and finite/infinite target marks.
* Every actual monodromy translate of any integral cycle has the same zero
  period. The period functional is the zero functional, so this imposes no
  constraint on its monodromy representation by itself.

These facts hold simultaneously for all (a,b,c) because every primitive is
an actual linear combination of the same P,Q. Over any locally trivial
base region, the relative de Rham class is the zero section of the full
Gauss-Manin system; taking derivatives or monodromy of that section adds
no information. Atypical infinity values need not be locally trivial.

The primitive g is nonconstant on each component, so its extension
Cbar -> P1 has positive degree d. Let D=Cbar\C; partition D into
D_infty (g-poles) and D_fin (finite g values), retaining ALL points.
For p in D let e_p be the local degree of g. Since g is etale on C,
Riemann-Hurwitz gives the exact same-component balance

    R_fin := sum_(p in D_fin) (e_p-1)
            = d + |D_infty| + 2 genus(Cbar) - 2.

Indeed d=sum_(D_infty)e_p and all ramification is in D. Equivalently,
ord_p(dg)=e_p-1 at finite target points and -e_p-1 at poles.
Exactness does not make R_fin zero; it only forces the differential to be
the derivative of this marked function. Handles can be supported by
ramification at finite omitted points. No properness or tameness was used.
The boundary here is source infinity; its finite-target points are not
identified with omitted primes of the global finite normalizer without a
separate actual-source adapter.

## 2. Same-source ALL-direction integral-topology control

On the one surface U=D(x) in A2, take a fixed alpha in C and

    P=x^2-alpha,
    Q=y/(2x)-1/(2x^3).

Then J(P,Q)=1. Moreover the global area primitive on U is explicit:

    G=-(x^2+alpha)y/(2x)-3/(2x)+alpha/(2x^3),
    dG=P dQ-x dy.

Thus this single pair preserves both the joint area identity and every
complementary canonical identity; it is not assembled from controls.
For b nonzero, the complete fiber f=aP+bQ=c is parameterized by x in C*:

    y=2x(c-a(x^2-alpha))/b + x^(-2).
    eta_f=2x dx/b=d(x^2/b).

Each such fiber is C*, with H1=Z. The circle x=r exp(it) is a generator
and its canonical period is exactly zero for EVERY a,b,c with b nonzero.
Choose g=P as complement: on the compactification P1_x, g has a missing
finite-target ramification point x=0 of degree 2 and one pole x=infinity
of degree 2. Thus d=2, genus=0, |D_infty|=1, R_fin=1, exactly satisfying
the marked balance. The puncture generator remains nonzero.

For b=0 and a nonzero, fibers over c not equal to -a alpha are two
copies of A1; the exceptional fiber is empty. Going around -a alpha
swaps these two components. The map (P,Q) is degree two onto
{P != -alpha}; sheets over P=-alpha are omitted.
For every b nonzero, the f-fibration is actually trivial C* x A1 via
(x,f). Hence the exact all-direction periods coexist even with trivial
monodromy on these nonzero cycles and component-swapping monodromy in
another direction.

LIMIT: Q and G are rational on A2, regular only on U. The full source is
not A2 and P has an omitted value on U. This is a falsifier of period/
monodromy inference after dropping ambient polynomiality, not a Keller
counterexample. Any successful all-pencil producer must use the extension
of both outputs through x=0, not just these simultaneous zero periods.

## 3. Actual A2 one-parameter control: every fiber, no critical point

Take the polynomial f=x+x^2y on A2. Its gradient is
(1+2xy,x^2), which never vanishes. For c nonzero, f=c has x invertible
and is C*, with y=(c-x)/x^2. Its canonical differential is

    eta_f=dx/x^2=-d(1/x).

At c=0 the complete affine fiber is the disjoint union x=0 (A1) and
xy=-1 (C*). On x=0, eta_f=-dy; on xy=-1, eta_f=d y.
Thus EVERY fiber, including EVERY component of the atypical fiber, has a
regular exact canonical differential. The special fiber has the single
regular primitive

    H0=-y-2xy^2;
    J(f,H0)+1=-6y f.

It restricts to -y on x=0 and y on xy=-1. This is genuine regular descent
on the entire special affine fiber, not merely a normalized primitive.
Yet generic H1=Z, the special fiber is disconnected, and 0 is atypical at
infinity. Smoothness on A2 did not supply a proper smooth fibration.

There is NO polynomial mate h with J(f,h)=1. Here is an exact proof.
On D(x), use coordinates (x,c=f), so any polynomial h(x,y) becomes a
Laurent polynomial H(x,c) in C[x,x^(-1),c]. The mate equation becomes

    -x^2 partial_x H=1.

Coefficient comparison in this Laurent polynomial ring gives
H=1/x+A(c), with A in C[c]. Substitution back gives
h=1/x+A(f), impossible in C[x,y]. Constant nonzero Jacobian mates are
excluded by rescaling. Its rational mate 1/x has J(f,1/x)=1.
Consequently the obstruction is simultaneous parameter-regular source
extension, not failure of exactness on a selected or exceptional fiber.

LIMIT: this is one polynomial submersion, not a full polynomial Keller
pair. It directly blocks the implication 'every fiber smooth + every
canonical class exact => no atypical infinity / H1=0', retaining A2.

## 4. First unsupported bridge and surviving suffix

The first unsupported bridge is

    all actual pencil canonical periods vanish
    => all integral cycles disappear OR all finite omitted ramification
       disappears OR every pencil is a proper/tame fibration.

The controls separate its failure from the remaining original-source
condition. The full original polynomial pair satisfies more than either
control; this packet does not refute a theorem explicitly using that full
condition. No positive period pairing exists here: eta_f is exact, and
the holomorphic volume dx wedge dy is not a positive Kahler area form.
Treating its zero thimble integral as a positivity contradiction is invalid.

A valid conditional suffix remains: if an independent original-source
argument bounds the complete R_fin below d+|D_infty|+2g-2 on even one
actual fiber, the exact balance contradicts it. If instead it proves
properness of the full etale map (P,Q):A2 -> A2, the map is a finite
covering of the simply connected target and hence an isomorphism.
Neither producer follows from the zero period functional.

NEXT DISTINCT ACTION: construct a parameter-regular extension obstruction
using both actual polynomial outputs on A2, retaining every infinity
branch. Do not repeat unweighted periods or monodromy of the zero class.
NON-CLAIMS: no inverse theorem, no full-polynomial-pair falsifier, no
classification of actual Keller pencil fibers, no theorem promotion.

Verification: exact SymPy differentiation independently returned J=1,
both coefficients of dG-(P dQ-xdy)=0, J(f,1/x)=1, and
J(f,H0)+1=-6y f. The proofs and explicit complete parameterizations,
not bounded computation, carry the claims.
