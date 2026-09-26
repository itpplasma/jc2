Hurw := function(xs, i)   # sigma_i
  local ys; ys := ShallowCopy(xs);
  ys[i] := xs[i]*xs[i+1]*xs[i]^-1; ys[i+1] := xs[i]; return ys; end;
KnotGroup := function(p, q)
  local F, xs, ys, t, i;
  F := FreeGroup(p); xs := GeneratorsOfGroup(F); ys := ShallowCopy(xs);
  for t in [1..q] do for i in [1..p-1] do ys := Hurw(ys, i); od; od;
  return F / List([1..p], j -> xs[j]^-1*ys[j]);
end;
KnotGroup := function(p, q)
  local F, xs, ys, t, i;
  F := FreeGroup(p); xs := GeneratorsOfGroup(F); ys := ShallowCopy(xs);
  for t in [1..q] do for i in [1..p-1] do ys := Hurw(ys, i); od; od;
  return F / List([1..p], j -> xs[j]^-1*ys[j]);
end;
