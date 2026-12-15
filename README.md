# dev-dataclass-codegen

Generates typed Python dataclasses (with `StrEnum` enums and nested models) directly from JSON Schema files. Written in Python for developer tooling, ASTs, code generators, and linters, it runs locally and its test suite is fully testable offline.

## Problem

Hand-writing models from schemas drifts. This generator maps types, recurses into nested objects, and emits enums plus Optional fields for non-required properties.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Generate a module from a schema:

```bash
dev-dataclass-codegen user.schema.json --output models.py
```

3. Dry-run summary first:

```bash
dev-dataclass-codegen user.schema.json --dry-run
```

## Architecture

Type mapping covers integer/number/boolean/string, arrays, `additionalProperties` dicts, `$ref` names, and string enums as `StrEnum`. Nested objects become their own dataclasses named `ParentField`; required fields have no defaults.

## Usage

```python
from dev_dataclass_codegen import render_module

code = render_module(schema, root_name="User")
print(code)
```

CLI flags: positional `schema`, `--name`, `--output/-o`, and `--dry-run`.

## License

Apache-2.0. See [LICENSE](LICENSE).
