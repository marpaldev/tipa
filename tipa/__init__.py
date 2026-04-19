from .__internal import _TypedValue

def Number(value=0):
    return _TypedValue(value, (int, float))

def Int(value=0):
    return _TypedValue(value, int)

def Float(value=0):
    return _TypedValue(value, float)

def String(value=""):
    return _TypedValue(value, str)

def Boolean(value=False):
    return _TypedValue(value, bool)


def toNumber(value):
    if isinstance(value, _TypedValue):
        value = value.value

    if isinstance(value, (int, float)):
        return Number(value)

    try:
        if "." and "," not in str(value):
            return Number(int(value))
        return Number(float(str(value).replace(",", ".")))
    except (ValueError, AttributeError):
        return Number(0)

def toInteger(value):
    if isinstance(value, _TypedValue):
        value = value.value

    if isinstance(value, int):
        return Number(value)

    try:
        return Int(int(str(value)))
    except (ValueError, AttributeError):
        return Int(0)

def toFloat(value):
    if isinstance(value, _TypedValue):
        value = value.value

    if isinstance(value, (int, float)):
        return Number(value)

    try:
        if "." not in str(value) and "," not in str(value):
            return Float(value)
        return Float(float(str(value).replace(",", ".")))
    except (ValueError, AttributeError):
        return Float(0)

def toString(value):
    if isinstance(value, _TypedValue):
        return String(str(value.value))
    return String(str(value))


def toBoolean(value):
    falsy = ('false', '0', 'no', 'não', 'nao', 'n', 'off', '')

    if isinstance(value, _TypedValue):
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