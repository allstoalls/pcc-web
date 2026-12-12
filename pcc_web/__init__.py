from ._program import Program
from ._support import PortableFault, _default_context
_default_program = Program(_default_context)
__version__ = "0.1.0a0"

def jsBrowserAsciiLower(arg0):
    return _default_program.call("jsBrowserAsciiLower", arg0)

def jsBrowserAsciiUpper(arg0):
    return _default_program.call("jsBrowserAsciiUpper", arg0)
