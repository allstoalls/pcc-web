# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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

def fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    _leaf_result = None
    value_2 = local_t2p_l0_f2d30b3280_0
    value_3 = "Failed to execute '" + value_2
    value_4 = value_3 + "' on 'Window': "
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391 = False
def fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
        local_t2p_l3_4724bf89c3_2 = local_t2p_l3_4724bf89c3_2._value if not local_t2p_l3_4724bf89c3_2._state else local_t2p_l3_4724bf89c3_2.get()
    global _linked_fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391 = True
    try:
        value_4 = local_t2p_l1_135d58562b_0
        value_5 = local_t2p_l2_2f5406a576_1
        value_6 = local_t2p_l3_4724bf89c3_2
        value_7 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_6, True)
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755(state, value_4, value_5, value_7, True)
        local_t2p_l4_683efe3e44_8 = value_8
        value_10 = local_t2p_l4_683efe3e44_8
        value_11 = value_10.tag
        value_12 = value_11 == 6
        if value_12:
            value_13 = local_t2p_l3_4724bf89c3_2
            value_14 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_13, True)
            value_15 = local_t2p_l2_2f5406a576_1
            value_16 = value_15 == "string"
            if value_16:
                value_17 = "Cannot convert a Symbol value to a string"
            else:
                value_17 = "Cannot convert a Symbol value to a number"
            value_18 = value_14 + value_17
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_18, True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l4_683efe3e44_8
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569 = False
def fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
    global _linked_fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569 = True
    try:
        value_3 = local_t2p_l5_b0cb50bf84_0
        value_4 = value_3.tag
        value_5 = value_4 != 0
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l5_b0cb50bf84_0
            value_8 = value_7.tag
            value_9 = value_8 != 1
            value_6 = value_9
        value_10 = value_6
        if value_6:
            value_11 = local_t2p_l5_b0cb50bf84_0
            value_12 = local_t2p_l6_67104717c4_1
            value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_11, value_12, True)
            value_14 = not (value_13)
            value_10 = value_14
        if value_10:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895 = False
def fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
        local_t2p_l9_48b1474cb7_2 = local_t2p_l9_48b1474cb7_2._value if not local_t2p_l9_48b1474cb7_2._state else local_t2p_l9_48b1474cb7_2.get()
    global _linked_fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895 = True
    try:
        value_4 = local_t2p_l7_cf2c831fd4_0
        value_5 = local_t2p_l8_73d7c64049_1
        value_6 = local_t2p_l7_cf2c831fd4_0
        value_7 = "function " + value_6
        value_8 = value_7 + "() { [native code] }"
        value_9 = local_t2p_l9_48b1474cb7_2
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_f0a43e1124(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = value_12.clone() if value_12 is not None else None
                value_14 = _Cell(value_13)
                return value_11(value_14)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_f0a43e1124, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_f0a43e1124), (state, capture0,))
        value_15 = value_11(value_10)
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_4, value_5, value_8, False, True, value_15, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760 = False
def fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
    global _linked_fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760, unit_84ec445782d0, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760 = True
    try:
        value_3 = local_t2p_l10_bfb1783f2d_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser timer binding requires its source host realm identity", True)
        else:
            pass
        local_t2p_l12_ce5cecb714_6 = _Cell(0.0)
        local_t2p_l13_7c5e0b83ce_7 = _Cell(1.0)
        value_9 = _Vector([], 0)
        local_t2p_l14_1e0578a88a_9 = _Cell(value_9)
        value_11 = local_t2p_l14_1e0578a88a_9
        value_12 = value_11
        local_t2p_l15_c11a0aeb31_12 = _Cell(value_12)
        value_14 = _Vector([], 0)
        local_t2p_l16_0ee134e0ea_14 = _Cell(value_14)
        value_16 = local_t2p_l16_0ee134e0ea_14
        value_17 = value_16
        local_t2p_l17_abcbcd630c_17 = _Cell(value_17)
        value_19 = local_t2p_l11_3de17e38ad_1
        local_t2p_l18_8601e4b9fd_19 = _Cell(value_19)
        def value_21():
            def invoke(argument0):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75(state, _Cell(argument0))
            def clone():
                return value_21()
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75), (state, ))
        value_22 = value_21()
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(value_22)
        local_t2p_l19_4c1a73dcb3_23 = _Cell(value_23)
        value_25 = local_t2p_l19_4c1a73dcb3_23
        value_26 = value_25
        local_t2p_l20_414de710bd_26 = value_26
        value_28 = local_t2p_l10_bfb1783f2d_0
        value_29 = local_t2p_l18_8601e4b9fd_19
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l20_414de710bd_26
        value_32 = _Cell(value_31)
        def value_33(capture0, capture1):
            def invoke(argument2):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                value_36 = capture1._value if not capture1._state else capture1.get()
                value_37 = _Cell(value_36)
                return value_33(value_35, value_37)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1), (state, capture0, capture1,))
        value_38 = value_33(value_30, value_32)
        def value_39():
            def invoke():
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c(state)
            def clone():
                return value_39()
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c), (state, ))
        value_40 = value_39()
        value_41 = local_t2p_l12_ce5cecb714_6
        value_42 = _Cell(value_41)
        def value_43(capture0):
            def invoke():
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166(state, capture0)
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = _Cell(value_44)
                return value_43(value_45)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166), (state, capture0,))
        value_46 = value_43(value_42)
        value_47 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerScopedOwner_7058aa7368(state, value_28, value_38, value_40, value_46, True)
        local_t2p_l21_5df930dc86_47 = value_47
        value_49 = local_t2p_l15_c11a0aeb31_12
        value_50 = _Cell(value_49)
        def value_51(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817(state, capture0, _Cell(argument1))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _Cell(value_52)
                return value_51(value_53)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817), (state, capture0,))
        value_54 = value_51(value_50)
        local_t2p_l22_ac72df1520_54 = value_54
        value_56 = local_t2p_l15_c11a0aeb31_12
        value_57 = _Cell(value_56)
        def value_58(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b(state, capture0, _Cell(argument1))
            def clone():
                value_59 = capture0._value if not capture0._state else capture0.get()
                value_60 = _Cell(value_59)
                return value_58(value_60)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b), (state, capture0,))
        value_61 = value_58(value_57)
        local_t2p_l23_70c7383ef8_61 = value_61
        value_63 = local_t2p_l13_7c5e0b83ce_7
        value_64 = _Cell(value_63)
        value_65 = local_t2p_l23_70c7383ef8_61
        value_66 = _Cell(value_65)
        def value_67(capture0, capture1):
            def invoke():
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331(state, capture0, capture1)
            def clone():
                value_68 = capture0._value if not capture0._state else capture0.get()
                value_69 = _Cell(value_68)
                value_70 = capture1._value if not capture1._state else capture1.get()
                value_71 = value_70.clone() if value_70 is not None else None
                value_72 = _Cell(value_71)
                return value_67(value_69, value_72)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331), (state, capture0, capture1,))
        value_73 = value_67(value_64, value_66)
        local_t2p_l24_80c640f929_73 = value_73
        value_75 = local_t2p_l10_bfb1783f2d_0
        value_76 = _Cell(value_75)
        value_77 = local_t2p_l12_ce5cecb714_6
        value_78 = _Cell(value_77)
        value_79 = local_t2p_l13_7c5e0b83ce_7
        value_80 = _Cell(value_79)
        value_81 = local_t2p_l15_c11a0aeb31_12
        value_82 = _Cell(value_81)
        value_83 = local_t2p_l20_414de710bd_26
        value_84 = _Cell(value_83)
        value_85 = local_t2p_l21_5df930dc86_47
        value_86 = _Cell(value_85)
        value_87 = local_t2p_l22_ac72df1520_54
        value_88 = _Cell(value_87)
        value_89 = local_t2p_l24_80c640f929_73
        value_90 = _Cell(value_89)
        def value_91(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
            def invoke(argument8, argument9, argument10, argument11):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8), _Cell(argument9), _Cell(argument10), _Cell(argument11))
            def clone():
                value_92 = capture0._value if not capture0._state else capture0.get()
                value_93 = _storage._copy_e18b50ad06c684(value_92, True)
                value_94 = _Cell(value_93)
                value_95 = capture1._value if not capture1._state else capture1.get()
                value_96 = _Cell(value_95)
                value_97 = capture2._value if not capture2._state else capture2.get()
                value_98 = _Cell(value_97)
                value_99 = capture3._value if not capture3._state else capture3.get()
                value_100 = _Cell(value_99)
                value_101 = capture4._value if not capture4._state else capture4.get()
                value_102 = _Cell(value_101)
                value_103 = capture5._value if not capture5._state else capture5.get()
                value_104 = _Cell(value_103)
                value_105 = capture6._value if not capture6._state else capture6.get()
                value_106 = value_105.clone() if value_105 is not None else None
                value_107 = _Cell(value_106)
                value_108 = capture7._value if not capture7._state else capture7.get()
                value_109 = value_108.clone() if value_108 is not None else None
                value_110 = _Cell(value_109)
                return value_91(value_94, value_96, value_98, value_100, value_102, value_104, value_107, value_110)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
        value_111 = value_91(value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90)
        local_t2p_l25_e68f9c066f_111 = value_111
        value_113 = local_t2p_l10_bfb1783f2d_0
        value_114 = _Cell(value_113)
        value_115 = local_t2p_l15_c11a0aeb31_12
        value_116 = _Cell(value_115)
        value_117 = local_t2p_l21_5df930dc86_47
        value_118 = _Cell(value_117)
        value_119 = local_t2p_l22_ac72df1520_54
        value_120 = _Cell(value_119)
        def value_121(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_122 = capture0._value if not capture0._state else capture0.get()
                value_123 = _storage._copy_e18b50ad06c684(value_122, True)
                value_124 = _Cell(value_123)
                value_125 = capture1._value if not capture1._state else capture1.get()
                value_126 = _Cell(value_125)
                value_127 = capture2._value if not capture2._state else capture2.get()
                value_128 = _Cell(value_127)
                value_129 = capture3._value if not capture3._state else capture3.get()
                value_130 = value_129.clone() if value_129 is not None else None
                value_131 = _Cell(value_130)
                return value_121(value_124, value_126, value_128, value_131)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91), (state, capture0, capture1, capture2, capture3,))
        value_132 = value_121(value_114, value_116, value_118, value_120)
        local_t2p_l26_3953cfda15_132 = value_132
        value_134 = local_t2p_l21_5df930dc86_47
        value_135 = local_t2p_l20_414de710bd_26
        value_136 = local_t2p_l25_e68f9c066f_111
        value_137 = _Cell(value_136)
        def value_138(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_139 = capture0._value if not capture0._state else capture0.get()
                value_140 = value_139.clone() if value_139 is not None else None
                value_141 = _Cell(value_140)
                return value_138(value_141)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2), (state, capture0,))
        value_142 = value_138(value_137)
        value_143 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, "setTimeout", 1.0, value_142, True)
        value_144 = local_t2p_l26_3953cfda15_132
        value_145 = _Cell(value_144)
        def value_146(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_147 = capture0._value if not capture0._state else capture0.get()
                value_148 = value_147.clone() if value_147 is not None else None
                value_149 = _Cell(value_148)
                return value_146(value_149)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365), (state, capture0,))
        value_150 = value_146(value_145)
        value_151 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, "clearTimeout", 0.0, value_150, True)
        value_152 = local_t2p_l25_e68f9c066f_111
        value_153 = _Cell(value_152)
        def value_154(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_155 = capture0._value if not capture0._state else capture0.get()
                value_156 = value_155.clone() if value_155 is not None else None
                value_157 = _Cell(value_156)
                return value_154(value_157)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb), (state, capture0,))
        value_158 = value_154(value_153)
        value_159 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, "setInterval", 1.0, value_158, True)
        value_160 = local_t2p_l26_3953cfda15_132
        value_161 = _Cell(value_160)
        def value_162(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_163 = capture0._value if not capture0._state else capture0.get()
                value_164 = value_163.clone() if value_163 is not None else None
                value_165 = _Cell(value_164)
                return value_162(value_165)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82), (state, capture0,))
        value_166 = value_162(value_161)
        value_167 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, "clearInterval", 0.0, value_166, True)
        value_168 = local_t2p_l10_bfb1783f2d_0
        value_169 = _Cell(value_168)
        value_170 = local_t2p_l17_abcbcd630c_17
        value_171 = _Cell(value_170)
        value_172 = local_t2p_l18_8601e4b9fd_19
        value_173 = _Cell(value_172)
        value_174 = local_t2p_l20_414de710bd_26
        value_175 = _Cell(value_174)
        value_176 = local_t2p_l21_5df930dc86_47
        value_177 = _Cell(value_176)
        def value_178(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
            def clone():
                value_179 = capture0._value if not capture0._state else capture0.get()
                value_180 = _storage._copy_e18b50ad06c684(value_179, True)
                value_181 = _Cell(value_180)
                value_182 = capture1._value if not capture1._state else capture1.get()
                value_183 = _Cell(value_182)
                value_184 = capture2._value if not capture2._state else capture2.get()
                value_185 = _Cell(value_184)
                value_186 = capture3._value if not capture3._state else capture3.get()
                value_187 = _Cell(value_186)
                value_188 = capture4._value if not capture4._state else capture4.get()
                value_189 = _Cell(value_188)
                return value_178(value_181, value_183, value_185, value_187, value_189)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6), (state, capture0, capture1, capture2, capture3, capture4,))
        value_190 = value_178(value_169, value_171, value_173, value_175, value_177)
        value_191 = fn_t2p_rt_browser_timers_ts_method_1961____cc99bb9895(state, "queueMicrotask", 1.0, value_190, True)
        value_192 = local_t2p_l15_c11a0aeb31_12
        value_193 = _Cell(value_192)
        value_194 = local_t2p_l17_abcbcd630c_17
        value_195 = _Cell(value_194)
        value_196 = local_t2p_l18_8601e4b9fd_19
        value_197 = _Cell(value_196)
        value_198 = local_t2p_l20_414de710bd_26
        value_199 = _Cell(value_198)
        value_200 = local_t2p_l21_5df930dc86_47
        value_201 = _Cell(value_200)
        def value_202(capture0, capture1, capture2, capture3, capture4):
            def invoke():
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece(state, capture0, capture1, capture2, capture3, capture4)
            def clone():
                value_203 = capture0._value if not capture0._state else capture0.get()
                value_204 = _Cell(value_203)
                value_205 = capture1._value if not capture1._state else capture1.get()
                value_206 = _Cell(value_205)
                value_207 = capture2._value if not capture2._state else capture2.get()
                value_208 = _Cell(value_207)
                value_209 = capture3._value if not capture3._state else capture3.get()
                value_210 = _Cell(value_209)
                value_211 = capture4._value if not capture4._state else capture4.get()
                value_212 = _Cell(value_211)
                return value_202(value_204, value_206, value_208, value_210, value_212)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece), (state, capture0, capture1, capture2, capture3, capture4,))
        value_213 = value_202(value_193, value_195, value_197, value_199, value_201)
        value_214 = Type_t2p_rt_browser_timers_ts_JsBrowserTimers_3ac6c6cfd5(value_134, value_135, value_143, value_151, value_159, value_167, value_191, value_213)
        local_t2p_l27_bbe1d21ecf_214 = _Cell(value_214)
        value_216 = local_t2p_l27_bbe1d21ecf_214
        value_217 = value_216
        return value_217
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_timers_ts_jsBrowserTimers_dc248a899b(state, local_t2p_l28_fa5f01525c_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_jsBrowserTimers_dc248a899b"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
    try:
        value_2 = local_t2p_l28_fa5f01525c_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4.invoke()
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_f0a43e1124(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3, local_t2p_l33_2273933e52_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_f0a43e1124"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
        local_t2p_l32_adacdc6612_3 = local_t2p_l32_adacdc6612_3._value if not local_t2p_l32_adacdc6612_3._state else local_t2p_l32_adacdc6612_3.get()
        local_t2p_l33_2273933e52_4 = local_t2p_l33_2273933e52_4._value if not local_t2p_l33_2273933e52_4._state else local_t2p_l33_2273933e52_4.get()
    try:
        value_6 = local_t2p_l29_4c5d1997b2_0
        value_7 = local_t2p_l32_adacdc6612_3
        value_8 = local_t2p_l33_2273933e52_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_9 = value_6.invoke(value_7, value_8)
        return value_9
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75(state, local_t2p_l34_ff37ecc8ca_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_65936b0c75"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
    try:
        value_2 = local_t2p_l34_ff37ecc8ca_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2.invoke()
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
        local_t2p_l36_817f2a98e4_1 = local_t2p_l36_817f2a98e4_1._value if not local_t2p_l36_817f2a98e4_1._state else local_t2p_l36_817f2a98e4_1.get()
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90 = True
    try:
        value_3 = local_t2p_l35_b2aa569bbd_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = local_t2p_l36_817f2a98e4_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_2_0fbdd076d1"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
        local_t2p_l38_1ba6fabe56_1 = local_t2p_l38_1ba6fabe56_1._value if not local_t2p_l38_1ba6fabe56_1._state else local_t2p_l38_1ba6fabe56_1.get()
        local_t2p_l39_f5e4bdac94_2 = local_t2p_l39_f5e4bdac94_2._value if not local_t2p_l39_f5e4bdac94_2._state else local_t2p_l39_f5e4bdac94_2.get()
    try:
        value_4 = local_t2p_l38_1ba6fabe56_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        value_7 = local_t2p_l37_91a9f6584d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l39_f5e4bdac94_2
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke():
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90(state, capture0, capture1)
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                return value_11(value_13, value_16)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_21511a4f90), (state, capture0, capture1,))
        value_17 = value_11(value_8, value_10)
        if value_6 is None:
            raise PortableFault(1, None)
        value_18 = value_6.invoke(value_17)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c(state) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_9cc616f05c"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166(state, local_t2p_l40_8779ef86a9_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_a649260166"
    if not _by_value:
        local_t2p_l40_8779ef86a9_0 = local_t2p_l40_8779ef86a9_0._value if not local_t2p_l40_8779ef86a9_0._state else local_t2p_l40_8779ef86a9_0.get()
    try:
        value_2 = local_t2p_l40_8779ef86a9_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_2._value = 0.0
        value_2._state = 0
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817"
    if not _by_value:
        local_t2p_l41_2e65edf862_0 = local_t2p_l41_2e65edf862_0._value if not local_t2p_l41_2e65edf862_0._state else local_t2p_l41_2e65edf862_0.get()
        local_t2p_l42_cf6373f4d7_1 = local_t2p_l42_cf6373f4d7_1._value if not local_t2p_l42_cf6373f4d7_1._state else local_t2p_l42_cf6373f4d7_1.get()
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_30fd430817 = True
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l42_cf6373f4d7_1
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        if value_3 is not None:
            raise value_3
        value_4._cell(4).value = False
        value_8 = _Vector([], 0)
        local_t2p_l43_afdf41e8b9_8 = _Cell(value_8)
        value_10 = local_t2p_l43_afdf41e8b9_8
        value_11 = value_10
        local_t2p_l44_98e87f3811_11 = value_11
        local_t2p_l45_43479e4ff3_12 = 0.0
        while True:
            value_14 = local_t2p_l45_43479e4ff3_12
            value_15 = local_t2p_l41_2e65edf862_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_14 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l41_2e65edf862_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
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
                value_29 = value_25.cells[value_28]
                value_29 = value_29._value if not value_29._state else value_29.get()
                value_30 = local_t2p_l42_cf6373f4d7_1
                value_31 = _reference_identity(value_29) != _reference_identity(value_30)
                if value_31:
                    value_32 = local_t2p_l44_98e87f3811_11
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l41_2e65edf862_0
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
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
                    value_40 = value_36.cells[value_39]
                    value_40 = value_40._value if not value_40._state else value_40.get()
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
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_43 = local_t2p_l45_43479e4ff3_12
                value_44 = value_43 + 1.0
                local_t2p_l45_43479e4ff3_12 = value_44
            except _Continue:
                continue
            except _Break:
                break
        value_45 = local_t2p_l41_2e65edf862_0
        value_46 = local_t2p_l44_98e87f3811_11
        if value_45 is None:
            raise PortableFault(1, None)
        value_45._value = value_46
        value_45._state = 0
        value_47 = None
        try:
            value_49 = local_t2p_l42_cf6373f4d7_1
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_48 = value_50
        except PortableFault as value_51:
            value_47 = value_51
            value_48 = None
        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        if value_47 is not None:
            raise value_47
        value_48._cell(8).value = value_52
        value_53 = None
        try:
            value_55 = local_t2p_l42_cf6373f4d7_1
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_54 = value_56
        except PortableFault as value_57:
            value_53 = value_57
            value_54 = None
        value_58 = _Vector([], 0)
        local_t2p_l46_1d7e83e9bb_58 = _Cell(value_58)
        value_60 = local_t2p_l46_1d7e83e9bb_58
        value_61 = value_60
        if value_53 is not None:
            raise value_53
        value_54._cell(9).value = value_61
        value_62 = None
        try:
            value_64 = local_t2p_l42_cf6373f4d7_1
            if value_64 is None:
                raise PortableFault(1, None)
            value_65 = value_64._value if not value_64._state else value_64.get()
            value_63 = value_65
        except PortableFault as value_66:
            value_62 = value_66
            value_63 = None
        value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        if value_62 is not None:
            raise value_62
        value_63._cell(10).value = value_67
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_315fc6651b"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
    try:
        local_t2p_l49_dfa465f779_2 = 0.0
        while True:
            value_4 = local_t2p_l49_dfa465f779_2
            value_5 = local_t2p_l47_e24738c294_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = len(value_7.cells)
            value_9 = int(value_8) & ((1 << 64) - 1)
            value_10 = float(value_9)
            value_11 = value_4 < value_10
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = local_t2p_l47_e24738c294_0
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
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
                value_19 = value_15.cells[value_18]
                value_19 = value_19._value if not value_19._state else value_19.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = local_t2p_l48_6e13c3f6c3_1
                value_23 = value_21 == value_22
                if value_23:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_24 = local_t2p_l49_dfa465f779_2
                value_25 = value_24 + 1.0
                local_t2p_l49_dfa465f779_2 = value_25
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
        local_t2p_l51_495981ac44_1 = local_t2p_l51_495981ac44_1._value if not local_t2p_l51_495981ac44_1._state else local_t2p_l51_495981ac44_1.get()
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_1c29f4d331 = True
    try:
        value_3 = local_t2p_l50_a93244f920_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        local_t2p_l52_4223434bf1_4 = value_4
        while True:
            value_6 = True
            if not value_6:
                break
            try:
                value_7 = local_t2p_l51_495981ac44_1
                value_8 = local_t2p_l52_4223434bf1_4
                if value_7 is None:
                    raise PortableFault(1, None)
                value_9 = value_7.invoke(value_8)
                value_10 = not (value_9)
                if value_10:
                    value_11 = local_t2p_l52_4223434bf1_4
                    return value_11
                else:
                    pass
                value_12 = local_t2p_l52_4223434bf1_4
                value_13 = value_12 == 2147483647.0
                if value_13:
                    value_14 = 1.0
                else:
                    value_15 = local_t2p_l52_4223434bf1_4
                    value_16 = value_15 + 1.0
                    value_14 = value_16
                local_t2p_l52_4223434bf1_4 = value_14
                value_17 = local_t2p_l52_4223434bf1_4
                value_18 = local_t2p_l50_a93244f920_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = value_17 == value_19
                if value_20:
                    value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser timer handle domain is exhausted", True)
                    return 0.0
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
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c"
    if not _by_value:
        local_t2p_l53_5fc9cb59f5_0 = local_t2p_l53_5fc9cb59f5_0._value if not local_t2p_l53_5fc9cb59f5_0._state else local_t2p_l53_5fc9cb59f5_0.get()
        local_t2p_l54_0591951947_1 = local_t2p_l54_0591951947_1._value if not local_t2p_l54_0591951947_1._state else local_t2p_l54_0591951947_1.get()
        local_t2p_l55_88de113ff7_2 = local_t2p_l55_88de113ff7_2._value if not local_t2p_l55_88de113ff7_2._state else local_t2p_l55_88de113ff7_2.get()
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c = True
    try:
        value_4 = local_t2p_l54_0591951947_1
        value_5 = local_t2p_l53_5fc9cb59f5_0
        value_6 = local_t2p_l55_88de113ff7_2
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_4, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, local_t2p_l60_9f8a8b22eb_4, local_t2p_l61_2f58a2b6a6_5, local_t2p_l62_b3013a9588_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
        local_t2p_l58_6c79e4146d_2 = local_t2p_l58_6c79e4146d_2._value if not local_t2p_l58_6c79e4146d_2._state else local_t2p_l58_6c79e4146d_2.get()
        local_t2p_l59_1390630493_3 = local_t2p_l59_1390630493_3._value if not local_t2p_l59_1390630493_3._state else local_t2p_l59_1390630493_3.get()
        local_t2p_l60_9f8a8b22eb_4 = local_t2p_l60_9f8a8b22eb_4._value if not local_t2p_l60_9f8a8b22eb_4._state else local_t2p_l60_9f8a8b22eb_4.get()
        local_t2p_l61_2f58a2b6a6_5 = local_t2p_l61_2f58a2b6a6_5._value if not local_t2p_l61_2f58a2b6a6_5._state else local_t2p_l61_2f58a2b6a6_5.get()
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f, unit_84ec445782d0, unit_8e554d95005e, unit_a78072f8293c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_web.runtime.units.runtime_source import browser_timer_phase_871e53ae17 as unit_a78072f8293c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f = True
    try:
        value_8 = local_t2p_l60_9f8a8b22eb_4
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
        value_11 = not (value_10)
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l58_6c79e4146d_2
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
            value_12 = value_15
        if value_12:
            value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_16
        else:
            pass
        value_17 = local_t2p_l56_3eec12e389_0
        value_18 = local_t2p_l60_9f8a8b22eb_4
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
        if value_17 is None:
            raise PortableFault(1, None)
        value_17._value = value_20
        value_17._state = 0
        value_21 = local_t2p_l60_9f8a8b22eb_4
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[8].get() if value_22._addressed & (1 << 8) else value_22._fields[8])
        local_t2p_l63_db453540ac_23 = value_23
        value_25 = local_t2p_l60_9f8a8b22eb_4
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[9].get() if value_26._addressed & (1 << 9) else value_26._fields[9])
        local_t2p_l64_adcd6ff785_27 = value_27
        value_29 = local_t2p_l60_9f8a8b22eb_4
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
        if value_31:
            value_32 = local_t2p_l60_9f8a8b22eb_4
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
            value_35 = _Cell(value_34)
            value_36 = local_t2p_l56_3eec12e389_0
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d(state, value_35, value_37, True)
            local_t2p_l65_f9c133897b_38 = value_38
            value_40 = local_t2p_l60_9f8a8b22eb_4
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = (value_41._fields[7].get() if value_41._addressed & (1 << 7) else value_41._fields[7])
            value_43 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state)
            value_44 = local_t2p_l60_9f8a8b22eb_4
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = (value_45._fields[6].get() if value_45._addressed & (1 << 6) else value_45._fields[6])
            value_47 = local_t2p_l65_f9c133897b_38
            value_48 = unit_a78072f8293c.fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de(state, value_42, value_43, value_46, value_47, True)
            local_t2p_l66_5e235f308e_48 = value_48
            value_50 = None
            try:
                value_52 = local_t2p_l60_9f8a8b22eb_4
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_51 = value_53
            except PortableFault as value_54:
                value_50 = value_54
                value_51 = None
            value_55 = local_t2p_l65_f9c133897b_38
            if value_50 is not None:
                raise value_50
            value_51._cell(6).value = value_55
            value_56 = None
            try:
                value_58 = local_t2p_l60_9f8a8b22eb_4
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_57 = value_59
            except PortableFault as value_60:
                value_56 = value_60
                value_57 = None
            value_61 = local_t2p_l66_5e235f308e_48
            if value_56 is not None:
                raise value_56
            value_57._cell(7).value = value_61
            value_62 = None
            try:
                value_64 = local_t2p_l60_9f8a8b22eb_4
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_63 = value_65
            except PortableFault as value_66:
                value_62 = value_66
                value_63 = None
            value_67 = local_t2p_l56_3eec12e389_0
            if value_67 is None:
                raise PortableFault(1, None)
            value_68 = value_67._value if not value_67._state else value_67.get()
            value_69 = value_68 + 1.0
            if value_62 is not None:
                raise value_62
            value_63._cell(5).value = value_69
            value_70 = None
            try:
                value_72 = local_t2p_l60_9f8a8b22eb_4
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_71 = value_73
            except PortableFault as value_74:
                value_70 = value_74
                value_71 = None
            value_75 = local_t2p_l58_6c79e4146d_2
            value_76 = local_t2p_l60_9f8a8b22eb_4
            if value_76 is None:
                raise PortableFault(1, None)
            value_77 = value_76._value if not value_76._state else value_76.get()
            value_78 = (value_77._fields[10].get() if value_77._addressed & (1 << 10) else value_77._fields[10])
            value_79 = local_t2p_l66_5e235f308e_48
            value_80 = _Vector([], 0)
            local_t2p_l67_c324e1f797_80 = _Cell(value_80)
            value_82 = local_t2p_l67_c324e1f797_80
            value_83 = value_82
            value_84 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8(state, value_75, value_78, value_79, value_83, True)
            if value_70 is not None:
                raise value_70
            value_71._cell(3).value = value_84
        else:
            value_85 = local_t2p_l59_1390630493_3
            value_86 = local_t2p_l60_9f8a8b22eb_4
            if value_85 is None:
                raise PortableFault(1, None)
            value_87 = value_85.invoke(value_86)
        value_88 = local_t2p_l57_b6d032597d_1
        if value_88 is None:
            raise PortableFault(1, None)
        value_89 = value_88._value if not value_88._state else value_88.get()
        value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
        value_91 = local_t2p_l61_2f58a2b6a6_5
        value_92 = _Cell(value_91)
        value_93 = local_t2p_l63_db453540ac_23
        value_94 = _Cell(value_93)
        value_95 = local_t2p_l64_adcd6ff785_27
        value_96 = _Cell(value_95)
        def value_97(capture0, capture1, capture2):
            def invoke():
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c(state, capture0, capture1, capture2)
            def clone():
                value_98 = capture0._value if not capture0._state else capture0.get()
                value_99 = _storage._copy_e18b50ad06c684(value_98, True)
                value_100 = _Cell(value_99)
                value_101 = capture1._value if not capture1._state else capture1.get()
                value_102 = _storage._copy_e18b50ad06c684(value_101, True)
                value_103 = _Cell(value_102)
                value_104 = capture2._value if not capture2._state else capture2.get()
                value_105 = _Cell(value_104)
                return value_97(value_100, value_103, value_105)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_af9b22d46c), (state, capture0, capture1, capture2,))
        value_106 = value_97(value_92, value_94, value_96)
        if value_90 is None:
            raise PortableFault(1, None)
        value_107 = value_90.invoke(value_106)
        return value_107
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, local_t2p_l72_8a8b358134_4, local_t2p_l73_0c46b7f83c_5, local_t2p_l74_dfd2936577_6, local_t2p_l75_8904cfc5f1_7, local_t2p_l76_7abea40ec6_8, local_t2p_l77_93acd82ba8_9, local_t2p_l78_74f2c69a00_10, local_t2p_l79_e582939d8a_11, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
        local_t2p_l69_b7c6e616fa_1 = local_t2p_l69_b7c6e616fa_1._value if not local_t2p_l69_b7c6e616fa_1._state else local_t2p_l69_b7c6e616fa_1.get()
        local_t2p_l70_df915044d4_2 = local_t2p_l70_df915044d4_2._value if not local_t2p_l70_df915044d4_2._state else local_t2p_l70_df915044d4_2.get()
        local_t2p_l71_410ee583b3_3 = local_t2p_l71_410ee583b3_3._value if not local_t2p_l71_410ee583b3_3._state else local_t2p_l71_410ee583b3_3.get()
        local_t2p_l72_8a8b358134_4 = local_t2p_l72_8a8b358134_4._value if not local_t2p_l72_8a8b358134_4._state else local_t2p_l72_8a8b358134_4.get()
        local_t2p_l73_0c46b7f83c_5 = local_t2p_l73_0c46b7f83c_5._value if not local_t2p_l73_0c46b7f83c_5._state else local_t2p_l73_0c46b7f83c_5.get()
        local_t2p_l74_dfd2936577_6 = local_t2p_l74_dfd2936577_6._value if not local_t2p_l74_dfd2936577_6._state else local_t2p_l74_dfd2936577_6.get()
        local_t2p_l75_8904cfc5f1_7 = local_t2p_l75_8904cfc5f1_7._value if not local_t2p_l75_8904cfc5f1_7._state else local_t2p_l75_8904cfc5f1_7.get()
        local_t2p_l76_7abea40ec6_8 = local_t2p_l76_7abea40ec6_8._value if not local_t2p_l76_7abea40ec6_8._state else local_t2p_l76_7abea40ec6_8.get()
        local_t2p_l77_93acd82ba8_9 = local_t2p_l77_93acd82ba8_9._value if not local_t2p_l77_93acd82ba8_9._state else local_t2p_l77_93acd82ba8_9.get()
        local_t2p_l78_74f2c69a00_10 = local_t2p_l78_74f2c69a00_10._value if not local_t2p_l78_74f2c69a00_10._state else local_t2p_l78_74f2c69a00_10.get()
        local_t2p_l79_e582939d8a_11 = local_t2p_l79_e582939d8a_11._value if not local_t2p_l79_e582939d8a_11._state else local_t2p_l79_e582939d8a_11.get()
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24, unit_51fda80c043a, unit_84ec445782d0, unit_8bbb157562b1, unit_8e554d95005e, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_3_d83dcadf24 = True
    try:
        value_13 = local_t2p_l77_93acd82ba8_9
        value_14 = local_t2p_l68_7c1e8a52bd_0
        value_15 = fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569(state, value_13, value_14, True)
        value_16 = local_t2p_l78_74f2c69a00_10
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = len(value_17.cells)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = float(value_19)
        value_21 = value_20 == 0.0
        if value_21:
            value_22 = local_t2p_l76_7abea40ec6_8
            value_23 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, value_22, True)
            value_24 = value_23 + "1 argument required, but only 0 present."
            value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_24, True)
            return value_25
        else:
            pass
        value_26 = local_t2p_l78_74f2c69a00_10
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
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
        value_30 = value_27.cells[value_29]
        value_30 = value_30._value if not value_30._state else value_30.get()
        local_t2p_l80_57d75c6e32_30 = value_30
        value_32 = local_t2p_l80_57d75c6e32_30
        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_32, True)
        local_t2p_l81_ac80d6242e_33 = value_33
        value_35 = local_t2p_l81_ac80d6242e_33
        value_36 = not (value_35)
        if value_36:
            value_37 = local_t2p_l80_57d75c6e32_30
            value_38 = local_t2p_l76_7abea40ec6_8
            value_39 = fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391(state, value_37, "string", value_38, True)
            value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_39, True)
        else:
            pass
        value_41 = local_t2p_l78_74f2c69a00_10
        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_41, 1.0, True)
        value_43 = local_t2p_l76_7abea40ec6_8
        value_44 = fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391(state, value_42, "number", value_43, True)
        value_45 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb(state, value_44, True)
        local_t2p_l82_620cd159b2_45 = value_45
        value_47 = local_t2p_l73_0c46b7f83c_5
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = (value_48._fields[3].get() if value_48._addressed & (1 << 3) else value_48._fields[3])
        if value_49:
            value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
            return value_50
        else:
            pass
        value_51 = local_t2p_l81_ac80d6242e_33
        value_52 = not (value_51)
        if value_52:
            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser timer string handlers need runtime compilation and original document policy", True)
            return value_53
        else:
            pass
        value_54 = local_t2p_l82_620cd159b2_45
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l69_b7c6e616fa_1
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d(state, value_55, value_57, True)
        local_t2p_l83_8862fa430a_58 = value_58
        value_60 = local_t2p_l69_b7c6e616fa_1
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = value_61 + 1.0
        local_t2p_l84_b80febd6a6_62 = value_62
        value_64 = _Vector([], 0)
        local_t2p_l85_d19e62c43f_64 = _Cell(value_64)
        value_66 = local_t2p_l85_d19e62c43f_64
        value_67 = value_66
        local_t2p_l86_e42fdd540d_67 = value_67
        local_t2p_l87_b8501ed3b0_68 = 2.0
        while True:
            value_70 = local_t2p_l87_b8501ed3b0_68
            value_71 = local_t2p_l78_74f2c69a00_10
            if value_71 is None:
                raise PortableFault(1, None)
            value_72 = value_71._value if not value_71._state else value_71.get()
            value_73 = len(value_72.cells)
            value_74 = int(value_73) & ((1 << 64) - 1)
            value_75 = float(value_74)
            value_76 = value_70 < value_75
            value_77 = value_76
            if not value_77:
                break
            try:
                value_78 = local_t2p_l86_e42fdd540d_67
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = local_t2p_l78_74f2c69a00_10
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80._value if not value_80._state else value_80.get()
                value_82 = local_t2p_l87_b8501ed3b0_68
                value_83 = value_82
                if math.isnan(value_83):
                    value_83 = 0
                elif math.isinf(value_83):
                    value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                else:
                    value_83 = int(value_83)
                value_84 = int(value_83) & ((1 << 64) - 1)
                if value_84 < 0 or value_84 >= len(value_81.cells):
                    raise PortableFault(1, None)
                value_85 = value_81.cells[value_84]
                value_85 = value_85._value if not value_85._state else value_85.get()
                value_86 = value_79.capacity
                try:
                    value_79.cells.append(_Cell(value_85))
                    value_87 = len(value_79.cells)
                    value_79.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
                    if value_79.capacity != value_86:
                        value_79.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_88 = local_t2p_l87_b8501ed3b0_68
                value_89 = value_88 + 1.0
                local_t2p_l87_b8501ed3b0_68 = value_89
            except _Continue:
                continue
            except _Break:
                break
        value_90 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state)
        value_91 = local_t2p_l83_8862fa430a_58
        value_92 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539(state, value_90, value_91, True)
        local_t2p_l88_53a4f681e3_92 = value_92
        value_94 = local_t2p_l75_8904cfc5f1_7
        if value_94 is None:
            raise PortableFault(1, None)
        value_95 = value_94.invoke()
        local_t2p_l89_8ab40717a2_95 = value_95
        value_97 = local_t2p_l89_8ab40717a2_95
        value_98 = local_t2p_l79_e582939d8a_11
        value_99 = local_t2p_l82_620cd159b2_45
        value_100 = local_t2p_l84_b80febd6a6_62
        value_101 = local_t2p_l83_8862fa430a_58
        value_102 = local_t2p_l88_53a4f681e3_92
        value_103 = local_t2p_l80_57d75c6e32_30
        value_104 = local_t2p_l86_e42fdd540d_67
        value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_106 = Type_t2p_rt_browser_timers_ts_BrowserTimer_10_dbeee74492(value_97, value_98, value_99, 0.0, True, value_100, value_101, value_102, value_103, value_104, value_105)
        local_t2p_l90_7eadb0def4_106 = _Cell(value_106)
        value_108 = local_t2p_l90_7eadb0def4_106
        value_109 = value_108
        local_t2p_l91_73f9084c56_109 = value_109
        value_111 = None
        try:
            value_113 = local_t2p_l91_73f9084c56_109
            if value_113 is None:
                raise PortableFault(1, None)
            value_114 = value_113._value if not value_113._state else value_113.get()
            value_112 = value_114
        except PortableFault as value_115:
            value_111 = value_115
            value_112 = None
        value_116 = local_t2p_l69_b7c6e616fa_1
        value_117 = _Cell(value_116)
        value_118 = local_t2p_l72_8a8b358134_4
        value_119 = _Cell(value_118)
        value_120 = local_t2p_l73_0c46b7f83c_5
        value_121 = _Cell(value_120)
        value_122 = local_t2p_l74_dfd2936577_6
        value_123 = _Cell(value_122)
        value_124 = local_t2p_l91_73f9084c56_109
        value_125 = _Cell(value_124)
        def value_126(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
            def clone():
                value_127 = capture0._value if not capture0._state else capture0.get()
                value_128 = _Cell(value_127)
                value_129 = capture1._value if not capture1._state else capture1.get()
                value_130 = _Cell(value_129)
                value_131 = capture2._value if not capture2._state else capture2.get()
                value_132 = _Cell(value_131)
                value_133 = capture3._value if not capture3._state else capture3.get()
                value_134 = value_133.clone() if value_133 is not None else None
                value_135 = _Cell(value_134)
                value_136 = capture4._value if not capture4._state else capture4.get()
                value_137 = _Cell(value_136)
                return value_126(value_128, value_130, value_132, value_135, value_137)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_5_7c7ccbd29f), (state, capture0, capture1, capture2, capture3, capture4,))
        value_138 = value_126(value_117, value_119, value_121, value_123, value_125)
        value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_138, True)
        if value_111 is not None:
            raise value_111
        value_112._cell(10).value = value_139
        value_140 = None
        try:
            value_142 = local_t2p_l91_73f9084c56_109
            if value_142 is None:
                raise PortableFault(1, None)
            value_143 = value_142._value if not value_142._state else value_142.get()
            value_141 = value_143
        except PortableFault as value_144:
            value_140 = value_144
            value_141 = None
        value_145 = local_t2p_l73_0c46b7f83c_5
        value_146 = local_t2p_l91_73f9084c56_109
        if value_146 is None:
            raise PortableFault(1, None)
        value_147 = value_146._value if not value_146._state else value_146.get()
        value_148 = (value_147._fields[10].get() if value_147._addressed & (1 << 10) else value_147._fields[10])
        value_149 = local_t2p_l88_53a4f681e3_92
        value_150 = _Vector([], 0)
        local_t2p_l92_887e886a3b_150 = _Cell(value_150)
        value_152 = local_t2p_l92_887e886a3b_150
        value_153 = value_152
        value_154 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8(state, value_145, value_148, value_149, value_153, True)
        if value_140 is not None:
            raise value_140
        value_141._cell(3).value = value_154
        value_155 = local_t2p_l71_410ee583b3_3
        if value_155 is None:
            raise PortableFault(1, None)
        value_156 = value_155._value if not value_155._state else value_155.get()
        if value_156 is None:
            raise PortableFault(1, None)
        value_157 = value_156._value if not value_156._state else value_156.get()
        value_158 = local_t2p_l91_73f9084c56_109
        value_159 = value_157.capacity
        try:
            value_157.cells.append(_Cell(value_158))
            value_160 = len(value_157.cells)
            value_157.capacity = value_159 if value_160 <= value_159 else max(value_160, max(1, value_159 * 2))
            if value_157.capacity != value_159:
                value_157.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_161 = local_t2p_l70_df915044d4_2
        value_162 = local_t2p_l89_8ab40717a2_95
        value_163 = value_162 == 2147483647.0
        if value_163:
            value_164 = 1.0
        else:
            value_165 = local_t2p_l89_8ab40717a2_95
            value_166 = value_165 + 1.0
            value_164 = value_166
        if value_161 is None:
            raise PortableFault(1, None)
        value_161._value = value_164
        value_161._state = 0
        value_167 = local_t2p_l89_8ab40717a2_95
        value_168 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_167, True)
        return value_168
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2, local_t2p_l96_15cb31a92e_3, local_t2p_l97_710aa6b62f_4, local_t2p_l98_fb80d8a83a_5, local_t2p_l99_92f082e013_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91"
    if not _by_value:
        local_t2p_l93_bae8f70828_0 = local_t2p_l93_bae8f70828_0._value if not local_t2p_l93_bae8f70828_0._state else local_t2p_l93_bae8f70828_0.get()
        local_t2p_l94_457d2acd90_1 = local_t2p_l94_457d2acd90_1._value if not local_t2p_l94_457d2acd90_1._state else local_t2p_l94_457d2acd90_1.get()
        local_t2p_l95_83189293b8_2 = local_t2p_l95_83189293b8_2._value if not local_t2p_l95_83189293b8_2._state else local_t2p_l95_83189293b8_2.get()
        local_t2p_l96_15cb31a92e_3 = local_t2p_l96_15cb31a92e_3._value if not local_t2p_l96_15cb31a92e_3._state else local_t2p_l96_15cb31a92e_3.get()
        local_t2p_l97_710aa6b62f_4 = local_t2p_l97_710aa6b62f_4._value if not local_t2p_l97_710aa6b62f_4._state else local_t2p_l97_710aa6b62f_4.get()
        local_t2p_l98_fb80d8a83a_5 = local_t2p_l98_fb80d8a83a_5._value if not local_t2p_l98_fb80d8a83a_5._state else local_t2p_l98_fb80d8a83a_5.get()
        local_t2p_l99_92f082e013_6 = local_t2p_l99_92f082e013_6._value if not local_t2p_l99_92f082e013_6._state else local_t2p_l99_92f082e013_6.get()
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91, unit_51fda80c043a, unit_84ec445782d0, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_c8c0b91e91 = True
    try:
        value_8 = local_t2p_l98_fb80d8a83a_5
        value_9 = local_t2p_l93_bae8f70828_0
        value_10 = fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569(state, value_8, value_9, True)
        value_11 = local_t2p_l99_92f082e013_6
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l97_710aa6b62f_4
        value_14 = fn_t2p_rt_browser_timers_ts_primitive_1430__b5edc66391(state, value_12, "number", value_13, True)
        value_15 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb(state, value_14, True)
        local_t2p_l100_b145b592de_15 = value_15
        local_t2p_l101_11840e347f_16 = 0.0
        while True:
            value_18 = local_t2p_l101_11840e347f_16
            value_19 = local_t2p_l94_457d2acd90_1
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_18 < value_24
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = local_t2p_l94_457d2acd90_1
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l101_11840e347f_16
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
                value_33 = value_29.cells[value_32]
                value_33 = value_33._value if not value_33._state else value_33.get()
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                value_36 = local_t2p_l100_b145b592de_15
                value_37 = value_35 == value_36
                if value_37:
                    value_38 = local_t2p_l94_457d2acd90_1
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = local_t2p_l101_11840e347f_16
                    value_42 = value_41
                    if math.isnan(value_42):
                        value_42 = 0
                    elif math.isinf(value_42):
                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                    else:
                        value_42 = int(value_42)
                    value_43 = int(value_42) & ((1 << 64) - 1)
                    if value_43 < 0 or value_43 >= len(value_40.cells):
                        raise PortableFault(1, None)
                    value_44 = value_40.cells[value_43]
                    value_44 = value_44._value if not value_44._state else value_44.get()
                    local_t2p_l102_cfdbf1cea5_44 = value_44
                    value_46 = local_t2p_l95_83189293b8_2
                    value_47 = local_t2p_l102_cfdbf1cea5_44
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = (value_48._fields[3].get() if value_48._addressed & (1 << 3) else value_48._fields[3])
                    value_50 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerClear_7296__7d5e1eead4(state, value_46, value_49, True)
                    value_51 = local_t2p_l96_15cb31a92e_3
                    value_52 = local_t2p_l102_cfdbf1cea5_44
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_53 = value_51.invoke(value_52)
                    raise _Break()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_54 = local_t2p_l101_11840e347f_16
                value_55 = value_54 + 1.0
                local_t2p_l101_11840e347f_16 = value_55
            except _Continue:
                continue
            except _Break:
                break
        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_56
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_d805accad2"
    if not _by_value:
        local_t2p_l103_c6600a5705_0 = local_t2p_l103_c6600a5705_0._value if not local_t2p_l103_c6600a5705_0._state else local_t2p_l103_c6600a5705_0.get()
        local_t2p_l104_7e36effbcb_1 = local_t2p_l104_7e36effbcb_1._value if not local_t2p_l104_7e36effbcb_1._state else local_t2p_l104_7e36effbcb_1.get()
        local_t2p_l105_94afa48e74_2 = local_t2p_l105_94afa48e74_2._value if not local_t2p_l105_94afa48e74_2._state else local_t2p_l105_94afa48e74_2.get()
    try:
        value_4 = local_t2p_l103_c6600a5705_0
        value_5 = local_t2p_l104_7e36effbcb_1
        value_6 = local_t2p_l105_94afa48e74_2
        if value_4 is None:
            raise PortableFault(1, None)
        value_7 = value_4.invoke("setTimeout", value_5, value_6, False)
        return value_7
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_af9fb0c365"
    if not _by_value:
        local_t2p_l106_ce297db04e_0 = local_t2p_l106_ce297db04e_0._value if not local_t2p_l106_ce297db04e_0._state else local_t2p_l106_ce297db04e_0.get()
        local_t2p_l107_4e12ac27c8_1 = local_t2p_l107_4e12ac27c8_1._value if not local_t2p_l107_4e12ac27c8_1._state else local_t2p_l107_4e12ac27c8_1.get()
        local_t2p_l108_d9cd7b3475_2 = local_t2p_l108_d9cd7b3475_2._value if not local_t2p_l108_d9cd7b3475_2._state else local_t2p_l108_d9cd7b3475_2.get()
    try:
        value_4 = local_t2p_l106_ce297db04e_0
        value_5 = local_t2p_l107_4e12ac27c8_1
        value_6 = local_t2p_l108_d9cd7b3475_2
        if value_4 is None:
            raise PortableFault(1, None)
        value_7 = value_4.invoke("clearTimeout", value_5, value_6)
        return value_7
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_f62f6540bb"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
        local_t2p_l110_ea352cdc7a_1 = local_t2p_l110_ea352cdc7a_1._value if not local_t2p_l110_ea352cdc7a_1._state else local_t2p_l110_ea352cdc7a_1.get()
        local_t2p_l111_90fcc95819_2 = local_t2p_l111_90fcc95819_2._value if not local_t2p_l111_90fcc95819_2._state else local_t2p_l111_90fcc95819_2.get()
    try:
        value_4 = local_t2p_l109_9cb708f1bd_0
        value_5 = local_t2p_l110_ea352cdc7a_1
        value_6 = local_t2p_l111_90fcc95819_2
        if value_4 is None:
            raise PortableFault(1, None)
        value_7 = value_4.invoke("setInterval", value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_6_b76df15d82"
    if not _by_value:
        local_t2p_l112_d2555c70f0_0 = local_t2p_l112_d2555c70f0_0._value if not local_t2p_l112_d2555c70f0_0._state else local_t2p_l112_d2555c70f0_0.get()
        local_t2p_l113_2af19f2002_1 = local_t2p_l113_2af19f2002_1._value if not local_t2p_l113_2af19f2002_1._state else local_t2p_l113_2af19f2002_1.get()
        local_t2p_l114_c1b047f1d0_2 = local_t2p_l114_c1b047f1d0_2._value if not local_t2p_l114_c1b047f1d0_2._state else local_t2p_l114_c1b047f1d0_2.get()
    try:
        value_4 = local_t2p_l112_d2555c70f0_0
        value_5 = local_t2p_l113_2af19f2002_1
        value_6 = local_t2p_l114_c1b047f1d0_2
        if value_4 is None:
            raise PortableFault(1, None)
        value_7 = value_4.invoke("clearInterval", value_5, value_6)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7"
    if not _by_value:
        local_t2p_l115_7d3eede67d_0 = local_t2p_l115_7d3eede67d_0._value if not local_t2p_l115_7d3eede67d_0._state else local_t2p_l115_7d3eede67d_0.get()
        local_t2p_l116_1b5eaeac14_1 = local_t2p_l116_1b5eaeac14_1._value if not local_t2p_l116_1b5eaeac14_1._state else local_t2p_l116_1b5eaeac14_1.get()
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7 = True
    try:
        value_3 = None
        try:
            try:
                value_5 = local_t2p_l116_1b5eaeac14_1
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_7 = _Vector([], 0)
                local_t2p_l117_eddef7ff3e_7 = _Cell(value_7)
                value_9 = local_t2p_l117_eddef7ff3e_7
                value_10 = value_9
                value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_5, value_6, value_10, True)
            except _Thrown as value_4:
                if value_4.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l118_0f6ac37989_11 = _Cell(value_4.value)
                    value_13 = local_t2p_l115_7d3eede67d_0
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13._value if not value_13._state else value_13.get()
                    value_15 = local_t2p_l118_0f6ac37989_11._value if not local_t2p_l118_0f6ac37989_11._state else local_t2p_l118_0f6ac37989_11.get()
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_16 = value_14.invoke(value_15)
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
        value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_17)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2, local_t2p_l122_6062ad4e09_3, local_t2p_l123_b768544202_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761"
    if not _by_value:
        local_t2p_l119_ee62bc8e3f_0 = local_t2p_l119_ee62bc8e3f_0._value if not local_t2p_l119_ee62bc8e3f_0._state else local_t2p_l119_ee62bc8e3f_0.get()
        local_t2p_l120_83e9545801_1 = local_t2p_l120_83e9545801_1._value if not local_t2p_l120_83e9545801_1._state else local_t2p_l120_83e9545801_1.get()
        local_t2p_l121_e79894b9e9_2 = local_t2p_l121_e79894b9e9_2._value if not local_t2p_l121_e79894b9e9_2._state else local_t2p_l121_e79894b9e9_2.get()
        local_t2p_l122_6062ad4e09_3 = local_t2p_l122_6062ad4e09_3._value if not local_t2p_l122_6062ad4e09_3._state else local_t2p_l122_6062ad4e09_3.get()
        local_t2p_l123_b768544202_4 = local_t2p_l123_b768544202_4._value if not local_t2p_l123_b768544202_4._state else local_t2p_l123_b768544202_4.get()
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761 = True
    try:
        value_6 = local_t2p_l123_b768544202_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        local_t2p_l124_90f030d837_8 = value_8
        value_10 = None
        try:
            value_12 = local_t2p_l123_b768544202_4
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_11 = value_13
        except PortableFault as value_14:
            value_10 = value_14
            value_11 = None
        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        if value_10 is not None:
            raise value_10
        value_11._cell(0).value = value_15
        value_16 = _Vector([], 0)
        local_t2p_l125_dfc203f750_16 = _Cell(value_16)
        value_18 = local_t2p_l125_dfc203f750_16
        value_19 = value_18
        local_t2p_l126_a538c967b7_19 = value_19
        local_t2p_l127_ca7e0756c7_20 = 0.0
        while True:
            value_22 = local_t2p_l127_ca7e0756c7_20
            value_23 = local_t2p_l119_ee62bc8e3f_0
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = len(value_25.cells)
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = float(value_27)
            value_29 = value_22 < value_28
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l119_ee62bc8e3f_0
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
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
                value_37 = value_33.cells[value_36]
                value_37 = value_37._value if not value_37._state else value_37.get()
                value_38 = local_t2p_l123_b768544202_4
                value_39 = _reference_identity(value_37) != _reference_identity(value_38)
                if value_39:
                    value_40 = local_t2p_l126_a538c967b7_19
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = local_t2p_l119_ee62bc8e3f_0
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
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
                    value_48 = value_44.cells[value_47]
                    value_48 = value_48._value if not value_48._state else value_48.get()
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
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_51 = local_t2p_l127_ca7e0756c7_20
                value_52 = value_51 + 1.0
                local_t2p_l127_ca7e0756c7_20 = value_52
            except _Continue:
                continue
            except _Break:
                break
        value_53 = local_t2p_l119_ee62bc8e3f_0
        value_54 = local_t2p_l126_a538c967b7_19
        if value_53 is None:
            raise PortableFault(1, None)
        value_53._value = value_54
        value_53._state = 0
        value_55 = local_t2p_l122_6062ad4e09_3
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
        value_58 = value_57
        if not value_57:
            value_59 = local_t2p_l124_90f030d837_8
            value_60 = value_59.tag
            value_61 = value_60 == 0
            value_58 = value_61
        if value_58:
            return None
        else:
            pass
        value_62 = local_t2p_l121_e79894b9e9_2
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
        value_65 = local_t2p_l120_83e9545801_1
        value_66 = _Cell(value_65)
        value_67 = local_t2p_l124_90f030d837_8
        value_68 = _Cell(value_67)
        def value_69(capture0, capture1):
            def invoke():
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7(state, capture0, capture1)
            def clone():
                value_70 = capture0._value if not capture0._state else capture0.get()
                value_71 = _Cell(value_70)
                value_72 = capture1._value if not capture1._state else capture1.get()
                value_73 = _storage._copy_e18b50ad06c684(value_72, True)
                value_74 = _Cell(value_73)
                return value_69(value_71, value_74)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_2ae2d026d7), (state, capture0, capture1,))
        value_75 = value_69(value_66, value_68)
        if value_64 is None:
            raise PortableFault(1, None)
        value_76 = value_64.invoke(value_75)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6 = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6(state, local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3, local_t2p_l132_5f21fb8a24_4, local_t2p_l133_93c8fd8dd5_5, local_t2p_l134_a802cd0be7_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6"
    if not _by_value:
        local_t2p_l128_3a025aedb1_0 = local_t2p_l128_3a025aedb1_0._value if not local_t2p_l128_3a025aedb1_0._state else local_t2p_l128_3a025aedb1_0.get()
        local_t2p_l129_56603719a4_1 = local_t2p_l129_56603719a4_1._value if not local_t2p_l129_56603719a4_1._state else local_t2p_l129_56603719a4_1.get()
        local_t2p_l130_57da4bd172_2 = local_t2p_l130_57da4bd172_2._value if not local_t2p_l130_57da4bd172_2._state else local_t2p_l130_57da4bd172_2.get()
        local_t2p_l131_8161343142_3 = local_t2p_l131_8161343142_3._value if not local_t2p_l131_8161343142_3._state else local_t2p_l131_8161343142_3.get()
        local_t2p_l132_5f21fb8a24_4 = local_t2p_l132_5f21fb8a24_4._value if not local_t2p_l132_5f21fb8a24_4._state else local_t2p_l132_5f21fb8a24_4.get()
        local_t2p_l133_93c8fd8dd5_5 = local_t2p_l133_93c8fd8dd5_5._value if not local_t2p_l133_93c8fd8dd5_5._state else local_t2p_l133_93c8fd8dd5_5.get()
        local_t2p_l134_a802cd0be7_6 = local_t2p_l134_a802cd0be7_6._value if not local_t2p_l134_a802cd0be7_6._state else local_t2p_l134_a802cd0be7_6.get()
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_a6b3b5a3a6 = True
    try:
        value_8 = local_t2p_l133_93c8fd8dd5_5
        value_9 = local_t2p_l128_3a025aedb1_0
        value_10 = fn_t2p_rt_browser_timers_ts_receiver_1775___81cdd67569(state, value_8, value_9, True)
        value_11 = local_t2p_l134_a802cd0be7_6
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_15 == 0.0
        if value_16:
            value_17 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, "queueMicrotask", True)
            value_18 = value_17 + "1 argument required, but only 0 present."
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_18, True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l134_a802cd0be7_6
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = 0.0
        if math.isnan(value_22):
            value_22 = 0
        elif math.isinf(value_22):
            value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
        else:
            value_22 = int(value_22)
        value_23 = int(value_22) & ((1 << 64) - 1)
        if value_23 < 0 or value_23 >= len(value_21.cells):
            raise PortableFault(1, None)
        value_24 = value_21.cells[value_23]
        value_24 = value_24._value if not value_24._state else value_24.get()
        local_t2p_l135_096085a258_24 = value_24
        value_26 = local_t2p_l135_096085a258_24
        value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_26, True)
        value_28 = not (value_27)
        if value_28:
            value_29 = fn_t2p_rt_browser_timers_ts_prefix_1332____41c1367768(state, "queueMicrotask", True)
            value_30 = value_29 + "parameter 1 is not of type 'Function'."
            value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_30, True)
            return value_31
        else:
            pass
        value_32 = local_t2p_l132_5f21fb8a24_4
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
        if value_34:
            value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_35
        else:
            pass
        value_36 = local_t2p_l135_096085a258_24
        value_37 = Type_t2p_rt_browser_timers_ts_BrowserMicrotas_1fd3c3802b(value_36)
        local_t2p_l136_ae846fa7aa_37 = _Cell(value_37)
        value_39 = local_t2p_l136_ae846fa7aa_37
        value_40 = value_39
        local_t2p_l137_81d478ef98_40 = value_40
        value_42 = local_t2p_l129_56603719a4_1
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = local_t2p_l137_81d478ef98_40
        value_46 = value_44.capacity
        try:
            value_44.cells.append(_Cell(value_45))
            value_47 = len(value_44.cells)
            value_44.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
            if value_44.capacity != value_46:
                value_44.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_48 = local_t2p_l129_56603719a4_1
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l130_57da4bd172_2
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l131_8161343142_3
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l132_5f21fb8a24_4
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l137_81d478ef98_40
        value_57 = _Cell(value_56)
        def value_58(capture0, capture1, capture2, capture3, capture4):
            def invoke():
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761(state, capture0, capture1, capture2, capture3, capture4)
            def clone():
                value_59 = capture0._value if not capture0._state else capture0.get()
                value_60 = _Cell(value_59)
                value_61 = capture1._value if not capture1._state else capture1.get()
                value_62 = _Cell(value_61)
                value_63 = capture2._value if not capture2._state else capture2.get()
                value_64 = _Cell(value_63)
                value_65 = capture3._value if not capture3._state else capture3.get()
                value_66 = _Cell(value_65)
                value_67 = capture4._value if not capture4._state else capture4.get()
                value_68 = _Cell(value_67)
                return value_58(value_60, value_62, value_64, value_66, value_68)
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_7_eee1b80761), (state, capture0, capture1, capture2, capture3, capture4,))
        value_69 = value_58(value_49, value_51, value_53, value_55, value_57)
        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210(state, value_69, True)
        value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_71
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad(state, local_t2p_l138_ca7e7b6362_0):
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad"
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad = True
    try:
        value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_2
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_3e9fd11bb6(state, local_t2p_l139_5521bc3a57_0) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_3e9fd11bb6"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece = False
def fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, local_t2p_l143_6d81c35155_3, local_t2p_l144_afba9a0f90_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
        local_t2p_l141_870182163f_1 = local_t2p_l141_870182163f_1._value if not local_t2p_l141_870182163f_1._state else local_t2p_l141_870182163f_1.get()
        local_t2p_l142_7614050236_2 = local_t2p_l142_7614050236_2._value if not local_t2p_l142_7614050236_2._state else local_t2p_l142_7614050236_2.get()
        local_t2p_l143_6d81c35155_3 = local_t2p_l143_6d81c35155_3._value if not local_t2p_l143_6d81c35155_3._state else local_t2p_l143_6d81c35155_3.get()
        local_t2p_l144_afba9a0f90_4 = local_t2p_l144_afba9a0f90_4._value if not local_t2p_l144_afba9a0f90_4._state else local_t2p_l144_afba9a0f90_4.get()
    global _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece, unit_84ec445782d0, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_850c226ece = True
    try:
        local_t2p_l145_0cd52f4c23_5 = 0.0
        while True:
            value_7 = local_t2p_l145_0cd52f4c23_5
            value_8 = local_t2p_l140_e536a2cffc_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_7 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l140_e536a2cffc_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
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
                value_22 = value_18.cells[value_21]
                value_22 = value_22._value if not value_22._state else value_22.get()
                local_t2p_l146_e0c98ecf34_22 = value_22
                value_24 = None
                try:
                    value_26 = local_t2p_l146_e0c98ecf34_22
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_25 = value_27
                except PortableFault as value_28:
                    value_24 = value_28
                    value_25 = None
                if value_24 is not None:
                    raise value_24
                value_25._cell(4).value = False
                value_29 = None
                try:
                    value_31 = local_t2p_l146_e0c98ecf34_22
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_30 = value_32
                except PortableFault as value_33:
                    value_29 = value_33
                    value_30 = None
                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                if value_29 is not None:
                    raise value_29
                value_30._cell(8).value = value_34
                value_35 = None
                try:
                    value_37 = local_t2p_l146_e0c98ecf34_22
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_36 = value_38
                except PortableFault as value_39:
                    value_35 = value_39
                    value_36 = None
                value_40 = _Vector([], 0)
                local_t2p_l147_f90dc91665_40 = _Cell(value_40)
                value_42 = local_t2p_l147_f90dc91665_40
                value_43 = value_42
                if value_35 is not None:
                    raise value_35
                value_36._cell(9).value = value_43
                value_44 = None
                try:
                    value_46 = local_t2p_l146_e0c98ecf34_22
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_45 = value_47
                except PortableFault as value_48:
                    value_44 = value_48
                    value_45 = None
                value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                if value_44 is not None:
                    raise value_44
                value_45._cell(10).value = value_49
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_50 = local_t2p_l145_0cd52f4c23_5
                value_51 = value_50 + 1.0
                local_t2p_l145_0cd52f4c23_5 = value_51
            except _Continue:
                continue
            except _Break:
                break
        value_52 = local_t2p_l140_e536a2cffc_0
        value_53 = _Vector([], 0)
        local_t2p_l148_6d4368a803_53 = _Cell(value_53)
        value_55 = local_t2p_l148_6d4368a803_53
        value_56 = value_55
        if value_52 is None:
            raise PortableFault(1, None)
        value_52._value = value_56
        value_52._state = 0
        local_t2p_l149_a3697c3e83_56 = 0.0
        while True:
            value_58 = local_t2p_l149_a3697c3e83_56
            value_59 = local_t2p_l141_870182163f_1
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = len(value_61.cells)
            value_63 = int(value_62) & ((1 << 64) - 1)
            value_64 = float(value_63)
            value_65 = value_58 < value_64
            value_66 = value_65
            if not value_66:
                break
            try:
                value_67 = None
                try:
                    value_69 = local_t2p_l141_870182163f_1
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69._value if not value_69._state else value_69.get()
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70._value if not value_70._state else value_70.get()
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
                    value_75 = value_71.cells[value_74]
                    value_75 = value_75._value if not value_75._state else value_75.get()
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75._value if not value_75._state else value_75.get()
                    value_68 = value_76
                except PortableFault as value_77:
                    value_67 = value_77
                    value_68 = None
                value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                if value_67 is not None:
                    raise value_67
                value_68._cell(0).value = value_78
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_79 = local_t2p_l149_a3697c3e83_56
                value_80 = value_79 + 1.0
                local_t2p_l149_a3697c3e83_56 = value_80
            except _Continue:
                continue
            except _Break:
                break
        value_81 = local_t2p_l141_870182163f_1
        value_82 = _Vector([], 0)
        local_t2p_l150_e87f8ce08f_82 = _Cell(value_82)
        value_84 = local_t2p_l150_e87f8ce08f_82
        value_85 = value_84
        if value_81 is None:
            raise PortableFault(1, None)
        value_81._value = value_85
        value_81._state = 0
        value_86 = local_t2p_l144_afba9a0f90_4
        value_87 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6(state, value_86, True)
        value_88 = None
        try:
            value_90 = local_t2p_l143_6d81c35155_3
            if value_90 is None:
                raise PortableFault(1, None)
            value_91 = value_90._value if not value_90._state else value_90.get()
            value_89 = value_91
        except PortableFault as value_92:
            value_88 = value_92
            value_89 = None
        def value_93():
            def invoke(argument0):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad(state, _Cell(argument0))
            def clone():
                return value_93()
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_cfc23fabad), (state, ))
        value_94 = value_93()
        if value_88 is not None:
            raise value_88
        value_89._cell(0).value = value_94
        value_95 = local_t2p_l142_7614050236_2
        def value_96():
            def invoke(argument0):
                return fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_3e9fd11bb6(state, _Cell(argument0))
            def clone():
                return value_96()
            return _Function(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_3e9fd11bb6, invoke, clone, state._function_code(fn_t2p_rt_browser_timers_ts_t2p_static_fn_8_3e9fd11bb6), (state, ))
        value_97 = value_96()
        if value_95 is None:
            raise PortableFault(1, None)
        value_95._value = value_97
        value_95._state = 0
        return None
    except _Return as returned:
        return returned.value
