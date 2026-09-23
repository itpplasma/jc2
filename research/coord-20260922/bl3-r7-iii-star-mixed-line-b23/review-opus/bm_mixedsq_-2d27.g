# x0 = (-0.9770833333333332-3j)  r = 0.010416666666666685  bad = [(-1.04167+0j), (-1+0j), (-0.66667+0j), 0j]
# loop 0j braid s2s1s3s2S3s2s3S2S3S1S2
# loop (-0.666667+0j) braid s2s3s1s2s1s2s1s2s1S3S2
# loop (-1+0j) braid s2s3s3S2
# loop (-1.041667+0j) braid s2s2
# labels (component of g1..g4): [2, 1, 2, 1]
F := FreeGroup(4);; g := GeneratorsOfGroup(F);;
rels := [];;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[4], g[4]*g[3]*g[4]^-1], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[3]^-1*g[4]*g[3], g[3]], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[4], g[4]*g[3]*g[4]^-1], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[2]^-1*g[3]*g[2], g[2]], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[3]^-1*g[4]*g[3], g[3]], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[1]^-1*g[2]*g[1], g[1]], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[2]^-1*g[3]*g[2], g[2]], g{[4..4]})));;
Append(rels, List([1..4], k -> g[k]^-1*img[k]));;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[4], g[4]*g[3]*g[4]^-1], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..0]}, [g[2], g[2]*g[1]*g[2]^-1], g{[3..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[3]^-1*g[4]*g[3], g[3]], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[2]^-1*g[3]*g[2], g[2]], g{[4..4]})));;
Append(rels, List([1..4], k -> g[k]^-1*img[k]));;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[4], g[4]*g[3]*g[4]^-1], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..2]}, [g[4], g[4]*g[3]*g[4]^-1], g{[5..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[2]^-1*g[3]*g[2], g[2]], g{[4..4]})));;
Append(rels, List([1..4], k -> g[k]^-1*img[k]));;
img := ShallowCopy(g);;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
img := List(img, u -> MappedWord(u, g, Concatenation(g{[1..1]}, [g[3], g[3]*g[2]*g[3]^-1], g{[4..4]})));;
Append(rels, List([1..4], k -> g[k]^-1*img[k]));;
G := F/rels;; lab := [2, 1, 2, 1];;
