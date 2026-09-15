# R7-4: source-contact indices at a GENERAL marked corner

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF; unreviewed.** Full source-contact exclusion remains OPEN.

## Theorem: finite arithmetic alternatives

Let `1<m<n`, `gcd(m,n)=1`, and let `H,K in C[delta,t]` be homogeneous for weights `(-a,b)`, `0<a<b`, `gcd(a,b)=1`, of weights `mD,nD`. Suppose their highest t monomials are nonzero multiples of

    delta^(m*e)*t^(m*W), delta^(n*e)*t^(n*W),
    D=b*W-a*e>0,

and assume the full source-contact equation

    J(H,K)=c0*t^p, c0!=0,
    (m+n)D=(p+1)b-a.                              (1)

Then `p>=1`, `1<=D<=p`, and exactly one of the following coordinate-order patterns holds.

Pattern I:

    H=delta*t^i*f(z), K=t^j*g(z), z=delta^b*t^a,
    i,j>=1, i+j=p+1,
    b|n, gcd(b,D)=gcd(b,m)=1,
    j=nD/b, i=p+1-nD/b, a=b*i-mD,
    deg f=(m*e-1)/b, deg g=n*e/b.

Pattern II:

    H=t^i*f(z), K=delta*t^j*g(z),
    i,j>=1, i+j=p+1,
    b|m, gcd(b,D)=gcd(b,n)=1,
    i=mD/b, j=p+1-mD/b, a=b*j-nD,
    deg f=m*e/b, deg g=(n*e-1)/b.

In both cases `f,g` are squarefree and coprime, and

    b | (m+n)e-1,
    D | (p+1)e-W,
    deg f+deg g=((p+1)e-W)/D.

Hence

    gcd(m*n,(m+n)e-1)=1

excludes a source-contact edge.

### Proof

Factor

    H=delta^r*t^i*f(z), K=delta^s*t^j*g(z), f(0)g(0)!=0.

Direct differentiation gives

    J(H,K)=delta^(r+s-1)*t^(i+j-1)
      *((r*j-s*i)*f*g+nD*z*f'*g-mD*z*f*g').       (2)

To produce the nonzero delta^0 source, necessarily `r+s=1`; if `r+s=0`, the constant term in parentheses vanishes and the first possible delta exponent is `b-1>0`. Thus `(r,s)=(1,0)` or `(0,1)`, and the nonzero constant coefficient in (2) forces `i+j=p+1`.

For `(r,s)=(1,0)`, the weights give `mD=bi-a`, `nD=bj`. Since `gcd(a,b)=1`, `gcd(mD,b)=1`, hence `b|n`; all Pattern-I formulas follow. Pattern II is symmetric. A common nonzero root of `f,g`, or a repeated root of either, makes every term in (2) vanish, impossible; therefore `f,g` are squarefree and coprime.

In Pattern I, `j=(n/b)D>=D`, so `p=i+j-1>=D`; Pattern II is identical. Eliminating `a` between (1) and `D=bW-ae` gives

    b*((p+1)e-W)=D*((m+n)e-1).

Using `gcd(b,D)=1` proves the remaining divisibilities and degree identity. Since `b>=2` divides both `mn` and `(m+n)e-1`, the gcd exclusion follows. QED.

For fixed `(m,n,p)`, only finitely many `D=1,...,p` and divisors `b` of `m` or `n` survive, after which the actual vertex equations decide the candidates.

## Sharp local contact family

The alternatives are inhabited. For every `m>=2,e>=2`, put

    n=m*e-1, W=e-1, a=n-m, b=n, D=1, p=1,
    z=delta^b*t^a,
    f=1+z,
    g=sum_(k=0)^e c_k z^k,
    c_0=1,
    c_k=m*(e-k+1)/(m*k-1)*c_(k-1).

Then

    H=delta*t*f(z), K=t*g(z)

satisfy exactly `J(H,K)=t` with weights `m,n` and the required highest vertices. Thus local source-contact equations alone cannot be declared empty.

For example `(m,n,e,W)=(2,7,4,3)`, `(a,b)=(5,7)` gives

    g=1+8z+16z^2+(64/5)z^3+(128/35)z^4.

A polynomial starting-face lift exists in the literal `rho=3,h=1` chart, but its next source jet is

    J(Fstar,Gstar)-t = 2*delta*t + O(delta^2),

so descent plus the contact face does not replace the simultaneous source/mark equations at both endpoints.

**U2 mapping.** The theorem handles the local valuation/source part of (2) and includes nonprimitive strata in (3). It does not eliminate the original endpoint modes (1) or establish adapted collapse (4). Controller T1--T3 and all three H9 Theorem-7 H5 families remain unchanged.
