# Independent Luna review: joint-mate quadratic row 8c exclusion

23 September 2026. `INDEPENDENT-PASS-WITH-SCOPE`.

## Frozen inputs

- Base commit: `bc23880c997662400e5386959a6b1d0b6f54e868`.
- Candidate proof: `proof.md`, SHA256
  `b4726d358805907429074c9123d016e6e24abc9b0c5269a36a74d43ca64379d7`.
- Candidate patch SHA256:
  `ed695789a5f1fed08a9835d56d4781c530487222d93d5cd0d04e5265611e0bb3`.
- Independently read the closest hostile control, the P-only submersion
  at `row8c-quadratic-critical-low/proof.md`, and the reviewed E1
  correction it consumes.

## Decision and scope

The algebraic theorem is valid: if
`P=A(f)u^2+B(f)u+C(f)`, with `deg A=8`, `ord_0 A>=5`, and
`B(0)!=0`, and if both `P` and a polynomial mate `Q` are regular after
the same substitution `f=z^-1`, `u=h(f)+f^-4 w`, then their Jacobian
cannot be a nonzero constant. The proof covers every finite degree of
`Q`. Its adapter validly excludes the marked `z=(0,3,1)` case whenever
the actual original plane supplies the specified chart and the reviewed
E1/E2 and twig data. It does not prove that every abstract row-8c twig
supplies that chart; no universal row-8c or JC2 conclusion follows.

## Decisive bridges reconstructed

1. The coefficient of `u^(n+1)` in the Jacobian is
   `n A' q_n - 2 A q_n'`. Thus `(q_n^2/A^n)'=0`. For odd `n`, every
   valuation of `A` is even, so `A` is a square. For even `n=2m`,
   `q_n=c A^m`; subtracting `c P^m` lowers mate degree without changing
   the Jacobian or same-chart regularity. Repetition must reach odd
   degree: degree zero gives either zero Jacobian or a nonconstant
   linear polynomial in `u`. This descent has no degree cutoff.

2. With `a^2=A`, `t=P`, `v=a u+B/(2a)`, and
   `R=C-B^2/(4a^2)`, one has `t=v^2+R`. The generic fibre is quadratic
   over `C(f,t)`, since `t-R` has a simple zero as a rational function
   of `t`; hence `1,v` are independent. Reducing powers of `v` gives
   `Q=E(f,t)+vS(f,t)` with coefficients in `C[f,a^-1,t]`.
   Differentiation along `t` gives `E_f=0` and
   `(t-R)S_f-(R'/2)S=-k/(2a)`. The signs and factor `2a` agree with
   `P_u=2av` and `J=-P_u(dQ/df)|_t`.

3. At each root `alpha` of `a` with `B(alpha)!=0`, the formal implicit
   function theorem gives a retained branch `u_0` regular at `alpha`.
   There `v` has pole order `ord_alpha(a)`, while the original
   polynomial `Q(f,u_0)` and `E(t)` are regular. Therefore `S` vanishes
   to at least that order. This includes the repeated root at zero.
   The only possible other root is the simple root `r` in
   `a=d f^3(f-r)`. If `B(r)=0`, then `B/a`, `R`, and `R'` are regular
   there, while `-k/(2a)` has a simple pole. Any pole of `S` creates a
   strictly higher-order pole through `(t-R)S_f`; regular `S` leaves
   the left side regular. Both contradict the equation. Thus either
   the theorem is already contradicted or all finite poles are removed
   and `S(0,t)=0`.

4. At infinity, write `a(1/z)z^4=alpha(z)`, a unit. Regularity of
   `P` in `C[z,w]` makes its linear `w` coefficient `2 alpha eta`
   regular, where `v=alpha w+eta`; hence `eta` is regular. Its constant
   coefficient makes `R` regular. Divide the regular polynomial
   `Q(z,w)` by `P(z,w)-t` over `C(t)[[z]][w]`. The divisor's leading
   coefficient `alpha^2` is a unit, so finite polynomial division
   introduces no negative powers of `z`; the remainder is
   `r_0+r_1 w`. Since `w=(v-eta)/alpha`, its `v` coefficient is
   `r_1/alpha`, which by uniqueness is `S`. Therefore `S` is regular
   at infinity. With no poles on `P^1_{C(t)}`, `S` is constant in `f`;
   its zero at `f=0` forces `S=0`, contradicting the differential
   equation.

5. In the marked adapter, `d_u P=2` follows from E2 and `z_1=0`;
   the E3/N monomial valuations force `ord_0 A>=5` and `B(0)!=0`.
   The corrected E1 face theorem makes its nonzero degree-at-most-two
   residue a square with double zero at `lambda=l`, hence a nonzero
   quadratic. Its `lambda^2` coefficient is `A(z^-1)z^6`; pole order
   two and nonvanishing of that face force `deg A=8`. The blow-up
   `lambda=l+zw` gives exactly `u=h(f)+f^-4w`. For each original
   polynomial, regularity at generic `M` makes every Laurent
   coefficient in `z` nonnegative, so the theorem's joint regularity
   hypothesis applies for arbitrary lawful `beta`.

## Controls and limits

The P-only control `P=f^8u^2+bu+c` meets the P-side bounds but is a
global submersion. This proof does not incorrectly reject it as a
P-only critical-point argument: it says no polynomial mate regular at
the same `M` can have constant nonzero Jacobian. That is consistent
with the independently checked fact that every such mate contracts
`u=0`, and the control is not Keller data. A coordinate Keller pair
falls outside the quadratic and joint-regularity hypotheses.

The essential dimension-two input is the quadratic generic `P`-fibre
and the two-variable Jacobian differential equation on it, together
with the same marked infinity chart for both original-plane
polynomials. The three-dimensional normalization control in
`docs/control-normalization.md` has neither this quadratic fibre nor
this two-variable differential equation, so the argument makes no
claim about its invertibility.

No invalid bridge found within the stated scope. The remaining
applicability question is whether a specific actual row-8c source
provides this exact marked chart; the proof explicitly leaves that
obligation open.
