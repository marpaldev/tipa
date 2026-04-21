from .__internal import TypeEngine

def Number(value=0):
    result = TypeEngine(value, (int, float))
    return result

def Int(value=0):
    result = TypeEngine(value, int)
    return result

def Float(value=0):
    result = TypeEngine(value, float)
    return result

def String(value=""):
    result = TypeEngine(value, str)
    return result

def Boolean(value=False):
    result = TypeEngine(value, bool)
    return result


def toNumber(value):
    if isinstance(value, TypeEngine):
        value = value.value

    if isinstance(value, (int, float)):
        return Number(value)

    try:
        val = float(str(value).replace(",", "."))
        return Number(int(val) if val.is_integer() else val)
    except (ValueError, AttributeError):
        return Number(0)

def toInteger(value):
    if isinstance(value, TypeEngine):
        value = value.value

    if isinstance(value, int):
        return Number(value)

    try:
        return Int(int(str(value)))
    except (ValueError, AttributeError):
        return Int(0)

def toFloat(value):
    if isinstance(value, TypeEngine):
        value = value.value

    if isinstance(value, (int, float)):
        return Number(value)

    try:
        val = float(str(value).replace(",", "."))
        if "." not in str(value) and "," not in str(value):
            return Float(value)
        return Float(val)
    except (ValueError, AttributeError):
        return Float(0)

def toString(value):
    if isinstance(value, TypeEngine):
        return String(str(value.value))
    return String(str(value))


def toBoolean(value):
    falsy = ('false', '0', 'no', 'n', 'off', '')

    if isinstance(value, TypeEngine):
        value = value.value

    if isinstance(value, bool):
        return Boolean(value)

    if isinstance(value, (int, float)):
        return Boolean(value != 0)


    if isinstance(value, str):
        value_lower = value.lower().strip()
        if value_lower not in falsy:
            return Boolean(True)
        else:
            return Boolean(False)

    return Boolean(bool(value))

__all__ = ['Number', 'String', 'Boolean', 'toNumber', 'toString', 'toBoolean']