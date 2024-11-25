# json-schema-validator

Lightweight JSON schema validation without external dependencies.

## Usage

```python
from validator import validate, is_valid, errors_to_dict

schema = {
    "name":  {"type": str, "required": True, "min_length": 2},
    "age":   {"type": int, "min": 0, "max": 150},
    "email": {"type": str, "pattern": r"^[^@]+@[^@]+\.[^@]+$"},
    "role":  {"type": str, "choices": ["admin", "user", "guest"]},
    "address": {
        "fields": {
            "city":    {"type": str, "required": True},
            "country": {"type": str, "required": True},
        }
    },
    "tags": {"type": list, "items": {"type": str}},
}

data = {"name": "Alice", "age": 30, "role": "admin",
        "address": {"city": "Warsaw", "country": "Poland"}}

errors = validate(data, schema)
# []

print(is_valid(data, schema))          # True
print(errors_to_dict(validate({}, schema)))  # {"name": "required"}
```

## Supported rules

| Rule | Types | Description |
|------|-------|-------------|
| `required` | any | Field must be present |
| `type` | any | Python type check |
| `min` / `max` | int, float | Numeric range |
| `min_length` / `max_length` | str, list | Length range |
| `choices` | any | Enum check |
| `pattern` | str | Regex match |
| `fields` | dict | Nested object schema |
| `items` | list | Per-item schema |

## License
MIT
