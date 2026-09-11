# Odd beta5 balances reduce to a quadratic times a sixth power

11 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This is a beta5 consequence of the global odd-balance sixth-power theorem and
the saturated UFD parametrization. It treats the two odd balances `a=9`
(`rho=3`) and `a=15` (`rho=5`) simultaneously.

## 1. Saturated leading data

For beta5,s14 every primitive balance has

    G=D T^3,    r=D,    q=gamma D T,    n=(gamma^2/6)D T^2,
    deg D=2,   deg T=6,                                  (1)

with `D,T` as in `saturated-balance-ufd-parametrization.md`; the constant
factor `gamma` is irrelevant below. At odd `rho`, the sixth-power defect
theorem gives

    G=S^6 E,    E|D^5,    deg E in {2,8}.                 (2)

The last degree alternatives follow from `deg G=20`, `deg E<=5 deg D=10`
and `deg S=(20-deg E)/6`.

## 2. The quadratic defect cannot have a double root

Suppose `D` has one double root. Then `E` is supported on that one root and
has degree at most five. Hence (2) forces `deg E=2`. Every multiplicity of
`G` is then even: the double-root contribution is `2 mod 6`, while all other
factors have multiplicity divisible by six. Thus `G` is a proper square,
contradicting the primitive endpoint hypothesis. Therefore

    **D is squarefree.**                                (3)

## 3. Parity at the two defect roots

Let the two roots of `D` have multiplicities `M_1,M_2` in `T`. Every root of
`T` away from `D` has even multiplicity by (2). At a root of `D`, the
multiplicity in `G` is `3M_i+1`, so the residual exponent in `E` is

    1  if M_i is even,       4  if M_i is odd.           (4)

Consequently

    deg E = 2 + 3*(number of odd M_i).                  (5)

Since `deg E` is either 2 or 8, the number of odd `M_i` is 0 or 2.

If both `M_i` are odd, every multiplicity of `G` is even: the two defect roots
have exponent four and all other roots have exponent divisible by six. Again
`G` is a proper square, impossible. Hence both `M_i` are even.

All multiplicities in `T` are therefore even, so unique factorization gives

    T=U^2,    deg U=3,

and the leading family has the exact form

    **G=D U^6,    r=D,    q=gamma D U^2,
    n=(gamma^2/6)D U^4.**                                (6)

The defect `D` is squarefree and is the sole non-sixth-power factor.

## 4. Marked-root consequence and scope

The marked endpoint condition `(w-kappa)^4|G` now forces

    U(kappa)=0,                                          (7)

because each root of squarefree `D` contributes only one copy to `G`.
Thus every odd beta5 survivor has a cubic `U` carrying the marked root and a
squarefree quadratic `D` satisfying the depressedness relation for `D U^6`.

This is one common factor family for both odd balances, not two unrelated
coefficient systems. The theorem does not yet exclude it: the next hatted jet
or opposite-end condition must still rule out (6), and even balances are
unaffected.

