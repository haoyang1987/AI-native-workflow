"""Versioned execution identity and single-use local external approvals."""
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import time

import control
from admission import fingerprint
from control import ACTIVE, HERE, connect, event, lookup, write

# Six (story, rig) pairs, with at most two rounds of targeted remediation.
UNITS = {"creative": 1, "aesthetic": 18, "ignis": 4}
SERVICES = {
    "creative": ("gemini-4-neon-xhigh", "cli_all_turns"),
    "aesthetic": ("gemini-4-neon-high", "cli_all_turns"),
    "ignis": ("seedance-2-5-draft", "draft_4s_including_lookup_and_observation"),
}
# A test DB, a second DB in the same directory or a changed HOME cannot provide
# an alternate spending ledger. The worker only runs in a POSIX process group.
if os.name == "posix":
    import pwd
    HOME = Path(pwd.getpwuid(os.getuid()).pw_dir)
else:
    HOME = Path.home()
PRODUCTION_DB = HOME / ".local/share/ainw-factory/factoryctl.sqlite"


def digest(value):
    data = json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(data.encode()).hexdigest()


def file_digest(path):
    if not path.is_absolute() or not path.is_file():
        raise ValueError("inputs must be absolute paths to regular files")
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def inputs_digest(inputs):
    paths = [Path(name) for name in inputs.get("files", [])]
    if "creative" in inputs:
        paths.append(Path(inputs["creative"]))
    if "hooks" in inputs:
        manifest = Path(inputs["hooks"])
        if not manifest.is_absolute() or not manifest.is_file():
            raise ValueError("invalid hook manifest")
        data = manifest.read_bytes()
        hooks = json.loads(data)
        if not isinstance(hooks, list) or len(hooks) != 4:
            raise ValueError("expected four hook slots")
        paths.append(manifest)
        for i, item in enumerate(hooks, 1):
            if item is not None:
                if not isinstance(item, dict) or item.get("id") != f"H{i}" or not item.get("path"):
                    raise ValueError("invalid hook entry")
                paths.append(Path(item["path"]))
    files = [(str(path), file_digest(path)) for path in paths]
    if "hooks" in inputs and hashlib.sha256(data).hexdigest() != dict(files)[str(manifest)]:
        raise ValueError("hook manifest changed during hashing")
    return digest(files)


def versions(kind):
    root = HERE.parents[2]
    tools = HERE.parent / "workflow-tools"
    code = [HERE / name for name in ("factoryctl", "identity.py", "control.py", "lanes.py", "process_identity.py",
            "admission.py", "validation.py", "pipelines/run.py")]
    code += [HERE.parent / "preflight/preflight-check", tools / "workflow", tools / "batch.py"]
    specs = [HERE / "task_contract.schema.json", HERE / "requirements.txt"]
    if kind == "aggregate":
        code.append(tools / "verify-batch.py")
    else:
        example = root / "tools/examples/k2-007p01"
        spec = example / "game.spec.json"
        specs += [root / "package-lock.json", spec]
        if spec.is_file():
            for key in json.loads(spec.read_bytes()).get("assets", []):
                if not re.fullmatch("[a-z][a-z0-9-]*", key):
                    raise ValueError("invalid asset name")
                specs.append(HERE.parent / "asset-pack/dist" / (key + ".glb"))
        dirs = [example, HERE.parent / "playable-core", HERE.parent / "playable-verify"]
        if kind == "matrix":
            dirs += [tools / "media", HERE.parent / "video-studio", HERE / "nodes"]
            code.append(HERE / "pipelines/ignis_hooks.py")
        else:
            code += [tools / "variant.mjs", tools / "browser-shadow.mjs",
                     HERE.parent / "video-studio/browser.mjs"]
        for folder in dirs:
            for path in folder.rglob("*"):
                if path.suffix in (".mjs", ".js", ".swift", ".py") and not path.name.startswith("test_"):
                    code.append(path)
                elif path.name.endswith(".schema.json"):
                    specs.append(path)

    def manifest(paths):
        return digest([(str(p.relative_to(root)), file_digest(p) if p.is_file() else None)
                       for p in sorted(paths)])
    return manifest(code), manifest(specs)


def identify(contract):
    inputs = contract["inputs"]
    actions = sorted(contract.get("actions", []))
    if ("ignis" in actions) != ("ignis" in inputs):
        raise ValueError("ignis requires both an explicit action and four-draft mode")
    if "creative" in actions and ("creative" in inputs or not contract.get("goal", "").strip()):
        raise ValueError("creative generation requires a goal and no existing receipt")
    if actions:
        if contract["kind"] != "matrix" or not contract.get("project") or not contract.get("business_scope"):
            raise ValueError("external actions require a matrix, project and business scope")
    elif "authorization" in contract:
        raise ValueError("unexpected authorization on a local task")
    subject = {**contract, "actions": actions}
    source = subject.pop("authorization", None)
    code, specs = versions(contract["kind"])
    info = dict(code_sha256=code, spec_sha256=specs, inputs_sha256=inputs_digest(inputs),
                tools_sha256=fingerprint(contract), max_units={k: UNITS[k] for k in actions})
    info["scope_sha256"] = digest([subject, info])
    info["execution_sha256"] = digest([info["scope_sha256"], source])
    return info


def trusted_record(folder, reference):
    if not isinstance(reference, str) or not re.fullmatch("[A-Za-z0-9_-]{1,96}", reference):
        raise ValueError("invalid approval reference")
    path = PRODUCTION_DB.parent / folder / (reference + ".json")
    if path.resolve() != path or not path.is_file() or path.stat().st_size > 16384:
        raise ValueError("missing or invalid approval evidence")
    if os.name == "posix" and any(p.stat().st_uid != os.getuid() or p.stat().st_mode & 0o022
                                  for p in (path, path.parent, path.parent.parent)):
        raise ValueError("untrusted approval evidence")
    record = json.loads(path.read_bytes())
    if not isinstance(record, dict):
        raise ValueError("invalid approval evidence")
    return record


def amount(value):
    return type(value) is int and 0 <= value <= 2**53 - 1


def production_only():
    if control.DB != PRODUCTION_DB or PRODUCTION_DB.resolve() != PRODUCTION_DB:
        raise ValueError("external actions require the canonical production ledger")


def approval(contract, info):
    production_only()
    source = contract.get("authorization")
    if not source:
        raise ValueError("external actions require a recorded approval")
    # Supplied by the trusted approval channel, never created from a submitted job.
    record = trusted_record("authorizations", source)
    units = info["max_units"]
    bindings = dict(source=source, project=contract["project"], business_scope=contract["business_scope"],
                    scope_sha256=info["scope_sha256"], actions=sorted(units))
    if not isinstance(record, dict) or any(record.get(k) != v for k, v in bindings.items()):
        raise ValueError("approval does not match project, scope and actions")
    prices, budget = record.get("max_unit_minor"), record.get("budget_minor")

    if (not re.fullmatch("[A-Z]{3}", str(record.get("currency", "")))
            or not amount(budget) or not isinstance(prices, dict) or set(prices) != set(units)
            or any(not amount(p) for p in prices.values()) or prices.get("ignis") == 0):
        raise ValueError("known currency and unit ceilings required")
    # The approved ceiling is not evidence of the provider's rate. The trusted
    # grant must also identify a current bound for the entire billable unit.
    quotes = record.get("pricing")
    if not isinstance(quotes, dict) or set(quotes) != set(units):
        raise ValueError("missing provider price evidence")
    for action, quote in quotes.items():
        if (not isinstance(quote, dict)
                or not re.fullmatch(r"[A-Za-z0-9_-]{1,96}", str(quote.get("reference", "")))
                or (quote.get("model"), quote.get("unit")) != SERVICES[action]
                or quote.get("currency") != record["currency"]
                or not amount(quote.get("valid_until")) or quote["valid_until"] <= time.time()
                or not amount(quote.get("ceiling_minor")) or quote["ceiling_minor"] > prices[action]
                or (quote["ceiling_minor"] == 0 and (action == "ignis" or quote.get("included") is not True))):
            raise ValueError("missing, expired or inconsistent provider price evidence")
    maximum = sum(units[key] * price for key, price in prices.items())
    if maximum > budget:
        raise ValueError("insufficient approved budget")
    return record


def reserve(con, job, contract, info):
    """Called inside the same transaction as the successful enqueue."""
    record = approval(contract, info)
    if Path(con.execute("PRAGMA database_list").fetchone()["file"]) != PRODUCTION_DB:
        raise ValueError("reservation database does not match production")
    con.execute("""CREATE TABLE IF NOT EXISTS external_reservations (
        source TEXT PRIMARY KEY, job TEXT UNIQUE, approval_sha TEXT, used TEXT,
        subject TEXT, currency TEXT, scope TEXT)""")
    # A different key, approval or code version must not replay an unresolved order.
    subject = digest({k: v for k, v in contract.items() if k not in ("authorization", "actions")})
    prior = con.execute("""SELECT r.*,j.status,j.contract FROM external_reservations r
                           JOIN jobs j ON r.job=j.id WHERE r.subject=?""", (subject,)).fetchall()
    for row in prior:
        if row["source"] == record["source"]:
            raise ValueError("approval already reserved; reconcile existing receipts")
        if not set(record["actions"]).intersection(json.loads(row["contract"])["actions"]):
            continue
        if row["status"] in ACTIVE + ("queued",):
            raise ValueError("external order still in progress")
        if json.loads(row["used"]):
            result = trusted_record("reconciliations", row["job"])
            if (result.get("job") != row["job"] or result.get("scope_sha256") != row["scope"]
                    or result.get("currency") != row["currency"] or not amount(result.get("actual_minor"))
                    or result.get("outcome") not in ("settled", "not_accepted")
                    or result["outcome"] == "not_accepted" and result["actual_minor"] != 0):
                raise ValueError("prior acceptance or billing is unresolved")
    try:
        con.execute("INSERT INTO external_reservations VALUES(?,?,?,?,?,?,?)",
                    (record["source"], job, digest(record), "{}", subject, record["currency"], info["scope_sha256"]))
    except sqlite3.IntegrityError:
        raise ValueError("approval already reserved; reconcile existing receipts") from None


def charge(action, model, count=1):
    """Debit the authorized maximum before dispatch. Unknown outcomes stay debited."""
    production_only()
    if action not in SERVICES or model != SERVICES[action][0]:
        raise ValueError("unapproved provider model")
    job = os.getenv("FACTORYCTL_JOB_ID")
    if not job or not control.DB.is_file():
        raise ValueError("external call requires its authorized worker")
    con = connect()
    try:
        row = lookup(con, job)
        contract = json.loads(row["contract"])
        info = identify(contract)
        if info["execution_sha256"] != row["digest"] or action not in info["max_units"]:
            raise ValueError("execution or external action mismatch")
        with write(con):
            row = lookup(con, job)
            if row["status"] not in ACTIVE or row["pid"] != os.getpgrp():
                raise ValueError("worker no longer owns this job")
            receipt = approval(contract, info)
            hold = con.execute("SELECT * FROM external_reservations WHERE job=?", (job,)).fetchone()
            if not hold or hold["approval_sha"] != digest(receipt):
                raise ValueError("missing or changed approval reservation")
            if count == 0 and action == "ignis":
                return  # a contract lookup or an observation cannot create a draft
            used = json.loads(hold["used"])
            used[action] = used.get(action, 0) + count
            total = sum(receipt["max_unit_minor"][key] * number for key, number in used.items())
            if count < 1 or used[action] > info["max_units"][action] or total > receipt["budget_minor"]:
                raise ValueError("external action exceeds reservation")
            con.execute("UPDATE external_reservations SET used=? WHERE job=?", (json.dumps(used), job))
            event(con, job, "external_reserved", f"{action}:{count}")
    finally:
        con.close()
