# No native bracket-one mate for the asymmetric q-cubed family

26 September 2026. Exact all-degree no-go in the native B2 ring for the
candidate family recorded in
`research/jobs/POISSON/native-candidate-admission/chart-asymmetric/low-first-20260926/result.md`.

Let `B2=C[q,w,r]/(q^2*r-w(w-1))`, `T=w(w-1)`, and

```text
F = q^(-2)H + qK + q^3L,
H=lambda*T*w^2,  lambda!=0,
K=a(w-u)^2+b,
L=c(w-v)^2+d, c!=0.
```
Here `q^(-2)H=lambda*r*w^2` is native. Assume, for contradiction, a finite
Laurent element `G=sum_j q^j g_j(w)` of B2 satisfies `{F,G}=kappa` with
`kappa!=0`. Every `g_j` is a polynomial, and native membership also imposes
`T^max(0,ceil(-j/2)) | g_j`.

The exact coefficient equation, with `j=ell+1`, is

```text
D_j(g_j)=R_j,
D_j=-2H*d/dw-jH',
R_j=-K*g'_(j-3)+(j-3)K'*g_(j-3)
    -3L*g'_(j-5)+(j-5)L'*g_(j-5)+kappa*[j=1].
```
It follows directly from
`{q^i A,q^j B}=q^(i+j+1)(iAB'-jA'B)` in the localization, so every row is an
identity in `C[w]`.

First reduce the highest q-exponent without imposing any support cutoff.
For positive `n=max{j:g_j!=0}`, the unique top row has exponent `n+4>0`,
so it is not the constant bracket row and gives
`3L*g'_n-nL'*g_n=0`. Its nonzero solutions are `g_n=C L^(n/3)`. Because L
is a nonconstant quadratic, polynomiality forces `n=3m` with `m>=1`:
when `d!=0` its roots are simple, and when `d=0` its root has multiplicity
two, which still forces `3|n`. Thus `g_n=C L^m`. The unique top Laurent
term of `F^m` is `q^(3m)L^m`. Replacing `G` by `G-CF^m` cancels that term
and preserves `{F,G}=kappa`, since `{F,F^m}=0`. The new element is still in
B2 and has strictly smaller top exponent. It cannot be zero because its
bracket is still nonzero. Repeating this finite descent produces a nonzero
mate representative whose top exponent `n` is at most zero.

The nonpositive top cases must retain the constant-row exception. If
`n=-1,-2,-3`, the unique top exponent `n+4` is positive and its zero row
forces `3L*g'_n-nL'*g_n=0`; its nonzero rational solutions are
`C L^(n/3)`, which have poles and cannot be polynomial. If `n<=-5`, the
whole bracket has q-exponents at most `n+4<0`, so it cannot equal a nonzero
constant. If `n=-4`, the unique top term is exactly the constant bracket
row and the equation is `3L*g'_-4+4L'*g_-4=kappa`. For a nonzero polynomial
`g_-4` of degree e and leading coefficient z, the left side has degree
`e+1` with leading coefficient `c*(3e+8)*z`; it cannot be a nonzero
constant. The zero polynomial also forces `kappa=0`. These cases rule out
all negative top exponents. Therefore the normalized mate has top exponent
exactly zero, with `g_j=0` for `j>0` and `g_0` constant.

Now use rows `j=4,3,2` of the exact recurrence. Since all positive `g_j`
vanish and `g_0` is constant, they reduce successively to

```text
3L*g'_-1 + L'*g_-1 = 0,
3L*g'_-2 + 2L'*g_-2 = 0,
3L*g'_-3 + 3L'*g_-3 = 0.
```
Their rational solutions are respectively constant multiples of
`L^(-1/3)`, `L^(-2/3)`, and `L^(-1)`. Each has a pole at a root of L (for
d=0 the root is double), so polynomiality forces
`g_-1=g_-2=g_-3=0`.

Row `j=1` consequently becomes

```text
3L*g'_-4 + 4L'*g_-4 = kappa.
```
If `g_-4` is a nonzero polynomial of degree e and leading coefficient z,
the left side has degree e+1 with leading coefficient
`c*(3e+8)*z`, which is nonzero in characteristic zero. It therefore cannot
be the nonzero constant `kappa`. If `g_-4=0`, the equation gives
`kappa=0` directly. Both cases contradict `kappa!=0`.

**Conclusion.** This entire finite family has no bracket-one mate in B2,
for all allowed `lambda,c` and all K,L profile parameters above. The argument
uses exact all-row identities plus finite polynomial-in-F normalization; it
uses no mate-degree bound, finite jet, or localization of the sought mate.
The family has a whole-plane polynomial decoder as recorded in its source
result, but this proof excludes native B2 mates only; it does not rule out an
arbitrary plane mate that fails to descend to B2. It is not an unrestricted
JC2 result. Fresh independent Luna review is required before promotion.

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`. The accompanying
`no-go-freeze.json` records hashes for this proof and its candidate input.
