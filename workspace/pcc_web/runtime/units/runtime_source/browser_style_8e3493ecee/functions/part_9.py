# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_style_ts_cssName_11753____a87eb0678c(state, local_t2p_l127_ca7e0756c7_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_cssName_11753____a87eb0678c"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_0 = local_t2p_l127_ca7e0756c7_0._value if not local_t2p_l127_ca7e0756c7_0._state else local_t2p_l127_ca7e0756c7_0.get()
    try:
        value_2 = local_t2p_l127_ca7e0756c7_0
        value_3 = value_2 == "userSelect"
        if value_3:
            return "user-select"
        else:
            pass
        value_4 = local_t2p_l127_ca7e0756c7_0
        value_5 = value_4 == "whiteSpace"
        if value_5:
            return "white-space"
        else:
            pass
        value_6 = local_t2p_l127_ca7e0756c7_0
        value_7 = value_6 == "wordBreak"
        if value_7:
            return "word-break"
        else:
            pass
        value_8 = local_t2p_l127_ca7e0756c7_0
        value_9 = value_8 == "scrollBehavior"
        if value_9:
            return "scroll-behavior"
        else:
            pass
        value_10 = local_t2p_l127_ca7e0756c7_0
        value_11 = value_10 == "overflowAnchor"
        if value_11:
            return "overflow-anchor"
        else:
            pass
        value_12 = local_t2p_l127_ca7e0756c7_0
        value_13 = value_12 == "gridColumn"
        if value_13:
            return "grid-column"
        else:
            pass
        value_14 = local_t2p_l127_ca7e0756c7_0
        value_15 = value_14 == "gridRow"
        if value_15:
            return "grid-row"
        else:
            pass
        value_16 = local_t2p_l127_ca7e0756c7_0
        value_17 = value_16 == "gridArea"
        if value_17:
            return "grid-area"
        else:
            pass
        value_18 = local_t2p_l127_ca7e0756c7_0
        value_19 = value_18 == "gridColumnStart"
        if value_19:
            return "grid-column-start"
        else:
            pass
        value_20 = local_t2p_l127_ca7e0756c7_0
        value_21 = value_20 == "gridColumnEnd"
        if value_21:
            return "grid-column-end"
        else:
            pass
        value_22 = local_t2p_l127_ca7e0756c7_0
        value_23 = value_22 == "gridRowStart"
        if value_23:
            return "grid-row-start"
        else:
            pass
        value_24 = local_t2p_l127_ca7e0756c7_0
        value_25 = value_24 == "gridRowEnd"
        if value_25:
            return "grid-row-end"
        else:
            pass
        value_26 = local_t2p_l127_ca7e0756c7_0
        value_27 = value_26 == "colorScheme"
        if value_27:
            return "color-scheme"
        else:
            pass
        value_28 = local_t2p_l127_ca7e0756c7_0
        value_29 = value_28 == "gridTemplateColumns"
        if value_29:
            return "grid-template-columns"
        else:
            pass
        value_30 = local_t2p_l127_ca7e0756c7_0
        value_31 = value_30 == "gridTemplateRows"
        if value_31:
            return "grid-template-rows"
        else:
            pass
        value_32 = local_t2p_l127_ca7e0756c7_0
        value_33 = value_32 == "anchorName"
        if value_33:
            return "anchor-name"
        else:
            pass
        value_34 = local_t2p_l127_ca7e0756c7_0
        value_35 = value_34 == "positionAnchor"
        if value_35:
            return "position-anchor"
        else:
            pass
        value_36 = local_t2p_l127_ca7e0756c7_0
        value_37 = value_36 == "minWidth"
        if value_37:
            return "min-width"
        else:
            pass
        value_38 = local_t2p_l127_ca7e0756c7_0
        value_39 = value_38 == "minHeight"
        if value_39:
            return "min-height"
        else:
            pass
        value_40 = local_t2p_l127_ca7e0756c7_0
        value_41 = value_40 == "maxWidth"
        if value_41:
            return "max-width"
        else:
            pass
        value_42 = local_t2p_l127_ca7e0756c7_0
        value_43 = value_42 == "maxHeight"
        if value_43:
            return "max-height"
        else:
            pass
        value_44 = local_t2p_l127_ca7e0756c7_0
        value_45 = value_44 == "overflowX"
        if value_45:
            return "overflow-x"
        else:
            pass
        value_46 = local_t2p_l127_ca7e0756c7_0
        value_47 = value_46 == "overflowY"
        if value_47:
            return "overflow-y"
        else:
            pass
        value_48 = local_t2p_l127_ca7e0756c7_0
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4 = False
def fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4(state, local_t2p_l156_cfe87aebb9_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4"
    if not _by_value:
        local_t2p_l156_cfe87aebb9_0 = local_t2p_l156_cfe87aebb9_0._value if not local_t2p_l156_cfe87aebb9_0._state else local_t2p_l156_cfe87aebb9_0.get()
    global _linked_fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_5d0161522735, unit_98bdfc8f3ce0, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_4 as unit_5d0161522735
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_jsBrowserStyles__f42e3dc9f4 = True
    try:
        value_2 = local_t2p_l156_cfe87aebb9_0
        value_3 = _Vector([], 0)
        local_t2p_l157_50fb04dc1b_3 = _Cell(value_3)
        value_5 = local_t2p_l157_50fb04dc1b_3
        value_6 = value_5
        value_7 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domStyleK_8cd2716679(state, True, True)
        value_8 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domStyleK_8cd2716679(state, False, True)
        value_9 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_JsBrowserStyles__101ffb126a(value_2, value_6, value_7, value_8)
        local_t2p_l158_d72a5b5a82_9 = _Cell(value_9)
        value_11 = local_t2p_l158_d72a5b5a82_9
        value_12 = value_11
        local_t2p_l159_6525af1b89_12 = value_12
        value_14 = local_t2p_l156_cfe87aebb9_0
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
        local_t2p_l160_dba3228c45_16 = value_16
        value_18 = local_t2p_l160_dba3228c45_16
        value_19 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_18, "CSSStyleDeclaration", True, True)
        local_t2p_l161_56399994a4_19 = value_19
        value_21 = _Cell("HTMLElement")
        value_22 = _Cell("SVGElement")
        value_23 = _Vector([value_21, value_22], 2)
        local_t2p_l162_8080691cd2_23 = _Cell(value_23)
        value_25 = local_t2p_l162_8080691cd2_23
        value_26 = value_25
        local_t2p_l163_2b47db7f96_26 = value_26
        local_t2p_l164_eedf7b2887_27 = 0.0
        while True:
            value_29 = local_t2p_l164_eedf7b2887_27
            value_30 = local_t2p_l163_2b47db7f96_26
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = len(value_31.cells)
            value_33 = int(value_32) & ((1 << 64) - 1)
            value_34 = float(value_33)
            value_35 = value_29 < value_34
            value_36 = value_35
            if not value_36:
                break
            try:
                value_37 = local_t2p_l163_2b47db7f96_26
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = local_t2p_l164_eedf7b2887_27
                value_40 = value_39
                if math.isnan(value_40):
                    value_40 = 0
                elif math.isinf(value_40):
                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                else:
                    value_40 = int(value_40)
                value_41 = int(value_40) & ((1 << 64) - 1)
                if value_41 < 0 or value_41 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_42 = value_38.cells[value_41]
                value_42 = value_42._value if not value_42._state else value_42.get()
                local_t2p_l165_e9f40e69ab_42 = value_42
                value_44 = local_t2p_l165_e9f40e69ab_42
                value_45 = value_44 == "SVGElement"
                if value_45:
                    value_46 = "http://www.w3.org/2000/svg"
                else:
                    value_46 = "http://www.w3.org/1999/xhtml"
                local_t2p_l166_17780fbaaa_46 = value_46
                value_48 = local_t2p_l160_dba3228c45_16
                value_49 = local_t2p_l165_e9f40e69ab_42
                value_50 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_48, value_49, True, True)
                local_t2p_l167_539316a31d_50 = value_50
                value_52 = local_t2p_l167_539316a31d_50
                value_53 = local_t2p_l165_e9f40e69ab_42
                value_54 = value_53 + ".prototype"
                value_55 = local_t2p_l159_6525af1b89_12
                value_56 = _Cell(value_55)
                value_57 = local_t2p_l160_dba3228c45_16
                value_58 = _Cell(value_57)
                value_59 = local_t2p_l161_56399994a4_19
                value_60 = _Cell(value_59)
                value_61 = local_t2p_l166_17780fbaaa_46
                value_62 = _Cell(value_61)
                def value_63(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_64 = capture0._value if not capture0._state else capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1._value if not capture1._state else capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2._value if not capture2._state else capture2.get()
                        value_69 = _storage._copy_e18b50ad06c684(value_68, True)
                        value_70 = _Cell(value_69)
                        value_71 = capture3._value if not capture3._state else capture3.get()
                        value_72 = _Cell(value_71)
                        return value_63(value_65, value_67, value_70, value_72)
                    return _Function(unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee, invoke, clone, state._function_code(unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee), (state, capture0, capture1, capture2, capture3,))
                value_73 = value_63(value_56, value_58, value_60, value_62)
                value_74 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_52, value_54, "style", "get", value_73, True)
                value_75 = local_t2p_l167_539316a31d_50
                value_76 = local_t2p_l165_e9f40e69ab_42
                value_77 = value_76 + ".prototype"
                value_78 = local_t2p_l159_6525af1b89_12
                value_79 = _Cell(value_78)
                value_80 = local_t2p_l160_dba3228c45_16
                value_81 = _Cell(value_80)
                value_82 = local_t2p_l166_17780fbaaa_46
                value_83 = _Cell(value_82)
                def value_84(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_85 = capture0._value if not capture0._state else capture0.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture1._value if not capture1._state else capture1.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture2._value if not capture2._state else capture2.get()
                        value_90 = _Cell(value_89)
                        return value_84(value_86, value_88, value_90)
                    return _Function(unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786, invoke, clone, state._function_code(unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786), (state, capture0, capture1, capture2,))
                value_91 = value_84(value_79, value_81, value_83)
                value_92 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_75, value_77, "style", "set", value_91, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_93 = local_t2p_l164_eedf7b2887_27
                value_94 = value_93 + 1.0
                local_t2p_l164_eedf7b2887_27 = value_94
            except _Continue:
                continue
            except _Break:
                break
        value_95 = [_Cell(item) for item in ("setProperty", "getPropertyValue", "getPropertyPriority", "removeProperty", "item",)]
        value_96 = _Vector(value_95, 5)
        local_t2p_l168_b0cb593167_96 = _Cell(value_96)
        value_98 = local_t2p_l168_b0cb593167_96
        value_99 = value_98
        local_t2p_l169_cfb1510321_99 = value_99
        local_t2p_l170_ee05324780_100 = 0.0
        while True:
            value_102 = local_t2p_l170_ee05324780_100
            value_103 = local_t2p_l169_cfb1510321_99
            if value_103 is None:
                raise PortableFault(1, None)
            value_104 = value_103._value if not value_103._state else value_103.get()
            value_105 = len(value_104.cells)
            value_106 = int(value_105) & ((1 << 64) - 1)
            value_107 = float(value_106)
            value_108 = value_102 < value_107
            value_109 = value_108
            if not value_109:
                break
            try:
                value_110 = local_t2p_l169_cfb1510321_99
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110._value if not value_110._state else value_110.get()
                value_112 = local_t2p_l170_ee05324780_100
                value_113 = value_112
                if math.isnan(value_113):
                    value_113 = 0
                elif math.isinf(value_113):
                    value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                else:
                    value_113 = int(value_113)
                value_114 = int(value_113) & ((1 << 64) - 1)
                if value_114 < 0 or value_114 >= len(value_111.cells):
                    raise PortableFault(1, None)
                value_115 = value_111.cells[value_114]
                value_115 = value_115._value if not value_115._state else value_115.get()
                local_t2p_l171_a234491217_115 = value_115
                value_117 = local_t2p_l161_56399994a4_19
                value_118 = local_t2p_l171_a234491217_115
                value_119 = local_t2p_l159_6525af1b89_12
                value_120 = _Cell(value_119)
                value_121 = local_t2p_l171_a234491217_115
                value_122 = _Cell(value_121)
                def value_123(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_124 = capture0._value if not capture0._state else capture0.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture1._value if not capture1._state else capture1.get()
                        value_127 = _Cell(value_126)
                        return value_123(value_125, value_127)
                    return _Function(unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d, invoke, clone, state._function_code(unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d), (state, capture0, capture1,))
                value_128 = value_123(value_120, value_122)
                value_129 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_117, "CSSStyleDeclaration.prototype", value_118, "value", value_128, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_130 = local_t2p_l170_ee05324780_100
                value_131 = value_130 + 1.0
                local_t2p_l170_ee05324780_100 = value_131
            except _Continue:
                continue
            except _Break:
                break
        value_132 = _Cell("cssText")
        value_133 = _Cell("length")
        value_134 = _Cell("parentRule")
        value_135 = _Vector([value_132, value_133, value_134], 3)
        local_t2p_l172_329f1406cf_135 = _Cell(value_135)
        value_137 = local_t2p_l172_329f1406cf_135
        value_138 = value_137
        local_t2p_l173_06567c6827_138 = value_138
        local_t2p_l174_40543aba3e_139 = 0.0
        while True:
            value_141 = local_t2p_l174_40543aba3e_139
            value_142 = local_t2p_l173_06567c6827_138
            if value_142 is None:
                raise PortableFault(1, None)
            value_143 = value_142._value if not value_142._state else value_142.get()
            value_144 = len(value_143.cells)
            value_145 = int(value_144) & ((1 << 64) - 1)
            value_146 = float(value_145)
            value_147 = value_141 < value_146
            value_148 = value_147
            if not value_148:
                break
            try:
                value_149 = local_t2p_l173_06567c6827_138
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149._value if not value_149._state else value_149.get()
                value_151 = local_t2p_l174_40543aba3e_139
                value_152 = value_151
                if math.isnan(value_152):
                    value_152 = 0
                elif math.isinf(value_152):
                    value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                else:
                    value_152 = int(value_152)
                value_153 = int(value_152) & ((1 << 64) - 1)
                if value_153 < 0 or value_153 >= len(value_150.cells):
                    raise PortableFault(1, None)
                value_154 = value_150.cells[value_153]
                value_154 = value_154._value if not value_154._state else value_154.get()
                local_t2p_l175_9a4619eb6b_154 = value_154
                value_156 = local_t2p_l161_56399994a4_19
                value_157 = local_t2p_l175_9a4619eb6b_154
                value_158 = local_t2p_l159_6525af1b89_12
                value_159 = _Cell(value_158)
                value_160 = local_t2p_l175_9a4619eb6b_154
                value_161 = _Cell(value_160)
                def value_162(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_163 = capture0._value if not capture0._state else capture0.get()
                        value_164 = _Cell(value_163)
                        value_165 = capture1._value if not capture1._state else capture1.get()
                        value_166 = _Cell(value_165)
                        return value_162(value_164, value_166)
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f), (state, capture0, capture1,))
                value_167 = value_162(value_159, value_161)
                value_168 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_156, "CSSStyleDeclaration.prototype", value_157, "get", value_167, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_169 = local_t2p_l174_40543aba3e_139
                value_170 = value_169 + 1.0
                local_t2p_l174_40543aba3e_139 = value_170
            except _Continue:
                continue
            except _Break:
                break
        value_171 = local_t2p_l161_56399994a4_19
        value_172 = local_t2p_l159_6525af1b89_12
        value_173 = _Cell(value_172)
        def value_174(capture0):
            def invoke(argument1, argument2):
                return unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_175 = capture0._value if not capture0._state else capture0.get()
                value_176 = _Cell(value_175)
                return value_174(value_176)
            return _Function(unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95, invoke, clone, state._function_code(unit_5d0161522735.fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95), (state, capture0,))
        value_177 = value_174(value_173)
        value_178 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_171, "CSSStyleDeclaration.prototype", "cssText", "set", value_177, True)
        value_179 = local_t2p_l159_6525af1b89_12
        return value_179
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d = False
def fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d(state, local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d"
    if not _by_value:
        local_t2p_l304_f7bf752b09_0 = local_t2p_l304_f7bf752b09_0._value if not local_t2p_l304_f7bf752b09_0._state else local_t2p_l304_f7bf752b09_0.get()
        local_t2p_l305_b60955803d_1 = local_t2p_l305_b60955803d_1._value if not local_t2p_l305_b60955803d_1._state else local_t2p_l305_b60955803d_1.get()
    global _linked_fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d = True
    try:
        value_3 = local_t2p_l304_f7bf752b09_0
        value_4 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_3, 0.0, "html", True)
        local_t2p_l306_e215249c92_4 = value_4
        value_6 = local_t2p_l306_e215249c92_4
        value_7 = value_6 < 0.0
        if value_7:
            value_9 = -(1.0)
            value_8 = value_9
        else:
            value_10 = local_t2p_l304_f7bf752b09_0
            value_11 = local_t2p_l306_e215249c92_4
            value_12 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_10, value_11, "head", True)
            value_8 = value_12
        local_t2p_l307_165bfd6498_12 = value_8
        value_14 = local_t2p_l307_165bfd6498_12
        value_15 = value_14 >= 0.0
        if value_15:
            value_16 = local_t2p_l304_f7bf752b09_0
            value_17 = local_t2p_l307_165bfd6498_12
            value_18 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_16, value_17, True)
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
            local_t2p_l308_3e54626ab3_20 = value_20
            local_t2p_l309_1a90556cb8_21 = 0.0
            while True:
                value_23 = local_t2p_l309_1a90556cb8_21
                value_24 = local_t2p_l308_3e54626ab3_20
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = len(value_25.cells)
                value_27 = int(value_26) & ((1 << 64) - 1)
                value_28 = float(value_27)
                value_29 = value_23 < value_28
                value_30 = value_29
                if not value_30:
                    break
                try:
                    value_31 = local_t2p_l308_3e54626ab3_20
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = local_t2p_l309_1a90556cb8_21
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
                    local_t2p_l310_3975a271aa_36 = value_36
                    value_38 = local_t2p_l304_f7bf752b09_0
                    value_39 = local_t2p_l310_3975a271aa_36
                    value_40 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_38, value_39, True)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = (value_41._fields[2].get() if value_41._addressed & (1 << 2) else value_41._fields[2])
                    value_43 = value_42 != "style"
                    value_44 = value_43
                    if not value_43:
                        value_45 = local_t2p_l304_f7bf752b09_0
                        value_46 = local_t2p_l310_3975a271aa_36
                        value_47 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_45, value_46, "disabled", True)
                        value_48 = value_47.tag
                        value_49 = value_48 != 1
                        value_44 = value_49
                    if value_44:
                        raise _Continue()
                    else:
                        pass
                    value_50 = local_t2p_l304_f7bf752b09_0
                    value_51 = local_t2p_l310_3975a271aa_36
                    value_52 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962(state, value_50, value_51, True)
                    local_t2p_l311_53ad2dc0e0_52 = value_52
                    value_54 = local_t2p_l311_53ad2dc0e0_52
                    value_55 = value_54.tag
                    value_56 = value_55 == 4
                    if value_56:
                        value_57 = local_t2p_l305_b60955803d_1
                        value_58 = local_t2p_l311_53ad2dc0e0_52
                        if value_58.tag != 4:
                            raise PortableFault(1, None)
                        value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_60 = value_57.invoke(value_59)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_61 = local_t2p_l309_1a90556cb8_21
                    value_62 = value_61 + 1.0
                    local_t2p_l309_1a90556cb8_21 = value_62
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f(state, local_t2p_l560_5d6fc149fa_0, local_t2p_l561_b018810c9d_1, local_t2p_l562_5ff29ab6b7_2, local_t2p_l563_4270d02cdb_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f"
    if not _by_value:
        local_t2p_l560_5d6fc149fa_0 = local_t2p_l560_5d6fc149fa_0._value if not local_t2p_l560_5d6fc149fa_0._state else local_t2p_l560_5d6fc149fa_0.get()
        local_t2p_l561_b018810c9d_1 = local_t2p_l561_b018810c9d_1._value if not local_t2p_l561_b018810c9d_1._state else local_t2p_l561_b018810c9d_1.get()
        local_t2p_l562_5ff29ab6b7_2 = local_t2p_l562_5ff29ab6b7_2._value if not local_t2p_l562_5ff29ab6b7_2._state else local_t2p_l562_5ff29ab6b7_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f, unit_5d0161522735, unit_c5fed1039dd5, unit_ec3a391ded23, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_4 as unit_5d0161522735
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_510337b40f = True
    try:
        value_5 = local_t2p_l560_5d6fc149fa_0
        value_6 = local_t2p_l562_5ff29ab6b7_2
        value_7 = unit_5d0161522735.fn_t2p_rt_browser_style_ts_state_10496____82d5921842(state, value_5, value_6, True)
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
        local_t2p_l564_efa1141083_9 = value_9
        value_11 = local_t2p_l561_b018810c9d_1
        value_12 = value_11 == "cssText"
        if value_12:
            value_14 = local_t2p_l564_efa1141083_9
            value_15 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b(state, value_14, True)
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_15, True)
            value_13 = value_16
        else:
            value_17 = local_t2p_l561_b018810c9d_1
            value_18 = value_17 == "length"
            if value_18:
                value_20 = local_t2p_l564_efa1141083_9
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_24, True)
                value_19 = value_25
            else:
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_19 = value_26
            value_13 = value_19
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2(state, local_t2p_l669_b5eb9cb06d_0, local_t2p_l670_82db0306ec_1, local_t2p_l671_de96e09137_2, local_t2p_l672_cebd02ed0f_3, local_t2p_l673_c96414d41c_4, local_t2p_l674_d1ce2788bf_5, local_t2p_l675_4094721b58_6, local_t2p_l676_0cbaeab165_7, local_t2p_l677_94601467aa_8, local_t2p_l678_6c87c6a3ff_9, local_t2p_l679_59386d15de_10, local_t2p_l680_60d4bff0cf_11, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2"
    if not _by_value:
        local_t2p_l669_b5eb9cb06d_0 = local_t2p_l669_b5eb9cb06d_0._value if not local_t2p_l669_b5eb9cb06d_0._state else local_t2p_l669_b5eb9cb06d_0.get()
        local_t2p_l670_82db0306ec_1 = local_t2p_l670_82db0306ec_1._value if not local_t2p_l670_82db0306ec_1._state else local_t2p_l670_82db0306ec_1.get()
        local_t2p_l671_de96e09137_2 = local_t2p_l671_de96e09137_2._value if not local_t2p_l671_de96e09137_2._state else local_t2p_l671_de96e09137_2.get()
        local_t2p_l672_cebd02ed0f_3 = local_t2p_l672_cebd02ed0f_3._value if not local_t2p_l672_cebd02ed0f_3._state else local_t2p_l672_cebd02ed0f_3.get()
        local_t2p_l673_c96414d41c_4 = local_t2p_l673_c96414d41c_4._value if not local_t2p_l673_c96414d41c_4._state else local_t2p_l673_c96414d41c_4.get()
        local_t2p_l674_d1ce2788bf_5 = local_t2p_l674_d1ce2788bf_5._value if not local_t2p_l674_d1ce2788bf_5._state else local_t2p_l674_d1ce2788bf_5.get()
        local_t2p_l675_4094721b58_6 = local_t2p_l675_4094721b58_6._value if not local_t2p_l675_4094721b58_6._state else local_t2p_l675_4094721b58_6.get()
        local_t2p_l676_0cbaeab165_7 = local_t2p_l676_0cbaeab165_7._value if not local_t2p_l676_0cbaeab165_7._state else local_t2p_l676_0cbaeab165_7.get()
        local_t2p_l677_94601467aa_8 = local_t2p_l677_94601467aa_8._value if not local_t2p_l677_94601467aa_8._state else local_t2p_l677_94601467aa_8.get()
        local_t2p_l678_6c87c6a3ff_9 = local_t2p_l678_6c87c6a3ff_9._value if not local_t2p_l678_6c87c6a3ff_9._state else local_t2p_l678_6c87c6a3ff_9.get()
        local_t2p_l679_59386d15de_10 = local_t2p_l679_59386d15de_10._value if not local_t2p_l679_59386d15de_10._state else local_t2p_l679_59386d15de_10.get()
        local_t2p_l680_60d4bff0cf_11 = local_t2p_l680_60d4bff0cf_11._value if not local_t2p_l680_60d4bff0cf_11._state else local_t2p_l680_60d4bff0cf_11.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2, unit_39a64f92dd72, unit_42e4f92d4c43, unit_71732140551d, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_6 as unit_39a64f92dd72
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2 = True
    try:
        value_13 = _Vector([], 0)
        local_t2p_l681_68a5fc9c41_13 = _Cell(value_13)
        value_15 = local_t2p_l681_68a5fc9c41_13
        value_16 = value_15
        local_t2p_l682_ba80ab6d2f_16 = value_16
        value_18 = local_t2p_l680_60d4bff0cf_11
        local_t2p_l683_80b808841d_18 = value_18
        value_20 = local_t2p_l671_de96e09137_2
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
        local_t2p_l684_6b13b4dad6_22 = value_22
        value_24 = local_t2p_l671_de96e09137_2
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[6].get() if value_25._addressed & (1 << 6) else value_25._fields[6])
        local_t2p_l685_bed57af6b0_26 = value_26
        while True:
            value_28 = local_t2p_l683_80b808841d_18
            value_29 = value_28 > 0.0
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l682_ba80ab6d2f_16
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l683_80b808841d_18
                value_34 = value_32.capacity
                try:
                    value_32.cells.append(_Cell(value_33))
                    value_35 = len(value_32.cells)
                    value_32.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
                    if value_32.capacity != value_34:
                        value_32.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_36 = local_t2p_l669_b5eb9cb06d_0
                value_37 = local_t2p_l683_80b808841d_18
                value_38 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_36, value_37, True)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
                local_t2p_l683_80b808841d_18 = value_40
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
        value_41 = local_t2p_l683_80b808841d_18
        value_42 = value_41 < 0.0
        if value_42:
            value_43 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c(state, 0.0, 0.0, True)
            value_44 = _Cell(value_43)
            value_45 = _Vector([value_44], 1)
            local_t2p_l686_92366ffb5a_45 = _Cell(value_45)
            value_47 = local_t2p_l686_92366ffb5a_45
            value_48 = value_47
            return value_48
        else:
            pass
        value_49 = local_t2p_l684_6b13b4dad6_22
        value_50 = value_49 <= 0.0
        value_51 = value_50
        if not value_50:
            value_52 = local_t2p_l685_bed57af6b0_26
            value_53 = value_52 <= 0.0
            value_51 = value_53
        if value_51:
            value_54 = _Vector([], 0)
            local_t2p_l687_bc56bf406b_54 = _Cell(value_54)
            value_56 = local_t2p_l687_bc56bf406b_54
            value_57 = value_56
            return value_57
        else:
            pass
        value_58 = local_t2p_l672_cebd02ed0f_3
        if value_58 is None:
            raise PortableFault(1, None)
        value_59 = value_58._value if not value_58._state else value_58.get()
        value_60 = local_t2p_l669_b5eb9cb06d_0
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[4].get() if value_61._addressed & (1 << 4) else value_61._fields[4])
        value_63 = value_59 != value_62
        value_64 = value_63
        if not value_63:
            value_65 = local_t2p_l673_c96414d41c_4
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_67 = local_t2p_l684_6b13b4dad6_22
            value_68 = value_66 != value_67
            value_64 = value_68
        value_69 = value_64
        if not value_64:
            value_70 = local_t2p_l674_d1ce2788bf_5
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = local_t2p_l685_bed57af6b0_26
            value_73 = value_71 != value_72
            value_69 = value_73
        value_74 = value_69
        if not value_69:
            value_75 = local_t2p_l675_4094721b58_6
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_77 = local_t2p_l670_82db0306ec_1
            if value_77 is None:
                raise PortableFault(1, None)
            value_78 = value_77._value if not value_77._state else value_77.get()
            value_79 = len(value_78.cells)
            value_80 = int(value_79) & ((1 << 64) - 1)
            value_81 = float(value_80)
            value_82 = value_76 != value_81
            value_74 = value_82
        if value_74:
            value_83 = local_t2p_l672_cebd02ed0f_3
            value_84 = local_t2p_l669_b5eb9cb06d_0
            if value_84 is None:
                raise PortableFault(1, None)
            value_85 = value_84._value if not value_84._state else value_84.get()
            value_86 = (value_85._fields[4].get() if value_85._addressed & (1 << 4) else value_85._fields[4])
            if value_83 is None:
                raise PortableFault(1, None)
            value_83._value = value_86
            value_83._state = 0
            value_87 = local_t2p_l673_c96414d41c_4
            value_88 = local_t2p_l684_6b13b4dad6_22
            if value_87 is None:
                raise PortableFault(1, None)
            value_87._value = value_88
            value_87._state = 0
            value_89 = local_t2p_l674_d1ce2788bf_5
            value_90 = local_t2p_l685_bed57af6b0_26
            if value_89 is None:
                raise PortableFault(1, None)
            value_89._value = value_90
            value_89._state = 0
            value_91 = local_t2p_l675_4094721b58_6
            value_92 = local_t2p_l670_82db0306ec_1
            if value_92 is None:
                raise PortableFault(1, None)
            value_93 = value_92._value if not value_92._state else value_92.get()
            value_94 = len(value_93.cells)
            value_95 = int(value_94) & ((1 << 64) - 1)
            value_96 = float(value_95)
            if value_91 is None:
                raise PortableFault(1, None)
            value_91._value = value_96
            value_91._state = 0
            while True:
                value_97 = local_t2p_l676_0cbaeab165_7
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97._value if not value_97._state else value_97.get()
                value_99 = len(value_98.cells)
                value_100 = int(value_99) & ((1 << 64) - 1)
                value_101 = float(value_100)
                value_102 = value_101 > 0.0
                value_103 = value_102
                if not value_103:
                    break
                try:
                    value_104 = local_t2p_l676_0cbaeab165_7
                    if value_104 is None:
                        raise PortableFault(1, None)
                    value_105 = value_104._value if not value_104._state else value_104.get()
                    value_106 = len(value_105.cells)
                    value_107 = int(value_106) & ((1 << 64) - 1)
                    value_108 = value_107 > 0
                    if value_108:
                        value_109 = local_t2p_l676_0cbaeab165_7
                        value_110 = local_t2p_l676_0cbaeab165_7
                        if value_110 is None:
                            raise PortableFault(1, None)
                        value_111 = value_110._value if not value_110._state else value_110.get()
                        value_112 = len(value_111.cells)
                        value_113 = int(value_112) & ((1 << 64) - 1)
                        value_114 = value_113 - 1
                        value_115 = int(value_114) & ((1 << 64) - 1)
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_116 = value_109._value if not value_109._state else value_109.get()
                        if value_115 < 0 or value_115 > len(value_116.cells):
                            raise PortableFault(1, None)
                        for value_117 in value_116.cells[value_115:]:
                            value_117.clear()
                        del value_116.cells[value_115:]
                    else:
                        pass
                    value_118 = local_t2p_l677_94601467aa_8
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118._value if not value_118._state else value_118.get()
                    value_120 = len(value_119.cells)
                    value_121 = int(value_120) & ((1 << 64) - 1)
                    value_122 = value_121 > 0
                    if value_122:
                        value_123 = local_t2p_l677_94601467aa_8
                        value_124 = local_t2p_l677_94601467aa_8
                        if value_124 is None:
                            raise PortableFault(1, None)
                        value_125 = value_124._value if not value_124._state else value_124.get()
                        value_126 = len(value_125.cells)
                        value_127 = int(value_126) & ((1 << 64) - 1)
                        value_128 = value_127 - 1
                        value_129 = int(value_128) & ((1 << 64) - 1)
                        if value_123 is None:
                            raise PortableFault(1, None)
                        value_130 = value_123._value if not value_123._state else value_123.get()
                        if value_129 < 0 or value_129 > len(value_130.cells):
                            raise PortableFault(1, None)
                        for value_131 in value_130.cells[value_129:]:
                            value_131.clear()
                        del value_130.cells[value_129:]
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
        else:
            pass
        value_132 = local_t2p_l682_ba80ab6d2f_16
        if value_132 is None:
            raise PortableFault(1, None)
        value_133 = value_132._value if not value_132._state else value_132.get()
        value_134 = len(value_133.cells)
        value_135 = int(value_134) & ((1 << 64) - 1)
        value_136 = float(value_135)
        value_137 = value_136 - 1.0
        local_t2p_l688_493fa9e565_137 = value_137
        while True:
            value_139 = local_t2p_l688_493fa9e565_137
            value_140 = value_139 >= 0.0
            value_141 = value_140
            if not value_141:
                break
            try:
                value_142 = local_t2p_l682_ba80ab6d2f_16
                if value_142 is None:
                    raise PortableFault(1, None)
                value_143 = value_142._value if not value_142._state else value_142.get()
                value_144 = local_t2p_l688_493fa9e565_137
                value_145 = value_144
                if math.isnan(value_145):
                    value_145 = 0
                elif math.isinf(value_145):
                    value_145 = ((1 << 64) - 1) if value_145 > 0 else 0
                else:
                    value_145 = int(value_145)
                value_146 = int(value_145) & ((1 << 64) - 1)
                if value_146 < 0 or value_146 >= len(value_143.cells):
                    raise PortableFault(1, None)
                value_147 = value_143.cells[value_146]
                value_147 = value_147._value if not value_147._state else value_147.get()
                local_t2p_l689_b1b645e8d3_147 = value_147
                value_149 = local_t2p_l669_b5eb9cb06d_0
                value_150 = local_t2p_l689_b1b645e8d3_147
                value_151 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_149, value_150, True)
                local_t2p_l690_e5fb00f723_151 = value_151
                value_153 = local_t2p_l678_6c87c6a3ff_9
                value_154 = local_t2p_l689_b1b645e8d3_147
                if value_153 is None:
                    raise PortableFault(1, None)
                value_155 = value_153.invoke(value_154)
                local_t2p_l691_23161ab220_155 = value_155
                value_157 = local_t2p_l691_23161ab220_155
                value_158 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_157, "display", True)
                local_t2p_l692_134db50d7d_158 = value_158
                value_160 = local_t2p_l691_23161ab220_155
                value_161 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_160, "position", True)
                local_t2p_l693_291882e2f9_161 = value_161
                value_163 = local_t2p_l692_134db50d7d_158
                value_164 = value_163 == "none"
                value_165 = value_164
                if not value_164:
                    value_166 = local_t2p_l692_134db50d7d_158
                    value_167 = value_166 == "contents"
                    value_168 = value_167
                    if value_167:
                        value_169 = local_t2p_l688_493fa9e565_137
                        value_170 = value_169 == 0.0
                        value_168 = value_170
                    value_165 = value_168
                if value_165:
                    value_171 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c(state, 0.0, 0.0, True)
                    value_172 = _Cell(value_171)
                    value_173 = _Vector([value_172], 1)
                    local_t2p_l694_4663863b8a_173 = _Cell(value_173)
                    value_175 = local_t2p_l694_4663863b8a_173
                    value_176 = value_175
                    return value_176
                else:
                    pass
                value_177 = local_t2p_l679_59386d15de_10
                value_178 = local_t2p_l689_b1b645e8d3_147
                if value_177 is None:
                    raise PortableFault(1, None)
                value_179 = value_177.invoke(value_178)
                value_180 = not (value_179)
                if value_180:
                    value_181 = _Vector([], 0)
                    local_t2p_l695_c036deef79_181 = _Cell(value_181)
                    value_183 = local_t2p_l695_c036deef79_181
                    value_184 = value_183
                    return value_184
                else:
                    pass
                value_185 = local_t2p_l692_134db50d7d_158
                value_186 = value_185 == "contents"
                if value_186:
                    raise _Continue()
                else:
                    pass
                value_187 = local_t2p_l692_134db50d7d_158
                value_188 = value_187 == ""
                value_189 = value_188
                if value_188:
                    value_190 = local_t2p_l690_e5fb00f723_151
                    if value_190 is None:
                        raise PortableFault(1, None)
                    value_191 = value_190._value if not value_190._state else value_190.get()
                    value_192 = (value_191._fields[2].get() if value_191._addressed & (1 << 2) else value_191._fields[2])
                    value_193 = value_192 != "html"
                    value_189 = value_193
                value_194 = value_189
                if value_189:
                    value_195 = local_t2p_l690_e5fb00f723_151
                    if value_195 is None:
                        raise PortableFault(1, None)
                    value_196 = value_195._value if not value_195._state else value_195.get()
                    value_197 = (value_196._fields[2].get() if value_196._addressed & (1 << 2) else value_196._fields[2])
                    value_198 = value_197 != "body"
                    value_194 = value_198
                value_199 = value_194
                if value_194:
                    value_200 = local_t2p_l690_e5fb00f723_151
                    if value_200 is None:
                        raise PortableFault(1, None)
                    value_201 = value_200._value if not value_200._state else value_200.get()
                    value_202 = (value_201._fields[2].get() if value_201._addressed & (1 << 2) else value_201._fields[2])
                    value_203 = value_202 != "div"
                    value_199 = value_203
                value_204 = value_199
                if value_199:
                    value_205 = local_t2p_l690_e5fb00f723_151
                    if value_205 is None:
                        raise PortableFault(1, None)
                    value_206 = value_205._value if not value_205._state else value_205.get()
                    value_207 = (value_206._fields[2].get() if value_206._addressed & (1 << 2) else value_206._fields[2])
                    value_208 = value_207 != "section"
                    value_204 = value_208
                value_209 = value_204
                if value_204:
                    value_210 = local_t2p_l690_e5fb00f723_151
                    if value_210 is None:
                        raise PortableFault(1, None)
                    value_211 = value_210._value if not value_210._state else value_210.get()
                    value_212 = (value_211._fields[2].get() if value_211._addressed & (1 << 2) else value_211._fields[2])
                    value_213 = value_212 != "main"
                    value_209 = value_213
                if value_209:
                    value_214 = _Vector([], 0)
                    local_t2p_l696_cdc11a75b6_214 = _Cell(value_214)
                    value_216 = local_t2p_l696_cdc11a75b6_214
                    value_217 = value_216
                    return value_217
                else:
                    pass
                value_218 = local_t2p_l692_134db50d7d_158
                value_219 = value_218 != ""
                value_220 = value_219
                if value_219:
                    value_221 = local_t2p_l692_134db50d7d_158
                    value_222 = value_221 != "block"
                    value_220 = value_222
                value_223 = value_220
                if value_220:
                    value_224 = local_t2p_l688_493fa9e565_137
                    value_225 = value_224 != 0.0
                    value_226 = value_225
                    if not value_225:
                        value_227 = local_t2p_l692_134db50d7d_158
                        value_228 = value_227 != "grid"
                        value_229 = value_228
                        if value_228:
                            value_230 = local_t2p_l692_134db50d7d_158
                            value_231 = value_230 != "flex"
                            value_229 = value_231
                        value_226 = value_229
                    value_223 = value_226
                if value_223:
                    value_232 = _Vector([], 0)
                    local_t2p_l697_7c5a81d2ed_232 = _Cell(value_232)
                    value_234 = local_t2p_l697_7c5a81d2ed_232
                    value_235 = value_234
                    return value_235
                else:
                    pass
                value_236 = local_t2p_l693_291882e2f9_161
                value_237 = value_236 != ""
                value_238 = value_237
                if value_237:
                    value_239 = local_t2p_l693_291882e2f9_161
                    value_240 = value_239 != "static"
                    value_238 = value_240
                value_241 = value_238
                if value_238:
                    value_242 = local_t2p_l693_291882e2f9_161
                    value_243 = value_242 != "relative"
                    value_241 = value_243
                if value_241:
                    value_244 = _Vector([], 0)
                    local_t2p_l698_842daee19c_244 = _Cell(value_244)
                    value_246 = local_t2p_l698_842daee19c_244
                    value_247 = value_246
                    return value_247
                else:
                    pass
                value_248 = local_t2p_l690_e5fb00f723_151
                if value_248 is None:
                    raise PortableFault(1, None)
                value_249 = value_248._value if not value_248._state else value_248.get()
                value_250 = (value_249._fields[2].get() if value_249._addressed & (1 << 2) else value_249._fields[2])
                value_251 = value_250 == "body"
                value_252 = value_251
                if value_251:
                    value_253 = local_t2p_l691_23161ab220_155
                    value_254 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_253, "margin", True)
                    value_255 = value_254 == ""
                    value_252 = value_255
                if value_252:
                    value_256 = _Vector([], 0)
                    local_t2p_l699_7be156771c_256 = _Cell(value_256)
                    value_258 = local_t2p_l699_7be156771c_256
                    value_259 = value_258
                    return value_259
                else:
                    pass
                value_260 = [_Cell(item) for item in ("margin", "padding", "border", "border-width", "transform", "top", "left", "max-width", "max-height", "min-width", "min-height", "padding-top", "padding-right", "padding-bottom", "padding-left", "margin-top", "margin-right", "margin-bottom", "margin-left",)]
                value_261 = _Vector(value_260, 19)
                local_t2p_l700_7aaa304b72_261 = _Cell(value_261)
                value_263 = local_t2p_l700_7aaa304b72_261
                value_264 = value_263
                local_t2p_l701_5f794eb7c4_264 = value_264
                local_t2p_l702_aeca9e656a_265 = 0.0
                while True:
                    value_267 = local_t2p_l702_aeca9e656a_265
                    value_268 = local_t2p_l701_5f794eb7c4_264
                    if value_268 is None:
                        raise PortableFault(1, None)
                    value_269 = value_268._value if not value_268._state else value_268.get()
                    value_270 = len(value_269.cells)
                    value_271 = int(value_270) & ((1 << 64) - 1)
                    value_272 = float(value_271)
                    value_273 = value_267 < value_272
                    value_274 = value_273
                    if not value_274:
                        break
                    try:
                        value_275 = local_t2p_l691_23161ab220_155
                        value_276 = local_t2p_l701_5f794eb7c4_264
                        if value_276 is None:
                            raise PortableFault(1, None)
                        value_277 = value_276._value if not value_276._state else value_276.get()
                        value_278 = local_t2p_l702_aeca9e656a_265
                        value_279 = value_278
                        if math.isnan(value_279):
                            value_279 = 0
                        elif math.isinf(value_279):
                            value_279 = ((1 << 64) - 1) if value_279 > 0 else 0
                        else:
                            value_279 = int(value_279)
                        value_280 = int(value_279) & ((1 << 64) - 1)
                        if value_280 < 0 or value_280 >= len(value_277.cells):
                            raise PortableFault(1, None)
                        value_281 = value_277.cells[value_280]
                        value_281 = value_281._value if not value_281._state else value_281.get()
                        value_282 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_275, value_281, True)
                        local_t2p_l703_80f3c30de0_282 = value_282
                        value_284 = local_t2p_l703_80f3c30de0_282
                        value_285 = value_284 != ""
                        value_286 = value_285
                        if value_285:
                            value_287 = local_t2p_l703_80f3c30de0_282
                            value_288 = value_287 != "0"
                            value_286 = value_288
                        value_289 = value_286
                        if value_286:
                            value_290 = local_t2p_l703_80f3c30de0_282
                            value_291 = value_290 != "0px"
                            value_289 = value_291
                        value_292 = value_289
                        if value_289:
                            value_293 = local_t2p_l703_80f3c30de0_282
                            value_294 = value_293 != "none"
                            value_292 = value_294
                        value_295 = value_292
                        if value_292:
                            value_296 = local_t2p_l703_80f3c30de0_282
                            value_297 = value_296 != "auto"
                            value_295 = value_297
                        if value_295:
                            value_298 = _Vector([], 0)
                            local_t2p_l704_98633b8250_298 = _Cell(value_298)
                            value_300 = local_t2p_l704_98633b8250_298
                            value_301 = value_300
                            return value_301
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_302 = local_t2p_l702_aeca9e656a_265
                        value_303 = value_302 + 1.0
                        local_t2p_l702_aeca9e656a_265 = value_303
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_304 = local_t2p_l691_23161ab220_155
                value_305 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_304, "width", True)
                value_306 = local_t2p_l684_6b13b4dad6_22
                value_307 = local_t2p_l684_6b13b4dad6_22
                value_308 = unit_71732140551d.fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a(state, value_305, value_306, value_307, True)
                local_t2p_l684_6b13b4dad6_22 = value_308
                value_309 = local_t2p_l691_23161ab220_155
                value_310 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_309, "height", True)
                value_311 = local_t2p_l685_bed57af6b0_26
                value_312 = -(1.0)
                value_313 = unit_71732140551d.fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a(state, value_310, value_311, value_312, True)
                local_t2p_l685_bed57af6b0_26 = value_313
                value_314 = local_t2p_l684_6b13b4dad6_22
                value_315 = value_314 < 0.0
                value_316 = value_315
                if not value_315:
                    value_317 = local_t2p_l685_bed57af6b0_26
                    value_318 = value_317 < 0.0
                    value_316 = value_318
                if value_316:
                    value_319 = _Vector([], 0)
                    local_t2p_l705_e7f5534963_319 = _Cell(value_319)
                    value_321 = local_t2p_l705_e7f5534963_319
                    value_322 = value_321
                    return value_322
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_323 = local_t2p_l688_493fa9e565_137
                value_324 = value_323 - 1.0
                local_t2p_l688_493fa9e565_137 = value_324
            except _Continue:
                continue
            except _Break:
                break
        value_325 = local_t2p_l684_6b13b4dad6_22
        value_326 = local_t2p_l685_bed57af6b0_26
        value_327 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c(state, value_325, value_326, True)
        value_328 = _Cell(value_327)
        value_329 = _Vector([value_328], 1)
        local_t2p_l706_09657225a7_329 = _Cell(value_329)
        value_331 = local_t2p_l706_09657225a7_329
        value_332 = value_331
        return value_332
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
