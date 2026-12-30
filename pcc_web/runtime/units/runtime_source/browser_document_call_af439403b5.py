# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778 = False
def fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778(state, local_t2p_l11561_5cfaf0e796_0, local_t2p_l11562_8510a9cff8_1, local_t2p_l11563_a4c3836be1_2):
    "Generated function: fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778"
    global _linked_fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778, unit_09f79c5009ca, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_de618a50001c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778 = True
    with state._heap.frame(state, (local_t2p_l11561_5cfaf0e796_0, local_t2p_l11562_8510a9cff8_1, local_t2p_l11563_a4c3836be1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l11562_8510a9cff8_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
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
                value_7 = local_t2p_l11562_8510a9cff8_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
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
                value_10 = local_t2p_l11562_8510a9cff8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l11563_a4c3836be1_2.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l11564_445ba359b0_16 = value_16
                _roots.scopes[-1].append(local_t2p_l11564_445ba359b0_16)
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
                value_18 = local_t2p_l11561_5cfaf0e796_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e(state, _Cell(argument0))
                    def clone():
                        return value_21()
                    return _Function(fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e, invoke, clone, state._function_code(fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812(state, _Cell(argument0))
                    def clone():
                        return value_24()
                    return _Function(fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812, invoke, clone, state._function_code(fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_jsBrows_46cdd35f83(state, value_20, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l11565_c445343445_27 = value_27
                _roots.scopes[-1].append(local_t2p_l11565_c445343445_27)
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
                value_29 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l11564_445ba359b0_16
                            value_32 = _storage._copy_722c8d56560652(value_31, False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            with _roots.heap.scope_context:
                                try:
                                    value_36 = local_t2p_l11565_c445343445_27
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_37 = value_36.get()
                                    value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                                    value_41 = _storage._copy_722c8d56560652(value_40, False)
                                    value_42 = _Cell(value_41)
                                    value_43 = local_t2p_l11565_c445343445_27
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                                    value_46 = _storage._copy_722c8d56560652(value_45, False)
                                    value_47 = _Cell(value_46)
                                    value_48 = _Vector([value_42, value_47], 2)
                                    local_t2p_l11566_ab9a7a40c8_48 = _roots.bind(_Cell(value_48))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_50 = _roots.keep(local_t2p_l11566_ab9a7a40c8_48)
                                value_51 = value_50
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_33, value_35, value_52)
                            _stmt_stack[-1].append(value_53)
                            raise _Return(value_53)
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
                    except _Thrown as value_30:
                        raise
                except BaseException as value_30:
                    value_29 = value_30
                if not isinstance(value_29, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_29):
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l11565_c445343445_27
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = (value_55._fields[16].get() if value_55._addressed & (1 << 16) else value_55._fields[16])
                                _stmt_stack[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.invoke()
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
                    except BaseException as value_30:
                        value_29 = value_30
                if value_29 is not None:
                    raise value_29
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

def fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e(state, local_t2p_l11567_a51205b125_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e"
    with state._heap.frame(state, (local_t2p_l11567_a51205b125_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l11567_a51205b125_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                raise _Thrown("_exception_722c8d56560652", value_3, True)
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

_linked_fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812 = False
def fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812(state, local_t2p_l11568_f78f335896_0):
    "Generated function: fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812"
    global _linked_fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812 = True
    with state._heap.frame(state, (local_t2p_l11568_f78f335896_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l11568_f78f335896_0.get()
                value_3 = value_2 == "Object"
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                        _stmt_stack[-1].append(value_4)
                        _roots.operands[0].append(value_4)
                        return value_4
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
                value_5 = local_t2p_l11568_f78f335896_0.get()
                value_6 = value_5 == "Reflect"
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsReflectGlobal_265177____a5b051b641(state)
                        _stmt_stack[-1].append(value_7)
                        _roots.operands[0].append(value_7)
                        return value_7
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
                value_8 = local_t2p_l11568_f78f335896_0.get()
                value_9 = "t2p: browser component global requires independent admission: " + value_8
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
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
