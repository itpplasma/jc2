Read("../gap_checks.g");
CoreChecks("c295_data.g", [[], [1], [1,3], [1,3,6], [3], [6], [-1], [-3,1], [1,-3,6,2]]);
for j0 in [1..4] do Check52("c295_data.g", j0, 100000, j0 = 1); od;
DirectWords("c295_data.g", 1, 100000);
DirectWords("c295_data.g", 3, 100000);
QUIT;
