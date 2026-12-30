# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f = False
def fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f, unit_09f79c5009ca, unit_51fda80c043a, unit_5573b240bfc1, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_e5b6bd546569, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_c as unit_09f79c5009ca
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_4 as unit_5573b240bfc1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_b as unit_e5b6bd546569
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_owner_ts_windowC_3232f57f5f = True
    try:
        def value_3():
            def invoke(argument0, argument1):
                return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_3()
            return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e6f002ec26), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke(argument0, argument1):
                return unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_5()
            return _Function(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c, invoke, clone, state._function_code(unit_e5b6bd546569.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c), (state, ))
        value_6 = value_5()
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, "Crypto", 0.0, value_4, value_6, "function Crypto() { [native code] }", True)
        local_t2p_l4_683efe3e44_7 = value_7
        value_9 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9, True)
        value_11 = _Cell("subtle")
        value_12 = _Cell("randomUUID")
        value_13 = _Vector([value_11, value_12], 2)
        local_t2p_l5_b0cb50bf84_13 = _Cell(value_13)
        value_15 = local_t2p_l5_b0cb50bf84_13
        value_16 = value_15
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_10, "Crypto.prototype", value_16, True)
        local_t2p_l6_67104717c4_17 = value_17
        value_19 = local_t2p_l6_67104717c4_17
        value_20 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_20 = _Cell(value_20)
        value_22 = local_t2p_l7_cf2c831fd4_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_19, "Crypto", value_23, True)
        local_t2p_l8_73d7c64049_24 = value_24
        value_26 = local_t2p_l4_683efe3e44_7
        value_27 = value_26.tag
        value_28 = value_27 != 7
        value_29 = value_28
        if not value_28:
            value_30 = local_t2p_l3_4724bf89c3_1
            value_31 = value_30.tag
            value_32 = value_31 != 7
            value_29 = value_32
        value_33 = value_29
        if not value_29:
            value_34 = local_t2p_l6_67104717c4_17
            value_35 = value_34.tag
            value_36 = value_35 != 7
            value_33 = value_36
        value_37 = value_33
        if not value_33:
            value_38 = local_t2p_l8_73d7c64049_24
            value_39 = value_38.tag
            value_40 = value_39 != 7
            value_37 = value_40
        if value_37:
            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing browser Crypto owner", True)
            return value_41
        else:
            pass
        value_42 = local_t2p_l6_67104717c4_17
        value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_44 = _Cell(value_43)
        value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toPrimitive", True)
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_44, value_46], 2)
        local_t2p_l9_48b1474cb7_47 = _Cell(value_47)
        value_49 = local_t2p_l9_48b1474cb7_47
        value_50 = value_49
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_42, value_50, True)
        value_52 = local_t2p_l8_73d7c64049_24
        value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_54 = _Cell(value_53)
        value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toPrimitive", True)
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_54, value_56], 2)
        local_t2p_l10_bfb1783f2d_57 = _Cell(value_57)
        value_59 = local_t2p_l10_bfb1783f2d_57
        value_60 = value_59
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_52, value_60, True)
        value_62 = local_t2p_l4_683efe3e44_7
        if value_62.tag != 7:
            raise PortableFault(1, None)
        value_63 = (value_62._payload[0] if type(value_62._payload) is tuple else value_62._payload[0].get())
        value_64 = local_t2p_l6_67104717c4_17
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_63, "prototype", value_64, False, False, False, True)
        value_66 = local_t2p_l6_67104717c4_17
        if value_66.tag != 7:
            raise PortableFault(1, None)
        value_67 = (value_66._payload[0] if type(value_66._payload) is tuple else value_66._payload[0].get())
        value_68 = local_t2p_l4_683efe3e44_7
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_67, "constructor", value_68, False, True, True, True)
        value_70 = local_t2p_l6_67104717c4_17
        if value_70.tag != 7:
            raise PortableFault(1, None)
        value_71 = (value_70._payload[0] if type(value_70._payload) is tuple else value_70._payload[0].get())
        value_72 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "Crypto", True)
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_71, value_72, value_73, False, False, True, True)
        value_75 = local_t2p_l2_2f5406a576_0
        value_76 = _Cell(value_75)
        value_77 = local_t2p_l8_73d7c64049_24
        value_78 = _Cell(value_77)
        def value_79(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_80 = capture0._value if not capture0._state else capture0.get()
                value_81 = _Cell(value_80)
                value_82 = capture1._value if not capture1._state else capture1.get()
                value_83 = _storage._copy_e18b50ad06c684(value_82, True)
                value_84 = _Cell(value_83)
                return value_79(value_81, value_84)
            return _Function(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27, invoke, clone, state._function_code(unit_09f79c5009ca.fn_t2p_rt_browser_document_owner_ts_t2p_sta_6faa54fc27), (state, capture0, capture1,))
        value_85 = value_79(value_76, value_78)
        value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getRandomValues", 1.0, "function getRandomValues() { [native code] }", False, True, value_85, True)
        local_t2p_l11_3de17e38ad_86 = value_86
        value_88 = local_t2p_l6_67104717c4_17
        if value_88.tag != 7:
            raise PortableFault(1, None)
        value_89 = (value_88._payload[0] if type(value_88._payload) is tuple else value_88._payload[0].get())
        value_90 = local_t2p_l11_3de17e38ad_86
        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_89, "getRandomValues", value_90, True, True, True, True)
        local_t2p_l12_ce5cecb714_91 = 0.0
        while True:
            value_93 = local_t2p_l12_ce5cecb714_91
            value_94 = local_t2p_l3_4724bf89c3_1
            if value_94.tag != 7:
                raise PortableFault(1, None)
            value_95 = (value_94._payload[0] if type(value_94._payload) is tuple else value_94._payload[0].get())
            if value_95 is None:
                raise PortableFault(1, None)
            value_96 = value_95._value if not value_95._state else value_95.get()
            value_97 = (value_96._fields[3].get() if value_96._addressed & (1 << 3) else value_96._fields[3])
            if value_97 is None:
                raise PortableFault(1, None)
            value_98 = value_97._value if not value_97._state else value_97.get()
            value_99 = len(value_98.cells)
            value_100 = int(value_99) & ((1 << 64) - 1)
            value_101 = float(value_100)
            value_102 = value_93 < value_101
            value_103 = value_102
            if not value_103:
                break
            try:
                value_104 = local_t2p_l3_4724bf89c3_1
                if value_104.tag != 7:
                    raise PortableFault(1, None)
                value_105 = (value_104._payload[0] if type(value_104._payload) is tuple else value_104._payload[0].get())
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105._value if not value_105._state else value_105.get()
                value_107 = (value_106._fields[3].get() if value_106._addressed & (1 << 3) else value_106._fields[3])
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107._value if not value_107._state else value_107.get()
                value_109 = local_t2p_l12_ce5cecb714_91
                value_110 = value_109
                if math.isnan(value_110):
                    value_110 = 0
                elif math.isinf(value_110):
                    value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                else:
                    value_110 = int(value_110)
                value_111 = int(value_110) & ((1 << 64) - 1)
                if value_111 < 0 or value_111 >= len(value_108.cells):
                    raise PortableFault(1, None)
                value_112 = value_108.cells[value_111]
                value_112 = value_112._value if not value_112._state else value_112.get()
                local_t2p_l13_7c5e0b83ce_112 = value_112
                value_114 = local_t2p_l13_7c5e0b83ce_112
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = (value_115._fields[0].get() if value_115._addressed & (1 << 0) else value_115._fields[0])
                value_117 = value_116.tag
                value_118 = value_117 != 4
                value_119 = value_118
                if not value_118:
                    value_120 = local_t2p_l13_7c5e0b83ce_112
                    if value_120 is None:
                        raise PortableFault(1, None)
                    value_121 = value_120._value if not value_120._state else value_120.get()
                    value_122 = (value_121._fields[0].get() if value_121._addressed & (1 << 0) else value_121._fields[0])
                    if value_122.tag != 4:
                        raise PortableFault(1, None)
                    value_123 = (value_122._payload[0] if type(value_122._payload) is tuple else value_122._payload[0].get())
                    value_124 = value_123 != "crypto"
                    value_119 = value_124
                if value_119:
                    raise _Continue()
                else:
                    pass
                value_125 = local_t2p_l13_7c5e0b83ce_112
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125._value if not value_125._state else value_125.get()
                value_127 = (value_126._fields[4].get() if value_126._addressed & (1 << 4) else value_126._fields[4])
                value_128 = not (value_127)
                value_129 = value_128
                if not value_128:
                    value_130 = local_t2p_l13_7c5e0b83ce_112
                    if value_130 is None:
                        raise PortableFault(1, None)
                    value_131 = value_130._value if not value_130._state else value_130.get()
                    value_132 = (value_131._fields[8].get() if value_131._addressed & (1 << 8) else value_131._fields[8])
                    value_133 = value_132 == ""
                    value_129 = value_133
                if value_129:
                    value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: expected an unbound Window crypto accessor", True)
                    return value_134
                else:
                    pass
                value_135 = None
                try:
                    value_137 = local_t2p_l13_7c5e0b83ce_112
                    if value_137 is None:
                        raise PortableFault(1, None)
                    value_138 = value_137._value if not value_137._state else value_137.get()
                    value_136 = value_138
                except PortableFault as value_139:
                    value_135 = value_139
                    value_136 = None
                value_140 = local_t2p_l3_4724bf89c3_1
                value_141 = _Cell(value_140)
                value_142 = local_t2p_l8_73d7c64049_24
                value_143 = _Cell(value_142)
                def value_144(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_145 = capture0._value if not capture0._state else capture0.get()
                        value_146 = _storage._copy_e18b50ad06c684(value_145, True)
                        value_147 = _Cell(value_146)
                        value_148 = capture1._value if not capture1._state else capture1.get()
                        value_149 = _storage._copy_e18b50ad06c684(value_148, True)
                        value_150 = _Cell(value_149)
                        return value_144(value_147, value_150)
                    return _Function(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b, invoke, clone, state._function_code(unit_5573b240bfc1.fn_t2p_rt_browser_document_owner_ts_t2p_sta_2d7e526f1b), (state, capture0, capture1,))
                value_151 = value_144(value_141, value_143)
                value_152 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get crypto", 0.0, "function get crypto() { [native code] }", False, True, value_151, True)
                if value_135 is not None:
                    raise value_135
                value_136._cell(2).value = value_152
                value_153 = None
                try:
                    value_155 = local_t2p_l13_7c5e0b83ce_112
                    if value_155 is None:
                        raise PortableFault(1, None)
                    value_156 = value_155._value if not value_155._state else value_155.get()
                    value_154 = value_156
                except PortableFault as value_157:
                    value_153 = value_157
                    value_154 = None
                if value_153 is not None:
                    raise value_153
                value_154._cell(8).value = ""
                value_158 = local_t2p_l4_683efe3e44_7
                return value_158
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_159 = local_t2p_l12_ce5cecb714_91
                value_160 = value_159 + 1.0
                local_t2p_l12_ce5cecb714_91 = value_160
            except _Continue:
                continue
            except _Break:
                break
        value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing Window crypto accessor", True)
        return value_161
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_f051d49b5e = False
def fn_t2p_rt_browser_document_owner_ts_jsBrows_f051d49b5e(state, local_t2p_l122_6062ad4e09_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_jsBrows_f051d49b5e"
    if not _by_value:
        local_t2p_l122_6062ad4e09_0 = local_t2p_l122_6062ad4e09_0._value if not local_t2p_l122_6062ad4e09_0._state else local_t2p_l122_6062ad4e09_0.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_f051d49b5e, unit_557cc4ea44b0, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_f051d49b5e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_f051d49b5e = True
    try:
        value_2 = local_t2p_l122_6062ad4e09_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[15].get() if value_3._addressed & (1 << 15) else value_3._fields[15])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
        local_t2p_l123_b768544202_6 = value_6
        value_8 = None
        try:
            value_10 = local_t2p_l122_6062ad4e09_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[15].get() if value_11._addressed & (1 << 15) else value_11._fields[15])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_9 = value_13
        except PortableFault as value_14:
            value_8 = value_14
            value_9 = None
        value_15 = _Vector([], 0)
        local_t2p_l124_90f030d837_15 = _Cell(value_15)
        value_17 = local_t2p_l124_90f030d837_15
        value_18 = value_17
        if value_8 is not None:
            raise value_8
        value_9._cell(4).value = value_18
        local_t2p_l125_dfc203f750_18 = 0.0
        while True:
            value_20 = local_t2p_l125_dfc203f750_18
            value_21 = local_t2p_l123_b768544202_6
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = len(value_22.cells)
            value_24 = int(value_23) & ((1 << 64) - 1)
            value_25 = float(value_24)
            value_26 = value_20 < value_25
            value_27 = value_26
            if not value_27:
                break
            try:
                value_28 = local_t2p_l122_6062ad4e09_0
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                value_31 = local_t2p_l123_b768544202_6
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l125_dfc203f750_18
                value_34 = value_33
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_36 = value_32.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                value_37 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_30, value_36, True)
                local_t2p_l126_a538c967b7_37 = value_37
                value_39 = local_t2p_l122_6062ad4e09_0
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                value_42 = local_t2p_l126_a538c967b7_37
                value_43 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d(state, value_41, value_42, "scroll", True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l125_dfc203f750_18
                value_45 = value_44 + 1.0
                local_t2p_l125_dfc203f750_18 = value_45
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2768143a = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2768143a(state, local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2768143a"
    if not _by_value:
        local_t2p_l234_99f8724dff_0 = local_t2p_l234_99f8724dff_0._value if not local_t2p_l234_99f8724dff_0._state else local_t2p_l234_99f8724dff_0.get()
        local_t2p_l235_26c22d455c_1 = local_t2p_l235_26c22d455c_1._value if not local_t2p_l235_26c22d455c_1._state else local_t2p_l235_26c22d455c_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2768143a, unit_5194114b9483
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2768143a:
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a2768143a = True
    try:
        value_3 = local_t2p_l234_99f8724dff_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l234_99f8724dff_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
            value_10 = local_t2p_l235_26c22d455c_1
            value_11 = value_9 != value_10
            value_6 = value_11
        value_12 = value_6
        if value_6:
            value_13 = local_t2p_l234_99f8724dff_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[9].get() if value_14._addressed & (1 << 9) else value_14._fields[9])
            value_16 = local_t2p_l235_26c22d455c_1
            value_17 = -(1.0)
            if value_15 is None:
                raise PortableFault(1, None)
            value_18 = value_15.invoke(value_16, False, True, value_17)
            value_12 = value_18
        if value_12:
            value_19 = local_t2p_l234_99f8724dff_0
            value_20 = local_t2p_l235_26c22d455c_1
            value_21 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_19, value_20, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ffdbf2c9cc = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_ffdbf2c9cc(state, local_t2p_l414_2e85eb511f_0, local_t2p_l415_301f0c8f2d_1, local_t2p_l416_80449e707c_2, local_t2p_l417_d86c330bbb_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_ffdbf2c9cc"
    if not _by_value:
        local_t2p_l414_2e85eb511f_0 = local_t2p_l414_2e85eb511f_0._value if not local_t2p_l414_2e85eb511f_0._state else local_t2p_l414_2e85eb511f_0.get()
        local_t2p_l415_301f0c8f2d_1 = local_t2p_l415_301f0c8f2d_1._value if not local_t2p_l415_301f0c8f2d_1._state else local_t2p_l415_301f0c8f2d_1.get()
        local_t2p_l416_80449e707c_2 = local_t2p_l416_80449e707c_2._value if not local_t2p_l416_80449e707c_2._state else local_t2p_l416_80449e707c_2.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ffdbf2c9cc, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ffdbf2c9cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ffdbf2c9cc = True
    try:
        value_5 = local_t2p_l415_301f0c8f2d_1
        value_6 = local_t2p_l414_2e85eb511f_0
        value_7 = local_t2p_l416_80449e707c_2
        if value_6 is None:
            raise PortableFault(1, None)
        value_8 = value_6.invoke(value_7)
        if value_5 is None:
            raise PortableFault(1, None)
        value_9 = value_5.invoke(value_8)
        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
