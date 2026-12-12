# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_timers_ts_JsBrowserTimers_3ac6c6cfd5(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663734363936643635373237333566373437335f733461373334323732366637373733363537323534363936643635373237333566333733343334"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663734363936643635373237333566373437335f7334323732366637373733363537323534363936643635373235663331333033333338"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663734363936643635373237333566373437335f73343237323666373737333635373234643639363337323666373436313733366235663331333233383335"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_handler_3128389bb1(self):
        return self._cell(0)

def fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, local_t2p_l5547_dd159ccf0e_0) -> str:
    "Generated function: fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l5547_dd159ccf0e_0.get()
            value_3 = "Failed to execute '" + value_2
            value_4 = value_3 + "' on 'Window': "
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l5547_dd159ccf0e_0, _leaf_result))

_linked_fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391 = False
def fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391(state, local_t2p_l5548_375202633a_0, local_t2p_l5549_ce662886f6_1, local_t2p_l5550_ae43abeb25_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391"
    global _linked_fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391 = True
    with state._heap.frame(state, (local_t2p_l5548_375202633a_0, local_t2p_l5549_ce662886f6_1, local_t2p_l5550_ae43abeb25_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l5548_375202633a_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l5549_ce662886f6_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l5550_ae43abeb25_2.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_10)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToPrimitiveContext_9722_2113aa1ef3(state, value_6, value_8, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l5551_cd7f8793fd_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l5551_cd7f8793fd_13.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 == 5
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l5550_ae43abeb25_2.get()
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_19)
                        value_21 = local_t2p_l5549_ce662886f6_1.get()
                        value_22 = value_21 == "string"
                        if value_22:
                            value_23 = "Cannot convert a Symbol value to a string"
                        else:
                            value_23 = "Cannot convert a Symbol value to a number"
                        value_24 = value_20 + value_23
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_25)
                        _roots.operands[-1].append(value_26)
                        _roots.operands[0].append(value_26)
                        return value_26
                else:
                    pass
            try:
                value_27 = local_t2p_l5551_cd7f8793fd_13.get()
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[0].append(value_28)
                return value_28
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569 = False
def fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569(state, local_t2p_l5552_856def3f44_0, local_t2p_l5553_ae928763ee_1) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569"
    global _linked_fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569 = True
    with state._heap.frame(state, (local_t2p_l5552_856def3f44_0, local_t2p_l5553_ae928763ee_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l5552_856def3f44_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l5552_856def3f44_0.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 != 1
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l5552_856def3f44_0.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                    _roots.operands[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _roots.operands[-1].append(value_13)
                    value_14 = local_t2p_l5553_ae928763ee_1.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_13, value_16)
                    value_18 = _roots.keep(not (value_17))
                    value_10 = value_18
                if value_10:
                    with _roots.heap.statement_context:
                        value_19 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_19)
                        _roots.operands[-1].append(value_20)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895 = False
def fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, local_t2p_l5554_73616c6d0e_0, local_t2p_l5555_71204de886_1, local_t2p_l5556_4e4d08b0a8_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895"
    global _linked_fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895 = True
    with state._heap.frame(state, (local_t2p_l5554_73616c6d0e_0, local_t2p_l5555_71204de886_1, local_t2p_l5556_4e4d08b0a8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l5554_73616c6d0e_0.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l5555_71204de886_1.get()
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l5554_73616c6d0e_0.get()
                value_9 = "function " + value_8
                value_10 = value_9 + "() { [native code] }"
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(True)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l5556_4e4d08b0a8_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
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
                _roots.operands[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_5, value_7, value_11, value_12, value_13, value_21)
                _roots.operands[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760 = False
def fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760(state, local_t2p_l5557_82d2fe90bd_0, local_t2p_l5558_0b08288d38_1):
    "Generated function: fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760"
    global _linked_fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760, unit_73e301235121, unit_84ec445782d0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760 = True
    with state._heap.frame(state, (local_t2p_l5557_82d2fe90bd_0, local_t2p_l5558_0b08288d38_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l5557_82d2fe90bd_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: browser timer binding requires its source host realm identity")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                else:
                    pass
            try:
                local_t2p_l5559_20862c0365_7 = _roots.bind(_Cell(0.0))
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l5560_71c1c8b707_8 = _roots.bind(_Cell(1.0))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l5561_1b3cf8aa69_10 = _roots.bind(_Cell(value_10))
                    finally:
                        _roots.heap.poll()
                    value_12 = _roots.keep(local_t2p_l5561_1b3cf8aa69_10)
                    value_13 = _roots.keep(value_12)
                local_t2p_l5562_dc1dc8c75a_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l5563_8bfd7b2961_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l5563_8bfd7b2961_15)
                    value_18 = _roots.keep(value_17)
                local_t2p_l5564_e465025f9b_18 = _roots.bind(_Cell(value_18))
            try:
                value_20 = local_t2p_l5558_0b08288d38_1.get()
                local_t2p_l5565_e035041482_20 = _roots.bind(_Cell(value_20))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        def value_22():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75(state, _Cell(argument0))
                            def clone():
                                return value_22()
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75), (state, ))
                        value_23 = _roots.keep(value_22())
                        value_24 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_1448____12e397c61c(value_23))
                        local_t2p_l5566_ede7b839e1_24 = _roots.bind(_Cell(value_24))
                    value_26 = _roots.keep(local_t2p_l5566_ede7b839e1_24)
                    value_27 = _roots.keep(value_26)
                local_t2p_l5567_c776d644f0_27 = _roots.bind(_Cell(value_27))
            with _roots.heap.statement_context:
                value_29 = local_t2p_l5557_82d2fe90bd_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _roots.keep(local_t2p_l5565_e035041482_20)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l5567_c776d644f0_27.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                def value_36(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture1.get()
                        value_40 = _Cell(value_39)
                        return value_36(value_38, value_40)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1), (state, capture0, capture1,))
                value_41 = _roots.keep(value_36(value_33, value_35))
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43():
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c(state)
                    def clone():
                        return value_43()
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c), (state, ))
                value_44 = _roots.keep(value_43())
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _roots.keep(local_t2p_l5559_20862c0365_7)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48(capture0):
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166(state, capture0)
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        return value_48(value_50)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166), (state, capture0,))
                value_51 = _roots.keep(value_48(value_47))
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerScopedOwner_7058aa7368(state, value_31, value_42, value_45, value_52)
                _roots.operands[-1].append(value_53)
                local_t2p_l5568_ab9beed79d_53 = _roots.bind(_Cell(value_53))
            with _roots.heap.statement_context:
                value_55 = _roots.keep(local_t2p_l5562_dc1dc8c75a_13)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                def value_57(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817(state, capture0, _Cell(argument1))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _Cell(value_58)
                        return value_57(value_59)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817), (state, capture0,))
                value_60 = _roots.keep(value_57(value_56))
                local_t2p_l5569_3a6cd518e0_60 = _roots.bind(_Cell(value_60))
            with _roots.heap.statement_context:
                value_62 = _roots.keep(local_t2p_l5562_dc1dc8c75a_13)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                def value_64(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b(state, capture0, _Cell(argument1))
                    def clone():
                        value_65 = capture0.get()
                        value_66 = _Cell(value_65)
                        return value_64(value_66)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b), (state, capture0,))
                value_67 = _roots.keep(value_64(value_63))
                local_t2p_l5570_ad957108f7_67 = _roots.bind(_Cell(value_67))
            with _roots.heap.statement_context:
                value_69 = _roots.keep(local_t2p_l5560_71c1c8b707_8)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = local_t2p_l5570_ad957108f7_67.get()
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                def value_73(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331(state, capture0, capture1)
                    def clone():
                        value_74 = capture0.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture1.get()
                        value_77 = value_76.clone() if value_76 is not None else None
                        value_78 = _Cell(value_77)
                        return value_73(value_75, value_78)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331), (state, capture0, capture1,))
                value_79 = _roots.keep(value_73(value_70, value_72))
                local_t2p_l5571_5f7cb37e49_79 = _roots.bind(_Cell(value_79))
            with _roots.heap.statement_context:
                value_81 = local_t2p_l5557_82d2fe90bd_0.get()
                _roots.operands[-1].append(value_81)
                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = _roots.keep(local_t2p_l5559_20862c0365_7)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = _roots.keep(local_t2p_l5560_71c1c8b707_8)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = _roots.keep(local_t2p_l5562_dc1dc8c75a_13)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = local_t2p_l5567_c776d644f0_27.get()
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = local_t2p_l5568_ab9beed79d_53.get()
                _roots.operands[-1].append(value_92)
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = local_t2p_l5569_3a6cd518e0_60.get()
                _roots.operands[-1].append(value_94)
                value_95 = _Cell(value_94)
                _roots.operands[-1].append(value_95)
                value_96 = local_t2p_l5571_5f7cb37e49_79.get()
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                def value_98(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8, argument9, argument10, argument11):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8), _Cell(argument9), _Cell(argument10), _Cell(argument11))
                    def clone():
                        value_99 = capture0.get()
                        value_100 = _storage._copy_37f69ecb266d05(value_99, True)
                        value_101 = _Cell(value_100)
                        value_102 = capture1.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture2.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture3.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture4.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture5.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture6.get()
                        value_113 = value_112.clone() if value_112 is not None else None
                        value_114 = _Cell(value_113)
                        value_115 = capture7.get()
                        value_116 = value_115.clone() if value_115 is not None else None
                        value_117 = _Cell(value_116)
                        return value_98(value_101, value_103, value_105, value_107, value_109, value_111, value_114, value_117)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_118 = _roots.keep(value_98(value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97))
                local_t2p_l5572_7d2dcecd6c_118 = _roots.bind(_Cell(value_118))
            with _roots.heap.statement_context:
                value_120 = local_t2p_l5557_82d2fe90bd_0.get()
                _roots.operands[-1].append(value_120)
                value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                _roots.operands[-1].append(value_121)
                value_122 = _Cell(value_121)
                _roots.operands[-1].append(value_122)
                value_123 = _roots.keep(local_t2p_l5562_dc1dc8c75a_13)
                value_124 = _Cell(value_123)
                _roots.operands[-1].append(value_124)
                value_125 = local_t2p_l5568_ab9beed79d_53.get()
                _roots.operands[-1].append(value_125)
                value_126 = _Cell(value_125)
                _roots.operands[-1].append(value_126)
                value_127 = local_t2p_l5569_3a6cd518e0_60.get()
                _roots.operands[-1].append(value_127)
                value_128 = _Cell(value_127)
                _roots.operands[-1].append(value_128)
                def value_129(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_130 = capture0.get()
                        value_131 = _storage._copy_37f69ecb266d05(value_130, True)
                        value_132 = _Cell(value_131)
                        value_133 = capture1.get()
                        value_134 = _Cell(value_133)
                        value_135 = capture2.get()
                        value_136 = _Cell(value_135)
                        value_137 = capture3.get()
                        value_138 = value_137.clone() if value_137 is not None else None
                        value_139 = _Cell(value_138)
                        return value_129(value_132, value_134, value_136, value_139)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91), (state, capture0, capture1, capture2, capture3,))
                value_140 = _roots.keep(value_129(value_122, value_124, value_126, value_128))
                local_t2p_l5573_9d048a32de_140 = _roots.bind(_Cell(value_140))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_142 = local_t2p_l5568_ab9beed79d_53.get()
                        _roots.operands[-1].append(value_142)
                        value_143 = local_t2p_l5567_c776d644f0_27.get()
                        _roots.operands[-1].append(value_143)
                        value_144 = _Cell("setTimeout")
                        _roots.operands[-1].append(value_144)
                        value_145 = _Cell(1.0)
                        _roots.operands[-1].append(value_145)
                        value_146 = local_t2p_l5572_7d2dcecd6c_118.get()
                        _roots.operands[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _roots.operands[-1].append(value_147)
                        def value_148(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_149 = capture0.get()
                                value_150 = value_149.clone() if value_149 is not None else None
                                value_151 = _Cell(value_150)
                                return value_148(value_151)
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2), (state, capture0,))
                        value_152 = _roots.keep(value_148(value_147))
                        value_153 = _Cell(value_152)
                        _roots.operands[-1].append(value_153)
                        value_154 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, value_144, value_145, value_153)
                        _roots.operands[-1].append(value_154)
                        value_155 = _Cell("clearTimeout")
                        _roots.operands[-1].append(value_155)
                        value_156 = _Cell(0.0)
                        _roots.operands[-1].append(value_156)
                        value_157 = local_t2p_l5573_9d048a32de_140.get()
                        _roots.operands[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _roots.operands[-1].append(value_158)
                        def value_159(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_160 = capture0.get()
                                value_161 = value_160.clone() if value_160 is not None else None
                                value_162 = _Cell(value_161)
                                return value_159(value_162)
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365), (state, capture0,))
                        value_163 = _roots.keep(value_159(value_158))
                        value_164 = _Cell(value_163)
                        _roots.operands[-1].append(value_164)
                        value_165 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, value_155, value_156, value_164)
                        _roots.operands[-1].append(value_165)
                        value_166 = _Cell("setInterval")
                        _roots.operands[-1].append(value_166)
                        value_167 = _Cell(1.0)
                        _roots.operands[-1].append(value_167)
                        value_168 = local_t2p_l5572_7d2dcecd6c_118.get()
                        _roots.operands[-1].append(value_168)
                        value_169 = _Cell(value_168)
                        _roots.operands[-1].append(value_169)
                        def value_170(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_171 = capture0.get()
                                value_172 = value_171.clone() if value_171 is not None else None
                                value_173 = _Cell(value_172)
                                return value_170(value_173)
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb), (state, capture0,))
                        value_174 = _roots.keep(value_170(value_169))
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        value_176 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, value_166, value_167, value_175)
                        _roots.operands[-1].append(value_176)
                        value_177 = _Cell("clearInterval")
                        _roots.operands[-1].append(value_177)
                        value_178 = _Cell(0.0)
                        _roots.operands[-1].append(value_178)
                        value_179 = local_t2p_l5573_9d048a32de_140.get()
                        _roots.operands[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        def value_181(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_182 = capture0.get()
                                value_183 = value_182.clone() if value_182 is not None else None
                                value_184 = _Cell(value_183)
                                return value_181(value_184)
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82), (state, capture0,))
                        value_185 = _roots.keep(value_181(value_180))
                        value_186 = _Cell(value_185)
                        _roots.operands[-1].append(value_186)
                        value_187 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, value_177, value_178, value_186)
                        _roots.operands[-1].append(value_187)
                        value_188 = _Cell("queueMicrotask")
                        _roots.operands[-1].append(value_188)
                        value_189 = _Cell(1.0)
                        _roots.operands[-1].append(value_189)
                        value_190 = local_t2p_l5557_82d2fe90bd_0.get()
                        _roots.operands[-1].append(value_190)
                        value_191 = _storage._copy_37f69ecb266d05(value_190, False)
                        _roots.operands[-1].append(value_191)
                        value_192 = _Cell(value_191)
                        _roots.operands[-1].append(value_192)
                        value_193 = _roots.keep(local_t2p_l5564_e465025f9b_18)
                        value_194 = _Cell(value_193)
                        _roots.operands[-1].append(value_194)
                        value_195 = _roots.keep(local_t2p_l5565_e035041482_20)
                        value_196 = _Cell(value_195)
                        _roots.operands[-1].append(value_196)
                        value_197 = local_t2p_l5567_c776d644f0_27.get()
                        _roots.operands[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _roots.operands[-1].append(value_198)
                        value_199 = local_t2p_l5568_ab9beed79d_53.get()
                        _roots.operands[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        def value_201(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5, argument6):
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                            def clone():
                                value_202 = capture0.get()
                                value_203 = _storage._copy_37f69ecb266d05(value_202, True)
                                value_204 = _Cell(value_203)
                                value_205 = capture1.get()
                                value_206 = _Cell(value_205)
                                value_207 = capture2.get()
                                value_208 = _Cell(value_207)
                                value_209 = capture3.get()
                                value_210 = _Cell(value_209)
                                value_211 = capture4.get()
                                value_212 = _Cell(value_211)
                                return value_201(value_204, value_206, value_208, value_210, value_212)
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_213 = _roots.keep(value_201(value_192, value_194, value_196, value_198, value_200))
                        value_214 = _Cell(value_213)
                        _roots.operands[-1].append(value_214)
                        value_215 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, value_188, value_189, value_214)
                        _roots.operands[-1].append(value_215)
                        value_216 = _roots.keep(local_t2p_l5562_dc1dc8c75a_13)
                        value_217 = _Cell(value_216)
                        _roots.operands[-1].append(value_217)
                        value_218 = _roots.keep(local_t2p_l5564_e465025f9b_18)
                        value_219 = _Cell(value_218)
                        _roots.operands[-1].append(value_219)
                        value_220 = _roots.keep(local_t2p_l5565_e035041482_20)
                        value_221 = _Cell(value_220)
                        _roots.operands[-1].append(value_221)
                        value_222 = local_t2p_l5567_c776d644f0_27.get()
                        _roots.operands[-1].append(value_222)
                        value_223 = _Cell(value_222)
                        _roots.operands[-1].append(value_223)
                        value_224 = local_t2p_l5568_ab9beed79d_53.get()
                        _roots.operands[-1].append(value_224)
                        value_225 = _Cell(value_224)
                        _roots.operands[-1].append(value_225)
                        def value_226(capture0, capture1, capture2, capture3, capture4):
                            def invoke():
                                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece(state, capture0, capture1, capture2, capture3, capture4)
                            def clone():
                                value_227 = capture0.get()
                                value_228 = _Cell(value_227)
                                value_229 = capture1.get()
                                value_230 = _Cell(value_229)
                                value_231 = capture2.get()
                                value_232 = _Cell(value_231)
                                value_233 = capture3.get()
                                value_234 = _Cell(value_233)
                                value_235 = capture4.get()
                                value_236 = _Cell(value_235)
                                return value_226(value_228, value_230, value_232, value_234, value_236)
                            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_237 = _roots.keep(value_226(value_217, value_219, value_221, value_223, value_225))
                        value_238 = _roots.keep(Type_t2p_rt_browser_timers_ts_JsBrowserTimers_3ac6c6cfd5(value_142, value_143, value_154, value_165, value_176, value_187, value_215, value_237))
                        local_t2p_l5574_c45311055c_238 = _roots.bind(_Cell(value_238))
                    value_240 = _roots.keep(local_t2p_l5574_c45311055c_238)
                    value_241 = _roots.keep(value_240)
                _roots.operands[0].append(value_241)
                return value_241
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_jsBrowserTimers_dc248a899b(state, local_t2p_l5575_1173bd7444_0) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_jsBrowserTimers_dc248a899b"
    with state._heap.frame(state, (local_t2p_l5575_1173bd7444_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5575_1173bd7444_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.invoke()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_f0a43e1124(state, local_t2p_l5576_be54368921_0, local_t2p_l5577_22c85c4af5_1, local_t2p_l5578_1de0706337_2, local_t2p_l5579_6d9e4dad30_3, local_t2p_l5580_8a3aef8676_4):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_f0a43e1124"
    with state._heap.frame(state, (local_t2p_l5576_be54368921_0, local_t2p_l5577_22c85c4af5_1, local_t2p_l5578_1de0706337_2, local_t2p_l5579_6d9e4dad30_3, local_t2p_l5580_8a3aef8676_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l5576_be54368921_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l5579_6d9e4dad30_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l5580_8a3aef8676_4.get()
                _roots.operands[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75(state, local_t2p_l5581_08868f9420_0):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75"
    with state._heap.frame(state, (local_t2p_l5581_08868f9420_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5581_08868f9420_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.invoke()
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90(state, local_t2p_l5582_5433091449_0, local_t2p_l5583_e07251b5fb_1):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90 = True
    with state._heap.frame(state, (local_t2p_l5582_5433091449_0, local_t2p_l5583_e07251b5fb_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l5582_5433091449_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l5583_e07251b5fb_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke(value_6)
            with _roots.heap.statement_context:
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1(state, local_t2p_l5584_590e4df55c_0, local_t2p_l5585_86bbef0c02_1, local_t2p_l5586_5a28d64c24_2) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1"
    with state._heap.frame(state, (local_t2p_l5584_590e4df55c_0, local_t2p_l5585_86bbef0c02_1, local_t2p_l5586_5a28d64c24_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l5585_86bbef0c02_1.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l5584_590e4df55c_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l5586_5a28d64c24_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90(state, capture0, capture1)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        value_15 = capture1.get()
                        value_16 = _storage._copy_37f69ecb266d05(value_15, True)
                        value_17 = _Cell(value_16)
                        return value_12(value_14, value_17)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90), (state, capture0, capture1,))
                value_18 = _roots.keep(value_12(value_8, value_11))
                if value_6 is None:
                    raise PortableFault(1, None)
                value_19 = value_6.invoke(value_18)
                _roots.operands[-1].append(value_19)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c(state) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166(state, local_t2p_l5587_726735d84a_0) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166"
    with state._heap.frame(state, (local_t2p_l5587_726735d84a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5587_726735d84a_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_2.value = 0.0
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817(state, local_t2p_l5588_d83a9f563a_0, local_t2p_l5589_e567e06787_1) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817 = True
    with state._heap.frame(state, (local_t2p_l5588_d83a9f563a_0, local_t2p_l5589_e567e06787_1,)) as _roots:
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l5589_e567e06787_1.get()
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
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Vector([], 0)
                        local_t2p_l5590_1a5ade4913_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    value_10 = _roots.keep(local_t2p_l5590_1a5ade4913_8)
                    value_11 = _roots.keep(value_10)
                local_t2p_l5591_989df44e7d_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5592_d89a2c19d2_12 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_14 = local_t2p_l5592_d89a2c19d2_12
                            value_15 = local_t2p_l5588_d83a9f563a_0.get()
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
                            _roots.heap.poll()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_23 = local_t2p_l5588_d83a9f563a_0.get()
                                _roots.operands[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l5592_d89a2c19d2_12
                                value_27 = _roots.keep(value_26)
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
                                _roots.operands[-1].append(value_29)
                                value_30 = local_t2p_l5589_e567e06787_1.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = _reference_identity(value_29) != _reference_identity(value_30)
                                if value_31:
                                    with _roots.heap.statement_context:
                                        value_32 = local_t2p_l5591_989df44e7d_11.get()
                                        _roots.operands[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _roots.operands[-1].append(value_33)
                                        value_34 = local_t2p_l5588_d83a9f563a_0.get()
                                        _roots.operands[-1].append(value_34)
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _roots.operands[-1].append(value_35)
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _roots.operands[-1].append(value_36)
                                        value_37 = local_t2p_l5592_d89a2c19d2_12
                                        value_38 = _roots.keep(value_37)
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
                                        _roots.operands[-1].append(value_40)
                                        value_41 = _roots.keep(value_33.capacity)
                                        try:
                                            value_33.cells.append(_Cell(value_40))
                                            value_42 = _roots.keep(len(value_33.cells))
                                            value_33.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                                            if value_33.capacity != value_41:
                                                value_33.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_43 = local_t2p_l5592_d89a2c19d2_12
                                value_44 = value_43 + 1.0
                                local_t2p_l5592_d89a2c19d2_12 = value_44
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_45 = local_t2p_l5588_d83a9f563a_0.get()
                value_46 = local_t2p_l5591_989df44e7d_11.get()
                if value_45 is None:
                    raise PortableFault(1, None)
                value_45.value = value_46
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_47 = _roots.keep(None)
                try:
                    value_49 = local_t2p_l5589_e567e06787_1.get()
                    _roots.operands[-1].append(value_49)
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49.get()
                    _roots.operands[-1].append(value_50)
                    value_48 = value_50
                except PortableFault as value_51:
                    value_47 = value_51
                    value_48 = None
                value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_52)
                if value_47 is not None:
                    raise value_47
                value_48._cell(8).value = _storage._store_37f69ecb266d05(value_48._cell(8).value, value_52)
            with _roots.heap.statement_context:
                value_53 = _roots.keep(None)
                try:
                    value_55 = local_t2p_l5589_e567e06787_1.get()
                    _roots.operands[-1].append(value_55)
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    _roots.operands[-1].append(value_56)
                    value_54 = value_56
                except PortableFault as value_57:
                    value_53 = value_57
                    value_54 = None
                with _roots.heap.scope_context:
                    try:
                        value_58 = _Vector([], 0)
                        local_t2p_l5593_c4b28216b8_58 = _roots.bind(_Cell(value_58))
                    finally:
                        _roots.heap.poll()
                    value_60 = _roots.keep(local_t2p_l5593_c4b28216b8_58)
                    value_61 = _roots.keep(value_60)
                if value_53 is not None:
                    raise value_53
                value_54._cell(9).value = value_61
            with _roots.heap.statement_context:
                value_62 = _roots.keep(None)
                try:
                    value_64 = local_t2p_l5589_e567e06787_1.get()
                    _roots.operands[-1].append(value_64)
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64.get()
                    _roots.operands[-1].append(value_65)
                    value_63 = value_65
                except PortableFault as value_66:
                    value_62 = value_66
                    value_63 = None
                value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_67)
                if value_62 is not None:
                    raise value_62
                value_63._cell(10).value = _storage._store_37f69ecb266d05(value_63._cell(10).value, value_67)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b(state, local_t2p_l5594_f2d5789396_0, local_t2p_l5595_153c416f96_1) -> bool:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b"
    with state._heap.frame(state, (local_t2p_l5594_f2d5789396_0, local_t2p_l5595_153c416f96_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5596_271fc8e132_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l5596_271fc8e132_2
                            value_5 = local_t2p_l5594_f2d5789396_0.get()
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
                            _roots.heap.poll()
                        if not value_12:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_13 = local_t2p_l5594_f2d5789396_0.get()
                                _roots.operands[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = local_t2p_l5596_271fc8e132_2
                                value_17 = _roots.keep(value_16)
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
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                                value_22 = local_t2p_l5595_153c416f96_1.get()
                                value_23 = value_21 == value_22
                                if value_23:
                                    try:
                                        return True
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_24 = local_t2p_l5596_271fc8e132_2
                                value_25 = value_24 + 1.0
                                local_t2p_l5596_271fc8e132_2 = value_25
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331(state, local_t2p_l5597_5f5ba8e053_0, local_t2p_l5598_e8a01feed8_1) -> float:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331 = True
    with state._heap.frame(state, (local_t2p_l5597_5f5ba8e053_0, local_t2p_l5598_e8a01feed8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l5597_5f5ba8e053_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                local_t2p_l5599_52c8b2b5b1_4 = value_4
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_6 = True
                        finally:
                            _roots.heap.poll()
                        if not value_6:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_7 = local_t2p_l5598_e8a01feed8_1.get()
                                _roots.operands[-1].append(value_7)
                                value_8 = local_t2p_l5599_52c8b2b5b1_4
                                if value_7 is None:
                                    raise PortableFault(1, None)
                                value_9 = value_7.invoke(value_8)
                                value_10 = _roots.keep(not (value_9))
                                if value_10:
                                    try:
                                        value_11 = local_t2p_l5599_52c8b2b5b1_4
                                        return value_11
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_12 = local_t2p_l5599_52c8b2b5b1_4
                                value_13 = value_12 == 2147483647.0
                                if value_13:
                                    value_14 = 1.0
                                else:
                                    value_15 = local_t2p_l5599_52c8b2b5b1_4
                                    value_16 = value_15 + 1.0
                                    value_14 = value_16
                                local_t2p_l5599_52c8b2b5b1_4 = value_14
                            with _roots.heap.statement_context:
                                value_17 = local_t2p_l5599_52c8b2b5b1_4
                                value_18 = local_t2p_l5597_5f5ba8e053_0.get()
                                _roots.operands[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                value_20 = value_17 == value_19
                                if value_20:
                                    with _roots.heap.statement_context:
                                        value_21 = _Cell("t2p: browser timer handle domain is exhausted")
                                        _roots.operands[-1].append(value_21)
                                        value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_21)
                                        _roots.operands[-1].append(value_22)
                                    try:
                                        return 0.0
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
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
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c(state, local_t2p_l5600_8d77d46f37_0, local_t2p_l5601_0a7e93b556_1, local_t2p_l5602_69bafbb84b_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c = True
    with state._heap.frame(state, (local_t2p_l5600_8d77d46f37_0, local_t2p_l5601_0a7e93b556_1, local_t2p_l5602_69bafbb84b_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l5601_0a7e93b556_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l5600_8d77d46f37_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l5602_69bafbb84b_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_6, value_9, value_11)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f(state, local_t2p_l5603_f731619a85_0, local_t2p_l5604_c6f9d2153c_1, local_t2p_l5605_b5b9f2ee9f_2, local_t2p_l5606_b038060257_3, local_t2p_l5607_d7b0874072_4, local_t2p_l5608_d1fc79620a_5, local_t2p_l5609_ea6ae5abbb_6):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f, unit_84ec445782d0, unit_8bbb157562b1, unit_8e554d95005e, unit_a78072f8293c
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_web.runtime.units.runtime_source import browser_timer_phase_871e53ae17 as unit_a78072f8293c
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f = True
    with state._heap.frame(state, (local_t2p_l5603_f731619a85_0, local_t2p_l5604_c6f9d2153c_1, local_t2p_l5605_b5b9f2ee9f_2, local_t2p_l5606_b038060257_3, local_t2p_l5607_d7b0874072_4, local_t2p_l5608_d1fc79620a_5, local_t2p_l5609_ea6ae5abbb_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l5607_d7b0874072_4.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
                value_11 = _roots.keep(not (value_10))
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l5605_b5b9f2ee9f_2.get()
                    _roots.operands[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                    value_12 = value_15
                if value_12:
                    with _roots.heap.statement_context:
                        value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = local_t2p_l5603_f731619a85_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l5607_d7b0874072_4.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_17.value = value_20
            try:
                value_21 = local_t2p_l5607_d7b0874072_4.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = (value_22._fields[8].get() if value_22._addressed & (1 << 8) else value_22._fields[8])
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                local_t2p_l5610_5272bb3c2c_24 = _roots.bind(_Cell(value_24))
            finally:
                _roots.heap.poll()
            try:
                value_26 = local_t2p_l5607_d7b0874072_4.get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = (value_27._fields[9].get() if value_27._addressed & (1 << 9) else value_27._fields[9])
                local_t2p_l5611_49a5b0dda6_28 = _roots.bind(_Cell(value_28))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_30 = local_t2p_l5607_d7b0874072_4.get()
                _roots.operands[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _roots.operands[-1].append(value_31)
                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                if value_32:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_33 = local_t2p_l5607_d7b0874072_4.get()
                            _roots.operands[-1].append(value_33)
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = local_t2p_l5603_f731619a85_0.get()
                            _roots.operands[-1].append(value_37)
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d(state, value_36, value_39)
                            local_t2p_l5612_38795a7568_40 = value_40
                        with _roots.heap.statement_context:
                            value_42 = local_t2p_l5607_d7b0874072_4.get()
                            _roots.operands[-1].append(value_42)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            _roots.operands[-1].append(value_43)
                            value_44 = (value_43._fields[7].get() if value_43._addressed & (1 << 7) else value_43._fields[7])
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state)
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = local_t2p_l5607_d7b0874072_4.get()
                            _roots.operands[-1].append(value_48)
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            _roots.operands[-1].append(value_49)
                            value_50 = (value_49._fields[6].get() if value_49._addressed & (1 << 6) else value_49._fields[6])
                            value_51 = _Cell(value_50)
                            _roots.operands[-1].append(value_51)
                            value_52 = local_t2p_l5612_38795a7568_40
                            value_53 = _Cell(value_52)
                            _roots.operands[-1].append(value_53)
                            value_54 = unit_a78072f8293c.fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de(state, value_45, value_47, value_51, value_53)
                            _roots.operands[-1].append(value_54)
                            local_t2p_l5613_db2f3245c6_54 = _roots.bind(_Cell(value_54))
                        try:
                            value_56 = None
                            try:
                                value_58 = local_t2p_l5607_d7b0874072_4.get()
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58.get()
                                value_57 = value_59
                            except PortableFault as value_60:
                                value_56 = value_60
                                value_57 = None
                            value_61 = local_t2p_l5612_38795a7568_40
                            if value_56 is not None:
                                raise value_56
                            value_57._cell(6).value = value_61
                        finally:
                            _roots.heap.poll()
                        try:
                            value_62 = None
                            try:
                                value_64 = local_t2p_l5607_d7b0874072_4.get()
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                value_63 = value_65
                            except PortableFault as value_66:
                                value_62 = value_66
                                value_63 = None
                            value_67 = local_t2p_l5613_db2f3245c6_54.get()
                            if value_62 is not None:
                                raise value_62
                            value_63._cell(7).value = value_67
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_68 = _roots.keep(None)
                            try:
                                value_70 = local_t2p_l5607_d7b0874072_4.get()
                                _roots.operands[-1].append(value_70)
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70.get()
                                _roots.operands[-1].append(value_71)
                                value_69 = value_71
                            except PortableFault as value_72:
                                value_68 = value_72
                                value_69 = None
                            value_73 = local_t2p_l5603_f731619a85_0.get()
                            _roots.operands[-1].append(value_73)
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            value_75 = value_74 + 1.0
                            if value_68 is not None:
                                raise value_68
                            value_69._cell(5).value = value_75
                        with _roots.heap.statement_context:
                            value_76 = _roots.keep(None)
                            try:
                                value_78 = local_t2p_l5607_d7b0874072_4.get()
                                _roots.operands[-1].append(value_78)
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                _roots.operands[-1].append(value_79)
                                value_77 = value_79
                            except PortableFault as value_80:
                                value_76 = value_80
                                value_77 = None
                            value_81 = local_t2p_l5605_b5b9f2ee9f_2.get()
                            _roots.operands[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _roots.operands[-1].append(value_82)
                            value_83 = local_t2p_l5607_d7b0874072_4.get()
                            _roots.operands[-1].append(value_83)
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83.get()
                            _roots.operands[-1].append(value_84)
                            value_85 = (value_84._fields[10].get() if value_84._addressed & (1 << 10) else value_84._fields[10])
                            _roots.operands[-1].append(value_85)
                            value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                            _roots.operands[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _roots.operands[-1].append(value_87)
                            value_88 = local_t2p_l5613_db2f3245c6_54.get()
                            _roots.operands[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _roots.operands[-1].append(value_89)
                            with _roots.heap.scope_context:
                                try:
                                    value_90 = _Vector([], 0)
                                    local_t2p_l5614_1ccedaedf0_90 = _roots.bind(_Cell(value_90))
                                finally:
                                    _roots.heap.poll()
                                value_92 = _roots.keep(local_t2p_l5614_1ccedaedf0_90)
                                value_93 = _roots.keep(value_92)
                            value_94 = _Cell(value_93)
                            _roots.operands[-1].append(value_94)
                            value_95 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8(state, value_82, value_87, value_89, value_94)
                            if value_76 is not None:
                                raise value_76
                            value_77._cell(3).value = value_95
                else:
                    with _roots.heap.statement_context:
                        value_96 = local_t2p_l5606_b038060257_3.get()
                        _roots.operands[-1].append(value_96)
                        value_97 = local_t2p_l5607_d7b0874072_4.get()
                        _roots.operands[-1].append(value_97)
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_98 = value_96.invoke(value_97)
            with _roots.heap.statement_context:
                value_99 = local_t2p_l5604_c6f9d2153c_1.get()
                _roots.operands[-1].append(value_99)
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99.get()
                _roots.operands[-1].append(value_100)
                value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                _roots.operands[-1].append(value_101)
                value_102 = local_t2p_l5608_d1fc79620a_5.get()
                _roots.operands[-1].append(value_102)
                value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                _roots.operands[-1].append(value_103)
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                value_105 = local_t2p_l5610_5272bb3c2c_24.get()
                _roots.operands[-1].append(value_105)
                value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                _roots.operands[-1].append(value_106)
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                value_108 = local_t2p_l5611_49a5b0dda6_28.get()
                _roots.operands[-1].append(value_108)
                value_109 = _Cell(value_108)
                _roots.operands[-1].append(value_109)
                def value_110(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c(state, capture0, capture1, capture2)
                    def clone():
                        value_111 = capture0.get()
                        value_112 = _storage._copy_37f69ecb266d05(value_111, True)
                        value_113 = _Cell(value_112)
                        value_114 = capture1.get()
                        value_115 = _storage._copy_37f69ecb266d05(value_114, True)
                        value_116 = _Cell(value_115)
                        value_117 = capture2.get()
                        value_118 = _Cell(value_117)
                        return value_110(value_113, value_116, value_118)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c), (state, capture0, capture1, capture2,))
                value_119 = _roots.keep(value_110(value_104, value_107, value_109))
                if value_101 is None:
                    raise PortableFault(1, None)
                value_120 = value_101.invoke(value_119)
                _roots.operands[-1].append(value_120)
                _roots.operands[0].append(value_120)
                return value_120
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24(state, local_t2p_l5615_d9112e4db7_0, local_t2p_l5616_4f9132c25b_1, local_t2p_l5617_d3193b93c2_2, local_t2p_l5618_0131a2b505_3, local_t2p_l5619_50cc625eb5_4, local_t2p_l5620_24c232bedb_5, local_t2p_l5621_b8e019cf84_6, local_t2p_l5622_6bf3148915_7, local_t2p_l5623_1f38ab660c_8, local_t2p_l5624_7a0aeb9178_9, local_t2p_l5625_cc305cf861_10, local_t2p_l5626_db58ed4598_11):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24, unit_232313f05355, unit_73e301235121, unit_84ec445782d0, unit_8bbb157562b1, unit_8e554d95005e, unit_978244ecfe9e, unit_ac2a4879f67a, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24 = True
    with state._heap.frame(state, (local_t2p_l5615_d9112e4db7_0, local_t2p_l5616_4f9132c25b_1, local_t2p_l5617_d3193b93c2_2, local_t2p_l5618_0131a2b505_3, local_t2p_l5619_50cc625eb5_4, local_t2p_l5620_24c232bedb_5, local_t2p_l5621_b8e019cf84_6, local_t2p_l5622_6bf3148915_7, local_t2p_l5623_1f38ab660c_8, local_t2p_l5624_7a0aeb9178_9, local_t2p_l5625_cc305cf861_10, local_t2p_l5626_db58ed4598_11,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_13 = local_t2p_l5624_7a0aeb9178_9.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l5615_d9112e4db7_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569(state, value_15, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l5625_cc305cf861_10.get()
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = _roots.keep(len(value_21.cells))
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_24 == 0.0
                if value_25:
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l5623_1f38ab660c_8.get()
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_27)
                        value_29 = value_28 + "1 argument required, but only 0 present."
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_30)
                        _roots.operands[-1].append(value_31)
                        _roots.operands[0].append(value_31)
                        return value_31
                else:
                    pass
            try:
                value_32 = local_t2p_l5625_cc305cf861_10.get()
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = 0.0
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_36 = value_33.cells[value_35].get()
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                local_t2p_l5627_49ed5720e7_37 = _roots.bind(_Cell(value_37))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_39 = local_t2p_l5627_49ed5720e7_37.get()
                _roots.operands[-1].append(value_39)
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_41)
                local_t2p_l5628_f155abb008_42 = value_42
            with _roots.heap.statement_context:
                value_44 = local_t2p_l5628_f155abb008_42
                value_45 = _roots.keep(not (value_44))
                if value_45:
                    with _roots.heap.statement_context:
                        value_46 = local_t2p_l5627_49ed5720e7_37.get()
                        _roots.operands[-1].append(value_46)
                        value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell("string")
                        _roots.operands[-1].append(value_49)
                        value_50 = local_t2p_l5623_1f38ab660c_8.get()
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391(state, value_48, value_49, value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_53)
                else:
                    pass
            with _roots.heap.statement_context:
                value_55 = local_t2p_l5625_cc305cf861_10.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(1.0)
                _roots.operands[-1].append(value_57)
                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_56, value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell("number")
                _roots.operands[-1].append(value_60)
                value_61 = local_t2p_l5623_1f38ab660c_8.get()
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391(state, value_59, value_60, value_62)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb(state, value_64)
                local_t2p_l5629_6e44c21141_65 = value_65
            with _roots.heap.statement_context:
                value_67 = local_t2p_l5620_24c232bedb_5.get()
                _roots.operands[-1].append(value_67)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _roots.operands[-1].append(value_68)
                value_69 = (value_68._fields[3].get() if value_68._addressed & (1 << 3) else value_68._fields[3])
                if value_69:
                    with _roots.heap.statement_context:
                        value_70 = _Cell(0.0)
                        _roots.operands[-1].append(value_70)
                        value_71 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_70)
                        _roots.operands[-1].append(value_71)
                        _roots.operands[0].append(value_71)
                        return value_71
                else:
                    pass
            with _roots.heap.statement_context:
                value_72 = local_t2p_l5628_f155abb008_42
                value_73 = _roots.keep(not (value_72))
                if value_73:
                    with _roots.heap.statement_context:
                        value_74 = _Cell("t2p: browser timer string handlers need runtime compilation and original document policy")
                        _roots.operands[-1].append(value_74)
                        value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_74)
                        _roots.operands[-1].append(value_75)
                        _roots.operands[0].append(value_75)
                        return value_75
                else:
                    pass
            with _roots.heap.statement_context:
                value_76 = local_t2p_l5629_6e44c21141_65
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = local_t2p_l5616_4f9132c25b_1.get()
                _roots.operands[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d(state, value_77, value_80)
                local_t2p_l5630_bd61826e85_81 = value_81
            with _roots.heap.statement_context:
                value_83 = local_t2p_l5616_4f9132c25b_1.get()
                _roots.operands[-1].append(value_83)
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                value_85 = value_84 + 1.0
                local_t2p_l5631_ae19c9f834_85 = value_85
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_87 = _Vector([], 0)
                        local_t2p_l5632_88882054ac_87 = _roots.bind(_Cell(value_87))
                    finally:
                        _roots.heap.poll()
                    value_89 = _roots.keep(local_t2p_l5632_88882054ac_87)
                    value_90 = _roots.keep(value_89)
                local_t2p_l5633_1f13e19cb7_90 = _roots.bind(_Cell(value_90))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5634_cf221232a3_91 = 2.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_93 = local_t2p_l5634_cf221232a3_91
                            value_94 = local_t2p_l5625_cc305cf861_10.get()
                            if value_94 is None:
                                raise PortableFault(1, None)
                            value_95 = value_94.get()
                            value_96 = len(value_95.cells)
                            value_97 = int(value_96) & ((1 << 64) - 1)
                            value_98 = float(value_97)
                            value_99 = value_93 < value_98
                            value_100 = value_99
                        finally:
                            _roots.heap.poll()
                        if not value_100:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_101 = local_t2p_l5633_1f13e19cb7_90.get()
                                _roots.operands[-1].append(value_101)
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101.get()
                                _roots.operands[-1].append(value_102)
                                value_103 = local_t2p_l5625_cc305cf861_10.get()
                                _roots.operands[-1].append(value_103)
                                if value_103 is None:
                                    raise PortableFault(1, None)
                                value_104 = value_103.get()
                                _roots.operands[-1].append(value_104)
                                value_105 = local_t2p_l5634_cf221232a3_91
                                value_106 = _roots.keep(value_105)
                                if math.isnan(value_106):
                                    value_106 = 0
                                elif math.isinf(value_106):
                                    value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                                else:
                                    value_106 = int(value_106)
                                value_107 = int(value_106) & ((1 << 64) - 1)
                                if value_107 < 0 or value_107 >= len(value_104.cells):
                                    raise PortableFault(1, None)
                                value_108 = value_104.cells[value_107].get()
                                _roots.operands[-1].append(value_108)
                                value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                                _roots.operands[-1].append(value_109)
                                value_110 = _roots.keep(value_102.capacity)
                                try:
                                    value_102.cells.append(_Cell(value_109))
                                    value_111 = _roots.keep(len(value_102.cells))
                                    value_102.capacity = value_110 if value_111 <= value_110 else max(value_111, max(1, value_110 * 2))
                                    if value_102.capacity != value_110:
                                        value_102.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_112 = local_t2p_l5634_cf221232a3_91
                                value_113 = value_112 + 1.0
                                local_t2p_l5634_cf221232a3_91 = value_113
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_114 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state)
                _roots.operands[-1].append(value_114)
                value_115 = _Cell(value_114)
                _roots.operands[-1].append(value_115)
                value_116 = local_t2p_l5630_bd61826e85_81
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539(state, value_115, value_117)
                _roots.operands[-1].append(value_118)
                local_t2p_l5635_1e8a3a584c_118 = _roots.bind(_Cell(value_118))
            with _roots.heap.statement_context:
                value_120 = local_t2p_l5622_6bf3148915_7.get()
                _roots.operands[-1].append(value_120)
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120.invoke()
                local_t2p_l5636_25566396de_121 = value_121
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_123 = local_t2p_l5636_25566396de_121
                        value_124 = local_t2p_l5626_db58ed4598_11.get()
                        value_125 = local_t2p_l5629_6e44c21141_65
                        value_126 = local_t2p_l5631_ae19c9f834_85
                        value_127 = local_t2p_l5630_bd61826e85_81
                        value_128 = local_t2p_l5635_1e8a3a584c_118.get()
                        _roots.operands[-1].append(value_128)
                        value_129 = local_t2p_l5627_49ed5720e7_37.get()
                        _roots.operands[-1].append(value_129)
                        value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                        _roots.operands[-1].append(value_130)
                        value_131 = local_t2p_l5633_1f13e19cb7_90.get()
                        _roots.operands[-1].append(value_131)
                        value_132 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_132)
                        value_133 = _roots.keep(Type_t2p_rt_browser_timers_ts_BrowserTimer_10_dbeee74492(value_123, value_124, value_125, 0.0, True, value_126, value_127, value_128, value_130, value_131, value_132))
                        local_t2p_l5637_643552ab05_133 = _roots.bind(_Cell(value_133))
                    value_135 = _roots.keep(local_t2p_l5637_643552ab05_133)
                    value_136 = _roots.keep(value_135)
                local_t2p_l5638_83ba812c51_136 = _roots.bind(_Cell(value_136))
            with _roots.heap.statement_context:
                value_138 = _roots.keep(None)
                try:
                    value_140 = local_t2p_l5638_83ba812c51_136.get()
                    _roots.operands[-1].append(value_140)
                    if value_140 is None:
                        raise PortableFault(1, None)
                    value_141 = value_140.get()
                    _roots.operands[-1].append(value_141)
                    value_139 = value_141
                except PortableFault as value_142:
                    value_138 = value_142
                    value_139 = None
                value_143 = _Cell("")
                _roots.operands[-1].append(value_143)
                value_144 = local_t2p_l5616_4f9132c25b_1.get()
                _roots.operands[-1].append(value_144)
                value_145 = _Cell(value_144)
                _roots.operands[-1].append(value_145)
                value_146 = local_t2p_l5619_50cc625eb5_4.get()
                _roots.operands[-1].append(value_146)
                value_147 = _Cell(value_146)
                _roots.operands[-1].append(value_147)
                value_148 = local_t2p_l5620_24c232bedb_5.get()
                _roots.operands[-1].append(value_148)
                value_149 = _Cell(value_148)
                _roots.operands[-1].append(value_149)
                value_150 = local_t2p_l5621_b8e019cf84_6.get()
                _roots.operands[-1].append(value_150)
                value_151 = _Cell(value_150)
                _roots.operands[-1].append(value_151)
                value_152 = local_t2p_l5638_83ba812c51_136.get()
                _roots.operands[-1].append(value_152)
                value_153 = _Cell(value_152)
                _roots.operands[-1].append(value_153)
                def value_154(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_155 = capture0.get()
                        value_156 = _Cell(value_155)
                        value_157 = capture1.get()
                        value_158 = _Cell(value_157)
                        value_159 = capture2.get()
                        value_160 = _Cell(value_159)
                        value_161 = capture3.get()
                        value_162 = value_161.clone() if value_161 is not None else None
                        value_163 = _Cell(value_162)
                        value_164 = capture4.get()
                        value_165 = _Cell(value_164)
                        return value_154(value_156, value_158, value_160, value_163, value_165)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f), (state, capture0, capture1, capture2, capture3, capture4,))
                value_166 = _roots.keep(value_154(value_145, value_147, value_149, value_151, value_153))
                value_167 = _Cell(value_166)
                _roots.operands[-1].append(value_167)
                value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, value_143, value_167)
                _roots.operands[-1].append(value_168)
                if value_138 is not None:
                    raise value_138
                value_139._cell(10).value = _storage._store_37f69ecb266d05(value_139._cell(10).value, value_168)
            with _roots.heap.statement_context:
                value_169 = _roots.keep(None)
                try:
                    value_171 = local_t2p_l5638_83ba812c51_136.get()
                    _roots.operands[-1].append(value_171)
                    if value_171 is None:
                        raise PortableFault(1, None)
                    value_172 = value_171.get()
                    _roots.operands[-1].append(value_172)
                    value_170 = value_172
                except PortableFault as value_173:
                    value_169 = value_173
                    value_170 = None
                value_174 = local_t2p_l5620_24c232bedb_5.get()
                _roots.operands[-1].append(value_174)
                value_175 = _Cell(value_174)
                _roots.operands[-1].append(value_175)
                value_176 = local_t2p_l5638_83ba812c51_136.get()
                _roots.operands[-1].append(value_176)
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176.get()
                _roots.operands[-1].append(value_177)
                value_178 = (value_177._fields[10].get() if value_177._addressed & (1 << 10) else value_177._fields[10])
                _roots.operands[-1].append(value_178)
                value_179 = _storage._copy_37f69ecb266d05(value_178, False)
                _roots.operands[-1].append(value_179)
                value_180 = _Cell(value_179)
                _roots.operands[-1].append(value_180)
                value_181 = local_t2p_l5635_1e8a3a584c_118.get()
                _roots.operands[-1].append(value_181)
                value_182 = _Cell(value_181)
                _roots.operands[-1].append(value_182)
                with _roots.heap.scope_context:
                    try:
                        value_183 = _Vector([], 0)
                        local_t2p_l5639_4531cee5cc_183 = _roots.bind(_Cell(value_183))
                    finally:
                        _roots.heap.poll()
                    value_185 = _roots.keep(local_t2p_l5639_4531cee5cc_183)
                    value_186 = _roots.keep(value_185)
                value_187 = _Cell(value_186)
                _roots.operands[-1].append(value_187)
                value_188 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8(state, value_175, value_180, value_182, value_187)
                if value_169 is not None:
                    raise value_169
                value_170._cell(3).value = value_188
            with _roots.heap.statement_context:
                value_189 = local_t2p_l5618_0131a2b505_3.get()
                _roots.operands[-1].append(value_189)
                if value_189 is None:
                    raise PortableFault(1, None)
                value_190 = value_189.get()
                _roots.operands[-1].append(value_190)
                if value_190 is None:
                    raise PortableFault(1, None)
                value_191 = value_190.get()
                _roots.operands[-1].append(value_191)
                value_192 = local_t2p_l5638_83ba812c51_136.get()
                _roots.operands[-1].append(value_192)
                value_193 = _roots.keep(value_191.capacity)
                try:
                    value_191.cells.append(_Cell(value_192))
                    value_194 = _roots.keep(len(value_191.cells))
                    value_191.capacity = value_193 if value_194 <= value_193 else max(value_194, max(1, value_193 * 2))
                    if value_191.capacity != value_193:
                        value_191.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_195 = local_t2p_l5617_d3193b93c2_2.get()
                _roots.operands[-1].append(value_195)
                value_196 = local_t2p_l5636_25566396de_121
                value_197 = value_196 == 2147483647.0
                if value_197:
                    value_198 = 1.0
                else:
                    value_199 = local_t2p_l5636_25566396de_121
                    value_200 = value_199 + 1.0
                    value_198 = value_200
                if value_195 is None:
                    raise PortableFault(1, None)
                value_195.value = value_198
            with _roots.heap.statement_context:
                value_201 = local_t2p_l5636_25566396de_121
                value_202 = _Cell(value_201)
                _roots.operands[-1].append(value_202)
                value_203 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_202)
                _roots.operands[-1].append(value_203)
                _roots.operands[0].append(value_203)
                return value_203
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91(state, local_t2p_l5640_2032d5f849_0, local_t2p_l5641_1a07891e72_1, local_t2p_l5642_ea8c25e16b_2, local_t2p_l5643_77f4449ff5_3, local_t2p_l5644_67d3088e0f_4, local_t2p_l5645_717da20079_5, local_t2p_l5646_c5da6a2028_6):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91, unit_84ec445782d0, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91 = True
    with state._heap.frame(state, (local_t2p_l5640_2032d5f849_0, local_t2p_l5641_1a07891e72_1, local_t2p_l5642_ea8c25e16b_2, local_t2p_l5643_77f4449ff5_3, local_t2p_l5644_67d3088e0f_4, local_t2p_l5645_717da20079_5, local_t2p_l5646_c5da6a2028_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l5645_717da20079_5.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l5640_2032d5f849_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569(state, value_10, value_13)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l5646_c5da6a2028_6.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(0.0)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("number")
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l5644_67d3088e0f_4.get()
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391(state, value_19, value_20, value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb(state, value_24)
                local_t2p_l5647_d4e8049003_25 = value_25
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5648_1a3bf7e755_26 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_28 = local_t2p_l5648_1a3bf7e755_26
                            value_29 = local_t2p_l5641_1a07891e72_1.get()
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = len(value_31.cells)
                            value_33 = int(value_32) & ((1 << 64) - 1)
                            value_34 = float(value_33)
                            value_35 = value_28 < value_34
                            value_36 = value_35
                        finally:
                            _roots.heap.poll()
                        if not value_36:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_37 = local_t2p_l5641_1a07891e72_1.get()
                                _roots.operands[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _roots.operands[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _roots.operands[-1].append(value_39)
                                value_40 = local_t2p_l5648_1a3bf7e755_26
                                value_41 = _roots.keep(value_40)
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
                                _roots.operands[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                                value_46 = local_t2p_l5647_d4e8049003_25
                                value_47 = value_45 == value_46
                                if value_47:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_48 = local_t2p_l5641_1a07891e72_1.get()
                                            if value_48 is None:
                                                raise PortableFault(1, None)
                                            value_49 = value_48.get()
                                            if value_49 is None:
                                                raise PortableFault(1, None)
                                            value_50 = value_49.get()
                                            value_51 = local_t2p_l5648_1a3bf7e755_26
                                            value_52 = value_51
                                            if math.isnan(value_52):
                                                value_52 = 0
                                            elif math.isinf(value_52):
                                                value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                            else:
                                                value_52 = int(value_52)
                                            value_53 = int(value_52) & ((1 << 64) - 1)
                                            if value_53 < 0 or value_53 >= len(value_50.cells):
                                                raise PortableFault(1, None)
                                            value_54 = value_50.cells[value_53].get()
                                            local_t2p_l5649_c8b5628372_54 = _roots.bind(_Cell(value_54))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_56 = local_t2p_l5642_ea8c25e16b_2.get()
                                            _roots.operands[-1].append(value_56)
                                            value_57 = _Cell(value_56)
                                            _roots.operands[-1].append(value_57)
                                            value_58 = local_t2p_l5649_c8b5628372_54.get()
                                            _roots.operands[-1].append(value_58)
                                            if value_58 is None:
                                                raise PortableFault(1, None)
                                            value_59 = value_58.get()
                                            _roots.operands[-1].append(value_59)
                                            value_60 = (value_59._fields[3].get() if value_59._addressed & (1 << 3) else value_59._fields[3])
                                            value_61 = _Cell(value_60)
                                            _roots.operands[-1].append(value_61)
                                            value_62 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerClear_7296__7d5e1eead4(state, value_57, value_61)
                                        with _roots.heap.statement_context:
                                            value_63 = local_t2p_l5643_77f4449ff5_3.get()
                                            _roots.operands[-1].append(value_63)
                                            value_64 = local_t2p_l5649_c8b5628372_54.get()
                                            _roots.operands[-1].append(value_64)
                                            if value_63 is None:
                                                raise PortableFault(1, None)
                                            value_65 = value_63.invoke(value_64)
                                        with _roots.heap.statement_context:
                                            raise _Break()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_66 = local_t2p_l5648_1a3bf7e755_26
                                value_67 = value_66 + 1.0
                                local_t2p_l5648_1a3bf7e755_26 = value_67
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_68)
                _roots.operands[0].append(value_68)
                return value_68
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2(state, local_t2p_l5650_f1c59628fc_0, local_t2p_l5651_629d56bf67_1, local_t2p_l5652_7d43ce5351_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2"
    with state._heap.frame(state, (local_t2p_l5650_f1c59628fc_0, local_t2p_l5651_629d56bf67_1, local_t2p_l5652_7d43ce5351_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l5650_f1c59628fc_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l5651_629d56bf67_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l5652_7d43ce5351_2.get()
                _roots.operands[-1].append(value_7)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_8 = value_4.invoke("setTimeout", value_6, value_7, False)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365(state, local_t2p_l5653_dc5ecb313b_0, local_t2p_l5654_5eb886ea7e_1, local_t2p_l5655_b5e73e330f_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365"
    with state._heap.frame(state, (local_t2p_l5653_dc5ecb313b_0, local_t2p_l5654_5eb886ea7e_1, local_t2p_l5655_b5e73e330f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l5653_dc5ecb313b_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l5654_5eb886ea7e_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l5655_b5e73e330f_2.get()
                _roots.operands[-1].append(value_7)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_8 = value_4.invoke("clearTimeout", value_6, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb(state, local_t2p_l5656_56e1e951be_0, local_t2p_l5657_e21418544e_1, local_t2p_l5658_62e05a2800_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb"
    with state._heap.frame(state, (local_t2p_l5656_56e1e951be_0, local_t2p_l5657_e21418544e_1, local_t2p_l5658_62e05a2800_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l5656_56e1e951be_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l5657_e21418544e_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l5658_62e05a2800_2.get()
                _roots.operands[-1].append(value_7)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_8 = value_4.invoke("setInterval", value_6, value_7, True)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82(state, local_t2p_l5659_46da3095fc_0, local_t2p_l5660_6068fb6fec_1, local_t2p_l5661_be7456e688_2):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82"
    with state._heap.frame(state, (local_t2p_l5659_46da3095fc_0, local_t2p_l5660_6068fb6fec_1, local_t2p_l5661_be7456e688_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l5659_46da3095fc_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l5660_6068fb6fec_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l5661_be7456e688_2.get()
                _roots.operands[-1].append(value_7)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_8 = value_4.invoke("clearInterval", value_6, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7(state, local_t2p_l5662_3aa52737a0_0, local_t2p_l5663_7f71aa1748_1):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7 = True
    with state._heap.frame(state, (local_t2p_l5662_3aa52737a0_0, local_t2p_l5663_7f71aa1748_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_5 = local_t2p_l5663_7f71aa1748_1.get()
                            _roots.operands[-1].append(value_5)
                            value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                            _roots.operands[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _roots.operands[-1].append(value_7)
                            value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _roots.operands[-1].append(value_9)
                            with _roots.heap.scope_context:
                                try:
                                    value_10 = _Vector([], 0)
                                    local_t2p_l5664_2cfa0b4e25_10 = _roots.bind(_Cell(value_10))
                                finally:
                                    _roots.heap.poll()
                                value_12 = _roots.keep(local_t2p_l5664_2cfa0b4e25_10)
                                value_13 = _roots.keep(value_12)
                            value_14 = _Cell(value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_9, value_14)
                            _roots.operands[-1].append(value_15)
                    except _Thrown as value_4:
                        if value_4.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l5665_e62cb91f52_15 = _roots.bind(_Cell(value_4.value))
                                with _roots.heap.statement_context:
                                    value_17 = local_t2p_l5662_3aa52737a0_0.get()
                                    _roots.operands[-1].append(value_17)
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    _roots.operands[-1].append(value_18)
                                    value_19 = local_t2p_l5665_e62cb91f52_15.get()
                                    _roots.operands[-1].append(value_19)
                                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                                    _roots.operands[-1].append(value_20)
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_18.invoke(value_20)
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
            with _roots.heap.statement_context:
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_22)
                raise _Return(value_22)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761(state, local_t2p_l5666_cb42dfcded_0, local_t2p_l5667_5c5c2fcba4_1, local_t2p_l5668_c8d1cd721c_2, local_t2p_l5669_c002e1d1ce_3, local_t2p_l5670_8e867cb618_4) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761 = True
    with state._heap.frame(state, (local_t2p_l5666_cb42dfcded_0, local_t2p_l5667_5c5c2fcba4_1, local_t2p_l5668_c8d1cd721c_2, local_t2p_l5669_c002e1d1ce_3, local_t2p_l5670_8e867cb618_4,)) as _roots:
        try:
            try:
                value_6 = local_t2p_l5670_8e867cb618_4.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                local_t2p_l5671_22bb44e575_9 = _roots.bind(_Cell(value_9))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_11 = _roots.keep(None)
                try:
                    value_13 = local_t2p_l5670_8e867cb618_4.get()
                    _roots.operands[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _roots.operands[-1].append(value_14)
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_16)
                if value_11 is not None:
                    raise value_11
                value_12._cell(0).value = _storage._store_37f69ecb266d05(value_12._cell(0).value, value_16)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_17 = _Vector([], 0)
                        local_t2p_l5672_1b00356c6d_17 = _roots.bind(_Cell(value_17))
                    finally:
                        _roots.heap.poll()
                    value_19 = _roots.keep(local_t2p_l5672_1b00356c6d_17)
                    value_20 = _roots.keep(value_19)
                local_t2p_l5673_46023f9209_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5674_8bd82050ca_21 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_23 = local_t2p_l5674_8bd82050ca_21
                            value_24 = local_t2p_l5666_cb42dfcded_0.get()
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = len(value_26.cells)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_23 < value_29
                            value_31 = value_30
                        finally:
                            _roots.heap.poll()
                        if not value_31:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_32 = local_t2p_l5666_cb42dfcded_0.get()
                                _roots.operands[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _roots.operands[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = local_t2p_l5674_8bd82050ca_21
                                value_36 = _roots.keep(value_35)
                                if math.isnan(value_36):
                                    value_36 = 0
                                elif math.isinf(value_36):
                                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                else:
                                    value_36 = int(value_36)
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                if value_37 < 0 or value_37 >= len(value_34.cells):
                                    raise PortableFault(1, None)
                                value_38 = value_34.cells[value_37].get()
                                _roots.operands[-1].append(value_38)
                                value_39 = local_t2p_l5670_8e867cb618_4.get()
                                _roots.operands[-1].append(value_39)
                                value_40 = _reference_identity(value_38) != _reference_identity(value_39)
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l5673_46023f9209_20.get()
                                        _roots.operands[-1].append(value_41)
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _roots.operands[-1].append(value_42)
                                        value_43 = local_t2p_l5666_cb42dfcded_0.get()
                                        _roots.operands[-1].append(value_43)
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        _roots.operands[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _roots.operands[-1].append(value_45)
                                        value_46 = local_t2p_l5674_8bd82050ca_21
                                        value_47 = _roots.keep(value_46)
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
                                        _roots.operands[-1].append(value_49)
                                        value_50 = _roots.keep(value_42.capacity)
                                        try:
                                            value_42.cells.append(_Cell(value_49))
                                            value_51 = _roots.keep(len(value_42.cells))
                                            value_42.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                                            if value_42.capacity != value_50:
                                                value_42.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_52 = local_t2p_l5674_8bd82050ca_21
                                value_53 = value_52 + 1.0
                                local_t2p_l5674_8bd82050ca_21 = value_53
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_54 = local_t2p_l5666_cb42dfcded_0.get()
                value_55 = local_t2p_l5673_46023f9209_20.get()
                if value_54 is None:
                    raise PortableFault(1, None)
                value_54.value = value_55
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_56 = local_t2p_l5669_c002e1d1ce_3.get()
                _roots.operands[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _roots.operands[-1].append(value_57)
                value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                value_59 = value_58
                if not value_58:
                    value_60 = local_t2p_l5671_22bb44e575_9.get()
                    _roots.operands[-1].append(value_60)
                    value_61 = _storage._read_tag_37f69ecb266d05(value_60, _roots.operands[-1])
                    value_62 = value_61 == 0
                    value_59 = value_62
                if value_59:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_63 = local_t2p_l5668_c8d1cd721c_2.get()
                _roots.operands[-1].append(value_63)
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _roots.operands[-1].append(value_64)
                value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l5667_5c5c2fcba4_1.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = local_t2p_l5671_22bb44e575_9.get()
                _roots.operands[-1].append(value_68)
                value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                def value_71(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7(state, capture0, capture1)
                    def clone():
                        value_72 = capture0.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture1.get()
                        value_75 = _storage._copy_37f69ecb266d05(value_74, True)
                        value_76 = _Cell(value_75)
                        return value_71(value_73, value_76)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7), (state, capture0, capture1,))
                value_77 = _roots.keep(value_71(value_67, value_70))
                if value_65 is None:
                    raise PortableFault(1, None)
                value_78 = value_65.invoke(value_77)
                _roots.operands[-1].append(value_78)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6(state, local_t2p_l5675_d6d5b89c35_0, local_t2p_l5676_66f1e48e78_1, local_t2p_l5677_08ccc5c121_2, local_t2p_l5678_b7938bd5f6_3, local_t2p_l5679_d7e1479040_4, local_t2p_l5680_868d9b0f11_5, local_t2p_l5681_124d3cea00_6):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6 = True
    with state._heap.frame(state, (local_t2p_l5675_d6d5b89c35_0, local_t2p_l5676_66f1e48e78_1, local_t2p_l5677_08ccc5c121_2, local_t2p_l5678_b7938bd5f6_3, local_t2p_l5679_d7e1479040_4, local_t2p_l5680_868d9b0f11_5, local_t2p_l5681_124d3cea00_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l5680_868d9b0f11_5.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l5675_d6d5b89c35_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569(state, value_10, value_13)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l5681_124d3cea00_6.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = _roots.keep(len(value_16.cells))
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                value_20 = value_19 == 0.0
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = _Cell("queueMicrotask")
                        _roots.operands[-1].append(value_21)
                        value_22 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_21)
                        value_23 = value_22 + "1 argument required, but only 0 present."
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_24)
                        _roots.operands[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
                else:
                    pass
            try:
                value_26 = local_t2p_l5681_124d3cea00_6.get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = 0.0
                if math.isnan(value_28):
                    value_28 = 0
                elif math.isinf(value_28):
                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                else:
                    value_28 = int(value_28)
                value_29 = int(value_28) & ((1 << 64) - 1)
                if value_29 < 0 or value_29 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_30 = value_27.cells[value_29].get()
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                local_t2p_l5682_7143edda30_31 = _roots.bind(_Cell(value_31))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_33 = local_t2p_l5682_7143edda30_31.get()
                _roots.operands[-1].append(value_33)
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_35)
                value_37 = _roots.keep(not (value_36))
                if value_37:
                    with _roots.heap.statement_context:
                        value_38 = _Cell("queueMicrotask")
                        _roots.operands[-1].append(value_38)
                        value_39 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_38)
                        value_40 = value_39 + "parameter 1 is not of type 'Function'."
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_41)
                        _roots.operands[-1].append(value_42)
                        _roots.operands[0].append(value_42)
                        return value_42
                else:
                    pass
            with _roots.heap.statement_context:
                value_43 = local_t2p_l5679_d7e1479040_4.get()
                _roots.operands[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _roots.operands[-1].append(value_44)
                value_45 = (value_44._fields[3].get() if value_44._addressed & (1 << 3) else value_44._fields[3])
                if value_45:
                    with _roots.heap.statement_context:
                        value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_46)
                        _roots.operands[0].append(value_46)
                        return value_46
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_47 = local_t2p_l5682_7143edda30_31.get()
                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                        value_49 = Type_t2p_rt_browser_timers_ts_BrowserMicrotas_1fd3c3802b(value_48)
                        local_t2p_l5683_3c258a8c52_49 = _roots.bind(_Cell(value_49))
                    finally:
                        _roots.heap.poll()
                    value_51 = _roots.keep(local_t2p_l5683_3c258a8c52_49)
                    value_52 = _roots.keep(value_51)
                local_t2p_l5684_beb70f5571_52 = _roots.bind(_Cell(value_52))
            with _roots.heap.statement_context:
                value_54 = local_t2p_l5676_66f1e48e78_1.get()
                _roots.operands[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _roots.operands[-1].append(value_55)
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _roots.operands[-1].append(value_56)
                value_57 = local_t2p_l5684_beb70f5571_52.get()
                _roots.operands[-1].append(value_57)
                value_58 = _roots.keep(value_56.capacity)
                try:
                    value_56.cells.append(_Cell(value_57))
                    value_59 = _roots.keep(len(value_56.cells))
                    value_56.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                    if value_56.capacity != value_58:
                        value_56.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_60 = local_t2p_l5676_66f1e48e78_1.get()
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = local_t2p_l5677_08ccc5c121_2.get()
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = local_t2p_l5678_b7938bd5f6_3.get()
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l5679_d7e1479040_4.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = local_t2p_l5684_beb70f5571_52.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                def value_70(capture0, capture1, capture2, capture3, capture4):
                    def invoke():
                        return fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761(state, capture0, capture1, capture2, capture3, capture4)
                    def clone():
                        value_71 = capture0.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture1.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture2.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture3.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture4.get()
                        value_80 = _Cell(value_79)
                        return value_70(value_72, value_74, value_76, value_78, value_80)
                    return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761), (state, capture0, capture1, capture2, capture3, capture4,))
                value_81 = _roots.keep(value_70(value_61, value_63, value_65, value_67, value_69))
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsEnqueueJob_289745____5ae0e8bf9c(state, value_82)
            with _roots.heap.statement_context:
                value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_84)
                _roots.operands[0].append(value_84)
                return value_84
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad(state, local_t2p_l5685_b4f7a9c9e9_0):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad = True
    with state._heap.frame(state, (local_t2p_l5685_b4f7a9c9e9_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_3e9fd11bb6(state, local_t2p_l5686_2766533595_0) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_3e9fd11bb6"
    with state._heap.frame(state, (local_t2p_l5686_2766533595_0,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece(state, local_t2p_l5687_fbe5ea67c2_0, local_t2p_l5688_6015d4ddaa_1, local_t2p_l5689_32cc9d5671_2, local_t2p_l5690_33e043f9d8_3, local_t2p_l5691_8c6dc19734_4) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece, unit_84ec445782d0, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece = True
    with state._heap.frame(state, (local_t2p_l5687_fbe5ea67c2_0, local_t2p_l5688_6015d4ddaa_1, local_t2p_l5689_32cc9d5671_2, local_t2p_l5690_33e043f9d8_3, local_t2p_l5691_8c6dc19734_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5692_1eca995688_5 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = local_t2p_l5692_1eca995688_5
                            value_8 = local_t2p_l5687_fbe5ea67c2_0.get()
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
                            _roots.heap.poll()
                        if not value_15:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_16 = local_t2p_l5687_fbe5ea67c2_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l5692_1eca995688_5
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
                                    local_t2p_l5693_1a414fd1ba_22 = _roots.bind(_Cell(value_22))
                                finally:
                                    _roots.heap.poll()
                                try:
                                    value_24 = None
                                    try:
                                        value_26 = local_t2p_l5693_1a414fd1ba_22.get()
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
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_29 = _roots.keep(None)
                                    try:
                                        value_31 = local_t2p_l5693_1a414fd1ba_22.get()
                                        _roots.operands[-1].append(value_31)
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _roots.operands[-1].append(value_32)
                                        value_30 = value_32
                                    except PortableFault as value_33:
                                        value_29 = value_33
                                        value_30 = None
                                    value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_34)
                                    if value_29 is not None:
                                        raise value_29
                                    value_30._cell(8).value = _storage._store_37f69ecb266d05(value_30._cell(8).value, value_34)
                                with _roots.heap.statement_context:
                                    value_35 = _roots.keep(None)
                                    try:
                                        value_37 = local_t2p_l5693_1a414fd1ba_22.get()
                                        _roots.operands[-1].append(value_37)
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _roots.operands[-1].append(value_38)
                                        value_36 = value_38
                                    except PortableFault as value_39:
                                        value_35 = value_39
                                        value_36 = None
                                    with _roots.heap.scope_context:
                                        try:
                                            value_40 = _Vector([], 0)
                                            local_t2p_l5694_929d392ebe_40 = _roots.bind(_Cell(value_40))
                                        finally:
                                            _roots.heap.poll()
                                        value_42 = _roots.keep(local_t2p_l5694_929d392ebe_40)
                                        value_43 = _roots.keep(value_42)
                                    if value_35 is not None:
                                        raise value_35
                                    value_36._cell(9).value = value_43
                                with _roots.heap.statement_context:
                                    value_44 = _roots.keep(None)
                                    try:
                                        value_46 = local_t2p_l5693_1a414fd1ba_22.get()
                                        _roots.operands[-1].append(value_46)
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _roots.operands[-1].append(value_47)
                                        value_45 = value_47
                                    except PortableFault as value_48:
                                        value_44 = value_48
                                        value_45 = None
                                    value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_49)
                                    if value_44 is not None:
                                        raise value_44
                                    value_45._cell(10).value = _storage._store_37f69ecb266d05(value_45._cell(10).value, value_49)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_50 = local_t2p_l5692_1eca995688_5
                                value_51 = value_50 + 1.0
                                local_t2p_l5692_1eca995688_5 = value_51
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_52 = local_t2p_l5687_fbe5ea67c2_0.get()
                _roots.operands[-1].append(value_52)
                with _roots.heap.scope_context:
                    try:
                        value_53 = _Vector([], 0)
                        local_t2p_l5695_28185f861b_53 = _roots.bind(_Cell(value_53))
                    finally:
                        _roots.heap.poll()
                    value_55 = _roots.keep(local_t2p_l5695_28185f861b_53)
                    value_56 = _roots.keep(value_55)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_52.value = value_56
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5696_25b5074c37_56 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_58 = local_t2p_l5696_25b5074c37_56
                            value_59 = local_t2p_l5688_6015d4ddaa_1.get()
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
                            _roots.heap.poll()
                        if not value_66:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_67 = _roots.keep(None)
                                try:
                                    value_69 = local_t2p_l5688_6015d4ddaa_1.get()
                                    _roots.operands[-1].append(value_69)
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _roots.operands[-1].append(value_70)
                                    if value_70 is None:
                                        raise PortableFault(1, None)
                                    value_71 = value_70.get()
                                    _roots.operands[-1].append(value_71)
                                    value_72 = local_t2p_l5696_25b5074c37_56
                                    value_73 = _roots.keep(value_72)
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
                                    _roots.operands[-1].append(value_75)
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    _roots.operands[-1].append(value_76)
                                    value_68 = value_76
                                except PortableFault as value_77:
                                    value_67 = value_77
                                    value_68 = None
                                value_78 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_78)
                                if value_67 is not None:
                                    raise value_67
                                value_68._cell(0).value = _storage._store_37f69ecb266d05(value_68._cell(0).value, value_78)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_79 = local_t2p_l5696_25b5074c37_56
                                value_80 = value_79 + 1.0
                                local_t2p_l5696_25b5074c37_56 = value_80
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_81 = local_t2p_l5688_6015d4ddaa_1.get()
                _roots.operands[-1].append(value_81)
                with _roots.heap.scope_context:
                    try:
                        value_82 = _Vector([], 0)
                        local_t2p_l5697_6d2f47382c_82 = _roots.bind(_Cell(value_82))
                    finally:
                        _roots.heap.poll()
                    value_84 = _roots.keep(local_t2p_l5697_6d2f47382c_82)
                    value_85 = _roots.keep(value_84)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_81.value = value_85
            with _roots.heap.statement_context:
                value_86 = local_t2p_l5691_8c6dc19734_4.get()
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6(state, value_87)
            with _roots.heap.statement_context:
                value_89 = _roots.keep(None)
                try:
                    value_91 = local_t2p_l5690_33e043f9d8_3.get()
                    _roots.operands[-1].append(value_91)
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    _roots.operands[-1].append(value_92)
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
            with _roots.heap.statement_context:
                value_96 = local_t2p_l5689_32cc9d5671_2.get()
                _roots.operands[-1].append(value_96)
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
            return None
        except _Return as returned:
            return returned.value
