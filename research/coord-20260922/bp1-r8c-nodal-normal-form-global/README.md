# Bounded nodal Keller-system computation

**Status:** the literal characteristic-zero degree-(4,6) ansatz below is
impossible by an imported low-degree Keller theorem and an explicit collision.
The saved Groebner computation is `EXACT-COMPUTATION-SCOPED` over `F_65521`;
it is a calibration, not the characteristic-zero proof. Arbitrary row-8c
admission and higher-degree nodal forms remain **OPEN**.

## Exact system and scope

`gen.py` encodes

```text
P = u^2 + f A,       Q = u^3 + u + f B,
deg_total(P) <= 4,   deg_total(Q) <= 6,
P_f Q_u - P_u Q_f = 1.
```

It uses generic total-degree coefficient polynomials `A` and `B`, giving 31
variables and 43 coefficient equations. This is a literal ansatz in the
displayed coordinates with `eta=kappa=1`; it does not show that an arbitrary
row-8c source admits this normal form. The `.ms` files contain the complete
equation lists in their variable order. There is no saturation, localization,
or denominator clearing beyond those displayed equations.

## Characteristic-zero bounded exclusion

The primary-text-checked [GGHV 2022, Theorem 2.1](https://arxiv.org/abs/2204.14178)
states that a noninvertible plane Keller pair has maximum component degree
at least 125, except possibly degree pair `(72,108)` or its reversal.
The local copy `research/autonomous-20260923/gghv-per-pair-scope-repair-low/sources/2204.14178v1.pdf`
has this statement on printed page 2. In particular, a complex Keller pair
of degrees at most `(4,6)` would be a polynomial automorphism. But the
displayed ansatz has

```text
(P,Q)(f=0,u=i)=(-1,0)=(P,Q)(f=0,u=-i),
```

at two distinct complex source points. It cannot be injective, hence cannot
be a Keller pair. This argument settles only the literal bounded ansatz;
it does not supply a rational Nullstellensatz certificate for the encoded
coefficient ideal, nor a degree bound for arbitrary row-8c sources.

## Replayed finite-field result

Using `/usr/bin/msolve` 0.10.1, this bounded command exited zero:

```sh
timeout 120 msolve -f sys_d4_6_p65521.ms \
  -o ms_d4_6_p65521_g2_replay.out -g 2 -v 1
```

The output records 31 variables, 43 equations, grevlex order, and a reduced
Groebner basis with the single element `1` over `F_65521`. Hence the coefficient
ideal for this exact normalized ansatz is the unit ideal over `F_65521`; it has
no solution over the algebraic closure of that field. The fresh run is retained
in `ms_d4_6_p65521_g2_replay.log` and `ms_d4_6_p65521_g2_replay.out`; the
original solver output and basis are also retained as `ms_d4_6_p.out` and
`ms_d4_6_p_gb.out`.

Input provenance:

```text
gen.py                  0223bfa941eb43d532580704cf287c21968ac2054d063c986c8d20d903212918
sys_d4_6_p65521.ms      8587000f28ab3edf00e089e3852799c2db6ed4f73203eb388d44bc9d68061493
```

The equations use integer coefficients, and `65521` is prime and exceeds the
normalization characteristics 2 and 3. This result is only in characteristic
65521. A unit ideal modulo one prime does not imply a unit ideal over `Q` (for
example, `(p*x-1)` is a unit ideal modulo `p` but has characteristic-zero
solutions).

## Characteristic-zero output and non-claims

The saved rational-input solver output is `[-1]`; the Singular runs timed out
at 120 seconds. Neither record is a saved rational Nullstellensatz certificate.
There is an additional mode distinction: the local msolve 0.10.1 help says
`-g 2` prints the Groebner basis for the **first prime characteristic**. On a
characteristic-zero input, the fresh `-g 2` log records `Initial prime =
1217963053`; its one-element output is retained as
`ms_d4_6_char0_input_g2_first_prime.out`. Despite that file's
`field characteristic: 0` header, this mode is not a characteristic-zero
Groebner-basis certificate.

Thus the **solver output** does not establish characteristic-zero emptiness;
the preceding literature-plus-collision argument does. This packet does not
exclude larger degree bounds or admit arbitrary row-8c sources to this
ansatz. It gives no JC2 proof or counterexample. The
reviewed nodal conductor identities and scalar aggregate no-go remain in
`research/autonomous-20260923/campaign-row8c-nodal/proof.md` and
`review-astra/review.md`; this computation does not supersede them.
