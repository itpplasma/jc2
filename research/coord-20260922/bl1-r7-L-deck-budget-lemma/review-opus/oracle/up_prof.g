Read("up.g"); Read("/home/ert/proj/jc2/research/coord-20260922/bl1-r7-L-deck-budget-lemma/PL.g");
Print("PL prof(7)=", Prof(PL,7), "\n");
for cv in [1,2] do
  Print("cv=",cv," loc prof(7)=", Prof(Fr/LocRels(cv).rels,7), " loop prof(7)=", Prof(Fr/LoopRels(cv),7), "\n");
od;
QUIT;
