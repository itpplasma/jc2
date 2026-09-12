# Delayed R-jets defeat first-row bracket transport

12 September 2026. AUTHOR PROOF / EXACT NEGATIVE CONTROL; independent review
pending. Original unrestricted JC2 remains OPEN.

This is distinct from the extra-`H` control: here `H` is fixed and the first
remainder itself has a variable jet. It shows that the first bracket row can
vanish on a zero-resultant, nonsquare stratum even when the square equation is
solved exactly. The next row is the first obstruction for this family.

## 1. Exact square system

Let `W(w)` be nonconstant and squarefree, `Y=x^m`, and choose `gamma^3=36`.
Set

    H=G=W,
    r=W^7,
    q=gamma*W^5,
    n=(gamma^2/6)*W^3,

and put

    u=W^2+cW,
    s=(gamma/2)(cW^5+W^6),
    U=n+Y*u,
    R=r+Y*s,
    Q=(U^2-Y^2*R)/W.                                  (1)

The quotient `Q` is polynomial and

    U^2=H*Q+Y^2*R.                                      (2)

The leading saturation relations are `n^2=Hq` and
`q^3=36H r^2`. Also `Res_w(H,r)=0`; squarefreeness of `W` makes `r=W^7`
nonsquare and `H=W` non-proper-power.

## 2. First row zero, second row nonzero

Use the normalized balanced bracket with `delta=rho=2m`; its scalar order is
`k=5delta-3rho=4m`. Since `x*d/dx=mY*d/dY`, direct exact expansion gives

    [x^m]B=0.                                           (3)

The next row is

    [x^(2m)]B
      =-(gamma^2*m/3)
        (3c^2+8cW-6W^5+5W^2)W^3W'.                   (4)

It is nonzero for every nonconstant `W`: the displayed polynomial factor
cannot vanish identically because its leading term is `-6W^5`, and `W'` is
nonzero in characteristic zero. Thus the first bracket row is not a
universal obstruction when delayed `R` jets are retained.

## 3. Exact boundary

This family does not satisfy the full higher bracket system, both endpoint
jets, source-equivariant higher jets, or original-plane descent. It is not a
Keller pair. It refutes only the implication that leading saturation, a first
square row and a first bracket row force first-jet alignment. The missing
universal theorem must control delayed `R` transport at the first nonzero
defect order, including zero-resultant components and subsequent endpoint/
descent coupling.

Replay:
`check_delayed_r_jet_bracket_countercontrol.py`.
