# json-schema-validator

Lightweight JSON schema validation.

```python
from validator import validate

schema = {
  'name': {'type': str, 'required': True},
  'age':  {'type': int, 'min': 0, 'max': 150},
}
errors = validate({'name': 'Alice', 'age': 30}, schema)
# []
```
