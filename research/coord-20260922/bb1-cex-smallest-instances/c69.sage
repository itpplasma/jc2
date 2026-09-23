# control (6,9): reproduce quickly as sanity check of sirocco environment
R.<t> = QQ[]
x = t^6
y = t^9 + t
x2,y2 = polygens(QQ, 'x2,y2')
F = x2^9 - y2^6  # placeholder, will build properly below
print("env ok")
