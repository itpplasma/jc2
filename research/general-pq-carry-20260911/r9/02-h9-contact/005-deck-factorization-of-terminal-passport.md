# R9-02 H9: deck factorization of the terminal passport

Status: **PROVED HERE from the reviewed R7 contact catalogue plus packet 004's terminal whole-defect hypotheses. This identifies the catalogue exactly; it is not an exclusion.**

## Statement

At a reviewed R7 terminal contact with primitive normal `(-a,b)`, let the `t`-normalized angular pair be

`h(u), k(u)`

with

`D (n h' k - m h k') = const != 0`, `deg h=mE`, `deg k=nE`.

For `b>=2`, R7 Theorem 4 gives one of two orientations:

- `epsilon=1`: `h=u f(X)`, `k=g(X)`, `X=u^b`, `b|n`, `deg f=(mE-1)/b`, `deg g=nE/b`;
- `epsilon=0`: `h=f(X)`, `k=u g(X)`, `X=u^b`, `b|m`, `deg f=mE/b`, `deg g=(nE-1)/b`.

For `b=1`, put `X=u`.

Assume additionally the exact terminal whole-defect datum of packet 004:

`B(u)=k(u)^m-Lambda h(u)^n`,

`deg_u B = I=(mn-m-n)E+1`.

Then:

1. `k^m/(Lambda h^n)` belongs to `C(X)`; equivalently the full terminal three-value map factors through the deck quotient `u -> X=u^b`.
2. `b` divides both

   `I=(mn-m-n)E+1` and `r=(m+n)E-1`.

3. With the reviewed R7 defect `Z=(p+1)E-W`, contact index `D`, and reduced long cycle `s=Z/D`,

   `r = b s`.

4. The quotient map is, up to inversion and a nonzero target scalar, exactly the reviewed R7 Belyi map:

   - `epsilon=1`: `k^m/(Lambda h^n) = Lambda^(-1) X^(-n/b) g(X)^m/f(X)^n`, the reciprocal of R7's `S=X^(n/b) f^n/g^m` up to scalar;
   - `epsilon=0`: `k^m/(Lambda h^n) = Lambda^(-1) X^(m/b) g(X)^m/f(X)^n`, R7's `S` up to scalar;
   - `b=1`: the two descriptions coincide with the unquotiented R7 map up to scalar/inversion.

Thus packet 004 does not introduce a second contact family: its full passport is precisely the degree-`b` pullback of the finite reviewed R7 catalogue. In particular a strategy that tries to exclude `b>=2` merely from the full passport is impossible without additional H6/global-source information.

## Proof

For `epsilon=1`, `b|n`; hence

`h^n = u^n f(X)^n = X^(n/b) f(X)^n`,

while `k^m=g(X)^m`. Therefore both terms of `B` and their quotient lie in `C[X]`/`C(X)`. The R7 degree condition `mE-1` divisible by `b`, together with `b|n`, gives

`I = mnE-mE-nE+1 == -(mE)+1 == 0 (mod b)`

and

`r=(m+n)E-1 == mE-1 == 0 (mod b)`.

For `epsilon=0`, `b|m`; now

`k^m=u^m g(X)^m=X^(m/b)g(X)^m`, `h^n=f(X)^n`.

The condition `nE-1` divisible by `b` gives

`I == -nE+1 == 0 (mod b)`, `r == nE-1 == 0 (mod b)`.

The formulas for the quotient map are then immediate.

Finally the reviewed R7 contact arithmetic is

`b Z = D((m+n)E-1)=D r`.

Since `s=Z/D`, division gives `r=b s`. This is also the ramification multiplication at `u=infinity` for the composite `u -> X=u^b -> P^1`: the quotient map has long cycle `s`, and the deck map has ramification `b` at infinity, producing packet 004's long cycle `r`.

For `b=1` there is no nontrivial deck quotient and the assertions are tautological.

## Consequence and route decision

**PIVOT TO FALLBACK B.** The exact passport and the R7 catalogue are compatible by construction. Therefore no honest completion can come from passport arithmetic alone. The next obstruction must use data absent from the contact ODE: the complete Keller/source rows and the transported H6 polynomial-image/endpoint marks. The global scalar passport/selected-defect notes are useful only insofar as their load-bearing claims are independently reconstructed on the actual pair.
