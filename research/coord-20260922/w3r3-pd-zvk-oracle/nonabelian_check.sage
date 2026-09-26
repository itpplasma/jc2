import sys
sobj = sys.argv[1]
maxidx = int(sys.argv[2]) if len(sys.argv) > 2 else 8
G = load(sobj)
Gg = G.gap()
print('gens', Gg.GeneratorsOfGroup())
found = False
L = libgap.LowIndexSubgroupsFpGroup(Gg, maxidx)
print('num low-index subgroups up to index', maxidx, ':', len(L))
for H in L:
    n = int(libgap.Index(Gg, H))
    if n < 2:
        continue
    h = libgap.FactorCosetAction(Gg, H)
    I = libgap.Image(h)
    if bool(libgap.IsAbelian(I)):
        continue
    sz = int(libgap.Size(I))
    print('  index', n, 'image size', sz, 'transitive S_%d-type image, nonabelian: True' % n)
    found = True
    if n <= 6:
        break
print('NONABELIAN QUOTIENT FOUND:', found)
