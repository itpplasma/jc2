# Explicit intermediate-row hostile control

26 September 2026. This addendum records an exact specialization of the
exceptional homogeneous correction control. It tests the implication from root
lifting, complete q=2 membership, the next high Jacobian row, and both endpoint
rows to a full same-pair Jacobian completion.

Take

```text
R=3, d=6, h=2, k=3, rho=X^3, p=dh=12, s=dk=18,
alpha=gamma=chi=kappa=1,
P=X^6 Y^12 + X^5 Y^10 - (X^2 Y^2-X),
Q=X^9 Y^18 + Y.
```

Here `gcd(d,R)=3`, `0<R<d`, and `gcd(h,k)=1`. The leading coefficients
are `a=X^6=rho^h` and `b=X^9=rho^k`. The correction has `U=T=0` and
`W=X^-1`; thus `W-(h/k)T=X^-1` is the exceptional homogeneous term,
and `C=aW=X^5` is polynomial. Its root lift bound at the sole root of `rho`
is `ord_0(W)=-1 >= -hR=-6`.

Every q=2 membership row holds. The leading and correction terms of `P` and
the leading term of `Q` have weight zero, so their weight polynomials are
respectively `z^12`, `z^10`, and `z^18`, all even. The two terms of
`X^2Y^2-X` both have weight `2`; their combined weight polynomial is
`z^2-1`, which is even and divisible by `z+1`. The remaining term `Y` has
weight `-1` and triggers no positive-weight divisor condition. The exact next
row at `Y^(p+s-3)=Y^27` vanishes. At the endpoints, `p_0=X`, `p_1=0`,
`q_0=0`, and `q_1=1`, so `J_0=p_0'q_1-p_1q_0'=1`.

Nevertheless, direct differentiation gives

```text
J = P_X Q_Y - P_Y Q_X
  = 1 - 2 X Y^2 + 5 X^4 Y^10 + 6 X^5 Y^12
      + 18 X^9 Y^17 - 18 X^10 Y^19.
```

Thus the first absent implication is the completion of all intervening rows
for the same source pair. In particular, the stated layer conditions do not
force those rows to vanish and do not establish a full Keller pair. The
remaining bridge is either a same-array completion with `chi != 0` satisfying
every zero Jacobian row and both endpoints, or a proof that the complete
intermediate-row system rules out such a completion.

The following sparse integer-polynomial oracle independently evaluates the
bracket by differentiating monomial exponent pairs and multiplying sparse
dictionaries. Its output grouped by `Y` degree is `Y^19: -18 X^10`,
`Y^17: 18 X^9`, `Y^12: 6 X^5`, `Y^10: 5 X^4`, `Y^2: -2 X`, and `Y^0: 1`.

```python
from collections import defaultdict

def deriv(poly, variable):
    out = defaultdict(int)
    for (a, b), coefficient in poly.items():
        exponent = (a, b)[variable]
        if exponent:
            monomial = [a, b]
            monomial[variable] -= 1
            out[tuple(monomial)] += exponent * coefficient
    return dict(out)

def multiply(left, right):
    out = defaultdict(int)
    for (a, b), c in left.items():
        for (d, e), f in right.items():
            out[a+d, b+e] += c*f
    return dict(out)

def subtract(left, right):
    out = defaultdict(int, left)
    for monomial, coefficient in right.items():
        out[monomial] -= coefficient
    return {m: c for m, c in out.items() if c}

P = {(6,12): 1, (5,10): 1, (2,2): -1, (1,0): 1}
Q = {(9,18): 1, (0,1): 1}
J = subtract(multiply(deriv(P,0), deriv(Q,1)),
             multiply(deriv(P,1), deriv(Q,0)))
# Group J[(x_degree, y_degree)] by y_degree to inspect every exact row.
```

This is only a hostile falsifier for the layer-to-completion implication.
The hypotheses remain conditional on the stipulated q=2 source profile. It
does not establish actual chart admission, identify source and cover fields,
prove a full-array result, or establish entry into a reviewed Poisson subclass.
