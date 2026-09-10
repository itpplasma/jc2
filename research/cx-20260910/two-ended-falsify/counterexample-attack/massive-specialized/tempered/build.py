"""Build the pilot against pinned, repository-owned algebra routines."""
import hashlib,json,subprocess
from pathlib import Path
here=Path(__file__).resolve().parent
parent=here.parent
build=here/'build';build.mkdir(exist_ok=True)
source=(parent/'intersection_kernel.cpp').read_text()
prefix,sep,_=source.partition('int main(int argc,char**argv){')
assert sep and prefix.count('Poly pencil(')==1
(build/'frozen_intersection.hpp').write_text(prefix)
cmd=['c++','-std=c++17','-O3','-Wall','-Wextra','-I',str(build),'-I',str(parent),str(here/'kernel.cpp'),'-o',str(build/'tempered')]
subprocess.run(cmd,check=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
(build/'provenance.json').write_text(json.dumps({'schema':'jc2-tempered-build/1','command':cmd,'sources':{str(p.relative_to(parent)):sha(p) for p in (parent/'kernel.cpp',parent/'intersection_kernel.cpp',here/'kernel.cpp',here/'build.py')},'binary_sha256':sha(build/'tempered')},indent=2)+'\n')
print(build/'tempered')
