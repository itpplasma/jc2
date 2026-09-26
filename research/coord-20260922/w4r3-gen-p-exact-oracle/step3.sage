# INCOMPLETE STUB, not run to completion, not a result. Left for the next worker.
# Goal: repeat step1/step2 for w4r2's curve A (degree 4), then pin down braid_monodromy's
# base-point/path convention (see proof.md "concrete next step") via the permutation-of-braid
# gate before trusting any Stallings-folding output built from the returned words.
from sage.schemes.curves.zariski_vankampen import braid_monodromy
Rxy.<x,y> = QQ[]
Rfull.<T> = Rxy[]
p = T**4 - 4*T**3 - 12*T**2
q = T**5 - Rfull(5)/2*T**4 - Rfull(10)/3*T**3 + Rfull(5)/2*T**2   # curve A, w4r2 sec.4
res = (y - q).resultant(p - x)
f2 = Rxy(res)
print("f2 degree in y:", f2.degree(y), "(should be 4, matching n=4)")
# NEXT: bm = braid_monodromy(f2); match discriminant points to critical values
# {-5,0,-32} and the 4 ordinary node x-values from w4r2 sec.4; check permutation gate.
