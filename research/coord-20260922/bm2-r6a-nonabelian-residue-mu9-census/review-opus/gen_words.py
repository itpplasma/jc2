# emit relator rotations as C arrays using lowindex.py's parser
import sys; sys.argv = ['x', '1'] + sys.argv[1:]
src = open('lowindex.py').read().split('t0 = time.time()')[0]
exec(src)
print(f"#define NC {NC}\n#define NROT {len(ROTS)}")
print("static const int RL[NROT]={" + ",".join(str(len(w)) for w in ROTS) + "};")
print("static const int RW[NROT][64]={" + ",".join("{" + ",".join(map(str, w)) + "}" for w in ROTS) + "};")
