import sys,json,hashlib,re
from pathlib import Path
import numpy as np

ALLOWED_EXACT={'CHAIR_OFFICE.004','R6_Shard_DESK_WORK.001_201','R6_Shard_DESK_EXEC.001_001'}
ALLOWED_PREFIX=('R6_Shard_CHAIR_OFFICE.004_','CHAIR_OFFICE.004')
NEW_FAIL_PREFIX=('R6_Shard_DESK_WORK.','R6_Shard_DESK_EXEC.','R6_Shard_CHAIR_OFFICE.')

def allowed(name, newly):
    if name in ALLOWED_EXACT or name.startswith(ALLOWED_PREFIX):
        return True
    if newly and name.startswith(NEW_FAIL_PREFIX):
        return True
    return False

r=Path(sys.argv[1])
p=r/'qa/pre_keyframe_matrices/world_matrices.npy'
q=r/'qa/post_keyframe_matrices.npy'
scope_path=r/'qa/matrix_scope_r17.json'
a=np.load(p,allow_pickle=False);b=np.load(q,allow_pickle=False)
assert hashlib.sha256(p.read_bytes()).hexdigest()=='9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0','baseline SHA mismatch'
assert a.shape==b.shape==(270,171,4,4),'shape mismatch'
assert np.isfinite(a).all() and np.isfinite(b).all(),'nonfinite'
if not scope_path.exists():
    raise SystemExit('qa/matrix_scope_r17.json missing; cannot apply authorized-object matrix split')
scope=json.loads(scope_path.read_text(encoding='utf-8'))
idxs=scope.get('authorized_object_indices') or []
names=scope.get('authorized_object_names') or []
newly=list(scope.get('newly_failing_furniture_shards') or [])
if len(idxs)!=len(names):
    raise SystemExit('authorized_object_indices and authorized_object_names length mismatch')
for i in idxs:
    if not isinstance(i,int) or i<0 or i>=171:
        raise SystemExit('authorized index out of range: %r'%i)
for n in list(names)+newly:
    if not allowed(n, n in newly or n in names):
        raise SystemExit('object not in r17 authorized furniture set: %s'%n)
auth=set(int(i) for i in idxs)
d=np.abs(a.astype(np.float64)-b.astype(np.float64));cap=3.814697265625e-06
unauth_mask=np.ones((171,),dtype=bool)
for i in auth:
    unauth_mask[i]=False
unauth=d[:,unauth_mask,:,:]
auth_err=d[:,sorted(auth),:,:] if auth else np.zeros((270,0,4,4))
bad=unauth>cap
# worst overall still reported
i=tuple(int(v) for v in np.unravel_index(d.argmax(),d.shape))
out={
  'result':'FAIL' if bad.any() else 'PASS',
  'shape':list(a.shape),
  'objects':171,
  'frames':270,
  'samples':46170,
  'maximum_permitted_float32_roundoff':cap,
  'max_matrix_error':float(d.max()),
  'max_translation_error_m':float(d[:,:,:3,3].max()),
  'max_unauthorized_matrix_error':float(unauth.max()) if unauth.size else 0.0,
  'max_authorized_matrix_error':float(auth_err.max()) if auth_err.size else 0.0,
  'failed_unauthorized_elements':int(bad.sum()),
  'authorized_object_indices':sorted(auth),
  'authorized_object_names':list(names),
  'worst_frame':i[0]+1,
  'worst_object_index':i[1],
  'worst_row':i[2],
  'worst_column':i[3],
  'pre_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
  'post_sha256':hashlib.sha256(q.read_bytes()).hexdigest(),
  'note':'cap applies only to unauthorized objects; authorized chair pose/unshattered assembly/release and out-of-bounds furniture-shard motion from r17 approval is reported but does not alone fail this gate'
}
(r/'qa/runner_matrix_validation.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out));sys.exit(1 if bad.any() else 0)
