# x0 = (1.3912509448223735-1.638254587446637j)  r = 0.04979389266966339  bad = [(-1+0j), (-0.66667+0j), 0j, (0.21776+0j), (-1.10179-0.63825j), (-1.10179+0.63825j)]
# loop (0.217755+0j) braid s2s2
# loop 0j braid S2s1s2
# loop (-1.101792+0.638255j) braid S2s3s2s2S3s2
# loop (-0.666667+0j) braid S2s3s3s3s2
# loop (-1+0j) braid S2S1S3s1s1s3s1s2
# loop (-1.101792-0.638255j) braid S2S1S3s2s2s3s1s2
# labels (component of g1..g4): [1, 2, 1, 2]
F := FreeGroup(4);; g := GeneratorsOfGroup(F);;
rels := [];;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
Append(rels, List([1..4], k -> g[k]^-1*img[k]));;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[2]^-1*g[3]*g[2], g[2]], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
Append(rels, List([1..4], k -> g[k]^-1*img[k]));;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[2]^-1*g[3]*g[2], g[2]], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[4], g[4]*g[3]*g[4]^-1], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[3]^-1*g[4]*g[3], g[3]], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
Append(rels, List([1..4], k -> g[k]^-1*img[k]));;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[2]^-1*g[3]*g[2], g[2]], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[4], g[4]*g[3]*g[4]^-1], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[4], g[4]*g[3]*g[4]^-1], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[4], g[4]*g[3]*g[4]^-1], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
Append(rels, List([1..4], k -> g[k]^-1*img[k]));;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[2]^-1*g[3]*g[2], g[2]], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[1]^-1*g[2]*g[1], g[1]], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[3]^-1*g[4]*g[3], g[3]], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[4], g[4]*g[3]*g[4]^-1], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
Append(rels, List([1..4], k -> g[k]^-1*img[k]));;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[2]^-1*g[3]*g[2], g[2]], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[1]^-1*g[2]*g[1], g[1]], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[3]^-1*g[4]*g[3], g[3]], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[4], g[4]*g[3]*g[4]^-1], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
Append(rels, List([1..4], k -> g[k]^-1*img[k]));;
G := F/rels;; lab := [1, 2, 1, 2];;
