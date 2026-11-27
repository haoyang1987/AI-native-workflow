import sys,json,hashlib
from pathlib import Path
import numpy as np

ALLOWED_EXACT={
    'R6_Shard_CHAIR_OFFICE.004_000',
    'R6_Shard_CHAIR_OFFICE.004_001',
    'R6_Shard_CHAIR_OFFICE.004_100',
    'R6_Shard_CHAIR_OFFICE.004_101',
    'R6_Shard_CHAIR_OFFICE.004_111',
    'R6_Shard_CHAIR_OFFICE.004_200',
    'R6_Shard_CHAIR_OFFICE.004_201',
}
R17_FROZEN_EXACT={
    'CHAIR_OFFICE.004',
    'R6_Shard_DESK_WORK.001_201',
    'R6_Shard_DESK_EXEC.001_001',
    'R6_Shard_CHAIR_OFFICE.004_011',
    'R6_Shard_CHAIR_OFFICE.004_211',
}
PRE_SHA='9e157bfa02d7c6dca4af9aebebffabd415d46ffcaedb97c2ee22ef8bc75b7ea0'
R17_POST_SHA='e2fcfa4a47a9d41951c5562851854e775e2197de6dec401ce70e9d4557a09f17'
CAP=3.814697265625e-06
# F239 is the official release frame (1-based). Post-release trajectories start at F239 (index 238).
RELEASE_FRAME=239

def _load_scope(path):
    if not path.exists():
        raise SystemExit('qa/matrix_scope_r18.json missing; cannot apply three-group matrix split')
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
r17p=r/'qa/r17_post_keyframe_matrices.npy'
scope_path=r/'qa/matrix_scope_r18.json'
a=np.load(p,allow_pickle=False);b=np.load(q,allow_pickle=False);c=np.load(r17p,allow_pickle=False)
assert hashlib.sha256(p.read_bytes()).hexdigest()==PRE_SHA,'baseline SHA mismatch'
assert hashlib.sha256(r17p.read_bytes()).hexdigest()==R17_POST_SHA,'r17 post SHA mismatch'
assert a.shape==b.shape==c.shape==(270,171,4,4),'shape mismatch'
assert np.isfinite(a).all() and np.isfinite(b).all() and np.isfinite(c).all(),'nonfinite'
scope=_load_scope(scope_path)
auth_i,auth_n=_idx_names(scope,'authorized_object_indices','authorized_object_names',ALLOWED_EXACT,'authorized')
if set(auth_n)!=ALLOWED_EXACT:
    raise SystemExit('authorized names must be exactly the seven approved shards')
froz_i,froz_n=_idx_names(scope,'r17_frozen_object_indices','r17_frozen_object_names',R17_FROZEN_EXACT,'r17_frozen')
if set(froz_n)!=R17_FROZEN_EXACT:
    raise SystemExit('r17 frozen names must be exactly the chair plus four already-landed shards')
auth=set(auth_i); froz=set(froz_i)
if auth & froz:
    raise SystemExit('authorized and r17-frozen groups overlap')
never=set(range(171))-auth-froz
# optional never lists if present must agree
if scope.get('never_authorized_object_indices') is not None:
    given=set(int(i) for i in scope['never_authorized_object_indices'])
    if given!=never:
        raise SystemExit('never_authorized_object_indices does not cover the residual 171 split')

d_pre=np.abs(a.astype(np.float64)-b.astype(np.float64))
d_r17=np.abs(c.astype(np.float64)-b.astype(np.float64))
unauth=d_pre[:,sorted(never),:,:] if never else np.zeros((270,0,4,4))
froz_err=d_r17[:,sorted(froz),:,:] if froz else np.zeros((270,0,4,4))
# seven shards: F1-F238 (indices 0..237) must remain at r17 post; F239-F270 is authorized
pre_rel=slice(0, RELEASE_FRAME-1)
auth_prerelease=d_r17[pre_rel][:,sorted(auth),:,:] if auth else np.zeros((RELEASE_FRAME-1,0,4,4))
auth_postrelease=d_r17[(RELEASE_FRAME-1):][:,sorted(auth),:,:] if auth else np.zeros((270-(RELEASE_FRAME-1),0,4,4))
bad_unauth=unauth>CAP
bad_froz=froz_err>CAP
bad_prerelease=auth_prerelease>CAP
failed=bool(bad_unauth.any() or bad_froz.any() or bad_prerelease.any())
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
  'max_r17_frozen_matrix_error_vs_r17_post':float(froz_err.max()) if froz_err.size else 0.0,
  'max_authorized_prerelease_error_vs_r17_post':float(auth_prerelease.max()) if auth_prerelease.size else 0.0,
  'max_authorized_postrelease_error_vs_r17_post':float(auth_postrelease.max()) if auth_postrelease.size else 0.0,
  'failed_never_authorized_elements':int(bad_unauth.sum()),
  'failed_r17_frozen_elements':int(bad_froz.sum()),
  'failed_authorized_prerelease_elements':int(bad_prerelease.sum()),
  'authorized_object_indices':sorted(auth),
  'authorized_object_names':list(auth_n),
  'r17_frozen_object_indices':sorted(froz),
  'r17_frozen_object_names':list(froz_n),
  'worst_vs_pre_frame':i[0]+1,
  'worst_vs_pre_object_index':i[1],
  'worst_vs_pre_row':i[2],
  'worst_vs_pre_column':i[3],
  'pre_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
  'r17_post_sha256':hashlib.sha256(r17p.read_bytes()).hexdigest(),
  'post_sha256':hashlib.sha256(q.read_bytes()).hexdigest(),
  'note':'three groups: never-authorized vs original pre; r17-frozen vs r17 post; seven shards F1-F238 vs r17 post (must hold), F239-F270 authorized post-release motion reported but does not alone fail this gate. cap and pre/r17-post SHAs unchanged.'
}
(r/'qa/runner_matrix_validation.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out));sys.exit(1 if failed else 0)
