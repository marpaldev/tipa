class TypeEngine:
    __slots__ = ('__value', '__type')

    def __init__(self, value, expected_type):
        if not isinstance(value, expected_type):
            expected_name = " | ".join(t.__name__ for t in expected_type) if isinstance(expected_type, tuple) else expected_type.__name__
            raise TypeError(f"Expected {expected_name}, receive {type(value).__name__}")
        self.__value = value
        self.__type = expected_type

    @property
    def value(self):
        return self.__value

    @value.setter
    def value(self, new_value):
        if not isinstance(new_value, self.__type):
            if isinstance(self.__type, tuple):
                expected_name = " | ".join(t.__name__ for t in self.__type)
            else:
                expected_name = self.__type.__name__
            raise TypeError(f"Expected {expected_name}, receive {type(new_value)}")
        self.__value = new_value

    def __getattr__(self, name):
        if name in ('_value', '_type'):
            raise AttributeError(name)
        return getattr(self.__type, name)

    def __str__(self):
        return str(self.__value)

    def __repr__(self):
        if isinstance(self.__value, tuple):
            type_name = " | ".join(t.__name__ for t in self.__type)
        else:
            type_name = type(self.__value).__name__
        return f"TypedValue({self.__value!r}, {type_name})"

    def __format__(self, format_spec):
        return format(self.__value, format_spec)

    def __hash__(self):
        return hash(self.__value)

    def __bool__(self):
        return bool(self.__value)

    def __int__(self):
        return int(self.__value)

    def __float__(self):
        return float(self.__value)

    def __len__(self):
        return len(self.__value)

    def __iter__(self):
        return iter(self.__value)

    def __contains__(self, item):
        return item in self.__value

    def _wrap(self, value):
        return TypeEngine(value, self.__type)

    def __add__(self, other):
        if isinstance(other, TypeEngine):
            return type(self)(self.__value + other.__value, self.__type)
        return type(self)(self.__value + other, self.__type)

    def __radd__(self, other):
        return type(self)(other + self.__value, self.__type)

    def __sub__(self, other):
        if isinstance(other, TypeEngine):
            return type(self)(self.__value - other.__value, self.__type)
        return type(self)(self.__value - other, self.__type)

    def __rsub__(self, other):
        return type(self)(other - self.__value, self.__type)

    def __mul__(self, other):
        if isinstance(other, TypeEngine):
            return type(self)(self.__value * other.__value, self.__type)
        return type(self)(self.__value * other, self.__type)

    def __rmul__(self, other):
        return type(self)(other * self.__value, self.__type)

    def __truediv__(self, other):
        other_val = other.__value if isinstance(other, TypeEngine) else other
        if self.__type == int:
            return type(self)(self.__value // other_val, self.__type)
        return type(self)(self.__value / other_val, self.__type)

    def __rtruediv__(self, other):
        return type(self)(other / self.__value, self.__type)

    def __floordiv__(self, other):
        if isinstance(other, TypeEngine):
            return type(self)(self.__value // other.__value, self.__type)
        return type(self)(self.__value // other, self.__type)

    def __rfloordiv__(self, other):
        return type(self)(other // self.__value, self.__type)

    def __mod__(self, other):
        if isinstance(other, TypeEngine):
            return type(self)(self.__value % other.__value, self.__type)
        return type(self)(self.__value % other, self.__type)

    def __rmod__(self, other):
        return type(self)(other % self.__value, self.__type)

    def __pow__(self, other):
        if isinstance(other, TypeEngine):
            return type(self)(self.__value ** other.__value, self.__type)
        return type(self)(self.__value ** other, self.__type)

    def __rpow__(self, other):
        return type(self)(other ** self.__value, self.__type)

    def __eq__(self, other):
        if isinstance(other, TypeEngine):
            return self.__value == other.__value
        return self.__value == other

    def __ne__(self, other):
        if isinstance(other, TypeEngine):
            return self.__value != other.__value
        return self.__value != other

    def __lt__(self, other):
        if isinstance(other, TypeEngine):
            return self.__value < other.__value
        return self.__value < other

    def __le__(self, other):
        if isinstance(other, TypeEngine):
            return self.__value <= other.__value
        return self.__value <= other

    def __gt__(self, other):
        if isinstance(other, TypeEngine):
            return self.__value > other.__value
        return self.__value > other

    def __ge__(self, other):
        if isinstance(other, TypeEngine):
            return self.__value >= other.__value
        return self.__value >= other

    def upper(self):
        if isinstance(self.__value, str):
            return type(self)(self.__value.upper(), self.__type)
        raise AttributeError(f"'{type(self.__value).__name__}' object has no attribute 'upper'")

    def lower(self):
        if isinstance(self.__value, str):
            return type(self)(self.__value.lower(), self.__type)
        raise AttributeError(f"'{type(self.__value).__name__}' object has no attribute 'lower'")

    def strip(self):
        if isinstance(self.__value, str):
            return type(self)(self.__value.strip(), self.__type)
        raise AttributeError(f"'{type(self.__value).__name__}' object has no attribute 'strip'")

    def split(self, sep=None):
        if isinstance(self.__value, str):
            return self.__value.split(sep)
        raise AttributeError(f"'{type(self.__value).__name__}' object has no attribute 'split'")