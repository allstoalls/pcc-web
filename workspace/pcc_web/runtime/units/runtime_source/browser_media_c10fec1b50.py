# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_media_ts_QueryList_795____9a0820044e(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6d656469615f7473_s51756572794c6973745f373935"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(1)

    @property
    def _slot_query_a8b771920b(self):
        return self._cell(2)

    @property
    def _slot_reported_8e752bb981(self):
        return self._cell(3)

    @property
    def _slot_handler_3128389bb1(self):
        return self._cell(4)

    @property
    def _slot_wrapper_a622b10ddc(self):
        return self._cell(5)

class Type_t2p_rt_browser_media_ts_JsBrowserMedia_9_b5b34cb1fc(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6d656469615f7473_s4a7342726f777365724d656469615f393633"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_dark_e6bb5689be(self):
        return self._cell(1)

    @property
    def _slot_lists_4c14c4a453(self):
        return self._cell(2)

    @property
    def _slot_matchMedia_43950bb143(self):
        return self._cell(3)

def fn_t2p_rt_browser_media_ts_selected_1071____577fac4033(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1) -> bool:
    "Generated function: fn_t2p_rt_browser_media_ts_selected_1071____577fac4033"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                if value_5:
                    value_7 = local_t2p_l1_135d58562b_1.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                    value_6 = value_9
                else:
                    value_10 = local_t2p_l1_135d58562b_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                    value_6 = value_12
                return value_6
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204 = False
def fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1):
    "Generated function: fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204"
    global _linked_fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204 = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l4_683efe3e44_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l4_683efe3e44_2
                            value_5 = local_t2p_l2_2f5406a576_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l2_2f5406a576_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l4_683efe3e44_2
                                value_19 = value_18
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l3_4724bf89c3_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_24, value_26)
                                if value_27:
                                    try:
                                        value_28 = local_t2p_l2_2f5406a576_0.get()
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = local_t2p_l4_683efe3e44_2
                                        value_33 = value_32
                                        if math.isnan(value_33):
                                            value_33 = 0
                                        elif math.isinf(value_33):
                                            value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                        else:
                                            value_33 = int(value_33)
                                        value_34 = int(value_33) & ((1 << 64) - 1)
                                        if value_34 < 0 or value_34 >= len(value_31.cells):
                                            raise PortableFault(1, None)
                                        value_35 = value_31.cells[value_34].get()
                                        _roots.operands[0].append(value_35)
                                        return value_35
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
                                value_36 = local_t2p_l4_683efe3e44_2
                                value_37 = value_36 + 1.0
                                local_t2p_l4_683efe3e44_2 = value_37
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
                value_38 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_38)
                _stmt_stack[-1].append(value_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l2_2f5406a576_0.get()
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                value_42 = (value_41._fields[2].get() if value_41._addressed & (1 << 2) else value_41._fields[2])
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = 0.0
                if math.isnan(value_44):
                    value_44 = 0
                elif math.isinf(value_44):
                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                else:
                    value_44 = int(value_44)
                value_45 = int(value_44) & ((1 << 64) - 1)
                if value_45 < 0 or value_45 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_46 = value_43.cells[value_45].get()
                _roots.operands[0].append(value_46)
                return value_46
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

_linked_fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e = False
def fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1):
    "Generated function: fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e"
    global _linked_fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e, unit_1b146fe98089, unit_4d89f1d7a209, unit_557cc4ea44b0, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e = True
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l5_b0cb50bf84_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = local_t2p_l6_67104717c4_1.get()
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l7_cf2c831fd4_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l7_cf2c831fd4_5)
                            value_8 = value_7
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(Type_t2p_rt_browser_media_ts_JsBrowserMedia_9_b5b34cb1fc(value_3, value_4, value_8, value_9))
                        local_t2p_l8_73d7c64049_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l8_73d7c64049_10)
                    value_13 = value_12
                local_t2p_l9_48b1474cb7_13 = value_13
                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l5_b0cb50bf84_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                local_t2p_l10_bfb1783f2d_17 = value_17
                _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("MediaQueryList")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_22, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l11_3de17e38ad_25 = value_25
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = _Cell("matchMedia")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(1.0)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("function matchMedia() { [native code] }")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l9_48b1474cb7_13
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l10_bfb1783f2d_17
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l11_3de17e38ad_25
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture2.get()
                        value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                        value_47 = _Cell(value_46)
                        value_48 = capture3.get()
                        value_49 = _storage._copy_e18b50ad06c684(value_48, True)
                        value_50 = _Cell(value_49)
                        return value_40(value_42, value_44, value_47, value_50)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d), (state, capture0, capture1, capture2, capture3,))
                value_51 = _roots.keep(value_40(value_33, value_35, value_37, value_39))
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_27, value_28, value_29, value_30, value_31, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l12_ce5cecb714_53 = _roots.bind(_Cell(value_53))
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = None
                try:
                    value_57 = local_t2p_l9_48b1474cb7_13
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    value_56 = value_58
                except PortableFault as value_59:
                    value_55 = value_59
                    value_56 = None
                value_60 = local_t2p_l12_ce5cecb714_53.get()
                if value_55 is not None:
                    raise value_55
                value_56._cell(3).value = value_60
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_61 = local_t2p_l9_48b1474cb7_13
                local_t2p_l13_7c5e0b83ce_61 = value_61
                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_61)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_63 = local_t2p_l10_bfb1783f2d_17
                value_64 = value_63.tag
                value_65 = value_64 == 7
                if value_65:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l14_1e0578a88a_65 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_67 = local_t2p_l14_1e0578a88a_65
                                    value_68 = local_t2p_l10_bfb1783f2d_17
                                    if value_68.tag != 7:
                                        raise PortableFault(1, None)
                                    value_69 = value_68._read(0)
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    value_71 = (value_70._fields[3].get() if value_70._addressed & (1 << 3) else value_70._fields[3])
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    value_73 = len(value_72.cells)
                                    value_74 = int(value_73) & ((1 << 64) - 1)
                                    value_75 = float(value_74)
                                    value_76 = value_67 < value_75
                                    value_77 = value_76
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_77:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_78 = local_t2p_l10_bfb1783f2d_17
                                            if value_78.tag != 7:
                                                raise PortableFault(1, None)
                                            value_79 = value_78._read(0)
                                            if value_79 is None:
                                                raise PortableFault(1, None)
                                            value_80 = value_79.get()
                                            value_81 = (value_80._fields[3].get() if value_80._addressed & (1 << 3) else value_80._fields[3])
                                            if value_81 is None:
                                                raise PortableFault(1, None)
                                            value_82 = value_81.get()
                                            value_83 = local_t2p_l14_1e0578a88a_65
                                            value_84 = value_83
                                            if math.isnan(value_84):
                                                value_84 = 0
                                            elif math.isinf(value_84):
                                                value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                                            else:
                                                value_84 = int(value_84)
                                            value_85 = int(value_84) & ((1 << 64) - 1)
                                            if value_85 < 0 or value_85 >= len(value_82.cells):
                                                raise PortableFault(1, None)
                                            value_86 = value_82.cells[value_85].get()
                                            local_t2p_l15_c11a0aeb31_86 = _roots.bind(_Cell(value_86))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_88 = local_t2p_l15_c11a0aeb31_86.get()
                                            _stmt_stack[-1].append(value_88)
                                            if value_88 is None:
                                                raise PortableFault(1, None)
                                            value_89 = value_88.get()
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = value_90.tag
                                            value_92 = value_91 == 4
                                            value_93 = value_92
                                            if value_92:
                                                value_94 = local_t2p_l15_c11a0aeb31_86.get()
                                                _stmt_stack[-1].append(value_94)
                                                if value_94 is None:
                                                    raise PortableFault(1, None)
                                                value_95 = value_94.get()
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
                                                _stmt_stack[-1].append(value_96)
                                                if value_96.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_97 = value_96._read(0)
                                                value_98 = value_97 == "matchMedia"
                                                value_93 = value_98
                                            if value_93:
                                                def value_99():
                                                    nonlocal local_t2p_l14_1e0578a88a_65
                                                    try:
                                                        value_100 = None
                                                        try:
                                                            value_102 = local_t2p_l15_c11a0aeb31_86.get()
                                                            if value_102 is None:
                                                                raise PortableFault(1, None)
                                                            value_103 = value_102.get()
                                                            value_101 = value_103
                                                        except PortableFault as value_104:
                                                            value_100 = value_104
                                                            value_101 = None
                                                        value_105 = local_t2p_l12_ce5cecb714_53.get()
                                                        if value_100 is not None:
                                                            raise value_100
                                                        value_101._cell(1).value = value_105
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_106 = None
                                                        try:
                                                            value_108 = local_t2p_l15_c11a0aeb31_86.get()
                                                            if value_108 is None:
                                                                raise PortableFault(1, None)
                                                            value_109 = value_108.get()
                                                            value_107 = value_109
                                                        except PortableFault as value_110:
                                                            value_106 = value_110
                                                            value_107 = None
                                                        if value_106 is not None:
                                                            raise value_106
                                                        value_107._cell(8).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_99()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_111 = local_t2p_l14_1e0578a88a_65
                                        value_112 = value_111 + 1.0
                                        local_t2p_l14_1e0578a88a_65 = value_112
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_113 = local_t2p_l11_3de17e38ad_25
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("MediaQueryList.prototype")
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell("media")
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell("get")
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l13_7c5e0b83ce_61
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                def value_120(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_121 = capture0.get()
                        value_122 = _Cell(value_121)
                        return value_120(value_122)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c), (state, capture0,))
                value_123 = _roots.keep(value_120(value_119))
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_114, value_115, value_116, value_117, value_124)
                _stmt_stack[-1].append(value_125)
            except (_Return, _Thrown) as _stmt_error:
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
                value_126 = local_t2p_l11_3de17e38ad_25
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("MediaQueryList.prototype")
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("matches")
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("get")
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l13_7c5e0b83ce_61
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                def value_133(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_134 = capture0.get()
                        value_135 = _Cell(value_134)
                        return value_133(value_135)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1), (state, capture0,))
                value_136 = _roots.keep(value_133(value_132))
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_127, value_128, value_129, value_130, value_137)
                _stmt_stack[-1].append(value_138)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l16_0ee134e0ea_138 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_140 = local_t2p_l16_0ee134e0ea_138
                            value_141 = value_140 < 2.0
                            value_142 = value_141
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_142:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l16_0ee134e0ea_138
                                value_144 = value_143 == 0.0
                                if value_144:
                                    value_145 = "addListener"
                                else:
                                    value_145 = "removeListener"
                                local_t2p_l17_abcbcd630c_145 = value_145
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_147 = local_t2p_l11_3de17e38ad_25
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = _Cell("MediaQueryList.prototype")
                                _stmt_stack[-1].append(value_149)
                                value_150 = local_t2p_l17_abcbcd630c_145
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell("value")
                                _stmt_stack[-1].append(value_152)
                                value_153 = local_t2p_l5_b0cb50bf84_0.get()
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = local_t2p_l13_7c5e0b83ce_61
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = local_t2p_l17_abcbcd630c_145
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                def value_159(capture0, capture1, capture2):
                                    def invoke(argument3, argument4):
                                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                    def clone():
                                        value_160 = capture0.get()
                                        value_161 = _Cell(value_160)
                                        value_162 = capture1.get()
                                        value_163 = _Cell(value_162)
                                        value_164 = capture2.get()
                                        value_165 = _Cell(value_164)
                                        return value_159(value_161, value_163, value_165)
                                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4), (state, capture0, capture1, capture2,))
                                value_166 = _roots.keep(value_159(value_154, value_156, value_158))
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_148, value_149, value_151, value_152, value_167)
                                _stmt_stack[-1].append(value_168)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_169 = local_t2p_l16_0ee134e0ea_138
                                value_170 = value_169 + 1.0
                                local_t2p_l16_0ee134e0ea_138 = value_170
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
                value_171 = local_t2p_l11_3de17e38ad_25
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("MediaQueryList.prototype")
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("onchange")
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("get")
                _stmt_stack[-1].append(value_175)
                value_176 = local_t2p_l13_7c5e0b83ce_61
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                def value_178(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_179 = capture0.get()
                        value_180 = _Cell(value_179)
                        return value_178(value_180)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6), (state, capture0,))
                value_181 = _roots.keep(value_178(value_177))
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_172, value_173, value_174, value_175, value_182)
                _stmt_stack[-1].append(value_183)
            except (_Return, _Thrown) as _stmt_error:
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
                value_184 = local_t2p_l11_3de17e38ad_25
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("MediaQueryList.prototype")
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell("onchange")
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell("set")
                _stmt_stack[-1].append(value_188)
                value_189 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = local_t2p_l13_7c5e0b83ce_61
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                def value_193(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_194 = capture0.get()
                        value_195 = _Cell(value_194)
                        value_196 = capture1.get()
                        value_197 = _Cell(value_196)
                        return value_193(value_195, value_197)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56), (state, capture0, capture1,))
                value_198 = _roots.keep(value_193(value_190, value_192))
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_185, value_186, value_187, value_188, value_199)
                _stmt_stack[-1].append(value_200)
            except (_Return, _Thrown) as _stmt_error:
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
                value_201 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_201)
                if value_201 is None:
                    raise PortableFault(1, None)
                value_202 = value_201.get()
                _stmt_stack[-1].append(value_202)
                value_203 = (value_202._fields[1].get() if value_202._addressed & (1 << 1) else value_202._fields[1])
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell("MediaQueryListEvent")
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(True)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_204, value_205, value_206)
                _stmt_stack[-1].append(value_207)
                local_t2p_l18_8601e4b9fd_207 = value_207
                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_207)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l19_4c1a73dcb3_208 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_210 = local_t2p_l19_4c1a73dcb3_208
                            value_211 = value_210 < 2.0
                            value_212 = value_211
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_212:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_213 = local_t2p_l19_4c1a73dcb3_208
                                value_214 = value_213 == 0.0
                                if value_214:
                                    value_215 = "media"
                                else:
                                    value_215 = "matches"
                                local_t2p_l20_414de710bd_215 = value_215
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_217 = local_t2p_l18_8601e4b9fd_207
                                value_218 = _Cell(value_217)
                                _stmt_stack[-1].append(value_218)
                                value_219 = _Cell("MediaQueryListEvent.prototype")
                                _stmt_stack[-1].append(value_219)
                                value_220 = local_t2p_l20_414de710bd_215
                                value_221 = _Cell(value_220)
                                _stmt_stack[-1].append(value_221)
                                value_222 = _Cell("get")
                                _stmt_stack[-1].append(value_222)
                                value_223 = local_t2p_l5_b0cb50bf84_0.get()
                                _stmt_stack[-1].append(value_223)
                                value_224 = _Cell(value_223)
                                _stmt_stack[-1].append(value_224)
                                value_225 = local_t2p_l20_414de710bd_215
                                value_226 = _Cell(value_225)
                                _stmt_stack[-1].append(value_226)
                                def value_227(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_228 = capture0.get()
                                        value_229 = _Cell(value_228)
                                        value_230 = capture1.get()
                                        value_231 = _Cell(value_230)
                                        return value_227(value_229, value_231)
                                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806), (state, capture0, capture1,))
                                value_232 = _roots.keep(value_227(value_224, value_226))
                                value_233 = _Cell(value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_218, value_219, value_221, value_222, value_233)
                                _stmt_stack[-1].append(value_234)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_235 = local_t2p_l19_4c1a73dcb3_208
                                value_236 = value_235 + 1.0
                                local_t2p_l19_4c1a73dcb3_208 = value_236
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
                value_237 = local_t2p_l13_7c5e0b83ce_61
                _roots.operands[0].append(value_237)
                return value_237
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

def fn_t2p_rt_browser_media_ts_jsBrowserMediaSe_f31dcc7f03(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1) -> None:
    "Generated function: fn_t2p_rt_browser_media_ts_jsBrowserMediaSe_f31dcc7f03"
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l21_5df930dc86_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l22_ac72df1520_1.get()
                if value_3 is not None:
                    raise value_3
                value_4._cell(1).value = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98 = False
def fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98(state, local_t2p_l23_70c7383ef8_0) -> None:
    "Generated function: fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98"
    global _linked_fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98 = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l24_80c640f929_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l24_80c640f929_2)
                    value_5 = value_4
                local_t2p_l25_e68f9c066f_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = _Vector([], 0)
                        local_t2p_l26_3953cfda15_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l26_3953cfda15_7)
                    value_10 = value_9
                local_t2p_l27_bbe1d21ecf_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l28_fa5f01525c_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l28_fa5f01525c_11
                            value_14 = local_t2p_l23_70c7383ef8_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_13 < value_20
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = local_t2p_l23_70c7383ef8_0.get()
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l28_fa5f01525c_11
                                    value_28 = value_27
                                    if math.isnan(value_28):
                                        value_28 = 0
                                    elif math.isinf(value_28):
                                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                    else:
                                        value_28 = int(value_28)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    if value_29 < 0 or value_29 >= len(value_26.cells):
                                        raise PortableFault(1, None)
                                    value_30 = value_26.cells[value_29].get()
                                    local_t2p_l29_4c5d1997b2_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l23_70c7383ef8_0.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l29_4c5d1997b2_30.get()
                                    _stmt_stack[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = fn_t2p_rt_browser_media_ts_selected_1071____577fac4033(state, value_33, value_37)
                                    local_t2p_l30_f4b3324412_38 = value_38
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_40 = local_t2p_l29_4c5d1997b2_30.get()
                                    _stmt_stack[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
                                    value_43 = local_t2p_l30_f4b3324412_38
                                    value_44 = value_42 != value_43
                                    if value_44:
                                        def value_45():
                                            nonlocal local_t2p_l28_fa5f01525c_11, local_t2p_l30_f4b3324412_38
                                            try:
                                                value_46 = None
                                                try:
                                                    value_48 = local_t2p_l29_4c5d1997b2_30.get()
                                                    if value_48 is None:
                                                        raise PortableFault(1, None)
                                                    value_49 = value_48.get()
                                                    value_47 = value_49
                                                except PortableFault as value_50:
                                                    value_46 = value_50
                                                    value_47 = None
                                                value_51 = local_t2p_l30_f4b3324412_38
                                                if value_46 is not None:
                                                    raise value_46
                                                value_47._cell(3).value = value_51
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_52 = local_t2p_l25_e68f9c066f_5.get()
                                                _stmt_stack[-1].append(value_52)
                                                if value_52 is None:
                                                    raise PortableFault(1, None)
                                                value_53 = value_52.get()
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = local_t2p_l29_4c5d1997b2_30.get()
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = value_53.capacity
                                                try:
                                                    value_53.cells.append(_Cell(value_54))
                                                    value_56 = len(value_53.cells)
                                                    value_53.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                                                    if value_53.capacity != value_55:
                                                        value_53.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                            with _roots.heap.statement_context:
                                                value_57 = local_t2p_l27_bbe1d21ecf_10.get()
                                                _stmt_stack[-1].append(value_57)
                                                if value_57 is None:
                                                    raise PortableFault(1, None)
                                                value_58 = value_57.get()
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = local_t2p_l30_f4b3324412_38
                                                value_60 = value_58.capacity
                                                try:
                                                    value_58.cells.append(_Cell(value_59))
                                                    value_61 = len(value_58.cells)
                                                    value_58.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                                                    if value_58.capacity != value_60:
                                                        value_58.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_45()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_62 = local_t2p_l28_fa5f01525c_11
                                value_63 = value_62 + 1.0
                                local_t2p_l28_fa5f01525c_11 = value_63
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l31_c45a39a612_63 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_65 = local_t2p_l31_c45a39a612_63
                            value_66 = local_t2p_l25_e68f9c066f_5.get()
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            value_68 = len(value_67.cells)
                            value_69 = int(value_68) & ((1 << 64) - 1)
                            value_70 = float(value_69)
                            value_71 = value_65 < value_70
                            value_72 = value_71
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_72:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_73 = local_t2p_l25_e68f9c066f_5.get()
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    value_75 = local_t2p_l31_c45a39a612_63
                                    value_76 = value_75
                                    if math.isnan(value_76):
                                        value_76 = 0
                                    elif math.isinf(value_76):
                                        value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                    else:
                                        value_76 = int(value_76)
                                    value_77 = int(value_76) & ((1 << 64) - 1)
                                    if value_77 < 0 or value_77 >= len(value_74.cells):
                                        raise PortableFault(1, None)
                                    value_78 = value_74.cells[value_77].get()
                                    local_t2p_l32_adacdc6612_78 = value_78
                                    _roots.scopes[-1].append(local_t2p_l32_adacdc6612_78)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l23_70c7383ef8_0.get()
                                    _stmt_stack[-1].append(value_80)
                                    if value_80 is None:
                                        raise PortableFault(1, None)
                                    value_81 = value_80.get()
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell("MediaQueryListEvent")
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell("change")
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(False)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(False)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(False)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(True)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_83, value_84, value_85, value_86, value_87, value_88, value_89)
                                    _stmt_stack[-1].append(value_90)
                                    local_t2p_l33_2273933e52_90 = value_90
                                    _roots.scopes[-1].append(local_t2p_l33_2273933e52_90)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_92 = None
                                    try:
                                        value_94 = local_t2p_l33_2273933e52_90
                                        if value_94 is None:
                                            raise PortableFault(1, None)
                                        value_95 = value_94.get()
                                        value_93 = value_95
                                    except PortableFault as value_96:
                                        value_92 = value_96
                                        value_93 = None
                                    if value_92 is not None:
                                        raise value_92
                                    value_93._cell(19).value = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_97 = None
                                    try:
                                        value_99 = local_t2p_l33_2273933e52_90
                                        if value_99 is None:
                                            raise PortableFault(1, None)
                                        value_100 = value_99.get()
                                        value_98 = value_100
                                    except PortableFault as value_101:
                                        value_97 = value_101
                                        value_98 = None
                                    value_102 = local_t2p_l32_adacdc6612_78
                                    if value_102 is None:
                                        raise PortableFault(1, None)
                                    value_103 = value_102.get()
                                    value_104 = (value_103._fields[2].get() if value_103._addressed & (1 << 2) else value_103._fields[2])
                                    if value_104 is None:
                                        raise PortableFault(1, None)
                                    value_105 = value_104.get()
                                    value_106 = (value_105._fields[0].get() if value_105._addressed & (1 << 0) else value_105._fields[0])
                                    if value_97 is not None:
                                        raise value_97
                                    value_98._cell(17).value = value_106
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_107 = None
                                    try:
                                        value_109 = local_t2p_l33_2273933e52_90
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109.get()
                                        value_108 = value_110
                                    except PortableFault as value_111:
                                        value_107 = value_111
                                        value_108 = None
                                    value_112 = local_t2p_l27_bbe1d21ecf_10.get()
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112.get()
                                    value_114 = local_t2p_l31_c45a39a612_63
                                    value_115 = value_114
                                    if math.isnan(value_115):
                                        value_115 = 0
                                    elif math.isinf(value_115):
                                        value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                                    else:
                                        value_115 = int(value_115)
                                    value_116 = int(value_115) & ((1 << 64) - 1)
                                    if value_116 < 0 or value_116 >= len(value_113.cells):
                                        raise PortableFault(1, None)
                                    value_117 = value_113.cells[value_116].get()
                                    if value_107 is not None:
                                        raise value_107
                                    value_108._cell(18).value = value_117
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_118 = local_t2p_l23_70c7383ef8_0.get()
                                    _stmt_stack[-1].append(value_118)
                                    if value_118 is None:
                                        raise PortableFault(1, None)
                                    value_119 = value_118.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = (value_119._fields[0].get() if value_119._addressed & (1 << 0) else value_119._fields[0])
                                    _stmt_stack[-1].append(value_120)
                                    if value_120 is None:
                                        raise PortableFault(1, None)
                                    value_121 = value_120.get()
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = (value_121._fields[6].get() if value_121._addressed & (1 << 6) else value_121._fields[6])
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = local_t2p_l32_adacdc6612_78
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l33_2273933e52_90
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    def value_127(capture0, capture1):
                                        def invoke():
                                            return fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16(state, capture0, capture1)
                                        def clone():
                                            value_128 = capture0.get()
                                            value_129 = _Cell(value_128)
                                            value_130 = capture1.get()
                                            value_131 = _Cell(value_130)
                                            return value_127(value_129, value_131)
                                        return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16), (state, capture0, capture1,))
                                    value_132 = _roots.keep(value_127(value_124, value_126))
                                    if value_122 is None:
                                        raise PortableFault(1, None)
                                    value_133 = value_122.invoke(value_132)
                                    _stmt_stack[-1].append(value_133)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_134 = local_t2p_l31_c45a39a612_63
                                value_135 = value_134 + 1.0
                                local_t2p_l31_c45a39a612_63 = value_135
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

def fn_t2p_rt_browser_media_ts_jsBrowserMediaRe_bdb79ba1fb(state, local_t2p_l34_ff37ecc8ca_0) -> None:
    "Generated function: fn_t2p_rt_browser_media_ts_jsBrowserMediaRe_bdb79ba1fb"
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l34_ff37ecc8ca_0.get()
                    _stmt_stack[-1].append(value_4)
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    _stmt_stack[-1].append(value_5)
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l35_b2aa569bbd_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l35_b2aa569bbd_7)
                    value_10 = value_9
                if value_2 is not None:
                    raise value_2
                value_3._cell(2).value = value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, local_t2p_l41_2e65edf862_5, local_t2p_l42_cf6373f4d7_6, local_t2p_l43_afdf41e8b9_7):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d, unit_232313f05355, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d4a918f8e741, unit_d79bc5f7d0bd, unit_e0e72d9f50fd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source import browser_media_query_31c6721ad2 as unit_e0e72d9f50fd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d = True
    with state._heap.frame(state, (local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, local_t2p_l41_2e65edf862_5, local_t2p_l42_cf6373f4d7_6, local_t2p_l43_afdf41e8b9_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l42_cf6373f4d7_6.get()
                _stmt_stack[-1].append(value_9)
                value_10 = value_9.tag
                value_11 = value_10 != 0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l42_cf6373f4d7_6.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = value_13.tag
                    value_15 = value_14 != 1
                    value_12 = value_15
                value_16 = value_12
                if value_12:
                    value_17 = local_t2p_l42_cf6373f4d7_6.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = local_t2p_l38_1ba6fabe56_2.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_18, value_20)
                    value_22 = not (value_21)
                    value_16 = value_22
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_23)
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
            _stmt_stack.append([])
            try:
                value_25 = _Cell("Window")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("matchMedia")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_25, value_26)
                local_t2p_l44_98e87f3811_27 = value_27
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l43_afdf41e8b9_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(1.0)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l44_98e87f3811_27
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_30, value_31, value_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l43_afdf41e8b9_7.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = 0.0
                if math.isnan(value_37):
                    value_37 = 0
                elif math.isinf(value_37):
                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                else:
                    value_37 = int(value_37)
                value_38 = int(value_37) & ((1 << 64) - 1)
                if value_38 < 0 or value_38 >= len(value_36.cells):
                    raise PortableFault(1, None)
                value_39 = value_36.cells[value_38].get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l44_98e87f3811_27
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_40, value_42)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_e0e72d9f50fd.fn_t2p_rt_browser_media_query_ts_jsBrowserP_1dcc9998b7(state, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l45_43479e4ff3_45 = value_45
                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l39_f5e4bdac94_3.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_48, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l46_1d7e83e9bb_53 = value_53
                _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_53)
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = local_t2p_l46_1d7e83e9bb_53
                value_56 = value_55.tag
                value_57 = value_56 == 7
                if value_57:
                    try:
                        value_58 = None
                        try:
                            value_60 = local_t2p_l46_1d7e83e9bb_53
                            if value_60.tag != 7:
                                raise PortableFault(1, None)
                            value_61 = value_60._read(0)
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_59 = value_62
                        except PortableFault as value_63:
                            value_58 = value_63
                            value_59 = None
                        if value_58 is not None:
                            raise value_58
                        value_59._cell(9).value = True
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
                value_64 = local_t2p_l36_817f2a98e4_0.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l46_1d7e83e9bb_53
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_65, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l47_e24738c294_68 = value_68
                _roots.scopes[-1].append(local_t2p_l47_e24738c294_68)
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l37_91a9f6584d_1.get()
                _stmt_stack[-1].append(value_70)
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                _stmt_stack[-1].append(value_71)
                value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                _stmt_stack[-1].append(value_72)
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l46_1d7e83e9bb_53
                        value_75 = local_t2p_l47_e24738c294_68
                        value_76 = local_t2p_l45_43479e4ff3_45
                        value_77 = local_t2p_l37_91a9f6584d_1.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l45_43479e4ff3_45
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = fn_t2p_rt_browser_media_ts_selected_1071____577fac4033(state, value_78, value_80)
                        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _roots.keep(Type_t2p_rt_browser_media_ts_QueryList_795____9a0820044e(value_74, value_75, value_76, value_81, value_82, value_83))
                        local_t2p_l48_6e13c3f6c3_84 = _roots.bind(_Cell(value_84))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_86 = _roots.keep(local_t2p_l48_6e13c3f6c3_84)
                    value_87 = value_86
                value_88 = value_73.capacity
                try:
                    value_73.cells.append(_Cell(value_87))
                    value_89 = len(value_73.cells)
                    value_73.capacity = value_88 if value_89 <= value_88 else max(value_89, max(1, value_88 * 2))
                    if value_73.capacity != value_88:
                        value_73.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l46_1d7e83e9bb_53
                _roots.operands[0].append(value_90)
                return value_90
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

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c = True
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
                value_8 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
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

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1 = True
    with state._heap.frame(state, (local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l52_4223434bf1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l52_4223434bf1_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l53_5fc9cb59f5_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_media_ts_selected_1071____577fac4033(state, value_5, value_13)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_15)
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

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, local_t2p_l58_6c79e4146d_3, local_t2p_l59_1390630493_4):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4, unit_232313f05355, unit_51fda80c043a, unit_6ae9d39a37b1, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4 = True
    with state._heap.frame(state, (local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, local_t2p_l58_6c79e4146d_3, local_t2p_l59_1390630493_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l56_3eec12e389_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l58_6c79e4146d_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = _Cell("MediaQueryList")
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l57_b6d032597d_2.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_11, value_13)
                local_t2p_l60_9f8a8b22eb_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l59_1390630493_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l60_9f8a8b22eb_14
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_17, value_18, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l59_1390630493_4.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = 0.0
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_25 < 0 or value_25 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_26 = value_23.cells[value_25].get()
                _stmt_stack[-1].append(value_26)
                value_27 = value_26.tag
                value_28 = value_27 != 7
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l59_1390630493_4.get()
                    _stmt_stack[-1].append(value_30)
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = 0.0
                    if math.isnan(value_32):
                        value_32 = 0
                    elif math.isinf(value_32):
                        value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                    else:
                        value_32 = int(value_32)
                    value_33 = int(value_32) & ((1 << 64) - 1)
                    if value_33 < 0 or value_33 >= len(value_31.cells):
                        raise PortableFault(1, None)
                    value_34 = value_31.cells[value_33].get()
                    _stmt_stack[-1].append(value_34)
                    value_35 = value_34.tag
                    value_36 = value_35 != 1
                    value_29 = value_36
                value_37 = value_29
                if value_29:
                    value_38 = local_t2p_l59_1390630493_4.get()
                    _stmt_stack[-1].append(value_38)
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
                    value_43 = value_42.tag
                    value_44 = value_43 != 0
                    value_37 = value_44
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l60_9f8a8b22eb_14
                        value_46 = value_45 + "parameter 1 is not of type 'Object'."
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_47)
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
                value_49 = local_t2p_l55_88de113ff7_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l58_6c79e4146d_3.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_53 = _Cell("change")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l59_1390630493_4.get()
                        _stmt_stack[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = 0.0
                        if math.isnan(value_58):
                            value_58 = 0
                        elif math.isinf(value_58):
                            value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                        else:
                            value_58 = int(value_58)
                        value_59 = int(value_58) & ((1 << 64) - 1)
                        if value_59 < 0 or value_59 >= len(value_57.cells):
                            raise PortableFault(1, None)
                        value_60 = value_57.cells[value_59].get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _roots.keep(_Vector([value_55, value_61], 2))
                        local_t2p_l61_2f58a2b6a6_62 = _roots.bind(_Cell(value_62))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = _roots.keep(local_t2p_l61_2f58a2b6a6_62)
                    value_65 = value_64
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l57_b6d032597d_2.get()
                value_68 = value_67 == "addListener"
                if value_68:
                    value_69 = "addEventListener"
                else:
                    value_69 = "removeEventListener"
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac(state, value_50, value_52, value_66, value_70)
                _stmt_stack[-1].append(value_71)
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6"
    with state._heap.frame(state, (local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l62_b3013a9588_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l63_db453540ac_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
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

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4, local_t2p_l70_df915044d4_5):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b = True
    with state._heap.frame(state, (local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4, local_t2p_l70_df915044d4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l66_5e235f308e_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l66_5e235f308e_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l70_df915044d4_5.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_10, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l71_410ee583b3_17 = value_17
                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l71_410ee583b3_17
                value_20 = value_19.tag
                value_21 = value_20 == 2
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l71_410ee583b3_17
                    if value_23.tag != 2:
                        raise PortableFault(1, None)
                    value_24 = value_23._read(0)
                    value_25 = not (value_24)
                    value_22 = value_25
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l65_f9c133897b_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l70_df915044d4_5.get()
                        _stmt_stack[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = 0.0
                        if math.isnan(value_30):
                            value_30 = 0
                        elif math.isinf(value_30):
                            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                        else:
                            value_30 = int(value_30)
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        if value_31 < 0 or value_31 >= len(value_29.cells):
                            raise PortableFault(1, None)
                        value_32 = value_29.cells[value_31].get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_27, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_35)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_b33da46ed721, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56 = True
    with state._heap.frame(state, (local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l73_0c46b7f83c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l74_dfd2936577_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l76_7abea40ec6_9 = value_9
                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l75_8904cfc5f1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l77_93acd82ba8_14 = value_14
                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l77_93acd82ba8_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_17)
                value_19 = not (value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = None
                        try:
                            value_22 = local_t2p_l76_7abea40ec6_9
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_21 = value_23
                        except PortableFault as value_24:
                            value_20 = value_24
                            value_21 = None
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_25)
                        if value_20 is not None:
                            raise value_20
                        value_21._cell(4).value = value_25
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = local_t2p_l76_7abea40ec6_9
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = (value_27._fields[5].get() if value_27._addressed & (1 << 5) else value_27._fields[5])
                        _stmt_stack[-1].append(value_28)
                        value_29 = value_28.tag
                        value_30 = value_29 != 0
                        if value_30:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l76_7abea40ec6_9
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell("change")
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l76_7abea40ec6_9
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(False)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_34, value_35, value_39, value_40)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_42 = None
                        try:
                            value_44 = local_t2p_l76_7abea40ec6_9
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            _stmt_stack[-1].append(value_45)
                            value_43 = value_45
                        except PortableFault as value_46:
                            value_42 = value_46
                            value_43 = None
                        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_47)
                        if value_42 is not None:
                            raise value_42
                        value_43._cell(5).value = value_47
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
                value_49 = None
                try:
                    value_51 = local_t2p_l76_7abea40ec6_9
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    value_50 = value_52
                except PortableFault as value_53:
                    value_49 = value_53
                    value_50 = None
                value_54 = local_t2p_l77_93acd82ba8_14
                if value_49 is not None:
                    raise value_49
                value_50._cell(4).value = value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l76_7abea40ec6_9
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _stmt_stack[-1].append(value_56)
                value_57 = (value_56._fields[5].get() if value_56._addressed & (1 << 5) else value_56._fields[5])
                _stmt_stack[-1].append(value_57)
                value_58 = value_57.tag
                value_59 = value_58 == 0
                if value_59:
                    _stmt_stack.append([])
                    try:
                        value_60 = None
                        try:
                            value_62 = local_t2p_l76_7abea40ec6_9
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            _stmt_stack[-1].append(value_63)
                            value_61 = value_63
                        except PortableFault as value_64:
                            value_60 = value_64
                            value_61 = None
                        value_65 = _Cell("")
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(1.0)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("function () { [native code] }")
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(False)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(True)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l72_8a8b358134_0.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l76_7abea40ec6_9
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        def value_74(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_75 = capture0.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture1.get()
                                value_78 = _Cell(value_77)
                                return value_74(value_76, value_78)
                            return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b), (state, capture0, capture1,))
                        value_79 = _roots.keep(value_74(value_71, value_73))
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_65, value_66, value_67, value_68, value_69, value_80)
                        _stmt_stack[-1].append(value_81)
                        if value_60 is not None:
                            raise value_60
                        value_61._cell(5).value = value_81
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_82 = local_t2p_l76_7abea40ec6_9
                        if value_82 is None:
                            raise PortableFault(1, None)
                        value_83 = value_82.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = (value_83._fields[1].get() if value_83._addressed & (1 << 1) else value_83._fields[1])
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("change")
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l76_7abea40ec6_9
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = (value_88._fields[5].get() if value_88._addressed & (1 << 5) else value_88._fields[5])
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(False)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(False)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(False)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_85, value_86, value_90, value_91, value_92, value_93)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_95)
                _roots.operands[0].append(value_95)
                return value_95
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806, unit_232313f05355, unit_51fda80c043a, unit_6ae9d39a37b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806 = True
    with state._heap.frame(state, (local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l78_74f2c69a00_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l80_57d75c6e32_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l82_620cd159b2_9 = value_9
                _roots.scopes[-1].append(local_t2p_l82_620cd159b2_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l82_620cd159b2_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[19].get() if value_12._addressed & (1 << 19) else value_12._fields[19])
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_15)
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
                value_17 = local_t2p_l79_e582939d8a_1.get()
                value_18 = value_17 == "media"
                if value_18:
                    value_20 = local_t2p_l82_620cd159b2_9
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = (value_21._fields[17].get() if value_21._addressed & (1 << 17) else value_21._fields[17])
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_23)
                    _stmt_stack[-1].append(value_24)
                    value_19 = value_24
                else:
                    value_25 = local_t2p_l82_620cd159b2_9
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[18].get() if value_26._addressed & (1 << 18) else value_26._fields[18])
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_28)
                    _stmt_stack[-1].append(value_29)
                    value_19 = value_29
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16"
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16, unit_a3f5c78ce292, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16 = True
    with state._heap.frame(state, (local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l83_8862fa430a_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l84_b80febd6a6_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_6, value_8)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_10)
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
            return None
        except _Return as returned:
            return returned.value
