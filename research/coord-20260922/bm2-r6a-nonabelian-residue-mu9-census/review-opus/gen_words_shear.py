# relator arrays for the independently recomputed shear(-1/5) presentation
import re, ast
line = [l for l in open('logs_pi1_orbit_l1_shear-15.txt') if l.startswith('RELS')][0]
RELS_S = ast.literal_eval(line[5:])
src = open('lowindex.py').read().split('WORDS = ')[0]
src = src.replace("NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9", "")
exec(src.split("GENS = ['x0', 'x2', 'x3']")[0])
GENS = ['x0', 'x2', 'x4']; RELS = RELS_S
exec("def parse" + src.split("def parse")[1])
WORDS = [parse(r) for r in RELS]
ROTS = [w[r:] + w[:r] for w in WORDS for r in range(len(w))]
print(f"#define NC 6\n#define NROT {len(ROTS)}")
print("static const int RL[NROT]={" + ",".join(str(len(w)) for w in ROTS) + "};")
print("static const int RW[NROT][64]={" + ",".join("{" + ",".join(map(str, w)) + "}" for w in ROTS) + "};")
