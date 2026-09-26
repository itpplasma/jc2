SizeScreen([4096, 24]);
Read("braid_cover.g");
for ab in [[2,3],[2,5],[2,7],[3,4],[3,5],[3,7]] do
  for m in [2..6] do
    Print("ALL a=", ab[1], " b=", ab[2], " m=", m, " actions[cyclic,|img|,H1]=", AllActions(ab[1], ab[2], m), "\n");
  od;
od;
QUIT;
