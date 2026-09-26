# Strict-profile target stabilizer fixes the resonance

26 September 2026. Worker 7.4, consumer `W16_INTEGRALITY`.
**AUTHOR-LEVEL: exact orbit narrowing; independent Astra review pending.**
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

## Delta and scope

For every retained delta-one profile with `p,q>2`, every target polynomial
automorphism preserving the ordered degrees `(p,q)` and the strict residual
degree `w` is a diagonal scaling. If output labels may be exchanged, also allow
a swap. Moreover, any target presentation with nondividing output degrees
automatically has the original sorted degrees. Thus this also classifies
changes between any two retained strict delta-one profiles. Consequently the
rational first correction

```text
Z = G1/G0 - (w/p) A1/A0
```

is exactly invariant. In each square profile, fix the marked coordinate,
the leading root polynomial, and the homogeneous-solution basis. Then its
resonance constant `C` is exactly invariant, including `C=0`: it cannot be
translated away or normalized to one by a target automorphism that returns
to this strict profile. This includes arbitrarily long excursions through
other target presentations, since their composite is one automorphism.

This is stronger than the reviewed nondecrease-of-degree statement. It
classifies its equality case and then uses the strict power support. It is
not a finite-termination obstruction: it proves that a proposed exclusion
at `C=0` cannot be transferred to all `C` by this normalization mechanism.

Assume the same polynomial pair in the unchanged source `C[s,t]`, with

```text
P,Q in I=C[t,st,s^2*t,s+s^3*t], J(P,Q)=kappa != 0,
p=dh, q=dk, gcd(h,k)=1, h,k>=2, p,q>2,
A0=alpha*r^h, B0=beta*r^k, lambda=beta^h/alpha^k,
W=Q^h-lambda*P^k != 0, deg_t(W)=w=d(hk-h-k)+2,
P=t^p A(s,t^-1), Q=t^q B(s,t^-1), W=t^w G(s,t^-1).
```

Every full R/J/H row, both endpoints, and polynomial termination remain
required. The algebraic stabilizer proof in fact needs only the displayed
degrees and nonzero leading coefficients; it uses no root-shape assumption.
The target maps have coefficients in `C` and polynomial inverses. No source
translation, approximate-root substitution, or enlargement of `C[P,Q]` occurs.

## 1. Equality in the target-degree lemma

Temporarily order `p<q`. Neither degree divides the other. Choose the
`C`-coefficient Jung normal form already audited in the historical degree
review, and measure degrees after evaluation over `C(s)`: affine maps at
both ends, with intervening factors

```text
H_i(U,V)=(V, a_i U+f_i(V)),  a_i != 0, deg(f_i)=m_i>=2.
```

After the input affine map the degree pair is `(p,q)`, `(q,p)`, or `(q,q)`.
For a pair of degrees `(a,b)`, a factor gives `(b,max(a,m_i*b))`; the only
possible cancellation at the first factor would require `q=m_i*p`, which
is excluded. Starting in `(p,q)` or `(q,q)`, the first factor already raises
the maximum above `q`. Starting in `(q,p)`, preservation of maximum `q`
requires `m_1*p<q` and gives `(p,q)`. A second factor raises the maximum.
After every first factor the degrees are strictly increasing; every later
nonlinear factor raises the maximum again. The output affine map cannot
lower that maximum, since only one input has the higher degree.

Thus a map ending in the ordered degrees `(p,q)` is either affine, or has
one nonlinear factor with the preceding subcritical case. In the latter
case its input affine second coordinate must be `c*P+e`, and its output
affine first coordinate must use only the lower-degree coordinate.
Both cases therefore give exactly

```text
P' = a*(P+c),    Q' = b*(Q+f(P)),
a*b != 0, c in C, f in C[T], p*deg(f)<q when f != 0.       (1)
```

Conversely every (1) is a target automorphism preserving these degrees.
This argument extracts the equality case from the reviewed normal-form
proof, rather than assuming the lower-bound conclusion alone implies it.

There is also no escape to a different nondividing degree profile. In every
case above where a nonlinear factor raises the maximum, its degrees are
`(b,m*b)`. All subsequent nonlinear factors again have this divisible form;
the final affine factor gives a divisible pair or two equal degrees. Hence
any final pair whose degrees are nondividing must have sorted degrees
`(p,q)`. Their gcd determines the same `d`, and then the same `h,k,w` up to
swapping. This justifies the all-profile orbit assertion without assuming
that intermediate target presentations preserve the profile.

## 2. Strict residual support removes every translation and shear

The new leading constants force `lambda'=b^h*lambda/a^k`. Consequently

```text
W'/b^h = W + ((Q+f(P))^h-Q^h)
               -lambda*((P+c)^k-P^k).                    (2)
```

If `f != 0` and `j=deg(f)>=0`, the first added term has exact degree
`E_Q=(h-1)q+j*p`: its leading term is `h*Q^(h-1)*f(P)`, and subsequent
binomial terms have strictly lower degrees because `jp<q`. If `c != 0`,
the last term has exact degree `E_P=(k-1)p`. Their differences from `w` are

```text
E_Q-w=(j+1)p-2 > 0,    E_P-w=q-2 > 0.
```

They cannot cancel each other: equality would require `(j+1)p=q`, hence
`(j+1)h=k`, impossible for coprime `h,k>=2`. Thus any nonzero `f` or `c`
raises the residual degree above `w`. Exactly `c=f=0` preserves it.
The case `q<p` follows by exchanging labels. No leading coefficient is
discarded, and no cancellation condition is asserted merely generically.

## 3. Entire arrays and the resonance

For the resulting ordered map `(P',Q')=(aP,bQ)`,

```text
A'=aA, B'=bB, G'=b^h G, kappa'=ab*kappa,
lambda'=b^h*lambda/a^k, Z'=Z.
```

The full R identity scales by `b^h`, and the full J identity by `a*b^h`.
Every literal H row scales by the corresponding nonzero output constant.
The ordinary low endpoint scales by `ab`; the high chain endpoint scales
by `a*b^h`. Zero bottom coefficients stay zero. Finite supports and the
same source and target rings are preserved in both directions.

With fixed `r`, the first-layer forcing
`eta=-2*kappa*beta^(h-1)/(alpha*gamma*d)` is unchanged because
`gamma'=b^h*gamma`. Hence a fixed particular solution and homogeneous basis
for the ODE give exactly the same `C`, not just the same zero/nonzero class.

For a swap `(P',Q')=(aQ,bP)`, exchange `(h,k)` as well. Then
`W'=-(b^k/lambda)W`. Since `D=d(h+k)-2>1`, R1 gives
`B1/B0=(k/h)A1/A0`. It follows that
`G1/G0-(w/q)B1/B0=Z`, proving the same invariance after a swap.

The only units used are the nonzero leading scalars, target scalings, and
nonzero polynomials `A0,G0` in `C(s)`. There is no saturation by `C`, a
root value of `A1`, a bottom coefficient, or a root separation. Thus all
exceptional resonance and endpoint strata within the stated scope remain.

## Sharp excluded degree and hostile controls

The condition `p,q>2` is essential to the algebraic claim. If `p=2<q`,
then `d=1,h=2,k=q` is odd. The same proof permits exactly
`P'=aP, Q'=b(Q+c)`; now
`W'=b^2(W+2cQ+c^2)`, and exact residual degree survives precisely when
`G0+2cB0` is not the zero polynomial. This is an explicit exceptional
stratum, not an implicit saturation. The symmetric case has `q=2`.
For example `P=t^2+1`, `Q=t^3+3t/2+1` has `w=3`; replacing `Q` by `Q+1`
changes `Z` from `-3/8` to `-3/16`. Replacing it by `Q-1` cancels the top
residual coefficient and gives degree two. These examples have zero J;
they test sharpness of the algebraic degree argument only. The retained
square profiles have `d>=3`, and the two-cubic profiles have `d>=4`, so
this exception does not meet their degree assumptions.

The oracle also uses the existing full zero-J control
`X=s^3*t^2, P=X^2+1, Q=X^3+3X/2`, whose exact residual is
`-3X^2/4-1`. It checks full chart membership and the support changes under
four legal but profile-breaking translations/shears. Diagonal scalings and
swaps pass. Thus orbit rigidity does not falsely exclude this terminating
zero-J family. The reviewed arbitrary-C aligned J2 prefixes remain valid;
their later termination is not inferred. The reviewed two-cubic exact J2
primitive, its root-order threshold, and the newer R4/R5 exclusions on their
stated families are all retained. No repeated residue or endpoint exclusion
is claimed.

## First gap and next action

**First gap:** for a fixed invariant `C`, does one finite same-source array
satisfy every R/J/H row and the nonzero-J low endpoint? Neither existence
nor nonexistence, for any or all resonance values, follows from this result.

**Surviving conditional suffix:** a genuine all-array obstruction uniform
in this invariant would exclude all corresponding profiles; existing
profile-specific exclusions remain valid on their exact loci. The reviewed
high-endpoint dependency and unrestricted low-jet Bezout condition survive.

**Strongest next discriminator:** test whether an alleged global termination
certificate remains nonzero on every fixed-C stratum, especially `C=0` and
any exceptional zeros of that certificate, without changing the source or
its degree profile. A mechanism that first sets `C=0` by target conjugacy
fails before reaching its endpoint argument. No more target-normalization
search is warranted for this purpose; allocate work to the simultaneous
finite-array condition itself. This transfers to every admitted q=1
delta-one profile with these degrees, independently of root multiplicities.

`verify_orbit.py` is a bounded exact representative oracle, not a universal
proof. It passed in under one second. `freeze.json` records exact inputs,
the historical normal-form review, artifacts, and a reproducible patch digest.
No chart-admission, q>1, literal-integrality, W16-closure, or JC2 claim follows.
