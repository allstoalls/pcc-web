# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b(state, local_t2p_l11145_c52b5895ce_0, local_t2p_l11146_7867b28867_1, local_t2p_l11147_7f557a0b4c_2, local_t2p_l11148_0d68e20c6f_3, local_t2p_l11149_c3b1c120fb_4, local_t2p_l11150_093e4ca731_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b = True
    with state._heap.frame(state, (local_t2p_l11145_c52b5895ce_0, local_t2p_l11146_7867b28867_1, local_t2p_l11147_7f557a0b4c_2, local_t2p_l11148_0d68e20c6f_3, local_t2p_l11149_c3b1c120fb_4, local_t2p_l11150_093e4ca731_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11149_c3b1c120fb_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l11149_c3b1c120fb_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l11149_c3b1c120fb_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l11145_c52b5895ce_0.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_20)
                    value_22 = not (value_21)
                    value_14 = value_22
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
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
                value_25 = local_t2p_l11146_7867b28867_1.get()
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_917fb6c249 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_917fb6c249(state, local_t2p_l11220_f150840550_0, local_t2p_l11221_a35301c566_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_917fb6c249"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_917fb6c249, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_917fb6c249:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_917fb6c249 = True
    with state._heap.frame(state, (local_t2p_l11220_f150840550_0, local_t2p_l11221_a35301c566_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'MutationObserver': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_423aa98406(state, local_t2p_l11237_50dae9f5d5_0, local_t2p_l11238_a4860ed5b4_1, local_t2p_l11239_1876e26a67_2, local_t2p_l11240_69d4f114ed_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_423aa98406"
    with state._heap.frame(state, (local_t2p_l11237_50dae9f5d5_0, local_t2p_l11238_a4860ed5b4_1, local_t2p_l11239_1876e26a67_2, local_t2p_l11240_69d4f114ed_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l11238_a4860ed5b4_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l11237_50dae9f5d5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l11239_1876e26a67_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_8)
                _stmt_stack[-1].append(value_9)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_10 = value_5.invoke(value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_35d4f9c002 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_35d4f9c002(state, local_t2p_l11241_ce56b1f3dc_0, local_t2p_l11242_8c38a144ba_1, local_t2p_l11243_8c3a80f04e_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_35d4f9c002"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_35d4f9c002, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_35d4f9c002:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_35d4f9c002 = True
    with state._heap.frame(state, (local_t2p_l11241_ce56b1f3dc_0, local_t2p_l11242_8c38a144ba_1, local_t2p_l11243_8c3a80f04e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l11241_ce56b1f3dc_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l11242_8c38a144ba_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l11244_34002c261c_7 = value_7
                _roots.scopes[-1].append(local_t2p_l11244_34002c261c_7)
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
                value_9 = None
                try:
                    value_11 = local_t2p_l11244_34002c261c_7
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l11245_528671b705_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l11245_528671b705_14)
                    value_17 = value_16
                if value_9 is not None:
                    raise value_9
                value_10._cell(3).value = value_17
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
                value_18 = None
                try:
                    value_20 = local_t2p_l11244_34002c261c_7
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                with _roots.heap.scope_context:
                    try:
                        value_23 = _Vector([], 0)
                        local_t2p_l11246_c00cb5d2d0_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l11246_c00cb5d2d0_23)
                    value_26 = value_25
                if value_18 is not None:
                    raise value_18
                value_19._cell(2).value = value_26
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
                value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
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

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_e096b2c98a(state, local_t2p_l11307_9ce63b09f3_0, local_t2p_l11308_b109941e73_1) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_e096b2c98a"
    with state._heap.frame(state, (local_t2p_l11307_9ce63b09f3_0, local_t2p_l11308_b109941e73_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    value_3 = local_t2p_l11308_b109941e73_1.get()
                    value_4 = value_3 + 1.0
                    local_t2p_l11309_89c8c0fd1a_4 = value_4
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l11309_89c8c0fd1a_4
                            value_7 = local_t2p_l11307_9ce63b09f3_0.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_6 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            try:
                                value_14 = None
                                try:
                                    value_16 = local_t2p_l11307_9ce63b09f3_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_15 = value_17
                                except PortableFault as value_18:
                                    value_14 = value_18
                                    value_15 = None
                                value_19 = local_t2p_l11309_89c8c0fd1a_4
                                value_20 = value_19 - 1.0
                                value_21 = value_20
                                if math.isnan(value_21):
                                    value_21 = 0
                                elif math.isinf(value_21):
                                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                else:
                                    value_21 = int(value_21)
                                value_22 = int(value_21) & ((1 << 64) - 1)
                                value_23 = local_t2p_l11307_9ce63b09f3_0.get()
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                value_25 = local_t2p_l11309_89c8c0fd1a_4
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
                                if value_14 is not None:
                                    raise value_14
                                if value_22 < 0 or value_22 >= len(value_15.cells):
                                    raise PortableFault(1, None)
                                value_15.cells[value_22].value = value_28
                            finally:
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
                                value_29 = local_t2p_l11309_89c8c0fd1a_4
                                value_30 = value_29 + 1.0
                                local_t2p_l11309_89c8c0fd1a_4 = value_30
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
                value_31 = local_t2p_l11307_9ce63b09f3_0.get()
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = value_34 > 0
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l11307_9ce63b09f3_0.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l11307_9ce63b09f3_0.get()
                        _stmt_stack[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = len(value_38.cells)
                        value_40 = int(value_39) & ((1 << 64) - 1)
                        value_41 = value_40 - 1
                        value_42 = int(value_41) & ((1 << 64) - 1)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_43 = value_36.get()
                        _stmt_stack[-1].append(value_43)
                        if value_42 < 0 or value_42 > len(value_43.cells):
                            raise PortableFault(1, None)
                        for value_44 in value_43.cells[value_42:]:
                            value_44.clear()
                        del value_43.cells[value_42:]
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_7f75f5a74a = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_7f75f5a74a(state, local_t2p_l11428_9737887d04_0, local_t2p_l11429_079ea43b5e_1, local_t2p_l11430_1deebfe330_2, local_t2p_l11431_fd8319ad9f_3, local_t2p_l11432_01600aae22_4, local_t2p_l11433_b45124d213_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_7f75f5a74a"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_7f75f5a74a, unit_557cc4ea44b0, unit_73e301235121, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_7f75f5a74a:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_7f75f5a74a = True
    with state._heap.frame(state, (local_t2p_l11428_9737887d04_0, local_t2p_l11429_079ea43b5e_1, local_t2p_l11430_1deebfe330_2, local_t2p_l11431_fd8319ad9f_3, local_t2p_l11432_01600aae22_4, local_t2p_l11433_b45124d213_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11428_9737887d04_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l11429_079ea43b5e_1.get()
                if value_9:
                    value_10 = "DOMRectReadOnly"
                else:
                    value_10 = "DOMRect"
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_8, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l11434_3b4f8336db_13 = value_13
                _roots.scopes[-1].append(local_t2p_l11434_3b4f8336db_13)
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
                value_15 = local_t2p_l11434_3b4f8336db_13
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l11430_1deebfe330_2.get()
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l11431_fd8319ad9f_3.get()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l11432_01600aae22_4.get()
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l11433_b45124d213_5.get()
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _roots.keep(_Vector([value_21, value_25, value_29, value_33], 4))
                        local_t2p_l11435_69a91f939f_34 = _roots.bind(_Cell(value_34))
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
                    value_36 = _roots.keep(local_t2p_l11435_69a91f939f_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_17, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_fdc5247faf = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_fdc5247faf(state, local_t2p_l11450_4feac1d6f9_0, local_t2p_l11451_a17427ddeb_1, local_t2p_l11452_216ba3ab17_2, local_t2p_l11453_9759f160d7_3, local_t2p_l11454_bf6376d323_4, local_t2p_l11455_d4e8e4c106_5, local_t2p_l11456_55d5d7e3aa_6):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_fdc5247faf"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_fdc5247faf, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_fdc5247faf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_fdc5247faf = True
    with state._heap.frame(state, (local_t2p_l11450_4feac1d6f9_0, local_t2p_l11451_a17427ddeb_1, local_t2p_l11452_216ba3ab17_2, local_t2p_l11453_9759f160d7_3, local_t2p_l11454_bf6376d323_4, local_t2p_l11455_d4e8e4c106_5, local_t2p_l11456_55d5d7e3aa_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11456_55d5d7e3aa_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l11457_90ad38368b_11 = value_11
                _roots.scopes[-1].append(local_t2p_l11457_90ad38368b_11)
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
                value_13 = local_t2p_l11457_90ad38368b_11
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 != 7
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l11457_90ad38368b_11
                    value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                    value_19 = value_18 != 1
                    value_16 = value_19
                value_20 = value_16
                if value_16:
                    value_21 = local_t2p_l11457_90ad38368b_11
                    value_22 = _storage._read_tag_722c8d56560652(value_21, _roots.operands[-1])
                    value_23 = value_22 != 0
                    value_20 = value_23
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l11454_bf6376d323_4.get()
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("fromRect")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_25, value_26)
                        value_28 = value_27 + "The provided value is not of type 'DOMRectInit'."
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        _roots.operands[0].append(value_30)
                        return value_30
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
                with _roots.heap.scope_context:
                    try:
                        value_31 = [_Cell(item) for item in (0.0, 0.0, 0.0, 0.0,)]
                        value_32 = _Vector(value_31, 4)
                        local_t2p_l11458_03451fa46b_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l11458_03451fa46b_32)
                    value_35 = value_34
                local_t2p_l11459_4a3594fe96_35 = value_35
                _roots.scopes[-1].append(local_t2p_l11459_4a3594fe96_35)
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
                        value_37 = [_Cell(item) for item in (3.0, 2.0, 0.0, 1.0,)]
                        value_38 = _Vector(value_37, 4)
                        local_t2p_l11460_b8ed534e15_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l11460_b8ed534e15_38)
                    value_41 = value_40
                local_t2p_l11461_8be2e7fea1_41 = value_41
                _roots.scopes[-1].append(local_t2p_l11461_8be2e7fea1_41)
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
                value_43 = local_t2p_l11457_90ad38368b_11
                value_44 = _storage._read_tag_722c8d56560652(value_43, _roots.operands[-1])
                value_45 = value_44 == 7
                if value_45:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l11462_2ecddaaa7e_45 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_47 = local_t2p_l11462_2ecddaaa7e_45
                                    value_48 = value_47 < 4.0
                                    value_49 = value_48
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_49:
                                    break
                                try:
                                    try:
                                        value_50 = local_t2p_l11461_8be2e7fea1_41
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        value_52 = local_t2p_l11462_2ecddaaa7e_45
                                        value_53 = value_52
                                        if math.isnan(value_53):
                                            value_53 = 0
                                        elif math.isinf(value_53):
                                            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                        else:
                                            value_53 = int(value_53)
                                        value_54 = int(value_53) & ((1 << 64) - 1)
                                        if value_54 < 0 or value_54 >= len(value_51.cells):
                                            raise PortableFault(1, None)
                                        value_55 = value_51.cells[value_54].get()
                                        local_t2p_l11463_8b8bb36f25_55 = value_55
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_57 = None
                                        try:
                                            value_59 = local_t2p_l11459_4a3594fe96_35
                                            if value_59 is None:
                                                raise PortableFault(1, None)
                                            value_60 = value_59.get()
                                            _stmt_stack[-1].append(value_60)
                                            value_58 = value_60
                                        except PortableFault as value_61:
                                            value_57 = value_61
                                            value_58 = None
                                        value_62 = local_t2p_l11463_8b8bb36f25_55
                                        value_63 = value_62
                                        if math.isnan(value_63):
                                            value_63 = 0
                                        elif math.isinf(value_63):
                                            value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                                        else:
                                            value_63 = int(value_63)
                                        value_64 = int(value_63) & ((1 << 64) - 1)
                                        value_65 = local_t2p_l11451_a17427ddeb_1.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = local_t2p_l11457_90ad38368b_11
                                        value_67 = _storage._copy_722c8d56560652(value_66, False)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = local_t2p_l11450_4feac1d6f9_0.get()
                                        _stmt_stack[-1].append(value_69)
                                        if value_69 is None:
                                            raise PortableFault(1, None)
                                        value_70 = value_69.get()
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = local_t2p_l11463_8b8bb36f25_55
                                        value_72 = value_71
                                        if math.isnan(value_72):
                                            value_72 = 0
                                        elif math.isinf(value_72):
                                            value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                        else:
                                            value_72 = int(value_72)
                                        value_73 = int(value_72) & ((1 << 64) - 1)
                                        if value_73 < 0 or value_73 >= len(value_70.cells):
                                            raise PortableFault(1, None)
                                        value_74 = value_70.cells[value_73].get()
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, value_75)
                                        _stmt_stack[-1].append(value_76)
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_65.invoke(value_76)
                                        if value_57 is not None:
                                            raise value_57
                                        if value_64 < 0 or value_64 >= len(value_58.cells):
                                            raise PortableFault(1, None)
                                        value_58.cells[value_64].value = value_77
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_78 = local_t2p_l11462_2ecddaaa7e_45
                                        value_79 = value_78 + 1.0
                                        local_t2p_l11462_2ecddaaa7e_45 = value_79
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
                value_80 = local_t2p_l11452_216ba3ab17_2.get()
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l11453_9759f160d7_3.get()
                value_82 = not (value_81)
                value_83 = local_t2p_l11459_4a3594fe96_35
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                _stmt_stack[-1].append(value_84)
                value_85 = 0.0
                if math.isnan(value_85):
                    value_85 = 0
                elif math.isinf(value_85):
                    value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                else:
                    value_85 = int(value_85)
                value_86 = int(value_85) & ((1 << 64) - 1)
                if value_86 < 0 or value_86 >= len(value_84.cells):
                    raise PortableFault(1, None)
                value_87 = value_84.cells[value_86].get()
                value_88 = local_t2p_l11459_4a3594fe96_35
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88.get()
                _stmt_stack[-1].append(value_89)
                value_90 = 1.0
                if math.isnan(value_90):
                    value_90 = 0
                elif math.isinf(value_90):
                    value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                else:
                    value_90 = int(value_90)
                value_91 = int(value_90) & ((1 << 64) - 1)
                if value_91 < 0 or value_91 >= len(value_89.cells):
                    raise PortableFault(1, None)
                value_92 = value_89.cells[value_91].get()
                value_93 = local_t2p_l11459_4a3594fe96_35
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                _stmt_stack[-1].append(value_94)
                value_95 = 2.0
                if math.isnan(value_95):
                    value_95 = 0
                elif math.isinf(value_95):
                    value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                else:
                    value_95 = int(value_95)
                value_96 = int(value_95) & ((1 << 64) - 1)
                if value_96 < 0 or value_96 >= len(value_94.cells):
                    raise PortableFault(1, None)
                value_97 = value_94.cells[value_96].get()
                value_98 = local_t2p_l11459_4a3594fe96_35
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98.get()
                _stmt_stack[-1].append(value_99)
                value_100 = 3.0
                if math.isnan(value_100):
                    value_100 = 0
                elif math.isinf(value_100):
                    value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                else:
                    value_100 = int(value_100)
                value_101 = int(value_100) & ((1 << 64) - 1)
                if value_101 < 0 or value_101 >= len(value_99.cells):
                    raise PortableFault(1, None)
                value_102 = value_99.cells[value_101].get()
                if value_80 is None:
                    raise PortableFault(1, None)
                value_103 = value_80.invoke(value_82, value_87, value_92, value_97, value_102)
                _stmt_stack[-1].append(value_103)
                _roots.operands[0].append(value_103)
                return value_103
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

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_2c174f87eb(state, local_t2p_l11485_3ce548c5a2_0, local_t2p_l11486_3624e82183_1, local_t2p_l11487_9f0dd508a0_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_2c174f87eb"
    with state._heap.frame(state, (local_t2p_l11485_3ce548c5a2_0, local_t2p_l11486_3624e82183_1, local_t2p_l11487_9f0dd508a0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l11488_db3237ac59_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l11488_db3237ac59_4)
                    value_7 = value_6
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cd2967e264 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_cd2967e264(state, local_t2p_l11494_36bb51a357_0, local_t2p_l11495_c5aea79bce_1, local_t2p_l11496_e4ad104f1f_2, local_t2p_l11497_42155b7132_3, local_t2p_l11498_3c32d1a1a0_4):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_cd2967e264"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cd2967e264, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cd2967e264:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cd2967e264 = True
    with state._heap.frame(state, (local_t2p_l11494_36bb51a357_0, local_t2p_l11495_c5aea79bce_1, local_t2p_l11496_e4ad104f1f_2, local_t2p_l11497_42155b7132_3, local_t2p_l11498_3c32d1a1a0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l11496_e4ad104f1f_2.get()
                value_7 = value_6 < 0.0
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l11494_36bb51a357_0.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.invoke(False, 0.0, 0.0, 0.0, 0.0)
                        _stmt_stack[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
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
                value_10 = local_t2p_l11495_c5aea79bce_1.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.invoke()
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
                value_14 = local_t2p_l11497_42155b7132_3.get()
                value_15 = value_14 < 0.0
                if value_15:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l11495_c5aea79bce_1.get()
                            _stmt_stack[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l11496_e4ad104f1f_2.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_20 = value_18.invoke(value_19)
                            _stmt_stack[-1].append(value_20)
                            local_t2p_l11499_f2bb780495_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l11499_f2bb780495_20)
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
                            value_22 = local_t2p_l11499_f2bb780495_20
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_26 != 1.0
                            if value_27:
                                _stmt_stack.append([])
                                try:
                                    value_28 = _Cell("t2p: selected element requires its measured box")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    _roots.operands[0].append(value_29)
                                    return value_29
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
                            value_30 = local_t2p_l11494_36bb51a357_0.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l11499_f2bb780495_20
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
                            value_38 = local_t2p_l11499_f2bb780495_20
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = 0.0
                            if math.isnan(value_40):
                                value_40 = 0
                            elif math.isinf(value_40):
                                value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                            else:
                                value_40 = int(value_40)
                            value_41 = int(value_40) & ((1 << 64) - 1)
                            if value_41 < 0 or value_41 >= len(value_39.cells):
                                raise PortableFault(1, None)
                            value_42 = value_39.cells[value_41].get()
                            _stmt_stack[-1].append(value_42)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                            value_45 = local_t2p_l11499_f2bb780495_20
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45.get()
                            _stmt_stack[-1].append(value_46)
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
                            _stmt_stack[-1].append(value_49)
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
                            value_52 = local_t2p_l11499_f2bb780495_20
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = 0.0
                            if math.isnan(value_54):
                                value_54 = 0
                            elif math.isinf(value_54):
                                value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                            else:
                                value_54 = int(value_54)
                            value_55 = int(value_54) & ((1 << 64) - 1)
                            if value_55 < 0 or value_55 >= len(value_53.cells):
                                raise PortableFault(1, None)
                            value_56 = value_53.cells[value_55].get()
                            _stmt_stack[-1].append(value_56)
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_59 = value_30.invoke(False, value_37, value_44, value_51, value_58)
                            _stmt_stack[-1].append(value_59)
                            _roots.operands[0].append(value_59)
                            return value_59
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
                value_60 = local_t2p_l11495_c5aea79bce_1.get()
                _stmt_stack[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l11496_e4ad104f1f_2.get()
                value_64 = local_t2p_l11497_42155b7132_3.get()
                value_65 = local_t2p_l11498_3c32d1a1a0_4.get()
                if value_62 is None:
                    raise PortableFault(1, None)
                value_66 = value_62.invoke(value_63, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                local_t2p_l11500_5406cdd827_66 = value_66
                _roots.scopes[-1].append(local_t2p_l11500_5406cdd827_66)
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
                value_68 = local_t2p_l11500_5406cdd827_66
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = len(value_69.cells)
                value_71 = int(value_70) & ((1 << 64) - 1)
                value_72 = float(value_71)
                value_73 = value_72 != 4.0
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_74 = _Cell("t2p: highlighted text requires a rendered range")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_74)
                        _stmt_stack[-1].append(value_75)
                        _roots.operands[0].append(value_75)
                        return value_75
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
                value_76 = local_t2p_l11494_36bb51a357_0.get()
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l11500_5406cdd827_66
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = 0.0
                if math.isnan(value_79):
                    value_79 = 0
                elif math.isinf(value_79):
                    value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                else:
                    value_79 = int(value_79)
                value_80 = int(value_79) & ((1 << 64) - 1)
                if value_80 < 0 or value_80 >= len(value_78.cells):
                    raise PortableFault(1, None)
                value_81 = value_78.cells[value_80].get()
                value_82 = local_t2p_l11500_5406cdd827_66
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                _stmt_stack[-1].append(value_83)
                value_84 = 1.0
                if math.isnan(value_84):
                    value_84 = 0
                elif math.isinf(value_84):
                    value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                else:
                    value_84 = int(value_84)
                value_85 = int(value_84) & ((1 << 64) - 1)
                if value_85 < 0 or value_85 >= len(value_83.cells):
                    raise PortableFault(1, None)
                value_86 = value_83.cells[value_85].get()
                value_87 = local_t2p_l11500_5406cdd827_66
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87.get()
                _stmt_stack[-1].append(value_88)
                value_89 = 2.0
                if math.isnan(value_89):
                    value_89 = 0
                elif math.isinf(value_89):
                    value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                else:
                    value_89 = int(value_89)
                value_90 = int(value_89) & ((1 << 64) - 1)
                if value_90 < 0 or value_90 >= len(value_88.cells):
                    raise PortableFault(1, None)
                value_91 = value_88.cells[value_90].get()
                value_92 = local_t2p_l11500_5406cdd827_66
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                _stmt_stack[-1].append(value_93)
                value_94 = 3.0
                if math.isnan(value_94):
                    value_94 = 0
                elif math.isinf(value_94):
                    value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                else:
                    value_94 = int(value_94)
                value_95 = int(value_94) & ((1 << 64) - 1)
                if value_95 < 0 or value_95 >= len(value_93.cells):
                    raise PortableFault(1, None)
                value_96 = value_93.cells[value_95].get()
                if value_76 is None:
                    raise PortableFault(1, None)
                value_97 = value_76.invoke(False, value_81, value_86, value_91, value_96)
                _stmt_stack[-1].append(value_97)
                _roots.operands[0].append(value_97)
                return value_97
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_9228dbea91 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_9228dbea91(state, local_t2p_l11511_670e1e6fe8_0, local_t2p_l11512_305110dab0_1, local_t2p_l11513_d3c3cddca9_2, local_t2p_l11514_f74a649263_3, local_t2p_l11515_aed7c3c74e_4, local_t2p_l11516_2b0df11755_5, local_t2p_l11517_14015fcfcc_6):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_9228dbea91"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_9228dbea91, unit_557cc4ea44b0, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_9228dbea91:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_9228dbea91 = True
    with state._heap.frame(state, (local_t2p_l11511_670e1e6fe8_0, local_t2p_l11512_305110dab0_1, local_t2p_l11513_d3c3cddca9_2, local_t2p_l11514_f74a649263_3, local_t2p_l11515_aed7c3c74e_4, local_t2p_l11516_2b0df11755_5, local_t2p_l11517_14015fcfcc_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11511_670e1e6fe8_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l11516_2b0df11755_5.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("Element")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_9, value_12, value_13)
                local_t2p_l11518_0849ab473f_14 = value_14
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
                value_16 = local_t2p_l11511_670e1e6fe8_0.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l11518_0849ab473f_14
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l11519_e9b41d691f_22 = value_22
                _roots.scopes[-1].append(local_t2p_l11519_e9b41d691f_22)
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
                value_24 = local_t2p_l11514_f74a649263_3.get()
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l11519_e9b41d691f_22
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _stmt_stack[-1].append(value_27)
                    value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
                    value_29 = value_28 != "http://www.w3.org/1999/xhtml"
                    value_25 = value_29
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        _roots.operands[0].append(value_31)
                        return value_31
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
                value_32 = local_t2p_l11518_0849ab473f_14
                local_t2p_l11520_2986a80be5_32 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_34 = local_t2p_l11520_2986a80be5_32
                        value_35 = value_34 > 0.0
                        value_36 = value_35
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_36:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l11511_670e1e6fe8_0.get()
                            _stmt_stack[-1].append(value_37)
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l11520_2986a80be5_32
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_40, value_42)
                            _stmt_stack[-1].append(value_43)
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = (value_44._fields[5].get() if value_44._addressed & (1 << 5) else value_44._fields[5])
                            local_t2p_l11520_2986a80be5_32 = value_45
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
                value_46 = local_t2p_l11520_2986a80be5_32
                value_47 = value_46 < 0.0
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_48 = _Cell(0.0)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_48)
                        _stmt_stack[-1].append(value_49)
                        _roots.operands[0].append(value_49)
                        return value_49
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
                value_50 = local_t2p_l11512_305110dab0_1.get()
                _stmt_stack[-1].append(value_50)
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                _stmt_stack[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.invoke()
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
                value_54 = local_t2p_l11512_305110dab0_1.get()
                _stmt_stack[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l11518_0849ab473f_14
                if value_56 is None:
                    raise PortableFault(1, None)
                value_58 = value_56.invoke(value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l11521_1cb59576fb_58 = value_58
                _roots.scopes[-1].append(local_t2p_l11521_1cb59576fb_58)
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
                value_60 = local_t2p_l11521_1cb59576fb_58
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = len(value_61.cells)
                value_63 = int(value_62) & ((1 << 64) - 1)
                value_64 = float(value_63)
                value_65 = value_64 != 1.0
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l11513_d3c3cddca9_2.get()
                        value_67 = "t2p: " + value_66
                        value_68 = value_67 + " needs a measured element at "
                        with _roots.heap.scope_context:
                            try:
                                value_69 = local_t2p_l11518_0849ab473f_14
                                local_t2p_l11522_4007df3b7d_69 = value_69
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_71 = local_t2p_l11522_4007df3b7d_69
                            value_72 = value_71 == 0.0
                            if value_72:
                                value_73 = "0"
                            else:
                                value_74 = local_t2p_l11522_4007df3b7d_69
                                value_75 = _roots.keep(_t2p_float_text(value_74, 64, "Decimal"))
                                value_73 = value_75
                            value_76 = _roots.keep(value_73)
                        value_77 = value_68 + value_76
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_78)
                        _stmt_stack[-1].append(value_79)
                        _roots.operands[0].append(value_79)
                        return value_79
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
                value_80 = local_t2p_l11521_1cb59576fb_58
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                value_82 = 0.0
                if math.isnan(value_82):
                    value_82 = 0
                elif math.isinf(value_82):
                    value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                else:
                    value_82 = int(value_82)
                value_83 = int(value_82) & ((1 << 64) - 1)
                if value_83 < 0 or value_83 >= len(value_81.cells):
                    raise PortableFault(1, None)
                value_84 = value_81.cells[value_83].get()
                local_t2p_l11523_8919de7ffd_84 = value_84
                _roots.scopes[-1].append(local_t2p_l11523_8919de7ffd_84)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_86 = local_t2p_l11514_f74a649263_3.get()
                if value_86:
                    value_88 = local_t2p_l11515_aed7c3c74e_4.get()
                    if value_88:
                        value_90 = local_t2p_l11523_8919de7ffd_84
                        if value_90 is None:
                            raise PortableFault(1, None)
                        value_91 = value_90.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = (value_91._fields[2].get() if value_91._addressed & (1 << 2) else value_91._fields[2])
                        value_89 = value_92
                    else:
                        value_93 = local_t2p_l11523_8919de7ffd_84
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = (value_94._fields[3].get() if value_94._addressed & (1 << 3) else value_94._fields[3])
                        value_89 = value_95
                    value_87 = value_89
                else:
                    value_96 = local_t2p_l11515_aed7c3c74e_4.get()
                    if value_96:
                        value_98 = local_t2p_l11523_8919de7ffd_84
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = (value_99._fields[11].get() if value_99._addressed & (1 << 11) else value_99._fields[11])
                        value_97 = value_100
                    else:
                        value_101 = local_t2p_l11523_8919de7ffd_84
                        if value_101 is None:
                            raise PortableFault(1, None)
                        value_102 = value_101.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = (value_102._fields[12].get() if value_102._addressed & (1 << 12) else value_102._fields[12])
                        value_97 = value_103
                    value_87 = value_97
                local_t2p_l11524_7101f35bd4_103 = value_87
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
                value_105 = local_t2p_l11524_7101f35bd4_103
                value_106 = value_105 + 0.5
                local_t2p_l11525_fcc23e424d_106 = value_106
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_108 = local_t2p_l11525_fcc23e424d_106
                value_109 = local_t2p_l11525_fcc23e424d_106
                if 1.0 == 0.0:
                    value_110 = float('nan')
                else:
                    try:
                        value_110 = math.fmod(value_109, 1.0)
                    except ValueError:
                        value_110 = float('nan')
                value_111 = value_108 - value_110
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_112)
                _stmt_stack[-1].append(value_113)
                _roots.operands[0].append(value_113)
                return value_113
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a431d6bcfc = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_a431d6bcfc(state, local_t2p_l11526_7b36e96db3_0, local_t2p_l11527_0e39bdcac6_1, local_t2p_l11528_06f7a18988_2, local_t2p_l11529_01d4d17016_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_a431d6bcfc"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a431d6bcfc, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a431d6bcfc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_a431d6bcfc = True
    with state._heap.frame(state, (local_t2p_l11526_7b36e96db3_0, local_t2p_l11527_0e39bdcac6_1, local_t2p_l11528_06f7a18988_2, local_t2p_l11529_01d4d17016_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l11530_e64afa81c5_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l11530_e64afa81c5_5)
                    value_8 = value_7
                local_t2p_l11531_1dc2e7cdf2_8 = value_8
                _roots.scopes[-1].append(local_t2p_l11531_1dc2e7cdf2_8)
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
                value_10 = local_t2p_l11528_06f7a18988_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                value_12 = value_11 == 7
                if value_12:
                    value_14 = local_t2p_l11526_7b36e96db3_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l11528_06f7a18988_2.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15.tag != 7:
                        raise PortableFault(1, None)
                    value_16 = value_15._read(0)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l11531_1dc2e7cdf2_8
                    if not isinstance(value_14, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_14.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
                    value_18 = _roots.keep(value_14.entries.get(id(value_16)))
                    if value_18 is None:
                        value_19 = value_17
                    else:
                        value_19 = value_18[1]
                    value_20 = _roots.keep(value_19)
                    value_13 = value_20
                else:
                    value_21 = local_t2p_l11531_1dc2e7cdf2_8
                    value_13 = value_21
                local_t2p_l11532_d5d8bec13b_21 = value_13
                _roots.scopes[-1].append(local_t2p_l11532_d5d8bec13b_21)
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
                value_23 = local_t2p_l11532_d5d8bec13b_21
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = len(value_24.cells)
                value_26 = int(value_25) & ((1 << 64) - 1)
                value_27 = float(value_26)
                value_28 = value_27 == 0.0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        _roots.operands[0].append(value_30)
                        return value_30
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
                value_31 = local_t2p_l11532_d5d8bec13b_21
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = local_t2p_l11527_0e39bdcac6_1.get()
                value_34 = value_33
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_36 = value_32.cells[value_35].get()
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _roots.operands[0].append(value_37)
                return value_37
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_11ed796cdc = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_11ed796cdc(state, local_t2p_l11550_367d237e5d_0, local_t2p_l11551_32c8742c58_1, local_t2p_l11552_4f0f2695a3_2, local_t2p_l11553_9574141422_3, local_t2p_l11554_dd3208d2c6_4, local_t2p_l11555_854329ba19_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_11ed796cdc"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_11ed796cdc, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_11ed796cdc:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_11ed796cdc = True
    with state._heap.frame(state, (local_t2p_l11550_367d237e5d_0, local_t2p_l11551_32c8742c58_1, local_t2p_l11552_4f0f2695a3_2, local_t2p_l11553_9574141422_3, local_t2p_l11554_dd3208d2c6_4, local_t2p_l11555_854329ba19_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11551_32c8742c58_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l11555_854329ba19_5.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
                value_13 = local_t2p_l11555_854329ba19_5.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                value_16 = local_t2p_l11555_854329ba19_5.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[9].get() if value_17._addressed & (1 << 9) else value_17._fields[9])
                value_19 = local_t2p_l11555_854329ba19_5.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[10].get() if value_20._addressed & (1 << 10) else value_20._fields[10])
                if value_9 is None:
                    raise PortableFault(1, None)
                value_22 = value_9.invoke(True, value_12, value_15, value_18, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l11556_66d34e5174_22 = value_22
                _roots.scopes[-1].append(local_t2p_l11556_66d34e5174_22)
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
                value_24 = local_t2p_l11552_4f0f2695a3_2.get()
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l11550_367d237e5d_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l11554_dd3208d2c6_4.get()
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l11556_66d34e5174_22
                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l11553_9574141422_3.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l11555_854329ba19_5.get()
                        _stmt_stack[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = (value_36._fields[9].get() if value_36._addressed & (1 << 9) else value_36._fields[9])
                        value_38 = local_t2p_l11555_854329ba19_5.get()
                        _stmt_stack[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = (value_39._fields[10].get() if value_39._addressed & (1 << 10) else value_39._fields[10])
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_41 = value_34.invoke(value_37, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l11553_9574141422_3.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l11555_854329ba19_5.get()
                        _stmt_stack[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                        value_47 = local_t2p_l11555_854329ba19_5.get()
                        _stmt_stack[-1].append(value_47)
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = (value_48._fields[3].get() if value_48._addressed & (1 << 3) else value_48._fields[3])
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_50 = value_43.invoke(value_46, value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l11553_9574141422_3.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l11555_854329ba19_5.get()
                        _stmt_stack[-1].append(value_53)
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[13].get() if value_54._addressed & (1 << 13) else value_54._fields[13])
                        value_56 = local_t2p_l11555_854329ba19_5.get()
                        _stmt_stack[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = (value_57._fields[14].get() if value_57._addressed & (1 << 14) else value_57._fields[14])
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_59 = value_52.invoke(value_55, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _roots.keep(_Vector([value_30, value_33, value_42, value_51, value_60], 5))
                        local_t2p_l11557_d2942e06a5_61 = _roots.bind(_Cell(value_61))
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
                    value_63 = _roots.keep(local_t2p_l11557_d2942e06a5_61)
                    value_64 = value_63
                if value_24 is None:
                    raise PortableFault(1, None)
                value_65 = value_24.invoke(value_64)
                _stmt_stack[-1].append(value_65)
                _roots.operands[0].append(value_65)
                return value_65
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
