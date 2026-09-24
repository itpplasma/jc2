# W16 exact-J key-form reduction

24 September 2026. Author proof of an all-degree leading-form lemma and a
finite legal target-shear reduction. This does not settle the residual
nondividing degrees or the selected actual-chart class.

## Frontier packet

- **Mode:** DISCOVER.
- **Terminal claim:** For the selected `q=1,n=3,beta=s` chart, decide whether
  `A,B in I=C[t,st,s^2*t,c]` and `J_(c,u)(A,B)=kappa*u` force literal
  `C[A,B]`-integrality of `u`, a lawful descent, or exclusion of the admitted
  actual chart.
- **Established:** `S=C[s,t]`, `T=C[u,c]`, `u=1/s`,
  `t=u^3*c-u^2`, `c=s^3*t+s`, and `I=S intersect T` is the displayed ring.
  For `A,B` arising from source polynomials, the chart determinant identity
  is equivalent to `J_(s,t)(P,Q)=kappa`.
- **Result here:** Any exact candidate admits finite target-coordinate shears
  preserving `C[P,Q]`, `I`, and its constant Jacobian, until the two positive
  `t`-degrees are nondividing. Their leading `t`-forms are coprime powers of
  one common form `r(s)*t^d`, with `deg_s(r)<=3d`.
- **Consumer:** Excluding this terminal form would exclude the selected
  actual chart. A derived monic equation for `u` would contradict normality
  of the original source ring and would exclude the chart through the
  retained-reciprocal argument.
- **First gap:** Exclude or construct a candidate in this terminal
  nondividing key-form case. No monic relation or completed descent follows.
- **Cheap transfer falsifier:** `A=c`, `B=u^2/2` has chart Jacobian `u`, but
  `B` pulls back to `1/(2s^2)`, outside `S`; it falsifies any step that uses
  chart-polynomiality and the exact determinant while omitting source
  polynomiality.
- **Forbidden inferences:** Do not transfer finite jets or moments to the
  exact Jacobian; do not use the pair-only or ordinary target conductor; do
  not treat a chart-only pair as an admitted actual source.
- **Check:** Coefficient extraction and polynomial factorization over
  `C[s]`; no bounded search or computation is used.

## Scope and result

Let

```text
S=C[s,t],  T=C[u,c],  u=s^(-1),  t=u^3*c-u^2,
I=S intersect T=C[t,st,s^2*t,c].
```

For a source pair `P,Q in I`, write `A=P(1/u,u^3*c-u^2)` and similarly
`B`. The chain rule gives

```text
J_(c,u)(A,B)=u*J_(s,t)(P,Q).
```

Thus the exact chart equation `J_(c,u)(A,B)=kappa*u` is exactly the source
Keller equation `J_(s,t)(P,Q)=kappa`. The actual normalizer admission is an
additional geometric condition; it is not used in the lemma below.

**Theorem (terminal leading form after legal shears).** Suppose
`P,Q in I` and `J_(s,t)(P,Q)=kappa in C*`. After finitely many polynomial
automorphisms of the target coordinates, the resulting pair, still denoted
`P,Q`, satisfies all of the following:

1. `P,Q in I`, `C[P,Q]` is unchanged, and `J_(s,t)(P,Q)=kappa`.
2. Their `t`-degrees `p,q` are positive, and neither degree divides the other.
3. For `d=gcd(p,q)`, write `p=d*h`, `q=d*k`. Then `h,k>=2`,
   `gcd(h,k)=1`, and for some `r in C[s]` and `alpha,beta in C*`,

   ```text
   in_t(P)=alpha*(r(s)*t^d)^h,
   in_t(Q)=beta *(r(s)*t^d)^k,
   deg_s(r)<=3*d.
   ```

The shears give a strict decrease of `p+q` whenever one degree divides the
other. The theorem leaves the terminal case open.

## Proof

First, `I intersect C[s]=C`: a source polynomial of `t`-degree zero that
also lies in `T` lies in `C[s] intersect C[s^(-1)]=C`. Hence neither member
of a pair with nonzero Jacobian can have `t`-degree zero. Put

```text
p=deg_t(P),  q=deg_t(Q),
P=a(s)*t^p + lower t-degree terms,
Q=b(s)*t^q + lower t-degree terms.
```

Write any `F in I` in its unique chart form
`F=sum_(j=0)^D p_j(u)c^j`, with `p_D!=0`. Since
`c=s^3*t+s`, its top source `t`-coefficient is
`s^(3D)*p_D(1/s)`, which is nonzero; lower powers of `c` cannot cancel it.
Thus `D=deg_t(F)`. Membership in `S` makes this coefficient a polynomial
in `s`, and its degree is at most `3D`, since `p_D(1/s)` has only
nonpositive powers of `s`. Applying this to `P,Q` gives
`deg_s(a)<=3p` and `deg_s(b)<=3q`.

The coefficient of `t^(p+q-1)` in `J_(s,t)(P,Q)` is

```text
q*a'(s)*b(s) - p*a(s)*b'(s).
```

It vanishes because the Jacobian is constant and `p+q-1>=1`. Consequently
`(a^q/b^p)'=0` in `C(s)`, so `a^q=lambda*b^p` for a nonzero
`lambda in C`. Let `d=gcd(p,q)`, `h=p/d`, and `k=q/d`. Since `h,k` are
coprime, factor valuations in `C[s]` show

```text
a=alpha*r^h,   b=beta*r^k
```

for a polynomial `r` and nonzero constants `alpha,beta`. The coefficient
degree bounds imply `deg_s(r)<=3d`.

If `h=1`, then `p=d` divides `q=dk`. The leading `t`-terms of
`Q` and `(beta/alpha^k)*P^k` agree. Replace

```text
Q <- Q - (beta/alpha^k)*P^k.
```

This is a target triangular automorphism. It preserves `C[P,Q]`, keeps the
new pair in the subring `I`, preserves the Jacobian, and strictly lowers
`deg_t(Q)`. If the pair came from an admitted actual chart, its target ring
and normalization are unchanged, so the source chart remains the same.
The new second component cannot have degree zero: an element of `I` with
zero `t`-degree is constant, which would make the Jacobian zero.
The case `k=1` is symmetric, replacing `P` by
`P-(alpha/beta^h)*Q^h`. If `h=k=1`, the same operation is a linear target
shear. Repeating these steps terminates because `p+q` is a positive integer
that decreases at every step. At termination neither degree divides the
other. This forces `h,k>=2`, and the displayed leading forms give the stated
common key form.

## Actual-source integrality and controls

For every such candidate, `R=C[P,Q]` lies in the normal ring `S`, while
`u=1/s` belongs to `Frac(S)` and not to `S`. If `u` were integral over `R`,
the same monic equation would make it integral over `S`; normality would
then force `u in S`, a contradiction. Thus literal integrality cannot hold
for a nonempty actual candidate. Deriving integrality from the candidate
hypotheses would instead be an exclusion proof.

The abstract chart control `A=c`, `B=u^2/2` satisfies
`J_(c,u)(A,B)=u` and makes `u` integral over `C[A,B]`, but its source
pullback `B=1/(2s^2)` is not in `S`. It is neither a source Keller pair nor
an actual retained chart. The reviewed polynomial arbitrary-jet controls
lie in `I` but have nonconstant source Jacobian, so they also do not test
this theorem's exact premise.

Any source pair satisfying the exact hypotheses is a nonautomorphic plane
Keller pair: automorphy would give `C[P,Q]=S`, whereas `C[P,Q] subset I`
and `s=1/u notin T` make `I` a proper subring of `S`. Any construction of
such a pair would give a counterexample to JC2. JC2 would imply this
selected class is empty, while this packet gives no converse reduction from
all of JC2 to the selected class. Its difficulty remains open.

## First gap and next test

The exact legal descent stops at coprime exponents `h,k>=2` and a common
leading form `r(s)*t^d`. The all-degree coefficient budget
`deg_s(r)<=3d` allows this form and does not supply the missing monic
equation, next target shear, or contradiction. No terminal key-form
exclusion, actual chart, or integral relation was obtained.

The next test is to use the full coefficient recursion of
`J_(s,t)(P,Q)=kappa` after the first canceled form
`Q^h-(beta^h/alpha^k)*P^k`. Prove a contradiction from its exact
`I`-membership constraints for a named whole degree class, or identify the
additional source datum needed to do so. Do not use the arbitrary-jet
control as a falsifier of this exact-J step.

## Evidence status

This is an author proof of the displayed leading-form reduction, with no
independent review. An independent Luna child probe could not be started
because the shared agent thread cap was full. No tests, finite searches, or
external literature lookups were run. Authoritative graph and plan state
were not edited.
