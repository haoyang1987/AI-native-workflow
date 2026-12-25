"""Bounded Gemini CLI call from a clean directory, with locally validated results."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as data:
        for block in iter(lambda: data.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def atomic(path, receipt):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile('w', dir=target.parent, delete=False, encoding='utf-8') as tmp:
        json.dump(receipt, tmp, ensure_ascii=False, indent=2, allow_nan=False)
        tmp.write('\n')
    os.replace(tmp.name, target)


def parse_output(raw, schema):
    from validation import validate_schema
    envelope = json.loads(raw)
    if not isinstance(envelope, dict) or envelope.get('status') != 'SUCCESS':
        raise ValueError('provider did not return a SUCCESS envelope')
    if 'structured_output' not in envelope:
        raise ValueError('provider omitted structured_output')
    result = envelope['structured_output']
    validate_schema(schema, result)
    return result


def invoke(model, schema_name, prompt, workspace, add_dir=None):
    from identity import charge
    action = {"creative_spec": "creative", "aesthetic_rubric": "aesthetic"}[schema_name]
    schema = HERE / (schema_name + '.schema.json')
    args = [str(Path.home()/'.local/bin/agy'), '-p', prompt, '--model', model,
            '--json-schema', str(schema), '--output-format', 'json',
            '--disable-slash-commands', '--print-timeout', '180s']
    # Returned prompts and scores are data. Neither node may run shell/MCP
    # actions, modify files, or direct a browser to a publishing endpoint.
    deny = ['command(*)','mcp(*)','write_file(*)','read_url(*)','execute_url(*)']
    if add_dir is None:
        deny.append('read_file(*)')
    args.extend(['--mode','plan','--settings',json.dumps({'permissions':{'deny':deny}})])
    if add_dir is not None:
        args.extend(['--add-dir', str(add_dir)])
    start = time.monotonic()
    receipt = dict(model=model, schema=schema.name, schema_sha256=digest(schema), api_calls=1)
    charge(action, model)
    try:
        proc = subprocess.run(args, cwd=workspace, capture_output=True, text=True,
                              stdin=subprocess.DEVNULL, timeout=187)
        receipt['exit'] = proc.returncode
        if proc.returncode:
            # Store the actionable category instead of arbitrary tool output (URLs or tokens).
            detail = (proc.stdout + proc.stderr).lower()
            terms = ['not currently available in your location', 'location_not_eligible', 'quota', 'capacity', 'rate limit', 'timed out',
                     'deadline', 'unauthenticated', 'permission denied', 'invalid model',
                     'invalid argument', 'schema', 'not logged in']
            category = next((term for term in terms if term in detail), 'provider returned an error')
            if category == 'not currently available in your location':
                category = 'location_not_eligible'
            raise RuntimeError(category)
        receipt['result'] = parse_output(proc.stdout, json.loads(schema.read_text()))
        envelope = json.loads(proc.stdout)
        receipt['num_turns'] = envelope.get('num_turns')
        receipt['usage'] = {key:value for key,value in envelope.get('usage',{}).items()
                            if key.endswith('_tokens') and type(value) is int}
    except subprocess.TimeoutExpired:
        receipt['error'] = 'provider timeout'
    except RuntimeError as exc:
        receipt['error'] = str(exc)[:100]
    except (OSError, ValueError, ImportError) as exc:
        receipt['error'] = type(exc).__name__
    except Exception as exc:
        receipt['error'] = 'schema validation failed: ' + type(exc).__name__
    receipt['seconds'] = round(time.monotonic() - start, 3)
    return receipt
