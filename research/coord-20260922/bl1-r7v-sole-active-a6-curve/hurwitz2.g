# bl1: Hurwitz orbits of transitive triples of 3-cycles in S_6 (r=3, mu=6 datum).
# s1:(a,b,c)->(a*b*a^-1,a,c), s2:(a,b,c)->(a,b*c*b^-1,b); product a*b*c preserved.
L := AsList(ConjugacyClass(SymmetricGroup(6),(1,2,3)));; n := Length(L);;
cj := List([1..n], i -> List([1..n], j -> Position(L, L[i]*L[j]*L[i]^-1)));;
cji := List([1..n], i -> List([1..n], j -> Position(L, L[i]^-1*L[j]*L[i])));;
s1 := t -> [cj[t[1]][t[2]], t[1], t[3]];;
s2 := t -> [t[1], cj[t[2]][t[3]], t[2]];;
s1i := t -> [t[2], cji[t[2]][t[1]], t[3]];;
s2i := t -> [t[1], t[3], cji[t[3]][t[2]]];;
code := t -> (t[1]-1)*n*n+(t[2]-1)*n+t[3];;
trip := [];;
for a in [1..n] do for b in [1..n] do for c in [1..n] do
  if IsTransitive(Group(L[a],L[b],L[c]),[1..6]) then Add(trip,[a,b,c]); fi;
od; od; od;
Print("transitive triples: ", Length(trip), "\n");
Assert(0, ForAll(trip, t -> s1i(s1(t))=t and s2i(s2(t))=t and s1(s1i(t))=t));
Assert(0, ForAll(trip, t -> Product(L{s1(t)})=Product(L{t}) and Product(L{s2(t)})=Product(L{t})));
orbid := List([1..n^3], x -> 0);; orbs := [];;
for t in trip do
  if orbid[code(t)] = 0 then
    Add(orbs, []); k := Length(orbs); O := orbs[k]; Add(O, t); orbid[code(t)] := k; i := 1;
    while i <= Length(O) do
      for f in [s1,s2,s1i,s2i] do u := f(O[i]);
        if orbid[code(u)] = 0 then orbid[code(u)] := k; Add(O,u); fi; od;
      i := i+1;
    od;
  fi;
od;
Print("Hurwitz orbits: ", Length(orbs), "\n");
disj := function(a,b) return Intersection(MovedPoints(L[a]),MovedPoints(L[b]))=[]; end;;
rot := t -> s2(s1(t));;
rotd := function(t,d) local u,k; u:=t; for k in [1..d] do u:=rot(u); od; return u; end;;
for O in orbs do
  ct := SortedList(CycleLengths(Product(L{O[1]}),[1..6]));
  nd := Number(O, t -> disj(t[1],t[2]) or disj(t[2],t[3]));
  ne := Number(O, t -> t[1]=t[2] or t[2]=t[3]);
  cu := function(i,j) local a,b; a:=L[i]; b:=L[j]; return a*b*a=b*a*b and Size(Union(MovedPoints(a),MovedPoints(b)))=4; end;
  nc := Number(O, t -> cu(t[1],t[2]) or cu(t[2],t[3]));
  ncd := Number(O, t -> (cu(t[1],t[2]) and disj(t[2],t[3])) or (disj(t[1],t[2]) and cu(t[2],t[3])));
  fixd := Filtered([1..60], d -> ForAny(O, t -> rotd(t,d)=t));
  fixall := Filtered([1..60], d -> ForAll(O, t -> rotd(t,d)=t));
  Print("orbit size ", Length(O), " prodtype ", ct, " adjDisjoint ", nd, " adjEqual ", ne, " adjA2cusp4 ", nc, " cusp&node-overlap ", ncd,
        " d(someFixed) ", fixd{[1..Minimum(10,Length(fixd))]}, " d(allFixed) ",
        fixall{[1..Minimum(5,Length(fixall))]}, "\n");
od;
QUIT;
