f := FreeGroup(2);;
rels := [f.1*f.2*f.1^-1*f.1^-1,
f.1*f.2^-1];;
G := f/rels;;
comp := [1, 1];;
