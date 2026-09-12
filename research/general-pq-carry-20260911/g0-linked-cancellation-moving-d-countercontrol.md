# Linked cancellation in the moving-D source/Newton face

12 September 2026. REFUTED-SCOPED / exact parameterized hostile family.
Original unrestricted plane JC2 remains OPEN.

## Frontier packet

The collision-safe producer proposal was to use the canonical face coefficient

```text
F_(nu,epsilon,j) = [z^nu t^epsilon D^(-j)]_canonical
                   sum_r a_r A^(r/p),
```

after summing every digit multiplicity and every moving-D carry path. Such a
face is well-founded for finite Laurent source support and correctly retains
zero and discriminant strata. It does not, by itself, force a nonzero face.

## Exact family and cancellation

Take `p>=3`, `beta>=3`, `Delta=beta-1`, and

```text
D=t^beta+z^(-beta),
C_0=lambda*z*t^Delta,
C_h=0 (h>=1),
A=D^p+C_0.
```

For `1<=j<=p`, define

```text
r_0=(p-1)*beta-p+2-j,
q  =(2*p-2)*beta-p+4-j.
```

Whenever `r_0` and `q` are positive and not divisible by `p`, the
`z^Delta*t*D^(-j)` face has exactly the two relevant paths

```text
(m,s)=(beta-1,0),   (2*beta-1,1),
```

where `s` is the power of `z^(-beta)` supplied by the moving D. Its exact
coefficient is

```text
a_(r_0)*binom(r_0/p,beta-1)*lambda^Delta
 - (2*beta-3)*a_q*binom(q/p,2*beta-1)*lambda^(2*beta-1).
```

Set `a_q=1` and choose

```text
a_(r_0)=(2*beta-3)
          *binom(q/p,2*beta-1)/binom(r_0/p,beta-1)
          *lambda^beta.
```

The face then vanishes identically in `lambda`. This is a coefficient choice,
not a saturation by `lambda`: at `lambda=0` the all-digit-zero discriminant
stratum is retained, while `lambda!=0` is the generically separable part.
For the congruence subfamily with `j=p`, this is cancellation directly in the
scalar carrier `R_p`; otherwise the same indistinguishable face is in one of
`R_1,...,R_(p-1)`.

In hatted variables `x=z^beta`, `w=z^Delta*t`, the data are

```text
Dhat=w^beta+x^(beta-2),
Chat_0=lambda*x^(Delta*p-(beta-2))*w^Delta,
```

so source compatibility and hatted polynomiality do not remove the moving-D
collision. The two paths have the same source exponent, t-residue, and
canonical D-row support.

## Boundary

This refutes promotion of isolated source-width or individual-face
nonvanishing to a universal G0 producer theorem. The first missing bridge is
now explicit: lower source layers and the full linked pre-scalar ideal must
eliminate this cancellation family using the common Magnus origin, endpoints,
and plane descent. The family is not asserted to satisfy all pre-scalar rows,
the endpoint equations, or the Keller identities; it is a mechanism
discriminator, not a JC2 counterexample.

Replay: `check_g0_linked_cancellation_moving_d_countercontrol.py`.
