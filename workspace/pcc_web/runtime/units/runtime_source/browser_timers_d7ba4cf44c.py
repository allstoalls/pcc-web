# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_timers_ts_JsBrowserTimers_3ac6c6cfd5(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f74696d6572735f7473_s4a7342726f7773657254696d6572735f373434"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_context_ea7792a26f(self):
        return self._cell(1)

    @property
    def _slot_setTimeout_e5a1f71708(self):
        return self._cell(2)

    @property
    def _slot_clearTimeout_02b9f5e828(self):
        return self._cell(3)

    @property
    def _slot_setInterval_23a130e145(self):
        return self._cell(4)

    @property
    def _slot_clearInterval_39d06558de(self):
        return self._cell(5)

    @property
    def _slot_queueMicrotask_eceb10d024(self):
        return self._cell(6)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(7)

class Type_t2p_rt_browser_timers_ts_BrowserTimer_10_dbeee74492(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f74696d6572735f7473_s42726f7773657254696d65725f31303338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10]
        self._addressed = 0

    @property
    def _slot_id_a56145270c(self):
        return self._cell(0)

    @property
    def _slot_repeat_25e2b6b106(self):
        return self._cell(1)

    @property
    def _slot_timeout_f77d1bb58d(self):
        return self._cell(2)

    @property
    def _slot_queuedId_607c809661(self):
        return self._cell(3)

    @property
    def _slot_active_9687961165(self):
        return self._cell(4)

    @property
    def _slot_nesting_24eafe82e3(self):
        return self._cell(5)

    @property
    def _slot_period_514cb13f60(self):
        return self._cell(6)

    @property
    def _slot_deadline_dfc8aeb398(self):
        return self._cell(7)

    @property
    def _slot_handler_3128389bb1(self):
        return self._cell(8)

    @property
    def _slot_args_090772cf40(self):
        return self._cell(9)

    @property
    def _slot_dispatch_db8d1b6d64(self):
        return self._cell(10)

class Type_t2p_rt_browser_timers_ts_BrowserMicrotas_1fd3c3802b(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f74696d6572735f7473_s42726f777365724d6963726f7461736b5f31323835"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_handler_3128389bb1(self):
        return self._cell(0)

def fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, local_t2p_l0_f2d30b3280_0) -> str:
    "Generated function: fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l0_f2d30b3280_0.get()
            value_3 = "Failed to execute '" + value_2
            value_4 = value_3 + "' on 'Window': "
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l0_f2d30b3280_0, _leaf_result))

_linked_fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391 = False
def fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391"
    global _linked_fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391, unit_232313f05355, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2_2f5406a576_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3_4724bf89c3_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_9)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitiveContext_1252_bf62cd51e2(state, value_5, value_7, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l4_683efe3e44_12 = value_12
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l4_683efe3e44_12
                value_15 = value_14.tag
                value_16 = value_15 == 6
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l3_4724bf89c3_2.get()
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_18)
                        value_20 = local_t2p_l2_2f5406a576_1.get()
                        value_21 = value_20 == "string"
                        if value_21:
                            value_22 = "Cannot convert a Symbol value to a string"
                        else:
                            value_22 = "Cannot convert a Symbol value to a number"
                        value_23 = value_19 + value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        _roots.operands[0].append(value_25)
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
                value_26 = local_t2p_l4_683efe3e44_12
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

_linked_fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569 = False
def fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569"
    global _linked_fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569 = True
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l5_b0cb50bf84_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 != 1
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l5_b0cb50bf84_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l6_67104717c4_1.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_12, value_14)
                    value_16 = not (value_15)
                    value_10 = value_16
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_17)
                        _stmt_stack[-1].append(value_18)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895 = False
def fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895"
    global _linked_fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895 = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7_cf2c831fd4_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l8_73d7c64049_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7_cf2c831fd4_0.get()
                value_9 = "function " + value_8
                value_10 = value_9 + "() { [native code] }"
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9_48b1474cb7_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_f0a43e1124(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = value_17.clone() if value_17 is not None else None
                        value_19 = _Cell(value_18)
                        return value_16(value_19)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_f0a43e1124, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_f0a43e1124), (state, capture0,))
                value_20 = _roots.keep(value_16(value_15))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_5, value_7, value_11, value_12, value_13, value_21)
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

_linked_fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760 = False
def fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1):
    "Generated function: fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760"
    global _linked_fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760, unit_84ec445782d0, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760 = True
    with state._heap.frame(state, (local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: browser timer binding requires its source host realm identity")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_6)
                        _stmt_stack[-1].append(value_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l12_ce5cecb714_7 = _roots.bind(_Cell(0.0))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l13_7c5e0b83ce_8 = _roots.bind(_Cell(1.0))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l14_1e0578a88a_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l14_1e0578a88a_10)
                    value_13 = value_12
                local_t2p_l15_c11a0aeb31_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = _Vector([], 0)
                        local_t2p_l16_0ee134e0ea_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l16_0ee134e0ea_15)
                    value_18 = value_17
                local_t2p_l17_abcbcd630c_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l11_3de17e38ad_1.get()
                local_t2p_l18_8601e4b9fd_20 = _roots.bind(_Cell(value_20))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        def value_22():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75(state, _Cell(argument0))
                            def clone():
                                return value_22()
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75), (state, ))
                        value_23 = _roots.keep(value_22())
                        value_24 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(value_23))
                        local_t2p_l19_4c1a73dcb3_24 = _roots.bind(_Cell(value_24))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l19_4c1a73dcb3_24)
                    value_27 = value_26
                local_t2p_l20_414de710bd_27 = value_27
                _roots.scopes[-1].append(local_t2p_l20_414de710bd_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _roots.keep(local_t2p_l18_8601e4b9fd_20)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l20_414de710bd_27
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _Cell(value_38)
                        return value_35(value_37, value_39)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1), (state, capture0, capture1,))
                value_40 = _roots.keep(value_35(value_32, value_34))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                def value_42():
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c(state)
                    def clone():
                        return value_42()
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c), (state, ))
                value_43 = _roots.keep(value_42())
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _roots.keep(local_t2p_l12_ce5cecb714_7)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0):
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166(state, capture0)
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        return value_47(value_49)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166), (state, capture0,))
                value_50 = _roots.keep(value_47(value_46))
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerScopedOwner_7058aa7368(state, value_30, value_41, value_44, value_51)
                _stmt_stack[-1].append(value_52)
                local_t2p_l21_5df930dc86_52 = value_52
                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = _roots.keep(local_t2p_l15_c11a0aeb31_13)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                def value_56(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817(state, capture0, _Cell(argument1))
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _Cell(value_57)
                        return value_56(value_58)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817), (state, capture0,))
                value_59 = _roots.keep(value_56(value_55))
                local_t2p_l22_ac72df1520_59 = value_59
                _roots.scopes[-1].append(local_t2p_l22_ac72df1520_59)
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = _roots.keep(local_t2p_l15_c11a0aeb31_13)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b(state, capture0, _Cell(argument1))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        return value_63(value_65)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b), (state, capture0,))
                value_66 = _roots.keep(value_63(value_62))
                local_t2p_l23_70c7383ef8_66 = value_66
                _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_66)
            except (_Return, _Thrown) as _stmt_error:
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
                value_68 = _roots.keep(local_t2p_l13_7c5e0b83ce_8)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l23_70c7383ef8_66
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331(state, capture0, capture1)
                    def clone():
                        value_73 = capture0.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture1.get()
                        value_76 = value_75.clone() if value_75 is not None else None
                        value_77 = _Cell(value_76)
                        return value_72(value_74, value_77)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331), (state, capture0, capture1,))
                value_78 = _roots.keep(value_72(value_69, value_71))
                local_t2p_l24_80c640f929_78 = value_78
                _roots.scopes[-1].append(local_t2p_l24_80c640f929_78)
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _roots.keep(local_t2p_l12_ce5cecb714_7)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _roots.keep(local_t2p_l13_7c5e0b83ce_8)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _roots.keep(local_t2p_l15_c11a0aeb31_13)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l20_414de710bd_27
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l21_5df930dc86_52
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l22_ac72df1520_59
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l24_80c640f929_78
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                def value_96(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8, argument9, argument10, argument11):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8), _Cell(argument9), _Cell(argument10), _Cell(argument11))
                    def clone():
                        value_97 = capture0.get()
                        value_98 = _storage._copy_e18b50ad06c684(value_97, True)
                        value_99 = _Cell(value_98)
                        value_100 = capture1.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture2.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture3.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture4.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture5.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture6.get()
                        value_111 = value_110.clone() if value_110 is not None else None
                        value_112 = _Cell(value_111)
                        value_113 = capture7.get()
                        value_114 = value_113.clone() if value_113 is not None else None
                        value_115 = _Cell(value_114)
                        return value_96(value_99, value_101, value_103, value_105, value_107, value_109, value_112, value_115)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_116 = _roots.keep(value_96(value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95))
                local_t2p_l25_e68f9c066f_116 = value_116
                _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_116)
            except (_Return, _Thrown) as _stmt_error:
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
                value_118 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _roots.keep(local_t2p_l15_c11a0aeb31_13)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l21_5df930dc86_52
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l22_ac72df1520_59
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                def value_126(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_127 = capture0.get()
                        value_128 = _storage._copy_e18b50ad06c684(value_127, True)
                        value_129 = _Cell(value_128)
                        value_130 = capture1.get()
                        value_131 = _Cell(value_130)
                        value_132 = capture2.get()
                        value_133 = _Cell(value_132)
                        value_134 = capture3.get()
                        value_135 = value_134.clone() if value_134 is not None else None
                        value_136 = _Cell(value_135)
                        return value_126(value_129, value_131, value_133, value_136)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91), (state, capture0, capture1, capture2, capture3,))
                value_137 = _roots.keep(value_126(value_119, value_121, value_123, value_125))
                local_t2p_l26_3953cfda15_137 = value_137
                _roots.scopes[-1].append(local_t2p_l26_3953cfda15_137)
            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_139 = local_t2p_l21_5df930dc86_52
                        value_140 = local_t2p_l20_414de710bd_27
                        value_141 = _Cell("setTimeout")
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(1.0)
                        _stmt_stack[-1].append(value_142)
                        value_143 = local_t2p_l25_e68f9c066f_116
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        def value_145(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_146 = capture0.get()
                                value_147 = value_146.clone() if value_146 is not None else None
                                value_148 = _Cell(value_147)
                                return value_145(value_148)
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2), (state, capture0,))
                        value_149 = _roots.keep(value_145(value_144))
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, value_141, value_142, value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("clearTimeout")
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(0.0)
                        _stmt_stack[-1].append(value_153)
                        value_154 = local_t2p_l26_3953cfda15_137
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        def value_156(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_157 = capture0.get()
                                value_158 = value_157.clone() if value_157 is not None else None
                                value_159 = _Cell(value_158)
                                return value_156(value_159)
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365), (state, capture0,))
                        value_160 = _roots.keep(value_156(value_155))
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, value_152, value_153, value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell("setInterval")
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(1.0)
                        _stmt_stack[-1].append(value_164)
                        value_165 = local_t2p_l25_e68f9c066f_116
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        def value_167(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_168 = capture0.get()
                                value_169 = value_168.clone() if value_168 is not None else None
                                value_170 = _Cell(value_169)
                                return value_167(value_170)
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb), (state, capture0,))
                        value_171 = _roots.keep(value_167(value_166))
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, value_163, value_164, value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell("clearInterval")
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell(0.0)
                        _stmt_stack[-1].append(value_175)
                        value_176 = local_t2p_l26_3953cfda15_137
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        def value_178(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_179 = capture0.get()
                                value_180 = value_179.clone() if value_179 is not None else None
                                value_181 = _Cell(value_180)
                                return value_178(value_181)
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82), (state, capture0,))
                        value_182 = _roots.keep(value_178(value_177))
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, value_174, value_175, value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell("queueMicrotask")
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(1.0)
                        _stmt_stack[-1].append(value_186)
                        value_187 = local_t2p_l10_bfb1783f2d_0.get()
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = _roots.keep(local_t2p_l17_abcbcd630c_18)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = _roots.keep(local_t2p_l18_8601e4b9fd_20)
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = local_t2p_l20_414de710bd_27
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = local_t2p_l21_5df930dc86_52
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        def value_197(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5, argument6):
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_198 = capture0.get()
                                value_199 = _storage._copy_e18b50ad06c684(value_198, True)
                                value_200 = _Cell(value_199)
                                value_201 = capture1.get()
                                value_202 = _Cell(value_201)
                                value_203 = capture2.get()
                                value_204 = _Cell(value_203)
                                value_205 = capture3.get()
                                value_206 = _Cell(value_205)
                                value_207 = capture4.get()
                                value_208 = _Cell(value_207)
                                return value_197(value_200, value_202, value_204, value_206, value_208)
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_209 = _roots.keep(value_197(value_188, value_190, value_192, value_194, value_196))
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, value_185, value_186, value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = _roots.keep(local_t2p_l15_c11a0aeb31_13)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _roots.keep(local_t2p_l17_abcbcd630c_18)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _roots.keep(local_t2p_l18_8601e4b9fd_20)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = local_t2p_l20_414de710bd_27
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = local_t2p_l21_5df930dc86_52
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        def value_222(capture0, capture1, capture2, capture3, capture4):
                            def invoke():
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece(state, capture0, capture1, capture2, capture3, capture4)
                            def clone():
                                value_223 = capture0.get()
                                value_224 = _Cell(value_223)
                                value_225 = capture1.get()
                                value_226 = _Cell(value_225)
                                value_227 = capture2.get()
                                value_228 = _Cell(value_227)
                                value_229 = capture3.get()
                                value_230 = _Cell(value_229)
                                value_231 = capture4.get()
                                value_232 = _Cell(value_231)
                                return value_222(value_224, value_226, value_228, value_230, value_232)
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_233 = _roots.keep(value_222(value_213, value_215, value_217, value_219, value_221))
                        value_234 = _roots.keep(Type_t2p_rt_browser_timers_ts_JsBrowserTimers_3ac6c6cfd5(value_139, value_140, value_151, value_162, value_173, value_184, value_211, value_233))
                        local_t2p_l27_bbe1d21ecf_234 = _roots.bind(_Cell(value_234))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_236 = _roots.keep(local_t2p_l27_bbe1d21ecf_234)
                    value_237 = value_236
                _roots.operands[0].append(value_237)
                return value_237
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_timers_ts_jsBrowserTimers_dc248a899b(state, local_t2p_l28_fa5f01525c_0) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_jsBrowserTimers_dc248a899b"
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l28_fa5f01525c_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.invoke()
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_f0a43e1124(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3, local_t2p_l33_2273933e52_4):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_f0a43e1124"
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3, local_t2p_l33_2273933e52_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l29_4c5d1997b2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l32_adacdc6612_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l33_2273933e52_4.get()
                _stmt_stack[-1].append(value_8)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_7, value_8)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75(state, local_t2p_l34_ff37ecc8ca_0):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75"
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l34_ff37ecc8ca_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.invoke()
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90 = True
    with state._heap.frame(state, (local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l36_817f2a98e4_1.get()
                _stmt_stack[-1].append(value_5)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_6 = value_4.invoke(value_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1"
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l38_1ba6fabe56_1.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l39_f5e4bdac94_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90(state, capture0, capture1)
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        value_14 = capture1.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        return value_11(value_13, value_16)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90), (state, capture0, capture1,))
                value_17 = _roots.keep(value_11(value_8, value_10))
                if value_6 is None:
                    raise PortableFault(1, None)
                value_18 = value_6.invoke(value_17)
                _stmt_stack[-1].append(value_18)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c(state) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166(state, local_t2p_l40_8779ef86a9_0) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166"
    with state._heap.frame(state, (local_t2p_l40_8779ef86a9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l40_8779ef86a9_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_2.value = 0.0
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817 = True
    with state._heap.frame(state, (local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l42_cf6373f4d7_1.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                if value_3 is not None:
                    raise value_3
                value_4._cell(4).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Vector([], 0)
                        local_t2p_l43_afdf41e8b9_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l43_afdf41e8b9_8)
                    value_11 = value_10
                local_t2p_l44_98e87f3811_11 = value_11
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_11)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l45_43479e4ff3_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_14 = local_t2p_l45_43479e4ff3_12
                            value_15 = local_t2p_l41_2e65edf862_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_14 < value_20
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l41_2e65edf862_0.get()
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l45_43479e4ff3_12
                                value_27 = value_26
                                if math.isnan(value_27):
                                    value_27 = 0
                                elif math.isinf(value_27):
                                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                else:
                                    value_27 = int(value_27)
                                value_28 = int(value_27) & ((1 << 64) - 1)
                                if value_28 < 0 or value_28 >= len(value_25.cells):
                                    raise PortableFault(1, None)
                                value_29 = value_25.cells[value_28].get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l42_cf6373f4d7_1.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = _reference_identity(value_29) != _reference_identity(value_30)
                                if value_31:
                                    with _roots.heap.statement_context:
                                        value_32 = local_t2p_l44_98e87f3811_11
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l41_2e65edf862_0.get()
                                        _stmt_stack[-1].append(value_34)
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _stmt_stack[-1].append(value_35)
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = local_t2p_l45_43479e4ff3_12
                                        value_38 = value_37
                                        if math.isnan(value_38):
                                            value_38 = 0
                                        elif math.isinf(value_38):
                                            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                        else:
                                            value_38 = int(value_38)
                                        value_39 = int(value_38) & ((1 << 64) - 1)
                                        if value_39 < 0 or value_39 >= len(value_36.cells):
                                            raise PortableFault(1, None)
                                        value_40 = value_36.cells[value_39].get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = value_33.capacity
                                        try:
                                            value_33.cells.append(_Cell(value_40))
                                            value_42 = len(value_33.cells)
                                            value_33.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                                            if value_33.capacity != value_41:
                                                value_33.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                                value_43 = local_t2p_l45_43479e4ff3_12
                                value_44 = value_43 + 1.0
                                local_t2p_l45_43479e4ff3_12 = value_44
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
                value_45 = local_t2p_l41_2e65edf862_0.get()
                value_46 = local_t2p_l44_98e87f3811_11
                if value_45 is None:
                    raise PortableFault(1, None)
                value_45.value = value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = None
                try:
                    value_49 = local_t2p_l42_cf6373f4d7_1.get()
                    _stmt_stack[-1].append(value_49)
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49.get()
                    _stmt_stack[-1].append(value_50)
                    value_48 = value_50
                except PortableFault as value_51:
                    value_47 = value_51
                    value_48 = None
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_52)
                if value_47 is not None:
                    raise value_47
                value_48._cell(8).value = value_52
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = None
                try:
                    value_55 = local_t2p_l42_cf6373f4d7_1.get()
                    _stmt_stack[-1].append(value_55)
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    _stmt_stack[-1].append(value_56)
                    value_54 = value_56
                except PortableFault as value_57:
                    value_53 = value_57
                    value_54 = None
                with _roots.heap.scope_context:
                    try:
                        value_58 = _Vector([], 0)
                        local_t2p_l46_1d7e83e9bb_58 = _roots.bind(_Cell(value_58))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = _roots.keep(local_t2p_l46_1d7e83e9bb_58)
                    value_61 = value_60
                if value_53 is not None:
                    raise value_53
                value_54._cell(9).value = value_61
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = None
                try:
                    value_64 = local_t2p_l42_cf6373f4d7_1.get()
                    _stmt_stack[-1].append(value_64)
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64.get()
                    _stmt_stack[-1].append(value_65)
                    value_63 = value_65
                except PortableFault as value_66:
                    value_62 = value_66
                    value_63 = None
                value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_67)
                if value_62 is not None:
                    raise value_62
                value_63._cell(10).value = value_67
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1) -> bool:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b"
    with state._heap.frame(state, (local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l49_dfa465f779_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l49_dfa465f779_2
                            value_5 = local_t2p_l47_e24738c294_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_4 < value_10
                            value_12 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_12:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l47_e24738c294_0.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l49_dfa465f779_2
                                value_17 = value_16
                                if math.isnan(value_17):
                                    value_17 = 0
                                elif math.isinf(value_17):
                                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                                else:
                                    value_17 = int(value_17)
                                value_18 = int(value_17) & ((1 << 64) - 1)
                                if value_18 < 0 or value_18 >= len(value_15.cells):
                                    raise PortableFault(1, None)
                                value_19 = value_15.cells[value_18].get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                                value_22 = local_t2p_l48_6e13c3f6c3_1.get()
                                value_23 = value_21 == value_22
                                if value_23:
                                    try:
                                        return True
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
                                value_24 = local_t2p_l49_dfa465f779_2
                                value_25 = value_24 + 1.0
                                local_t2p_l49_dfa465f779_2 = value_25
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
                return False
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

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1) -> float:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331 = True
    with state._heap.frame(state, (local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l50_a93244f920_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                local_t2p_l52_4223434bf1_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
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
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_6:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l51_495981ac44_1.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = local_t2p_l52_4223434bf1_4
                                if value_7 is None:
                                    raise PortableFault(1, None)
                                value_9 = value_7.invoke(value_8)
                                value_10 = not (value_9)
                                if value_10:
                                    try:
                                        value_11 = local_t2p_l52_4223434bf1_4
                                        return value_11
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
                                value_12 = local_t2p_l52_4223434bf1_4
                                value_13 = value_12 == 2147483647.0
                                if value_13:
                                    value_14 = 1.0
                                else:
                                    value_15 = local_t2p_l52_4223434bf1_4
                                    value_16 = value_15 + 1.0
                                    value_14 = value_16
                                local_t2p_l52_4223434bf1_4 = value_14
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_17 = local_t2p_l52_4223434bf1_4
                                value_18 = local_t2p_l50_a93244f920_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                value_20 = value_17 == value_19
                                if value_20:
                                    with _roots.heap.statement_context:
                                        value_21 = _Cell("t2p: browser timer handle domain is exhausted")
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_21)
                                        _stmt_stack[-1].append(value_22)
                                    try:
                                        return 0.0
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l54_0591951947_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l53_5fc9cb59f5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l55_88de113ff7_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_5, value_7, value_9)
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

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, local_t2p_l60_9f8a8b22eb_4, local_t2p_l61_2f58a2b6a6_5, local_t2p_l62_b3013a9588_6):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f, unit_84ec445782d0, unit_8e554d95005e, unit_978244ecfe9e, unit_a78072f8293c
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_timer_phase_871e53ae17 as unit_a78072f8293c
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, local_t2p_l60_9f8a8b22eb_4, local_t2p_l61_2f58a2b6a6_5, local_t2p_l62_b3013a9588_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l60_9f8a8b22eb_4.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
                value_11 = not (value_10)
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l58_6c79e4146d_2.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                    value_12 = value_15
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
                value_17 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l60_9f8a8b22eb_4.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_17.value = value_20
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l60_9f8a8b22eb_4.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = (value_22._fields[8].get() if value_22._addressed & (1 << 8) else value_22._fields[8])
                local_t2p_l63_db453540ac_23 = value_23
                _roots.scopes[-1].append(local_t2p_l63_db453540ac_23)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = local_t2p_l60_9f8a8b22eb_4.get()
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[9].get() if value_26._addressed & (1 << 9) else value_26._fields[9])
                local_t2p_l64_adcd6ff785_27 = value_27
                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_27)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l60_9f8a8b22eb_4.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                if value_31:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l60_9f8a8b22eb_4.get()
                            _stmt_stack[-1].append(value_32)
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l56_3eec12e389_0.get()
                            _stmt_stack[-1].append(value_36)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d(state, value_35, value_38)
                            local_t2p_l65_f9c133897b_39 = value_39
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_41 = local_t2p_l60_9f8a8b22eb_4.get()
                            _stmt_stack[-1].append(value_41)
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = (value_42._fields[7].get() if value_42._addressed & (1 << 7) else value_42._fields[7])
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l60_9f8a8b22eb_4.get()
                            _stmt_stack[-1].append(value_47)
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = (value_48._fields[6].get() if value_48._addressed & (1 << 6) else value_48._fields[6])
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l65_f9c133897b_39
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_a78072f8293c.fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de(state, value_44, value_46, value_50, value_52)
                            _stmt_stack[-1].append(value_53)
                            local_t2p_l66_5e235f308e_53 = value_53
                            _roots.scopes[-1].append(local_t2p_l66_5e235f308e_53)
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_57 = local_t2p_l60_9f8a8b22eb_4.get()
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                value_56 = value_58
                            except PortableFault as value_59:
                                value_55 = value_59
                                value_56 = None
                            value_60 = local_t2p_l65_f9c133897b_39
                            if value_55 is not None:
                                raise value_55
                            value_56._cell(6).value = value_60
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_61 = None
                            try:
                                value_63 = local_t2p_l60_9f8a8b22eb_4.get()
                                if value_63 is None:
                                    raise PortableFault(1, None)
                                value_64 = value_63.get()
                                value_62 = value_64
                            except PortableFault as value_65:
                                value_61 = value_65
                                value_62 = None
                            value_66 = local_t2p_l66_5e235f308e_53
                            if value_61 is not None:
                                raise value_61
                            value_62._cell(7).value = value_66
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_67 = None
                            try:
                                value_69 = local_t2p_l60_9f8a8b22eb_4.get()
                                _stmt_stack[-1].append(value_69)
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                _stmt_stack[-1].append(value_70)
                                value_68 = value_70
                            except PortableFault as value_71:
                                value_67 = value_71
                                value_68 = None
                            value_72 = local_t2p_l56_3eec12e389_0.get()
                            _stmt_stack[-1].append(value_72)
                            if value_72 is None:
                                raise PortableFault(1, None)
                            value_73 = value_72.get()
                            value_74 = value_73 + 1.0
                            if value_67 is not None:
                                raise value_67
                            value_68._cell(5).value = value_74
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_75 = None
                            try:
                                value_77 = local_t2p_l60_9f8a8b22eb_4.get()
                                _stmt_stack[-1].append(value_77)
                                if value_77 is None:
                                    raise PortableFault(1, None)
                                value_78 = value_77.get()
                                _stmt_stack[-1].append(value_78)
                                value_76 = value_78
                            except PortableFault as value_79:
                                value_75 = value_79
                                value_76 = None
                            value_80 = local_t2p_l58_6c79e4146d_2.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l60_9f8a8b22eb_4.get()
                            _stmt_stack[-1].append(value_82)
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = (value_83._fields[10].get() if value_83._addressed & (1 << 10) else value_83._fields[10])
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = local_t2p_l66_5e235f308e_53
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            with _roots.heap.scope_context:
                                try:
                                    value_88 = _Vector([], 0)
                                    local_t2p_l67_c324e1f797_88 = _roots.bind(_Cell(value_88))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_90 = _roots.keep(local_t2p_l67_c324e1f797_88)
                                value_91 = value_90
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8(state, value_81, value_85, value_87, value_92)
                            if value_75 is not None:
                                raise value_75
                            value_76._cell(3).value = value_93
                        except (_Return, _Thrown) as _stmt_error:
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
                        value_94 = local_t2p_l59_1390630493_3.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l60_9f8a8b22eb_4.get()
                        _stmt_stack[-1].append(value_95)
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_96 = value_94.invoke(value_95)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_97 = local_t2p_l57_b6d032597d_1.get()
                _stmt_stack[-1].append(value_97)
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97.get()
                _stmt_stack[-1].append(value_98)
                value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                _stmt_stack[-1].append(value_99)
                value_100 = local_t2p_l61_2f58a2b6a6_5.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l63_db453540ac_23
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l64_adcd6ff785_27
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                def value_106(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c(state, capture0, capture1, capture2)
                    def clone():
                        value_107 = capture0.get()
                        value_108 = _storage._copy_e18b50ad06c684(value_107, True)
                        value_109 = _Cell(value_108)
                        value_110 = capture1.get()
                        value_111 = _storage._copy_e18b50ad06c684(value_110, True)
                        value_112 = _Cell(value_111)
                        value_113 = capture2.get()
                        value_114 = _Cell(value_113)
                        return value_106(value_109, value_112, value_114)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c), (state, capture0, capture1, capture2,))
                value_115 = _roots.keep(value_106(value_101, value_103, value_105))
                if value_99 is None:
                    raise PortableFault(1, None)
                value_116 = value_99.invoke(value_115)
                _stmt_stack[-1].append(value_116)
                _roots.operands[0].append(value_116)
                return value_116
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, local_t2p_l72_8a8b358134_4, local_t2p_l73_0c46b7f83c_5, local_t2p_l74_dfd2936577_6, local_t2p_l75_8904cfc5f1_7, local_t2p_l76_7abea40ec6_8, local_t2p_l77_93acd82ba8_9, local_t2p_l78_74f2c69a00_10, local_t2p_l79_e582939d8a_11):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24, unit_232313f05355, unit_7b3fe7ddb961, unit_84ec445782d0, unit_8e554d95005e, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24 = True
    with state._heap.frame(state, (local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, local_t2p_l72_8a8b358134_4, local_t2p_l73_0c46b7f83c_5, local_t2p_l74_dfd2936577_6, local_t2p_l75_8904cfc5f1_7, local_t2p_l76_7abea40ec6_8, local_t2p_l77_93acd82ba8_9, local_t2p_l78_74f2c69a00_10, local_t2p_l79_e582939d8a_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l77_93acd82ba8_9.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l68_7c1e8a52bd_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569(state, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l78_74f2c69a00_10.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = len(value_19.cells)
                value_21 = int(value_20) & ((1 << 64) - 1)
                value_22 = float(value_21)
                value_23 = value_22 == 0.0
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l76_7abea40ec6_8.get()
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_25)
                        value_27 = value_26 + "1 argument required, but only 0 present."
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_28)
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
            try:
                value_30 = local_t2p_l78_74f2c69a00_10.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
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
                local_t2p_l80_57d75c6e32_34 = value_34
                _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_34)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l80_57d75c6e32_34
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_37)
                local_t2p_l81_ac80d6242e_38 = value_38
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l81_ac80d6242e_38
                value_41 = not (value_40)
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l80_57d75c6e32_34
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("string")
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l76_7abea40ec6_8.get()
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391(state, value_43, value_44, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_48)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l78_74f2c69a00_10.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(1.0)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("number")
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l76_7abea40ec6_8.get()
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391(state, value_54, value_55, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb(state, value_59)
                local_t2p_l82_620cd159b2_60 = value_60
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = local_t2p_l73_0c46b7f83c_5.get()
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                if value_64:
                    _stmt_stack.append([])
                    try:
                        value_65 = _Cell(0.0)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        _roots.operands[0].append(value_66)
                        return value_66
                    except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l81_ac80d6242e_38
                value_68 = not (value_67)
                if value_68:
                    _stmt_stack.append([])
                    try:
                        value_69 = _Cell("t2p: browser timer string handlers need runtime compilation and original document policy")
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_69)
                        _stmt_stack[-1].append(value_70)
                        _roots.operands[0].append(value_70)
                        return value_70
                    except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l82_620cd159b2_60
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l69_b7c6e616fa_1.get()
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d(state, value_72, value_75)
                local_t2p_l83_8862fa430a_76 = value_76
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l69_b7c6e616fa_1.get()
                _stmt_stack[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                value_80 = value_79 + 1.0
                local_t2p_l84_b80febd6a6_80 = value_80
            except (_Return, _Thrown) as _stmt_error:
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
                        value_82 = _Vector([], 0)
                        local_t2p_l85_d19e62c43f_82 = _roots.bind(_Cell(value_82))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l85_d19e62c43f_82)
                    value_85 = value_84
                local_t2p_l86_e42fdd540d_85 = value_85
                _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_85)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l87_b8501ed3b0_86 = 2.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_88 = local_t2p_l87_b8501ed3b0_86
                            value_89 = local_t2p_l78_74f2c69a00_10.get()
                            if value_89 is None:
                                raise PortableFault(1, None)
                            value_90 = value_89.get()
                            value_91 = len(value_90.cells)
                            value_92 = int(value_91) & ((1 << 64) - 1)
                            value_93 = float(value_92)
                            value_94 = value_88 < value_93
                            value_95 = value_94
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_95:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l86_e42fdd540d_85
                                if value_96 is None:
                                    raise PortableFault(1, None)
                                value_97 = value_96.get()
                                _stmt_stack[-1].append(value_97)
                                value_98 = local_t2p_l78_74f2c69a00_10.get()
                                _stmt_stack[-1].append(value_98)
                                if value_98 is None:
                                    raise PortableFault(1, None)
                                value_99 = value_98.get()
                                _stmt_stack[-1].append(value_99)
                                value_100 = local_t2p_l87_b8501ed3b0_86
                                value_101 = value_100
                                if math.isnan(value_101):
                                    value_101 = 0
                                elif math.isinf(value_101):
                                    value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                                else:
                                    value_101 = int(value_101)
                                value_102 = int(value_101) & ((1 << 64) - 1)
                                if value_102 < 0 or value_102 >= len(value_99.cells):
                                    raise PortableFault(1, None)
                                value_103 = value_99.cells[value_102].get()
                                _stmt_stack[-1].append(value_103)
                                value_104 = value_97.capacity
                                try:
                                    value_97.cells.append(_Cell(value_103))
                                    value_105 = len(value_97.cells)
                                    value_97.capacity = value_104 if value_105 <= value_104 else max(value_105, max(1, value_104 * 2))
                                    if value_97.capacity != value_104:
                                        value_97.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_106 = local_t2p_l87_b8501ed3b0_86
                                value_107 = value_106 + 1.0
                                local_t2p_l87_b8501ed3b0_86 = value_107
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
                value_108 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l83_8862fa430a_76
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539(state, value_109, value_111)
                _stmt_stack[-1].append(value_112)
                local_t2p_l88_53a4f681e3_112 = value_112
                _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_112)
            except (_Return, _Thrown) as _stmt_error:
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
                value_114 = local_t2p_l75_8904cfc5f1_7.get()
                _stmt_stack[-1].append(value_114)
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114.invoke()
                local_t2p_l89_8ab40717a2_115 = value_115
            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l89_8ab40717a2_115
                        value_118 = local_t2p_l79_e582939d8a_11.get()
                        value_119 = local_t2p_l82_620cd159b2_60
                        value_120 = local_t2p_l84_b80febd6a6_80
                        value_121 = local_t2p_l83_8862fa430a_76
                        value_122 = local_t2p_l88_53a4f681e3_112
                        value_123 = local_t2p_l80_57d75c6e32_34
                        value_124 = local_t2p_l86_e42fdd540d_85
                        value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _roots.keep(Type_t2p_rt_browser_timers_ts_BrowserTimer_10_dbeee74492(value_117, value_118, value_119, 0.0, True, value_120, value_121, value_122, value_123, value_124, value_125))
                        local_t2p_l90_7eadb0def4_126 = _roots.bind(_Cell(value_126))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_128 = _roots.keep(local_t2p_l90_7eadb0def4_126)
                    value_129 = value_128
                local_t2p_l91_73f9084c56_129 = value_129
                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_129)
            except (_Return, _Thrown) as _stmt_error:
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
                value_131 = None
                try:
                    value_133 = local_t2p_l91_73f9084c56_129
                    if value_133 is None:
                        raise PortableFault(1, None)
                    value_134 = value_133.get()
                    _stmt_stack[-1].append(value_134)
                    value_132 = value_134
                except PortableFault as value_135:
                    value_131 = value_135
                    value_132 = None
                value_136 = _Cell("")
                _stmt_stack[-1].append(value_136)
                value_137 = local_t2p_l69_b7c6e616fa_1.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l72_8a8b358134_4.get()
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = local_t2p_l73_0c46b7f83c_5.get()
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = local_t2p_l74_dfd2936577_6.get()
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l91_73f9084c56_129
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                def value_147(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_148 = capture0.get()
                        value_149 = _Cell(value_148)
                        value_150 = capture1.get()
                        value_151 = _Cell(value_150)
                        value_152 = capture2.get()
                        value_153 = _Cell(value_152)
                        value_154 = capture3.get()
                        value_155 = value_154.clone() if value_154 is not None else None
                        value_156 = _Cell(value_155)
                        value_157 = capture4.get()
                        value_158 = _Cell(value_157)
                        return value_147(value_149, value_151, value_153, value_156, value_158)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f), (state, capture0, capture1, capture2, capture3, capture4,))
                value_159 = _roots.keep(value_147(value_138, value_140, value_142, value_144, value_146))
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_136, value_160)
                _stmt_stack[-1].append(value_161)
                if value_131 is not None:
                    raise value_131
                value_132._cell(10).value = value_161
            except (_Return, _Thrown) as _stmt_error:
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
                value_162 = None
                try:
                    value_164 = local_t2p_l91_73f9084c56_129
                    if value_164 is None:
                        raise PortableFault(1, None)
                    value_165 = value_164.get()
                    _stmt_stack[-1].append(value_165)
                    value_163 = value_165
                except PortableFault as value_166:
                    value_162 = value_166
                    value_163 = None
                value_167 = local_t2p_l73_0c46b7f83c_5.get()
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = local_t2p_l91_73f9084c56_129
                if value_169 is None:
                    raise PortableFault(1, None)
                value_170 = value_169.get()
                _stmt_stack[-1].append(value_170)
                value_171 = (value_170._fields[10].get() if value_170._addressed & (1 << 10) else value_170._fields[10])
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = local_t2p_l88_53a4f681e3_112
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                with _roots.heap.scope_context:
                    try:
                        value_175 = _Vector([], 0)
                        local_t2p_l92_887e886a3b_175 = _roots.bind(_Cell(value_175))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_177 = _roots.keep(local_t2p_l92_887e886a3b_175)
                    value_178 = value_177
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8(state, value_168, value_172, value_174, value_179)
                if value_162 is not None:
                    raise value_162
                value_163._cell(3).value = value_180
            except (_Return, _Thrown) as _stmt_error:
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
                value_181 = local_t2p_l71_410ee583b3_3.get()
                _stmt_stack[-1].append(value_181)
                if value_181 is None:
                    raise PortableFault(1, None)
                value_182 = value_181.get()
                _stmt_stack[-1].append(value_182)
                if value_182 is None:
                    raise PortableFault(1, None)
                value_183 = value_182.get()
                _stmt_stack[-1].append(value_183)
                value_184 = local_t2p_l91_73f9084c56_129
                value_185 = value_183.capacity
                try:
                    value_183.cells.append(_Cell(value_184))
                    value_186 = len(value_183.cells)
                    value_183.capacity = value_185 if value_186 <= value_185 else max(value_186, max(1, value_185 * 2))
                    if value_183.capacity != value_185:
                        value_183.owner = object()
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
            _stmt_stack.append([])
            try:
                value_187 = local_t2p_l70_df915044d4_2.get()
                _stmt_stack[-1].append(value_187)
                value_188 = local_t2p_l89_8ab40717a2_115
                value_189 = value_188 == 2147483647.0
                if value_189:
                    value_190 = 1.0
                else:
                    value_191 = local_t2p_l89_8ab40717a2_115
                    value_192 = value_191 + 1.0
                    value_190 = value_192
                if value_187 is None:
                    raise PortableFault(1, None)
                value_187.value = value_190
            except (_Return, _Thrown) as _stmt_error:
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
                value_193 = local_t2p_l89_8ab40717a2_115
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_194)
                _stmt_stack[-1].append(value_195)
                _roots.operands[0].append(value_195)
                return value_195
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2, local_t2p_l96_15cb31a92e_3, local_t2p_l97_710aa6b62f_4, local_t2p_l98_fb80d8a83a_5, local_t2p_l99_92f082e013_6):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91, unit_84ec445782d0, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91 = True
    with state._heap.frame(state, (local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2, local_t2p_l96_15cb31a92e_3, local_t2p_l97_710aa6b62f_4, local_t2p_l98_fb80d8a83a_5, local_t2p_l99_92f082e013_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l98_fb80d8a83a_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l93_bae8f70828_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l99_92f082e013_6.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("number")
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l97_710aa6b62f_4.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391(state, value_17, value_18, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb(state, value_22)
                local_t2p_l100_b145b592de_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l101_11840e347f_24 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_26 = local_t2p_l101_11840e347f_24
                            value_27 = local_t2p_l94_457d2acd90_1.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_26 < value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l94_457d2acd90_1.get()
                                _stmt_stack[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l101_11840e347f_24
                                value_39 = value_38
                                if math.isnan(value_39):
                                    value_39 = 0
                                elif math.isinf(value_39):
                                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                else:
                                    value_39 = int(value_39)
                                value_40 = int(value_39) & ((1 << 64) - 1)
                                if value_40 < 0 or value_40 >= len(value_37.cells):
                                    raise PortableFault(1, None)
                                value_41 = value_37.cells[value_40].get()
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                                value_44 = local_t2p_l100_b145b592de_23
                                value_45 = value_43 == value_44
                                if value_45:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_46 = local_t2p_l94_457d2acd90_1.get()
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            if value_47 is None:
                                                raise PortableFault(1, None)
                                            value_48 = value_47.get()
                                            value_49 = local_t2p_l101_11840e347f_24
                                            value_50 = value_49
                                            if math.isnan(value_50):
                                                value_50 = 0
                                            elif math.isinf(value_50):
                                                value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                                            else:
                                                value_50 = int(value_50)
                                            value_51 = int(value_50) & ((1 << 64) - 1)
                                            if value_51 < 0 or value_51 >= len(value_48.cells):
                                                raise PortableFault(1, None)
                                            value_52 = value_48.cells[value_51].get()
                                            local_t2p_l102_cfdbf1cea5_52 = value_52
                                            _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_52)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_54 = local_t2p_l95_83189293b8_2.get()
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = _Cell(value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = local_t2p_l102_cfdbf1cea5_52
                                            if value_56 is None:
                                                raise PortableFault(1, None)
                                            value_57 = value_56.get()
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                                            value_59 = _Cell(value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerClear_7296__7d5e1eead4(state, value_55, value_59)
                                        with _roots.heap.statement_context:
                                            value_61 = local_t2p_l96_15cb31a92e_3.get()
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = local_t2p_l102_cfdbf1cea5_52
                                            if value_61 is None:
                                                raise PortableFault(1, None)
                                            value_63 = value_61.invoke(value_62)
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
                                value_64 = local_t2p_l101_11840e347f_24
                                value_65 = value_64 + 1.0
                                local_t2p_l101_11840e347f_24 = value_65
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
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_66)
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2"
    with state._heap.frame(state, (local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l103_c6600a5705_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l104_7e36effbcb_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l105_94afa48e74_2.get()
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke("setTimeout", value_5, value_6, False)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365"
    with state._heap.frame(state, (local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l106_ce297db04e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l107_4e12ac27c8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l108_d9cd7b3475_2.get()
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke("clearTimeout", value_5, value_6)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb"
    with state._heap.frame(state, (local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l109_9cb708f1bd_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l110_ea352cdc7a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l111_90fcc95819_2.get()
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke("setInterval", value_5, value_6, True)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82"
    with state._heap.frame(state, (local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l112_d2555c70f0_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l113_2af19f2002_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l114_c1b047f1d0_2.get()
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke("clearInterval", value_5, value_6)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7 = True
    with state._heap.frame(state, (local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_5 = local_t2p_l116_1b5eaeac14_1.get()
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell(value_5)
                            _stmt_stack[-1].append(value_6)
                            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            with _roots.heap.scope_context:
                                try:
                                    value_9 = _Vector([], 0)
                                    local_t2p_l117_eddef7ff3e_9 = _roots.bind(_Cell(value_9))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_11 = _roots.keep(local_t2p_l117_eddef7ff3e_9)
                                value_12 = value_11
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_6, value_8, value_13)
                            _stmt_stack[-1].append(value_14)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_4:
                        if value_4.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l118_0f6ac37989_14 = _roots.bind(_Cell(value_4.value))
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l115_7d3eede67d_0.get()
                                    _stmt_stack[-1].append(value_16)
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = local_t2p_l118_0f6ac37989_14.get()
                                    _stmt_stack[-1].append(value_18)
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_17.invoke(value_18)
                                except (_Return, _Thrown) as _stmt_error:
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
                            raise
                except BaseException as value_4:
                    value_3 = value_4
                if not isinstance(value_3, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_3):
                            pass
                    except BaseException as value_4:
                        value_3 = value_4
                if value_3 is not None:
                    raise value_3
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_20)
                raise _Return(value_20)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2, local_t2p_l122_6062ad4e09_3, local_t2p_l123_b768544202_4) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761 = True
    with state._heap.frame(state, (local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2, local_t2p_l122_6062ad4e09_3, local_t2p_l123_b768544202_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l123_b768544202_4.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                local_t2p_l124_90f030d837_8 = value_8
                _roots.scopes[-1].append(local_t2p_l124_90f030d837_8)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = None
                try:
                    value_12 = local_t2p_l123_b768544202_4.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_15)
                if value_10 is not None:
                    raise value_10
                value_11._cell(0).value = value_15
            except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = _Vector([], 0)
                        local_t2p_l125_dfc203f750_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l125_dfc203f750_16)
                    value_19 = value_18
                local_t2p_l126_a538c967b7_19 = value_19
                _roots.scopes[-1].append(local_t2p_l126_a538c967b7_19)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l127_ca7e0756c7_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l127_ca7e0756c7_20
                            value_23 = local_t2p_l119_ee62bc8e3f_0.get()
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = len(value_25.cells)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            value_28 = float(value_27)
                            value_29 = value_22 < value_28
                            value_30 = value_29
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_30:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l119_ee62bc8e3f_0.get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l127_ca7e0756c7_20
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
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l123_b768544202_4.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _reference_identity(value_37) != _reference_identity(value_38)
                                if value_39:
                                    with _roots.heap.statement_context:
                                        value_40 = local_t2p_l126_a538c967b7_19
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l119_ee62bc8e3f_0.get()
                                        _stmt_stack[-1].append(value_42)
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        _stmt_stack[-1].append(value_43)
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l127_ca7e0756c7_20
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
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = value_41.capacity
                                        try:
                                            value_41.cells.append(_Cell(value_48))
                                            value_50 = len(value_41.cells)
                                            value_41.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                                            if value_41.capacity != value_49:
                                                value_41.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                                value_51 = local_t2p_l127_ca7e0756c7_20
                                value_52 = value_51 + 1.0
                                local_t2p_l127_ca7e0756c7_20 = value_52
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
                value_53 = local_t2p_l119_ee62bc8e3f_0.get()
                value_54 = local_t2p_l126_a538c967b7_19
                if value_53 is None:
                    raise PortableFault(1, None)
                value_53.value = value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l122_6062ad4e09_3.get()
                _stmt_stack[-1].append(value_55)
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _stmt_stack[-1].append(value_56)
                value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                value_58 = value_57
                if not value_57:
                    value_59 = local_t2p_l124_90f030d837_8
                    value_60 = value_59.tag
                    value_61 = value_60 == 0
                    value_58 = value_61
                if value_58:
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
                value_62 = local_t2p_l121_e79894b9e9_2.get()
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l120_83e9545801_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l124_90f030d837_8
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                def value_69(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7(state, capture0, capture1)
                    def clone():
                        value_70 = capture0.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture1.get()
                        value_73 = _storage._copy_e18b50ad06c684(value_72, True)
                        value_74 = _Cell(value_73)
                        return value_69(value_71, value_74)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7), (state, capture0, capture1,))
                value_75 = _roots.keep(value_69(value_66, value_68))
                if value_64 is None:
                    raise PortableFault(1, None)
                value_76 = value_64.invoke(value_75)
                _stmt_stack[-1].append(value_76)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6(state, local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3, local_t2p_l132_5f21fb8a24_4, local_t2p_l133_93c8fd8dd5_5, local_t2p_l134_a802cd0be7_6):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6, unit_232313f05355, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6 = True
    with state._heap.frame(state, (local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3, local_t2p_l132_5f21fb8a24_4, local_t2p_l133_93c8fd8dd5_5, local_t2p_l134_a802cd0be7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l133_93c8fd8dd5_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l128_3a025aedb1_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l134_a802cd0be7_6.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = len(value_14.cells)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                value_18 = value_17 == 0.0
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("queueMicrotask")
                        _stmt_stack[-1].append(value_19)
                        value_20 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_19)
                        value_21 = value_20 + "1 argument required, but only 0 present."
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
                    except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l134_a802cd0be7_6.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                value_26 = 0.0
                if math.isnan(value_26):
                    value_26 = 0
                elif math.isinf(value_26):
                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                else:
                    value_26 = int(value_26)
                value_27 = int(value_26) & ((1 << 64) - 1)
                if value_27 < 0 or value_27 >= len(value_25.cells):
                    raise PortableFault(1, None)
                value_28 = value_25.cells[value_27].get()
                local_t2p_l135_096085a258_28 = value_28
                _roots.scopes[-1].append(local_t2p_l135_096085a258_28)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l135_096085a258_28
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_31)
                value_33 = not (value_32)
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = _Cell("queueMicrotask")
                        _stmt_stack[-1].append(value_34)
                        value_35 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_34)
                        value_36 = value_35 + "parameter 1 is not of type 'Function'."
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_37)
                        _stmt_stack[-1].append(value_38)
                        _roots.operands[0].append(value_38)
                        return value_38
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l132_5f21fb8a24_4.get()
                _stmt_stack[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _stmt_stack[-1].append(value_40)
                value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_42)
                        _roots.operands[0].append(value_42)
                        return value_42
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = local_t2p_l135_096085a258_28
                        value_44 = Type_t2p_rt_browser_timers_ts_BrowserMicrotas_1fd3c3802b(value_43)
                        local_t2p_l136_ae846fa7aa_44 = _roots.bind(_Cell(value_44))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l136_ae846fa7aa_44)
                    value_47 = value_46
                local_t2p_l137_81d478ef98_47 = value_47
                _roots.scopes[-1].append(local_t2p_l137_81d478ef98_47)
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l129_56603719a4_1.get()
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l137_81d478ef98_47
                value_53 = value_51.capacity
                try:
                    value_51.cells.append(_Cell(value_52))
                    value_54 = len(value_51.cells)
                    value_51.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                    if value_51.capacity != value_53:
                        value_51.owner = object()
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
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l129_56603719a4_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l130_57da4bd172_2.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l131_8161343142_3.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l132_5f21fb8a24_4.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l137_81d478ef98_47
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                def value_65(capture0, capture1, capture2, capture3, capture4):
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761(state, capture0, capture1, capture2, capture3, capture4)
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture1.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture2.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture3.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture4.get()
                        value_75 = _Cell(value_74)
                        return value_65(value_67, value_69, value_71, value_73, value_75)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761), (state, capture0, capture1, capture2, capture3, capture4,))
                value_76 = _roots.keep(value_65(value_56, value_58, value_60, value_62, value_64))
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsEnqueueJob_402290____06319bc7e7(state, value_77)
            except (_Return, _Thrown) as _stmt_error:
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
                value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad(state, local_t2p_l138_ca7e7b6362_0):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad = True
    with state._heap.frame(state, (local_t2p_l138_ca7e7b6362_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_3e9fd11bb6(state, local_t2p_l139_5521bc3a57_0) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_3e9fd11bb6"
    with state._heap.frame(state, (local_t2p_l139_5521bc3a57_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3, local_t2p_l144_afba9a0f90_4) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece, unit_84ec445782d0, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece = True
    with state._heap.frame(state, (local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3, local_t2p_l144_afba9a0f90_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l145_0cd52f4c23_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l145_0cd52f4c23_5
                            value_8 = local_t2p_l140_e536a2cffc_0.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_7 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_16 = local_t2p_l140_e536a2cffc_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l145_0cd52f4c23_5
                                    value_20 = value_19
                                    if math.isnan(value_20):
                                        value_20 = 0
                                    elif math.isinf(value_20):
                                        value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                    else:
                                        value_20 = int(value_20)
                                    value_21 = int(value_20) & ((1 << 64) - 1)
                                    if value_21 < 0 or value_21 >= len(value_18.cells):
                                        raise PortableFault(1, None)
                                    value_22 = value_18.cells[value_21].get()
                                    local_t2p_l146_e0c98ecf34_22 = value_22
                                    _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_22)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_24 = None
                                    try:
                                        value_26 = local_t2p_l146_e0c98ecf34_22
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_25 = value_27
                                    except PortableFault as value_28:
                                        value_24 = value_28
                                        value_25 = None
                                    if value_24 is not None:
                                        raise value_24
                                    value_25._cell(4).value = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = None
                                    try:
                                        value_31 = local_t2p_l146_e0c98ecf34_22
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_30 = value_32
                                    except PortableFault as value_33:
                                        value_29 = value_33
                                        value_30 = None
                                    value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_34)
                                    if value_29 is not None:
                                        raise value_29
                                    value_30._cell(8).value = value_34
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_35 = None
                                    try:
                                        value_37 = local_t2p_l146_e0c98ecf34_22
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _stmt_stack[-1].append(value_38)
                                        value_36 = value_38
                                    except PortableFault as value_39:
                                        value_35 = value_39
                                        value_36 = None
                                    with _roots.heap.scope_context:
                                        try:
                                            value_40 = _Vector([], 0)
                                            local_t2p_l147_f90dc91665_40 = _roots.bind(_Cell(value_40))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_42 = _roots.keep(local_t2p_l147_f90dc91665_40)
                                        value_43 = value_42
                                    if value_35 is not None:
                                        raise value_35
                                    value_36._cell(9).value = value_43
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_44 = None
                                    try:
                                        value_46 = local_t2p_l146_e0c98ecf34_22
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_45 = value_47
                                    except PortableFault as value_48:
                                        value_44 = value_48
                                        value_45 = None
                                    value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_49)
                                    if value_44 is not None:
                                        raise value_44
                                    value_45._cell(10).value = value_49
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_50 = local_t2p_l145_0cd52f4c23_5
                                value_51 = value_50 + 1.0
                                local_t2p_l145_0cd52f4c23_5 = value_51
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
                value_52 = local_t2p_l140_e536a2cffc_0.get()
                _stmt_stack[-1].append(value_52)
                with _roots.heap.scope_context:
                    try:
                        value_53 = _Vector([], 0)
                        local_t2p_l148_6d4368a803_53 = _roots.bind(_Cell(value_53))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l148_6d4368a803_53)
                    value_56 = value_55
                if value_52 is None:
                    raise PortableFault(1, None)
                value_52.value = value_56
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l149_a3697c3e83_56 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_58 = local_t2p_l149_a3697c3e83_56
                            value_59 = local_t2p_l141_870182163f_1.get()
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            value_62 = len(value_61.cells)
                            value_63 = int(value_62) & ((1 << 64) - 1)
                            value_64 = float(value_63)
                            value_65 = value_58 < value_64
                            value_66 = value_65
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_66:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_67 = None
                                try:
                                    value_69 = local_t2p_l141_870182163f_1.get()
                                    _stmt_stack[-1].append(value_69)
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _stmt_stack[-1].append(value_70)
                                    if value_70 is None:
                                        raise PortableFault(1, None)
                                    value_71 = value_70.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l149_a3697c3e83_56
                                    value_73 = value_72
                                    if math.isnan(value_73):
                                        value_73 = 0
                                    elif math.isinf(value_73):
                                        value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                    else:
                                        value_73 = int(value_73)
                                    value_74 = int(value_73) & ((1 << 64) - 1)
                                    if value_74 < 0 or value_74 >= len(value_71.cells):
                                        raise PortableFault(1, None)
                                    value_75 = value_71.cells[value_74].get()
                                    _stmt_stack[-1].append(value_75)
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    _stmt_stack[-1].append(value_76)
                                    value_68 = value_76
                                except PortableFault as value_77:
                                    value_67 = value_77
                                    value_68 = None
                                value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_78)
                                if value_67 is not None:
                                    raise value_67
                                value_68._cell(0).value = value_78
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_79 = local_t2p_l149_a3697c3e83_56
                                value_80 = value_79 + 1.0
                                local_t2p_l149_a3697c3e83_56 = value_80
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
                value_81 = local_t2p_l141_870182163f_1.get()
                _stmt_stack[-1].append(value_81)
                with _roots.heap.scope_context:
                    try:
                        value_82 = _Vector([], 0)
                        local_t2p_l150_e87f8ce08f_82 = _roots.bind(_Cell(value_82))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = _roots.keep(local_t2p_l150_e87f8ce08f_82)
                    value_85 = value_84
                if value_81 is None:
                    raise PortableFault(1, None)
                value_81.value = value_85
            except (_Return, _Thrown) as _stmt_error:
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
                value_86 = local_t2p_l144_afba9a0f90_4.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6(state, value_87)
            except (_Return, _Thrown) as _stmt_error:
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
                value_89 = None
                try:
                    value_91 = local_t2p_l143_6d81c35155_3.get()
                    _stmt_stack[-1].append(value_91)
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    _stmt_stack[-1].append(value_92)
                    value_90 = value_92
                except PortableFault as value_93:
                    value_89 = value_93
                    value_90 = None
                def value_94():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad(state, _Cell(argument0))
                    def clone():
                        return value_94()
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad), (state, ))
                value_95 = _roots.keep(value_94())
                if value_89 is not None:
                    raise value_89
                value_90._cell(0).value = value_95
            except (_Return, _Thrown) as _stmt_error:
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
                value_96 = local_t2p_l142_7614050236_2.get()
                _stmt_stack[-1].append(value_96)
                def value_97():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_3e9fd11bb6(state, _Cell(argument0))
                    def clone():
                        return value_97()
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_3e9fd11bb6, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_3e9fd11bb6), (state, ))
                value_98 = _roots.keep(value_97())
                if value_96 is None:
                    raise PortableFault(1, None)
                value_96.value = value_98
            except (_Return, _Thrown) as _stmt_error:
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
