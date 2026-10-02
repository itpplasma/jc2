# Common compactification: marked finite/infinity budgets

Consumer: B0_NEW_GLOBAL_INPUT. Result: exact marked identities, one sharp
localized control, and a precise remaining source inequality. Worker evidence;
fresh independent review is required before promotion. No source theorem is
claimed to produce the missing inequality.

## Frozen inputs

Base commit: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Tracked patch SHA256 (`git diff HEAD --binary`, including staged changes):
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
Input SHA256:

- mathematical contract: `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- B0 queue: `665137fda3d5240cee44a6af85c2c1bd0dc9b972fce44ec6a8fac3fbd77077e1`.
- sol-curve-control.md: `d618b54dd3cf98b96c5996d7bbf67d61bbf2371107cf998e71d9463dcc43f230`.
- sol-vanishing-cycles.md: `1a32f91948d082cf4bc45326b885ca386beccffe9fdf36b6e6db616a7060b348`.

The contract was read in full. This file is the only worker modification;
unrelated tracked and untracked work is preserved. All identities are over C
and have no degree cutoff. No clusters, protected hosts, or external jobs were
used. Generic formulas below are explicitly separated from all-parameter ones.

## 1. One actual common compactification and its source labels

Let F=(P,Q):A2->A2, J(P,Q)=kappa!=0, and mu=[C(x,y):C(P,Q)]. Resolve
the rational map [P:Q:1] from the source P2 by blowups outside A2. This gives a
smooth projective rational surface S and a morphism

    phi:S -> P2_target,  phi|A2=F.

The source boundary D=S\A2 is a finite union of actual prime divisors E.
For each E retain its image, residue degree, normal degree, and source-volume
coefficient

    a_E = ord_E(dx wedge dy).

The coefficient refers to the rational canonical form in a regular local
frame. It is not a branch count or contact order. Boundary blowups mapping
to target points remain in D; a generic target line avoids their images.

For E mapping dominantly to a finite-target curve B_E, define e_E as normal
ramification and f_E=[C(E):C(B_E)]. At a generic smooth point of B_E, the
target volume is a unit times dz wedge dw and phi*z has order e_E. Since
the residue map is separable, its tangential derivative is generically a unit.
The literal identity phi*(dP wedge dQ)=kappa dx wedge dy therefore gives

    a_E=e_E-1 >= 0.                                      (1)

For E dominating the target line at infinity, let m_E be the order of the
pullback of that line and f_E its residue degree. In target coordinates
z=1/P, w=Q/P, the affine volume is -z^(-3) dz wedge dw. Consequently

    a_E=(m_E-1)-3m_E=-2m_E-1.                            (2)

These are statements about the same F on the same S. They do not combine
boundary data from different sources.

## 2. Exact marked budget for a generic actual line

Choose a sufficiently general affine target line ell: aP+bQ=c. Its pullback
C=phi*ell is smooth, misses contracted boundary components, and meets each
remaining E transversely away from crossings and special residue points.
For finite-image E, the number of its marked punctures is

    delta_E=f_E deg(B_E),

where deg(B_E) is the degree of the projective closure. For infinite-image E
the count is delta_E=f_E. Each such point retains its E label.

C is connected. Indeed C^2=mu and a component C_i maps to ell with positive
degree d_i, so C_i.C=d_i. If C were disconnected, two disjoint components
would have positive self-intersection d_i and be orthogonal, contrary to
the Hodge index theorem. Thus its genus g is well-defined.

Take g_ell=uP+vQ with av-bu=1. On C\D,

    dg_ell=-kappa eta_f,   eta_f=dx/f_y=-dy/f_x.

The map g_ell:C->P1 has degree mu. It is unramified on the original affine
curve. Its poles are exactly the points marked by infinite-image E, with
pole order m_E. All finite ramification is at punctures marked by finite
image E, with local degree e_E. Hence, with r the number of pole points,

    sum_infinite E m_E f_E = mu,
    r = sum_infinite E f_E,
    R_fin = sum_finite E (e_E-1) f_E deg(B_E),
    R_fin = mu+r+2g-2 >= mu-1.                           (3)

The differential divisor, retaining every puncture, is

    div(dg_ell)=sum_finite p (e_p-1)p
               -sum_pole p (e_p+1)p.                    (4)

There are no unrecorded affine zeros. Zero residues follow from being a
derivative; they do not subtract any term in (3).

Adjunction produces exactly the same allocation:

    K_S.C = sum_E a_E delta_E,
    2g-2 = mu+sum_E a_E delta_E,
    sum_infinite E a_E f_E = -2mu-r.

The total identity does not bound the finite sum. Formula (3), with the
actual E marks, specifies precisely the finite part an additional source
theorem would have to control.

## 3. Every special parameter remains in the statement

For every (a,b)!=0 and c, take every connected component C_i of the actual
smooth affine fiber f=c, close it in S, and normalize that closure to Cbar_i.
Do not identify this with an entire pullback divisor when that divisor has
boundary components. Such vertical components and their actual source labels
remain recorded separately. Let d_i=deg(g_ell:Cbar_i->P1), g_i its genus,
and r_i its number of poles. For EVERY parameter, including atypical infinity
values, the exact statement is

    div(dg_ell|Cbar_i)=sum_finite p (e_p-1)p
                      -sum_pole p (e_p+1)p,
    sum_finite p (e_p-1)=d_i+r_i+2g_i-2.                 (5)

Here e_p is the degree on the actual normalized branch. Its mark contains
that branch, its boundary incidence, and the valuations of the actual P,Q.
At a crossing it need not be attached to a unique E. At a tangent or special
value it need not equal generic e_E, and delta_E need not be the generic
count. This is why (1)-(3) are not silently reused on special fibers.

The universal incidence pullback over the dual target plane is a common
projective family. Outside its discriminant, the smooth completions and
marked punctures form locally trivial families; continuation permutes the
points within their actual source-boundary strata. At discriminant parameters
one uses (5), preserving collisions, component changes, and vertical boundary
components. The primitive g_ell is a linear combination of the same P,Q.
Its zero period functional remains zero under continuation. This provides no
upper bound on the positive marked finite coefficients in (3) or (5).

## 4. Sharp same-boundary control after dropping ambient polynomiality

Use the single localized source U=D(x) with

    P=x^2-alpha,  Q=y/(2x)-1/(2x^3),  J(P,Q)=1.

The existing sol-vanishing-cycles packet verifies the common area primitive
and every complementary canonical primitive for this pair. Put t=Q, so

    y=2xt+x^(-2),  dx wedge dy=2x dx wedge dt.

A smooth ruled compactification uses the charts (x,t) and
(u=1/x,v=t/x^2), followed by fiberwise P1 completion. In these charts:

- E0:x=0 maps to the finite line P=-alpha. Its e=2, f=1, a=1.
- Einfty:u=0 maps by [P:Q:1]=[1-alpha u^2:v:u^2] to target infinity.
  Its m=2, f=1; the volume is -2u^(-5) du wedge dv, so a=-5.
- The fiber-infinity section contracts to [0:1:0]; retain it for b=0.

For every b!=0, the complete actual fiber is parameterized by x in C* with
t=(c-a(x^2-alpha))/b. Its completion is P1; finite and polar punctures have
degree two. Thus

    mu=2, r=1, genus=0, R_fin=1=mu-1,
    finite volume contribution=1,
    infinite volume contribution=-5=-2mu-r.

The actual same-source marks saturate (3). The finite mark E0 moves with c
along P=-alpha; the infinite mark moves with slope a/b along target infinity.
Both exactness and this marked motion coexist with missing sheets. At b=0,
the contracted section and component-changing exceptional fiber must be
retained, as in the earlier packet. Q is rational on A2, so this is not a
full polynomial Keller falsifier.

## 5. First unsupported implication and surviving suffix

The unsupported implication is: simultaneous source primitives plus common
compactification and their marked continuation force the finite sum in (3)
below mu-1. The control saturates that bound while preserving every displayed
identity. It identifies ambient polynomial extension as an indispensable
additional input, rather than merely a missing label in Riemann-Hurwitz.

An exact surviving suffix is available: if an independent original-source
argument proves R_fin<mu-1 when mu>1, (3) excludes mu>1. In particular, proving
a_E<=0 for every finite-image boundary E would force a_E=0 by (1), then
mu=r=1 and genus=0 by (3). These are explicit sufficient boundary conditions,
not established consequences of the Keller hypotheses.

Once mu=1, the birational etale map is an open immersion by Zariski main.
Its complement cannot contain a divisor: the defining polynomial of such a
divisor would pull back to a nowhere-zero, hence constant polynomial on A2,
contradicting dominance. A codimension-two complement cannot occur either:
normality extends its regular functions, making the open immersion an
isomorphism. Thus this suffix eliminates all omitted sheets.

NEW RESIDUAL: derive a strictly smaller finite-source marked budget from
simultaneous polynomial P,Q on the original A2, retaining all finite-image E
and all special parameters in (5). Polar-puncture local triviality alone
does not control the finite-image sum. This packet supplies the adapter and
sharp threshold; it does not supply that producer or claim novelty for the
standard compactification identities.
