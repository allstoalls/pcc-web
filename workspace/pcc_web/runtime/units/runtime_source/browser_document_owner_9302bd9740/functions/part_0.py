# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_windowC_b9c9a2ae3f = False
def fn_t2p_rt_browser_document_owner_ts_windowC_b9c9a2ae3f(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_windowC_b9c9a2ae3f"
    global _linked_fn_t2p_rt_browser_document_owner_ts_windowC_b9c9a2ae3f, unit_4d89f1d7a209, unit_cc821871b314
    if not _linked_fn_t2p_rt_browser_document_owner_ts_windowC_b9c9a2ae3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_8 as unit_cc821871b314
        _linked_fn_t2p_rt_browser_document_owner_ts_windowC_b9c9a2ae3f = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("structuredClone")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(1.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("function structuredClone() { [native code] }")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1_135d58562b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_34973f0f13(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        value_15 = capture1.get()
                        value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                        value_17 = _Cell(value_16)
                        return value_12(value_14, value_17)
                    return _Function(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_34973f0f13, invoke, clone, state._function_code(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_34973f0f13), (state, capture0, capture1,))
                value_18 = _roots.keep(value_12(value_9, value_11))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_3, value_4, value_5, value_6, value_7, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0fda3f8080 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0fda3f8080(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0fda3f8080"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0fda3f8080, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0fda3f8080:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0fda3f8080 = True
    with state._heap.frame(state, (local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l204_5d2babe075_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l206_5d7f623191_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Document")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_7, value_9, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l205_1523613f66_1.get()
                _roots.operands[0].append(value_12)
                return value_12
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad991d65f = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad991d65f(state, local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad991d65f"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad991d65f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad991d65f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0ad991d65f = True
    with state._heap.frame(state, (local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l281_864fd093f5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l282_eccd916f33_1.get()
                _stmt_stack[-1].append(value_5)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_6 = value_4.invoke(value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l284_dfa7d30a39_6 = value_6
                _roots.scopes[-1].append(local_t2p_l284_dfa7d30a39_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = None
                try:
                    value_10 = local_t2p_l284_dfa7d30a39_6
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l285_2425caa580_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l285_2425caa580_13)
                    value_16 = value_15
                if value_8 is not None:
                    raise value_8
                value_9._cell(3).value = value_16
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = None
                try:
                    value_19 = local_t2p_l284_dfa7d30a39_6
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                with _roots.heap.scope_context:
                    try:
                        value_22 = _Vector([], 0)
                        local_t2p_l286_8dc26dbca8_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l286_8dc26dbca8_22)
                    value_25 = value_24
                if value_17 is not None:
                    raise value_17
                value_18._cell(2).value = value_25
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_dfc3209286(state, local_t2p_l319_55f9447d0a_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_dfc3209286"
    with state._heap.frame(state, (local_t2p_l319_55f9447d0a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_17126e6cc9 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_17126e6cc9(state, local_t2p_l469_aa49a37ac2_0, local_t2p_l470_0dc2b312c2_1, local_t2p_l471_c83676c4ec_2, local_t2p_l472_0e053d156a_3, local_t2p_l473_c953517ffb_4):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_17126e6cc9"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_17126e6cc9, unit_557cc4ea44b0, unit_ac73ed8aef22, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_17126e6cc9:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_17126e6cc9 = True
    with state._heap.frame(state, (local_t2p_l469_aa49a37ac2_0, local_t2p_l470_0dc2b312c2_1, local_t2p_l471_c83676c4ec_2, local_t2p_l472_0e053d156a_3, local_t2p_l473_c953517ffb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l469_aa49a37ac2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l472_0e053d156a_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Element")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_7, value_9, value_10)
                local_t2p_l474_1c07885d0b_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l474_1c07885d0b_11
                local_t2p_l475_7e914a0058_13 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_15 = local_t2p_l475_7e914a0058_13
                        value_16 = value_15 > 0.0
                        value_17 = value_16
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_17:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l469_aa49a37ac2_0.get()
                            _stmt_stack[-1].append(value_18)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l475_7e914a0058_13
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_21, value_23)
                            _stmt_stack[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
                            local_t2p_l475_7e914a0058_13 = value_26
                        except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l475_7e914a0058_13
                value_28 = value_27 < 0.0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l470_0dc2b312c2_1.get()
                        _stmt_stack[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.invoke(False, 0.0, 0.0, 0.0, 0.0)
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
                value_31 = local_t2p_l471_c83676c4ec_2.get()
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l471_c83676c4ec_2.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l474_1c07885d0b_11
                if value_37 is None:
                    raise PortableFault(1, None)
                value_39 = value_37.invoke(value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l476_ffeb3cef7b_39 = value_39
                _roots.scopes[-1].append(local_t2p_l476_ffeb3cef7b_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l476_ffeb3cef7b_39
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = len(value_42.cells)
                value_44 = int(value_43) & ((1 << 64) - 1)
                value_45 = float(value_44)
                value_46 = value_45 != 1.0
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l469_aa49a37ac2_0.get()
                        _stmt_stack[-1].append(value_47)
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l474_1c07885d0b_11
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_50, value_52)
                        _stmt_stack[-1].append(value_53)
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                        value_56 = "t2p: connected element requires a measured CSS border box: " + value_55
                        value_57 = value_56 + " at "
                        with _roots.heap.scope_context:
                            try:
                                value_58 = local_t2p_l474_1c07885d0b_11
                                local_t2p_l477_c38470c0d3_58 = value_58
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = local_t2p_l477_c38470c0d3_58
                            value_61 = value_60 == 0.0
                            if value_61:
                                value_62 = "0"
                            else:
                                value_63 = local_t2p_l477_c38470c0d3_58
                                value_64 = _roots.keep(_t2p_float_text(value_63, 64, "Decimal"))
                                value_62 = value_64
                            value_65 = _roots.keep(value_62)
                        value_66 = value_57 + value_65
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_67)
                        _stmt_stack[-1].append(value_68)
                        _roots.operands[0].append(value_68)
                        return value_68
                    except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l476_ffeb3cef7b_39
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                value_71 = 0.0
                if math.isnan(value_71):
                    value_71 = 0
                elif math.isinf(value_71):
                    value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                else:
                    value_71 = int(value_71)
                value_72 = int(value_71) & ((1 << 64) - 1)
                if value_72 < 0 or value_72 >= len(value_70.cells):
                    raise PortableFault(1, None)
                value_73 = value_70.cells[value_72].get()
                local_t2p_l478_ae37251f97_73 = value_73
                _roots.scopes[-1].append(local_t2p_l478_ae37251f97_73)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l470_0dc2b312c2_1.get()
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l478_ae37251f97_73
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                value_79 = local_t2p_l478_ae37251f97_73
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _stmt_stack[-1].append(value_80)
                value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                value_82 = local_t2p_l478_ae37251f97_73
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                _stmt_stack[-1].append(value_83)
                value_84 = (value_83._fields[2].get() if value_83._addressed & (1 << 2) else value_83._fields[2])
                value_85 = local_t2p_l478_ae37251f97_73
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _stmt_stack[-1].append(value_86)
                value_87 = (value_86._fields[3].get() if value_86._addressed & (1 << 3) else value_86._fields[3])
                if value_75 is None:
                    raise PortableFault(1, None)
                value_88 = value_75.invoke(False, value_78, value_81, value_84, value_87)
                _stmt_stack[-1].append(value_88)
                _roots.operands[0].append(value_88)
                return value_88
            except (_Return, _Thrown) as _stmt_error:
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
