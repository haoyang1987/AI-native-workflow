"""Static checks only. Does not import or execute the deployment code."""
import ast
import json
import re
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "src_fixed"
shell_path = root / "scripts/deploy.sh"
subprocess.run(["bash", "-n", str(shell_path)], check=True)
shell = shell_path.read_text()
helper = (root / "scripts/access_preflight.py").read_text()
tree = ast.parse(helper)
wrangler = json.loads((root / "wrangler.jsonc").read_text())
pkg = json.loads((root / "package.json").read_text())

assert pkg["scripts"]["deploy"] == "bash scripts/deploy.sh"
assert wrangler["routes"] == [{"pattern": "topics.haoyang-lab.org", "custom_domain": True}]
assert wrangler["workers_dev"] is False and wrangler["preview_urls"] is False
assert wrangler["assets"]["run_worker_first"] is True
assert 'set -euo pipefail' in shell
deploy = re.findall(r'^"\$WR" \w+', shell, re.MULTILINE)
assert deploy == ['"$WR" deploy']
assert shell.index("python3 scripts/access_preflight.py") < shell.index(deploy[0]) < shell.index("curl -q")
assert all(f'--var "{name}:$' in shell for name in ("CF_ACCESS_AUD", "CF_ACCESS_TEAM_DOMAIN", "CF_ACCESS_EMAIL"))
assert '"302 https://$team_domain/cdn-cgi/access/login/"*)' in shell
methods = [node.args[0].value for node in ast.walk(tree) if isinstance(node, ast.Call)
           and isinstance(node.func, ast.Attribute) and node.func.attr == "request"]
assert methods == ["GET"]
assert not re.search(r'\b(?:d1|DELETE|POST|PUT|PATCH|sed|tee)\b|write_text|FAKESECRET_', shell)

print("PASS Bash 语法、Python 语法、部署入口及稳定域名绑定")
print("PASS Access 预检读取在唯一 Wrangler deploy 之前，显式请求方法只有 GET")
print("PASS audience、团队域名和个人邮箱随部署注入，静态页面进入 Worker")
print("PASS 匿名 302 跳转断言在部署之后，失败路径没有取消域名、再次部署或 D1 写入命令")
print("证据类型为静态源码检查。未执行部署脚本，也未向 Cloudflare 请求。")
