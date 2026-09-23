import time
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup, low_index_subgroups

F, x0, x2, x3 = free_group("x0, x2, x3")

relsB = [
    x0**-1*x3*x0*x3**-1,
    x3*x2**-1*x3**-1*x2**-1*x0**-1*x2*x0*x2*x3*x2*x3**-1*x2**-1,
    (x0*x2*x3)**2*x2*(x3**-1*x2**-1)**2*x0**-1*x3**-1*x2**-1,
    x0**-1*x2*x3*x2*x3**-1*x2**-1*x0*x2*x3*x2*x0**-1*x2**-1*x3**-1*x2**-1,
]

GB = FpGroup(F, relsB)
t0 = time.time()
subs = low_index_subgroups(GB, 9)
print(f"sympy low_index_subgroups(GB,9): {len(subs)} total up to index 9, {time.time()-t0:.1f}s")
for c in subs:
    n = c.n  # degree of the coset table = index of subgroup
    print(" index", n)
