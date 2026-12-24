# pypurs: raw
import sys


class _EventEmitter:
    def __init__(self):
        self._listeners: dict = {}
        self._max_listeners = 10

    def on(self, event_name, cb):
        self._listeners.setdefault(event_name, []).append((cb, False))
        return self

    def once(self, event_name, cb):
        self._listeners.setdefault(event_name, []).append((cb, True))
        return self

    def prependListener(self, event_name, cb):
        self._listeners.setdefault(event_name, []).insert(0, (cb, False))
        return self

    def prependOnceListener(self, event_name, cb):
        self._listeners.setdefault(event_name, []).insert(0, (cb, True))
        return self

    def off(self, event_name, cb):
        lst = self._listeners.get(event_name)
        if lst:
            for i in range(len(lst) - 1, -1, -1):
                if lst[i][0] is cb or lst[i][0] == cb:
                    del lst[i]
                    break
            if not lst:
                del self._listeners[event_name]
        return self

    def emit(self, event_name, *args):
        lst = self._listeners.get(event_name)
        if not lst:
            return False
        snapshot = list(lst)
        remaining = [entry for entry in lst if not entry[1]]
        if remaining:
            self._listeners[event_name] = remaining
        else:
            self._listeners.pop(event_name, None)
        for cb, _is_once in snapshot:
            cb(*args)
        return True

    def eventNames(self):
        return list(self._listeners.keys())

    def listenerCount(self, event_name):
        return len(self._listeners.get(event_name, ()))

    def getMaxListeners(self):
        return self._max_listeners

    def setMaxListeners(self, n):
        self._max_listeners = n
        return self


sys.modules["_pypurs_event_emitter_cls"] = _EventEmitter


def new():
    return _EventEmitter()


def unsafeEmitFn(emitter):
    return emitter.emit


def eventNamesImpl(emitter):
    return emitter.eventNames()


def symbolOrStr(left, right, sym):
    if isinstance(sym, str):
        return right(sym)
    return left(sym)


def getMaxListenersImpl(emitter):
    return emitter.getMaxListeners()


def listenerCountImpl(emitter, event_name):
    return emitter.listenerCount(event_name)


def unsafeOff(emitter, event_name, cb):
    return emitter.off(event_name, cb)


def unsafeOn(emitter, event_name, cb):
    return emitter.on(event_name, cb)


def unsafeOnce(emitter, event_name, cb):
    return emitter.once(event_name, cb)


def unsafePrependListener(emitter, event_name, cb):
    return emitter.prependListener(event_name, cb)


def unsafePrependOnceListener(emitter, event_name, cb):
    return emitter.prependOnceListener(event_name, cb)


def setMaxListenersImpl(emitter, max_n):
    return emitter.setMaxListeners(max_n)
