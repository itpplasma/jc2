# bl1 local check: pairs (a,b) of 3-cycles in S_6 adjacent in a transitive triple (a,b,c),
# local relation of sigma^n (n=1 tangency, 2 node, 3 A2 cusp, 4 tacnode, 5 A4 cusp),
# classified by |supp a u supp b|; and whether the whole triple can be transitive.
L := AsList(ConjugacyClass(SymmetricGroup(6),(1,2,3)));;
rel := function(a,b,n) local m;  # sigma^n fixes (a,b)
  if n mod 2 = 0 then m := n/2; return (a*b)^m = (b*a)^m;
  else m := (n-1)/2; return (a*b)^m*a = b*(a*b)^m; fi; end;;
for n in [1..15] do
  res := [];
  for a in L do for b in L do if rel(a,b,n) then
    u := Size(Union(MovedPoints(a),MovedPoints(b)));
    tr := ForAny(L, c -> IsTransitive(Group(a,b,c),[1..6]));
    AddSet(res, [u, Size(Group(a,b)), tr]);
  fi; od; od;
  Print("sigma^", n, ": [|supp a u supp b|, |<a,b>|, extends to transitive triple] = ", res, "\n");
od;
QUIT;
