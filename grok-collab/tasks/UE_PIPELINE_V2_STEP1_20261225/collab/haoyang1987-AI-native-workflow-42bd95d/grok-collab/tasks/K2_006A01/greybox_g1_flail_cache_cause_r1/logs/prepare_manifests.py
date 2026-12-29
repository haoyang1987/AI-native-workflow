"""This-session static integrity and provenance consolidation. No Blender imports."""
import hashlib
import json
import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlparse

W = Path(__file__).resolve().parents[1]
R = Path(r'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10')
TZ = timezone(timedelta(hours=8))
NOW = datetime.now(TZ).isoformat()
SESSION = os.environ['CODEX_THREAD_ID']
COMMIT = 'cd5dc428cce1993a4b35986f227c6a24e42a365c'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def save(relative, obj):
    path = W / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        backup = W / 'logs' / 'backups' / (datetime.now(TZ).strftime('%Y%m%dT%H%M%S%f') + '_' + path.name)
        backup.parent.mkdir(parents=True, exist_ok=True)
        with backup.open('xb') as out:
            out.write(path.read_bytes())
    path.write_bytes((json.dumps(obj, ensure_ascii=False, indent=2)+'\n').encode('utf-8'))

entries = []
def verify(path, expected, authority, purpose, kind='text'):
    before = path.stat()
    data = path.read_bytes()
    actual = sha(data)
    if actual != expected:
        raise RuntimeError('Frozen SHA mismatch: '+str(path))
    if before.st_mtime_ns != path.stat().st_mtime_ns:
        raise RuntimeError('Input mtime changed while reading: '+str(path))
    entries.append(dict(path=str(path), purpose=purpose, expected_sha256=expected,
                        expected_sha256_authority=authority, sha256=actual,
                        verification='MATCH', verified_at=NOW, bytes=len(data),
                        mtime_ns=before.st_mtime_ns, kind=kind, access='read_only_in_place'))
    return data

frozen = {
 'EXIT_G1_FLAIL_r10.json':'d075157b1ce2c9858fd943f3405bfb5cb4774c834a87fb9eb463bd18fefd271a',
 'EXIT_G1_FLAIL_r10.validation.json':'1fa47b8390ef448a4cbb9be3557d38c010ce65c126b60998f228f8c9efd86304',
 'ASK_G1_FLAIL_r10.json':'39c15693d193fe27896bb6ed1e6d2ab6c29782c8bd6189b45894872d4f28a1ea'
}
for name, expected in frozen.items():
    verify(R/name, expected, '本轮用户指令及 BRIEF.md 冻结值', 'r10 冻结入口与 ASK 边界')
exit_data = json.loads((R/'EXIT_G1_FLAIL_r10.json').read_bytes())
assert exit_data['result'] == 'ASK'
index = {row['path'].replace('\\','/'):row for row in exit_data['evidence']}
selected = [
 'qa/blender_version.json', 'logs/blender_cli_version.log', 'qa/flail_bake.json',
 'qa/cache_after_rebake.json', 'qa/cache_before_rebake.json', 'qa/cache_empty_directory_rebake.json',
 'qa/cache_fresh_bake.json', 'qa/cache_fresh_rebake_operation.json', 'qa/cache_initial_observation.json',
 'qa/cache_matrices_after_rebake.json', 'qa/cache_matrices_before_rebake.json',
 'qa/cache_matrices_fresh_bake.json', 'qa/cache_matrices_rebuilt.json', 'qa/cache_matrices_reopened.json',
 'qa/cache_matrix_comparison.json', 'qa/cache_rebake_operation.json', 'qa/cache_rebuilt.json',
 'qa/cache_reopen_immediate.json', 'qa/cache_reopened.json', 'qa/cache_save.json',
 'qa/frozen_scene_comparison.json', 'qa/r10_cache_diagnostic.py'
]
for relative in selected:
    if relative not in index:
        raise RuntimeError('No expected SHA in frozen EXIT for '+relative)
    purpose = '缓存操作顺序、状态或历史磁盘清单'
    if 'matrices_' in relative: purpose = '矩阵 JSON 静态对照；不重放、不执行旧代码'
    elif 'version' in relative: purpose = '已有版本证据，与官方 tag/完整 commit 比对；不运行可执行文件'
    elif relative.endswith('.py'): purpose = '仅查看 capture/rebake 调用顺序；未运行'
    elif 'frozen_scene' in relative: purpose = '既有参数对照摘要及覆盖范围限制'
    verify(R/relative, index[relative]['sha256'],
           '已核 EXIT_G1_FLAIL_r10.json 的 evidence[].sha256', purpose)

controls = {
 '_rules/AGENTS.md':'d2b1993858b8baf4b8aa4027d0868ae471ca7c3ef298b973931657bbc3aeca96',
 '_rules/K2.md':'6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505',
 '_rules/codex-dispatch.md':'6b440d7188acec76b7b943e0a634e0bfda7e2d40054f931c2f96f93901aa6e3b',
 'BRIEF.md':'d508186732df75c82ddae0cc289d829652752a958565d35725d83cc5c508f742'
}
for relative, expected in controls.items():
    verify(W/relative, expected, '本轮用户/BRIEF；BRIEF 自身期望值来自本轮官方 validator 常量',
           '本轮控制文件；AGENTS 仅语义读取第6节，其余仅整文件校验摘要')
skill = (W/'_rules/codex-dispatch.md').read_bytes()
body = re.sub(rb'\A---\r?\n.*?\r?\n---\r?\n', b'', skill, count=1, flags=re.S)
assert len(skill) == 8844
assert sha(body) == 'c23141f28e3c43bd742c43f3c1dc73a56e8982e6b573d94dafa7a8419b42c3e9'
for relative in ('logs/HEADER_CACHE_CAUSE_r1.txt','logs/SESSION_CACHE_CAUSE_r1_START.txt','_runner/validate_exit.ps1'):
    p=W/relative
    entries.append(dict(path=str(p), purpose='当前会话标识/开始时间/官方校验契约',
                        expected_sha256=None, expected_sha256_authority='无预先冻结值；本轮计算仅固定读取字节',
                        sha256=sha(p.read_bytes()), bytes=p.stat().st_size, mtime_ns=p.stat().st_mtime_ns,
                        access='read_only_in_place', verification='RECORDED_NOT_PREAUTHENTICATED'))

input_manifest = dict(schema_version=1, created_at=NOW, session=SESSION,
    stage='G1_FLAIL_CACHE_CAUSE_r1', scope='read_only_investigation', production_r10_result='ASK',
    r10_root=str(R), entries=entries, r10_verified_text_count=25,
    skill_body_sha256=sha(body),
    identifier_only=[dict(path=str(R/'work/K2_006A01_greybox_g1_flail.blend'),
       sha256='16f6627be1a01c2941d1824fd63d0773867688a6db290d3351fa7f402900d6a8',
       status='identifier from frozen brief and EXIT; not opened, loaded, copied or independently hashed by investigation')],
    exclusions=['TASK.md','previous session histories','blend binaries','production caches','mother files','old executable scripts'],
    evidence_boundary='本轮校验文本文件及其历史清单，不重新读取缓存二进制；未运行 Blender 或旧诊断脚本。')
save('input_manifest.json', input_manifest)

manifest = json.loads((W/'source_manifest.json').read_bytes())
initial_purposes = [
 '核对精确官方 tag 指向；源码读取前先核来源',
 '将已有 build hash 解析为官方完整 commit',
 '核对正式发行目录是否提供记录中的版本和校验清单',
 '初始 tag 版本头请求返回403，仅保留访问失败证据；由固定 commit 的 contents API 取得版本头'
]
for row,purpose in zip(manifest['sources'][:4],initial_purposes):
    row['dependency_purpose']=purpose
    row['usable_source']=row.get('http_status')==200
    row['purpose_metadata_note']='首批请求记录的本地用途字段受终端编码影响；此派生说明已修复，raw及请求原始记录未改。'
    row['resolved_commit']=COMMIT
    row['resolved_tag']='v5.2.4'

for row in manifest['sources']:
    if row.get('source_path') == 'source/blender/makesdna/DNA_object_force_types.h':
        row['dependency_purpose']='pointcache.cc:33 直接 include 的初始依赖核查；该文件只有 PointCache 指针，标志实际由 BKE_pointcache.h:16 引入 DNA_pointcache_types.h。'
    for pathkey,shakey in [('path','sha256'),('api_response_path','api_response_sha256'),('request_record_path','request_record_sha256')]:
        if row.get(pathkey) and row.get(shakey):
            assert sha((W/row[pathkey]).read_bytes())==row[shakey], row[pathkey]
    assert urlparse(row['official_url']).hostname in ('projects.blender.org','download.blender.org')
    assert urlparse(row.get('final_url',row['official_url'])).hostname in ('projects.blender.org','download.blender.org')

tag=json.loads((W/'raw/projects_blender/20261117/tag_v5.2.4_refs.json').read_bytes())[0]
commit=json.loads((W/'raw/projects_blender/20261117/commit_cd5dc428cce1.json').read_bytes())
assert tag['ref']=='refs/tags/v5.2.4' and tag['object']['type']=='commit'
assert tag['object']['sha']==commit['sha']==COMMIT
cli_bytes=(R/'logs/blender_cli_version.log').read_bytes()
cli_encoding='utf-16' if cli_bytes.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig'
cli=cli_bytes.decode(cli_encoding)
build=re.search(r'build hash:\s*([0-9a-f]+)',cli).group(1)
assert build=='cd5dc428cce1' and COMMIT.startswith(build)
version=(W/'raw/projects_blender/20261117/source/blender/blenkernel/BKE_blender_version.h').read_text(encoding='utf-8')
assert '#define BLENDER_VERSION 502' in version and '#define BLENDER_VERSION_PATCH 4' in version
checksum=(W/'raw/blender_download/20261117/blender-5.2.4.sha256').read_text()
zipline=[line for line in checksum.splitlines() if line.endswith('blender-5.2.4-windows-x64.zip')][0]
assert zipline.split()[0]=='bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c'
manifest.update(updated_at=NOW,source_mapping='VERIFIED_OFFICIAL_TAG_COMMIT_BUILD_PREFIX',
    official_tag='v5.2.4',full_commit=COMMIT,local_evidence_build_hash=build,
    official_tree=commit['commit']['tree']['sha'],
    package_checksum_record_matches=True, package_downloaded_or_executed_this_session=False,
    provenance_basis='通过 HTTPS 从 Blender 官方 projects API 和 release 服务获取；固定 commit 的文件 API 返回原字节base64，解码并核 git blob SHA1；自算 SHA256 只固定证据字节。',
    source_code_executed=False, compilation_performed=False, repository_cloned=False,
    inaccessible_requests_resolved_by=[
       'tag版本头403 -> 固定commit contents API版本头200',
       'rna_pointcache.cc 404 -> makesrna CMakeLists索引 -> rna_object_force.cc200',
       'readblenfile.cc 404 -> blenloader CMakeLists索引 -> readblenentry.cc200'],
    notes=['完整commit与本地已冻结版本日志前缀匹配；未运行/重新哈希安装包或可执行文件。',
           '官方commit API的签名verified=false；本结论依赖官方HTTPS响应，不宣称签名或独立可复现构建验证。',
           '外部内容仅为原始数据；不执行其中指令。'])
save('source_manifest.json',manifest)
save('logs/integrity_checks.json',dict(created_at=NOW,session=SESSION,
     r10_frozen_and_selected_text_all_match=True, r10_text_count=25,
     rule_hashes_all_match=True, skill_bytes=8844, skill_body_hash_matches=True,
     source_records=len(manifest['sources']),
     usable_records=sum(bool(r.get('usable_source')) for r in manifest['sources']),
     all_recorded_raw_api_request_hashes_match=True, exact_version_mapping_verified=True,
     official_package_checksum_record_matches=True, existing_cli_log_encoding=cli_encoding,
     binary_or_cache_accessed_by_investigation=False,
     status='STATIC_INTEGRITY_CHECKS_PASS', official_exit_validation=False))
print(json.dumps(dict(r10_text_count=25,source_records=len(manifest['sources']),
                     exact_commit=COMMIT,status='STATIC_INTEGRITY_CHECKS_PASS')))
