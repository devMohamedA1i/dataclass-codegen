import json

from dev_dataclass_codegen import render_module
from dev_dataclass_codegen.cli import main

SCHEMA = {
    "title": "User",
    "type": "object",
    "required": ["id", "name"],
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "email": {"type": "string"},
        "role": {"type": "string", "enum": ["admin", "member"]},
        "tags": {"type": "array", "items": {"type": "string"}},
        "address": {
            "type": "object",
            "required": ["city"],
            "properties": {"city": {"type": "string"}, "zip": {"type": "string"}},
        },
    },
}


def test_generation_structure():
    code = render_module(SCHEMA)
    assert "class UserRole(StrEnum):" in code
    assert 'ADMIN = "admin"' in code
    assert "class UserAddress:" in code
    assert "class User:" in code
    assert "email: Optional[str] = None" in code
    namespace = {}
    exec(code, namespace)
    user = namespace["User"](
        id=1,
        name="Ada",
        role=namespace["UserRole"].ADMIN,
        address=namespace["UserAddress"](city="Oslo"),
    )
    assert user.role.value == "admin"
    assert user.address.zip is None


def test_cli(tmp_path, capsys):
    schema = tmp_path / "schema.json"
    schema.write_text(json.dumps(SCHEMA))
    assert main([str(schema), "--dry-run"]) == 0
    assert '"User"' in capsys.readouterr().out
