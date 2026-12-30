# Generated Python functions and control flow; no executable IR payload.
from pcc_web.runtime import _css_access
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe = False
def fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, local_t2p_l5185_9d802cc9cc_0) -> str:
    "Generated function: fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe"
    global _linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe, unit_04ccfbf313c6
    if not _linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe:
        from pcc_js.runtime.units.runtime_source import text_units_9dae19c505 as unit_04ccfbf313c6
        _linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe = True
    with state._heap.frame(state, (local_t2p_l5185_9d802cc9cc_0,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _css_access.ascii_lower(local_t2p_l5185_9d802cc9cc_0)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5185_9d802cc9cc_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l5186_dd601defa0_4 = value_4
                _roots.scopes[-1].append(local_t2p_l5186_dd601defa0_4)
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
                    local_t2p_l5187_4c43c2e9f6_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l5187_4c43c2e9f6_5
                            value_8 = local_t2p_l5186_dd601defa0_4
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_7 < value_12
                            value_14 = value_13
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_14:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l5186_dd601defa0_4
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l5187_4c43c2e9f6_5
                                value_18 = value_17
                                if math.isnan(value_18):
                                    value_18 = 0
                                elif math.isinf(value_18):
                                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                                else:
                                    value_18 = int(value_18)
                                value_19 = int(value_18) & ((1 << 64) - 1)
                                if value_19 < 0 or value_19 >= len(value_16.cells):
                                    raise PortableFault(1, None)
                                value_20 = value_16.cells[value_19].get()
                                value_21 = value_20 >= 65.0
                                value_22 = value_21
                                if value_21:
                                    value_23 = local_t2p_l5186_dd601defa0_4
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l5187_4c43c2e9f6_5
                                    value_26 = value_25
                                    if math.isnan(value_26):
                                        value_26 = 0
                                    elif math.isinf(value_26):
                                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                    else:
                                        value_26 = int(value_26)
                                    value_27 = int(value_26) & ((1 << 64) - 1)
                                    if value_27 < 0 or value_27 >= len(value_24.cells):
                                        raise PortableFault(1, None)
                                    value_28 = value_24.cells[value_27].get()
                                    value_29 = value_28 <= 90.0
                                    value_22 = value_29
                                if value_22:
                                    try:
                                        value_30 = None
                                        try:
                                            value_32 = local_t2p_l5186_dd601defa0_4
                                            if value_32 is None:
                                                raise PortableFault(1, None)
                                            value_33 = value_32.get()
                                            value_31 = value_33
                                        except PortableFault as value_34:
                                            value_30 = value_34
                                            value_31 = None
                                        value_35 = local_t2p_l5187_4c43c2e9f6_5
                                        value_36 = value_35
                                        if math.isnan(value_36):
                                            value_36 = 0
                                        elif math.isinf(value_36):
                                            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                        else:
                                            value_36 = int(value_36)
                                        value_37 = int(value_36) & ((1 << 64) - 1)
                                        value_38 = local_t2p_l5186_dd601defa0_4
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        value_40 = local_t2p_l5187_4c43c2e9f6_5
                                        value_41 = value_40
                                        if math.isnan(value_41):
                                            value_41 = 0
                                        elif math.isinf(value_41):
                                            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                        else:
                                            value_41 = int(value_41)
                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                        if value_42 < 0 or value_42 >= len(value_39.cells):
                                            raise PortableFault(1, None)
                                        value_43 = value_39.cells[value_42].get()
                                        value_44 = value_43 + 32.0
                                        if value_30 is not None:
                                            raise value_30
                                        if value_37 < 0 or value_37 >= len(value_31.cells):
                                            raise PortableFault(1, None)
                                        value_31.cells[value_37].value = value_44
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_45 = local_t2p_l5187_4c43c2e9f6_5
                                value_46 = value_45 + 1.0
                                local_t2p_l5187_4c43c2e9f6_5 = value_46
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
                value_47 = local_t2p_l5186_dd601defa0_4
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(0.0)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l5186_dd601defa0_4
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = len(value_51.cells)
                value_53 = int(value_52) & ((1 << 64) - 1)
                value_54 = float(value_53)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16String_345____58710a00e5(state, value_48, value_49, value_55)
                return value_56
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

_linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba = False
def fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba(state, local_t2p_l5188_b5522cb2a4_0) -> str:
    "Generated function: fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba"
    global _linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba, unit_04ccfbf313c6
    if not _linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba:
        from pcc_js.runtime.units.runtime_source import text_units_9dae19c505 as unit_04ccfbf313c6
        _linked_fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba = True
    with state._heap.frame(state, (local_t2p_l5188_b5522cb2a4_0,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _css_access.ascii_upper(local_t2p_l5188_b5522cb2a4_0)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5188_b5522cb2a4_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l5189_b7c0a8377b_4 = value_4
                _roots.scopes[-1].append(local_t2p_l5189_b7c0a8377b_4)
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
                    local_t2p_l5190_75ced579d7_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l5190_75ced579d7_5
                            value_8 = local_t2p_l5189_b7c0a8377b_4
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_7 < value_12
                            value_14 = value_13
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_14:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l5189_b7c0a8377b_4
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l5190_75ced579d7_5
                                value_18 = value_17
                                if math.isnan(value_18):
                                    value_18 = 0
                                elif math.isinf(value_18):
                                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                                else:
                                    value_18 = int(value_18)
                                value_19 = int(value_18) & ((1 << 64) - 1)
                                if value_19 < 0 or value_19 >= len(value_16.cells):
                                    raise PortableFault(1, None)
                                value_20 = value_16.cells[value_19].get()
                                value_21 = value_20 >= 97.0
                                value_22 = value_21
                                if value_21:
                                    value_23 = local_t2p_l5189_b7c0a8377b_4
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l5190_75ced579d7_5
                                    value_26 = value_25
                                    if math.isnan(value_26):
                                        value_26 = 0
                                    elif math.isinf(value_26):
                                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                    else:
                                        value_26 = int(value_26)
                                    value_27 = int(value_26) & ((1 << 64) - 1)
                                    if value_27 < 0 or value_27 >= len(value_24.cells):
                                        raise PortableFault(1, None)
                                    value_28 = value_24.cells[value_27].get()
                                    value_29 = value_28 <= 122.0
                                    value_22 = value_29
                                if value_22:
                                    try:
                                        value_30 = None
                                        try:
                                            value_32 = local_t2p_l5189_b7c0a8377b_4
                                            if value_32 is None:
                                                raise PortableFault(1, None)
                                            value_33 = value_32.get()
                                            value_31 = value_33
                                        except PortableFault as value_34:
                                            value_30 = value_34
                                            value_31 = None
                                        value_35 = local_t2p_l5190_75ced579d7_5
                                        value_36 = value_35
                                        if math.isnan(value_36):
                                            value_36 = 0
                                        elif math.isinf(value_36):
                                            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                        else:
                                            value_36 = int(value_36)
                                        value_37 = int(value_36) & ((1 << 64) - 1)
                                        value_38 = local_t2p_l5189_b7c0a8377b_4
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        value_40 = local_t2p_l5190_75ced579d7_5
                                        value_41 = value_40
                                        if math.isnan(value_41):
                                            value_41 = 0
                                        elif math.isinf(value_41):
                                            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                        else:
                                            value_41 = int(value_41)
                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                        if value_42 < 0 or value_42 >= len(value_39.cells):
                                            raise PortableFault(1, None)
                                        value_43 = value_39.cells[value_42].get()
                                        value_44 = value_43 - 32.0
                                        if value_30 is not None:
                                            raise value_30
                                        if value_37 < 0 or value_37 >= len(value_31.cells):
                                            raise PortableFault(1, None)
                                        value_31.cells[value_37].value = value_44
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_45 = local_t2p_l5190_75ced579d7_5
                                value_46 = value_45 + 1.0
                                local_t2p_l5190_75ced579d7_5 = value_46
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
                value_47 = local_t2p_l5189_b7c0a8377b_4
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(0.0)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l5189_b7c0a8377b_4
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = len(value_51.cells)
                value_53 = int(value_52) & ((1 << 64) - 1)
                value_54 = float(value_53)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_04ccfbf313c6.fn_t2p_rt_text_units_ts_utf16String_345____58710a00e5(state, value_48, value_49, value_55)
                return value_56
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
