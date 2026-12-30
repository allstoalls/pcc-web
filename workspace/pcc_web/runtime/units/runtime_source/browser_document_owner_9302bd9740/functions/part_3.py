# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7e3f1c209 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7e3f1c209(state, local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, local_t2p_l199_7c77063e68_2, local_t2p_l200_41909c15b8_3, local_t2p_l201_6cec617665_4, local_t2p_l202_29620d5fd4_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7e3f1c209"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7e3f1c209, unit_0f728021a670, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7e3f1c209:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_0 as unit_0f728021a670
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_b7e3f1c209 = True
    with state._heap.frame(state, (local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, local_t2p_l199_7c77063e68_2, local_t2p_l200_41909c15b8_3, local_t2p_l201_6cec617665_4, local_t2p_l202_29620d5fd4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l202_29620d5fd4_5.get()
                value_8 = value_7 == "structuredClone"
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l198_da5bf2b888_1.get()
                        _stmt_stack[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l201_6cec617665_4.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_0f728021a670.fn_t2p_rt_browser_document_owner_ts_windowC_b9c9a2ae3f(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        _roots.operands[0].append(value_15)
                        return value_15
                    except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l202_29620d5fd4_5.get()
                value_17 = value_16 == "Image"
                if value_17:
                    try:
                        value_18 = local_t2p_l199_7c77063e68_2.get()
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                        _roots.operands[0].append(value_21)
                        return value_21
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
                value_22 = local_t2p_l202_29620d5fd4_5.get()
                value_23 = value_22 == "Crypto"
                if value_23:
                    try:
                        value_24 = local_t2p_l200_41909c15b8_3.get()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _roots.operands[0].append(value_25)
                        return value_25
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
                    local_t2p_l203_4e0e49947a_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_27 = local_t2p_l203_4e0e49947a_25
                            value_28 = local_t2p_l198_da5bf2b888_1.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_27 < value_35
                            value_37 = value_36
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_37:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l198_da5bf2b888_1.get()
                                _stmt_stack[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l203_4e0e49947a_25
                                value_44 = value_43
                                if math.isnan(value_44):
                                    value_44 = 0
                                elif math.isinf(value_44):
                                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                else:
                                    value_44 = int(value_44)
                                value_45 = int(value_44) & ((1 << 64) - 1)
                                if value_45 < 0 or value_45 >= len(value_42.cells):
                                    raise PortableFault(1, None)
                                value_46 = value_42.cells[value_45].get()
                                value_47 = local_t2p_l202_29620d5fd4_5.get()
                                value_48 = value_46 == value_47
                                if value_48:
                                    with _roots.heap.statement_context:
                                        value_49 = local_t2p_l198_da5bf2b888_1.get()
                                        _stmt_stack[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l202_29620d5fd4_5.get()
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(False)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_51, value_53, value_54)
                                        _stmt_stack[-1].append(value_55)
                                        _roots.operands[0].append(value_55)
                                        return value_55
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
                                value_56 = local_t2p_l203_4e0e49947a_25
                                value_57 = value_56 + 1.0
                                local_t2p_l203_4e0e49947a_25 = value_57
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
                value_58 = local_t2p_l197_205f8a75d2_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l202_29620d5fd4_5.get()
                if value_58 is None:
                    raise PortableFault(1, None)
                value_60 = value_58.invoke(value_59)
                _stmt_stack[-1].append(value_60)
                _roots.operands[0].append(value_60)
                return value_60
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_79a539e5b9 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_79a539e5b9(state, local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_79a539e5b9"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_79a539e5b9, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_79a539e5b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_79a539e5b9 = True
    with state._heap.frame(state, (local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l339_697156627f_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l339_697156627f_3)
                    value_6 = value_5
                local_t2p_l340_8671252379_6 = value_6
                _roots.scopes[-1].append(local_t2p_l340_8671252379_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l338_73e917c1d2_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l337_e2a8cb9c5b_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l338_73e917c1d2_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l340_8671252379_6
                    if not isinstance(value_12, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
                    value_16 = _roots.keep(value_12.entries.get(id(value_14)))
                    if value_16 is None:
                        value_17 = value_15
                    else:
                        value_17 = value_16[1]
                    value_18 = _roots.keep(value_17)
                    value_11 = value_18
                else:
                    value_19 = local_t2p_l340_8671252379_6
                    value_11 = value_19
                local_t2p_l341_e05c5baa67_19 = value_11
                _roots.scopes[-1].append(local_t2p_l341_e05c5baa67_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l341_e05c5baa67_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = len(value_22.cells)
                value_24 = int(value_23) & ((1 << 64) - 1)
                value_25 = float(value_24)
                value_26 = value_25 == 0.0
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_27)
                        _stmt_stack[-1].append(value_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l341_e05c5baa67_19
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                value_31 = 0.0
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_33 = value_30.cells[value_32].get()
                _roots.operands[0].append(value_33)
                return value_33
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
