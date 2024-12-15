import re
from typing import Any, Dict, List, Union


class ValidationError:
    def __init__(self, field, message):
        self.field = field; self.message = message
    def __str__(self): return f"{self.field}: {self.message}"
    def as_dict(self): return {"field": self.field, "message": self.message}


def errors_to_dict(errors: List[ValidationError]) -> Dict[str, str]:
    return {e.field: e.message for e in errors}


def _check_type(value, expected):
    if expected is float and isinstance(value, int): return True
    return isinstance(value, expected)


def validate(data: Any, schema: Any, _prefix: str = "") -> List[ValidationError]:
    errors = []
    if not isinstance(schema, dict): return errors
    for field, rules in schema.items():
        path = f"{_prefix}.{field}" if _prefix else field
        value = data.get(field) if isinstance(data, dict) else None
        if value is None:
            if isinstance(rules, dict) and rules.get("required"):
                errors.append(ValidationError(path, "required"))
            continue
        if isinstance(rules, dict) and "type" in rules:
            if not _check_type(value, rules["type"]):
                errors.append(ValidationError(path,
                    f"expected {rules['type'].__name__}, got {type(value).__name__}"))
                continue
        if isinstance(rules, dict) and "fields" in rules:
            if not isinstance(value, dict):
                errors.append(ValidationError(path, "expected object")); continue
            errors.extend(validate(value, rules["fields"], path)); continue
        if isinstance(rules, dict) and "items" in rules:
            if not isinstance(value, list):
                errors.append(ValidationError(path, "expected array")); continue
            for i, item in enumerate(value):
                errors.extend(validate({"v": item}, {"v": rules["items"]}, f"{path}[{i}]"))
            continue
        if not isinstance(rules, dict): continue
        if "min" in rules and isinstance(value,(int,float)) and value < rules["min"]:
            errors.append(ValidationError(path, f"must be >= {rules['min']}"))
        if "max" in rules and isinstance(value,(int,float)) and value > rules["max"]:
            errors.append(ValidationError(path, f"must be <= {rules['max']}"))
        if "min_length" in rules and hasattr(value,"__len__") and len(value) < rules["min_length"]:
            errors.append(ValidationError(path, f"minimum length is {rules['min_length']}"))
        if "max_length" in rules and hasattr(value,"__len__") and len(value) > rules["max_length"]:
            errors.append(ValidationError(path, f"maximum length is {rules['max_length']}"))
        if "choices" in rules and value not in rules["choices"]:
            errors.append(ValidationError(path, f"must be one of {rules['choices']}"))
        if "pattern" in rules and not re.match(rules["pattern"], str(value)):
            errors.append(ValidationError(path, f"does not match pattern"))
    return errors


def is_valid(data, schema) -> bool:
    return len(validate(data, schema)) == 0
