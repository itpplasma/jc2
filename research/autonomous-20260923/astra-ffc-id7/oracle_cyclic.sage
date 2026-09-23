from sage.libs.gap.libgap import libgap as gap
G=load('oracle-group').gap()
a=list(gap.GeneratorsOfGroup(G))[0]
H=gap.Subgroup(G,[a])
print('INDEX_CYCLIC',G.Index(H),flush=True)
print('ABINV',G.AbelianInvariants(),flush=True)
