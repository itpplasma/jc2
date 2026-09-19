# Luna Max review — q=3 prefix-retaining coefficient family

19 September 2026. **PASS WITH SCOPE.** This is an independent review of
candidate note 58 and its exact checker. It certifies only the displayed
finite coefficient family and one P-only control. It does not promote
`PLAN.md` or `docs/proof-graph.yaml`; the uniform-primary-27 statement,
source bridge, Keller mate, and JC2 remain open.

## Frozen packet and moving-main reconciliation

The candidate declares base

```text
8cdff2e0f01275280fc6c2a806a1d02a28408f59
```

That commit is an ancestor of the current main

```text
a3c24d88a0255baa300fce7bb172c38b7f7d94e3
```

The complete base-to-current-main binary patch digest is

```text
29c6bfc8551877c51ce36f9ba09345a0454e6416927f8bfa5ba13f936bb719ee
```

Main moved after the candidate's freeze, including authoritative PLAN/graph
and unrelated review changes. I did not use those changes as mathematical
evidence. The U3 guidance file actually relevant to the candidate is
byte-identical at the declared base and current main, with SHA-256
`73be5e8a81c86b2c840c4a263fea3f283d96b89cebb5238ac90381775aab1c30`.

The two untracked reviewed files are:

```text
58-q3-prefix-retaining-family-candidate.md  5fe7fbcf21614d58b46b50d9f4dcb2adcc398d966b74ff8f2d77f99e201a8bdb
check_q3_prefix_retaining_family.py        d8c2a0b81ffe918d32d488e465ba8168b0e2d1bb350cc3d47d8e199a993fd1a5
```

Their exact `/dev/null` binary-patch digests are respectively
`05e2ed5588f4ab8b451c539857fdff87fb4b30251f2f3f98e2329edca1b3dfc8` and
`7caa3b983582d6959a971f9d440d52e21a381204adb9e6154386ab625cdd6960`.
The checker imports only SymPy and is self-contained; no unrecorded tracked
source dependency was used.

## Family reconstruction audit

I independently read the five displayed bands

```text
A = y^6+a5*y^5+a4*y^4+a3*y^3+a2*y^2+a1*y+a0
B = b0+b1*y+b2*y^2-2*(beta*a5+delta)*y^3-2*beta*y^4
C = c0+c1*y+c2*y^2-2*(a4+gamma)*y^3-2*a5*y^4-2*y^5
D = d0+(2*beta*gamma-b2)*y+2*(beta*a5+delta)*y^2+2*beta*y^3
E = y^4+a5*y^3+(a4+2*gamma)*y^2
    +(beta^2-c2-a3)*y-(c1+a2)+beta^2*a5+2*beta*delta+gamma^2
```

and the checker reconstructs exactly
`P=x^4*A+x^3*B+x^2*C+x*D+E`. Exact symbolic checks establish:

* `deg_x(P)<=4`, `deg_y(P)<=6`, total degree ten, and northeast coefficient
  `[x^4y^6]P=1`, so the claimed `[0,4] x [0,6]` support is literal;
* after the prescribed chart substitution
  `y=x^(-2)+beta*x+(gamma+w)*x^2+delta*x^3`, all negative powers cancel and
  `P_hat=w^2+lambda*x+O(x^2)`;
* the exact coefficient is
  `lambda=d0+b1+beta*c2+2*beta*a3-beta^3-2*gamma*delta`;
* the local chart determinant is
  `det d(x,y)/d(x,w)=x^2`.

This verifies the displayed family and its local identities. It does not
prove that the family is exhaustive for every RNS source, nor that the local
chart is a polynomial source automorphism. The note's `a=0` removal of a
constant prefix is consequently a declared normalization boundary, not a
source-to-chart theorem.

At `beta=gamma=delta=0`, the formula reduces to the packet-13 scalar
`lambda=b1+d0`, as claimed. The checker does not silently impose
`lambda!=0`; it verifies the formula and leaves the leakage condition to the
stated scope.

## Control and resultant audit

The specialization

```text
beta=1, gamma=delta=0, a0=1, d0=2,
all other free coefficients zero
```

is exactly

```text
P_ctrl = x^4*(y^6+1)-2*x^3*y^4-2*x^2*y^5
         +x*(2*y^3+2)+y^4+y.
```

In its chart `y=x^(-2)+x+x^2*w`, the exact first rows are `w^2+x`; thus it
is a concrete prefix-retaining P-only control. It has no asserted Keller mate
and is not a JC2 counterexample.

For the degree-ten homogenization, the checker uses

```text
Phi(sigma,X)=sigma^10*P_ctrl(X/sigma,1/sigma),
F=Phi_X,
G=10*Phi-sigma*Phi_sigma-X*Phi_X=Phi_Y|_(Y=1).
```

The exact resultant is

```text
Res_X(F,G)=32*sigma^27*(
  8*sigma^24+192*sigma^21+152*sigma^18+312*sigma^15
  +396*sigma^12-48*sigma^9-368*sigma^6-69*sigma^3-8).
```

The first nonzero coefficient is `32*(-8)=-256`, so this control has exact
primary projective polar order 27 at `[0:1:0]`. This is a single-control
resultant, not a uniform family theorem.

## Checker replay

The exact command was rerun at current main (the checker is self-contained):

```text
python3 research/r30-general-polar-rules/check_q3_prefix_retaining_family.py
PASS q=3 prefix-retaining family and control
normalized rows: P_hat = w^2 + lambda*x + O(x^2)
control primary projective polar order: 27
uniform-primary-27 for the enlarged family: OPEN
```

The output agrees with the candidate and explicitly preserves the three
necessary scope boundaries: no parameter-uniform order-27 claim, no
passport/source bridge, and no Keller/JC2 conclusion.

## Verdict and first unsupported implication

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: exact reconstruction and characteristic-zero replay of the
  enlarged [0,4] x [0,6] coefficient family, its local chart/Jacobian and
  lambda formula, plus the stated P-only control and its order-27 resultant.
FIRST UNSUPPORTED IMPLICATION: extending the one-control order-27 resultant
  to every legal lambda!=0 member, or identifying this coefficient family and
  local chart with every q=3 RNS passport/Keller source. Both extensions are
  explicitly OPEN in the candidate.
SCOPED REPAIR: none. The current-main move is metadata-only for this
  self-contained checker; no mathematical or checker repair was needed.
CONDITIONAL SUFFIX: the displayed family identities and the control replay
  remain valid at the frozen scope, and may guide a future uniform proof.
NON-CLAIMS: no uniform-primary-27 theorem, no source-to-chart/passport
  bridge, no polynomial mate or Keller witness, no q=3 theorem, and no JC2
  conclusion.
```

No `PLAN.md` or `docs/proof-graph.yaml` edit was made.
