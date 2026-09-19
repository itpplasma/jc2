# R30 note 38 — q=3 `[2,2,1,1]` distinct-value asymmetric `g5/g6/g7` filter

19 September 2026. **EXACT-COMPUTATION-SCOPED; independent Luna review
required.** This is a closure of one fixed generic stratum only.

## Necessary system

In the literal packet-13 q=3, `ell=0`, `r=2` `[2,2,1,1]` profile on the
generic interpolation chart `S != 1`, retain

```text
D = T*P*(1-S+P)*(S^2-4*P)*(S-1)*L != 0,
```

where `L` is the literal residual scalar numerator. The reviewed note 34
bridge shows that on the distinct-critical-value stratum `K0 != K1`, the
fixed 24-unit budget forces `g5=g6=0` at both marked roots and forces `g7=0`
at at least one of them. No stronger contact range is used.

The checker reconstructs the literal bands from note 24, solves the critical
graphs through their cubic jets, and forms the numerator equations

```text
g5(a)=g6(a)=g7(a)=g5(a+1)=g6(a+1)=0,
```

and the root-exchanged system with `g7(a+1)` in place of `g7(a)`. It then
adds `z*D-1` and runs exact characteristic-zero `msolve` in the variables
`(z,a,S,P,T)`. Both systems return `[-1]`.

The raw equation fingerprints are

```text
             root a                         root a+1
g5       (15,193,(4,9,10,2))             (15,235,(4,9,10,2))
g6       (22,780,(6,13,15,3))            (22,865,(6,13,15,3))
g7       (23,993,(6,14,16,3))            (23,1289,(6,14,16,3)).
```

Thus, at this exact fixed packet scope, no legal generic `S != 1` source can
satisfy the later-contact necessities on the `K0 != K1` stratum. The result
does not classify `K0=K1`, rank-drop/degree-drop charts, other partitions or
passports, or unrestricted JC2.

Verification:

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_asymmetric_g567_filter.py
```
