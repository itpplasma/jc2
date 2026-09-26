n := 30;; e := 15;;
RandCyc := function(n, e)
  local pts, sub, r, i, x, dest;
  pts := ShallowCopy([1..n]);
  sub := [];
  for i in [1..e] do
    r := Random([1..Length(pts)]);
    x := pts[r];
    Remove(pts, r);
    Add(sub, x);
  od;
  dest := Concatenation(sub{[2..e]}, [sub[1]]);
  return MappingPermListList(sub, dest);
end;;

# L4 relator[1] as a word evaluator on (g2,g3): extrep [3,1,2,1,3,1,2,1,3,1,2,1,3,1,2,-1,3,-1,2,-1,3,-1,2,-1,3,-1,2,-1]
# indices: 3 = g3, 2 = g2
EvalWordL4rel1 := function(g2, g3)
  local w;
  w := g3*g2*g3*g2*g3*g2*g3*g2^-1*g3^-1*g2^-1*g3^-1*g2^-1*g3^-1*g2^-1;
  return w;
end;;

nsamp := 300000;;
hits := 0;;
g1 := RandCyc(n,e);; # fixed baseline, not actually used in rel1
for i in [1..nsamp] do
  g2 := RandCyc(n,e);
  g3 := RandCyc(n,e);
  if EvalWordL4rel1(g2,g3) = () then
    hits := hits + 1;
  fi;
od;
Print("L4 relator[1] (2-gen) Monte Carlo: samples=", nsamp, " hits=", hits, "\n");
QUIT;
