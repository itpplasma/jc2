# Independent Luna Max review — generic time dichotomy

## Verdict

`PASS WITH SCOPE`.

Frozen against `main@8442c3711c0b8d1f256b118c5be1db0337abd368`.

Inputs:

- `03-generic-time-dichotomy.md` (`sha256=f55bc69adb8e63cf0d01af48db40852a3215172ae5ee375d25bf6198c2764618`)
- `check_generic_time_dichotomy.py` (`sha256=fc0a2981d61542ca8ec8478a1d4c96808f747dbab593290e9aabc10d6472875a`)
- existing Sonnet review (`sha256=88c8e21558c3582e3fbdfd4da71471acd36c358e1e717a478a518701128a69ed`)
- independent replay script (`sha256=9c811c3eed39f095ba138d12f4416d5ca6817d2b688c15f39a9a775ea20e8588`)

Replay:

```text
status: PASS
assertions: 13
```

Under `trdeg_C(P) C(x,y)=1`, `ker(delta)=C(P)`, and the stated polynomial
submersion hypotheses, contraction gives the unique canonical form
`eta_P=-dx/P_y=dy/P_x`, and `J(P,R)=1` is equivalent to `eta_P=dR`. Once a
rational time is supplied, the reviewed principal-part/CRT argument gives the
second-stage criterion: componentwise vertical polar classes must vanish
modulo the diagonal for polynomial descent. The quadratic and independent
cubic controls have nonzero residues and therefore no rational time.

The source-uniform bridge remains open: the packet does not prove exactness of
`eta_P` or vanishing of the vertical polar class for a general RNS survivor.
The result is not a polynomial inverse or JC2 closure, and the second stage
does not apply to arbitrary critical `P` without its hypotheses.
