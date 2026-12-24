# pypurs: raw
class _JsSymbol:
    __slots__ = ("key",)

    def __init__(self, key: str):
        self.key = key

    def __str__(self) -> str:
        return f"Symbol({self.key})"


_REGISTRY: dict[str, _JsSymbol] = {}


def showSymbolImpl(s):
    return str(s)


def forImpl(s):
    sym = _REGISTRY.get(s)
    if sym is None:
        sym = _JsSymbol(s)
        _REGISTRY[s] = sym
    return sym


def keyForImpl(s):
    if isinstance(s, _JsSymbol) and _REGISTRY.get(s.key) is s:
        return s.key
    return None
