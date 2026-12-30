# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_editable_ts_index_929____d612e93f05 = False
def fn_t2p_rt_browser_editable_ts_index_929____d612e93f05(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1) -> float:
    "Generated function: fn_t2p_rt_browser_editable_ts_index_929____d612e93f05"
    global _linked_fn_t2p_rt_browser_editable_ts_index_929____d612e93f05, unit_232313f05355, unit_557cc4ea44b0, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_index_929____d612e93f05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_index_929____d612e93f05 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1_135d58562b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Element")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_4, value_6, value_7)
                local_t2p_l2_2f5406a576_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2_2f5406a576_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                value_19 = value_18 != "http://www.w3.org/1999/xhtml"
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_20)
                        _stmt_stack[-1].append(value_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = -(1.0)
                        return value_22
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
                value_23 = local_t2p_l2_2f5406a576_8
                return value_23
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

_linked_fn_t2p_rt_browser_editable_ts_value_1173____26946b0521 = False
def fn_t2p_rt_browser_editable_ts_value_1173____26946b0521(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1) -> str:
    "Generated function: fn_t2p_rt_browser_editable_ts_value_1173____26946b0521"
    global _linked_fn_t2p_rt_browser_editable_ts_value_1173____26946b0521, unit_bc6bfd611a40, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_editable_ts_value_1173____26946b0521:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_editable_ts_value_1173____26946b0521 = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4_683efe3e44_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("contenteditable")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_6, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l5_b0cb50bf84_10 = value_10
                _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l5_b0cb50bf84_10
                value_13 = value_12.tag
                value_14 = value_13 != 4
                if value_14:
                    try:
                        return "inherit"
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
                value_15 = local_t2p_l5_b0cb50bf84_10
                if value_15.tag != 4:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_17)
                local_t2p_l6_67104717c4_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l6_67104717c4_18
                value_21 = value_20 == ""
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l6_67104717c4_18
                    value_24 = value_23 == "true"
                    value_22 = value_24
                if value_22:
                    value_25 = "true"
                else:
                    value_26 = local_t2p_l6_67104717c4_18
                    value_27 = value_26 == "false"
                    if value_27:
                        value_28 = "false"
                    else:
                        value_29 = local_t2p_l6_67104717c4_18
                        value_30 = value_29 == "plaintext-only"
                        if value_30:
                            value_32 = local_t2p_l6_67104717c4_18
                            value_31 = value_32
                        else:
                            value_31 = "inherit"
                        value_28 = value_31
                    value_25 = value_28
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_2d70538e06 = False
def fn_t2p_rt_browser_editable_ts_jsBrowserEdit_2d70538e06(state, local_t2p_l7_cf2c831fd4_0) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserEdit_2d70538e06"
    global _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_2d70538e06, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_2d70538e06:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_2d70538e06 = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_editable_ts_bindSelection_6c42453e4b(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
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
                value_5 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("HTMLElement")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_6, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l8_73d7c64049_9 = value_9
                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l8_73d7c64049_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("HTMLElement.prototype")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("contentEditable")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("get")
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_9b14c1d460(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        return value_18(value_20)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_9b14c1d460, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_9b14c1d460), (state, capture0,))
                value_21 = _roots.keep(value_18(value_17))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_12, value_13, value_14, value_15, value_22)
                _stmt_stack[-1].append(value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l8_73d7c64049_9
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("HTMLElement.prototype")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("contentEditable")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("set")
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_312e8070cd(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_312e8070cd, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_312e8070cd), (state, capture0,))
                value_34 = _roots.keep(value_31(value_30))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_25, value_26, value_27, value_28, value_35)
                _stmt_stack[-1].append(value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l8_73d7c64049_9
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("HTMLElement.prototype")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("isContentEditable")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("get")
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_79cce11350(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        return value_44(value_46)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_79cce11350, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_79cce11350), (state, capture0,))
                value_47 = _roots.keep(value_44(value_43))
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_38, value_39, value_40, value_41, value_48)
                _stmt_stack[-1].append(value_49)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_selectionFiel_12dd053b7b = False
def fn_t2p_rt_browser_editable_ts_selectionFiel_12dd053b7b(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_selectionFiel_12dd053b7b"
    global _linked_fn_t2p_rt_browser_editable_ts_selectionFiel_12dd053b7b, unit_4d89f1d7a209, unit_978244ecfe9e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_editable_ts_selectionFiel_12dd053b7b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_editable_ts_selectionFiel_12dd053b7b = True
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 != 7
                if value_7:
                    try:
                        return None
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
                value_8 = local_t2p_l11_3de17e38ad_2.get()
                value_9 = "get " + value_8
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l11_3de17e38ad_2.get()
                value_13 = "function get " + value_12
                value_14 = value_13 + "() { [native code] }"
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10_bfb1783f2d_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l12_ce5cecb714_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_77f574aa1a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                        value_28 = _Cell(value_27)
                        return value_22(value_25, value_28)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_77f574aa1a, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_77f574aa1a), (state, capture0, capture1,))
                value_29 = _roots.keep(value_22(value_19, value_21))
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_10, value_11, value_15, value_16, value_17, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l13_7c5e0b83ce_31 = value_31
                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_33)
                if value_33.tag != 7:
                    raise PortableFault(1, None)
                value_34 = value_33._read(0)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l11_3de17e38ad_2.get()
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l13_7c5e0b83ce_31
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_35, value_37, value_39, value_41, value_42)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_selectionMeth_fd253c7a6b = False
def fn_t2p_rt_browser_editable_ts_selectionMeth_fd253c7a6b(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_selectionMeth_fd253c7a6b"
    global _linked_fn_t2p_rt_browser_editable_ts_selectionMeth_fd253c7a6b, unit_4d89f1d7a209, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_editable_ts_selectionMeth_fd253c7a6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_editable_ts_selectionMeth_fd253c7a6b = True
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l15_c11a0aeb31_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 != 7
                if value_7:
                    try:
                        return None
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
                value_8 = local_t2p_l17_abcbcd630c_3.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l17_abcbcd630c_3.get()
                value_11 = value_10 == "getRangeAt"
                if value_11:
                    value_12 = 1.0
                else:
                    value_12 = 0.0
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l17_abcbcd630c_3.get()
                value_15 = "function " + value_14
                value_16 = value_15 + "() { [native code] }"
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l16_0ee134e0ea_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l17_abcbcd630c_3.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_b680c7361e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture1.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _Cell(value_32)
                        return value_26(value_28, value_31, value_33)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_b680c7361e, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_b680c7361e), (state, capture0, capture1, capture2,))
                value_34 = _roots.keep(value_26(value_21, value_23, value_25))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_9, value_13, value_17, value_18, value_19, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l18_8601e4b9fd_36 = value_36
                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l15_c11a0aeb31_1.get()
                _stmt_stack[-1].append(value_38)
                if value_38.tag != 7:
                    raise PortableFault(1, None)
                value_39 = value_38._read(0)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l17_abcbcd630c_3.get()
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l18_8601e4b9fd_36
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(True)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_40, value_42, value_44, value_45, value_46, value_47)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_bindSelection_6c42453e4b = False
def fn_t2p_rt_browser_editable_ts_bindSelection_6c42453e4b(state, local_t2p_l19_4c1a73dcb3_0) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_bindSelection_6c42453e4b"
    global _linked_fn_t2p_rt_browser_editable_ts_bindSelection_6c42453e4b, unit_1b146fe98089, unit_4d89f1d7a209, unit_51fda80c043a, unit_557cc4ea44b0, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_editable_ts_bindSelection_6c42453e4b:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_editable_ts_bindSelection_6c42453e4b = True
    with state._heap.frame(state, (local_t2p_l19_4c1a73dcb3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("Selection")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_2dbac3899b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2dbac3899b, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2dbac3899b), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_03cf840605(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_03cf840605, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_03cf840605), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function Selection() { [native code] }")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSourceHostFunction_8437_76287ef64f(state, value_2, value_3, value_6, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l20_414de710bd_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("Selection.prototype")
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = [_Cell(item) for item in ("addRange", "collapse", "collapseToEnd", "collapseToStart", "containsNode", "deleteFromDocument", "extend", "getComposedRanges", "modify", "removeRange", "selectAllChildren", "setBaseAndExtent", "setPosition",)]
                        value_19 = _Vector(value_18, 13)
                        local_t2p_l21_5df930dc86_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l21_5df930dc86_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPartialHostObject_22032_7deaa2c3e4(state, value_16, value_17, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l22_ac72df1520_24 = value_24
                _roots.scopes[-1].append(local_t2p_l22_ac72df1520_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l22_ac72df1520_24
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("Selection")
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    try:
                        value_29 = _Vector([], 0)
                        local_t2p_l23_70c7383ef8_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l23_70c7383ef8_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPartialHostObject_22032_7deaa2c3e4(state, value_27, value_28, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l24_80c640f929_34 = value_34
                _roots.scopes[-1].append(local_t2p_l24_80c640f929_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l19_4c1a73dcb3_0.get()
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                value_38 = (value_37._fields[6].get() if value_37._addressed & (1 << 6) else value_37._fields[6])
                local_t2p_l25_e68f9c066f_38 = value_38
                _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_38)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l22_ac72df1520_24
                value_41 = value_40.tag
                value_42 = value_41 != 7
                value_43 = value_42
                if not value_42:
                    value_44 = local_t2p_l24_80c640f929_34
                    value_45 = value_44.tag
                    value_46 = value_45 != 7
                    value_43 = value_46
                value_47 = value_43
                if not value_43:
                    value_48 = local_t2p_l20_414de710bd_11.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = value_48.tag
                    value_50 = value_49 != 7
                    value_47 = value_50
                value_51 = value_47
                if not value_47:
                    value_52 = local_t2p_l25_e68f9c066f_38
                    value_53 = value_52.tag
                    value_54 = value_53 != 7
                    value_51 = value_54
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_55 = _Cell("t2p: selection requires its document window")
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_55)
                        _stmt_stack[-1].append(value_56)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return None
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
                value_57 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l26_3953cfda15_58 = value_58
                _roots.scopes[-1].append(local_t2p_l26_3953cfda15_58)
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = _Cell("toPrimitive")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l27_bbe1d21ecf_61 = value_61
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_61)
            except (_Return, _Thrown) as _stmt_error:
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
                value_63 = local_t2p_l22_ac72df1520_24
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                with _roots.heap.scope_context:
                    try:
                        value_65 = local_t2p_l26_3953cfda15_58
                        value_66 = _Cell(value_65)
                        value_67 = local_t2p_l27_bbe1d21ecf_61
                        value_68 = _Cell(value_67)
                        value_69 = _Vector([value_66, value_68], 2)
                        local_t2p_l28_fa5f01525c_69 = _roots.bind(_Cell(value_69))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_71 = _roots.keep(local_t2p_l28_fa5f01525c_69)
                    value_72 = value_71
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8(state, value_64, value_73)
                _stmt_stack[-1].append(value_74)
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = local_t2p_l24_80c640f929_34
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                with _roots.heap.scope_context:
                    try:
                        value_77 = local_t2p_l26_3953cfda15_58
                        value_78 = _Cell(value_77)
                        value_79 = local_t2p_l27_bbe1d21ecf_61
                        value_80 = _Cell(value_79)
                        value_81 = _Vector([value_78, value_80], 2)
                        local_t2p_l29_4c5d1997b2_81 = _roots.bind(_Cell(value_81))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = _roots.keep(local_t2p_l29_4c5d1997b2_81)
                    value_84 = value_83
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8(state, value_76, value_85)
                _stmt_stack[-1].append(value_86)
            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = None
                try:
                    value_89 = local_t2p_l24_80c640f929_34
                    if value_89.tag != 7:
                        raise PortableFault(1, None)
                    value_90 = value_89._read(0)
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90.get()
                    value_88 = value_91
                except PortableFault as value_92:
                    value_87 = value_92
                    value_88 = None
                if value_87 is not None:
                    raise value_87
                value_88._cell(9).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l20_414de710bd_11.get()
                _stmt_stack[-1].append(value_93)
                if value_93.tag != 7:
                    raise PortableFault(1, None)
                value_94 = value_93._read(0)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("prototype")
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l22_ac72df1520_24
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(False)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(False)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(False)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_95, value_96, value_98, value_99, value_100, value_101)
            except (_Return, _Thrown) as _stmt_error:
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
                value_103 = local_t2p_l22_ac72df1520_24
                if value_103.tag != 7:
                    raise PortableFault(1, None)
                value_104 = value_103._read(0)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("constructor")
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l20_414de710bd_11.get()
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(False)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(True)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(True)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_105, value_106, value_108, value_109, value_110, value_111)
            except (_Return, _Thrown) as _stmt_error:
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
                value_113 = local_t2p_l22_ac72df1520_24
                if value_113.tag != 7:
                    raise PortableFault(1, None)
                value_114 = value_113._read(0)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l26_3953cfda15_58
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell("Selection")
                _stmt_stack[-1].append(value_118)
                value_119 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(False)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(False)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(True)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_115, value_117, value_120, value_121, value_122, value_123)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_125 = [_Cell(item) for item in ("anchor", "focus", "base", "extent",)]
                        value_126 = _Vector(value_125, 4)
                        local_t2p_l30_f4b3324412_126 = _roots.bind(_Cell(value_126))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_128 = _roots.keep(local_t2p_l30_f4b3324412_126)
                    value_129 = value_128
                local_t2p_l31_c45a39a612_129 = value_129
                _roots.scopes[-1].append(local_t2p_l31_c45a39a612_129)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l32_adacdc6612_130 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_132 = local_t2p_l32_adacdc6612_130
                            value_133 = local_t2p_l31_c45a39a612_129
                            if value_133 is None:
                                raise PortableFault(1, None)
                            value_134 = value_133.get()
                            value_135 = len(value_134.cells)
                            value_136 = int(value_135) & ((1 << 64) - 1)
                            value_137 = float(value_136)
                            value_138 = value_132 < value_137
                            value_139 = value_138
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_139:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_140 = local_t2p_l22_ac72df1520_24
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = local_t2p_l24_80c640f929_34
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = local_t2p_l31_c45a39a612_129
                                if value_144 is None:
                                    raise PortableFault(1, None)
                                value_145 = value_144.get()
                                _stmt_stack[-1].append(value_145)
                                value_146 = local_t2p_l32_adacdc6612_130
                                value_147 = value_146
                                if math.isnan(value_147):
                                    value_147 = 0
                                elif math.isinf(value_147):
                                    value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                                else:
                                    value_147 = int(value_147)
                                value_148 = int(value_147) & ((1 << 64) - 1)
                                if value_148 < 0 or value_148 >= len(value_145.cells):
                                    raise PortableFault(1, None)
                                value_149 = value_145.cells[value_148].get()
                                value_150 = value_149 + "Node"
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                                _stmt_stack[-1].append(value_152)
                                value_153 = _Cell(value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = fn_t2p_rt_browser_editable_ts_selectionFiel_12dd053b7b(state, value_141, value_143, value_151, value_153)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_155 = local_t2p_l22_ac72df1520_24
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = local_t2p_l24_80c640f929_34
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = local_t2p_l31_c45a39a612_129
                                if value_159 is None:
                                    raise PortableFault(1, None)
                                value_160 = value_159.get()
                                _stmt_stack[-1].append(value_160)
                                value_161 = local_t2p_l32_adacdc6612_130
                                value_162 = value_161
                                if math.isnan(value_162):
                                    value_162 = 0
                                elif math.isinf(value_162):
                                    value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                                else:
                                    value_162 = int(value_162)
                                value_163 = int(value_162) & ((1 << 64) - 1)
                                if value_163 < 0 or value_163 >= len(value_160.cells):
                                    raise PortableFault(1, None)
                                value_164 = value_160.cells[value_163].get()
                                value_165 = value_164 + "Offset"
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(0.0)
                                _stmt_stack[-1].append(value_167)
                                value_168 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = fn_t2p_rt_browser_editable_ts_selectionFiel_12dd053b7b(state, value_156, value_158, value_166, value_169)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_171 = local_t2p_l32_adacdc6612_130
                                value_172 = value_171 + 1.0
                                local_t2p_l32_adacdc6612_130 = value_172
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
                value_173 = local_t2p_l22_ac72df1520_24
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = local_t2p_l24_80c640f929_34
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell("isCollapsed")
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(True)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = fn_t2p_rt_browser_editable_ts_selectionFiel_12dd053b7b(state, value_174, value_176, value_177, value_180)
            except (_Return, _Thrown) as _stmt_error:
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
                value_182 = local_t2p_l22_ac72df1520_24
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = local_t2p_l24_80c640f929_34
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("rangeCount")
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(0.0)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = fn_t2p_rt_browser_editable_ts_selectionFiel_12dd053b7b(state, value_183, value_185, value_186, value_189)
            except (_Return, _Thrown) as _stmt_error:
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
                value_191 = local_t2p_l22_ac72df1520_24
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = local_t2p_l24_80c640f929_34
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell("type")
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell("None")
                _stmt_stack[-1].append(value_196)
                value_197 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = fn_t2p_rt_browser_editable_ts_selectionFiel_12dd053b7b(state, value_192, value_194, value_195, value_198)
            except (_Return, _Thrown) as _stmt_error:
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
                value_200 = local_t2p_l22_ac72df1520_24
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = local_t2p_l24_80c640f929_34
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell("direction")
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell("none")
                _stmt_stack[-1].append(value_205)
                value_206 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = fn_t2p_rt_browser_editable_ts_selectionFiel_12dd053b7b(state, value_201, value_203, value_204, value_207)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_209 = [_Cell(item) for item in ("empty", "removeAllRanges", "getRangeAt", "toString",)]
                        value_210 = _Vector(value_209, 4)
                        local_t2p_l33_2273933e52_210 = _roots.bind(_Cell(value_210))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_212 = _roots.keep(local_t2p_l33_2273933e52_210)
                    value_213 = value_212
                local_t2p_l34_ff37ecc8ca_213 = value_213
                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_213)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l35_b2aa569bbd_214 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_216 = local_t2p_l35_b2aa569bbd_214
                            value_217 = local_t2p_l34_ff37ecc8ca_213
                            if value_217 is None:
                                raise PortableFault(1, None)
                            value_218 = value_217.get()
                            value_219 = len(value_218.cells)
                            value_220 = int(value_219) & ((1 << 64) - 1)
                            value_221 = float(value_220)
                            value_222 = value_216 < value_221
                            value_223 = value_222
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_223:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_224 = local_t2p_l19_4c1a73dcb3_0.get()
                                _stmt_stack[-1].append(value_224)
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = local_t2p_l22_ac72df1520_24
                                value_227 = _Cell(value_226)
                                _stmt_stack[-1].append(value_227)
                                value_228 = local_t2p_l24_80c640f929_34
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = local_t2p_l34_ff37ecc8ca_213
                                if value_230 is None:
                                    raise PortableFault(1, None)
                                value_231 = value_230.get()
                                _stmt_stack[-1].append(value_231)
                                value_232 = local_t2p_l35_b2aa569bbd_214
                                value_233 = value_232
                                if math.isnan(value_233):
                                    value_233 = 0
                                elif math.isinf(value_233):
                                    value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
                                else:
                                    value_233 = int(value_233)
                                value_234 = int(value_233) & ((1 << 64) - 1)
                                if value_234 < 0 or value_234 >= len(value_231.cells):
                                    raise PortableFault(1, None)
                                value_235 = value_231.cells[value_234].get()
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                value_237 = fn_t2p_rt_browser_editable_ts_selectionMeth_fd253c7a6b(state, value_225, value_227, value_229, value_236)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_238 = local_t2p_l35_b2aa569bbd_214
                                value_239 = value_238 + 1.0
                                local_t2p_l35_b2aa569bbd_214 = value_239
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
                value_240 = _Cell("getSelection")
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell(0.0)
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell("function getSelection() { [native code] }")
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(False)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell(True)
                _stmt_stack[-1].append(value_244)
                value_245 = local_t2p_l24_80c640f929_34
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = local_t2p_l25_e68f9c066f_38
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                def value_249(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c748e13da(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_250 = capture0.get()
                        value_251 = _storage._copy_e18b50ad06c684(value_250, True)
                        value_252 = _Cell(value_251)
                        value_253 = capture1.get()
                        value_254 = _storage._copy_e18b50ad06c684(value_253, True)
                        value_255 = _Cell(value_254)
                        return value_249(value_252, value_255)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c748e13da, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c748e13da), (state, capture0, capture1,))
                value_256 = _roots.keep(value_249(value_246, value_248))
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_240, value_241, value_242, value_243, value_244, value_257)
                _stmt_stack[-1].append(value_258)
                local_t2p_l36_817f2a98e4_258 = _roots.bind(_Cell(value_258))
            except (_Return, _Thrown) as _stmt_error:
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
                value_260 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell("Document")
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell(True)
                _stmt_stack[-1].append(value_263)
                value_264 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_261, value_262, value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell(value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell("getSelection")
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell("value")
                _stmt_stack[-1].append(value_268)
                value_269 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = local_t2p_l24_80c640f929_34
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                def value_273(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_5d422f2ae2(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_274 = capture0.get()
                        value_275 = _Cell(value_274)
                        value_276 = capture1.get()
                        value_277 = _storage._copy_e18b50ad06c684(value_276, True)
                        value_278 = _Cell(value_277)
                        return value_273(value_275, value_278)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_5d422f2ae2, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_5d422f2ae2), (state, capture0, capture1,))
                value_279 = _roots.keep(value_273(value_270, value_272))
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_265, value_266, value_267, value_268, value_280)
                _stmt_stack[-1].append(value_281)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l37_91a9f6584d_281 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_283 = local_t2p_l37_91a9f6584d_281
                            value_284 = local_t2p_l25_e68f9c066f_38
                            if value_284.tag != 7:
                                raise PortableFault(1, None)
                            value_285 = value_284._read(0)
                            if value_285 is None:
                                raise PortableFault(1, None)
                            value_286 = value_285.get()
                            value_287 = (value_286._fields[3].get() if value_286._addressed & (1 << 3) else value_286._fields[3])
                            if value_287 is None:
                                raise PortableFault(1, None)
                            value_288 = value_287.get()
                            value_289 = len(value_288.cells)
                            value_290 = int(value_289) & ((1 << 64) - 1)
                            value_291 = float(value_290)
                            value_292 = value_283 < value_291
                            value_293 = value_292
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_293:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_294 = local_t2p_l25_e68f9c066f_38
                                    if value_294.tag != 7:
                                        raise PortableFault(1, None)
                                    value_295 = value_294._read(0)
                                    if value_295 is None:
                                        raise PortableFault(1, None)
                                    value_296 = value_295.get()
                                    value_297 = (value_296._fields[3].get() if value_296._addressed & (1 << 3) else value_296._fields[3])
                                    if value_297 is None:
                                        raise PortableFault(1, None)
                                    value_298 = value_297.get()
                                    value_299 = local_t2p_l37_91a9f6584d_281
                                    value_300 = value_299
                                    if math.isnan(value_300):
                                        value_300 = 0
                                    elif math.isinf(value_300):
                                        value_300 = ((1 << 64) - 1) if value_300 > 0 else 0
                                    else:
                                        value_300 = int(value_300)
                                    value_301 = int(value_300) & ((1 << 64) - 1)
                                    if value_301 < 0 or value_301 >= len(value_298.cells):
                                        raise PortableFault(1, None)
                                    value_302 = value_298.cells[value_301].get()
                                    local_t2p_l38_1ba6fabe56_302 = _roots.bind(_Cell(value_302))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_304 = local_t2p_l38_1ba6fabe56_302.get()
                                    _stmt_stack[-1].append(value_304)
                                    if value_304 is None:
                                        raise PortableFault(1, None)
                                    value_305 = value_304.get()
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = (value_305._fields[0].get() if value_305._addressed & (1 << 0) else value_305._fields[0])
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = value_306.tag
                                    value_308 = value_307 != 4
                                    if value_308:
                                        def value_309():
                                            nonlocal local_t2p_l37_91a9f6584d_281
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
                                        value_309()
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
                                    value_310 = local_t2p_l38_1ba6fabe56_302.get()
                                    _stmt_stack[-1].append(value_310)
                                    if value_310 is None:
                                        raise PortableFault(1, None)
                                    value_311 = value_310.get()
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = (value_311._fields[0].get() if value_311._addressed & (1 << 0) else value_311._fields[0])
                                    _stmt_stack[-1].append(value_312)
                                    if value_312.tag != 4:
                                        raise PortableFault(1, None)
                                    value_313 = value_312._read(0)
                                    value_314 = value_313 == "getSelection"
                                    if value_314:
                                        def value_315():
                                            nonlocal local_t2p_l37_91a9f6584d_281
                                            try:
                                                value_316 = None
                                                try:
                                                    value_318 = local_t2p_l38_1ba6fabe56_302.get()
                                                    if value_318 is None:
                                                        raise PortableFault(1, None)
                                                    value_319 = value_318.get()
                                                    value_317 = value_319
                                                except PortableFault as value_320:
                                                    value_316 = value_320
                                                    value_317 = None
                                                value_321 = local_t2p_l36_817f2a98e4_258.get()
                                                if value_316 is not None:
                                                    raise value_316
                                                value_317._cell(1).value = value_321
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_322 = None
                                                try:
                                                    value_324 = local_t2p_l38_1ba6fabe56_302.get()
                                                    if value_324 is None:
                                                        raise PortableFault(1, None)
                                                    value_325 = value_324.get()
                                                    value_323 = value_325
                                                except PortableFault as value_326:
                                                    value_322 = value_326
                                                    value_323 = None
                                                if value_322 is not None:
                                                    raise value_322
                                                value_323._cell(8).value = ""
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_315()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_327 = local_t2p_l38_1ba6fabe56_302.get()
                                    _stmt_stack[-1].append(value_327)
                                    if value_327 is None:
                                        raise PortableFault(1, None)
                                    value_328 = value_327.get()
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = (value_328._fields[0].get() if value_328._addressed & (1 << 0) else value_328._fields[0])
                                    _stmt_stack[-1].append(value_329)
                                    if value_329.tag != 4:
                                        raise PortableFault(1, None)
                                    value_330 = value_329._read(0)
                                    value_331 = value_330 == "Selection"
                                    if value_331:
                                        def value_332():
                                            nonlocal local_t2p_l37_91a9f6584d_281
                                            try:
                                                value_333 = None
                                                try:
                                                    value_335 = local_t2p_l38_1ba6fabe56_302.get()
                                                    if value_335 is None:
                                                        raise PortableFault(1, None)
                                                    value_336 = value_335.get()
                                                    value_334 = value_336
                                                except PortableFault as value_337:
                                                    value_333 = value_337
                                                    value_334 = None
                                                value_338 = local_t2p_l20_414de710bd_11.get()
                                                if value_333 is not None:
                                                    raise value_333
                                                value_334._cell(1).value = value_338
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_339 = None
                                                try:
                                                    value_341 = local_t2p_l38_1ba6fabe56_302.get()
                                                    if value_341 is None:
                                                        raise PortableFault(1, None)
                                                    value_342 = value_341.get()
                                                    value_340 = value_342
                                                except PortableFault as value_343:
                                                    value_339 = value_343
                                                    value_340 = None
                                                if value_339 is not None:
                                                    raise value_339
                                                value_340._cell(8).value = ""
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_332()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_344 = local_t2p_l37_91a9f6584d_281
                                value_345 = value_344 + 1.0
                                local_t2p_l37_91a9f6584d_281 = value_345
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_9b14c1d460 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_9b14c1d460(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_9b14c1d460"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_9b14c1d460, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_9b14c1d460:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_9b14c1d460 = True
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l40_8779ef86a9_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_editable_ts_index_929____d612e93f05(state, value_7, value_9)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_editable_ts_value_1173____26946b0521(state, value_5, value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_312e8070cd = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_312e8070cd(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_312e8070cd"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_312e8070cd, unit_557cc4ea44b0, unit_978244ecfe9e, unit_ac73ed8aef22, unit_bc6bfd611a40, unit_d4a918f8e741, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_312e8070cd:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_312e8070cd = True
    with state._heap.frame(state, (local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l42_cf6373f4d7_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l43_afdf41e8b9_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_editable_ts_index_929____d612e93f05(state, value_5, value_7)
                local_t2p_l45_43479e4ff3_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l46_1d7e83e9bb_9 = "Failed to set the 'contentEditable' property on 'HTMLElement': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l44_98e87f3811_2.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_15 == 0.0
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: direct contentEditable setter needs its missing-argument protocol")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        raise _Return(value_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l44_98e87f3811_2.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = 0.0
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_23 = value_20.cells[value_22].get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l46_1d7e83e9bb_9
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_24, value_26)
                local_t2p_l47_e24738c294_27 = value_27
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l47_e24738c294_27
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_30)
                local_t2p_l48_6e13c3f6c3_31 = value_31
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l48_6e13c3f6c3_31
                value_34 = value_33 == "inherit"
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l42_cf6373f4d7_0.get()
                        _stmt_stack[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l45_43479e4ff3_8
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("contenteditable")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_38, value_40, value_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l48_6e13c3f6c3_31
                        value_44 = value_43 == "true"
                        value_45 = value_44
                        if not value_44:
                            value_46 = local_t2p_l48_6e13c3f6c3_31
                            value_47 = value_46 == "false"
                            value_45 = value_47
                        value_48 = value_45
                        if not value_45:
                            value_49 = local_t2p_l48_6e13c3f6c3_31
                            value_50 = value_49 == "plaintext-only"
                            value_48 = value_50
                        if value_48:
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l42_cf6373f4d7_0.get()
                                _stmt_stack[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l45_43479e4ff3_8
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell("contenteditable")
                                _stmt_stack[-1].append(value_57)
                                value_58 = local_t2p_l48_6e13c3f6c3_31
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_54, value_56, value_57, value_59)
                            except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l42_cf6373f4d7_0.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell("SyntaxError")
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l46_1d7e83e9bb_9
                                value_65 = value_64 + "The value provided ('"
                                value_66 = local_t2p_l47_e24738c294_27
                                value_67 = value_65 + value_66
                                value_68 = value_67 + "') is not one of 'true', 'false', 'plaintext-only', or 'inherit'."
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1ed7532854(state, value_62, value_63, value_69)
                                _stmt_stack[-1].append(value_70)
                                raise _Thrown("_exception_e18b50ad06c684", value_70, True)
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_71)
                raise _Return(value_71)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_79cce11350 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_79cce11350(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_79cce11350"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_79cce11350, unit_a3f5c78ce292, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_79cce11350:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_79cce11350 = True
    with state._heap.frame(state, (local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l49_dfa465f779_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l50_a93244f920_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_editable_ts_index_929____d612e93f05(state, value_5, value_7)
                local_t2p_l52_4223434bf1_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = local_t2p_l52_4223434bf1_8
                        value_11 = value_10 >= 0.0
                        value_12 = value_11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_12:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l49_dfa465f779_0.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l52_4223434bf1_8
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_16, value_18)
                                _stmt_stack[-1].append(value_19)
                                local_t2p_l53_5fc9cb59f5_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_19)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_21 = local_t2p_l53_5fc9cb59f5_19
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
                                value_24 = value_23 == "http://www.w3.org/1999/xhtml"
                                if value_24:
                                    _stmt_stack.append([])
                                    try:
                                        value_25 = local_t2p_l49_dfa465f779_0.get()
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = _Cell(value_25)
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = local_t2p_l52_4223434bf1_8
                                        value_28 = _Cell(value_27)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = fn_t2p_rt_browser_editable_ts_value_1173____26946b0521(state, value_26, value_28)
                                        local_t2p_l54_0591951947_29 = value_29
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_31 = local_t2p_l54_0591951947_29
                                        value_32 = value_31 == "true"
                                        value_33 = value_32
                                        if not value_32:
                                            value_34 = local_t2p_l54_0591951947_29
                                            value_35 = value_34 == "plaintext-only"
                                            value_33 = value_35
                                        if value_33:
                                            def value_36():
                                                nonlocal local_t2p_l52_4223434bf1_8, local_t2p_l54_0591951947_29
                                                with _roots.heap.statement_context:
                                                    value_37 = _Cell(True)
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_37)
                                                    _stmt_stack[-1].append(value_38)
                                                    _roots.operands[0].append(value_38)
                                                    return (value_38,)
                                            _forwarded = value_36()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
                                        value_39 = local_t2p_l54_0591951947_29
                                        value_40 = value_39 == "false"
                                        if value_40:
                                            def value_41():
                                                nonlocal local_t2p_l52_4223434bf1_8, local_t2p_l54_0591951947_29
                                                with _roots.heap.statement_context:
                                                    value_42 = _Cell(False)
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_42)
                                                    _stmt_stack[-1].append(value_43)
                                                    _roots.operands[0].append(value_43)
                                                    return (value_43,)
                                            _forwarded = value_41()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
                                value_44 = local_t2p_l53_5fc9cb59f5_19
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                value_46 = (value_45._fields[5].get() if value_45._addressed & (1 << 5) else value_45._fields[5])
                                local_t2p_l52_4223434bf1_8 = value_46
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
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_47)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_77f574aa1a = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_77f574aa1a(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, local_t2p_l58_6c79e4146d_3, local_t2p_l59_1390630493_4, local_t2p_l60_9f8a8b22eb_5):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_77f574aa1a"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_77f574aa1a, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_77f574aa1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_77f574aa1a = True
    with state._heap.frame(state, (local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, local_t2p_l58_6c79e4146d_3, local_t2p_l59_1390630493_4, local_t2p_l60_9f8a8b22eb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l59_1390630493_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l55_88de113ff7_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_8, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                    except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l56_3eec12e389_1.get()
                _roots.operands[0].append(value_15)
                return value_15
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_b680c7361e = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_b680c7361e(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, local_t2p_l65_f9c133897b_4, local_t2p_l66_5e235f308e_5, local_t2p_l67_c324e1f797_6):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_b680c7361e"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_b680c7361e, unit_232313f05355, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_b680c7361e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_b680c7361e = True
    with state._heap.frame(state, (local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, local_t2p_l63_db453540ac_2, local_t2p_l64_adcd6ff785_3, local_t2p_l65_f9c133897b_4, local_t2p_l66_5e235f308e_5, local_t2p_l67_c324e1f797_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l66_5e235f308e_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l62_b3013a9588_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_9, value_11)
                value_13 = not (value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        raise _Return(value_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l63_db453540ac_2.get()
                value_17 = value_16 == "getRangeAt"
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("Selection")
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l63_db453540ac_2.get()
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_18, value_20)
                        local_t2p_l68_7c1e8a52bd_21 = value_21
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = local_t2p_l67_c324e1f797_6.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(1.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l68_7c1e8a52bd_21
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_24, value_25, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l61_2f58a2b6a6_0.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("IndexSizeError")
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l68_7c1e8a52bd_21
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l67_c324e1f797_6.get()
                                _stmt_stack[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = 0.0
                                if math.isnan(value_35):
                                    value_35 = 0
                                elif math.isinf(value_35):
                                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                else:
                                    value_35 = int(value_35)
                                value_36 = int(value_35) & ((1 << 64) - 1)
                                if value_36 < 0 or value_36 >= len(value_34.cells):
                                    raise PortableFault(1, None)
                                value_37 = value_34.cells[value_36].get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_38)
                                local_t2p_l69_b7c6e616fa_39 = value_39
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_41 = local_t2p_l69_b7c6e616fa_39
                            value_42 = value_41 == 0.0
                            if value_42:
                                value_43 = "0"
                            else:
                                value_44 = local_t2p_l69_b7c6e616fa_39
                                value_45 = _roots.keep(_t2p_float_text(value_44, 64, "Decimal"))
                                value_43 = value_45
                            value_46 = _roots.keep(value_43)
                        value_47 = value_32 + value_46
                        value_48 = value_47 + " is not a valid index."
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1ed7532854(state, value_30, value_31, value_49)
                        _stmt_stack[-1].append(value_50)
                        raise _Thrown("_exception_e18b50ad06c684", value_50, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l63_db453540ac_2.get()
                value_52 = value_51 == "toString"
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = _Cell("")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        raise _Return(value_54)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_55)
                raise _Return(value_55)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2dbac3899b = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_2dbac3899b(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_2dbac3899b"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2dbac3899b, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2dbac3899b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2dbac3899b = True
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_03cf840605 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_03cf840605(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_03cf840605"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_03cf840605, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_03cf840605:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_03cf840605 = True
    with state._heap.frame(state, (local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'Selection': Illegal constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c748e13da = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c748e13da(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c748e13da"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c748e13da, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c748e13da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c748e13da = True
    with state._heap.frame(state, (local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l78_74f2c69a00_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l78_74f2c69a00_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l78_74f2c69a00_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l75_8904cfc5f1_1.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_16, value_18)
                    value_20 = not (value_19)
                    value_14 = value_20
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l74_dfd2936577_0.get()
                _roots.operands[0].append(value_23)
                return value_23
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

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_5d422f2ae2 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_5d422f2ae2(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_5d422f2ae2"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_5d422f2ae2, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_5d422f2ae2:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_5d422f2ae2 = True
    with state._heap.frame(state, (local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l80_57d75c6e32_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l82_620cd159b2_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("Document")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_6, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l81_ac80d6242e_1.get()
                _roots.operands[0].append(value_11)
                return value_11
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
