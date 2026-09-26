# Q3 computation receipt

The computations began at `7a64bc9b6f2e787069f13407053c52b011b05fa5` and
continued as the shared branch advanced. The packet is frozen separately
against the exact base and source hashes in `freeze.json`; its exact result is
the narrow route obstruction below. All local exact computations were bounded
by `timeout 120`.

* `timeout 120 sage q3_field_check.sage`: exit 0. Q3 is irreducible over Q; its real roots
  include `6.48359861020500...` and `11.7094413064989...`; exactly one root
  lies in `(6.48,6.49)`. It also verifies `gcd(p',q')=t^2-t+1` in `Q[a,t]`
  and `Q3(28/3) != 0`, so the two persistent bad points and nonzero protected
  coefficient hold throughout the Q3 orbit. At the selected root,
  `nu_1=112-12a>34.12`.
* `timeout 120 Singular -q q3_shear_singular.sing`: exit 0. From the direct sheared normalization
  resultant over Q(a), with `a` in Q3, Singular reports resultant degree 14,
  discriminant-resultant degree 37, squarefree degree 21.
* `timeout 120 Singular -q generic_shear_singular.sing`: exit 0. At `a=2`, the direct Singular
  computation reports resultant degree 14, discriminant-resultant degree
  37, squarefree degree 23.
* `timeout 120 sage check_second_projection.sage "12416000000/17739,-24217600000/53217,2166400000/17739,-307424000/17739,73045600/53217,-113480/1971,1" Q3`: exit 0. Sage's independent NumberField
  computation reports degree 37 and squarefree degree 21 at Q3.
* `q3_full_zvk.sage`: exit 124 at 120 seconds. It reported the exact
  x-discriminant pattern `[(1,1),(1,6),(2,3),(7,2)]` before the full
  monodromy computation stalled. No group claim follows.
* `timeout 120 sage q3_stage1.sage Q3 0 12416000000/17739 -24217600000/53217 2166400000/17739 -307424000/17739 73045600/53217 -113480/1971 1`: exit 0 in 107.5 seconds. It reported fibre degree 4,
  11 critical values, and 34 geometric-basis segments, and saved
  `st1_Q3.sobj`.

The shear count is an exact no-go certificate for the second-projection
Lemma-LC shortcut. The staged group job remains a distinct, unfinished
computation.
