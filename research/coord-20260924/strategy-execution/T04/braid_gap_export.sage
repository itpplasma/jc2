"""Export the saved seven strand Sirocco braid events as GAP integer words."""

import json
from pathlib import Path

out = Path('research/coord-20260924/strategy-execution/T04')
bm = load(str(out / 'braids.sobj'))
words = [list(map(int, br.Tietze())) for br in bm]
assert len(words) == 18
assert all(all(1 <= abs(i) <= 6 for i in w) for w in words)
(out / 'braid_words.json').write_text(json.dumps(words, separators=(',', ':')) + '\n')
(out / 'braid_words.g').write_text('BraidWords := ' + str(words) + ';\n')
print('exported braid events:', len(words))
print('strand count:', 7)
print('total Artin letters:', sum(map(len, words)))
