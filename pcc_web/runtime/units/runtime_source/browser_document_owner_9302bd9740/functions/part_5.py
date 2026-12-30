# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_8b8e49827f(state, local_t2p_l11162_9e938e3968_0, local_t2p_l11163_0386469a1e_1) -> bool:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_8b8e49827f"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l11162_9e938e3968_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
            value_6 = value_5
            if value_5:
                value_7 = local_t2p_l11162_9e938e3968_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = local_t2p_l11163_0386469a1e_1.get()
                value_11 = value_9 == value_10
                value_6 = value_11
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l11162_9e938e3968_0, local_t2p_l11163_0386469a1e_1, _leaf_result))

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_9f7ec197b0 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_9f7ec197b0(state, local_t2p_l11164_08915b6953_0, local_t2p_l11165_0a622a03ba_1) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_9f7ec197b0"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_9f7ec197b0, unit_5194114b9483
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_9f7ec197b0:
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_9f7ec197b0 = True
    with state._heap.frame(state, (local_t2p_l11164_08915b6953_0, local_t2p_l11165_0a622a03ba_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11164_08915b6953_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l11164_08915b6953_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                    value_10 = local_t2p_l11165_0a622a03ba_1.get()
                    value_11 = value_9 != value_10
                    value_6 = value_11
                value_12 = value_6
                if value_6:
                    value_13 = local_t2p_l11164_08915b6953_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[9].get() if value_14._addressed & (1 << 9) else value_14._fields[9])
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l11165_0a622a03ba_1.get()
                    value_17 = -(1.0)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_18 = value_15.invoke(value_16, False, True, value_17)
                    value_12 = value_18
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l11164_08915b6953_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l11165_0a622a03ba_1.get()
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_20, value_22)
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_53802a76b2 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_53802a76b2(state, local_t2p_l11199_609be130ca_0, local_t2p_l11200_5d18f580e6_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_53802a76b2"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_53802a76b2, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_53802a76b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_53802a76b2 = True
    with state._heap.frame(state, (local_t2p_l11199_609be130ca_0, local_t2p_l11200_5d18f580e6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11199_609be130ca_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l11199_609be130ca_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l11200_5d18f580e6_1.get()
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        value_15 = _Cell(value_14)
                        value_16 = local_t2p_l11199_609be130ca_0.get()
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        value_20 = _Cell(value_19)
                        value_21 = _Vector([value_15, value_20], 2)
                        local_t2p_l11201_0f0d237227_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l11201_0f0d237227_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_7, value_12, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_635209906c = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_635209906c(state, local_t2p_l11315_066aab5477_0, local_t2p_l11316_9578548e29_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_635209906c"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_635209906c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_635209906c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_635209906c = True
    with state._heap.frame(state, (local_t2p_l11315_066aab5477_0, local_t2p_l11316_9578548e29_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'ResizeObserver': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1139dbf6f = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1139dbf6f(state, local_t2p_l11342_6fa477a007_0, local_t2p_l11343_059d7ddb0c_1, local_t2p_l11344_9324239c6e_2, local_t2p_l11345_7cbbd123a9_3, local_t2p_l11346_19b4dcccb0_4, local_t2p_l11347_4b3b11204c_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1139dbf6f"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1139dbf6f, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1139dbf6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e1139dbf6f = True
    with state._heap.frame(state, (local_t2p_l11342_6fa477a007_0, local_t2p_l11343_059d7ddb0c_1, local_t2p_l11344_9324239c6e_2, local_t2p_l11345_7cbbd123a9_3, local_t2p_l11346_19b4dcccb0_4, local_t2p_l11347_4b3b11204c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11342_6fa477a007_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l11346_19b4dcccb0_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_10 = value_7.invoke(value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l11348_690378b02d_10 = value_10
                _roots.scopes[-1].append(local_t2p_l11348_690378b02d_10)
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
                value_12 = local_t2p_l11345_7cbbd123a9_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l11347_4b3b11204c_5.get()
                _stmt_stack[-1].append(value_13)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_14 = value_12.invoke("unobserve", value_13)
                local_t2p_l11349_946ac7f4a3_14 = value_14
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
                    local_t2p_l11350_ccfa6dc314_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l11350_ccfa6dc314_15
                            value_18 = local_t2p_l11348_690378b02d_10
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_17 < value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l11348_690378b02d_10
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                                _stmt_stack[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l11350_ccfa6dc314_15
                                value_32 = value_31
                                if math.isnan(value_32):
                                    value_32 = 0
                                elif math.isinf(value_32):
                                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                else:
                                    value_32 = int(value_32)
                                value_33 = int(value_32) & ((1 << 64) - 1)
                                if value_33 < 0 or value_33 >= len(value_30.cells):
                                    raise PortableFault(1, None)
                                value_34 = value_30.cells[value_33].get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                value_37 = local_t2p_l11349_946ac7f4a3_14
                                value_38 = value_36 == value_37
                                if value_38:
                                    with _roots.heap.statement_context:
                                        value_39 = local_t2p_l11344_9324239c6e_2.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = local_t2p_l11348_690378b02d_10
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = (value_41._fields[2].get() if value_41._addressed & (1 << 2) else value_41._fields[2])
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = local_t2p_l11350_ccfa6dc314_15
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_39.invoke(value_42, value_43)
                                    with _roots.heap.statement_context:
                                        raise _Break()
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
                                value_45 = local_t2p_l11350_ccfa6dc314_15
                                value_46 = value_45 + 1.0
                                local_t2p_l11350_ccfa6dc314_15 = value_46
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
                value_47 = local_t2p_l11348_690378b02d_10
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                value_49 = (value_48._fields[2].get() if value_48._addressed & (1 << 2) else value_48._fields[2])
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = len(value_50.cells)
                value_52 = int(value_51) & ((1 << 64) - 1)
                value_53 = float(value_52)
                value_54 = value_53 == 0.0
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l11343_059d7ddb0c_1.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l11348_690378b02d_10
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_57 = value_55.invoke(value_56)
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
                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_58)
                _roots.operands[0].append(value_58)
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1c0aaa1abc = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_1c0aaa1abc(state, local_t2p_l11351_84e3be578c_0, local_t2p_l11352_8637359e00_1, local_t2p_l11353_e086fb306e_2, local_t2p_l11354_fee88c812a_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_1c0aaa1abc"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1c0aaa1abc, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1c0aaa1abc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1c0aaa1abc = True
    with state._heap.frame(state, (local_t2p_l11351_84e3be578c_0, local_t2p_l11352_8637359e00_1, local_t2p_l11353_e086fb306e_2, local_t2p_l11354_fee88c812a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l11352_8637359e00_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l11351_84e3be578c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l11353_e086fb306e_2.get()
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
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
