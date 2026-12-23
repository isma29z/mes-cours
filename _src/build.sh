#!/bin/sh
# Reconstruit index.html à partir des sources. Lancer depuis n'importe où : sh _src/build.sh
set -e
cd "$(dirname "$0")"
cat app_head.js sandbox_part.js pronote_part.js term_part.js app_tail.js > /tmp/app.js
node --check /tmp/app.js
python3 - <<'PY'
t=open('template2.html').read()
names=['def_cours','data_qcm','data_tp','data_ex','data_web','data_phys','data_sig','data_rev','data_maths','data_ami','data_neou','data_dsl','data_out','data_tp5','data_axes','data_shots','data_cge']
data=''.join(open(n+'.js').read() for n in names)
t=t.replace('%%SHELL%%',open('shell.js').read()).replace('%%DATA%%',data).replace('%%UI%%',open('/tmp/app.js').read())
open('../index.html','w').write(t);print('index.html :',len(t),'octets')
PY
