# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b = False
def fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b(state, local_t2p_l10933_61e0a1ab9b_0, local_t2p_l10934_239c04074c_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b"
    global _linked_fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b, unit_01f1acaed127, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_f as unit_01f1acaed127
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_document_owner_ts_windowC_773d5bf42b = True
    with state._heap.frame(state, (local_t2p_l10933_61e0a1ab9b_0, local_t2p_l10934_239c04074c_1,)) as _roots:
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
                value_8 = local_t2p_l10933_61e0a1ab9b_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10934_239c04074c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _storage._copy_722c8d56560652(value_16, True)
                        value_18 = _Cell(value_17)
                        return value_13(value_15, value_18)
                    return _Function(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91, invoke, clone, state._function_code(unit_01f1acaed127.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4e3cfda91), (state, capture0, capture1,))
                value_19 = _roots.keep(value_13(value_9, value_12))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_3, value_4, value_5, value_6, value_7, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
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

_linked_fn_t2p_rt_browser_document_owner_ts_resizeE_8242e88b84 = False
def fn_t2p_rt_browser_document_owner_ts_resizeE_8242e88b84(state, local_t2p_l11085_9a77cf42d7_0, local_t2p_l11086_b91753d4ae_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_resizeE_8242e88b84"
    global _linked_fn_t2p_rt_browser_document_owner_ts_resizeE_8242e88b84, unit_1d66af220867, unit_2df50d0e8abb, unit_5573b240bfc1
    if not _linked_fn_t2p_rt_browser_document_owner_ts_resizeE_8242e88b84:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_d as unit_1d66af220867
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_1 as unit_2df50d0e8abb
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        _linked_fn_t2p_rt_browser_document_owner_ts_resizeE_8242e88b84 = True
    with state._heap.frame(state, (local_t2p_l11085_9a77cf42d7_0, local_t2p_l11086_b91753d4ae_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11085_9a77cf42d7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                def value_5(capture0):
                    def invoke(argument1, argument2):
                        return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4d31707f6(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_6 = capture0.get()
                        value_7 = _Cell(value_6)
                        return value_5(value_7)
                    return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4d31707f6, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_d4d31707f6), (state, capture0,))
                value_8 = _roots.keep(value_5(value_4))
                local_t2p_l11087_1b9ee65861_8 = value_8
                _roots.scopes[-1].append(local_t2p_l11087_1b9ee65861_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l11087_1b9ee65861_8
                with _roots.heap.scope_context:
                    try:
                        value_11 = [_Cell(item) for item in ("target", "contentRect", "contentBoxSize", "borderBoxSize", "devicePixelContentBoxSize",)]
                        value_12 = _Vector(value_11, 5)
                        local_t2p_l11088_b0ef432f45_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l11088_b0ef432f45_12)
                    value_15 = value_14
                if value_10 is None:
                    raise PortableFault(1, None)
                value_16 = value_10.invoke("ResizeObserverEntry", value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l11089_c120bb55a6_16 = value_16
                _roots.scopes[-1].append(local_t2p_l11089_c120bb55a6_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l11087_1b9ee65861_8
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Cell("inlineSize")
                        value_20 = _Cell("blockSize")
                        value_21 = _Vector([value_19, value_20], 2)
                        local_t2p_l11090_ecf1779b1c_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l11090_ecf1779b1c_21)
                    value_24 = value_23
                if value_18 is None:
                    raise PortableFault(1, None)
                value_25 = value_18.invoke("ResizeObserverSize", value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l11091_a317524c89_25 = value_25
                _roots.scopes[-1].append(local_t2p_l11091_a317524c89_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l11091_a317524c89_25
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1, argument2):
                        return unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_565d3eea55(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = value_30.clone() if value_30 is not None else None
                        value_32 = _Cell(value_31)
                        return value_29(value_32)
                    return _Function(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_565d3eea55, invoke, clone, state._function_code(unit_1d66af220867.fn_t2p_rt_browser_document_owner_ts_t2p_sta_565d3eea55), (state, capture0,))
                value_33 = _roots.keep(value_29(value_28))
                local_t2p_l11092_f743e1d3e2_33 = value_33
                _roots.scopes[-1].append(local_t2p_l11092_f743e1d3e2_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l11085_9a77cf42d7_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11086_b91753d4ae_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l11089_c120bb55a6_16
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l11092_f743e1d3e2_33
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_11ed796cdc(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture1.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture2.get()
                        value_49 = value_48.clone() if value_48 is not None else None
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = value_51.clone() if value_51 is not None else None
                        value_53 = _Cell(value_52)
                        return value_43(value_45, value_47, value_50, value_53)
                    return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_11ed796cdc, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_11ed796cdc), (state, capture0, capture1, capture2, capture3,))
                value_54 = _roots.keep(value_43(value_36, value_38, value_40, value_42))
                _roots.operands[0].append(value_54)
                return value_54
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_956bdee7ef = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_956bdee7ef(state, local_t2p_l11302_39aef5fbb8_0, local_t2p_l11303_045e9e3b7c_1) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_956bdee7ef"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_956bdee7ef, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_956bdee7ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_956bdee7ef = True
    with state._heap.frame(state, (local_t2p_l11302_39aef5fbb8_0, local_t2p_l11303_045e9e3b7c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l11303_045e9e3b7c_1.get()
                    _stmt_stack[-1].append(value_5)
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    _stmt_stack[-1].append(value_6)
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Vector([], 0)
                        local_t2p_l11304_88147ba5c6_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l11304_88147ba5c6_8)
                    value_11 = value_10
                if value_3 is not None:
                    raise value_3
                value_4._cell(2).value = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l11305_d03a82decb_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l11305_d03a82decb_11
                            value_14 = local_t2p_l11302_39aef5fbb8_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_21 = local_t2p_l11303_045e9e3b7c_1.get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                _stmt_stack[-1].append(value_23)
                                value_24 = _storage._copy_722c8d56560652(value_23, False)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l11302_39aef5fbb8_0.get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l11305_d03a82decb_11
                                value_29 = value_28
                                if math.isnan(value_29):
                                    value_29 = 0
                                elif math.isinf(value_29):
                                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                else:
                                    value_29 = int(value_29)
                                value_30 = int(value_29) & ((1 << 64) - 1)
                                if value_30 < 0 or value_30 >= len(value_27.cells):
                                    raise PortableFault(1, None)
                                value_31 = value_27.cells[value_30].get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                _stmt_stack[-1].append(value_33)
                                value_34 = _storage._copy_722c8d56560652(value_33, False)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_25, value_35)
                                if value_36:
                                    with _roots.heap.statement_context:
                                        def value_37():
                                            nonlocal local_t2p_l11305_d03a82decb_11
                                            try:
                                                value_38 = local_t2p_l11305_d03a82decb_11
                                                value_39 = value_38 + 1.0
                                                local_t2p_l11306_8da1a87006_39 = value_39
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_41 = local_t2p_l11306_8da1a87006_39
                                                        value_42 = local_t2p_l11302_39aef5fbb8_0.get()
                                                        if value_42 is None:
                                                            raise PortableFault(1, None)
                                                        value_43 = value_42.get()
                                                        value_44 = len(value_43.cells)
                                                        value_45 = int(value_44) & ((1 << 64) - 1)
                                                        value_46 = float(value_45)
                                                        value_47 = value_41 < value_46
                                                        value_48 = value_47
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_48:
                                                        break
                                                    try:
                                                        try:
                                                            value_49 = None
                                                            try:
                                                                value_51 = local_t2p_l11302_39aef5fbb8_0.get()
                                                                if value_51 is None:
                                                                    raise PortableFault(1, None)
                                                                value_52 = value_51.get()
                                                                value_50 = value_52
                                                            except PortableFault as value_53:
                                                                value_49 = value_53
                                                                value_50 = None
                                                            value_54 = local_t2p_l11306_8da1a87006_39
                                                            value_55 = value_54 - 1.0
                                                            value_56 = value_55
                                                            if math.isnan(value_56):
                                                                value_56 = 0
                                                            elif math.isinf(value_56):
                                                                value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                                            else:
                                                                value_56 = int(value_56)
                                                            value_57 = int(value_56) & ((1 << 64) - 1)
                                                            value_58 = local_t2p_l11302_39aef5fbb8_0.get()
                                                            if value_58 is None:
                                                                raise PortableFault(1, None)
                                                            value_59 = value_58.get()
                                                            value_60 = local_t2p_l11306_8da1a87006_39
                                                            value_61 = value_60
                                                            if math.isnan(value_61):
                                                                value_61 = 0
                                                            elif math.isinf(value_61):
                                                                value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                                            else:
                                                                value_61 = int(value_61)
                                                            value_62 = int(value_61) & ((1 << 64) - 1)
                                                            if value_62 < 0 or value_62 >= len(value_59.cells):
                                                                raise PortableFault(1, None)
                                                            value_63 = value_59.cells[value_62].get()
                                                            if value_49 is not None:
                                                                raise value_49
                                                            if value_57 < 0 or value_57 >= len(value_50.cells):
                                                                raise PortableFault(1, None)
                                                            value_50.cells[value_57].value = value_63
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
                                                            value_64 = local_t2p_l11306_8da1a87006_39
                                                            value_65 = value_64 + 1.0
                                                            local_t2p_l11306_8da1a87006_39 = value_65
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_37()
                                    with _roots.heap.statement_context:
                                        value_66 = local_t2p_l11302_39aef5fbb8_0.get()
                                        _stmt_stack[-1].append(value_66)
                                        if value_66 is None:
                                            raise PortableFault(1, None)
                                        value_67 = value_66.get()
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = len(value_67.cells)
                                        value_69 = int(value_68) & ((1 << 64) - 1)
                                        value_70 = value_69 > 0
                                        if value_70:
                                            def value_71():
                                                nonlocal local_t2p_l11305_d03a82decb_11
                                                with _roots.heap.statement_context:
                                                    value_72 = local_t2p_l11302_39aef5fbb8_0.get()
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = local_t2p_l11302_39aef5fbb8_0.get()
                                                    _stmt_stack[-1].append(value_73)
                                                    if value_73 is None:
                                                        raise PortableFault(1, None)
                                                    value_74 = value_73.get()
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = len(value_74.cells)
                                                    value_76 = int(value_75) & ((1 << 64) - 1)
                                                    value_77 = value_76 - 1
                                                    value_78 = int(value_77) & ((1 << 64) - 1)
                                                    if value_72 is None:
                                                        raise PortableFault(1, None)
                                                    value_79 = value_72.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    if value_78 < 0 or value_78 > len(value_79.cells):
                                                        raise PortableFault(1, None)
                                                    for value_80 in value_79.cells[value_78:]:
                                                        value_80.clear()
                                                    del value_79.cells[value_78:]
                                            value_71()
                                        else:
                                            pass
                                    try:
                                        return None
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_81 = local_t2p_l11305_d03a82decb_11
                                value_82 = value_81 + 1.0
                                local_t2p_l11305_d03a82decb_11 = value_82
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1eb3f54fc6 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_1eb3f54fc6(state, local_t2p_l11317_8541ef4d02_0, local_t2p_l11318_9d4346d346_1, local_t2p_l11319_acbee200dc_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_1eb3f54fc6"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1eb3f54fc6, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1eb3f54fc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1eb3f54fc6 = True
    with state._heap.frame(state, (local_t2p_l11317_8541ef4d02_0, local_t2p_l11318_9d4346d346_1, local_t2p_l11319_acbee200dc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l11320_929f505522_3 = "Failed to construct 'ResizeObserver': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l11319_acbee200dc_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l11320_929f505522_3
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_6, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l11319_acbee200dc_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l11321_e12287784f_14 = value_14
                _roots.scopes[-1].append(local_t2p_l11321_e12287784f_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l11321_e12287784f_14
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_18)
                value_20 = not (value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l11320_929f505522_3
                        value_22 = value_21 + "parameter 1 is not of type 'Function'."
                        value_23 = _Cell(value_22)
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
            with _roots.heap.statement_context:
                value_25 = local_t2p_l11318_9d4346d346_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                value_27 = value_26 == 7
                if value_27:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_28 = local_t2p_l11318_9d4346d346_1.get()
                                            _stmt_stack[-1].append(value_28)
                                            value_29 = _storage._copy_722c8d56560652(value_28, False)
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = local_t2p_l11321_e12287784f_14
                                            value_31 = _storage._copy_722c8d56560652(value_30, False)
                                            _stmt_stack[-1].append(value_31)
                                            def value_32():
                                                nonlocal local_t2p_l11320_929f505522_3
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_33 = _Vector([], 0)
                                                        local_t2p_l11322_929a5137fd_33 = _roots.bind(_Cell(value_33))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_35 = _roots.keep(local_t2p_l11322_929a5137fd_33)
                                                    value_36 = value_35
                                                return value_36
                                            value_37 = _roots.keep(value_32())
                                            value_38 = _roots.keep(unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_ResizeS_64b2db2b7a(value_29, value_31, value_37))
                                            local_t2p_l11323_7f4c56ee9c_38 = _roots.bind(_Cell(value_38))
                                        value_40 = _roots.keep(local_t2p_l11323_7f4c56ee9c_38)
                                        value_41 = value_40
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _roots.keep(_Vector([value_42], 1))
                                    local_t2p_l11324_98f00ed97b_43 = _roots.bind(_Cell(value_43))
                                value_45 = _roots.keep(local_t2p_l11324_98f00ed97b_43)
                                value_46 = value_45
                            local_t2p_l11325_c1b058f4ee_46 = value_46
                            _roots.scopes[-1].append(local_t2p_l11325_c1b058f4ee_46)
                        try:
                            value_48 = None
                            try:
                                value_50 = local_t2p_l11318_9d4346d346_1.get()
                                if value_50.tag != 7:
                                    raise PortableFault(1, None)
                                value_51 = value_50._read(0)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                value_49 = value_52
                            except PortableFault as value_53:
                                value_48 = value_53
                                value_49 = None
                            if value_48 is not None:
                                raise value_48
                            value_49._cell(10).value = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_54 = local_t2p_l11317_8541ef4d02_0.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l11318_9d4346d346_1.get()
                            _stmt_stack[-1].append(value_55)
                            if value_55.tag != 7:
                                raise PortableFault(1, None)
                            value_56 = value_55._read(0)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l11325_c1b058f4ee_46
                            if not isinstance(value_54, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_54.check(state._heap, value_56, 1, "t2p: invalid weak-table handle")
                            value_54.set_entry(value_56, value_57)
                        except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_58 = local_t2p_l11318_9d4346d346_1.get()
                value_59 = _storage._copy_722c8d56560652(value_58, False)
                _roots.operands[0].append(value_59)
                return value_59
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

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_a5bce581e0(state, local_t2p_l11489_3b501bb94e_0, local_t2p_l11490_466e396173_1, local_t2p_l11491_f012ebacef_2, local_t2p_l11492_9d7d9392e1_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_a5bce581e0"
    with state._heap.frame(state, (local_t2p_l11489_3b501bb94e_0, local_t2p_l11490_466e396173_1, local_t2p_l11491_f012ebacef_2, local_t2p_l11492_9d7d9392e1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l11493_936679b4aa_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l11493_936679b4aa_5)
                    value_8 = value_7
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
