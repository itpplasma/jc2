# Final corners A1 (a,l,b) and k, transcribed VERBATIM from arXiv:1708.07936v1 p.25 table
# (Sec. 5 "Admissible complete chains with v11(A0)<=35"), read directly from the PDF.
# Format: name, A0=(a0,b0) [l0=1 always here], final_corner=(a,l,b), k, printed (m(j),n(j)) as strings
TABLE = [
    ("F1",  (4,12),  (7,4,3),  1, "2*j+3",  "3*j+4"),
    ("F2",  (5,20),  (7,5,2),  1, "j+2",   "2*j+3"),
    ("F3",  (5,20),  (8,5,3),  1, "4*j+3",  "3*j+2"),
    ("F4",  (5,20),  (8,5,3),  2, "2*j+3",  "12*j+16"),
    ("F5",  (5,20),  (9,5,4),  1, "7*j+9",  "4*j+5"),
    ("F6",  (5,20),  (9,5,4),  2, "3*j+4",  "8*j+10"),
    ("F7",  (6,15),  (7,3,4),  1, "j+2",   "4*j+7"),
    ("F8",  (6,15),  (8,3,5),  1, "2*j+3",  "5*j+7"),
    ("F9",  (7,21),  (11,7,2), 1, "j+2",   "2*j+3"),
    ("F10", (7,21),  (13,7,3), 1, "5*j+7",  "3*j+4"),
    ("F11", (7,21),  (13,7,3), 2, "j+2",   "3*j+5"),
    ("F12", (8,24),  (13,4,5), 1, "2*j+3",  "5*j+7"),
    ("F13", (9,21),  (13,3,7), 1, "j+2",   "7*j+13"),
    ("F14", (9,24),  (7,3,4),  1, "j+2",   "4*j+7"),
    ("F15", (9,24),  (8,3,5),  1, "2*j+3",  "5*j+7"),
    ("F16", (9,24),  (10,3,7), 1, "4*j+3",  "7*j+5"),
    ("F17", (9,24),  (11,3,8), 1, "5*j+2",  "8*j+3"),
    # length-2 chains: A1 is an intermediate final corner, final corner used for MN is A2's data;
    # table gives the SAME (a,l,b) triple used for the (m,n) family directly (col header "A1" reused
    # for the corner feeding Algorithm 9 in the printed row); we use exactly the (a,l,b) printed
    # in that row's corner column adjacent to k,m,n.
    ("F18", (6,18),  (7,3,4),  1, "j+2",   "4*j+7"),
    ("F19", (6,18),  (8,3,5),  1, "2*j+3",  "5*j+7"),
    ("F20", (6,24),  (7,3,4),  1, "j+2",   "4*j+7"),
    ("F21", (6,24),  (8,3,5),  1, "2*j+3",  "5*j+7"),
    ("F22", (8,24),  (5,4,2),  1, "j+2",   "2*j+3"),
    ("F23", (8,24),  (11,4,4), 1, "j+2",   "4*j+7"),
    ("F24", (8,24),  (19,8,3), 1, "2*j+3",  "3*j+4"),
]
