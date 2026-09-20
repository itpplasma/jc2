F := FreeGroup(9);; br := function(x,y) return x*y*x*(y*x*y)^-1; end;; rels := [];;
for b in [0,3,6] do Add(rels, br(F.(b+1),F.(b+2))); Add(rels, br(F.(b+2),F.(b+3))); Add(rels, Comm(F.(b+1),F.(b+3))); od;
for i in [1..9] do for j in [i+1..9] do if QuoInt(i-1,3) <> QuoInt(j-1,3) then Add(rels, Comm(F.(i),F.(j))); fi; od; od;
G := F/rels;;
