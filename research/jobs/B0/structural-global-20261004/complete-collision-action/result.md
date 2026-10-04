# Complete collision-action rigidity, and why a selected-component repair is insufficient

2026-10-04. AUTHOR PROOFS; independent mathematical reconstruction NOT RUN.
Read base: `a901a81cfc83096ae664dd82f368c7711d40d4ff`.
Consumer: `B0_NEW_GLOBAL_INPUT`. Unrestricted JC2 remains OPEN.
No canonical theorem/review gate is accepted by this packet.

## 0. What was actually obtained

1. An all-degree theorem: for an additively separated first component
   `P=f(t)+p(s)`, a finite birational, everywhere-unramified source projection
   with generically transverse double singularities cannot have nontrivial
   conductor gluing if its COMPLETE actual action satisfies the nonzero Keller
   secant law. The proof treats arbitrary polynomial p, f, Q, every collision
   component and all polynomial degrees. It is not a finite coefficient scan.
2. A finite, everywhere-unramified nodal polynomial-plane control that matches
   BOTH `j=1` and the ACTUAL `P dQ` action law on the entire conductor component
   of the previous packet. Its additional conductor components cannot be
   discarded: an explicit nonzero action defect occurs on them.
3. A polynomial AUTOMORPHISM control showing exactly why the constant-pair
   differentiation used in the theorem does not transfer to arbitrary P.

The new theorem does not give a new unrestricted Keller-source exclusion. In
its separated-P scope, the Keller conclusion already follows from an elementary
critical-point argument, recorded below. What is proved under weaker hypotheses
is rigidity of the FULL action, not just of a prescribed symplectic primitive.
No general-source reduction to that scope is available here. Neither this
packet nor its exact checks is a completed proof of JC2.

## 1. Definitions and the actual action identity

Work over C. Let `S=C[t,s]`, `P,Q in S`, `B=C[t,P,Q] subset S`, and

    j=P_t Q_s-P_s Q_t.

Choose polynomial antiderivatives in s,

    A_s=P Q_s,   K_s=j.

On the off-diagonal same-t, same-image pair scheme, with endpoints s1,s2,
put `a=A(t,s2)-A(t,s1)` and `ell=s2-s1`. Direct differentiation gives

    da=(K(t,s2)-K(t,s1)) dt.                         (1.1)

Indeed `(A_t-P Q_t)_s=j`, so `dA=P dQ+(K+h(t))dt`. Subtract at the paired
points; both target functions, their differentials, and h(t) cancel as needed.
The actual action does not depend on the integration constant in A.

The **complete action law** for a specified constant kappa != 0 is

    da=kappa ell dt                                 (1.2)

on the normalization of EVERY one-dimensional off-diagonal component. It is
not the existence of some unrelated function with this differential. On an
actual Keller pair, (1.2) follows from (1.1), with `K=kappa s`.

This identity was already constructed in `docs/exact-chord-potential.md` and
in the preceding height/residue packet. It is not claimed as a new primitive.

## 2. A polynomial composition lemma

Let p be a nonconstant polynomial, and let E be an irreducible off-diagonal
component of `p(v)=p(u)`, with function field k_E. Both u and v are
nonconstant. For q in C[s], write `Delta_E q=q(v)-q(u)` in k_E, and choose
`I_p(q)` with derivative `p' q`.

**Lemma 2.1.** If `Delta_E q=0`, then `Delta_E I_p(q)=0`.

Proof. By polynomial Luroth, `C(p,q)=C(h)` for a polynomial h, and
`p=p0(h)`, `q=q0(h)` for polynomials p0,q0. Equality of p and q at the
generic paired points implies equality of h there: express h rationally in
p,q in the common field and restrict away from its denominator. Choose a
polynomial R with `R'=p0' q0`. Then `I_p(q)=R(h)+constant`, proving the
claim. The case of a constant q is included. QED.

For clarity, the polynomial version of Luroth uses the unique pole of the
nonconstant polynomial p in C(s). The place below s=infinity is the only
possible pole of p on the intermediate rational curve; it has no finite
preimage. Choose its rational parameter h to have its sole pole at that place.
Then h, p0 and q0 have no finite poles, so they are polynomials. This imports
classical Luroth, not an unproved polynomial moment-vanishing theorem.

**Lemma 2.2.** For any polynomial q and kappa != 0,

    Delta_E (I_p(q)+kappa s) != 0.                  (2.1)

Proof. If it were zero, p and `I_p(q)+kappa s` would have a common polynomial
right factor h of degree greater than one, with `h(u)=h(v)` on E. Its
nonconstant derivative h' would divide both `p'` and `p' q+kappa`. These
polynomials are relatively prime, since subtracting q times the first from
the second gives kappa. Contradiction. QED.

The restriction to an entire irreducible pair component matters. Equality at
one isolated pair does not establish a common polynomial right factor.

## 3. Complete-action rigidity for a fixed first-output pair cover

**Theorem 3.1.** Let

    P(t,s)=f(t)+p(s),   deg p>=1,

with f,p,Q arbitrary complex polynomials. Suppose the finite map

    nu:A2_(t,s) -> Spec C[t,P,Q]

is birational and unramified at EVERY source point, and its nonnormal
codimension-one points are ordinary transverse double identifications.
If the complete actual action law (1.2) holds for a nonzero constant kappa,
then

    C[t,P,Q]=C[t,s].                                (3.1)

No condition `j=kappa` is assumed in this theorem. Its conclusion concerns
the primitive projection B, not invertibility of the target map (P,Q).

### 3.1 Finiteness, the pair components, and the t-constant issue

Finiteness follows already from the leading coefficient of p: s satisfies
the monic equation obtained from `p(s)=P-f(t)`. The birational assumption
makes S the normalization of B. B is a dimension-two hypersurface domain,
so it satisfies S2. The case deg p=1 has B=S immediately; assume deg p>=2.

Because nu is unramified, at every fixed t=c the derivatives
`p'(s), Q_s(c,s)` have no common zero. Polynomial Luroth implies
`C(p(s),Q(c,s))=C(s)`: otherwise a common polynomial right factor of degree
at least two would contribute a common zero of its derivative. The finite
map of that source line to its image is therefore birational.

It follows that there is NO one-dimensional off-diagonal collision component
on which t is constant. Such a component would give a positive-dimensional
pair relation for a finite birational map of integral curves. Consequently dt
is nonzero in the function field of every collision curve, although it can
vanish at individual ramification points. This justifies using (1.2) at the
generic points below. One must not silently divide by dt on an arbitrary
vertical component without this argument.

Let E_i be the finitely many irreducible components of the reduced curve

    (p(v)-p(u))/(v-u)=0.

Localize away from u=v. Each E_i is fixed as t varies. In its function field
k_i define polynomials in the INDEPENDENT variable t,

    D_i(t)=Q(t,v)-Q(t,u),
    L_i(t)=L(t,v)-L(t,u),   L_s=p'(s) Q(t,s).

D_i is not the zero polynomial: otherwise an off-diagonal pair surface
would exist for nu, contradicting its birationality.

By Lemma 2.1, coefficient cancellation in D_i entails the same cancellation
in L_i. Thus

    deg_t L_i <= deg_t D_i,                         (3.2)

with the zero-polynomial convention when needed.

### 3.2 Transverse double gluing makes the collision polynomial squarefree

At the generic points of E_i, both p'(u) and p'(v) are nonzero. In the
coordinates (t,P), the two normalization sheets of nu are graphs of their
Q-values. Their intersection equation is D_i=0. A repeated factor of D_i
in k_i[t] would make this intersection nonreduced at its generic point,
contrary to the transverse-node hypothesis. Therefore D_i is squarefree.
The argument does not require every finite singular point of B to be a node.

### 3.3 Strict degree lowering and the nonzero remainder

One may choose `K=f'(t)Q-L_t`, since its s derivative is j. At a collision,

    Delta K=-partial_t L_i.

Using (1.1), (1.2), and the absence of t-constant components gives

    D_i divides R_i:=partial_t L_i+kappa(v-u)
        in k_i[t].                                 (3.3)

For `m=deg_t D_i>=1`, (3.2) implies `deg_t R_i<=m-1` if R_i is nonzero.
It is essential to rule out R_i=0, rather than treating zero as a forbidden
lower-degree polynomial.

Write `Q=sum q_r(s)t^r`. If R_i=0, its constant coefficient says

    Delta_Ei I_p(q_1)+kappa(v-u)=0,

contradicting Lemma 2.2 (take q_1=0 if it is absent). Thus R_i is NONZERO.
Equation (3.3) is now impossible for m>=1. We conclude

    deg_t D_i=0 for every i.                        (3.4)

This eliminates all moving generic pair components in one argument, with
no bound on deg p, deg f, deg Q or the number of pair components.

### 3.4 The remaining fixed-pair components also disappear

By (3.4), every q_r with r>=1 has equal values on ALL generic p-fibres.
Therefore `q_r in C(p) intersect C[s]=C[p]`. We can write

    Q(t,s)=q_0(s)+R(t,p(s)).                         (3.5)

For any actual pair with p(u)=p(v) and Q(t,u)=Q(t,v), also q_0(u)=q_0(v).
The contributions from `R_t(t,p)` to `L_t` have polynomial primitives in p,
so `Delta L_t=0`, and `Delta K=f' Delta Q=0`. Thus (1.1) gives da=0.
A nonempty collision curve would instead require
`da=kappa(v-u)dt !=0` at its generic point. Contradiction.

Finally, if B were nonnormal, its S2 property and the normality criterion
would give a nonnormal codimension-one locus, hence one of the double
collision curves just excluded. Thus B is normal and its finite birational
normalization S equals B. This also excludes an attempted isolated-point
escape from the argument. QED.

### 3.5 Exact scope of the theorem

This is an all-degree normality theorem under the stated complete-action and
projection hypotheses. It does not prove an unrestricted JC2 case that was
previously unavailable. If an actual Keller first component already has the
separated form f(t)+p(s), f' and p' cannot both be nonconstant: roots of both
would give a critical point of P. At least one nonconstant summand is linear,
so P is a coordinate, and the constant Jacobian integrates directly to an
inverse. That simpler observation must not be disguised as new JC2 progress.

A generic source-coordinate nodalization does NOT put an arbitrary P in the
separated form. No such source-preserving adapter is proved here.

### 3.6 A direct all-degree quadratic certificate

For P=t+s^2, write the even/odd decomposition
`Q=E(t,u)+s C(t,u)`, u=s^2. Then
`B=C[t,u] direct-sum s C C[t,u]`, and its conductor is C S. The even
part E changes neither the pairing s <-> -s nor the mean Jacobian below.
Everywhere-unramified normalization forces C(t,0) to be a nonzero constant.
For `C=sum_b c_b(t)u^b`, direct polynomial integration gives

    M=(K(t,s)-K(t,-s))/(2s)
       =C-2u sum_b c_b'(t)u^b/(2b+3).              (3.6)

Under reduced nodal gluing and the complete kappa-action law, C must divide

    kappa+2u sum_b c_b'(t)u^b/(2b+3).               (3.7)

This polynomial is nonzero because its u=0 value is kappa. If deg_t C>=1,
its t-degree is strictly smaller than deg_t C, impossible. If deg_t C=0,
(3.7) is just kappa, so C is a unit. This directly proves that NO polynomial
repair in this entire quadratic-projection family can preserve nontrivial
complete gluing and satisfy the full action law. It is not restricted to the
particular coefficients of the next control.

## 4. A genuine polynomial control repairs the old component's actual action

Use u=s^2 and define

    delta=u^2+t u-1,
    R=11+65t u+175t^2 u^2+105t^3 u,
    h=4-3 delta R,
    c=delta h/8,
    P=t+s^2,   Q=s c(t,s^2).                        (4.1)

Unlike the preceding packet's simpler Q=s delta/2, this control has the exact
Keller action on the WHOLE inherited curve delta=0, not merely an unrelated
primitive with the right differential. It is nevertheless not Keller.

### 4.1 Full finite normalization and conductor, without discarding components

Put T0=C[t,u]. Directly,

    S=T0 direct-sum s T0,
    B=C[t,P,Q]=T0 direct-sum s c T0,
    (B:S)=c S.                                     (4.2)

Indeed u=P-t lies in B, s is integral over B, and `s=Q/c` in the common
fraction field. Testing multiplication by 1 and s in the displayed rank-two
T0-decomposition proves the conductor formula.

Since `c(t,0)=-37/8`, write `Q_s=-37/8+u Z(t,u)` with polynomial Z. Then

    (-8/37) Q_s+(4s Z/37) P_s=1.                    (4.3)

Thus nu is unramified at every point, not just along the old conductor.
The map (P,Q) itself is quasi-finite: on P=a, substitute t=a-s^2 in Q.
The coefficient of s is the nonzero constant -37/8, so this specialization
is nonconstant for every a. No fibre can contain a curve.

The complete off-diagonal relation is exactly

    s2=-s1 !=0,   c(t,s1^2)=0.

There are no triple fibres. Crucially its support includes BOTH delta=0
and h=0. They are disjoint in the affine source because h=4 on delta=0.

### 4.2 Smoothness and the complete hypersurface Jacobian ideal

The old delta curve is smooth and isomorphic to C*. The new h curve is
also smooth. Here is an exact certificate that avoids a numerical smoothness
claim. On h=0, u!=0, since h(t,0)=37. Set v=t u, w=u^2. This coordinate
change is etale for u!=0. Then w h becomes the quadratic in w

    G=-3(11+65v+175v^2) w^2
       +(37+162v+330v^2-840v^3) w-315v^3(v-1).

Its discriminant is

    D(v)=44100v^6-138600v^5+40860v^4+86340v^3
          +50664v^2+11988v+1369.

The two exact univariate resultant computations are

    Res(11+65v+175v^2, 37+162v+330v^2-840v^3)
        =90873475,
    Res(D,D')=-12976863327590945496089479808409902776320000000000.

Both are nonzero; verify.py also constructs and checks rational Bezout
identities for the two gcds. Where the quadratic leading coefficient is
nonzero, a singular point of G would force D=D'=0. Where that coefficient
vanishes, the linear coefficient is nonzero, so G_w is nonzero. Hence h is
smooth. The map s -> u=s^2 is etale on these curves, so the same holds in
(t,s). The entire conductor is therefore smooth, reduced, and disjointly
partitioned by delta and h (without asserting h is irreducible).

Etale-locally u has a square root, and the two normalization branches of
Spec B have equations `V=+sqrt(u)c` and `V=-sqrt(u)c`. Since dc is nonzero
on the conductor and u!=0 there, they meet transversely. Every nonnormal
point is an ordinary node times a smooth parameter.

Let

    H(T,U,V)=V^2-(U-T)c(T,U-T)^2.

The coordinate u=U-T is not a square in C(T,u), so H is irreducible and
defines B. With pullback to S, direct differentiation gives

    H_T=c j,   H_U=-c Q_s,   H_V=2s c.             (4.4)

The full Jacobian ideal equals c S as a B-ideal. Locally at a node both
are its normalization conductor; away from the conductor both are units
(the normalization is an isomorphism there). Thus the equality is global:

    (H_T,H_U,H_V)B=(B:S)=c S.                       (4.5)

This is equality of the full ideal, not the false assertion H_T~c.

### 4.3 The inherited component passes the actual action test exactly

On delta=0 use `t=s^(-2)-s^2`. Exact substitution and polynomial integration
give

    j|_(delta=0)=1,
    a=A(t,s)-A(t,-s)=4/s-(4/3)s^3,
    da=2s dt.                                      (4.6)

The residue of the FULL surface conductor form on this component is

    Res_(delta=0)(dt wedge ds/c)=2 ds/s^2.

It is exact and anti-invariant under s -> -s. The inherited curve's two
infinite places and divisor are unchanged from the preceding packet. We do
not claim a separate enumeration of every infinity singularity of the new
higher-degree h curve; that is unnecessary for the explicit affine defect
below. No uncomputed infinity term is used to infer a sign.

### 4.4 The new components fail, by a nonzero rational constant

Let K_s=j, and define `M=(K(t,s)-K(t,-s))/(2s)`. At t=0 one obtains

    M-1=(15/8)(s^4-1)^2(2s^4-3).

On the NEW conductor h=0 at t=0, `s^4=37/33`, so

    M-1=-250/11979,
    da-2s dt=-(500/11979)s dt !=0.                  (4.7)

These are genuine off-diagonal collision points: s!=0, Q=0, and P=s^2.
Moreover `h_s=-132s^3 !=0` there, so t is a local parameter on that
conductor branch and dt does not annihilate the computed defect.

Thus matching the actual action on the inherited component is not enough.
The complete conductor retains an explicit obstruction. Conversely, this
control does NOT refute a theorem that uses the complete action law: it
violates that law on h=0 and is not a Keller map.

## 5. The arbitrary-P adapter fails even on a polynomial automorphism

The fixed-cover proof used a specific fact: the component fields of
`p(v)=p(u)` are independent of t, so ordinary partial_t acts on k_E[t]
and lowers its polynomial degree. This cannot be silently transferred.

Consider the actual polynomial automorphism

    Q=t+s^2,   P=s+Q^2,
    j=-1,
    s=P-Q^2,   t=Q-(P-Q^2)^2.                      (5.1)

Both inverse compositions are checked exactly. Its first-output pair equation
away from the diagonal is

    1+(u+v)(2t+u^2+v^2)=0.                         (5.2)

It genuinely varies with t. For the test polynomial q=P choose
`L=P^2/2`, so `L_s=P_s q`. On (5.2), Delta L=0, but

    Delta(L_t)=P(t,u) Delta(P_t)
              =2P(t,u)(v-u)(v+u),                 (5.3)

which is not zero in the pair-function field. Indeed u+v is a unit on
(5.2). Differentiating after imposing the moving relation is not the same
as differentiating its polynomial representatives at fixed endpoints.

The correct horizontal derivative, on a chart P_s!=0 and holding P fixed, is

    nabla_t=partial_t-(P_t/P_s)partial_s,
    nabla_t L=L_t-Q P_t=-K                        (5.4)

up to the harmless integration constant in K. This derivative contains
polar denominators along P_s=0. No polynomial t-degree-lowering statement
for this moving pair field was proved. Equation (5.4) identifies the failed
transport; it is not permission to reopen a generic-connection lane or to
assume that those poles cancel by flatness.

The example is an automorphism control for a proposed OPERATOR TRANSFER,
not a counterexample to the action theorem or to JC2. It has no actual
(P,Q)-collisions. Replacing the actual P-pair cover by a frozen one loses
information even on an unquestionably valid Keller source.

## 6. Consequences, provenance, and remaining gap

The all-degree theorem closes the complete-action test in its fixed-cover
scope. The upgraded finite nodal control closes the selected-component
shortcut as a potential unrestricted argument. The automorphism control
locates the precise missing adapter to a general P.

Neither the generic-fibre height budget nor the moving-cover action exclusion
is proved. No author result here accepts `GLOBAL_CLOSING_LEMMA`, proves N=0,
or supplies a new unrestricted source-to-inverse chain. Existing mathematical
acceptances, queue, target and PLAN are unchanged. No workers were launched.
Do not refill fixed-degree examples or isolated conductor-component repairs
from this result; that would repeat the now explicit completeness failure.

Repository inputs at the read base:

- `docs/exact-chord-potential.md`, blob `f134671f0968d9fa7b3dbd40dad0864bb91b712f`.
- `research/jobs/B0/structural-global-20261004/boundary-heights-residue/result.md`,
  blob `ec28478b698e11bf3128421f1c57abf88d5449a8`.
- `research/jobs/W16_GLOBAL/algebra/global-obstruction-descent/source-coordinate-nodalization-20260927/result.md`,
  blob `daef77d340ecadf13d871ac7dcdaaa427b7118e5`.
- `research/jobs/W16_GLOBAL/algebra/global-obstruction-descent/coordinate-slice-node-amplification-20260930/result.md`,
  blob `f88c90f0209f091d0aa4f4403dd168a02a906228`.

Primary literature actually inspected:

- F. Pakovich, *On the polynomial moment problem*, Mathematical Research
  Letters 10 (2003), 401-410, https://pakovich.github.io/opmp.pdf . Read the
  field/common-right-factor discussion in sections 2.1 and 2.3; printed pages
  403 and 407 were also inspected as page images. Theorem 2's moment-vanishing
  hypothesis is NOT supplied or invoked here. No finite set of checked moments
  is substituted for all moments.
- P. Mondal, *Luroth's theorem (a constructive proof)*,
  https://pinakimondal.org/luroths-theorem-a-constructive-proof/ . Author's
  exposition of classical Luroth checked; the polynomial pole-place argument
  needed here is provided in section 2.

No historical-priority claim is made for the rigidity proof. It uses classical
polynomial composition plus explicit differentiation, not the full solution
of the polynomial moment problem. Independent mathematical review has not run.

Run `python3 verify.py --output verification.json`. It checks exact algebra,
explicit Bezout certificates, discriminants, action residuals, both inverse
compositions and coefficient-cancellation calibrations. It does not mechanically
prove the universal theorem or run repository-wide CI. The stored report must
come from this executable, not from anticipated outputs.
