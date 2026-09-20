F := FreeGroup(6);; br := function(x,y) return x*y*x*(y*x*y)^-1; end;;
rels := [ br(F.1,F.2), br(F.2,F.3), Comm(F.1,F.3), br(F.4,F.5), br(F.5,F.6), Comm(F.4,F.6) ];;
for i in [1..3] do for j in [4..6] do Add(rels, Comm(F.(i), F.(j))); od; od;
G := F/rels;;
