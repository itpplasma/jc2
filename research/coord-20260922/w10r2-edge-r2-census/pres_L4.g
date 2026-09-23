ngens := 3;;
f := FreeGroup(ngens);;
famf := ElementsFamily(FamilyObj(f));;
relext := [
  [3, 1, 2, 1, 3, 1, 2, 1, 3, 1, 2, 1, 3, 1, 2, -1, 3, -1, 2, -1, 3, -1, 2, -1, 3, -1, 2, -1],
  [3, -1, 2, -1, 3, -1, 2, -1, 1, 1, 2, 1, 3, 1, 2, 1],
  [3, -1, 2, -1, 1, 1, 2, 1, 3, 1, 2, -1, 1, -1, 2, 1],
];;
relators := List(relext, e -> ObjByExtRep(famf, e));;
