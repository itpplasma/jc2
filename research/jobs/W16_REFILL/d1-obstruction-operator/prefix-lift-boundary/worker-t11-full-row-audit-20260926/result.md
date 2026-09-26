# Full row audit of the variable-P `t^11` control

**Result: exact narrowing for one complete variable-P member.** The `t^11`
identity was tested on the same complete pair against every required power row,
Jacobian row, literal membership row, and endpoint available in this carrier.
The pair is not a source: several exact power rows fail, and its Jacobian is
nonconstant. This does not yield a uniform exclusion for the common-root class.

The frozen pair and notation are those in
`../worker-variable-pair-t11-20260926/result.md`:
`H=s^6*t^3+t^2`, `c=s^3*t+s`, `E=s^2*t*c^3`,
`P=H^2+E+(st)^4+c`, and `Q=H^3+(3/2)HE+t`.
This keeps `(d,h,k)=(3,2,3)`, the full degrees `(6,9)`, the first-face
coefficients `A_1=2s^6`, `B_1=3s^12`, `U=1`, and
`A_2=1+s^4+s^11`. Thus
`V=(A_2-U^2)/(2s^6)=s^-2/2+s^5/2` and
`V_inf=u^3 V(1/u)=1/(2u^2)+u^5/2`; both allowed principal-part components
are nonzero.

The exact power law for this carrier is `W=Q^2-P^3` with required
`deg_t(W)<=w=3*(2*3-2-3)+2=5`. Reproducer `audit.py` prints every nonzero
coefficient polynomial in the prohibited rows `W_j=[t^j]W`, for
`j=18,...,6`. The omitted rows `W_18,W_17` are exactly zero, but every row
`W_16,...,W_6` is nonzero (the complete polynomials are in the reproducer
output). In particular, `W_16=-3s^28` and the tested row is
`W_11=-9s^31-15s^28-6s^26-(81/2)s^24-6s^21-(9/2)s^20-18s^19-45s^17-
18s^15-18s^13`. The actual pair fails first at `W_16`; this row audit does
not confuse the actual `W_11` with the recursively forced formal coefficient
`q_2`.

For `J=P_s Q_t-P_t Q_s`, required source rows are `J_0=const!=0` and
`J_j=0` for `j>=1`. The exact rows `J_0,...,J_12` are all printed by
`audit.py`. They give `J_0=1`, while each `J_1,...,J_12` is nonzero;
examples are `J_1=3s^2+5s^4` and `J_12=-36s^21`. Thus the exact Jacobian is
nonzero but not constant. The full literal membership computation checks all
canonical `H_j` rows: `0<=j<=6` for `P` and `0<=j<=9` for `Q`; none has a
negative power. The two checked endpoints are `J_0=1` and
`W_5=-36s^19-105s^17-15s^15+3s^11-6s^10-12s^8+9s^7-6s^6-6s^4`.

For the requested `t^11` formal identity, the exact recursion in the prior
reproducer imposes `q(z)^2=p(z)^3 mod z^13`, uniquely forcing
`B_i=s^18[z^i]p(z)^(3/2)` over `C(s)`. On this same `P`, the forced `q_4`
already has a pole `-3s^-4/8` at the `t^13` row; the forced `q_2` also has
negative powers, including `-3s^-16/8`. Hence the formal prefix is not a
polynomial `Q` for this fixed `P`. The actual pair's nonzero `W_11` is a
separate direct row failure.

This audits one point of the allowed variable-P class, with all same-pair
rows retained. It proves neither that a variable-P lift exists nor that all
class points fail. No finite prefix is treated as an all-order lift; no
source-to-cover transfer, chart-admission result, or W16 conclusion follows.

Reproduce with `python3 audit.py`; it first runs all exact assertions in the
source verifier and then prints the complete nonzero prohibited-power and
Jacobian rows. Freeze provenance records the exact base, input hashes, and
artifact digest.
