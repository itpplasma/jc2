# Coupled two-digit scalar-flux countercontrol

12 September 2026. REFUTED-SCOPED / exact characteristic-zero control.
Original unrestricted plane JC2 remains OPEN.

## Frontier packet

The universal scalar carry identity leaves open whether a single common
Magnus generating series, after all pre-scalar rows vanish, can still carry a
nonzero `R_p`. The following exact two-digit family answers yes. It is not a
source-attached Keller branch, but it falsifies the local algebraic bridge
without using independently prescribed raw blocks.

## Exact control

Take `p=3,q=5,beta=2` and

```text
D=t^2+d,
C_1=t,
C_0=lambda*t+mu,
A=D^3+C_1*D+C_0,
S=sum_(r in {-2,-1,1,2,4,5}) a_r*A^(r/3).
```

Assume `lambda!=0` and normalize `a_4=a_5=1`. Set

```text
a_2=(5*d*lambda+2*d-45*lambda^2*mu-4*lambda)/(27*lambda^2),
a_1=-(15*d*lambda+4*d-15*lambda^2+36*lambda*mu-12*lambda)/(27*lambda),
```

and

```text
a_(-1)=(135*d*lambda^4+108*d*lambda^3-30*d*lambda*mu+5*d*lambda
        -12*d*mu+2*d-54*lambda^4+135*lambda^2*mu^2-5*lambda^2
        +24*lambda*mu-4*lambda)/(243*lambda^2),

a_(-2)=-(5*d^2*lambda+2*d^2-54*d*lambda^4-45*d*lambda^2*mu
         -5*d*lambda^2-12*d*lambda*mu-4*d*lambda+45*lambda^3*mu
         +5*lambda^3-54*lambda^2*mu^2+36*lambda^2*mu+lambda^2)
        /(243*lambda^2).
```

Exact complete monic division gives

```text
R_1=R_2=0,
R_3=sigma*t,
sigma=(5*d*lambda+2*d-135*lambda^5-162*lambda^4-6*lambda^2-4*lambda)
       /(2187*lambda^2).
```

Thus `sigma` is nonzero on a Zariski-open parameter set. At
`(lambda,mu,d)=(1,0,0)`,

```text
(a_(-2),a_(-1),a_1,a_2)=(-2/81,-7/27,1,-4/27),
R_3=-307*t/2187.
```

The quotient classes reproduce the same nonzero flux through

```text
R_3=rem_D(Q_4+(1/3)*C_1*Q_2).
```

All relevant binomial terms are generated from this one finite Magnus
expression; later post-scalar terms are not set to zero. The digit/source
compatibility, both endpoint powers, Keller identities, and original-plane
descent are deliberately not claimed.

## Boundary

This refutes the implication

```text
common Magnus origin + all pre-scalar rows => zero scalar carrier.
```

The remaining G0 producer theorem must use the missing source/endpoints/plane
constraints to eliminate this coupled quotient-flux state. It cannot be
obtained from the carry recursion, common origin, or pre-scalar equations
alone. This is a reusable mechanism discriminator, not a genuine JC2
counterexample.

Replay: `check_g0_coupled_two_digit_flux_countercontrol.py`.
