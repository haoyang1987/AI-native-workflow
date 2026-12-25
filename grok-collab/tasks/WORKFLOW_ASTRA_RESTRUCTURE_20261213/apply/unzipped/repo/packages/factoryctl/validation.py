"""Validate offline JSON Schemas using the locally pinned Draft 7 compiler."""
import json
import sys
from pathlib import Path

LIB = Path.home() / ".local/share/ainw-factory/python-libs"
sys.path.insert(0, str(LIB))
import fastjsonschema


def compile_schema(schema):
    def reject_external(uri):
        raise ValueError("only local JSON Schema references are supported")

    return fastjsonschema.compile(schema, handlers={
        scheme: reject_external for scheme in ("file", "http", "https")
    }, use_default=False)


def validate_schema(schema, data):
    return compile_schema(schema)(data)


def validate(contract):
    schema = json.loads(Path(__file__).with_name("task_contract.schema.json").read_text())
    try:
        return validate_schema(schema, contract)
    except fastjsonschema.JsonSchemaException:
        # Validation messages can contain the entire object or a rejected secret.
        raise ValueError("contract does not match task_contract.schema.json") from None
