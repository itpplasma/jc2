# Non-Morse cyclic cusp controls: the obstruction to a universal local cost bound

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Continuation of smooth-boundary-morse-cost-and-heavy-components.md, committed
at d351a10d6af9ec997854ba27f10ffcfb66f3e430. Main was rechecked before this
write; the concurrent PLAN-only change is preserved.

This note constructs finite polynomial maps with a single smooth critical
curve and unexpectedly small local fiber degree. They are NOT Keller maps.
They falsify a proposed LOCAL inequality, not the source-global JC2 target.
The consequence is methodological: the smooth g=1 residual class cannot
be dismissed by extending the Morse cost estimate without another source
constraint. A precise cyclic-factor question remains available.

## 1. An explicit all-parameter finite map

Choose integers s>=3 and j>=1. In the polynomial plane C2_(u,v), define

    U=u^2+v^s,
    A_j(U,u)=-(1/s) sum_{i=0}^j (-1)^i binom(j,i)
                        U^(j-i) u^(2i+1)/(2i+1),
    V=A_j(u^2+v^s,u).                                   (1)

Let Phi_{s,j}=(U,V), and E={v=0}. All coefficients in (1) are rational.
The letter s is a cyclic-factor degree; it is NOT a source pole order,
a target field degree, or the quotient parameter g of the root packet.

**Theorem 1.** The map (1) is finite, has generic degree and local degree
at the origin

    d=s(2j+1),                                         (2)

and has exactly the Jacobian

    J_{u,v}(U,V)=v^[s(j+1)-1].                          (3)

Thus its sole critical curve is the smooth E, whose transverse
ramification index is

    e=s(j+1).

The restriction E->its image has normalization degree one and image cusp
with Puiseux pair (2,2j+1). Its local sheet excess is

    epsilon=d-e=sj,
    d=2e-s < 2e-2.                                     (4)

At the origin d Phi has rank zero and its quadratic pencil is spanned
by the single square u^2. The source surface is smooth.

### Proof of the Jacobian identity

Differentiate A_j with U held fixed:

    partial_u A_j(U,u)=-(1/s)(U-u^2)^j.

Since V=A_j(U,u), the terms involving partial_U A_j cancel in the
Jacobian with U. Therefore

    J(U,V)=-s v^(s-1) partial_u A_j(U,u)
          =v^(s-1)(U-u^2)^j
          =v^[s(j+1)-1].

This is an exact polynomial identity, not merely a leading-order model.

### Proof of finiteness and degree

With U treated as an independent variable, A_j(U,u) is a degree-(2j+1)
polynomial in u with nonzero constant leading coefficient
-(-1)^j/[s(2j+1)]. The equation V=A_j(U,u) makes u integral over C[U,V].
Then v^s=U-u^2 makes v integral too. Hence the map is finite.

The extension C(U,u)/C(U,V) has degree 2j+1 because A_j is a polynomial
of exactly that degree in u. Adjoining v with v^s=U-u^2 has degree s:
the irreducible divisor U-u^2 has valuation one in C(U,u), so its s-th
root has the full Kummer degree. This proves the generic degree (2).

At the origin, setting U=0 leaves V a nonzero scalar multiple of
u^(2j+1). The completed local fiber algebra is

    C[[u,v]]/(u^2+v^s, u^(2j+1)).                       (5)

It is free of rank s over C[[u]]/(u^(2j+1)), with basis
1,v,...,v^(s-1). Its length is s(2j+1), proving the local degree.
In particular the entire fiber over the origin is supported there.

### Proof of the boundary assertions

On E,

    U=u^2,
    V=-(C_j/s) u^(2j+1),
    C_j=sum_{i=0}^j (-1)^i binom(j,i)/(2i+1)
       =integral_0^1 (1-t^2)^j dt
       =2^(2j)(j!)^2/(2j+1)! !=0.                      (6)

The coprime exponents 2 and 2j+1 show that the reduced image is a cusp
with normalization parameter u, so k_q=1. At a generic nonzero u on E,
U is a local target parameter along the image. Equation (3) then says
that the transverse ramification index is e=s(j+1). The excess in (4)
is d-e*k_q=sj.

Finally, for s>=3, U has quadratic part u^2. Every term of V has ordinary
order at least 2j+1>=3; its lowest coefficient is nonzero by (6).
Thus the quadratic pencil has no Morse member. QED.

## 2. A small exact member

For s=3,j=1, the map is

    U=u^2+v^3,
    V=-(2/9)u^3-(1/3)u v^3,
    J(U,V)=v^5.

Here e=6, d=9, k_q=1 and epsilon=3. The image of E is an ordinary cusp,
not a node, although its transverse ramification index is six. The fiber
ring is C[[u,v]]/(u^3,u^2+v^3), of length nine.

This is a direct counterexample to either local assertion

    smooth source + smooth sole critical curve + singular image
       implies d_q>=2e-2,

or the stronger d_q>=2e-1. It does not contradict the Morse theorem:
its quadratic part is degenerate. It also does not contradict the
maximal-cyclic quotient theorem: the source here is smooth, with no
quotient singularity of order e-1.

## 3. What the global missing-sheet budget can and cannot do

Suppose, only for the purpose of testing the numerical constraints, that
such a germ occurred on a missing component with global curve degree f=1.
Its weight and excess would contribute

    e+epsilon=d=2e-s

to N-1. The Euler identity alone would give N>=2e-s+1, not N>=2e.
If equality left this as the sole missing component, the finite target
cycle would require a self-identification and then N>=2e. That eliminates
the single-component saturation, but does NOT eliminate distributions
with another component.

For instance the purely numerical assignment

    N_trial=11,
    first component: e=6, f=1, one epsilon=3,
    second component: missing weight 1,
    all other excesses zero,

satisfies

    N_trial-1 = 6+3+1 = 10,

while e=6>N_trial/2. Generic branchwise local sums such as 6+1 are also
below N_trial. This is only an arithmetic compatibility check; no source
record, retained ideal, finite cover, braid action or Keller realization
of this assignment is supplied. N_trial is NOT the degree nine of the
explicit map in Section 2. Those two degrees must not be conflated.

The control shows why a proof of the global bound e<=N/2, if that bound
is true, must use more than the local smooth-boundary cost and the Euler
identity. It must obstruct the remaining simultaneous source realization
or derive another global relation.

## 4. The exact local cyclic factor behind the defect

The maps (1) factor as

    (u,v) --C_s--> (u,b=v^s) --Psi_j--> (U,V),
    U=u^2+b,
    V=A_j(U,u).

Their Jacobians are

    J(C_s)=s v^(s-1),
    J(Psi_j)=b^j/s.

The residual map Psi_j has rank one at the origin, transverse index j+1,
and boundary contact two. Its local degree is 2j+1. The cyclic factor
multiplies its degree by s and its ramification index by s; it produces
a smooth corank-two germ with a degenerate quadratic pencil.

Consequently the cheap local degree is not a cancellation error. It is
an explicit ramified intermediate map. The order-s local symmetry is

    (u,v) -> (u,zeta v),   zeta^s=1.

This local symmetry must not be confused with a symmetry of the whole
hypothetical polynomial Keller source, or with the horizontal n of note03.
A local analytic intermediate extension need not descend to an intermediate
subfield of C(x,y)/C(P,Q) that is globally defined on the actual source.

## 5. Why these polynomial maps are not JC2 counterexamples

The map Phi_{s,j} is polynomial and finite on A2_(u,v), but its Jacobian
vanishes on E. That is already enough to disqualify it as a Keller map.
If one deletes E to make the Jacobian invertible, the source is

    Spec C[u,v,v^-1] = A1 x G_m,

with a nonconstant unit v and compactly supported Euler characteristic
zero. It is not A2. The actual-source Euler identity from the repository
cannot be applied to this deleted source with chi_c(X) silently set to one.

The distinction persists under a change of local analytic coordinates.
No original polynomial x,y, positive finite Laurent jet, actual retained
prime, or common normalization record has been constructed here. The
explicit family tests the singular-germ mechanism and nothing stronger.

## 6. Concrete next implications, not assumed theorems

The preceding note has reduced a heavy smooth component e>N/2 to a
non-Morse corank-two germ. This note gives a nonempty all-parameter family
of exactly such low-cost germs. Two precise continuations are now useful:

(A) CLASSIFY LOW-COST GERMS. For a finite germ from a smooth surface with
one smooth ramification curve and d_q<2e-2, determine whether an analytic
ramified intermediate factor is forced, and which indices can occur.
The displayed family proves that a claim of outright local impossibility
is false. It does not prove the proposed factorization classification.

(B) TEST DESCENT ON ONE ACTUAL SOURCE. If such a factor is found at an
actual missing component, decide whether its inertia subgroup and its
intermediate valuation are compatible with the other missing components,
the retained-prime pullbacks and the original polynomial ring. A proof
must show the global descent; local v^s notation is not permission to
adjoin or remove a root in C(x,y).

An alternative is a genuinely new global identity that makes the numerical
distribution in Section 3 impossible. Another local cancellation computation
or a declaration that every quadratic form is Morse cannot accomplish this.
The generic g=n=1 positive-jet problem remains OPEN.

## 7. Evidence and review tasks

All identities above have written all-parameter proofs. No CAS execution,
independent review, complete checkout or repository gate is claimed.
The GitHub DNS limitation recorded in the preceding note still applies.
Keep this at AUTHOR-PROOF until a fresh reviewer checks it.

Finite replay tasks for Luna: differentiate (1) for several s,j; divide
by the exact power of v; compute the fiber length in (5); verify (6) and
the factorization Jacobians; check that N_trial is only a numerical test.
The all-parameter proof, not the finite table, is the evidence for the
family. Preserve the original-source versus deleted-source distinction.
