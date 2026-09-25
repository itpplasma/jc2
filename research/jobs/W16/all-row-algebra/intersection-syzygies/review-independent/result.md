# Independent kernel and syzygy check

Let `R=C[x,y,z,w]`, and map `phi:R -> C[s,t]` by
`(x,y,z,w)=(t,st,s^2*t,s^3*t+s)`. Put

```text
f1=xz-y^2,  f2=xw-y(z+1),  f3=yw-z(z+1),  J=(f1,f2,f3).
```

All three pull back to zero. Singular's exact `dp` Groebner basis, in variable
order `(x,y,z,w)`, is exactly

```text
z^2-yw+z,  yz-xw+y,  y^2-xz
```

with leading monomials `z^2,yz,y^2`. None is divisible by `x`; hence the
initial ideal has no `x`, and multiplication by `x` is injective on `R/J`.
After localization at `x`, the relations solve uniquely as
`z=y^2/x`, `w=y(z+1)/x`, so

```text
(R/J)[x^-1] = C[x,x^-1,y].
```

The induced map to `C[s,t][t^-1]` sends `x -> t`, `y -> st` and is an
isomorphism (inverse `s=y/x,t=x`). Since `x` is regular, `R/J` injects into
this localization. Consequently `ker(phi)=J`, and `R/J` is a domain. In
particular there is no extra total-space component or embedded component.

The special fiber at `x=0` is nonreduced, which does not create a component
of the total space. Its ideal in `C[y,z,w]` is

```text
I0=(y^2,y(z+1),z(z+1)) = (y,z) intersect (y^2,z+1).
```

The two ideals on the right are comaximal primary ideals, with associated
primes `(y,z)` and `(y,z+1)`. Thus the fiber has a reduced line at `z=0`
and a doubled line at `z=-1`, each with `y=0`; `w` is free. This accounts
for the apparent fiber multiplicity explicitly.

The full first syzygy module on the ordered generators `(f1,f2,f3)` is free
on

```text
(y,-z,w),  (x,-y,z+1).
```

Indeed both dot products vanish. These are the columns of

```text
     [ y    x ]
M =  [-z   -y ]
     [ w   z+1]
```

and the signed maximal minors give `(f1,f2,f3)` up to generator signs.
The ideal has height two, since its quotient has dimension two (also printed
by the exact computation) and `R` has dimension four. Hilbert–Burch therefore
gives the entire resolution

```text
0 -> R^2 --M--> R^3 --(f1 f2 f3)--> R -> R/J -> 0.
```

Singular independently returns exactly these two syzygy generators for both
the input generators and its Groebner basis; see `check.out`. Reproduce with
`Singular -q check.sing` from this directory. Coefficient field is exact
characteristic zero, with no denominators, saturation, or localization in the
computer algebra computation. Localization is used only in the written
injectivity proof above.

SHA256:

```text
check.sing  6c2d1a973346c5b23d185f8ffe7e81e369eb9d94162b9b03006ed8c8d7fa2728
check.out   ae83838d4b17557dd3dabd0ed52c5163366d85b128674a6e288c2ebed64d6ab6
```
