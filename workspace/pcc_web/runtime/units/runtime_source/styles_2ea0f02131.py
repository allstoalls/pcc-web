# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_styles_ts_cellExport_566____33fe442efc = False
def fn_t2p_rt_styles_ts_cellExport_566____33fe442efc(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, _by_value=False):
    "Generated function: fn_t2p_rt_styles_ts_cellExport_566____33fe442efc"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
    global _linked_fn_t2p_rt_styles_ts_cellExport_566____33fe442efc, unit_5f1acd6a945c
    if not _linked_fn_t2p_rt_styles_ts_cellExport_566____33fe442efc:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_rt_styles_ts_cellExport_566____33fe442efc = True
    try:
        value_4 = local_t2p_l1_135d58562b_1
        value_5 = local_t2p_l0_f2d30b3280_0
        value_6 = local_t2p_l1_135d58562b_1
        value_7 = local_t2p_l2_2f5406a576_2
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke():
                return fn_t2p_rt_styles_ts_t2p_static_fn_683____6cf8b6b0ea(state, capture0)
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                return value_9(value_11)
            return _Function(fn_t2p_rt_styles_ts_t2p_static_fn_683____6cf8b6b0ea, invoke, clone, state._function_code(fn_t2p_rt_styles_ts_t2p_static_fn_683____6cf8b6b0ea), (state, capture0,))
        value_12 = value_9(value_8)
        value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_4, value_5, value_6, value_12, True)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af = False
def fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, local_t2p_l5_b0cb50bf84_2, local_t2p_l6_67104717c4_3, local_t2p_l7_cf2c831fd4_4, local_t2p_l8_73d7c64049_5, local_t2p_l9_48b1474cb7_6, _by_value=False):
    "Generated function: fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
        local_t2p_l4_683efe3e44_1 = local_t2p_l4_683efe3e44_1._value if not local_t2p_l4_683efe3e44_1._state else local_t2p_l4_683efe3e44_1.get()
        local_t2p_l5_b0cb50bf84_2 = local_t2p_l5_b0cb50bf84_2._value if not local_t2p_l5_b0cb50bf84_2._state else local_t2p_l5_b0cb50bf84_2.get()
        local_t2p_l6_67104717c4_3 = local_t2p_l6_67104717c4_3._value if not local_t2p_l6_67104717c4_3._state else local_t2p_l6_67104717c4_3.get()
        local_t2p_l7_cf2c831fd4_4 = local_t2p_l7_cf2c831fd4_4._value if not local_t2p_l7_cf2c831fd4_4._state else local_t2p_l7_cf2c831fd4_4.get()
        local_t2p_l8_73d7c64049_5 = local_t2p_l8_73d7c64049_5._value if not local_t2p_l8_73d7c64049_5._state else local_t2p_l8_73d7c64049_5.get()
        local_t2p_l9_48b1474cb7_6 = local_t2p_l9_48b1474cb7_6._value if not local_t2p_l9_48b1474cb7_6._state else local_t2p_l9_48b1474cb7_6.get()
    global _linked_fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af, unit_5f1acd6a945c, unit_978244ecfe9e, unit_fa6768f26563
    if not _linked_fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af = True
    try:
        value_8 = local_t2p_l3_4724bf89c3_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = local_t2p_l4_683efe3e44_1
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = len(value_14.cells)
        value_16 = int(value_15) & ((1 << 64) - 1)
        value_17 = float(value_16)
        value_18 = value_12 != value_17
        value_19 = value_18
        if not value_18:
            value_20 = local_t2p_l6_67104717c4_3
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = local_t2p_l7_cf2c831fd4_4
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = len(value_26.cells)
            value_28 = int(value_27) & ((1 << 64) - 1)
            value_29 = float(value_28)
            value_30 = value_24 != value_29
            value_19 = value_30
        value_31 = value_19
        if not value_19:
            value_32 = local_t2p_l6_67104717c4_3
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = len(value_33.cells)
            value_35 = int(value_34) & ((1 << 64) - 1)
            value_36 = float(value_35)
            value_37 = local_t2p_l8_73d7c64049_5
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = len(value_38.cells)
            value_40 = int(value_39) & ((1 << 64) - 1)
            value_41 = float(value_40)
            value_42 = value_36 != value_41
            value_31 = value_42
        if value_31:
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: inconsistent native stylesheet exports", True)
        else:
            pass
        value_44 = _Vector([], 0)
        local_t2p_l10_bfb1783f2d_44 = _Cell(value_44)
        value_46 = local_t2p_l10_bfb1783f2d_44
        value_47 = value_46
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_47, True)
        local_t2p_l11_3de17e38ad_48 = value_48
        value_50 = _Vector([], 0)
        local_t2p_l12_ce5cecb714_50 = _Cell(value_50)
        value_52 = local_t2p_l12_ce5cecb714_50
        value_53 = value_52
        local_t2p_l13_7c5e0b83ce_53 = value_53
        value_55 = _Vector([], 0)
        local_t2p_l14_1e0578a88a_55 = _Cell(value_55)
        value_57 = local_t2p_l14_1e0578a88a_55
        value_58 = value_57
        local_t2p_l15_c11a0aeb31_58 = value_58
        local_t2p_l16_0ee134e0ea_59 = 0.0
        while True:
            value_61 = local_t2p_l16_0ee134e0ea_59
            value_62 = local_t2p_l3_4724bf89c3_0
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = len(value_63.cells)
            value_65 = int(value_64) & ((1 << 64) - 1)
            value_66 = float(value_65)
            value_67 = value_61 < value_66
            value_68 = value_67
            if not value_68:
                break
            try:
                value_69 = local_t2p_l3_4724bf89c3_0
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_71 = local_t2p_l16_0ee134e0ea_59
                value_72 = value_71
                if math.isnan(value_72):
                    value_72 = 0
                elif math.isinf(value_72):
                    value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                else:
                    value_72 = int(value_72)
                value_73 = int(value_72) & ((1 << 64) - 1)
                if value_73 < 0 or value_73 >= len(value_70.cells):
                    raise PortableFault(1, None)
                value_74 = value_70.cells[value_73]
                value_74 = value_74._value if not value_74._state else value_74.get()
                value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_74, False, True)
                local_t2p_l17_abcbcd630c_75 = value_75
                value_77 = local_t2p_l13_7c5e0b83ce_53
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = local_t2p_l17_abcbcd630c_75
                value_80 = value_78.capacity
                try:
                    value_78.cells.append(_Cell(value_79))
                    value_81 = len(value_78.cells)
                    value_78.capacity = value_80 if value_81 <= value_80 else max(value_81, max(1, value_80 * 2))
                    if value_78.capacity != value_80:
                        value_78.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_82 = local_t2p_l15_c11a0aeb31_58
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82._value if not value_82._state else value_82.get()
                value_84 = local_t2p_l11_3de17e38ad_48
                value_85 = local_t2p_l3_4724bf89c3_0
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85._value if not value_85._state else value_85.get()
                value_87 = local_t2p_l16_0ee134e0ea_59
                value_88 = value_87
                if math.isnan(value_88):
                    value_88 = 0
                elif math.isinf(value_88):
                    value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                else:
                    value_88 = int(value_88)
                value_89 = int(value_88) & ((1 << 64) - 1)
                if value_89 < 0 or value_89 >= len(value_86.cells):
                    raise PortableFault(1, None)
                value_90 = value_86.cells[value_89]
                value_90 = value_90._value if not value_90._state else value_90.get()
                value_91 = local_t2p_l17_abcbcd630c_75
                value_92 = fn_t2p_rt_styles_ts_cellExport_566____33fe442efc(state, value_84, value_90, value_91, True)
                value_93 = value_83.capacity
                try:
                    value_83.cells.append(_Cell(value_92))
                    value_94 = len(value_83.cells)
                    value_83.capacity = value_93 if value_94 <= value_93 else max(value_94, max(1, value_93 * 2))
                    if value_83.capacity != value_93:
                        value_83.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_95 = local_t2p_l16_0ee134e0ea_59
                value_96 = value_95 + 1.0
                local_t2p_l16_0ee134e0ea_59 = value_96
            except _Continue:
                continue
            except _Break:
                break
        value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "default", False, True)
        local_t2p_l18_8601e4b9fd_97 = value_97
        value_99 = local_t2p_l5_b0cb50bf84_2
        value_100 = value_99 != "none"
        if value_100:
            value_101 = local_t2p_l15_c11a0aeb31_58
            if value_101 is None:
                raise PortableFault(1, None)
            value_102 = value_101._value if not value_101._state else value_101.get()
            value_103 = local_t2p_l11_3de17e38ad_48
            value_104 = local_t2p_l18_8601e4b9fd_97
            value_105 = fn_t2p_rt_styles_ts_cellExport_566____33fe442efc(state, value_103, "default", value_104, True)
            value_106 = value_102.capacity
            try:
                value_102.cells.append(_Cell(value_105))
                value_107 = len(value_102.cells)
                value_102.capacity = value_106 if value_107 <= value_106 else max(value_107, max(1, value_106 * 2))
                if value_102.capacity != value_106:
                    value_102.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_108 = local_t2p_l11_3de17e38ad_48
        def value_109():
            def invoke():
                return fn_t2p_rt_styles_ts_t2p_static_fn_1572____4342df4ebe(state)
            def clone():
                return value_109()
            return _Function(fn_t2p_rt_styles_ts_t2p_static_fn_1572____4342df4ebe, invoke, clone, state._function_code(fn_t2p_rt_styles_ts_t2p_static_fn_1572____4342df4ebe), (state, ))
        value_110 = value_109()
        value_111 = local_t2p_l3_4724bf89c3_0
        value_112 = _Cell(value_111)
        value_113 = local_t2p_l4_683efe3e44_1
        value_114 = _Cell(value_113)
        value_115 = local_t2p_l5_b0cb50bf84_2
        value_116 = _Cell(value_115)
        value_117 = local_t2p_l6_67104717c4_3
        value_118 = _Cell(value_117)
        value_119 = local_t2p_l7_cf2c831fd4_4
        value_120 = _Cell(value_119)
        value_121 = local_t2p_l8_73d7c64049_5
        value_122 = _Cell(value_121)
        value_123 = local_t2p_l9_48b1474cb7_6
        value_124 = _Cell(value_123)
        value_125 = local_t2p_l13_7c5e0b83ce_53
        value_126 = _Cell(value_125)
        value_127 = local_t2p_l18_8601e4b9fd_97
        value_128 = _Cell(value_127)
        def value_129(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
            def invoke():
                return fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8)
            def clone():
                value_130 = capture0._value if not capture0._state else capture0.get()
                value_131 = _Cell(value_130)
                value_132 = capture1._value if not capture1._state else capture1.get()
                value_133 = _Cell(value_132)
                value_134 = capture2._value if not capture2._state else capture2.get()
                value_135 = _Cell(value_134)
                value_136 = capture3._value if not capture3._state else capture3.get()
                value_137 = _Cell(value_136)
                value_138 = capture4._value if not capture4._state else capture4.get()
                value_139 = _Cell(value_138)
                value_140 = capture5._value if not capture5._state else capture5.get()
                value_141 = _Cell(value_140)
                value_142 = capture6._value if not capture6._state else capture6.get()
                value_143 = _Cell(value_142)
                value_144 = capture7._value if not capture7._state else capture7.get()
                value_145 = _Cell(value_144)
                value_146 = capture8._value if not capture8._state else capture8.get()
                value_147 = _Cell(value_146)
                return value_129(value_131, value_133, value_135, value_137, value_139, value_141, value_143, value_145, value_147)
            return _Function(fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97, invoke, clone, state._function_code(fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
        value_148 = value_129(value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128)
        value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_108, value_110, value_148, True)
        value_150 = local_t2p_l11_3de17e38ad_48
        value_151 = local_t2p_l15_c11a0aeb31_58
        value_152 = _Cell(value_151)
        def value_153(capture0):
            def invoke():
                return fn_t2p_rt_styles_ts_t2p_static_fn_2131____3245e479eb(state, capture0)
            def clone():
                value_154 = capture0._value if not capture0._state else capture0.get()
                value_155 = _Cell(value_154)
                return value_153(value_155)
            return _Function(fn_t2p_rt_styles_ts_t2p_static_fn_2131____3245e479eb, invoke, clone, state._function_code(fn_t2p_rt_styles_ts_t2p_static_fn_2131____3245e479eb), (state, capture0,))
        value_156 = value_153(value_152)
        def value_157():
            def invoke():
                return fn_t2p_rt_styles_ts_t2p_static_fn_2160____c210de078a(state)
            def clone():
                return value_157()
            return _Function(fn_t2p_rt_styles_ts_t2p_static_fn_2160____c210de078a, invoke, clone, state._function_code(fn_t2p_rt_styles_ts_t2p_static_fn_2160____c210de078a), (state, ))
        value_158 = value_157()
        value_159 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_150, value_156, value_158, True)
        value_160 = local_t2p_l11_3de17e38ad_48
        return value_160
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_styles_ts_t2p_static_fn_683____6cf8b6b0ea(state, local_t2p_l19_4c1a73dcb3_0, _by_value=False):
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_683____6cf8b6b0ea"
    if not _by_value:
        local_t2p_l19_4c1a73dcb3_0 = local_t2p_l19_4c1a73dcb3_0._value if not local_t2p_l19_4c1a73dcb3_0._state else local_t2p_l19_4c1a73dcb3_0.get()
    _leaf_result = None
    value_2 = local_t2p_l19_4c1a73dcb3_0
    _leaf_result = value_2
    return _leaf_result

def fn_t2p_rt_styles_ts_t2p_static_fn_1572____4342df4ebe(state):
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_1572____4342df4ebe"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l20_414de710bd_1 = _Cell(value_1)
        value_3 = local_t2p_l20_414de710bd_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97 = False
def fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3, local_t2p_l25_e68f9c066f_4, local_t2p_l26_3953cfda15_5, local_t2p_l27_bbe1d21ecf_6, local_t2p_l28_fa5f01525c_7, local_t2p_l29_4c5d1997b2_8, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
        local_t2p_l23_70c7383ef8_2 = local_t2p_l23_70c7383ef8_2._value if not local_t2p_l23_70c7383ef8_2._state else local_t2p_l23_70c7383ef8_2.get()
        local_t2p_l24_80c640f929_3 = local_t2p_l24_80c640f929_3._value if not local_t2p_l24_80c640f929_3._state else local_t2p_l24_80c640f929_3.get()
        local_t2p_l25_e68f9c066f_4 = local_t2p_l25_e68f9c066f_4._value if not local_t2p_l25_e68f9c066f_4._state else local_t2p_l25_e68f9c066f_4.get()
        local_t2p_l26_3953cfda15_5 = local_t2p_l26_3953cfda15_5._value if not local_t2p_l26_3953cfda15_5._state else local_t2p_l26_3953cfda15_5.get()
        local_t2p_l27_bbe1d21ecf_6 = local_t2p_l27_bbe1d21ecf_6._value if not local_t2p_l27_bbe1d21ecf_6._state else local_t2p_l27_bbe1d21ecf_6.get()
        local_t2p_l28_fa5f01525c_7 = local_t2p_l28_fa5f01525c_7._value if not local_t2p_l28_fa5f01525c_7._state else local_t2p_l28_fa5f01525c_7.get()
        local_t2p_l29_4c5d1997b2_8 = local_t2p_l29_4c5d1997b2_8._value if not local_t2p_l29_4c5d1997b2_8._state else local_t2p_l29_4c5d1997b2_8.get()
    global _linked_fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c5fed1039dd5, unit_fa6768f26563
    if not _linked_fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97 = True
    try:
        local_t2p_l30_f4b3324412_9 = 0.0
        while True:
            value_11 = local_t2p_l30_f4b3324412_9
            value_12 = local_t2p_l21_5df930dc86_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_11 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l28_fa5f01525c_7
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l30_f4b3324412_9
                value_22 = value_21
                if math.isnan(value_22):
                    value_22 = 0
                elif math.isinf(value_22):
                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                else:
                    value_22 = int(value_22)
                value_23 = int(value_22) & ((1 << 64) - 1)
                if value_23 < 0 or value_23 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_24 = value_20.cells[value_23]
                value_24 = value_24._value if not value_24._state else value_24.get()
                value_25 = local_t2p_l22_ac72df1520_1
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l30_f4b3324412_9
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
                value_30 = value_26.cells[value_29]
                value_30 = value_30._value if not value_30._state else value_30.get()
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_30, True)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_31, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_33 = local_t2p_l30_f4b3324412_9
                value_34 = value_33 + 1.0
                local_t2p_l30_f4b3324412_9 = value_34
            except _Continue:
                continue
            except _Break:
                break
        value_35 = local_t2p_l23_70c7383ef8_2
        value_36 = value_35 == "text"
        if value_36:
            value_37 = local_t2p_l29_4c5d1997b2_8
            value_38 = local_t2p_l27_bbe1d21ecf_6
            value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_38, True)
            value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_39, True)
        else:
            value_41 = local_t2p_l23_70c7383ef8_2
            value_42 = value_41 == "object"
            if value_42:
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l31_c45a39a612_43 = value_43
                local_t2p_l32_adacdc6612_44 = 0.0
                while True:
                    value_46 = local_t2p_l32_adacdc6612_44
                    value_47 = local_t2p_l24_80c640f929_3
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = len(value_48.cells)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    value_51 = float(value_50)
                    value_52 = value_46 < value_51
                    value_53 = value_52
                    if not value_53:
                        break
                    try:
                        value_54 = local_t2p_l25_e68f9c066f_4
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_56 = local_t2p_l32_adacdc6612_44
                        value_57 = value_56
                        if math.isnan(value_57):
                            value_57 = 0
                        elif math.isinf(value_57):
                            value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                        else:
                            value_57 = int(value_57)
                        value_58 = int(value_57) & ((1 << 64) - 1)
                        if value_58 < 0 or value_58 >= len(value_55.cells):
                            raise PortableFault(1, None)
                        value_59 = value_55.cells[value_58]
                        value_59 = value_59._value if not value_59._state else value_59.get()
                        value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_59, True)
                        local_t2p_l33_2273933e52_60 = value_60
                        value_62 = local_t2p_l26_3953cfda15_5
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62._value if not value_62._state else value_62.get()
                        value_64 = local_t2p_l32_adacdc6612_44
                        value_65 = value_64
                        if math.isnan(value_65):
                            value_65 = 0
                        elif math.isinf(value_65):
                            value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                        else:
                            value_65 = int(value_65)
                        value_66 = int(value_65) & ((1 << 64) - 1)
                        if value_66 < 0 or value_66 >= len(value_63.cells):
                            raise PortableFault(1, None)
                        value_67 = value_63.cells[value_66]
                        value_67 = value_67._value if not value_67._state else value_67.get()
                        if value_67:
                            value_68 = local_t2p_l31_c45a39a612_43
                            value_69 = local_t2p_l33_2273933e52_60
                            value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsLiteralPrototype_21443__f38fd9ee8b(state, value_68, value_69, True)
                        else:
                            value_71 = local_t2p_l31_c45a39a612_43
                            value_72 = local_t2p_l24_80c640f929_3
                            if value_72 is None:
                                raise PortableFault(1, None)
                            value_73 = value_72._value if not value_72._state else value_72.get()
                            value_74 = local_t2p_l32_adacdc6612_44
                            value_75 = value_74
                            if math.isnan(value_75):
                                value_75 = 0
                            elif math.isinf(value_75):
                                value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                            else:
                                value_75 = int(value_75)
                            value_76 = int(value_75) & ((1 << 64) - 1)
                            if value_76 < 0 or value_76 >= len(value_73.cells):
                                raise PortableFault(1, None)
                            value_77 = value_73.cells[value_76]
                            value_77 = value_77._value if not value_77._state else value_77.get()
                            value_78 = local_t2p_l33_2273933e52_60
                            value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_71, value_77, value_78, True)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_80 = local_t2p_l32_adacdc6612_44
                        value_81 = value_80 + 1.0
                        local_t2p_l32_adacdc6612_44 = value_81
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_82 = local_t2p_l29_4c5d1997b2_8
                value_83 = local_t2p_l31_c45a39a612_43
                value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_83, True)
            else:
                value_85 = local_t2p_l23_70c7383ef8_2
                value_86 = value_85 != "none"
                if value_86:
                    value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: unsupported native stylesheet default", True)
                else:
                    pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_styles_ts_t2p_static_fn_2131____3245e479eb(state, local_t2p_l34_ff37ecc8ca_0, _by_value=False):
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_2131____3245e479eb"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
    _leaf_result = None
    value_2 = local_t2p_l34_ff37ecc8ca_0
    _leaf_result = value_2
    return _leaf_result

def fn_t2p_rt_styles_ts_t2p_static_fn_2160____c210de078a(state):
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_2160____c210de078a"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l35_b2aa569bbd_1 = _Cell(value_1)
        value_3 = local_t2p_l35_b2aa569bbd_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
