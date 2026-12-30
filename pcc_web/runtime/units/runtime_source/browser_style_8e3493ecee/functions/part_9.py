# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_style_ts_cssName_11753____a87eb0678c(state, local_t2p_l9214_434e83b2c8_0) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_cssName_11753____a87eb0678c"
    with state._heap.frame(state, (local_t2p_l9214_434e83b2c8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l9214_434e83b2c8_0.get()
                value_3 = value_2 == "userSelect"
                if value_3:
                    try:
                        return "user-select"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9214_434e83b2c8_0.get()
                value_5 = value_4 == "whiteSpace"
                if value_5:
                    try:
                        return "white-space"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l9214_434e83b2c8_0.get()
                value_7 = value_6 == "wordBreak"
                if value_7:
                    try:
                        return "word-break"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l9214_434e83b2c8_0.get()
                value_9 = value_8 == "scrollBehavior"
                if value_9:
                    try:
                        return "scroll-behavior"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l9214_434e83b2c8_0.get()
                value_11 = value_10 == "overflowAnchor"
                if value_11:
                    try:
                        return "overflow-anchor"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l9214_434e83b2c8_0.get()
                value_13 = value_12 == "gridColumn"
                if value_13:
                    try:
                        return "grid-column"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l9214_434e83b2c8_0.get()
                value_15 = value_14 == "gridRow"
                if value_15:
                    try:
                        return "grid-row"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l9214_434e83b2c8_0.get()
                value_17 = value_16 == "gridArea"
                if value_17:
                    try:
                        return "grid-area"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l9214_434e83b2c8_0.get()
                value_19 = value_18 == "gridColumnStart"
                if value_19:
                    try:
                        return "grid-column-start"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l9214_434e83b2c8_0.get()
                value_21 = value_20 == "gridColumnEnd"
                if value_21:
                    try:
                        return "grid-column-end"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l9214_434e83b2c8_0.get()
                value_23 = value_22 == "gridRowStart"
                if value_23:
                    try:
                        return "grid-row-start"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l9214_434e83b2c8_0.get()
                value_25 = value_24 == "gridRowEnd"
                if value_25:
                    try:
                        return "grid-row-end"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l9214_434e83b2c8_0.get()
                value_27 = value_26 == "colorScheme"
                if value_27:
                    try:
                        return "color-scheme"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l9214_434e83b2c8_0.get()
                value_29 = value_28 == "gridTemplateColumns"
                if value_29:
                    try:
                        return "grid-template-columns"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l9214_434e83b2c8_0.get()
                value_31 = value_30 == "gridTemplateRows"
                if value_31:
                    try:
                        return "grid-template-rows"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l9214_434e83b2c8_0.get()
                value_33 = value_32 == "anchorName"
                if value_33:
                    try:
                        return "anchor-name"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l9214_434e83b2c8_0.get()
                value_35 = value_34 == "positionAnchor"
                if value_35:
                    try:
                        return "position-anchor"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l9214_434e83b2c8_0.get()
                value_37 = value_36 == "minWidth"
                if value_37:
                    try:
                        return "min-width"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l9214_434e83b2c8_0.get()
                value_39 = value_38 == "minHeight"
                if value_39:
                    try:
                        return "min-height"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l9214_434e83b2c8_0.get()
                value_41 = value_40 == "maxWidth"
                if value_41:
                    try:
                        return "max-width"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l9214_434e83b2c8_0.get()
                value_43 = value_42 == "maxHeight"
                if value_43:
                    try:
                        return "max-height"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l9214_434e83b2c8_0.get()
                value_45 = value_44 == "overflowX"
                if value_45:
                    try:
                        return "overflow-x"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l9214_434e83b2c8_0.get()
                value_47 = value_46 == "overflowY"
                if value_47:
                    try:
                        return "overflow-y"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_48 = local_t2p_l9214_434e83b2c8_0.get()
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4 = False
def fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4(state, local_t2p_l9243_f998fa8cb6_0):
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4"
    global _linked_fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_5d0161522735, unit_98bdfc8f3ce0, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_4 as unit_5d0161522735
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4 = True
    with state._heap.frame(state, (local_t2p_l9243_f998fa8cb6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l9243_f998fa8cb6_0.get()
                        _stmt_stack[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l9244_15571a8d21_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l9244_15571a8d21_3)
                            value_6 = value_5
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domStyleK_8cd2716679(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domStyleK_8cd2716679(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _roots.keep(unit_b1718dedae56.Type_t2p_rt_browser_style_ts_JsBrowserStyles__101ffb126a(value_2, value_6, value_8, value_10))
                        local_t2p_l9245_4820503085_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l9245_4820503085_11)
                    value_14 = value_13
                local_t2p_l9246_c490624ae1_14 = value_14
                _roots.scopes[-1].append(local_t2p_l9246_c490624ae1_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = local_t2p_l9243_f998fa8cb6_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                local_t2p_l9247_62688ede0f_18 = value_18
                _roots.scopes[-1].append(local_t2p_l9247_62688ede0f_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l9247_62688ede0f_18
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("CSSStyleDeclaration")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_21, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l9248_69edc1768f_24 = value_24
                _roots.scopes[-1].append(local_t2p_l9248_69edc1768f_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_26 = _Cell("HTMLElement")
                        value_27 = _Cell("SVGElement")
                        value_28 = _Vector([value_26, value_27], 2)
                        local_t2p_l9249_2e4b543177_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l9249_2e4b543177_28)
                    value_31 = value_30
                local_t2p_l9250_21b8173bb1_31 = value_31
                _roots.scopes[-1].append(local_t2p_l9250_21b8173bb1_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9251_8ab93f8b6b_32 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_34 = local_t2p_l9251_8ab93f8b6b_32
                            value_35 = local_t2p_l9250_21b8173bb1_31
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = len(value_36.cells)
                            value_38 = int(value_37) & ((1 << 64) - 1)
                            value_39 = float(value_38)
                            value_40 = value_34 < value_39
                            value_41 = value_40
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_41:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = local_t2p_l9250_21b8173bb1_31
                                    if value_42 is None:
                                        raise PortableFault(1, None)
                                    value_43 = value_42.get()
                                    value_44 = local_t2p_l9251_8ab93f8b6b_32
                                    value_45 = value_44
                                    if math.isnan(value_45):
                                        value_45 = 0
                                    elif math.isinf(value_45):
                                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                    else:
                                        value_45 = int(value_45)
                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                    if value_46 < 0 or value_46 >= len(value_43.cells):
                                        raise PortableFault(1, None)
                                    value_47 = value_43.cells[value_46].get()
                                    local_t2p_l9252_a4bec8a81a_47 = value_47
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l9252_a4bec8a81a_47
                                    value_50 = value_49 == "SVGElement"
                                    if value_50:
                                        value_51 = "http://www.w3.org/2000/svg"
                                    else:
                                        value_51 = "http://www.w3.org/1999/xhtml"
                                    local_t2p_l9253_53ea4adc9d_51 = value_51
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_53 = local_t2p_l9247_62688ede0f_18
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l9252_a4bec8a81a_47
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(True)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_54, value_56, value_57)
                                    _stmt_stack[-1].append(value_58)
                                    local_t2p_l9254_db552aa86e_58 = value_58
                                    _roots.scopes[-1].append(local_t2p_l9254_db552aa86e_58)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l9254_db552aa86e_58
                                    value_61 = _storage._copy_722c8d56560652(value_60, False)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = local_t2p_l9252_a4bec8a81a_47
                                    value_64 = value_63 + ".prototype"
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell("style")
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell("get")
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l9246_c490624ae1_14
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l9247_62688ede0f_18
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l9248_69edc1768f_24
                                    value_73 = _storage._copy_722c8d56560652(value_72, False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l9253_53ea4adc9d_51
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    def value_77(capture0, capture1, capture2, capture3):
                                        def invoke(argument4, argument5):
                                            return unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_78 = capture0.get()
                                            value_79 = _Cell(value_78)
                                            value_80 = capture1.get()
                                            value_81 = _Cell(value_80)
                                            value_82 = capture2.get()
                                            value_83 = _storage._copy_722c8d56560652(value_82, True)
                                            value_84 = _Cell(value_83)
                                            value_85 = capture3.get()
                                            value_86 = _Cell(value_85)
                                            return value_77(value_79, value_81, value_84, value_86)
                                        return _Function(unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee, invoke, clone, state._function_code(unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee), (state, capture0, capture1, capture2, capture3,))
                                    value_87 = _roots.keep(value_77(value_69, value_71, value_74, value_76))
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_62, value_65, value_66, value_67, value_88)
                                    _stmt_stack[-1].append(value_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l9254_db552aa86e_58
                                    value_91 = _storage._copy_722c8d56560652(value_90, False)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = local_t2p_l9252_a4bec8a81a_47
                                    value_94 = value_93 + ".prototype"
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell("style")
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell("set")
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l9246_c490624ae1_14
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l9247_62688ede0f_18
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = local_t2p_l9253_53ea4adc9d_51
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    def value_104(capture0, capture1, capture2):
                                        def invoke(argument3, argument4):
                                            return unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_105 = capture0.get()
                                            value_106 = _Cell(value_105)
                                            value_107 = capture1.get()
                                            value_108 = _Cell(value_107)
                                            value_109 = capture2.get()
                                            value_110 = _Cell(value_109)
                                            return value_104(value_106, value_108, value_110)
                                        return _Function(unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786, invoke, clone, state._function_code(unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786), (state, capture0, capture1, capture2,))
                                    value_111 = _roots.keep(value_104(value_99, value_101, value_103))
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_92, value_95, value_96, value_97, value_112)
                                    _stmt_stack[-1].append(value_113)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_114 = local_t2p_l9251_8ab93f8b6b_32
                                value_115 = value_114 + 1.0
                                local_t2p_l9251_8ab93f8b6b_32 = value_115
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_116 = [_Cell(item) for item in ("setProperty", "getPropertyValue", "getPropertyPriority", "removeProperty", "item",)]
                        value_117 = _Vector(value_116, 5)
                        local_t2p_l9255_d19cb32dcb_117 = _roots.bind(_Cell(value_117))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_119 = _roots.keep(local_t2p_l9255_d19cb32dcb_117)
                    value_120 = value_119
                local_t2p_l9256_0ddecab6c3_120 = value_120
                _roots.scopes[-1].append(local_t2p_l9256_0ddecab6c3_120)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9257_c25cbeb774_121 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_123 = local_t2p_l9257_c25cbeb774_121
                            value_124 = local_t2p_l9256_0ddecab6c3_120
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124.get()
                            value_126 = len(value_125.cells)
                            value_127 = int(value_126) & ((1 << 64) - 1)
                            value_128 = float(value_127)
                            value_129 = value_123 < value_128
                            value_130 = value_129
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_130:
                            break
                        try:
                            try:
                                value_131 = local_t2p_l9256_0ddecab6c3_120
                                if value_131 is None:
                                    raise PortableFault(1, None)
                                value_132 = value_131.get()
                                value_133 = local_t2p_l9257_c25cbeb774_121
                                value_134 = value_133
                                if math.isnan(value_134):
                                    value_134 = 0
                                elif math.isinf(value_134):
                                    value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                                else:
                                    value_134 = int(value_134)
                                value_135 = int(value_134) & ((1 << 64) - 1)
                                if value_135 < 0 or value_135 >= len(value_132.cells):
                                    raise PortableFault(1, None)
                                value_136 = value_132.cells[value_135].get()
                                local_t2p_l9258_07f97926cd_136 = value_136
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_138 = local_t2p_l9248_69edc1768f_24
                                value_139 = _storage._copy_722c8d56560652(value_138, False)
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell("CSSStyleDeclaration.prototype")
                                _stmt_stack[-1].append(value_141)
                                value_142 = local_t2p_l9258_07f97926cd_136
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell("value")
                                _stmt_stack[-1].append(value_144)
                                value_145 = local_t2p_l9246_c490624ae1_14
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = local_t2p_l9258_07f97926cd_136
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                def value_149(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_150 = capture0.get()
                                        value_151 = _Cell(value_150)
                                        value_152 = capture1.get()
                                        value_153 = _Cell(value_152)
                                        return value_149(value_151, value_153)
                                    return _Function(unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d, invoke, clone, state._function_code(unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d), (state, capture0, capture1,))
                                value_154 = _roots.keep(value_149(value_146, value_148))
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_140, value_141, value_143, value_144, value_155)
                                _stmt_stack[-1].append(value_156)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_157 = local_t2p_l9257_c25cbeb774_121
                                value_158 = value_157 + 1.0
                                local_t2p_l9257_c25cbeb774_121 = value_158
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_159 = _Cell("cssText")
                        value_160 = _Cell("length")
                        value_161 = _Cell("parentRule")
                        value_162 = _Vector([value_159, value_160, value_161], 3)
                        local_t2p_l9259_cdd9668ec1_162 = _roots.bind(_Cell(value_162))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_164 = _roots.keep(local_t2p_l9259_cdd9668ec1_162)
                    value_165 = value_164
                local_t2p_l9260_b74d482064_165 = value_165
                _roots.scopes[-1].append(local_t2p_l9260_b74d482064_165)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9261_8dbaca5ac0_166 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_168 = local_t2p_l9261_8dbaca5ac0_166
                            value_169 = local_t2p_l9260_b74d482064_165
                            if value_169 is None:
                                raise PortableFault(1, None)
                            value_170 = value_169.get()
                            value_171 = len(value_170.cells)
                            value_172 = int(value_171) & ((1 << 64) - 1)
                            value_173 = float(value_172)
                            value_174 = value_168 < value_173
                            value_175 = value_174
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_175:
                            break
                        try:
                            try:
                                value_176 = local_t2p_l9260_b74d482064_165
                                if value_176 is None:
                                    raise PortableFault(1, None)
                                value_177 = value_176.get()
                                value_178 = local_t2p_l9261_8dbaca5ac0_166
                                value_179 = value_178
                                if math.isnan(value_179):
                                    value_179 = 0
                                elif math.isinf(value_179):
                                    value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                                else:
                                    value_179 = int(value_179)
                                value_180 = int(value_179) & ((1 << 64) - 1)
                                if value_180 < 0 or value_180 >= len(value_177.cells):
                                    raise PortableFault(1, None)
                                value_181 = value_177.cells[value_180].get()
                                local_t2p_l9262_2cdfd52cb4_181 = value_181
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_183 = local_t2p_l9248_69edc1768f_24
                                value_184 = _storage._copy_722c8d56560652(value_183, False)
                                _stmt_stack[-1].append(value_184)
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = _Cell("CSSStyleDeclaration.prototype")
                                _stmt_stack[-1].append(value_186)
                                value_187 = local_t2p_l9262_2cdfd52cb4_181
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell("get")
                                _stmt_stack[-1].append(value_189)
                                value_190 = local_t2p_l9246_c490624ae1_14
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = local_t2p_l9262_2cdfd52cb4_181
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                def value_194(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_195 = capture0.get()
                                        value_196 = _Cell(value_195)
                                        value_197 = capture1.get()
                                        value_198 = _Cell(value_197)
                                        return value_194(value_196, value_198)
                                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f), (state, capture0, capture1,))
                                value_199 = _roots.keep(value_194(value_191, value_193))
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_185, value_186, value_188, value_189, value_200)
                                _stmt_stack[-1].append(value_201)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_202 = local_t2p_l9261_8dbaca5ac0_166
                                value_203 = value_202 + 1.0
                                local_t2p_l9261_8dbaca5ac0_166 = value_203
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_204 = local_t2p_l9248_69edc1768f_24
                value_205 = _storage._copy_722c8d56560652(value_204, False)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell("CSSStyleDeclaration.prototype")
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("cssText")
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell("set")
                _stmt_stack[-1].append(value_209)
                value_210 = local_t2p_l9246_c490624ae1_14
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                def value_212(capture0):
                    def invoke(argument1, argument2):
                        return unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_213 = capture0.get()
                        value_214 = _Cell(value_213)
                        return value_212(value_214)
                    return _Function(unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95, invoke, clone, state._function_code(unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95), (state, capture0,))
                value_215 = _roots.keep(value_212(value_211))
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_206, value_207, value_208, value_209, value_216)
                _stmt_stack[-1].append(value_217)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_218 = local_t2p_l9246_c490624ae1_14
                _roots.operands[0].append(value_218)
                return value_218
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d = False
def fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d(state, local_t2p_l9391_e08bbde2fe_0, local_t2p_l9392_b9740d91db_1) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d"
    global _linked_fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d = True
    with state._heap.frame(state, (local_t2p_l9391_e08bbde2fe_0, local_t2p_l9392_b9740d91db_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9391_e08bbde2fe_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("html")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_4, value_5, value_6)
                local_t2p_l9393_acc38548a2_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l9393_acc38548a2_7
                value_10 = value_9 < 0.0
                if value_10:
                    value_12 = -(1.0)
                    value_11 = value_12
                else:
                    value_13 = local_t2p_l9391_e08bbde2fe_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l9393_acc38548a2_7
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell("head")
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_14, value_16, value_17)
                    value_11 = value_18
                local_t2p_l9394_a7b76eefe1_18 = value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_20 = local_t2p_l9394_a7b76eefe1_18
                value_21 = value_20 >= 0.0
                if value_21:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l9391_e08bbde2fe_0.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l9394_a7b76eefe1_18
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_23, value_25)
                            _stmt_stack[-1].append(value_26)
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
                            _stmt_stack[-1].append(value_28)
                            local_t2p_l9395_c8aff6b44d_28 = _roots.bind(_Cell(value_28))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l9396_a8db7fbeb2_29 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_31 = local_t2p_l9396_a8db7fbeb2_29
                                        value_32 = local_t2p_l9395_c8aff6b44d_28.get()
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_34 = len(value_33.cells)
                                        value_35 = int(value_34) & ((1 << 64) - 1)
                                        value_36 = float(value_35)
                                        value_37 = value_31 < value_36
                                        value_38 = value_37
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_38:
                                        break
                                    try:
                                        def value_39():
                                            nonlocal local_t2p_l9393_acc38548a2_7, local_t2p_l9394_a7b76eefe1_18, local_t2p_l9396_a8db7fbeb2_29
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_40 = local_t2p_l9395_c8aff6b44d_28.get()
                                                    if value_40 is None:
                                                        raise PortableFault(1, None)
                                                    value_41 = value_40.get()
                                                    value_42 = local_t2p_l9396_a8db7fbeb2_29
                                                    value_43 = value_42
                                                    if math.isnan(value_43):
                                                        value_43 = 0
                                                    elif math.isinf(value_43):
                                                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                                    else:
                                                        value_43 = int(value_43)
                                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                                    if value_44 < 0 or value_44 >= len(value_41.cells):
                                                        raise PortableFault(1, None)
                                                    value_45 = value_41.cells[value_44].get()
                                                    local_t2p_l9397_ec00732645_45 = value_45
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_47 = local_t2p_l9391_e08bbde2fe_0.get()
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = _Cell(value_47)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = local_t2p_l9397_ec00732645_45
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_48, value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    if value_51 is None:
                                                        raise PortableFault(1, None)
                                                    value_52 = value_51.get()
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
                                                    value_54 = value_53 != "style"
                                                    value_55 = value_54
                                                    if not value_54:
                                                        value_56 = local_t2p_l9391_e08bbde2fe_0.get()
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = _Cell(value_56)
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = local_t2p_l9397_ec00732645_45
                                                        value_59 = _Cell(value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = _Cell("disabled")
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_57, value_59, value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = value_61.tag
                                                        value_63 = value_62 != 1
                                                        value_55 = value_63
                                                    if value_55:
                                                        with _roots.heap.statement_context:
                                                            raise _Continue()
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_64 = local_t2p_l9391_e08bbde2fe_0.get()
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = _Cell(value_64)
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = local_t2p_l9397_ec00732645_45
                                                    value_67 = _Cell(value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962(state, value_65, value_67)
                                                    _stmt_stack[-1].append(value_68)
                                                    local_t2p_l9398_852eeb20cc_68 = value_68
                                                    _roots.scopes[-1].append(local_t2p_l9398_852eeb20cc_68)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_70 = local_t2p_l9398_852eeb20cc_68
                                                    value_71 = _storage._read_tag_722c8d56560652(value_70, _roots.operands[-1])
                                                    value_72 = value_71 == 4
                                                    if value_72:
                                                        with _roots.heap.statement_context:
                                                            value_73 = local_t2p_l9392_b9740d91db_1.get()
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = local_t2p_l9398_852eeb20cc_68
                                                            if value_74.tag != 4:
                                                                raise PortableFault(1, None)
                                                            value_75 = value_74._read(0)
                                                            if value_73 is None:
                                                                raise PortableFault(1, None)
                                                            value_76 = value_73.invoke(value_75)
                                                    else:
                                                        pass
                                        value_39()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_77():
                                            nonlocal local_t2p_l9393_acc38548a2_7, local_t2p_l9394_a7b76eefe1_18, local_t2p_l9396_a8db7fbeb2_29
                                            try:
                                                value_78 = local_t2p_l9396_a8db7fbeb2_29
                                                value_79 = value_78 + 1.0
                                                local_t2p_l9396_a8db7fbeb2_29 = value_79
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_77()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f(state, local_t2p_l9647_48a619953a_0, local_t2p_l9648_b614a2914e_1, local_t2p_l9649_d43b5dfdae_2, local_t2p_l9650_342551c6af_3):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f, unit_5d0161522735, unit_c5fed1039dd5, unit_ec3a391ded23, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_4 as unit_5d0161522735
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f = True
    with state._heap.frame(state, (local_t2p_l9647_48a619953a_0, local_t2p_l9648_b614a2914e_1, local_t2p_l9649_d43b5dfdae_2, local_t2p_l9650_342551c6af_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l9647_48a619953a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l9649_d43b5dfdae_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_5d0161522735.fn_t2p_rt_browser_style_ts_state_10496____82d5921842(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
                _stmt_stack[-1].append(value_12)
                local_t2p_l9651_ba6df1aa07_12 = value_12
                _roots.scopes[-1].append(local_t2p_l9651_ba6df1aa07_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l9648_b614a2914e_1.get()
                value_15 = value_14 == "cssText"
                if value_15:
                    value_17 = local_t2p_l9651_ba6df1aa07_12
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b(state, value_18)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_20)
                    _stmt_stack[-1].append(value_21)
                    value_16 = value_21
                else:
                    value_22 = local_t2p_l9648_b614a2914e_1.get()
                    value_23 = value_22 == "length"
                    if value_23:
                        value_25 = local_t2p_l9651_ba6df1aa07_12
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = len(value_26.cells)
                        value_28 = int(value_27) & ((1 << 64) - 1)
                        value_29 = float(value_28)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_24 = value_31
                    else:
                        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_32)
                        value_24 = value_32
                    value_16 = value_24
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2(state, local_t2p_l9756_ff7bb24b63_0, local_t2p_l9757_d242948c32_1, local_t2p_l9758_5513250c55_2, local_t2p_l9759_ac07cf291e_3, local_t2p_l9760_a6f4ea1704_4, local_t2p_l9761_27eb053c94_5, local_t2p_l9762_e203e9af05_6, local_t2p_l9763_da2f1b2650_7, local_t2p_l9764_447089409e_8, local_t2p_l9765_25bb84e65b_9, local_t2p_l9766_f189a9320f_10, local_t2p_l9767_67eb9e8139_11):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2, unit_39a64f92dd72, unit_42e4f92d4c43, unit_71732140551d, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_6 as unit_39a64f92dd72
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2 = True
    with state._heap.frame(state, (local_t2p_l9756_ff7bb24b63_0, local_t2p_l9757_d242948c32_1, local_t2p_l9758_5513250c55_2, local_t2p_l9759_ac07cf291e_3, local_t2p_l9760_a6f4ea1704_4, local_t2p_l9761_27eb053c94_5, local_t2p_l9762_e203e9af05_6, local_t2p_l9763_da2f1b2650_7, local_t2p_l9764_447089409e_8, local_t2p_l9765_25bb84e65b_9, local_t2p_l9766_f189a9320f_10, local_t2p_l9767_67eb9e8139_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l9768_1be460a913_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l9768_1be460a913_13)
                    value_16 = value_15
                local_t2p_l9769_c4fa0fa18c_16 = value_16
                _roots.scopes[-1].append(local_t2p_l9769_c4fa0fa18c_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_18 = local_t2p_l9767_67eb9e8139_11.get()
                local_t2p_l9770_deafe5c604_18 = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = local_t2p_l9758_5513250c55_2.get()
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                local_t2p_l9771_7224802c1d_22 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_24 = local_t2p_l9758_5513250c55_2.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                value_26 = (value_25._fields[6].get() if value_25._addressed & (1 << 6) else value_25._fields[6])
                local_t2p_l9772_20fd3d877c_26 = value_26
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_28 = local_t2p_l9770_deafe5c604_18
                        value_29 = value_28 > 0.0
                        value_30 = value_29
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_30:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l9769_c4fa0fa18c_16
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l9770_deafe5c604_18
                            value_34 = value_32.capacity
                            try:
                                value_32.cells.append(_Cell(value_33))
                                value_35 = len(value_32.cells)
                                value_32.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
                                if value_32.capacity != value_34:
                                    value_32.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l9756_ff7bb24b63_0.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l9770_deafe5c604_18
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_37, value_39)
                            _stmt_stack[-1].append(value_40)
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = (value_41._fields[5].get() if value_41._addressed & (1 << 5) else value_41._fields[5])
                            local_t2p_l9770_deafe5c604_18 = value_42
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l9770_deafe5c604_18
                value_44 = value_43 < 0.0
                if value_44:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_45 = _Cell(0.0)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(0.0)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c(state, value_45, value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _roots.keep(_Vector([value_48], 1))
                                local_t2p_l9773_92bdf34dfe_49 = _roots.bind(_Cell(value_49))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = _roots.keep(local_t2p_l9773_92bdf34dfe_49)
                            value_52 = value_51
                        _roots.operands[0].append(value_52)
                        return value_52
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l9771_7224802c1d_22
                value_54 = value_53 <= 0.0
                value_55 = value_54
                if not value_54:
                    value_56 = local_t2p_l9772_20fd3d877c_26
                    value_57 = value_56 <= 0.0
                    value_55 = value_57
                if value_55:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_58 = _Vector([], 0)
                                local_t2p_l9774_ec9818bdb9_58 = _roots.bind(_Cell(value_58))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = _roots.keep(local_t2p_l9774_ec9818bdb9_58)
                            value_61 = value_60
                        _roots.operands[0].append(value_61)
                        return value_61
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l9759_ac07cf291e_3.get()
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                value_64 = local_t2p_l9756_ff7bb24b63_0.get()
                _stmt_stack[-1].append(value_64)
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = (value_65._fields[4].get() if value_65._addressed & (1 << 4) else value_65._fields[4])
                value_67 = value_63 != value_66
                value_68 = value_67
                if not value_67:
                    value_69 = local_t2p_l9760_a6f4ea1704_4.get()
                    _stmt_stack[-1].append(value_69)
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69.get()
                    value_71 = local_t2p_l9771_7224802c1d_22
                    value_72 = value_70 != value_71
                    value_68 = value_72
                value_73 = value_68
                if not value_68:
                    value_74 = local_t2p_l9761_27eb053c94_5.get()
                    _stmt_stack[-1].append(value_74)
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    value_76 = local_t2p_l9772_20fd3d877c_26
                    value_77 = value_75 != value_76
                    value_73 = value_77
                value_78 = value_73
                if not value_73:
                    value_79 = local_t2p_l9762_e203e9af05_6.get()
                    _stmt_stack[-1].append(value_79)
                    if value_79 is None:
                        raise PortableFault(1, None)
                    value_80 = value_79.get()
                    value_81 = local_t2p_l9757_d242948c32_1.get()
                    _stmt_stack[-1].append(value_81)
                    if value_81 is None:
                        raise PortableFault(1, None)
                    value_82 = value_81.get()
                    _stmt_stack[-1].append(value_82)
                    value_83 = len(value_82.cells)
                    value_84 = int(value_83) & ((1 << 64) - 1)
                    value_85 = float(value_84)
                    value_86 = value_80 != value_85
                    value_78 = value_86
                if value_78:
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l9759_ac07cf291e_3.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l9756_ff7bb24b63_0.get()
                        _stmt_stack[-1].append(value_88)
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = (value_89._fields[4].get() if value_89._addressed & (1 << 4) else value_89._fields[4])
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_87.value = value_90
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l9760_a6f4ea1704_4.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l9771_7224802c1d_22
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_91.value = value_92
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l9761_27eb053c94_5.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = local_t2p_l9772_20fd3d877c_26
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_93.value = value_94
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l9762_e203e9af05_6.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l9757_d242948c32_1.get()
                        _stmt_stack[-1].append(value_96)
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = len(value_97.cells)
                        value_99 = int(value_98) & ((1 << 64) - 1)
                        value_100 = float(value_99)
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_95.value = value_100
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_101 = local_t2p_l9763_da2f1b2650_7.get()
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101.get()
                                value_103 = len(value_102.cells)
                                value_104 = int(value_103) & ((1 << 64) - 1)
                                value_105 = float(value_104)
                                value_106 = value_105 > 0.0
                                value_107 = value_106
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_107:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_108 = local_t2p_l9763_da2f1b2650_7.get()
                                    _stmt_stack[-1].append(value_108)
                                    if value_108 is None:
                                        raise PortableFault(1, None)
                                    value_109 = value_108.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = len(value_109.cells)
                                    value_111 = int(value_110) & ((1 << 64) - 1)
                                    value_112 = value_111 > 0
                                    if value_112:
                                        def value_113():
                                            nonlocal local_t2p_l9770_deafe5c604_18, local_t2p_l9771_7224802c1d_22, local_t2p_l9772_20fd3d877c_26
                                            with _roots.heap.statement_context:
                                                value_114 = local_t2p_l9763_da2f1b2650_7.get()
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = local_t2p_l9763_da2f1b2650_7.get()
                                                _stmt_stack[-1].append(value_115)
                                                if value_115 is None:
                                                    raise PortableFault(1, None)
                                                value_116 = value_115.get()
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = len(value_116.cells)
                                                value_118 = int(value_117) & ((1 << 64) - 1)
                                                value_119 = value_118 - 1
                                                value_120 = int(value_119) & ((1 << 64) - 1)
                                                if value_114 is None:
                                                    raise PortableFault(1, None)
                                                value_121 = value_114.get()
                                                _stmt_stack[-1].append(value_121)
                                                if value_120 < 0 or value_120 > len(value_121.cells):
                                                    raise PortableFault(1, None)
                                                for value_122 in value_121.cells[value_120:]:
                                                    value_122.clear()
                                                del value_121.cells[value_120:]
                                        value_113()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_123 = local_t2p_l9764_447089409e_8.get()
                                    _stmt_stack[-1].append(value_123)
                                    if value_123 is None:
                                        raise PortableFault(1, None)
                                    value_124 = value_123.get()
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = len(value_124.cells)
                                    value_126 = int(value_125) & ((1 << 64) - 1)
                                    value_127 = value_126 > 0
                                    if value_127:
                                        def value_128():
                                            nonlocal local_t2p_l9770_deafe5c604_18, local_t2p_l9771_7224802c1d_22, local_t2p_l9772_20fd3d877c_26
                                            with _roots.heap.statement_context:
                                                value_129 = local_t2p_l9764_447089409e_8.get()
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = local_t2p_l9764_447089409e_8.get()
                                                _stmt_stack[-1].append(value_130)
                                                if value_130 is None:
                                                    raise PortableFault(1, None)
                                                value_131 = value_130.get()
                                                _stmt_stack[-1].append(value_131)
                                                value_132 = len(value_131.cells)
                                                value_133 = int(value_132) & ((1 << 64) - 1)
                                                value_134 = value_133 - 1
                                                value_135 = int(value_134) & ((1 << 64) - 1)
                                                if value_129 is None:
                                                    raise PortableFault(1, None)
                                                value_136 = value_129.get()
                                                _stmt_stack[-1].append(value_136)
                                                if value_135 < 0 or value_135 > len(value_136.cells):
                                                    raise PortableFault(1, None)
                                                for value_137 in value_136.cells[value_135:]:
                                                    value_137.clear()
                                                del value_136.cells[value_135:]
                                        value_128()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                pass
                            except _Continue:
                                continue
                            except _Break:
                                break
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    value_138 = local_t2p_l9769_c4fa0fa18c_16
                    if value_138 is None:
                        raise PortableFault(1, None)
                    value_139 = value_138.get()
                    value_140 = len(value_139.cells)
                    value_141 = int(value_140) & ((1 << 64) - 1)
                    value_142 = float(value_141)
                    value_143 = value_142 - 1.0
                    local_t2p_l9775_25ed6fb8b7_143 = value_143
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_145 = local_t2p_l9775_25ed6fb8b7_143
                            value_146 = value_145 >= 0.0
                            value_147 = value_146
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_147:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_148 = local_t2p_l9769_c4fa0fa18c_16
                                    if value_148 is None:
                                        raise PortableFault(1, None)
                                    value_149 = value_148.get()
                                    value_150 = local_t2p_l9775_25ed6fb8b7_143
                                    value_151 = value_150
                                    if math.isnan(value_151):
                                        value_151 = 0
                                    elif math.isinf(value_151):
                                        value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
                                    else:
                                        value_151 = int(value_151)
                                    value_152 = int(value_151) & ((1 << 64) - 1)
                                    if value_152 < 0 or value_152 >= len(value_149.cells):
                                        raise PortableFault(1, None)
                                    value_153 = value_149.cells[value_152].get()
                                    local_t2p_l9776_2e6d505ebc_153 = value_153
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_155 = local_t2p_l9756_ff7bb24b63_0.get()
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = local_t2p_l9776_2e6d505ebc_153
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_156, value_158)
                                    _stmt_stack[-1].append(value_159)
                                    local_t2p_l9777_a4b71ba8ba_159 = value_159
                                    _roots.scopes[-1].append(local_t2p_l9777_a4b71ba8ba_159)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_161 = local_t2p_l9765_25bb84e65b_9.get()
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = local_t2p_l9776_2e6d505ebc_153
                                    if value_161 is None:
                                        raise PortableFault(1, None)
                                    value_163 = value_161.invoke(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    local_t2p_l9778_9fe889e0e9_163 = _roots.bind(_Cell(value_163))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_165 = local_t2p_l9778_9fe889e0e9_163.get()
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell("display")
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_166, value_167)
                                    local_t2p_l9779_487c66c7be_168 = value_168
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_170 = local_t2p_l9778_9fe889e0e9_163.get()
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell("position")
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_171, value_172)
                                    local_t2p_l9780_76143c7b82_173 = value_173
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_175 = local_t2p_l9779_487c66c7be_168
                                    value_176 = value_175 == "none"
                                    value_177 = value_176
                                    if not value_176:
                                        value_178 = local_t2p_l9779_487c66c7be_168
                                        value_179 = value_178 == "contents"
                                        value_180 = value_179
                                        if value_179:
                                            value_181 = local_t2p_l9775_25ed6fb8b7_143
                                            value_182 = value_181 == 0.0
                                            value_180 = value_182
                                        value_177 = value_180
                                    if value_177:
                                        def value_183():
                                            nonlocal local_t2p_l9770_deafe5c604_18, local_t2p_l9771_7224802c1d_22, local_t2p_l9772_20fd3d877c_26, local_t2p_l9775_25ed6fb8b7_143, local_t2p_l9776_2e6d505ebc_153, local_t2p_l9779_487c66c7be_168, local_t2p_l9780_76143c7b82_173
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_184 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c(state, value_184, value_185)
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = _Cell(value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = _roots.keep(_Vector([value_187], 1))
                                                        local_t2p_l9781_67d1aea6da_188 = _roots.bind(_Cell(value_188))
                                                    value_190 = _roots.keep(local_t2p_l9781_67d1aea6da_188)
                                                    value_191 = value_190
                                                _roots.operands[0].append(value_191)
                                                return (value_191,)
                                        _forwarded = value_183()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_192 = local_t2p_l9766_f189a9320f_10.get()
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = local_t2p_l9776_2e6d505ebc_153
                                    if value_192 is None:
                                        raise PortableFault(1, None)
                                    value_194 = value_192.invoke(value_193)
                                    value_195 = not (value_194)
                                    if value_195:
                                        def value_196():
                                            nonlocal local_t2p_l9770_deafe5c604_18, local_t2p_l9771_7224802c1d_22, local_t2p_l9772_20fd3d877c_26, local_t2p_l9775_25ed6fb8b7_143, local_t2p_l9776_2e6d505ebc_153, local_t2p_l9779_487c66c7be_168, local_t2p_l9780_76143c7b82_173
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_197 = _Vector([], 0)
                                                        local_t2p_l9782_62e71d0281_197 = _roots.bind(_Cell(value_197))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_199 = _roots.keep(local_t2p_l9782_62e71d0281_197)
                                                    value_200 = value_199
                                                _roots.operands[0].append(value_200)
                                                return (value_200,)
                                        _forwarded = value_196()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_201 = local_t2p_l9779_487c66c7be_168
                                    value_202 = value_201 == "contents"
                                    if value_202:
                                        def value_203():
                                            nonlocal local_t2p_l9770_deafe5c604_18, local_t2p_l9771_7224802c1d_22, local_t2p_l9772_20fd3d877c_26, local_t2p_l9775_25ed6fb8b7_143, local_t2p_l9776_2e6d505ebc_153, local_t2p_l9779_487c66c7be_168, local_t2p_l9780_76143c7b82_173
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_203()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_204 = local_t2p_l9779_487c66c7be_168
                                    value_205 = value_204 == ""
                                    value_206 = value_205
                                    if value_205:
                                        value_207 = local_t2p_l9777_a4b71ba8ba_159
                                        if value_207 is None:
                                            raise PortableFault(1, None)
                                        value_208 = value_207.get()
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = (value_208._fields[2].get() if value_208._addressed & (1 << 2) else value_208._fields[2])
                                        value_210 = value_209 != "html"
                                        value_206 = value_210
                                    value_211 = value_206
                                    if value_206:
                                        value_212 = local_t2p_l9777_a4b71ba8ba_159
                                        if value_212 is None:
                                            raise PortableFault(1, None)
                                        value_213 = value_212.get()
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = (value_213._fields[2].get() if value_213._addressed & (1 << 2) else value_213._fields[2])
                                        value_215 = value_214 != "body"
                                        value_211 = value_215
                                    value_216 = value_211
                                    if value_211:
                                        value_217 = local_t2p_l9777_a4b71ba8ba_159
                                        if value_217 is None:
                                            raise PortableFault(1, None)
                                        value_218 = value_217.get()
                                        _stmt_stack[-1].append(value_218)
                                        value_219 = (value_218._fields[2].get() if value_218._addressed & (1 << 2) else value_218._fields[2])
                                        value_220 = value_219 != "div"
                                        value_216 = value_220
                                    value_221 = value_216
                                    if value_216:
                                        value_222 = local_t2p_l9777_a4b71ba8ba_159
                                        if value_222 is None:
                                            raise PortableFault(1, None)
                                        value_223 = value_222.get()
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = (value_223._fields[2].get() if value_223._addressed & (1 << 2) else value_223._fields[2])
                                        value_225 = value_224 != "section"
                                        value_221 = value_225
                                    value_226 = value_221
                                    if value_221:
                                        value_227 = local_t2p_l9777_a4b71ba8ba_159
                                        if value_227 is None:
                                            raise PortableFault(1, None)
                                        value_228 = value_227.get()
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = (value_228._fields[2].get() if value_228._addressed & (1 << 2) else value_228._fields[2])
                                        value_230 = value_229 != "main"
                                        value_226 = value_230
                                    if value_226:
                                        def value_231():
                                            nonlocal local_t2p_l9770_deafe5c604_18, local_t2p_l9771_7224802c1d_22, local_t2p_l9772_20fd3d877c_26, local_t2p_l9775_25ed6fb8b7_143, local_t2p_l9776_2e6d505ebc_153, local_t2p_l9779_487c66c7be_168, local_t2p_l9780_76143c7b82_173
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_232 = _Vector([], 0)
                                                        local_t2p_l9783_26704eb6eb_232 = _roots.bind(_Cell(value_232))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_234 = _roots.keep(local_t2p_l9783_26704eb6eb_232)
                                                    value_235 = value_234
                                                _roots.operands[0].append(value_235)
                                                return (value_235,)
                                        _forwarded = value_231()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_236 = local_t2p_l9779_487c66c7be_168
                                    value_237 = value_236 != ""
                                    value_238 = value_237
                                    if value_237:
                                        value_239 = local_t2p_l9779_487c66c7be_168
                                        value_240 = value_239 != "block"
                                        value_238 = value_240
                                    value_241 = value_238
                                    if value_238:
                                        value_242 = local_t2p_l9775_25ed6fb8b7_143
                                        value_243 = value_242 != 0.0
                                        value_244 = value_243
                                        if not value_243:
                                            value_245 = local_t2p_l9779_487c66c7be_168
                                            value_246 = value_245 != "grid"
                                            value_247 = value_246
                                            if value_246:
                                                value_248 = local_t2p_l9779_487c66c7be_168
                                                value_249 = value_248 != "flex"
                                                value_247 = value_249
                                            value_244 = value_247
                                        value_241 = value_244
                                    if value_241:
                                        def value_250():
                                            nonlocal local_t2p_l9770_deafe5c604_18, local_t2p_l9771_7224802c1d_22, local_t2p_l9772_20fd3d877c_26, local_t2p_l9775_25ed6fb8b7_143, local_t2p_l9776_2e6d505ebc_153, local_t2p_l9779_487c66c7be_168, local_t2p_l9780_76143c7b82_173
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_251 = _Vector([], 0)
                                                        local_t2p_l9784_1ac35565d4_251 = _roots.bind(_Cell(value_251))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_253 = _roots.keep(local_t2p_l9784_1ac35565d4_251)
                                                    value_254 = value_253
                                                _roots.operands[0].append(value_254)
                                                return (value_254,)
                                        _forwarded = value_250()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_255 = local_t2p_l9780_76143c7b82_173
                                    value_256 = value_255 != ""
                                    value_257 = value_256
                                    if value_256:
                                        value_258 = local_t2p_l9780_76143c7b82_173
                                        value_259 = value_258 != "static"
                                        value_257 = value_259
                                    value_260 = value_257
                                    if value_257:
                                        value_261 = local_t2p_l9780_76143c7b82_173
                                        value_262 = value_261 != "relative"
                                        value_260 = value_262
                                    if value_260:
                                        def value_263():
                                            nonlocal local_t2p_l9770_deafe5c604_18, local_t2p_l9771_7224802c1d_22, local_t2p_l9772_20fd3d877c_26, local_t2p_l9775_25ed6fb8b7_143, local_t2p_l9776_2e6d505ebc_153, local_t2p_l9779_487c66c7be_168, local_t2p_l9780_76143c7b82_173
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_264 = _Vector([], 0)
                                                        local_t2p_l9785_6348396566_264 = _roots.bind(_Cell(value_264))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_266 = _roots.keep(local_t2p_l9785_6348396566_264)
                                                    value_267 = value_266
                                                _roots.operands[0].append(value_267)
                                                return (value_267,)
                                        _forwarded = value_263()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_268 = local_t2p_l9777_a4b71ba8ba_159
                                    if value_268 is None:
                                        raise PortableFault(1, None)
                                    value_269 = value_268.get()
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = (value_269._fields[2].get() if value_269._addressed & (1 << 2) else value_269._fields[2])
                                    value_271 = value_270 == "body"
                                    value_272 = value_271
                                    if value_271:
                                        value_273 = local_t2p_l9778_9fe889e0e9_163.get()
                                        _stmt_stack[-1].append(value_273)
                                        value_274 = _Cell(value_273)
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = _Cell("margin")
                                        _stmt_stack[-1].append(value_275)
                                        value_276 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_274, value_275)
                                        value_277 = value_276 == ""
                                        value_272 = value_277
                                    if value_272:
                                        def value_278():
                                            nonlocal local_t2p_l9770_deafe5c604_18, local_t2p_l9771_7224802c1d_22, local_t2p_l9772_20fd3d877c_26, local_t2p_l9775_25ed6fb8b7_143, local_t2p_l9776_2e6d505ebc_153, local_t2p_l9779_487c66c7be_168, local_t2p_l9780_76143c7b82_173
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_279 = _Vector([], 0)
                                                        local_t2p_l9786_da2b75cd23_279 = _roots.bind(_Cell(value_279))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_281 = _roots.keep(local_t2p_l9786_da2b75cd23_279)
                                                    value_282 = value_281
                                                _roots.operands[0].append(value_282)
                                                return (value_282,)
                                        _forwarded = value_278()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_283 = [_Cell(item) for item in ("margin", "padding", "border", "border-width", "transform", "top", "left", "max-width", "max-height", "min-width", "min-height", "padding-top", "padding-right", "padding-bottom", "padding-left", "margin-top", "margin-right", "margin-bottom", "margin-left",)]
                                            value_284 = _Vector(value_283, 19)
                                            local_t2p_l9787_d835d58847_284 = _roots.bind(_Cell(value_284))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_286 = _roots.keep(local_t2p_l9787_d835d58847_284)
                                        value_287 = value_286
                                    local_t2p_l9788_7c5980a6d3_287 = _roots.bind(_Cell(value_287))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l9789_1cdde549d6_288 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_290 = local_t2p_l9789_1cdde549d6_288
                                                value_291 = local_t2p_l9788_7c5980a6d3_287.get()
                                                if value_291 is None:
                                                    raise PortableFault(1, None)
                                                value_292 = value_291.get()
                                                value_293 = len(value_292.cells)
                                                value_294 = int(value_293) & ((1 << 64) - 1)
                                                value_295 = float(value_294)
                                                value_296 = value_290 < value_295
                                                value_297 = value_296
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_297:
                                                break
                                            try:
                                                def value_298():
                                                    nonlocal local_t2p_l9770_deafe5c604_18, local_t2p_l9771_7224802c1d_22, local_t2p_l9772_20fd3d877c_26, local_t2p_l9775_25ed6fb8b7_143, local_t2p_l9776_2e6d505ebc_153, local_t2p_l9779_487c66c7be_168, local_t2p_l9780_76143c7b82_173, local_t2p_l9789_1cdde549d6_288
                                                    with _roots.heap.statement_context:
                                                        value_299 = local_t2p_l9778_9fe889e0e9_163.get()
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = _Cell(value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = local_t2p_l9788_7c5980a6d3_287.get()
                                                        _stmt_stack[-1].append(value_301)
                                                        if value_301 is None:
                                                            raise PortableFault(1, None)
                                                        value_302 = value_301.get()
                                                        _stmt_stack[-1].append(value_302)
                                                        value_303 = local_t2p_l9789_1cdde549d6_288
                                                        value_304 = value_303
                                                        if math.isnan(value_304):
                                                            value_304 = 0
                                                        elif math.isinf(value_304):
                                                            value_304 = ((1 << 64) - 1) if value_304 > 0 else 0
                                                        else:
                                                            value_304 = int(value_304)
                                                        value_305 = int(value_304) & ((1 << 64) - 1)
                                                        if value_305 < 0 or value_305 >= len(value_302.cells):
                                                            raise PortableFault(1, None)
                                                        value_306 = value_302.cells[value_305].get()
                                                        value_307 = _Cell(value_306)
                                                        _stmt_stack[-1].append(value_307)
                                                        value_308 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_300, value_307)
                                                        local_t2p_l9790_22bc2a6cae_308 = value_308
                                                    with _roots.heap.statement_context:
                                                        value_310 = local_t2p_l9790_22bc2a6cae_308
                                                        value_311 = value_310 != ""
                                                        value_312 = value_311
                                                        if value_311:
                                                            value_313 = local_t2p_l9790_22bc2a6cae_308
                                                            value_314 = value_313 != "0"
                                                            value_312 = value_314
                                                        value_315 = value_312
                                                        if value_312:
                                                            value_316 = local_t2p_l9790_22bc2a6cae_308
                                                            value_317 = value_316 != "0px"
                                                            value_315 = value_317
                                                        value_318 = value_315
                                                        if value_315:
                                                            value_319 = local_t2p_l9790_22bc2a6cae_308
                                                            value_320 = value_319 != "none"
                                                            value_318 = value_320
                                                        value_321 = value_318
                                                        if value_318:
                                                            value_322 = local_t2p_l9790_22bc2a6cae_308
                                                            value_323 = value_322 != "auto"
                                                            value_321 = value_323
                                                        if value_321:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_324 = _Vector([], 0)
                                                                        local_t2p_l9791_49385a17cf_324 = _roots.bind(_Cell(value_324))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_326 = _roots.keep(local_t2p_l9791_49385a17cf_324)
                                                                    value_327 = value_326
                                                                _roots.operands[0].append(value_327)
                                                                return (value_327,)
                                                        else:
                                                            pass
                                                _forwarded = value_298()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_328():
                                                    nonlocal local_t2p_l9770_deafe5c604_18, local_t2p_l9771_7224802c1d_22, local_t2p_l9772_20fd3d877c_26, local_t2p_l9775_25ed6fb8b7_143, local_t2p_l9776_2e6d505ebc_153, local_t2p_l9779_487c66c7be_168, local_t2p_l9780_76143c7b82_173, local_t2p_l9789_1cdde549d6_288
                                                    try:
                                                        value_329 = local_t2p_l9789_1cdde549d6_288
                                                        value_330 = value_329 + 1.0
                                                        local_t2p_l9789_1cdde549d6_288 = value_330
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_328()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_331 = local_t2p_l9778_9fe889e0e9_163.get()
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = _Cell(value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = _Cell("width")
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_332, value_333)
                                    value_335 = _Cell(value_334)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = local_t2p_l9771_7224802c1d_22
                                    value_337 = _Cell(value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = local_t2p_l9771_7224802c1d_22
                                    value_339 = _Cell(value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = unit_71732140551d.fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a(state, value_335, value_337, value_339)
                                    local_t2p_l9771_7224802c1d_22 = value_340
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_341 = local_t2p_l9778_9fe889e0e9_163.get()
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = _Cell(value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = _Cell("height")
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_342, value_343)
                                    value_345 = _Cell(value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = local_t2p_l9772_20fd3d877c_26
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = -(1.0)
                                    value_349 = _Cell(value_348)
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = unit_71732140551d.fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a(state, value_345, value_347, value_349)
                                    local_t2p_l9772_20fd3d877c_26 = value_350
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_351 = local_t2p_l9771_7224802c1d_22
                                    value_352 = value_351 < 0.0
                                    value_353 = value_352
                                    if not value_352:
                                        value_354 = local_t2p_l9772_20fd3d877c_26
                                        value_355 = value_354 < 0.0
                                        value_353 = value_355
                                    if value_353:
                                        def value_356():
                                            nonlocal local_t2p_l9770_deafe5c604_18, local_t2p_l9771_7224802c1d_22, local_t2p_l9772_20fd3d877c_26, local_t2p_l9775_25ed6fb8b7_143, local_t2p_l9776_2e6d505ebc_153, local_t2p_l9779_487c66c7be_168, local_t2p_l9780_76143c7b82_173
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_357 = _Vector([], 0)
                                                        local_t2p_l9792_dfd6582b4b_357 = _roots.bind(_Cell(value_357))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_359 = _roots.keep(local_t2p_l9792_dfd6582b4b_357)
                                                    value_360 = value_359
                                                _roots.operands[0].append(value_360)
                                                return (value_360,)
                                        _forwarded = value_356()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_361 = local_t2p_l9775_25ed6fb8b7_143
                                value_362 = value_361 - 1.0
                                local_t2p_l9775_25ed6fb8b7_143 = value_362
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_363 = local_t2p_l9771_7224802c1d_22
                        value_364 = _Cell(value_363)
                        _stmt_stack[-1].append(value_364)
                        value_365 = local_t2p_l9772_20fd3d877c_26
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c(state, value_364, value_366)
                        _stmt_stack[-1].append(value_367)
                        value_368 = _Cell(value_367)
                        _stmt_stack[-1].append(value_368)
                        value_369 = _roots.keep(_Vector([value_368], 1))
                        local_t2p_l9793_65d8387f02_369 = _roots.bind(_Cell(value_369))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_371 = _roots.keep(local_t2p_l9793_65d8387f02_369)
                    value_372 = value_371
                _roots.operands[0].append(value_372)
                return value_372
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
