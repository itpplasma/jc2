# For h=1..5: does T(2,2h+1)=<a,b | (ab)^h a = b (ab)^h> admit a transitive action on 2h+1 points
# with a,b both (h+1)-cycles?  Enumerate up to conjugacy: fix a = (1..h+1), b ranges over (h+1)-cycles.
for h in [1..5] do
  n := 2*h+1; e := h+1;
  a := PermList(Concatenation([2..e],[1],[e+1..n]));
  cnt := 0; found := [];
  cl := ConjugacyClass(SymmetricGroup(n), a);
  for b in cl do
    w := (a*b)^h * a; w2 := b*(a*b)^h;
    if w = w2 and IsTransitive(Group(a,b),[1..n]) then
      cnt := cnt+1; Add(found, b);
    fi;
  od;
  Print("h=",h," n=",n,": transitive (h+1)-cycle actions satisfying torus relation: ",cnt,"\n");
  if cnt>0 then
    b := found[1]; G := Group(a,b);
    Print("   example b=",b," |G|=",Size(G)," fixedpts common? a fixes ",Filtered([1..n],i->i^a=i)," b fixes ",Filtered([1..n],i->i^b=i),"\n");
    Print("   structure: ",StructureDescription(G),"\n");
  fi;
od;
QUIT;
