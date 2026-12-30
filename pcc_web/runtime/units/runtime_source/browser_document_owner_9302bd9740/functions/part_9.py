# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_388448f36b = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_388448f36b(state, local_t2p_l11280_8c9be22dac_0, local_t2p_l11281_04c432e27d_1, local_t2p_l11282_31b4bd4203_2) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_388448f36b"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_388448f36b, unit_09f79c5009ca
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_388448f36b:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_388448f36b = True
    with state._heap.frame(state, (local_t2p_l11280_8c9be22dac_0, local_t2p_l11281_04c432e27d_1, local_t2p_l11282_31b4bd4203_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l11282_31b4bd4203_2.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_4.value = True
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
                value_5 = local_t2p_l11281_04c432e27d_1.get()
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l11283_7220dec6f7_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l11283_7220dec6f7_6)
                    value_9 = value_8
                if value_5 is None:
                    raise PortableFault(1, None)
                value_5.value = value_9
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
                value_10 = None
                try:
                    value_12 = local_t2p_l11280_8c9be22dac_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_11 = value_15
                except PortableFault as value_16:
                    value_10 = value_16
                    value_11 = None
                def value_17():
                    def invoke(argument0):
                        return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_72fbd16d1b(state, _Cell(argument0))
                    def clone():
                        return value_17()
                    return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_72fbd16d1b, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_72fbd16d1b), (state, ))
                value_18 = _roots.keep(value_17())
                if value_10 is not None:
                    raise value_10
                value_11._cell(0).value = value_18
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a2f0e911a7 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_a2f0e911a7(state, local_t2p_l11310_725e2fb508_0, local_t2p_l11311_9ec9d80c22_1, local_t2p_l11312_eb90a593f4_2) -> float:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_a2f0e911a7"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a2f0e911a7, unit_51fda80c043a, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a2f0e911a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a2f0e911a7 = True
    with state._heap.frame(state, (local_t2p_l11310_725e2fb508_0, local_t2p_l11311_9ec9d80c22_1, local_t2p_l11312_eb90a593f4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l11311_9ec9d80c22_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_4, value_6)
                local_t2p_l11313_ce6068e283_7 = value_7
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
                value_9 = local_t2p_l11312_eb90a593f4_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(1.0)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l11313_ce6068e283_7
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_10, value_11, value_13)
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
                value_15 = local_t2p_l11312_eb90a593f4_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l11314_cedbb420e7_18 = value_18
                _roots.scopes[-1].append(local_t2p_l11314_cedbb420e7_18)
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
                value_20 = local_t2p_l11314_cedbb420e7_18
                value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                value_22 = value_21 != 7
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l11314_cedbb420e7_18
                    if value_24.tag != 7:
                        raise PortableFault(1, None)
                    value_25 = value_24._read(0)
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[6].get() if value_26._addressed & (1 << 6) else value_26._fields[6])
                    _stmt_stack[-1].append(value_27)
                    value_28 = _storage._read_tag_bd2038ed2e069f(value_27, _roots.operands[-1])
                    value_29 = value_28 != 37
                    value_23 = value_29
                value_30 = value_23
                if not value_23:
                    value_31 = local_t2p_l11310_725e2fb508_0.get()
                    _stmt_stack[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l11310_725e2fb508_0.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l11314_cedbb420e7_18
                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell("Node")
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_36, value_39, value_40)
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_34, value_42)
                    _stmt_stack[-1].append(value_43)
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43.get()
                    _stmt_stack[-1].append(value_44)
                    value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                    value_46 = value_45 == ""
                    value_30 = value_46
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l11313_ce6068e283_7
                        value_48 = value_47 + "parameter 1 is not of type 'Element'."
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_49)
                        _stmt_stack[-1].append(value_50)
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
                        value_51 = -(1.0)
                        return value_51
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
                value_52 = local_t2p_l11310_725e2fb508_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l11314_cedbb420e7_18
                value_55 = _storage._copy_722c8d56560652(value_54, False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("Element")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_53, value_56, value_57)
                return value_58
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f54b1e536 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f54b1e536(state, local_t2p_l11414_0d6e18900c_0, local_t2p_l11415_7c22c25b03_1, local_t2p_l11416_ad9f239022_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f54b1e536"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f54b1e536, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f54b1e536:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f54b1e536 = True
    with state._heap.frame(state, (local_t2p_l11414_0d6e18900c_0, local_t2p_l11415_7c22c25b03_1, local_t2p_l11416_ad9f239022_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l11417_039ff6ccc3_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l11417_039ff6ccc3_4)
                    value_7 = value_6
                local_t2p_l11418_19e1cb07d9_7 = value_7
                _roots.scopes[-1].append(local_t2p_l11418_19e1cb07d9_7)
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
                value_9 = local_t2p_l11415_7c22c25b03_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 == 7
                if value_11:
                    value_13 = local_t2p_l11414_0d6e18900c_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l11415_7c22c25b03_1.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14.tag != 7:
                        raise PortableFault(1, None)
                    value_15 = value_14._read(0)
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l11418_19e1cb07d9_7
                    if not isinstance(value_13, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_13.check(state._heap, value_15, 1, "t2p: invalid weak-table handle")
                    value_17 = _roots.keep(value_13.entries.get(id(value_15)))
                    if value_17 is None:
                        value_18 = value_16
                    else:
                        value_18 = value_17[1]
                    value_19 = _roots.keep(value_18)
                    value_12 = value_19
                else:
                    value_20 = local_t2p_l11418_19e1cb07d9_7
                    value_12 = value_20
                local_t2p_l11419_f802bab0a9_20 = value_12
                _roots.scopes[-1].append(local_t2p_l11419_f802bab0a9_20)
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
                value_22 = local_t2p_l11419_f802bab0a9_20
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = value_26 == 0.0
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l11416_ad9f239022_2.get()
                    value_30 = value_29
                    if value_29:
                        value_31 = local_t2p_l11419_f802bab0a9_20
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = 0.0
                        if math.isnan(value_33):
                            value_33 = 0
                        elif math.isinf(value_33):
                            value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                        else:
                            value_33 = int(value_33)
                        value_34 = int(value_33) & ((1 << 64) - 1)
                        if value_34 < 0 or value_34 >= len(value_32.cells):
                            raise PortableFault(1, None)
                        value_35 = value_32.cells[value_34].get()
                        _stmt_stack[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                        value_38 = not (value_37)
                        value_30 = value_38
                    value_28 = value_30
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_39 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_39)
                        _stmt_stack[-1].append(value_40)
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
                                value_41 = _Vector([], 0)
                                local_t2p_l11420_5d395705f8_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l11420_5d395705f8_41)
                            value_44 = value_43
                        _roots.operands[0].append(value_44)
                        return value_44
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
            try:
                value_45 = local_t2p_l11419_f802bab0a9_20
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                value_47 = 0.0
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 64) - 1)
                if value_48 < 0 or value_48 >= len(value_46.cells):
                    raise PortableFault(1, None)
                value_49 = value_46.cells[value_48].get()
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                _roots.operands[0].append(value_51)
                return value_51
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_55f1cf0f7a = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_55f1cf0f7a(state, local_t2p_l11436_fd8b683ef5_0, local_t2p_l11437_ad3f1fa642_1, local_t2p_l11438_38524bbd1c_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_55f1cf0f7a"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_55f1cf0f7a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_55f1cf0f7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_55f1cf0f7a = True
    with state._heap.frame(state, (local_t2p_l11436_fd8b683ef5_0, local_t2p_l11437_ad3f1fa642_1, local_t2p_l11438_38524bbd1c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l11436_fd8b683ef5_0.get()
                value_5 = "Failed to construct '" + value_4
                value_6 = value_5 + "': Please use the 'new' operator, this DOM object constructor cannot be called as a function."
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_3e7827e200 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_3e7827e200(state, local_t2p_l11464_58f7f35636_0, local_t2p_l11465_2029952fe7_1, local_t2p_l11466_c375db8532_2, local_t2p_l11467_f07650d696_3, local_t2p_l11468_1baedef1f6_4, local_t2p_l11469_99c9d13174_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_3e7827e200"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_3e7827e200, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_3e7827e200:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_3e7827e200 = True
    with state._heap.frame(state, (local_t2p_l11464_58f7f35636_0, local_t2p_l11465_2029952fe7_1, local_t2p_l11466_c375db8532_2, local_t2p_l11467_f07650d696_3, local_t2p_l11468_1baedef1f6_4, local_t2p_l11469_99c9d13174_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11465_2029952fe7_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l11464_58f7f35636_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l11468_1baedef1f6_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11466_c375db8532_2.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_12 = value_8.invoke(value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l11467_f07650d696_3.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_14 = value_7.invoke(value_12, value_13)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_15)
                _stmt_stack[-1].append(value_16)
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
            return None
        except _Return as returned:
            return returned.value
