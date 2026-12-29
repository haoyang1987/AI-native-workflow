import sys,json,hashlib
from pathlib import Path
import numpy as np

ALLOWED_EXACT={
    'R6_Shard_CHAIR_OFFICE.003_000',
    'R6_Shard_CHAIR_OFFICE.004_010',
    'R6_Shard_CHAIR_OFFICE.004_110',
    'R6_Shard_CHAIR_OFFICE.004_210',
    'R6_Shard_DESK_EXEC.001_011',
}
R18_FROZEN_EXACT={
    'CHAIR_OFFICE.004',
    'R6_Shard_DESK_WORK.001_201',
    'R6_Shard_DESK_EXEC.001_001',
    'R6_Shard_CHAIR_OFFICE.004_011',
    'R6_Shard_CHAIR_OFFICE.004_211',
    'R6_Shard_CHAIR_OFFICE.004_000',
    'R6_Shard_CHAIR_OFFICE.004_001',
    'R6_Shard_CHAIR_OFFICE.004_100',
    'R6_Shard_CHAIR_OFFICE.004_101',
    'R6_Shard_CHAIR_OFFICE.004_111',
    'R6_Shard_CHAIR_OFFICE.004_200',
    'R6_Shard_CHAIR_OFFICE.004_201',
}
PRE_SHA='9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0'
R18_POST_SHA='b00c96dde6b2ca73fcaf7487b184706397e94a816fd56303919d72d157ac8724'
CAP=3.814697265625e-06
# Official authorization is F265-270 inclusive (1-based). Index 264 is F265.
AUTH_START_FRAME=265

def _load_scope(path):
    if not path.exists():
        raise SystemExit('qa/matrix_scope_r19.json missing; cannot apply three-group matrix split')
    scope=json.loads(path.read_text(encoding='utf-8'))
    return scope

def _idx_names(scope, idx_key, name_key, allowed, label):
    idxs=scope.get(idx_key) or []
    names=scope.get(name_key) or []
    if len(idxs)!=len(names):
        raise SystemExit('%s indices/names length mismatch' % label)
    for i in idxs:
        if not isinstance(i,int) or i<0 or i>=171:
            raise SystemExit('%s index out of range: %r' % (label,i))
    for n in names:
        if n not in allowed:
            raise SystemExit('object not in %s set: %s' % (label,n))
    return [int(i) for i in idxs], list(names)

r=Path(sys.argv[1])
p=r/'qa/pre_keyframe_matrices/world_matrices.npy'
q=r/'qa/post_keyframe_matrices.npy'
r18p=r/'qa/r18_post_keyframe_matrices.npy'
scope_path=r/'qa/matrix_scope_r19.json'
a=np.load(p,allow_pickle=False);b=np.load(q,allow_pickle=False);c=np.load(r18p,allow_pickle=False)
assert hashlib.sha256(p.read_bytes()).hexdigest()==PRE_SHA,'baseline SHA mismatch'
assert hashlib.sha256(r18p.read_bytes()).hexdigest()==R18_POST_SHA,'r18 post SHA mismatch'
assert a.shape==b.shape==c.shape==(270,171,4,4),'shape mismatch'
assert np.isfinite(a).all() and np.isfinite(b).all() and np.isfinite(c).all(),'nonfinite'
scope=_load_scope(scope_path)
auth_i,auth_n=_idx_names(scope,'authorized_object_indices','authorized_object_names',ALLOWED_EXACT,'authorized')
if set(auth_n)!=ALLOWED_EXACT:
    raise SystemExit('authorized names must be exactly the five approved shards')
froz_i,froz_n=_idx_names(scope,'r18_frozen_object_indices','r18_frozen_object_names',R18_FROZEN_EXACT,'r18_frozen')
if set(froz_n)!=R18_FROZEN_EXACT:
    raise SystemExit('r18 frozen names must be exactly the chair plus four r17-landed and seven r18-landed shards')
auth=set(auth_i); froz=set(froz_i)
if auth & froz:
    raise SystemExit('authorized and r18-frozen groups overlap')
never=set(range(171))-auth-froz
if scope.get('never_authorized_object_indices') is not None:
    given=set(int(i) for i in scope['never_authorized_object_indices'])
    if given!=never:
        raise SystemExit('never_authorized_object_indices does not cover the residual 171 split')

d_pre=np.abs(a.astype(np.float64)-b.astype(np.float64))
d_r18=np.abs(c.astype(np.float64)-b.astype(np.float64))
unauth=d_pre[:,sorted(never),:,:] if never else np.zeros((270,0,4,4))
froz_err=d_r18[:,sorted(froz),:,:] if froz else np.zeros((270,0,4,4))
pre_auth=slice(0, AUTH_START_FRAME-1)
auth_before=d_r18[pre_auth][:,sorted(auth),:,:] if auth else np.zeros((AUTH_START_FRAME-1,0,4,4))
auth_window=d_r18[(AUTH_START_FRAME-1):][:,sorted(auth),:,:] if auth else np.zeros((270-(AUTH_START_FRAME-1),0,4,4))
bad_unauth=unauth>CAP
bad_froz=froz_err>CAP
bad_before=auth_before>CAP
failed=bool(bad_unauth.any() or bad_froz.any() or bad_before.any())
i=tuple(int(v) for v in np.unravel_index(d_pre.argmax(),d_pre.shape))
out={
  'result':'FAIL' if failed else 'PASS',
  'shape':list(a.shape),
  'objects':171,
  'frames':270,
  'samples':46170,
  'maximum_permitted_float32_roundoff':CAP,
  'max_matrix_error_vs_pre':float(d_pre.max()),
  'max_translation_error_vs_pre_m':float(d_pre[:,:,:3,3].max()),
  'max_never_authorized_matrix_error_vs_pre':float(unauth.max()) if unauth.size else 0.0,
  'max_r18_frozen_matrix_error_vs_r18_post':float(froz_err.max()) if froz_err.size else 0.0,
  'max_authorized_before_F265_error_vs_r18_post':float(auth_before.max()) if auth_before.size else 0.0,
  'max_authorized_F265_270_error_vs_r18_post':float(auth_window.max()) if auth_window.size else 0.0,
  'failed_never_authorized_elements':int(bad_unauth.sum()),
  'failed_r18_frozen_elements':int(bad_froz.sum()),
  'failed_authorized_before_F265_elements':int(bad_before.sum()),
  'authorized_object_indices':sorted(auth),
  'authorized_object_names':list(auth_n),
  'r18_frozen_object_indices':sorted(froz),
  'r18_frozen_object_names':list(froz_n),
  'worst_vs_pre_frame':i[0]+1,
  'worst_vs_pre_object_index':i[1],
  'worst_vs_pre_row':i[2],
  'worst_vs_pre_column':i[3],
  'pre_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
  'r18_post_sha256':hashlib.sha256(r18p.read_bytes()).hexdigest(),
  'post_sha256':hashlib.sha256(q.read_bytes()).hexdigest(),
  'note':'three groups: never-authorized vs original pre; r17/r18-frozen vs r18 post; five shards F1-F264 vs r18 post (must hold), F265-F270 authorized loc/rot reported but does not alone fail this gate. cap and pre/r18-post SHAs unchanged.'
}
(r/'qa/runner_matrix_validation.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out));sys.exit(1 if failed else 0)
