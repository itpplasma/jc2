from sage.libs.gap.libgap import libgap as gap
G=load('oracle-group').gap()
print('ABELIAN',G.IsAbelian(),flush=True)
print('ABINV',G.AbelianInvariants(),flush=True)
