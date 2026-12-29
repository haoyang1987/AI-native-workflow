import sys,json,hashlib
from pathlib import Path
import numpy as np
r=Path(sys.argv[1]); p=r/'qa/pre_keyframe_matrices/world_matrices.npy'; q=r/'qa/post_keyframe_matrices.npy'
a=np.load(p,allow_pickle=False);b=np.load(q,allow_pickle=False)
assert hashlib.sha256(p.read_bytes()).hexdigest()=='9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0','baseline SHA mismatch'
assert a.shape==b.shape==(270,171,4,4),'shape mismatch'
assert np.isfinite(a).all() and np.isfinite(b).all(),'nonfinite'
d=np.abs(a.astype(np.float64)-b.astype(np.float64));cap=3.814697265625e-06;bad=d>cap
i=tuple(int(v) for v in np.unravel_index(d.argmax(),d.shape));out={'result':'FAIL' if bad.any() else 'PASS','shape':list(a.shape),'objects':171,'frames':270,'samples':46170,'maximum_permitted_float32_roundoff':cap,'max_matrix_error':float(d.max()),'max_translation_error_m':float(d[:,:,:3,3].max()),'failed_elements':int(bad.sum()),'worst_frame':i[0]+1,'worst_object_index':i[1],'worst_row':i[2],'worst_column':i[3],'pre_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'post_sha256':hashlib.sha256(q.read_bytes()).hexdigest()}
(r/'qa/runner_matrix_validation.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out));sys.exit(1 if bad.any() else 0)
