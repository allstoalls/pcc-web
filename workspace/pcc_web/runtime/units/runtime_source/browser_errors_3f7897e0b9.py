# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_errors_ts_JsBrowserErrors_284a663127(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6572726f72735f7473_s4a7342726f777365724572726f72735f353630"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_factory_06c8aaa93d(self):
        return self._cell(0)

    @property
    def _slot_observe_74e892c911(self):
        return self._cell(1)

_linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8 = False
def fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8(state, local_t2p_l0_f2d30b3280_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_errors_ts_jsBrowserErrors_e5b2c75ec8 = True
    try:
        value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
        def value_3():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_errors_ts_t2p_static_fn_7_9f27a07e67(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_7_9f27a07e67, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_7_9f27a07e67), (state, ))
        value_4 = value_3()
        value_5 = Type_t2p_rt_browser_errors_ts_JsBrowserErrors_284a663127(value_2, value_4)
        local_t2p_l1_135d58562b_5 = _Cell(value_5)
        value_7 = local_t2p_l1_135d58562b_5
        value_8 = value_7
        local_t2p_l2_2f5406a576_8 = value_8
        value_10 = local_t2p_l0_f2d30b3280_0
        value_11 = _Cell(value_10)
        def value_12(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504(state, capture0, _Cell(argument1))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                return value_12(value_14)
            return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504), (state, capture0,))
        value_15 = value_12(value_11)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc(1, (value_16,))
        local_t2p_l3_4724bf89c3_17 = value_17
        value_19 = None
        try:
            value_21 = local_t2p_l2_2f5406a576_8
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        value_24 = local_t2p_l3_4724bf89c3_17
        if value_19 is not None:
            raise value_19
        value_20._cell(0).value = value_24
        value_25 = local_t2p_l0_f2d30b3280_0
        value_26 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_25, "Error", False, True)
        local_t2p_l4_683efe3e44_26 = value_26
        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l5_b0cb50bf84_28 = _Cell(value_28)
        value_30 = local_t2p_l4_683efe3e44_26
        value_31 = local_t2p_l3_4724bf89c3_17
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l4_683efe3e44_26
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l5_b0cb50bf84_28
        value_36 = _Cell(value_35)
        def value_37(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _storage._copy_dd13e61ea76522(value_38, True)
                value_40 = _Cell(value_39)
                value_41 = capture1._value if not capture1._state else capture1.get()
                value_42 = _storage._copy_e18b50ad06c684(value_41, True)
                value_43 = _Cell(value_42)
                value_44 = capture2._value if not capture2._state else capture2.get()
                value_45 = _Cell(value_44)
                return value_37(value_40, value_43, value_45)
            return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5), (state, capture0, capture1, capture2,))
        value_46 = value_37(value_32, value_34, value_36)
        value_47 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_30, "Error.constructor", "captureStackTrace", "value", value_46, True)
        local_t2p_l5_b0cb50bf84_28._value = value_47
        local_t2p_l5_b0cb50bf84_28._state = 0
        value_48 = [_Cell(item) for item in ("Error", "TypeError", "RangeError", "SyntaxError", "ReferenceError",)]
        value_49 = _Vector(value_48, 5)
        local_t2p_l6_67104717c4_49 = _Cell(value_49)
        value_51 = local_t2p_l6_67104717c4_49
        value_52 = value_51
        local_t2p_l7_cf2c831fd4_52 = value_52
        local_t2p_l8_73d7c64049_53 = 0.0
        while True:
            value_55 = local_t2p_l8_73d7c64049_53
            value_56 = local_t2p_l7_cf2c831fd4_52
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_58 = len(value_57.cells)
            value_59 = int(value_58) & ((1 << 64) - 1)
            value_60 = float(value_59)
            value_61 = value_55 < value_60
            value_62 = value_61
            if not value_62:
                break
            try:
                value_63 = local_t2p_l7_cf2c831fd4_52
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63._value if not value_63._state else value_63.get()
                value_65 = local_t2p_l8_73d7c64049_53
                value_66 = value_65
                if math.isnan(value_66):
                    value_66 = 0
                elif math.isinf(value_66):
                    value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                else:
                    value_66 = int(value_66)
                value_67 = int(value_66) & ((1 << 64) - 1)
                if value_67 < 0 or value_67 >= len(value_64.cells):
                    raise PortableFault(1, None)
                value_68 = value_64.cells[value_67]
                value_68 = value_68._value if not value_68._state else value_68.get()
                local_t2p_l9_48b1474cb7_68 = value_68
                value_70 = local_t2p_l0_f2d30b3280_0
                value_71 = local_t2p_l9_48b1474cb7_68
                value_72 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_70, value_71, False, True)
                local_t2p_l10_bfb1783f2d_72 = value_72
                value_74 = local_t2p_l9_48b1474cb7_68
                value_75 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_74, True)
                local_t2p_l11_3de17e38ad_75 = value_75
                value_77 = local_t2p_l10_bfb1783f2d_72
                value_78 = value_77.tag
                value_79 = value_78 == 7
                if value_79:
                    value_80 = None
                    try:
                        value_82 = local_t2p_l10_bfb1783f2d_72
                        if value_82.tag != 7:
                            raise PortableFault(1, None)
                        value_83 = (value_82._payload[0] if type(value_82._payload) is tuple else value_82._payload[0].get())
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83._value if not value_83._state else value_83.get()
                        value_81 = value_84
                    except PortableFault as value_85:
                        value_80 = value_85
                        value_81 = None
                    value_86 = local_t2p_l9_48b1474cb7_68
                    value_87 = value_86
                    value_88 = local_t2p_l10_bfb1783f2d_72
                    value_89 = _Cell(value_88)
                    def value_90(capture0):
                        def invoke(argument1, argument2):
                            return fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef(state, capture0, _Cell(argument1), _Cell(argument2))
                        def clone():
                            value_91 = capture0._value if not capture0._state else capture0.get()
                            value_92 = _storage._copy_e18b50ad06c684(value_91, True)
                            value_93 = _Cell(value_92)
                            return value_90(value_93)
                        return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef), (state, capture0,))
                    value_94 = value_90(value_89)
                    value_95 = value_94
                    value_96 = local_t2p_l2_2f5406a576_8
                    value_97 = _Cell(value_96)
                    value_98 = local_t2p_l3_4724bf89c3_17
                    value_99 = _Cell(value_98)
                    value_100 = local_t2p_l4_683efe3e44_26
                    value_101 = _Cell(value_100)
                    value_102 = local_t2p_l9_48b1474cb7_68
                    value_103 = _Cell(value_102)
                    def value_104(capture0, capture1, capture2, capture3):
                        def invoke(argument4, argument5):
                            return fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                        def clone():
                            value_105 = capture0._value if not capture0._state else capture0.get()
                            value_106 = _Cell(value_105)
                            value_107 = capture1._value if not capture1._state else capture1.get()
                            value_108 = _storage._copy_dd13e61ea76522(value_107, True)
                            value_109 = _Cell(value_108)
                            value_110 = capture2._value if not capture2._state else capture2.get()
                            value_111 = _storage._copy_e18b50ad06c684(value_110, True)
                            value_112 = _Cell(value_111)
                            value_113 = capture3._value if not capture3._state else capture3.get()
                            value_114 = _Cell(value_113)
                            return value_104(value_106, value_109, value_112, value_114)
                        return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743), (state, capture0, capture1, capture2, capture3,))
                    value_115 = value_104(value_97, value_99, value_101, value_103)
                    value_116 = value_115
                    value_117 = local_t2p_l11_3de17e38ad_75
                    if value_117 is None:
                        raise PortableFault(1, None)
                    value_118 = value_117._value if not value_117._state else value_117.get()
                    value_119 = (value_118._fields[2].get() if value_118._addressed & (1 << 2) else value_118._fields[2])
                    value_120 = value_119
                    value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_87, value_95, value_116, value_120,))
                    if value_80 is not None:
                        raise value_80
                    value_81._cell(6).value = _storage._store_f170232bf178d6(value_81._cell(6).value, value_121)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_122 = local_t2p_l8_73d7c64049_53
                value_123 = value_122 + 1.0
                local_t2p_l8_73d7c64049_53 = value_123
            except _Continue:
                continue
            except _Break:
                break
        value_124 = local_t2p_l0_f2d30b3280_0
        value_125 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_124, "Error", True, True)
        def value_126():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_126()
            return _Function(fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9, invoke, clone, state._function_code(fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9), (state, ))
        value_127 = value_126()
        value_128 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_125, "Error.prototype", "toString", "value", value_127, True)
        value_129 = local_t2p_l2_2f5406a576_8
        return value_129
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_errors_ts_t2p_static_fn_7_9f27a07e67(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1) -> None:
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_7_9f27a07e67"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504 = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l15_c11a0aeb31_1 = local_t2p_l15_c11a0aeb31_1._value if not local_t2p_l15_c11a0aeb31_1._state else local_t2p_l15_c11a0aeb31_1.get()
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_8_83d34e9504 = True
    try:
        value_3 = local_t2p_l14_1e0578a88a_0
        value_4 = local_t2p_l15_c11a0aeb31_1
        value_5 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_3, value_4, False, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5 = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l18_8601e4b9fd_2 = local_t2p_l18_8601e4b9fd_2._value if not local_t2p_l18_8601e4b9fd_2._state else local_t2p_l18_8601e4b9fd_2.get()
        local_t2p_l20_414de710bd_4 = local_t2p_l20_414de710bd_4._value if not local_t2p_l20_414de710bd_4._state else local_t2p_l20_414de710bd_4.get()
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_f650ca73b5 = True
    try:
        value_6 = local_t2p_l16_0ee134e0ea_0
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, value_6, True)
        local_t2p_l21_5df930dc86_7 = value_7
        value_9 = local_t2p_l20_414de710bd_4
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        local_t2p_l22_ac72df1520_10 = value_10
        value_12 = None
        try:
            try:
                value_14 = local_t2p_l17_abcbcd630c_1
                value_15 = local_t2p_l20_414de710bd_4
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
                value_17 = _Cell(value_16)
                value_18 = local_t2p_l22_ac72df1520_10
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_18, True)
                if value_19:
                    value_21 = local_t2p_l22_ac72df1520_10
                    value_20 = value_21
                else:
                    value_22 = local_t2p_l18_8601e4b9fd_2
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_20 = value_23
                value_24 = _Cell(value_20)
                value_25 = _Vector([value_17, value_24], 2)
                local_t2p_l23_70c7383ef8_25 = _Cell(value_25)
                value_27 = local_t2p_l23_70c7383ef8_25
                value_28 = value_27
                value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCaptureStackTrace_10927_afde1f4c52(state, value_14, value_28, True)
                raise _Return(value_29)
            except _Thrown as value_13:
                raise
        except BaseException as value_13:
            value_12 = value_13
        if not isinstance(value_12, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_12):
                    value_30 = local_t2p_l21_5df930dc86_7
                    value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, value_30, True)
            except BaseException as value_13:
                value_12 = value_13
        if value_12 is not None:
            raise value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l26_3953cfda15_2 = local_t2p_l26_3953cfda15_2._value if not local_t2p_l26_3953cfda15_2._state else local_t2p_l26_3953cfda15_2.get()
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_53f95213ef = True
    try:
        value_4 = local_t2p_l24_80c640f929_0
        value_5 = local_t2p_l26_3953cfda15_2
        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_4, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743 = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4, local_t2p_l32_adacdc6612_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
        local_t2p_l28_fa5f01525c_1 = local_t2p_l28_fa5f01525c_1._value if not local_t2p_l28_fa5f01525c_1._state else local_t2p_l28_fa5f01525c_1.get()
        local_t2p_l29_4c5d1997b2_2 = local_t2p_l29_4c5d1997b2_2._value if not local_t2p_l29_4c5d1997b2_2._state else local_t2p_l29_4c5d1997b2_2.get()
        local_t2p_l30_f4b3324412_3 = local_t2p_l30_f4b3324412_3._value if not local_t2p_l30_f4b3324412_3._state else local_t2p_l30_f4b3324412_3.get()
        local_t2p_l31_c45a39a612_4 = local_t2p_l31_c45a39a612_4._value if not local_t2p_l31_c45a39a612_4._state else local_t2p_l31_c45a39a612_4.get()
        local_t2p_l32_adacdc6612_5 = local_t2p_l32_adacdc6612_5._value if not local_t2p_l32_adacdc6612_5._state else local_t2p_l32_adacdc6612_5.get()
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743, unit_3e8550d7330a, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_1_a28980c743 = True
    try:
        value_7 = local_t2p_l28_fa5f01525c_1
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, value_7, True)
        local_t2p_l33_2273933e52_8 = value_8
        value_10 = None
        try:
            try:
                value_12 = local_t2p_l31_c45a39a612_4
                value_13 = local_t2p_l32_adacdc6612_5
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a(state, value_12, value_13, True)
                value_15 = local_t2p_l31_c45a39a612_4
                value_16 = value_15.tag
                value_17 = value_16 == 7
                if value_17:
                    value_18 = local_t2p_l31_c45a39a612_4
                    if value_18.tag != 7:
                        raise PortableFault(1, None)
                    value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19._value if not value_19._state else value_19.get()
                    value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
                    local_t2p_l34_ff37ecc8ca_21 = value_21
                    def value_23():
                        nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4, local_t2p_l32_adacdc6612_5
                        value_24 = _Vector([], 0)
                        local_t2p_l35_b2aa569bbd_24 = _Cell(value_24)
                        value_26 = local_t2p_l35_b2aa569bbd_24
                        value_27 = value_26
                        return value_27
                    value_28 = value_23()
                    local_t2p_l36_817f2a98e4_28 = value_28
                    value_30 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domProper_6fffc10900(state, "BrowserError.instance", True)
                    local_t2p_l37_91a9f6584d_30 = value_30
                    def value_32():
                        nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4, local_t2p_l32_adacdc6612_5
                        local_t2p_l38_1ba6fabe56_32 = 0.0
                        while True:
                            value_34 = local_t2p_l38_1ba6fabe56_32
                            value_35 = local_t2p_l37_91a9f6584d_30
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35._value if not value_35._state else value_35.get()
                            value_37 = len(value_36.cells)
                            value_38 = int(value_37) & ((1 << 64) - 1)
                            value_39 = float(value_38)
                            value_40 = value_34 < value_39
                            value_41 = value_40
                            if not value_41:
                                break
                            try:
                                value_42 = local_t2p_l37_91a9f6584d_30
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42._value if not value_42._state else value_42.get()
                                value_44 = local_t2p_l38_1ba6fabe56_32
                                value_45 = value_44
                                if math.isnan(value_45):
                                    value_45 = 0
                                elif math.isinf(value_45):
                                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                else:
                                    value_45 = int(value_45)
                                value_46 = int(value_45) & ((1 << 64) - 1)
                                if value_46 < 0 or value_46 >= len(value_43.cells):
                                    raise PortableFault(1, None)
                                value_47 = value_43.cells[value_46]
                                value_47 = value_47._value if not value_47._state else value_47.get()
                                local_t2p_l39_f5e4bdac94_47 = value_47
                                value_49 = local_t2p_l39_f5e4bdac94_47
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49._value if not value_49._state else value_49.get()
                                value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                value_52 = value_51 != "stack"
                                value_53 = value_52
                                if not value_52:
                                    value_54 = local_t2p_l39_f5e4bdac94_47
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54._value if not value_54._state else value_54.get()
                                    value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                    value_53 = value_56
                                if value_53:
                                    value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: unexpected native browser Error instance inventory", True)
                                    raise _Return(value_57)
                                else:
                                    pass
                                value_58 = local_t2p_l36_817f2a98e4_28
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58._value if not value_58._state else value_58.get()
                                value_60 = local_t2p_l39_f5e4bdac94_47
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60._value if not value_60._state else value_60.get()
                                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_62, True)
                                value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                value_67 = local_t2p_l39_f5e4bdac94_47
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67._value if not value_67._state else value_67.get()
                                value_69 = (value_68._fields[5].get() if value_68._addressed & (1 << 5) else value_68._fields[5])
                                value_70 = local_t2p_l39_f5e4bdac94_47
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70._value if not value_70._state else value_70.get()
                                value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                                value_73 = local_t2p_l39_f5e4bdac94_47
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73._value if not value_73._state else value_73.get()
                                value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
                                value_76 = local_t2p_l39_f5e4bdac94_47
                                if value_76 is None:
                                    raise PortableFault(1, None)
                                value_77 = value_76._value if not value_76._state else value_76.get()
                                value_78 = (value_77._fields[4].get() if value_77._addressed & (1 << 4) else value_77._fields[4])
                                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_63, value_64, value_65, value_66, value_69, value_72, value_75, value_78, "")
                                local_t2p_l40_8779ef86a9_79 = _Cell(value_79)
                                value_81 = local_t2p_l40_8779ef86a9_79
                                value_82 = value_81
                                value_83 = value_59.capacity
                                try:
                                    value_59.cells.append(_Cell(value_82))
                                    value_84 = len(value_59.cells)
                                    value_59.capacity = value_83 if value_84 <= value_83 else max(value_84, max(1, value_83 * 2))
                                    if value_59.capacity != value_83:
                                        value_59.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_85 = local_t2p_l38_1ba6fabe56_32
                                value_86 = value_85 + 1.0
                                local_t2p_l38_1ba6fabe56_32 = value_86
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_32()
                    def value_87():
                        nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4, local_t2p_l32_adacdc6612_5
                        local_t2p_l41_2e65edf862_87 = 0.0
                        while True:
                            value_89 = local_t2p_l41_2e65edf862_87
                            value_90 = local_t2p_l34_ff37ecc8ca_21
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90._value if not value_90._state else value_90.get()
                            value_92 = len(value_91.cells)
                            value_93 = int(value_92) & ((1 << 64) - 1)
                            value_94 = float(value_93)
                            value_95 = value_89 < value_94
                            value_96 = value_95
                            if not value_96:
                                break
                            try:
                                value_97 = local_t2p_l36_817f2a98e4_28
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97._value if not value_97._state else value_97.get()
                                value_99 = local_t2p_l34_ff37ecc8ca_21
                                if value_99 is None:
                                    raise PortableFault(1, None)
                                value_100 = value_99._value if not value_99._state else value_99.get()
                                value_101 = local_t2p_l41_2e65edf862_87
                                value_102 = value_101
                                if math.isnan(value_102):
                                    value_102 = 0
                                elif math.isinf(value_102):
                                    value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                                else:
                                    value_102 = int(value_102)
                                value_103 = int(value_102) & ((1 << 64) - 1)
                                if value_103 < 0 or value_103 >= len(value_100.cells):
                                    raise PortableFault(1, None)
                                value_104 = value_100.cells[value_103]
                                value_104 = value_104._value if not value_104._state else value_104.get()
                                value_105 = value_98.capacity
                                try:
                                    value_98.cells.append(_Cell(value_104))
                                    value_106 = len(value_98.cells)
                                    value_98.capacity = value_105 if value_106 <= value_105 else max(value_106, max(1, value_105 * 2))
                                    if value_98.capacity != value_105:
                                        value_98.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_107 = local_t2p_l41_2e65edf862_87
                                value_108 = value_107 + 1.0
                                local_t2p_l41_2e65edf862_87 = value_108
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_87()
                    value_109 = local_t2p_l31_c45a39a612_4
                    if value_109.tag != 7:
                        raise PortableFault(1, None)
                    value_110 = (value_109._payload[0] if type(value_109._payload) is tuple else value_109._payload[0].get())
                    value_111 = local_t2p_l36_817f2a98e4_28
                    value_112 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_110, value_111, True)
                    value_113 = local_t2p_l29_4c5d1997b2_2
                    def value_114():
                        nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4, local_t2p_l32_adacdc6612_5
                        value_115 = local_t2p_l31_c45a39a612_4
                        value_116 = _Cell(value_115)
                        value_117 = _Vector([value_116], 1)
                        local_t2p_l42_cf6373f4d7_117 = _Cell(value_117)
                        value_119 = local_t2p_l42_cf6373f4d7_117
                        value_120 = value_119
                        return value_120
                    value_121 = value_114()
                    value_122 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCaptureStackTrace_10927_afde1f4c52(state, value_113, value_121, True)
                    local_t2p_l43_afdf41e8b9_122 = ""
                    def value_124():
                        nonlocal local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4, local_t2p_l32_adacdc6612_5, local_t2p_l43_afdf41e8b9_122
                        local_t2p_l44_98e87f3811_124 = 0.0
                        while True:
                            value_126 = local_t2p_l44_98e87f3811_124
                            value_127 = local_t2p_l34_ff37ecc8ca_21
                            if value_127 is None:
                                raise PortableFault(1, None)
                            value_128 = value_127._value if not value_127._state else value_127.get()
                            value_129 = len(value_128.cells)
                            value_130 = int(value_129) & ((1 << 64) - 1)
                            value_131 = float(value_130)
                            value_132 = value_126 < value_131
                            value_133 = value_132
                            if not value_133:
                                break
                            try:
                                value_134 = local_t2p_l34_ff37ecc8ca_21
                                if value_134 is None:
                                    raise PortableFault(1, None)
                                value_135 = value_134._value if not value_134._state else value_134.get()
                                value_136 = local_t2p_l44_98e87f3811_124
                                value_137 = value_136
                                if math.isnan(value_137):
                                    value_137 = 0
                                elif math.isinf(value_137):
                                    value_137 = ((1 << 64) - 1) if value_137 > 0 else 0
                                else:
                                    value_137 = int(value_137)
                                value_138 = int(value_137) & ((1 << 64) - 1)
                                if value_138 < 0 or value_138 >= len(value_135.cells):
                                    raise PortableFault(1, None)
                                value_139 = value_135.cells[value_138]
                                value_139 = value_139._value if not value_139._state else value_139.get()
                                local_t2p_l45_43479e4ff3_139 = value_139
                                value_141 = local_t2p_l45_43479e4ff3_139
                                if value_141 is None:
                                    raise PortableFault(1, None)
                                value_142 = value_141._value if not value_141._state else value_141.get()
                                value_143 = (value_142._fields[0].get() if value_142._addressed & (1 << 0) else value_142._fields[0])
                                value_144 = value_143.tag
                                value_145 = value_144 == 4
                                value_146 = value_145
                                if value_145:
                                    value_147 = local_t2p_l45_43479e4ff3_139
                                    if value_147 is None:
                                        raise PortableFault(1, None)
                                    value_148 = value_147._value if not value_147._state else value_147.get()
                                    value_149 = (value_148._fields[0].get() if value_148._addressed & (1 << 0) else value_148._fields[0])
                                    if value_149.tag != 4:
                                        raise PortableFault(1, None)
                                    value_150 = (value_149._payload[0] if type(value_149._payload) is tuple else value_149._payload[0].get())
                                    value_151 = value_150 == "message"
                                    value_146 = value_151
                                value_152 = value_146
                                if value_146:
                                    value_153 = local_t2p_l45_43479e4ff3_139
                                    if value_153 is None:
                                        raise PortableFault(1, None)
                                    value_154 = value_153._value if not value_153._state else value_153.get()
                                    value_155 = (value_154._fields[4].get() if value_154._addressed & (1 << 4) else value_154._fields[4])
                                    value_156 = not (value_155)
                                    value_152 = value_156
                                value_157 = value_152
                                if value_152:
                                    value_158 = local_t2p_l45_43479e4ff3_139
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158._value if not value_158._state else value_158.get()
                                    value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                                    value_161 = value_160.tag
                                    value_162 = value_161 == 4
                                    value_157 = value_162
                                if value_157:
                                    value_163 = local_t2p_l45_43479e4ff3_139
                                    if value_163 is None:
                                        raise PortableFault(1, None)
                                    value_164 = value_163._value if not value_163._state else value_163.get()
                                    value_165 = (value_164._fields[1].get() if value_164._addressed & (1 << 1) else value_164._fields[1])
                                    if value_165.tag != 4:
                                        raise PortableFault(1, None)
                                    value_166 = (value_165._payload[0] if type(value_165._payload) is tuple else value_165._payload[0].get())
                                    local_t2p_l43_afdf41e8b9_122 = value_166
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_167 = local_t2p_l44_98e87f3811_124
                                value_168 = value_167 + 1.0
                                local_t2p_l44_98e87f3811_124 = value_168
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_124()
                    value_169 = local_t2p_l27_bbe1d21ecf_0
                    if value_169 is None:
                        raise PortableFault(1, None)
                    value_170 = value_169._value if not value_169._state else value_169.get()
                    value_171 = (value_170._fields[1].get() if value_170._addressed & (1 << 1) else value_170._fields[1])
                    value_172 = local_t2p_l30_f4b3324412_3
                    value_173 = local_t2p_l43_afdf41e8b9_122
                    if value_171 is None:
                        raise PortableFault(1, None)
                    value_174 = value_171.invoke(value_172, value_173)
                else:
                    pass
                value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                raise _Return(value_175)
            except _Thrown as value_11:
                raise
        except BaseException as value_11:
            value_10 = value_11
        if not isinstance(value_10, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_10):
                    value_176 = local_t2p_l33_2273933e52_8
                    value_177 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSwapErrorFactory_3861___07087c0ee1(state, value_176, True)
            except BaseException as value_11:
                value_10 = value_11
        if value_10 is not None:
            raise value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9 = False
def fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
    global _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_errors_ts_t2p_static_fn_3_81612a55d9 = True
    try:
        value_3 = local_t2p_l46_1d7e83e9bb_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = local_t2p_l46_1d7e83e9bb_0
            value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_6, True)
            value_8 = "Method Error.prototype.toString called on incompatible receiver " + value_7
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_8, True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l46_1d7e83e9bb_0
        value_11 = local_t2p_l47_e24738c294_1
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsErrorToString_114301____c8dfb9b4fd(state, value_10, value_11, True)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
