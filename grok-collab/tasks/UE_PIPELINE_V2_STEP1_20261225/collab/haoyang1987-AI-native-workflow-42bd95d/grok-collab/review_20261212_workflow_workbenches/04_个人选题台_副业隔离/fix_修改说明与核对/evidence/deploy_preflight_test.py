"""Exercise the actual Access gate with fixture responses, never a network connection."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from unittest.mock import patch

source = Path(__file__).resolve().parents[1] / "src_fixed/scripts/access_preflight.py"
spec = spec_from_file_location("gate", source)
gate = module_from_spec(spec)
spec.loader.exec_module(gate)

APP = f"apps/{gate.APP_ID}"
TEAM = "fixture-team.cloudflareaccess.com"
AUD = "fixture-application-audience"
ALLOW = {"decision": "allow", "include": [{"email": {"email": gate.OWNER}}]}
BROAD = {"decision": "allow", "include": [{"everyone": {}}]}
BYPASS = {"decision": "bypass", "include": [{"everyone": {}}]}
DENY = {"decision": "deny", "include": [{"everyone": {}}]}


def page_url(n):
    return f"{APP}/policies?page={n}&per_page=50"


def check(label, allowed, *, app=None, org=None, pages=None, required_page=None):
    app_data = dict(id=gate.APP_ID, type="self_hosted", domain=gate.DOMAIN, aud=AUD)
    app_data.update(app or {})
    fixtures = {APP: {"result": app_data}, "organizations": {"result": {"auth_domain": TEAM} if org is None else org}}
    for i, response in enumerate(pages or [{"result": [ALLOW]}], 1):
        fixtures[page_url(i)] = response
    with patch.object(gate, "HTTPSConnection", side_effect=AssertionError("network call")), \
         patch.object(gate, "access_get", side_effect=fixtures.__getitem__) as read:
        try:
            result = gate.production_bindings()
        except gate.PreflightError:
            assert not allowed, label
        else:
            assert allowed and result == (TEAM, AUD, gate.OWNER), label
        if required_page:
            read.assert_any_call(page_url(required_page))
    print("PASS", label)


check("单一指定邮箱策略通过，返回三个配置值", True)
for decision, policy in (("allow", BROAD), ("bypass", BYPASS)):
    check(f"第二页额外的 {decision} 策略会阻止部署", False, pages=[
        {"result": [ALLOW], "result_info": {"page": 1, "total_pages": 2}},
        {"result": [policy], "result_info": {"page": 2, "total_pages": 2}},
    ], required_page=2)
check("应用域名不匹配", False, app={"domain": "other.test"})
check("应用 ID 不匹配", False, app={"id": "other"})
check("非自托管应用", False, app={"type": "saas"})
check("应用缺少 audience", False, app={"aud": None})
check("账户缺少团队域名", False, org={})
check("团队域名不属于 Cloudflare Access", False, org={"auth_domain": "fixture-team.cloudflareaccess.com.example.org"})
check("缺少个人邮箱放行", False, pages=[{"result": [DENY]}])
check("另一邮箱拥有访问权限", False, pages=[{"result": [
    {"decision": "allow", "include": [{"email": {"email": "visitor@example.org"}}]}
]}])
check("分页只报告总记录数时仍检查第二页", False, pages=[
    {"result": [ALLOW], "result_info": {"page": 1, "per_page": 1, "total_count": 2}},
    {"result": [BROAD], "result_info": {"page": 2, "per_page": 1, "total_count": 2}},
], required_page=2)
