from typing import Any, Dict, List


class ValidationError:
    def __init__(self, field, message):
        self.field = field
        self.message = message
    def __str__(self): return f"{self.field}: {self.message}"
    def __repr__(self): return f"ValidationError({self.field!r}, {self.message!r})"


def _check_type(value, expected):
    if expected is float and isinstance(value, int): return True
    return isinstance(value, expected)


def validate(data: Dict, schema: Dict) -> List[ValidationError]:
    errors = []
    for field, rules in schema.items():
        value = data.get(field)
        if value is None:
            if rules.get("required"): errors.append(ValidationError(field, "required"))
            continue
        if "type" in rules and not _check_type(value, rules["type"]):
            errors.append(ValidationError(field, f"expected {rules['type'].__name__}, got {type(value).__name__}"))
            continue
        if "min" in rules and isinstance(value, (int, float)) and value < rules["min"]:
            errors.append(ValidationError(field, f"must be >= {rules['min']}"))
        if "max" in rules and isinstance(value, (int, float)) and value > rules["max"]:
            errors.append(ValidationError(field, f"must be <= {rules['max']}"))
        if "min_length" in rules and isinstance(value, str) and len(value) < rules["min_length"]:
            errors.append(ValidationError(field, f"must be >= {rules['min_length']} chars"))
        if "max_length" in rules and isinstance(value, str) and len(value) > rules["max_length"]:
            errors.append(ValidationError(field, f"must be <= {rules['max_length']} chars"))
        if "choices" in rules and value not in rules["choices"]:
            errors.append(ValidationError(field, f"must be one of {rules['choices']}"))
        if "pattern" in rules:
            import re
            if not re.match(rules["pattern"], str(value)):
                errors.append(ValidationError(field, f"does not match pattern {rules['pattern']!r}"))
    return errors
