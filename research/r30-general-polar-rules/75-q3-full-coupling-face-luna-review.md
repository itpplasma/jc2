# Fresh Luna review — q=3 full coupling face implication

19 September 2026. **FAIL WITH SCOPE.** The exact Laurent-face calculation
and its `s=3` replay are correct under an explicit leading-face hypothesis.
The advertised implication from literal rectangles plus a finite face root is
not established because the note does not state that no lower `T`-weight
terms occur. No PLAN or proof-graph edit was made.

## Frozen inputs and replay

The reviewed base is

```text
c6fe97d9bfccad4f99d0d52d00af15e44bb7f253
```

Input hashes:

```text
4ebd519e05daf1db7d68bea120a66901b223f808b7f8f6b5d5c2df82a3de3c00  74-q3-full-coupling-face-implication.md
d93551ebdeaa0bb5be246e96ef822664950cc6be027b6aaebb1492686364caf1  check_q3_full_coupling_face.py
```

The checker exits successfully:

```text
PASS q=3 full P,Q leading-face coupling
s=3 elimination: residual = -3*beta*(4*p0-p1**2)**2/16
dichotomy: alpha!=0 square face; alpha=0 monomial face
direct m=1 residual and retained-prefix bridge: OPEN
```

## Valid conditional calculation

Assume explicitly that the displayed faces are leading in the chart
`x=T*Z, y=T^(-2)*Z^(-1)`:

```text
wt_T(P)>=-8,  wt_T(Q)>=-4*s,
wt_T(P)=-8 face: C_P=p0*Z^(-4)+p1*Z^(-3)+Z^(-2),
wt_T(Q)=-4*s face: C_Q=sum_(k=0)^s q_k Z^(-2*s+k),
q_s=beta != 0.
```

Then the determinant calculation is correct. The chart Jacobian is
`T^(-2)Z^(-1)`, and the first negative `T` coefficient of `J(P,Q)=1` is

```text
4*T^(-4*s-7)*Z*(s*C_P'*C_Q-2*C_P*C_Q').
```

It must vanish as a Laurent polynomial. In characteristic zero, with
`C_P,C_Q` nonzero, integration in the Laurent UFD gives
`C_P^s=kappa*C_Q^2`. When `gcd(2,s)=1`, unique factorization, including the
Laurent unit powers of `Z`, gives `C_P=alpha_0*C^2` and `C_Q=beta_0*C^s`.
The coefficient `q_s=beta!=0` is essential here: it keeps `C_Q` nonzero and
fixes the top coefficient of the resulting power face.

The `r=2` dichotomy is also correct. If `p0!=0`, the span of `C_P` is two,
so the square has span-one base and

```text
C_P=Z^(-4)*(Z-alpha)^2,
C_Q=beta*Z^(-2*s)*(Z-alpha)^s.
```

If `p0=0` and `p1!=0`, the span-one face cannot be a square in the UFD. Thus
the only remaining `p0=0` branch is `p1=0`, namely
`C_P=Z^(-2), C_Q=beta*Z^(-s)`. This is the genuine face degree-drop branch
and has no root in `C*`.

The four `s=3` coefficient equations and the residual square were replayed
exactly. The general odd-`s` power identity in the checker is also correct.

## First bad bridge

The first unsupported implication is

```text
literal source/mate rectangles + a finite nonzero P-face root
  => the expansions P=T^(-8)(C_P+O(T)),
     Q=T^(-4*s)(C_Q+O(T)).
```

The rectangles alone permit monomials of weight below `-8` in `P` and below
`-4s` in `Q`; the checker only enumerates the monomials on the displayed
faces and does not certify their absence. A lower-weight term changes the
first determinant coefficient, so equation (5) for the displayed faces does
not follow. The phrase “finite nonzero toric P-face root” must therefore mean
a root `alpha in C*` of the *leading* `C_P` face, with the lower-weight
exclusion stated explicitly. A root of a non-leading face or of the full
polynomial is insufficient.

The exact repair is to add the leading-face hypotheses displayed above, or to
prove them from the intended q=3 passport. With that repair, the conditional
face conclusion is established. The source/passport implication supplying
those hypotheses remains open.

## Surviving suffix and nonclaims

The Laurent-UFD power classification, the `p0=0` monomial alternative, and
the `s=3` elimination survive at the conditional leading-face scope. The
diagonal normalization may consume the nonzero `alpha` only after that scope
is supplied. The direct `m=1` residual, constant-prefix/native coefficient
image, arbitrary passport coverage, and Keller-to-retained-family bridge are
not addressed. No Keller counterexample or JC2 conclusion follows.

Reopening the rectangle-level implication requires either an exact source
argument excluding all lower-weight terms and identifying `q_s=beta!=0`, or a
reformulation of the face lemma with those conditions as hypotheses.
