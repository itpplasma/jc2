# Three contracted fibres: exactness is essential

22 September 2026. Astra Low author attempt. Base:
`05c8145873a7fc817f45626c2fcaa463ab98da32`.
**AUTHOR-PROOF of the control below; the assigned full producer is OPEN.**
Owner: `three_contracted_fibres_low`. Original carrier throughout is
`Spec C[x,y]`. No authoritative status is changed.

## Exact remaining implication

The reviewed residue and contraction dossiers leave this proposed producer:
a birational morphism `(u,[B:B-A]):A2 -> A1 x P1`, with `du` nowhere
zero, whose entire exceptional locus consists of the three specified
projective fibres, must have a component with only constant units.
The reviewed Hamiltonian identity implies the geometric hypotheses and
excludes any such component. The consumer is the nonsingular polynomial
triad obstruction, not unrestricted JC2 on its own.

The first meaningful checkpoint was whether contraction of all three
specified fibres suffices. It does not, even with the original plane,
smooth `u`, unit ideal, and birationality retained. Exactness of the
exceptional locus cannot be dropped. This removes a tempting intermediate
step; it does not settle the stated producer.

## Explicit control

Put

```
z=xy,  f(z)=(z-1)(z-2)(z-3),  u=x f(z),
A=4-2z,  B=1-z,  W=B-A=z-3,
t=B/W=(1-z)/(z-3).
```

The identity `A-2B=2` proves `(A,B)=C[x,y]`; hence `[B:W]` is an
everywhere-defined morphism. The gradient is

```
u_x=f(z)+z f'(z),   u_y=x^2 f'(z).
```

At `x=0`, the first entry is `f(0)=-6`. At `x!=0`, simultaneous
vanishing would require `f'(z)=f(z)=0`, impossible since `f` has distinct
roots. Thus `du` has no zero.

Birationality is explicit:

```
z=(3t+1)/(t+1),   x=U/f(z),   y=z f(z)/U.
```

These are rational inverses on the nonempty open set where their displayed
denominators are nonzero. Equivalently, `C(u,z)=C(x,y)` and the displayed
constant Möbius transformation gives `C(u,t)=C(x,y)`.

The complete fibres over `t=0,1,infinity` are respectively
`z=1,2,3`. Each is `xy=a` with `a!=0`, so is a copy of `C*`, has the
nonconstant unit `x`, and is contracted to `(U,t)=(0,t)`.
Consequently there is no constant-unit component among these three
specified fibres.

There is exactly one additional contracted curve: `x=0`, mapped to
`(0,-1/3)`. To check completeness, use the two covering target charts:

```
Jac(u,t)=2x f(z)/(z-3)^2,
Jac(u,1/t)=-2x f(z)/(1-z)^2.
```

The union of their critical divisors is precisely `x f(z)=0`.
A contracted curve must be critical at its generic point. All four listed
components really are contracted, so none is concealed by the chart
calculation. The additional component is an affine line, as required for
consistency with any possible theorem about the entire exceptional locus.

The precise failure of the Hamiltonian identity is particularly simple.
Writing `D=Jac(u,-)`, one has `D(z)=x f(z)`, and hence

```
B D(A)-A D(B)=(A-2B)x f(z)=2x f(z),
A B W=2 f(z).
```

Thus the control satisfies `B D(A)-A D(B)=x A B W`, not the triad
identity. The extra Jacobian factor is exactly the extra contracted line.
No polynomial Keller mate or counterexample is asserted.

All calculations above are exact hand derivations over `C`; no CAS run
or independent review is claimed. They provide a reproducible certificate,
not a bounded computational search.

## Low stopping bridge and Max handoff

The full-hypothesis producer survived this cheapest falsifier. Low did not
prove or refute it. The missing implication is exactly:

```
smooth u + birational source-plane morphism
+ all and only the three designated fibres exceptional
=> one exceptional component has only constant units.
```

An Euler argument cannot silently omit additional missing target curves;
the reviewed prior control already proves this. Likewise, the existence of
three missing fixed target sections is not enough to identify the entire
boundary or determine its intersections. No classification or puncture
bound is imported here. The next distinct action is a Max attempt at this
exact implication, or a full identity-based countercontrol, retaining the
absence of extra contracted divisors. The unchanged reviewed unit
obstruction remains the conditional suffix.
