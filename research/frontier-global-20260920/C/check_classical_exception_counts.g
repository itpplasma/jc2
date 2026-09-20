# Imported-data oracle, not a maximal-subgroup completeness proof.
LoadPackage("ctbllib");;
for row in [["U3(7)",2107],["L3(9)",7371],["U3(3)",63],["L3(3)",117]] do
  tab := CharacterTable(row[1]);;
  sizes := SizesConjugacyClasses(tab);;
  orders := OrdersClassRepresentatives(tab);;
  involutions := 0;;
  for j in [1..Length(orders)] do
    if orders[j]=2 then involutions := involutions+sizes[j]; fi;
  od;
  if involutions<>row[2] then Error("involution-count mismatch"); fi;
  Print(row[1],": involutions=",involutions," PASS\n");
od;
if not (384/2107 < 1/3 and 720/7371 < 1/3) then
  Error("strict fixed-point bound failed");
fi;
# A false class-size input must not pass the required strictness test.
if 384/1000 < 1/3 then Error("mutation guard failed"); fi;
Print("small-field strict inequalities PASS\n");
QUIT;
