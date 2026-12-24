import json
s=open('docs/data.js',encoding='utf-8').read().splitlines()
d={l[6:l.index('=')]:json.loads(l[l.index('=')+1:-1]) for l in s}
for i,q in enumerate(d['Q']):
    assert len(set(q[1:5]))==4 and q[0], f'question {i}'
    if len(q)>6: assert 0<=q[6]<len(d['IM']), f'image {i}'
assert sorted(i for c in d['C'] for i in c[1])==list(range(len(d['Q']))), 'chapters'
print('OK',len(d['Q']))
