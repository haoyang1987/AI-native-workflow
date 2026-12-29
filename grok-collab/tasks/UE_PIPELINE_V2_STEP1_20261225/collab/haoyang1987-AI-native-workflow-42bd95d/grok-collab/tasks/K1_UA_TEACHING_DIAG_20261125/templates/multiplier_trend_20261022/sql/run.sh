#!/bin/bash
# usage: run.sh name  (reads name.sql, writes name_adclaw.json name_datalens.raw) ; read-only SELECT only
export PATH=$HOME/.local/bin:$PATH
cd ~/k1_mult
n=$1
adclaw-cli query funplus-data --file $n.sql --json > ${n}_adclaw.json 2>${n}_adclaw.err &
q=$(grep -v '^--' $n.sql | tr '\n' ' ')
datalens sql "$q" --json > ${n}_datalens.raw 2>${n}_datalens.err &
wait
python3 - "$n" <<'PY'
import json,sys
n=sys.argv[1]
try:
  s=json.load(open(n+'_adclaw.json'))['data']['structuredContent'];print(n,'adclaw',s['success'],'trunc',s.get('truncated'),'rows',len(s['data']))
except Exception as e: print(n,'adclaw ERR',e, open(n+'_adclaw.err').read()[:300])
try:
  t=open(n+'_datalens.raw').read();d=json.loads(t[t.index('{'):]);print(n,'datalens rows',len(d.get('rows',[])),{k:v for k,v in d.items() if k not in('rows','columns')})
except Exception as e: print(n,'datalens ERR',e, open(n+'_datalens.err').read()[:300])
PY
