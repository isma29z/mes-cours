import json, sys
sys.path.insert(0,'.')
from web_cours2 import C
from web_tp import T
from web_misc import Q,E,P,D,M
def js(n,v): return 'var %s=%s;\n' % (n, json.dumps(v, ensure_ascii=False).replace('</','<\\/'))
for x in Q: assert len(set(x['o']))==len(x['o']), x['q']
out = '/* Web — M. de Cecco */\n'+js('WEB_COURS',C)+js('WEB_TPS',T)+js('WEB_QCM',Q)+js('WEB_EXOS',E)+js('WEB_PIEGES',P)+js('WEB_DS',D)+js('WEB_MEMO',M)
open('data_web.js','w').write(out)
print(len(C),'chap',sum(len(t['items']) for t in T),'tpq',len(Q),'qcm',len(E),'exos',len(P),'pieges',len(D),'ds',sum(len(r[1]) for r in M),'memo', len(out))
