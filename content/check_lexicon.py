import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
guide = t.split('### Word guide')[1].split('\n## ')[0]
rows = [l for l in guide.splitlines() if l.startswith('| ')][1:]
words = [w.strip() for r in rows for w in r.strip('| ').split(' | ')[1].split(',')]
# lexicon headwords: sections 1-7
body = t[t.index('## 1. '):t.index('## 8. ')]
heads = set()
for l in body.splitlines():
    if l.startswith('|'):
        heads |= {h.lower() for h in re.findall(r'\*\*(.+?)\*\*', l)}
got = {w.replace('-', '').lower() for w in words}
print('headwords', len(heads), 'guide', len(words), 'unique', len(got))
print('missing from guide:', sorted(heads - got))
print('extra in guide:', sorted(got - heads))
for w in words:
    core = re.sub(r"^'G ", '', w).split("'")[0]
    s = core.split('-')
    if len(s) == 1:
        continue
    up = [i for i, x in enumerate(s) if x.isupper()]
    if up != [len(s) - 2]:
        print('STRESS RULE BROKEN:', w)
# every word used in verses and poems must be a headword
known = {h.replace("'g ", '') for h in heads}
part = t[t.index('## 12. '):t.index('## 14. ')]
lines = re.findall(r'(?m)^> \*(.+)\*$', part)
used = {w for l in lines for w in re.findall(r"[a-zé']+", l.lower())} - {"'g"}
print('verse lines', len(lines), 'unknown words:', sorted(used - known))
