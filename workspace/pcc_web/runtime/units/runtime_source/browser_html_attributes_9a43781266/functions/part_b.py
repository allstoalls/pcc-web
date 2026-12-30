# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1 = False
def fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1(state, local_t2p_l117_eddef7ff3e_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1"
    if not _by_value:
        local_t2p_l117_eddef7ff3e_0 = local_t2p_l117_eddef7ff3e_0._value if not local_t2p_l117_eddef7ff3e_0._state else local_t2p_l117_eddef7ff3e_0.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1, unit_1b146fe98089, unit_3fe2d36104ed, unit_466760dbac82, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3d24487e414, unit_ac2a4879f67a, unit_b4af222421c8, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_9 as unit_3fe2d36104ed
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_a as unit_466760dbac82
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266 import types as unit_a3d24487e414
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_4 as unit_b4af222421c8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1 = True
    try:
        value_2 = local_t2p_l117_eddef7ff3e_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
        local_t2p_l118_0f6ac37989_4 = value_4
        value_6 = local_t2p_l117_eddef7ff3e_0
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_6, "Storage", True, True)
        local_t2p_l119_ee62bc8e3f_7 = value_7
        value_9 = local_t2p_l118_0f6ac37989_4
        value_10 = value_9.tag
        value_11 = value_10 != 7
        if value_11:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: storage requires a Window", True)
            return None
        else:
            pass
        value_13 = _Vector([], 0)
        local_t2p_l120_83e9545801_13 = _Cell(value_13)
        value_15 = local_t2p_l120_83e9545801_13
        value_16 = value_15
        local_t2p_l121_e79894b9e9_16 = value_16
        local_t2p_l122_6062ad4e09_17 = 0.0
        while True:
            value_19 = local_t2p_l122_6062ad4e09_17
            value_20 = local_t2p_l118_0f6ac37989_4
            if value_20.tag != 7:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = value_19 < value_27
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l118_0f6ac37989_4
                if value_30.tag != 7:
                    raise PortableFault(1, None)
                value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = local_t2p_l122_6062ad4e09_17
                value_36 = value_35
                if math.isnan(value_36):
                    value_36 = 0
                elif math.isinf(value_36):
                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                else:
                    value_36 = int(value_36)
                value_37 = int(value_36) & ((1 << 64) - 1)
                if value_37 < 0 or value_37 >= len(value_34.cells):
                    raise PortableFault(1, None)
                value_38 = value_34.cells[value_37]
                value_38 = value_38._value if not value_38._state else value_38.get()
                local_t2p_l123_b768544202_38 = value_38
                value_40 = local_t2p_l123_b768544202_38
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                value_43 = value_42.tag
                value_44 = value_43 != 4
                value_45 = value_44
                if not value_44:
                    value_46 = local_t2p_l123_b768544202_38
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                    if value_48.tag != 4:
                        raise PortableFault(1, None)
                    value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
                    value_50 = value_49 != "localStorage"
                    value_51 = value_50
                    if value_50:
                        value_52 = local_t2p_l123_b768544202_38
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52._value if not value_52._state else value_52.get()
                        value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                        if value_54.tag != 4:
                            raise PortableFault(1, None)
                        value_55 = (value_54._payload[0] if type(value_54._payload) is tuple else value_54._payload[0].get())
                        value_56 = value_55 != "sessionStorage"
                        value_51 = value_56
                    value_45 = value_51
                if value_45:
                    raise _Continue()
                else:
                    pass
                value_57 = local_t2p_l123_b768544202_38
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = (value_58._fields[4].get() if value_58._addressed & (1 << 4) else value_58._fields[4])
                value_60 = not (value_59)
                value_61 = value_60
                if not value_60:
                    value_62 = local_t2p_l123_b768544202_38
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62._value if not value_62._state else value_62.get()
                    value_64 = (value_63._fields[8].get() if value_63._addressed & (1 << 8) else value_63._fields[8])
                    value_65 = value_64 == ""
                    value_61 = value_65
                if value_61:
                    value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: expected an unbound storage descriptor", True)
                    return None
                else:
                    pass
                value_67 = local_t2p_l123_b768544202_38
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                if value_69.tag != 4:
                    raise PortableFault(1, None)
                value_70 = (value_69._payload[0] if type(value_69._payload) is tuple else value_69._payload[0].get())
                local_t2p_l124_90f030d837_70 = value_70
                value_72 = local_t2p_l119_ee62bc8e3f_7
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_72, value_73, True)
                value_75 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_74, True)
                local_t2p_l125_dfc203f750_75 = value_75
                value_77 = local_t2p_l125_dfc203f750_75
                value_78 = value_77.tag
                value_79 = value_78 == 7
                if value_79:
                    value_80 = None
                    try:
                        value_82 = local_t2p_l125_dfc203f750_75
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
                    if value_80 is not None:
                        raise value_80
                    value_81._cell(10).value = True
                else:
                    pass
                value_86 = local_t2p_l121_e79894b9e9_16
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = local_t2p_l125_dfc203f750_75
                value_89 = _Vector([], 0)
                local_t2p_l126_a538c967b7_89 = _Cell(value_89)
                value_91 = local_t2p_l126_a538c967b7_89
                value_92 = value_91
                value_93 = _Vector([], 0)
                local_t2p_l127_ca7e0756c7_93 = _Cell(value_93)
                value_95 = local_t2p_l127_ca7e0756c7_93
                value_96 = value_95
                value_97 = unit_a3d24487e414.Type_t2p_rt_browser_html_attributes_ts_Storag_e2ce7deb98(value_88, value_92, value_96)
                local_t2p_l128_3a025aedb1_97 = _Cell(value_97)
                value_99 = local_t2p_l128_3a025aedb1_97
                value_100 = value_99
                value_101 = value_87.capacity
                try:
                    value_87.cells.append(_Cell(value_100))
                    value_102 = len(value_87.cells)
                    value_87.capacity = value_101 if value_102 <= value_101 else max(value_102, max(1, value_101 * 2))
                    if value_87.capacity != value_101:
                        value_87.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_103 = None
                try:
                    value_105 = local_t2p_l123_b768544202_38
                    if value_105 is None:
                        raise PortableFault(1, None)
                    value_106 = value_105._value if not value_105._state else value_105.get()
                    value_104 = value_106
                except PortableFault as value_107:
                    value_103 = value_107
                    value_104 = None
                value_108 = local_t2p_l124_90f030d837_70
                value_109 = "get " + value_108
                value_110 = local_t2p_l124_90f030d837_70
                value_111 = "function get " + value_110
                value_112 = value_111 + "() { [native code] }"
                value_113 = local_t2p_l118_0f6ac37989_4
                value_114 = _Cell(value_113)
                value_115 = local_t2p_l125_dfc203f750_75
                value_116 = _Cell(value_115)
                def value_117(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_118 = capture0._value if not capture0._state else capture0.get()
                        value_119 = _storage._copy_e18b50ad06c684(value_118, True)
                        value_120 = _Cell(value_119)
                        value_121 = capture1._value if not capture1._state else capture1.get()
                        value_122 = _storage._copy_e18b50ad06c684(value_121, True)
                        value_123 = _Cell(value_122)
                        return value_117(value_120, value_123)
                    return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a), (state, capture0, capture1,))
                value_124 = value_117(value_114, value_116)
                value_125 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_109, 0.0, value_112, False, True, value_124, True)
                if value_103 is not None:
                    raise value_103
                value_104._cell(2).value = value_125
                value_126 = None
                try:
                    value_128 = local_t2p_l123_b768544202_38
                    if value_128 is None:
                        raise PortableFault(1, None)
                    value_129 = value_128._value if not value_128._state else value_128.get()
                    value_127 = value_129
                except PortableFault as value_130:
                    value_126 = value_130
                    value_127 = None
                if value_126 is not None:
                    raise value_126
                value_127._cell(8).value = ""
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_131 = local_t2p_l122_6062ad4e09_17
                value_132 = value_131 + 1.0
                local_t2p_l122_6062ad4e09_17 = value_132
            except _Continue:
                continue
            except _Break:
                break
        value_133 = local_t2p_l121_e79894b9e9_16
        if value_133 is None:
            raise PortableFault(1, None)
        value_134 = value_133._value if not value_133._state else value_133.get()
        value_135 = len(value_134.cells)
        value_136 = int(value_135) & ((1 << 64) - 1)
        value_137 = float(value_136)
        value_138 = value_137 != 2.0
        if value_138:
            value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing original storage areas", True)
            return None
        else:
            pass
        value_140 = local_t2p_l121_e79894b9e9_16
        value_141 = _Cell(value_140)
        def value_142(capture0):
            def invoke(argument1):
                return unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d(state, capture0, _Cell(argument1))
            def clone():
                value_143 = capture0._value if not capture0._state else capture0.get()
                value_144 = _Cell(value_143)
                return value_142(value_144)
            return _Function(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d, invoke, clone, state._function_code(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d), (state, capture0,))
        value_145 = value_142(value_141)
        local_t2p_l129_56603719a4_145 = value_145
        value_147 = local_t2p_l119_ee62bc8e3f_7
        value_148 = local_t2p_l129_56603719a4_145
        value_149 = _Cell(value_148)
        def value_150(capture0):
            def invoke(argument1, argument2):
                return unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_151 = capture0._value if not capture0._state else capture0.get()
                value_152 = value_151.clone() if value_151 is not None else None
                value_153 = _Cell(value_152)
                return value_150(value_153)
            return _Function(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932, invoke, clone, state._function_code(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932), (state, capture0,))
        value_154 = value_150(value_149)
        value_155 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_147, "Storage.prototype", "length", "get", value_154, True)
        value_156 = [_Cell(item) for item in ("getItem", "setItem", "removeItem", "clear", "key",)]
        value_157 = _Vector(value_156, 5)
        local_t2p_l130_57da4bd172_157 = _Cell(value_157)
        value_159 = local_t2p_l130_57da4bd172_157
        value_160 = value_159
        local_t2p_l131_8161343142_160 = value_160
        local_t2p_l132_5f21fb8a24_161 = 0.0
        while True:
            value_163 = local_t2p_l132_5f21fb8a24_161
            value_164 = local_t2p_l131_8161343142_160
            if value_164 is None:
                raise PortableFault(1, None)
            value_165 = value_164._value if not value_164._state else value_164.get()
            value_166 = len(value_165.cells)
            value_167 = int(value_166) & ((1 << 64) - 1)
            value_168 = float(value_167)
            value_169 = value_163 < value_168
            value_170 = value_169
            if not value_170:
                break
            try:
                value_171 = local_t2p_l131_8161343142_160
                if value_171 is None:
                    raise PortableFault(1, None)
                value_172 = value_171._value if not value_171._state else value_171.get()
                value_173 = local_t2p_l132_5f21fb8a24_161
                value_174 = value_173
                if math.isnan(value_174):
                    value_174 = 0
                elif math.isinf(value_174):
                    value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                else:
                    value_174 = int(value_174)
                value_175 = int(value_174) & ((1 << 64) - 1)
                if value_175 < 0 or value_175 >= len(value_172.cells):
                    raise PortableFault(1, None)
                value_176 = value_172.cells[value_175]
                value_176 = value_176._value if not value_176._state else value_176.get()
                local_t2p_l133_93c8fd8dd5_176 = value_176
                value_178 = local_t2p_l119_ee62bc8e3f_7
                value_179 = local_t2p_l133_93c8fd8dd5_176
                value_180 = local_t2p_l129_56603719a4_145
                value_181 = _Cell(value_180)
                value_182 = local_t2p_l133_93c8fd8dd5_176
                value_183 = _Cell(value_182)
                def value_184(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_185 = capture0._value if not capture0._state else capture0.get()
                        value_186 = value_185.clone() if value_185 is not None else None
                        value_187 = _Cell(value_186)
                        value_188 = capture1._value if not capture1._state else capture1.get()
                        value_189 = _Cell(value_188)
                        return value_184(value_187, value_189)
                    return _Function(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3, invoke, clone, state._function_code(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3), (state, capture0, capture1,))
                value_190 = value_184(value_181, value_183)
                value_191 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_178, "Storage.prototype", value_179, "value", value_190, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_192 = local_t2p_l132_5f21fb8a24_161
                value_193 = value_192 + 1.0
                local_t2p_l132_5f21fb8a24_161 = value_193
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e"
    if not _by_value:
        local_t2p_l171_a234491217_0 = local_t2p_l171_a234491217_0._value if not local_t2p_l171_a234491217_0._state else local_t2p_l171_a234491217_0.get()
        local_t2p_l172_329f1406cf_1 = local_t2p_l172_329f1406cf_1._value if not local_t2p_l172_329f1406cf_1._state else local_t2p_l172_329f1406cf_1.get()
        local_t2p_l173_06567c6827_2 = local_t2p_l173_06567c6827_2._value if not local_t2p_l173_06567c6827_2._state else local_t2p_l173_06567c6827_2.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e, unit_bc6bfd611a40, unit_c234f01b7e3f, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e = True
    try:
        value_4 = local_t2p_l173_06567c6827_2
        value_5 = value_4.tag
        value_6 = value_5 != 4
        if value_6:
            value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_7
        else:
            pass
        value_8 = local_t2p_l173_06567c6827_2
        if value_8.tag != 4:
            raise PortableFault(1, None)
        value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
        value_10 = unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_dataNa_4d5b21dbe2(state, value_9, True)
        local_t2p_l174_40543aba3e_10 = value_10
        value_12 = local_t2p_l174_40543aba3e_10
        value_13 = value_12 == ""
        if value_13:
            value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_14
        else:
            pass
        value_15 = local_t2p_l171_a234491217_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
        value_18 = local_t2p_l172_329f1406cf_1
        value_19 = local_t2p_l174_40543aba3e_10
        value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_17, value_18, value_19, True)
        local_t2p_l175_9a4619eb6b_20 = value_20
        value_22 = local_t2p_l175_9a4619eb6b_20
        value_23 = value_22.tag
        value_24 = value_23 == 1
        if value_24:
            value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_25 = value_26
        else:
            value_27 = local_t2p_l175_9a4619eb6b_20
            value_25 = value_27
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf(state, local_t2p_l235_26c22d455c_0, local_t2p_l236_fe30b3e5b5_1, local_t2p_l237_c486ecb3d7_2, local_t2p_l238_82cc8a8f4f_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf"
    if not _by_value:
        local_t2p_l235_26c22d455c_0 = local_t2p_l235_26c22d455c_0._value if not local_t2p_l235_26c22d455c_0._state else local_t2p_l235_26c22d455c_0.get()
        local_t2p_l236_fe30b3e5b5_1 = local_t2p_l236_fe30b3e5b5_1._value if not local_t2p_l236_fe30b3e5b5_1._state else local_t2p_l236_fe30b3e5b5_1.get()
        local_t2p_l237_c486ecb3d7_2 = local_t2p_l237_c486ecb3d7_2._value if not local_t2p_l237_c486ecb3d7_2._state else local_t2p_l237_c486ecb3d7_2.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf = True
    try:
        value_5 = _Vector([], 0)
        local_t2p_l239_4a1fc9c484_5 = _Cell(value_5)
        value_7 = local_t2p_l239_4a1fc9c484_5
        value_8 = value_7
        local_t2p_l240_b2de68daa3_8 = value_8
        value_10 = local_t2p_l236_fe30b3e5b5_1
        value_11 = value_10 < 0.0
        if value_11:
            value_13 = local_t2p_l237_c486ecb3d7_2
            value_12 = value_13
        else:
            value_14 = local_t2p_l235_26c22d455c_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
            value_17 = local_t2p_l236_fe30b3e5b5_1
            value_18 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_16, value_17, True)
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
            value_12 = value_20
        local_t2p_l241_ea025e53d8_20 = value_12
        local_t2p_l242_b6edf2537f_21 = 0.0
        while True:
            value_23 = local_t2p_l242_b6edf2537f_21
            value_24 = local_t2p_l241_ea025e53d8_20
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
                value_31 = local_t2p_l240_b2de68daa3_8
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l242_b6edf2537f_21
                local_t2p_l243_ca8ea9adc4_33 = value_33
                value_35 = local_t2p_l243_ca8ea9adc4_33
                value_36 = value_35 == 0.0
                if value_36:
                    value_37 = "0"
                else:
                    value_38 = local_t2p_l243_ca8ea9adc4_33
                    value_39 = _t2p_float_text(value_38, 64, "Decimal")
                    value_37 = value_39
                value_40 = value_37
                value_41 = "" + value_40
                value_42 = value_32.capacity
                try:
                    value_32.cells.append(_Cell(value_41))
                    value_43 = len(value_32.cells)
                    value_32.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                    if value_32.capacity != value_42:
                        value_32.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l242_b6edf2537f_21
                value_45 = value_44 + 1.0
                local_t2p_l242_b6edf2537f_21 = value_45
            except _Continue:
                continue
            except _Break:
                break
        value_46 = local_t2p_l240_b2de68daa3_8
        return value_46
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488(state, local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, local_t2p_l281_864fd093f5_3, local_t2p_l282_eccd916f33_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488"
    if not _by_value:
        local_t2p_l278_ed361bf816_0 = local_t2p_l278_ed361bf816_0._value if not local_t2p_l278_ed361bf816_0._state else local_t2p_l278_ed361bf816_0.get()
        local_t2p_l279_6d31a1df08_1 = local_t2p_l279_6d31a1df08_1._value if not local_t2p_l279_6d31a1df08_1._state else local_t2p_l279_6d31a1df08_1.get()
        local_t2p_l280_ccb2842d97_2 = local_t2p_l280_ccb2842d97_2._value if not local_t2p_l280_ccb2842d97_2._state else local_t2p_l280_ccb2842d97_2.get()
        local_t2p_l281_864fd093f5_3 = local_t2p_l281_864fd093f5_3._value if not local_t2p_l281_864fd093f5_3._state else local_t2p_l281_864fd093f5_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488, unit_97cda5313dde, unit_c6954235e807, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_d as unit_97cda5313dde
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_e as unit_c6954235e807
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488 = True
    try:
        value_6 = local_t2p_l278_ed361bf816_0
        value_7 = local_t2p_l281_864fd093f5_3
        value_8 = unit_c6954235e807.fn_t2p_rt_browser_html_attributes_ts_index__ee6a101d64(state, value_6, value_7, True)
        local_t2p_l283_a60f7df81f_8 = value_8
        while True:
            value_10 = local_t2p_l279_6d31a1df08_1
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = local_t2p_l283_a60f7df81f_8
            value_16 = value_14 <= value_15
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l279_6d31a1df08_1
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_21 = value_19.capacity
                try:
                    value_19.cells.append(_Cell(value_20))
                    value_22 = len(value_19.cells)
                    value_19.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
                    if value_19.capacity != value_21:
                        value_19.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
        value_23 = local_t2p_l279_6d31a1df08_1
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = local_t2p_l283_a60f7df81f_8
        value_26 = value_25
        if math.isnan(value_26):
            value_26 = 0
        elif math.isinf(value_26):
            value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
        else:
            value_26 = int(value_26)
        value_27 = int(value_26) & ((1 << 64) - 1)
        if value_27 < 0 or value_27 >= len(value_24.cells):
            raise PortableFault(1, None)
        value_28 = value_24.cells[value_27]
        value_28 = value_28._value if not value_28._state else value_28.get()
        value_29 = value_28.tag
        value_30 = value_29 == 0
        if value_30:
            value_31 = None
            try:
                value_33 = local_t2p_l279_6d31a1df08_1
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_32 = value_34
            except PortableFault as value_35:
                value_31 = value_35
                value_32 = None
            value_36 = local_t2p_l283_a60f7df81f_8
            value_37 = value_36
            if math.isnan(value_37):
                value_37 = 0
            elif math.isinf(value_37):
                value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
            else:
                value_37 = int(value_37)
            value_38 = int(value_37) & ((1 << 64) - 1)
            value_39 = local_t2p_l278_ed361bf816_0
            value_40 = local_t2p_l283_a60f7df81f_8
            value_41 = local_t2p_l280_ccb2842d97_2
            value_42 = unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_datase_22d04f7644(state, value_39, value_40, value_41, True)
            if value_31 is not None:
                raise value_31
            if value_38 < 0 or value_38 >= len(value_32.cells):
                raise PortableFault(1, None)
            value_32.cells[value_38].value = value_42
        else:
            pass
        value_43 = local_t2p_l279_6d31a1df08_1
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = local_t2p_l283_a60f7df81f_8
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
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15(state, local_t2p_l331_04a0b96ad3_0, local_t2p_l332_2e8e5cea2c_1, local_t2p_l333_c4a0bbdee7_2, local_t2p_l334_b526001ead_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15"
    if not _by_value:
        local_t2p_l331_04a0b96ad3_0 = local_t2p_l331_04a0b96ad3_0._value if not local_t2p_l331_04a0b96ad3_0._state else local_t2p_l331_04a0b96ad3_0.get()
        local_t2p_l332_2e8e5cea2c_1 = local_t2p_l332_2e8e5cea2c_1._value if not local_t2p_l332_2e8e5cea2c_1._state else local_t2p_l332_2e8e5cea2c_1.get()
        local_t2p_l333_c4a0bbdee7_2 = local_t2p_l333_c4a0bbdee7_2._value if not local_t2p_l333_c4a0bbdee7_2._state else local_t2p_l333_c4a0bbdee7_2.get()
        local_t2p_l334_b526001ead_3 = local_t2p_l334_b526001ead_3._value if not local_t2p_l334_b526001ead_3._state else local_t2p_l334_b526001ead_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15 = True
    try:
        value_5 = local_t2p_l334_b526001ead_3
        value_6 = value_5.tag
        value_7 = value_6 != 4
        if value_7:
            value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_8
        else:
            pass
        value_9 = local_t2p_l334_b526001ead_3
        if value_9.tag != 4:
            raise PortableFault(1, None)
        value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_10, True)
        local_t2p_l335_a902c26e78_11 = value_11
        value_13 = local_t2p_l335_a902c26e78_11
        value_14 = value_13 >= 0.0
        if value_14:
            value_15 = local_t2p_l335_a902c26e78_11
            value_16 = local_t2p_l333_c4a0bbdee7_2
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[8].get() if value_19._addressed & (1 << 8) else value_19._fields[8])
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_15 < value_24
            if value_25:
                value_27 = local_t2p_l331_04a0b96ad3_0
                value_28 = local_t2p_l333_c4a0bbdee7_2
                value_29 = local_t2p_l335_a902c26e78_11
                if value_27 is None:
                    raise PortableFault(1, None)
                value_30 = value_27.invoke(value_28, value_29)
                value_26 = value_30
            else:
                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_26 = value_31
            return value_26
        else:
            pass
        value_32 = local_t2p_l334_b526001ead_3
        if value_32.tag != 4:
            raise PortableFault(1, None)
        value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
        value_34 = value_33 == "length"
        value_35 = value_34
        if not value_34:
            value_36 = local_t2p_l334_b526001ead_3
            if value_36.tag != 4:
                raise PortableFault(1, None)
            value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
            value_38 = value_37 == "item"
            value_35 = value_38
        value_39 = value_35
        if not value_35:
            value_40 = local_t2p_l334_b526001ead_3
            if value_40.tag != 4:
                raise PortableFault(1, None)
            value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
            value_42 = value_41 == "getNamedItem"
            value_39 = value_42
        value_43 = value_39
        if not value_39:
            value_44 = local_t2p_l334_b526001ead_3
            if value_44.tag != 4:
                raise PortableFault(1, None)
            value_45 = (value_44._payload[0] if type(value_44._payload) is tuple else value_44._payload[0].get())
            value_46 = value_45 == "constructor"
            value_43 = value_46
        if value_43:
            value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_47
        else:
            pass
        value_48 = local_t2p_l332_2e8e5cea2c_1
        value_49 = local_t2p_l333_c4a0bbdee7_2
        value_50 = local_t2p_l334_b526001ead_3
        if value_50.tag != 4:
            raise PortableFault(1, None)
        value_51 = (value_50._payload[0] if type(value_50._payload) is tuple else value_50._payload[0].get())
        if value_48 is None:
            raise PortableFault(1, None)
        value_52 = value_48.invoke(value_49, value_51)
        local_t2p_l336_38fbb941ca_52 = value_52
        value_54 = local_t2p_l336_38fbb941ca_52
        value_55 = value_54.tag
        value_56 = value_55 == 1
        if value_56:
            value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_57 = value_58
        else:
            value_59 = local_t2p_l336_38fbb941ca_52
            value_57 = value_59
        return value_57
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff"
    if not _by_value:
        local_t2p_l370_2b87c65c33_0 = local_t2p_l370_2b87c65c33_0._value if not local_t2p_l370_2b87c65c33_0._state else local_t2p_l370_2b87c65c33_0.get()
        local_t2p_l371_6ecd3c440e_1 = local_t2p_l371_6ecd3c440e_1._value if not local_t2p_l371_6ecd3c440e_1._state else local_t2p_l371_6ecd3c440e_1.get()
        local_t2p_l372_e9c71ca793_2 = local_t2p_l372_e9c71ca793_2._value if not local_t2p_l372_e9c71ca793_2._state else local_t2p_l372_e9c71ca793_2.get()
        local_t2p_l373_fd1ef3ff75_3 = local_t2p_l373_fd1ef3ff75_3._value if not local_t2p_l373_fd1ef3ff75_3._state else local_t2p_l373_fd1ef3ff75_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff, unit_4d89f1d7a209, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff = True
    try:
        value_5 = local_t2p_l370_2b87c65c33_0
        value_6 = local_t2p_l372_e9c71ca793_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6)
        local_t2p_l374_9ec5c4477e_7 = value_7
        value_9 = local_t2p_l373_fd1ef3ff75_3
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_13 == 0.0
        if value_14:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to execute 'item' on 'NamedNodeMap': 1 argument required, but only 0 present.", True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l371_6ecd3c440e_1
        value_17 = local_t2p_l374_9ec5c4477e_7
        value_18 = local_t2p_l373_fd1ef3ff75_3
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = 0.0
        if math.isnan(value_20):
            value_20 = 0
        elif math.isinf(value_20):
            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
        else:
            value_20 = int(value_20)
        value_21 = int(value_20) & ((1 << 64) - 1)
        if value_21 < 0 or value_21 >= len(value_19.cells):
            raise PortableFault(1, None)
        value_22 = value_19.cells[value_21]
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_22, True)
        if value_16 is None:
            raise PortableFault(1, None)
        value_24 = value_16.invoke(value_17, value_23)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a(state, local_t2p_l392_0156687b58_0, local_t2p_l393_684f42a4bb_1, local_t2p_l394_ee865972b1_2, local_t2p_l395_a63f6b0a08_3, local_t2p_l396_9ca710b6bd_4, local_t2p_l397_42544d1d8d_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a"
    if not _by_value:
        local_t2p_l392_0156687b58_0 = local_t2p_l392_0156687b58_0._value if not local_t2p_l392_0156687b58_0._state else local_t2p_l392_0156687b58_0.get()
        local_t2p_l393_684f42a4bb_1 = local_t2p_l393_684f42a4bb_1._value if not local_t2p_l393_684f42a4bb_1._state else local_t2p_l393_684f42a4bb_1.get()
        local_t2p_l396_9ca710b6bd_4 = local_t2p_l396_9ca710b6bd_4._value if not local_t2p_l396_9ca710b6bd_4._state else local_t2p_l396_9ca710b6bd_4.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a = True
    try:
        value_7 = local_t2p_l396_9ca710b6bd_4
        value_8 = value_7.tag
        value_9 = value_8 != 0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l396_9ca710b6bd_4
            value_12 = value_11.tag
            value_13 = value_12 != 1
            value_10 = value_13
        value_14 = value_10
        if value_10:
            value_15 = local_t2p_l396_9ca710b6bd_4
            value_16 = local_t2p_l392_0156687b58_0
            value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_15, value_16, True)
            value_18 = not (value_17)
            value_14 = value_18
        if value_14:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l393_684f42a4bb_1
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c(state, local_t2p_l418_86f5d81ddc_0, local_t2p_l419_2e543eb58d_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c"
    if not _by_value:
        local_t2p_l418_86f5d81ddc_0 = local_t2p_l418_86f5d81ddc_0._value if not local_t2p_l418_86f5d81ddc_0._state else local_t2p_l418_86f5d81ddc_0.get()
        local_t2p_l419_2e543eb58d_1 = local_t2p_l419_2e543eb58d_1._value if not local_t2p_l419_2e543eb58d_1._state else local_t2p_l419_2e543eb58d_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l420_2323411c5e_3 = _Cell(value_3)
        value_5 = local_t2p_l420_2323411c5e_3
        value_6 = value_5
        local_t2p_l421_8683cd7679_6 = value_6
        value_8 = local_t2p_l419_2e543eb58d_1
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_12 = local_t2p_l418_86f5d81ddc_0
            value_13 = local_t2p_l419_2e543eb58d_1
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            value_15 = local_t2p_l421_8683cd7679_6
            if not isinstance(value_12, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
            value_16 = value_12.entries.get(id(value_14))
            if value_16 is None:
                value_17 = value_15
            else:
                value_17 = value_16[1]
            value_18 = value_17
            value_11 = value_18
        else:
            value_19 = local_t2p_l421_8683cd7679_6
            value_11 = value_19
        local_t2p_l422_e0d8907585_19 = value_11
        value_21 = local_t2p_l422_e0d8907585_19
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = len(value_22.cells)
        value_24 = int(value_23) & ((1 << 64) - 1)
        value_25 = float(value_24)
        value_26 = value_25 == 0.0
        if value_26:
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        else:
            pass
        value_28 = local_t2p_l422_e0d8907585_19
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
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
        value_32 = value_29.cells[value_31]
        value_32 = value_32._value if not value_32._state else value_32.get()
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
