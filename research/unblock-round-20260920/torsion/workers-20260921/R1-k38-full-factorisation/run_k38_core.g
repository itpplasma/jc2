Read("../gap_checks.g");
CoreChecks("K38n_data.g", [[], [1], [3], [1,3], [3,1], [-1], [-3], [1,2], [3,4,1], [1,-3], [2,2], [1,1,3]]);   # 12 base loops (products of geometric-basis loops, inverses included)
for j0 in [1..3] do Check52("K38n_data.g", j0, 2000000, j0 = 3); od;
QUIT;
