# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_7fe97c40de = False
def fn_t2p_rt_browser_document_owner_ts_jsBrows_7fe97c40de(state, local_t2p_l11055_028d6148da_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_jsBrows_7fe97c40de"
    global _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_7fe97c40de, unit_557cc4ea44b0, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_7fe97c40de:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_7fe97c40de = True
    with state._heap.frame(state, (local_t2p_l11055_028d6148da_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l11055_028d6148da_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[15].get() if value_3._addressed & (1 << 15) else value_3._fields[15])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                local_t2p_l11056_5d887167d1_6 = value_6
                _roots.scopes[-1].append(local_t2p_l11056_5d887167d1_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l11055_028d6148da_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[15].get() if value_11._addressed & (1 << 15) else value_11._fields[15])
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_9 = value_13
                except PortableFault as value_14:
                    value_8 = value_14
                    value_9 = None
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l11057_09b916db5f_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l11057_09b916db5f_15)
                    value_18 = value_17
                if value_8 is not None:
                    raise value_8
                value_9._cell(4).value = value_18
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
                    local_t2p_l11058_d4c39e5c37_18 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l11058_d4c39e5c37_18
                            value_21 = local_t2p_l11056_5d887167d1_6
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l11055_028d6148da_0.get()
                                    _stmt_stack[-1].append(value_28)
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l11056_5d887167d1_6
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l11058_d4c39e5c37_18
                                    value_35 = value_34
                                    if math.isnan(value_35):
                                        value_35 = 0
                                    elif math.isinf(value_35):
                                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                    else:
                                        value_35 = int(value_35)
                                    value_36 = int(value_35) & ((1 << 64) - 1)
                                    if value_36 < 0 or value_36 >= len(value_33.cells):
                                        raise PortableFault(1, None)
                                    value_37 = value_33.cells[value_36].get()
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_31, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    local_t2p_l11059_4a60037f81_39 = value_39
                                    _roots.scopes[-1].append(local_t2p_l11059_4a60037f81_39)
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
                                    value_41 = local_t2p_l11055_028d6148da_0.get()
                                    _stmt_stack[-1].append(value_41)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = (value_42._fields[3].get() if value_42._addressed & (1 << 3) else value_42._fields[3])
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l11059_4a60037f81_39
                                    value_46 = _storage._copy_722c8d56560652(value_45, False)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("scroll")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d(state, value_44, value_47, value_48)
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
                                value_50 = local_t2p_l11058_d4c39e5c37_18
                                value_51 = value_50 + 1.0
                                local_t2p_l11058_d4c39e5c37_18 = value_51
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73(state, local_t2p_l11151_b03cbc0786_0, local_t2p_l11152_9849b20e33_1, local_t2p_l11153_cb395af037_2, local_t2p_l11154_03066d0717_3, local_t2p_l11155_ff7a8747a4_4, local_t2p_l11156_6f5f7f49b5_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73, unit_557cc4ea44b0, unit_8a5ee0abde68
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_a as unit_8a5ee0abde68
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fcfc1ef73 = True
    with state._heap.frame(state, (local_t2p_l11151_b03cbc0786_0, local_t2p_l11152_9849b20e33_1, local_t2p_l11153_cb395af037_2, local_t2p_l11154_03066d0717_3, local_t2p_l11155_ff7a8747a4_4, local_t2p_l11156_6f5f7f49b5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11156_6f5f7f49b5_5.get()
                value_8 = value_7 == "structuredClone"
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l11152_9849b20e33_1.get()
                        _stmt_stack[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l11155_ff7a8747a4_4.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b(state, value_11, value_15)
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
                value_17 = local_t2p_l11156_6f5f7f49b5_5.get()
                value_18 = value_17 == "Image"
                if value_18:
                    try:
                        value_19 = local_t2p_l11153_cb395af037_2.get()
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                        _roots.operands[0].append(value_23)
                        return value_23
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
                value_24 = local_t2p_l11156_6f5f7f49b5_5.get()
                value_25 = value_24 == "Crypto"
                if value_25:
                    try:
                        value_26 = local_t2p_l11154_03066d0717_3.get()
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _roots.operands[0].append(value_28)
                        return value_28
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
                try:
                    local_t2p_l11157_9e37c01a33_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_30 = local_t2p_l11157_9e37c01a33_28
                            value_31 = local_t2p_l11152_9849b20e33_1.get()
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            value_36 = len(value_35.cells)
                            value_37 = int(value_36) & ((1 << 64) - 1)
                            value_38 = float(value_37)
                            value_39 = value_30 < value_38
                            value_40 = value_39
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_40:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l11152_9849b20e33_1.get()
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                                _stmt_stack[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l11157_9e37c01a33_28
                                value_47 = value_46
                                if math.isnan(value_47):
                                    value_47 = 0
                                elif math.isinf(value_47):
                                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                else:
                                    value_47 = int(value_47)
                                value_48 = int(value_47) & ((1 << 64) - 1)
                                if value_48 < 0 or value_48 >= len(value_45.cells):
                                    raise PortableFault(1, None)
                                value_49 = value_45.cells[value_48].get()
                                value_50 = local_t2p_l11156_6f5f7f49b5_5.get()
                                value_51 = value_49 == value_50
                                if value_51:
                                    with _roots.heap.statement_context:
                                        value_52 = local_t2p_l11152_9849b20e33_1.get()
                                        _stmt_stack[-1].append(value_52)
                                        if value_52 is None:
                                            raise PortableFault(1, None)
                                        value_53 = value_52.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l11156_6f5f7f49b5_5.get()
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(False)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_54, value_56, value_57)
                                        _stmt_stack[-1].append(value_58)
                                        _roots.operands[0].append(value_58)
                                        return value_58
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
                                value_59 = local_t2p_l11157_9e37c01a33_28
                                value_60 = value_59 + 1.0
                                local_t2p_l11157_9e37c01a33_28 = value_60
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
                value_61 = local_t2p_l11151_b03cbc0786_0.get()
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l11156_6f5f7f49b5_5.get()
                if value_61 is None:
                    raise PortableFault(1, None)
                value_63 = value_61.invoke(value_62)
                _stmt_stack[-1].append(value_63)
                _roots.operands[0].append(value_63)
                return value_63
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5(state, local_t2p_l11158_b4358cb85f_0, local_t2p_l11159_d1912e5a84_1, local_t2p_l11160_50e2ed06c5_2, local_t2p_l11161_45cbe2dde4_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8c80a300a5 = True
    with state._heap.frame(state, (local_t2p_l11158_b4358cb85f_0, local_t2p_l11159_d1912e5a84_1, local_t2p_l11160_50e2ed06c5_2, local_t2p_l11161_45cbe2dde4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l11158_b4358cb85f_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l11160_50e2ed06c5_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("Document")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_7, value_10, value_11)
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
                value_13 = local_t2p_l11159_d1912e5a84_1.get()
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b30785a692 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_b30785a692(state, local_t2p_l11202_48c47e5f42_0, local_t2p_l11203_23e4de2771_1, local_t2p_l11204_0d91fe6ef1_2, local_t2p_l11205_852a4a36bf_3, local_t2p_l11206_93a62e0da7_4) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_b30785a692"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b30785a692, unit_0aa4b586337d
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b30785a692:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_5 as unit_0aa4b586337d
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b30785a692 = True
    with state._heap.frame(state, (local_t2p_l11202_48c47e5f42_0, local_t2p_l11203_23e4de2771_1, local_t2p_l11204_0d91fe6ef1_2, local_t2p_l11205_852a4a36bf_3, local_t2p_l11206_93a62e0da7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l11205_852a4a36bf_3.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                if value_7:
                    _stmt_stack.append([])
                    try:
                        raise _Return(None)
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
                value_8 = local_t2p_l11204_0d91fe6ef1_2.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_8.value = False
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
                value_9 = local_t2p_l11203_23e4de2771_1.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                local_t2p_l11207_ab4b4ee46d_10 = value_10
                _roots.scopes[-1].append(local_t2p_l11207_ab4b4ee46d_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l11203_23e4de2771_1.get()
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l11208_62878ba059_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l11208_62878ba059_13)
                    value_16 = value_15
                if value_12 is None:
                    raise PortableFault(1, None)
                value_12.value = value_16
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
                    local_t2p_l11209_5a2767cf72_16 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l11209_5a2767cf72_16
                            value_19 = local_t2p_l11207_ab4b4ee46d_10
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = len(value_20.cells)
                            value_22 = int(value_21) & ((1 << 64) - 1)
                            value_23 = float(value_22)
                            value_24 = value_18 < value_23
                            value_25 = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_25:
                            break
                        try:
                            try:
                                value_26 = None
                                try:
                                    value_28 = local_t2p_l11207_ab4b4ee46d_10
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    value_30 = local_t2p_l11209_5a2767cf72_16
                                    value_31 = value_30
                                    if math.isnan(value_31):
                                        value_31 = 0
                                    elif math.isinf(value_31):
                                        value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                    else:
                                        value_31 = int(value_31)
                                    value_32 = int(value_31) & ((1 << 64) - 1)
                                    if value_32 < 0 or value_32 >= len(value_29.cells):
                                        raise PortableFault(1, None)
                                    value_33 = value_29.cells[value_32].get()
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    value_27 = value_34
                                except PortableFault as value_35:
                                    value_26 = value_35
                                    value_27 = None
                                if value_26 is not None:
                                    raise value_26
                                value_27._cell(4).value = False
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
                                value_36 = local_t2p_l11209_5a2767cf72_16
                                value_37 = value_36 + 1.0
                                local_t2p_l11209_5a2767cf72_16 = value_37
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11210_cb5cbab717_37 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l11210_cb5cbab717_37
                            value_40 = local_t2p_l11207_ab4b4ee46d_10
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = len(value_41.cells)
                            value_43 = int(value_42) & ((1 << 64) - 1)
                            value_44 = float(value_43)
                            value_45 = value_39 < value_44
                            value_46 = value_45
                            if value_45:
                                value_47 = local_t2p_l11205_852a4a36bf_3.get()
                                _stmt_stack[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                value_49 = not (value_48)
                                value_46 = value_49
                            value_50 = value_46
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
                        if not value_50:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_51 = local_t2p_l11207_ab4b4ee46d_10
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    value_53 = local_t2p_l11210_cb5cbab717_37
                                    value_54 = value_53
                                    if math.isnan(value_54):
                                        value_54 = 0
                                    elif math.isinf(value_54):
                                        value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                    else:
                                        value_54 = int(value_54)
                                    value_55 = int(value_54) & ((1 << 64) - 1)
                                    if value_55 < 0 or value_55 >= len(value_52.cells):
                                        raise PortableFault(1, None)
                                    value_56 = value_52.cells[value_55].get()
                                    local_t2p_l11211_feb802345f_56 = _roots.bind(_Cell(value_56))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l11212_b428d23540_57 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_59 = local_t2p_l11212_b428d23540_57
                                                value_60 = local_t2p_l11211_feb802345f_56.get()
                                                if value_60 is None:
                                                    raise PortableFault(1, None)
                                                value_61 = value_60.get()
                                                value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                                                if value_62 is None:
                                                    raise PortableFault(1, None)
                                                value_63 = value_62.get()
                                                value_64 = len(value_63.cells)
                                                value_65 = int(value_64) & ((1 << 64) - 1)
                                                value_66 = float(value_65)
                                                value_67 = value_59 < value_66
                                                value_68 = value_67
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_68:
                                                break
                                            try:
                                                def value_69():
                                                    nonlocal local_t2p_l11210_cb5cbab717_37, local_t2p_l11212_b428d23540_57
                                                    with _roots.heap.statement_context:
                                                        value_70 = None
                                                        try:
                                                            value_72 = local_t2p_l11211_feb802345f_56.get()
                                                            _stmt_stack[-1].append(value_72)
                                                            if value_72 is None:
                                                                raise PortableFault(1, None)
                                                            value_73 = value_72.get()
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = (value_73._fields[2].get() if value_73._addressed & (1 << 2) else value_73._fields[2])
                                                            _stmt_stack[-1].append(value_74)
                                                            if value_74 is None:
                                                                raise PortableFault(1, None)
                                                            value_75 = value_74.get()
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = local_t2p_l11212_b428d23540_57
                                                            value_77 = value_76
                                                            if math.isnan(value_77):
                                                                value_77 = 0
                                                            elif math.isinf(value_77):
                                                                value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                                            else:
                                                                value_77 = int(value_77)
                                                            value_78 = int(value_77) & ((1 << 64) - 1)
                                                            if value_78 < 0 or value_78 >= len(value_75.cells):
                                                                raise PortableFault(1, None)
                                                            value_79 = value_75.cells[value_78].get()
                                                            _stmt_stack[-1].append(value_79)
                                                            if value_79 is None:
                                                                raise PortableFault(1, None)
                                                            value_80 = value_79.get()
                                                            _stmt_stack[-1].append(value_80)
                                                            value_71 = value_80
                                                        except PortableFault as value_81:
                                                            value_70 = value_81
                                                            value_71 = None
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_82 = _Vector([], 0)
                                                                local_t2p_l11213_3f31f6a5f1_82 = _roots.bind(_Cell(value_82))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_84 = _roots.keep(local_t2p_l11213_3f31f6a5f1_82)
                                                            value_85 = value_84
                                                        if value_70 is not None:
                                                            raise value_70
                                                        value_71._cell(9).value = value_85
                                                value_69()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_86():
                                                    nonlocal local_t2p_l11210_cb5cbab717_37, local_t2p_l11212_b428d23540_57
                                                    try:
                                                        value_87 = local_t2p_l11212_b428d23540_57
                                                        value_88 = value_87 + 1.0
                                                        local_t2p_l11212_b428d23540_57 = value_88
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_86()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l11211_feb802345f_56.get()
                                    _stmt_stack[-1].append(value_89)
                                    if value_89 is None:
                                        raise PortableFault(1, None)
                                    value_90 = value_89.get()
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
                                    _stmt_stack[-1].append(value_91)
                                    if value_91 is None:
                                        raise PortableFault(1, None)
                                    value_92 = value_91.get()
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = len(value_92.cells)
                                    value_94 = int(value_93) & ((1 << 64) - 1)
                                    value_95 = float(value_94)
                                    value_96 = value_95 == 0.0
                                    if value_96:
                                        def value_97():
                                            nonlocal local_t2p_l11210_cb5cbab717_37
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
                                        value_97()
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
                                    value_98 = local_t2p_l11206_93a62e0da7_4.get()
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = local_t2p_l11211_feb802345f_56.get()
                                    _stmt_stack[-1].append(value_99)
                                    if value_98 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_98.invoke(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    local_t2p_l11214_5784cbc91a_100 = _roots.bind(_Cell(value_100))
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
                                    value_102 = None
                                    try:
                                        try:
                                            def value_104():
                                                nonlocal local_t2p_l11210_cb5cbab717_37
                                                with _roots.heap.statement_context:
                                                    value_105 = local_t2p_l11202_48c47e5f42_0.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    if value_105 is None:
                                                        raise PortableFault(1, None)
                                                    value_106 = value_105.get()
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = (value_106._fields[6].get() if value_106._addressed & (1 << 6) else value_106._fields[6])
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = local_t2p_l11211_feb802345f_56.get()
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = local_t2p_l11214_5784cbc91a_100.get()
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = _storage._copy_722c8d56560652(value_110, False)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = _Cell(value_111)
                                                    _stmt_stack[-1].append(value_112)
                                                    def value_113(capture0, capture1):
                                                        def invoke():
                                                            return unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_53802a76b2(state, capture0, capture1)
                                                        def clone():
                                                            value_114 = capture0.get()
                                                            value_115 = _Cell(value_114)
                                                            value_116 = capture1.get()
                                                            value_117 = _storage._copy_722c8d56560652(value_116, True)
                                                            value_118 = _Cell(value_117)
                                                            return value_113(value_115, value_118)
                                                        return _Function(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_53802a76b2, invoke, clone, state._function_code(unit_0aa4b586337d.fn_t2p_rt_browser_document_owner_ts_t2p_sta_53802a76b2), (state, capture0, capture1,))
                                                    value_119 = _roots.keep(value_113(value_109, value_112))
                                                    if value_107 is None:
                                                        raise PortableFault(1, None)
                                                    value_120 = value_107.invoke(value_119)
                                                    _stmt_stack[-1].append(value_120)
                                            value_104()
                                        except _Thrown as value_103:
                                            if value_103.type_key == "_exception_722c8d56560652":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l11215_59f1656657_120 = _roots.bind(_Cell(value_103.value))
                                                    with _roots.heap.statement_context:
                                                        value_122 = local_t2p_l11202_48c47e5f42_0.get()
                                                        _stmt_stack[-1].append(value_122)
                                                        if value_122 is None:
                                                            raise PortableFault(1, None)
                                                        value_123 = value_122.get()
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = (value_123._fields[5].get() if value_123._addressed & (1 << 5) else value_123._fields[5])
                                                        _stmt_stack[-1].append(value_124)
                                                        value_125 = local_t2p_l11215_59f1656657_120.get()
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = _storage._copy_722c8d56560652(value_125, False)
                                                        _stmt_stack[-1].append(value_126)
                                                        if value_124 is None:
                                                            raise PortableFault(1, None)
                                                        value_127 = value_124.invoke(value_126)
                                            else:
                                                raise
                                    except BaseException as value_103:
                                        value_102 = value_103
                                    if not isinstance(value_102, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_102):
                                                pass
                                        except BaseException as value_103:
                                            value_102 = value_103
                                    if value_102 is not None:
                                        raise value_102
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_128 = local_t2p_l11210_cb5cbab717_37
                                value_129 = value_128 + 1.0
                                local_t2p_l11210_cb5cbab717_37 = value_129
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value
