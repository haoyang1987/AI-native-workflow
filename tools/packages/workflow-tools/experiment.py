"""Reconcile authorized snapshots offline, at deployment × acquisition date grain."""
from datetime import date
from decimal import Decimal, InvalidOperation
import hashlib
import json

ROUTES = {'K1': {'DataLens': 'K1', 'AdClaw': 'koa'}, 'K2': {'DataLens': 'K2'}}
METRICS = ('cost', 'revenue_d3', 'revenue_d30', 'installs', 'retained_d3')
KEYS = ('timezone', 'window', 'attribution', 'definition', 'currency', 'as_of', 'dimension')
OUTCOMES = ('win', 'loss', 'insufficient', 'invalid')


def required(row, fields):
    if not isinstance(row, dict) or any(not isinstance(row.get(k), str) or not row[k].strip() for k in fields):
        raise ValueError('Missing text in ' + ', '.join(fields))


def unique(rows, field):
    if not isinstance(rows, list) or not rows:
        raise ValueError('Missing ' + field)
    mapping = {}
    for row in rows:
        required(row, [field])
        if row[field] in mapping:
            raise ValueError('Duplicate ' + field)
        mapping[row[field]] = row
    return mapping


def observations(src, instances):
    data = {}
    as_of = date.fromisoformat(src['as_of'])
    for row in src['rows']:
        key = row['deployment_id'], row['cohort']
        age = (as_of - date.fromisoformat(key[1])).days
        if key in data or key[0] not in instances or age < 0:
            raise ValueError('Duplicate, unknown or future observation')
        values = []
        for field in METRICS:
            if row.get(field) is None and (age < 3 and field.endswith('_d3') or age < 30 and field.endswith('_d30')):
                values.append(None)
                continue
            try:
                n = Decimal(str(row[field]))
            except InvalidOperation as exc:
                raise ValueError('Invalid observation') from exc
            if not n.is_finite() or n < 0 or field in ('installs', 'retained_d3') and n != int(n):
                raise ValueError('Invalid amount or count')
            values.append(n)
        if values[-1] is not None and values[-1] > values[-2]:
            raise ValueError('Retained users exceed installs')
        data[key] = (age, values)
    return data


def totals(rows):
    mature = min(age for age, _ in rows)
    cost, d3, d30, installs, retained = [sum(v for v in col if v is not None)
                                         for col in zip(*(v for _, v in rows))]
    def ratio(a, b, day):
        return str(a / b) if b and mature >= day else None
    return dict(cohort_rows=len(rows), min_age=mature, cost=str(cost),
                roi_d3=ratio(d3, cost, 3), roi_d30=ratio(d30, cost, 30),
                multiplier=ratio(d30, d3, 30), retention_d3=ratio(retained, installs, 3))


def reconcile(raw):
    doc = json.loads(raw)
    required(doc, ('project_key', 'business_scope'))
    project, scope = doc['project_key'], doc['business_scope']
    exp = doc['experiment']
    required(exp, ('id', 'hypothesis', 'control', 'change', 'criterion', 'channel_role', 'lifecycle'))
    variants = unique(doc['asset_variant'], 'material_id')
    for row in variants.values():
        required(row, ['master', 'difference', 'tag_source'])
        if not isinstance(row.get('tags'), dict) or not all(row['tags'].get(k) for k in ('style', 'theme', 'combat', 'gameplay')):
            raise ValueError('Four structured tags required')
    deployments = unique(doc['deployment'], 'deployment_id')
    if any(row['material_id'] not in variants for row in deployments.values()):
        raise ValueError('Unknown material')
    sources = unique(doc['sources'], 'source')
    result = dict(experiment_id=exp['id'], project_key=project, business_scope=scope,
                  input_sha256=hashlib.sha256(raw).hexdigest(), sources=[], observations={})
    def finish(state):
        # A recorded judgment never changes evidence quality or issues a deployment command.
        decision = doc.get('decision')
        if decision:
            required(decision, ['outcome', 'rationale'])
            if decision['outcome'] not in OUTCOMES:
                raise ValueError('Unknown decision')
            result['decision'] = decision
            result['needs_review'] = state != 'aligned' or decision['outcome'] in ('insufficient','invalid')
        if doc.get('learning'):
            item = doc['learning']
            required(item, ('claim', 'scope', 'confidence', 'valid_from', 'review_at'))
            if not decision or not item.get('evidence_refs') or not isinstance(item.get('counterexamples'), list):
                raise ValueError('Candidate needs a decision, references and counterexamples list')
            start, end = (date.fromisoformat(item[k]) for k in ('valid_from', 'review_at'))
            if start >= end:
                raise ValueError('Invalid review window')
            result['learning'] = dict(item, status='superseded' if item.get('superseded_by') else 'pending')
        return dict(result, status=state)
    if scope.strip().lower() in ('unknown','n/a','未确认','未知','待定'):
        return finish('route_blocked')
    if any(src.get('project_key') != project or src.get('business_scope') != scope
           or name not in ROUTES.get(project, {}) or src.get('route') != ROUTES[project][name]
           for name, src in sources.items()):
        return finish('route_blocked')
    if len(sources) > 1 and len({s.get('evidence_ref') for s in sources.values()}) != len(sources):
        return finish('not_independent')
    for src in sources.values():
        required(src, ('evidence_ref', *KEYS))
        result['sources'].append({k:src.get(k) for k in ('source','route','evidence_ref','status','row_count','truncated',*KEYS)})
    if any(s.get('status') != 'ok' for s in sources.values()):
        return finish('failed')
    if any(s.get('truncated') is not False or s.get('row_count') != len(s['rows']) for s in sources.values()):
        return finish('truncated')
    if len({tuple(s[k] for k in KEYS) for s in sources.values()}) != 1:
        return finish('scope_mismatch')
    datasets = [observations(s, deployments) for s in sources.values()]
    if any({k[0] for k in data} != set(deployments) for data in datasets):
        return finish('incomplete')
    first = datasets[0]
    if any(data.keys() != first.keys() for data in datasets):
        return finish('scope_mismatch')
    if any(data != first for data in datasets):
        return finish('conflict')
    by_material = {}
    for (key, _), row in first.items():
        by_material.setdefault(deployments[key]['material_id'], []).append(row)
    result['observations'] = {k:totals(rows) for k, rows in by_material.items()}
    result['total'] = totals(list(first.values()))
    result['source_mode'] = 'single' if len(sources) == 1 else 'dual'
    if result['total']['min_age'] < 30:
        return finish('immature')
    return finish('single_source' if len(sources) == 1 else 'aligned')
