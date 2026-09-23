# x0 = (-0.5-3j)  r = 0.1  bad = [(-1+0j), 0j]
# loop 0j braid s1s1S1
# loop (-1+0j) braid s1s1
# labels (component of g1..g2): [1, 1]
F := FreeGroup(2);; g := GeneratorsOfGroup(F);;
rels := [];;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..2]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..2]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[1]^-1*g[2]*g[1], g[1]], g{[3..2]})));;
Append(rels, List([1..2], k -> g[k]^-1*img[k]));;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..2]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..2]})));;
Append(rels, List([1..2], k -> g[k]^-1*img[k]));;
G := F/rels;; lab := [1, 1];;
