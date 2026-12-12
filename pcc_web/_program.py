# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding
from pcc_web import _values as _storage
from pcc_js._support import _Context, _default_context
from pcc_web.units import browser_ascii as unit_0498bbfebdb4
from pcc_js._program import _initialize as initialize_pcc_js
def _initialize_globals(state):
    pass

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_web" in state._packages: return
        if "pcc_web" in state._package_errors: raise state._package_errors["pcc_web"]
        initialize_pcc_js(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_web"] = error
            raise
        state._packages.add("pcc_web")

class Program:
    def __init__(self, context=None):
        self.context = _Context() if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        _initialize(self.context)

    def close(self):
        self.context.close()

    def __enter__(self):
        self.context._require_open()
        return self

    def __exit__(self, *ignored):
        self.close()

    def call(self, name, *args):
        state = self.context
        with state._lock:
            state._require_open()
            if name == "jsBrowserAsciiLower":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_0498bbfebdb4.fn_pcc_web_semantics_browser_ascii_ts_jsBro_fd8f353653(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "jsBrowserAsciiUpper":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_0498bbfebdb4.fn_pcc_web_semantics_browser_ascii_ts_jsBro_d5cf225457(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            raise KeyError(name)

    def run(self):
        return None
