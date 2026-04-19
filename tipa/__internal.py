class _TypedValue:
    __slots__ = ('_value', '_type')

    def __init__(self, value, expected_type):
        if not isinstance(value, expected_type):
            if isinstance(expected_type, tuple):
                expected_name = " | ".join(t.__name__ for t in expected_type)
            else:
                expected_name = expected_type.__name__
            raise TypeError(f"Expected {expected_name}, receive {type(value).__name__}")
        self._value = value
        self._type = expected_type

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if not isinstance(new_value, self._type):
            if isinstance(self._type, tuple):
                expected_name = " | ".join(t.__name__ for t in self._type)
            else:
                expected_name = self._type.__name__
            raise TypeError(f"Expected {expected_name}, receive {type(new_value)}")
        self._value = new_value

    def __getattr__(self, name):
        if name in ('_value', '_type'):
            raise AttributeError(name)
        return getattr(self._value, name)

    def __str__(self):
        return str(self._value)

    def __repr__(self):
        if isinstance(self._value, tuple):
            type_name = " | ".join(t.__name__ for t in self._type)
        else:
            type_name = type(self._value).__name__
        return f"TypedValue({self._value!r}, {type_name})"

    def __format__(self, format_spec):
        return format(self._value, format_spec)

    def __hash__(self):
        return hash(self._value)

    def __bool__(self):
        return bool(self._value)

    def __int__(self):
        return int(self._value)

    def __float__(self):
        return float(self._value)

    def __len__(self):
        return len(self._value)

    def __iter__(self):
        return iter(self._value)

    def __contains__(self, item):
        return item in self._value

    def _wrap(self, value):
        return _TypedValue(value, self._type)

    def __add__(self, other):
        if isinstance(other, _TypedValue):
            return type(self)(self._value + other._value, self._type)
        return type(self)(self._value + other, self._type)

    def __radd__(self, other):
        return type(self)(other + self._value, self._type)

    def __sub__(self, other):
        if isinstance(other, _TypedValue):
            return type(self)(self._value - other._value, self._type)
        return type(self)(self._value - other, self._type)

    def __rsub__(self, other):
        return type(self)(other - self._value, self._type)

    def __mul__(self, other):
        if isinstance(other, _TypedValue):
            return type(self)(self._value * other._value, self._type)
        return type(self)(self._value * other, self._type)

    def __rmul__(self, other):
        return type(self)(other * self._value, self._type)

    def __truediv__(self, other):
        other_val = other._value if isinstance(other, _TypedValue) else other
        if self._type == int:
            return type(self)(self._value // other_val, self._type)
        return type(self)(self._value / other_val, self._type)

    def __rtruediv__(self, other):
        return type(self)(other / self._value, self._type)

    def __floordiv__(self, other):
        if isinstance(other, _TypedValue):
            return type(self)(self._value // other._value, self._type)
        return type(self)(self._value // other, self._type)

    def __rfloordiv__(self, other):
        return type(self)(other // self._value, self._type)

    def __mod__(self, other):
        if isinstance(other, _TypedValue):
            return type(self)(self._value % other._value, self._type)
        return type(self)(self._value % other, self._type)

    def __rmod__(self, other):
        return type(self)(other % self._value, self._type)

    def __pow__(self, other):
        if isinstance(other, _TypedValue):
            return type(self)(self._value ** other._value, self._type)
        return type(self)(self._value ** other, self._type)

    def __rpow__(self, other):
        return type(self)(other ** self._value, self._type)

    def __eq__(self, other):
        if isinstance(other, _TypedValue):
            return self._value == other._value
        return self._value == other

    def __ne__(self, other):
        if isinstance(other, _TypedValue):
            return self._value != other._value
        return self._value != other

    def __lt__(self, other):
        if isinstance(other, _TypedValue):
            return self._value < other._value
        return self._value < other

    def __le__(self, other):
        if isinstance(other, _TypedValue):
            return self._value <= other._value
        return self._value <= other

    def __gt__(self, other):
        if isinstance(other, _TypedValue):
            return self._value > other._value
        return self._value > other

    def __ge__(self, other):
        if isinstance(other, _TypedValue):
            return self._value >= other._value
        return self._value >= other

    def upper(self):
        if isinstance(self._value, str):
            return type(self)(self._value.upper(), self._type)
        raise AttributeError(f"'{type(self._value).__name__}' object has no attribute 'upper'")

    def lower(self):
        if isinstance(self._value, str):
            return type(self)(self._value.lower(), self._type)
        raise AttributeError(f"'{type(self._value).__name__}' object has no attribute 'lower'")

    def strip(self):
        if isinstance(self._value, str):
            return type(self)(self._value.strip(), self._type)
        raise AttributeError(f"'{type(self._value).__name__}' object has no attribute 'strip'")

    def split(self, sep=None):
        if isinstance(self._value, str):
            return self._value.split(sep)
        raise AttributeError(f"'{type(self._value).__name__}' object has no attribute 'split'")