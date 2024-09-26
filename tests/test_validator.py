import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from validator import validate

SCHEMA = {
    "name": {"type": str, "required": True, "min_length": 2},
    "age":  {"type": int, "min": 0, "max": 150},
    "role": {"type": str, "choices": ["admin","user","guest"]},
}

def test_valid():
    assert validate({"name": "Alice", "age": 25, "role": "admin"}, SCHEMA) == []

def test_required():
    errs = validate({}, SCHEMA)
    fields = [e.field for e in errs]
    assert "name" in fields

def test_type_error():
    errs = validate({"name": "Bob", "age": "old"}, SCHEMA)
    assert any(e.field == "age" for e in errs)

def test_choices():
    errs = validate({"name": "Bob", "role": "superuser"}, SCHEMA)
    assert any(e.field == "role" for e in errs)

def test_min_length():
    errs = validate({"name": "X"}, SCHEMA)
    assert any(e.field == "name" for e in errs)

def test_nested():
    schema = {"address": {"fields": {"city": {"type": str, "required": True}}}}
    assert validate({"address": {"city": "London"}}, schema) == []
    errs = validate({"address": {}}, schema)
    assert any("city" in e.field for e in errs)

if __name__ == "__main__":
    test_valid(); test_required(); test_type_error()
    test_choices(); test_min_length(); test_nested()
    print("All tests passed.")
