# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, local_t2p_l5578_1de0706337_0, local_t2p_l5579_6d9e4dad30_1) -> str:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l5579_6d9e4dad30_1.get()
            value_4 = "Failed to execute '" + value_3
            value_5 = value_4 + "' on '"
            value_6 = local_t2p_l5578_1de0706337_0.get()
            value_7 = value_5 + value_6
            value_8 = value_7 + "': "
            _leaf_result = value_8
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l5578_1de0706337_0, local_t2p_l5579_6d9e4dad30_1, _leaf_result))

_linked_fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613 = False
def fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, local_t2p_l5580_8a3aef8676_0, local_t2p_l5581_08868f9420_1, local_t2p_l5582_5433091449_2) -> None:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613"
    global _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613 = True
    with state._heap.frame(state, (local_t2p_l5580_8a3aef8676_0, local_t2p_l5581_08868f9420_1, local_t2p_l5582_5433091449_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5580_8a3aef8676_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = local_t2p_l5581_08868f9420_1.get()
                value_10 = value_8 < value_9
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l5582_5433091449_2.get()
                        with _roots.heap.scope_context:
                            try:
                                value_12 = local_t2p_l5581_08868f9420_1.get()
                                local_t2p_l5583_e07251b5fb_12 = value_12
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = local_t2p_l5583_e07251b5fb_12
                            value_15 = value_14 == 0.0
                            if value_15:
                                value_16 = "0"
                            else:
                                value_17 = local_t2p_l5583_e07251b5fb_12
                                value_18 = _roots.keep(_t2p_float_text(value_17, 64, "Decimal"))
                                value_16 = value_18
                            value_19 = _roots.keep(value_16)
                        value_20 = value_11 + value_19
                        value_21 = local_t2p_l5581_08868f9420_1.get()
                        value_22 = value_21 == 1.0
                        if value_22:
                            value_23 = " argument required"
                        else:
                            value_23 = " arguments required"
                        value_24 = value_20 + value_23
                        value_25 = value_24 + ", but only "
                        with _roots.heap.scope_context:
                            try:
                                value_26 = local_t2p_l5580_8a3aef8676_0.get()
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                value_28 = len(value_27.cells)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                value_30 = float(value_29)
                                local_t2p_l5584_590e4df55c_30 = value_30
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = local_t2p_l5584_590e4df55c_30
                            value_33 = value_32 == 0.0
                            if value_33:
                                value_34 = "0"
                            else:
                                value_35 = local_t2p_l5584_590e4df55c_30
                                value_36 = _roots.keep(_t2p_float_text(value_35, 64, "Decimal"))
                                value_34 = value_36
                            value_37 = _roots.keep(value_34)
                        value_38 = value_25 + value_37
                        value_39 = value_38 + " present."
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_40)
                        _stmt_stack[-1].append(value_41)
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

_linked_fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90 = False
def fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, local_t2p_l5585_86bbef0c02_0, local_t2p_l5586_5a28d64c24_1) -> str:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90"
    global _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90 = True
    with state._heap.frame(state, (local_t2p_l5585_86bbef0c02_0, local_t2p_l5586_5a28d64c24_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5585_86bbef0c02_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("string")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5586_5a28d64c24_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755(state, value_5, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l5587_726735d84a_9 = value_9
                _roots.scopes[-1].append(local_t2p_l5587_726735d84a_9)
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
                value_11 = local_t2p_l5587_726735d84a_9
                value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                value_13 = value_12 == 6
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l5586_5a28d64c24_1.get()
                        value_15 = value_14 + "Cannot convert a Symbol value to a string"
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
                        _stmt_stack[-1].append(value_17)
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
                        return ""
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
                value_18 = local_t2p_l5587_726735d84a_9
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_20)
                return value_21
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

_linked_fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb = False
def fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb(state, local_t2p_l5588_d83a9f563a_0) -> bool:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb"
    global _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb, unit_3e8550d7330a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb = True
    with state._heap.frame(state, (local_t2p_l5588_d83a9f563a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l5588_d83a9f563a_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l5589_e567e06787_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l5589_e567e06787_5)
                    value_8 = value_7
                local_t2p_l5590_1a5ade4913_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5590_1a5ade4913_8)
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
                value_10 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domAsciiA_b4c43201e3(state)
                _stmt_stack[-1].append(value_10)
                local_t2p_l5591_989df44e7d_10 = value_10
                _roots.scopes[-1].append(local_t2p_l5591_989df44e7d_10)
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
                value_12 = local_t2p_l5590_1a5ade4913_8
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 == 0.0
                if value_17:
                    try:
                        return False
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
                    local_t2p_l5592_d89a2c19d2_17 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_19 = local_t2p_l5592_d89a2c19d2_17
                            value_20 = local_t2p_l5590_1a5ade4913_8
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_19 < value_24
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
                                value_27 = local_t2p_l5590_1a5ade4913_8
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l5592_d89a2c19d2_17
                                value_30 = value_29
                                if math.isnan(value_30):
                                    value_30 = 0
                                elif math.isinf(value_30):
                                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                else:
                                    value_30 = int(value_30)
                                value_31 = int(value_30) & ((1 << 64) - 1)
                                if value_31 < 0 or value_31 >= len(value_28.cells):
                                    raise PortableFault(1, None)
                                value_32 = value_28.cells[value_31].get()
                                value_33 = value_32 > 127.0
                                if value_33:
                                    with _roots.heap.statement_context:
                                        value_34 = _Cell("t2p: non-ASCII attribute name validation needs the original browser profile")
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_34)
                                        _stmt_stack[-1].append(value_35)
                                    try:
                                        return False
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
                                value_36 = local_t2p_l5591_989df44e7d_10
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l5590_1a5ade4913_8
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l5592_d89a2c19d2_17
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
                                value_44 = value_43
                                if math.isnan(value_44):
                                    value_44 = 0
                                elif math.isinf(value_44):
                                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                else:
                                    value_44 = int(value_44)
                                value_45 = int(value_44) & ((1 << 64) - 1)
                                if value_45 < 0 or value_45 >= len(value_37.cells):
                                    raise PortableFault(1, None)
                                value_46 = value_37.cells[value_45].get()
                                value_47 = not (value_46)
                                if value_47:
                                    try:
                                        return False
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
                                value_48 = local_t2p_l5592_d89a2c19d2_17
                                value_49 = value_48 + 1.0
                                local_t2p_l5592_d89a2c19d2_17 = value_49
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
            try:
                return True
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

_linked_fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f = False
def fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f(state, local_t2p_l5593_c4b28216b8_0) -> bool:
    "Generated function: fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f"
    global _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f, unit_3e8550d7330a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f = True
    with state._heap.frame(state, (local_t2p_l5593_c4b28216b8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l5593_c4b28216b8_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l5594_f2d5789396_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l5594_f2d5789396_5)
                    value_8 = value_7
                local_t2p_l5595_153c416f96_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5595_153c416f96_8)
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
                value_10 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domAsciiT_cff186b4b8(state)
                _stmt_stack[-1].append(value_10)
                local_t2p_l5596_271fc8e132_10 = value_10
                _roots.scopes[-1].append(local_t2p_l5596_271fc8e132_10)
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
                value_12 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domAsciiT_6f5f384871(state)
                _stmt_stack[-1].append(value_12)
                local_t2p_l5597_5f5ba8e053_12 = value_12
                _roots.scopes[-1].append(local_t2p_l5597_5f5ba8e053_12)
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
                value_14 = local_t2p_l5595_153c416f96_8
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_18 == 0.0
                if value_19:
                    try:
                        return False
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
                    local_t2p_l5598_e8a01feed8_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l5598_e8a01feed8_19
                            value_22 = local_t2p_l5595_153c416f96_8
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_28:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l5595_153c416f96_8
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l5598_e8a01feed8_19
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
                                value_35 = value_34 > 127.0
                                if value_35:
                                    with _roots.heap.statement_context:
                                        value_36 = _Cell("t2p: non-ASCII element name validation needs the original browser profile")
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_36)
                                        _stmt_stack[-1].append(value_37)
                                    try:
                                        return False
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
                                value_38 = local_t2p_l5598_e8a01feed8_19
                                value_39 = value_38 == 0.0
                                if value_39:
                                    value_41 = local_t2p_l5596_271fc8e132_10
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l5595_153c416f96_8
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l5598_e8a01feed8_19
                                    value_46 = value_45
                                    if math.isnan(value_46):
                                        value_46 = 0
                                    elif math.isinf(value_46):
                                        value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                    else:
                                        value_46 = int(value_46)
                                    value_47 = int(value_46) & ((1 << 64) - 1)
                                    if value_47 < 0 or value_47 >= len(value_44.cells):
                                        raise PortableFault(1, None)
                                    value_48 = value_44.cells[value_47].get()
                                    value_49 = value_48
                                    if math.isnan(value_49):
                                        value_49 = 0
                                    elif math.isinf(value_49):
                                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                    else:
                                        value_49 = int(value_49)
                                    value_50 = int(value_49) & ((1 << 64) - 1)
                                    if value_50 < 0 or value_50 >= len(value_42.cells):
                                        raise PortableFault(1, None)
                                    value_51 = value_42.cells[value_50].get()
                                    value_40 = value_51
                                else:
                                    value_52 = local_t2p_l5597_5f5ba8e053_12
                                    if value_52 is None:
                                        raise PortableFault(1, None)
                                    value_53 = value_52.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = local_t2p_l5595_153c416f96_8
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l5598_e8a01feed8_19
                                    value_57 = value_56
                                    if math.isnan(value_57):
                                        value_57 = 0
                                    elif math.isinf(value_57):
                                        value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                                    else:
                                        value_57 = int(value_57)
                                    value_58 = int(value_57) & ((1 << 64) - 1)
                                    if value_58 < 0 or value_58 >= len(value_55.cells):
                                        raise PortableFault(1, None)
                                    value_59 = value_55.cells[value_58].get()
                                    value_60 = value_59
                                    if math.isnan(value_60):
                                        value_60 = 0
                                    elif math.isinf(value_60):
                                        value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                    else:
                                        value_60 = int(value_60)
                                    value_61 = int(value_60) & ((1 << 64) - 1)
                                    if value_61 < 0 or value_61 >= len(value_53.cells):
                                        raise PortableFault(1, None)
                                    value_62 = value_53.cells[value_61].get()
                                    value_40 = value_62
                                value_63 = not (value_40)
                                if value_63:
                                    try:
                                        return False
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
                                value_64 = local_t2p_l5598_e8a01feed8_19
                                value_65 = value_64 + 1.0
                                local_t2p_l5598_e8a01feed8_19 = value_65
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
            try:
                return True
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
