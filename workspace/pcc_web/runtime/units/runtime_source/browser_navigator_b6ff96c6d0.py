# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda = False
def fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda(state, local_t2p_l0_f2d30b3280_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda, unit_1b146fe98089, unit_557cc4ea44b0, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        value_5 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_4, "Navigator", True, True)
        local_t2p_l1_135d58562b_5 = value_5
        value_7 = local_t2p_l1_135d58562b_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_8, True)
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9, True)
        local_t2p_l2_2f5406a576_10 = value_10
        value_12 = local_t2p_l0_f2d30b3280_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
        local_t2p_l3_4724bf89c3_14 = value_14
        value_16 = local_t2p_l2_2f5406a576_10
        value_17 = value_16.tag
        value_18 = value_17 == 7
        if value_18:
            value_19 = None
            try:
                value_21 = local_t2p_l2_2f5406a576_10
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_20 = value_23
            except PortableFault as value_24:
                value_19 = value_24
                value_20 = None
            if value_19 is not None:
                raise value_19
            value_20._cell(10).value = True
        else:
            pass
        value_25 = local_t2p_l0_f2d30b3280_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
        value_28 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_27, "Scheduling", True, True)
        local_t2p_l4_683efe3e44_28 = value_28
        value_30 = local_t2p_l4_683efe3e44_28
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_30, value_31, True)
        value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_32, True)
        local_t2p_l5_b0cb50bf84_33 = value_33
        value_35 = local_t2p_l5_b0cb50bf84_33
        value_36 = value_35.tag
        value_37 = value_36 == 7
        if value_37:
            value_38 = None
            try:
                value_40 = local_t2p_l5_b0cb50bf84_33
                if value_40.tag != 7:
                    raise PortableFault(1, None)
                value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_39 = value_42
            except PortableFault as value_43:
                value_38 = value_43
                value_39 = None
            if value_38 is not None:
                raise value_38
            value_39._cell(10).value = True
        else:
            pass
        value_44 = local_t2p_l1_135d58562b_5
        value_45 = local_t2p_l2_2f5406a576_10
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l5_b0cb50bf84_33
        value_48 = _Cell(value_47)
        def value_49(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                value_52 = _Cell(value_51)
                value_53 = capture1._value if not capture1._state else capture1.get()
                value_54 = _storage._copy_e18b50ad06c684(value_53, True)
                value_55 = _Cell(value_54)
                return value_49(value_52, value_55)
            return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097), (state, capture0, capture1,))
        value_56 = value_49(value_46, value_48)
        value_57 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_44, "Navigator.prototype", "scheduling", "get", value_56, True)
        value_58 = local_t2p_l4_683efe3e44_28
        value_59 = local_t2p_l5_b0cb50bf84_33
        value_60 = _Cell(value_59)
        def value_61(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_62 = capture0._value if not capture0._state else capture0.get()
                value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                value_64 = _Cell(value_63)
                return value_61(value_64)
            return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09), (state, capture0,))
        value_65 = value_61(value_60)
        value_66 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_58, "Scheduling.prototype", "isInputPending", "value", value_65, True)
        value_67 = local_t2p_l1_135d58562b_5
        value_68 = local_t2p_l2_2f5406a576_10
        value_69 = _Cell(value_68)
        def value_70(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_71 = capture0._value if not capture0._state else capture0.get()
                value_72 = _storage._copy_e18b50ad06c684(value_71, True)
                value_73 = _Cell(value_72)
                return value_70(value_73)
            return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f), (state, capture0,))
        value_74 = value_70(value_69)
        value_75 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_67, "Navigator.prototype", "userAgent", "get", value_74, True)
        def value_76():
            def invoke():
                return fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640(state)
            def clone():
                return value_76()
            return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640), (state, ))
        value_77 = value_76()
        local_t2p_l6_67104717c4_77 = value_77
        value_79 = local_t2p_l6_67104717c4_77
        if value_79 is None:
            raise PortableFault(1, None)
        value_80 = value_79.invoke()
        local_t2p_l7_cf2c831fd4_80 = value_80
        value_82 = [_Cell(item) for item in ("platform", "language", "languages", "onLine", "maxTouchPoints",)]
        value_83 = _Vector(value_82, 5)
        local_t2p_l8_73d7c64049_83 = _Cell(value_83)
        value_85 = local_t2p_l8_73d7c64049_83
        value_86 = value_85
        local_t2p_l9_48b1474cb7_86 = value_86
        local_t2p_l10_bfb1783f2d_87 = 0.0
        while True:
            value_89 = local_t2p_l10_bfb1783f2d_87
            value_90 = local_t2p_l9_48b1474cb7_86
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
                value_97 = local_t2p_l9_48b1474cb7_86
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97._value if not value_97._state else value_97.get()
                value_99 = local_t2p_l10_bfb1783f2d_87
                value_100 = value_99
                if math.isnan(value_100):
                    value_100 = 0
                elif math.isinf(value_100):
                    value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                else:
                    value_100 = int(value_100)
                value_101 = int(value_100) & ((1 << 64) - 1)
                if value_101 < 0 or value_101 >= len(value_98.cells):
                    raise PortableFault(1, None)
                value_102 = value_98.cells[value_101]
                value_102 = value_102._value if not value_102._state else value_102.get()
                local_t2p_l11_3de17e38ad_102 = value_102
                value_104 = local_t2p_l1_135d58562b_5
                value_105 = local_t2p_l11_3de17e38ad_102
                value_106 = local_t2p_l2_2f5406a576_10
                value_107 = _Cell(value_106)
                value_108 = local_t2p_l6_67104717c4_77
                value_109 = _Cell(value_108)
                value_110 = local_t2p_l7_cf2c831fd4_80
                value_111 = _Cell(value_110)
                value_112 = local_t2p_l11_3de17e38ad_102
                value_113 = _Cell(value_112)
                def value_114(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_115 = capture0._value if not capture0._state else capture0.get()
                        value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                        value_117 = _Cell(value_116)
                        value_118 = capture1._value if not capture1._state else capture1.get()
                        value_119 = value_118.clone() if value_118 is not None else None
                        value_120 = _Cell(value_119)
                        value_121 = capture2._value if not capture2._state else capture2.get()
                        value_122 = _storage._copy_e18b50ad06c684(value_121, True)
                        value_123 = _Cell(value_122)
                        value_124 = capture3._value if not capture3._state else capture3.get()
                        value_125 = _Cell(value_124)
                        return value_114(value_117, value_120, value_123, value_125)
                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed), (state, capture0, capture1, capture2, capture3,))
                value_126 = value_114(value_107, value_109, value_111, value_113)
                value_127 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_104, "Navigator.prototype", value_105, "get", value_126, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_128 = local_t2p_l10_bfb1783f2d_87
                value_129 = value_128 + 1.0
                local_t2p_l10_bfb1783f2d_87 = value_129
            except _Continue:
                continue
            except _Break:
                break
        value_130 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, "Window.global", True)
        local_t2p_l12_ce5cecb714_130 = value_130
        value_132 = local_t2p_l3_4724bf89c3_14
        value_133 = value_132.tag
        value_134 = value_133 == 7
        if value_134:
            local_t2p_l13_7c5e0b83ce_134 = 0.0
            while True:
                value_136 = local_t2p_l13_7c5e0b83ce_134
                value_137 = local_t2p_l12_ce5cecb714_130
                if value_137 is None:
                    raise PortableFault(1, None)
                value_138 = value_137._value if not value_137._state else value_137.get()
                value_139 = len(value_138.cells)
                value_140 = int(value_139) & ((1 << 64) - 1)
                value_141 = float(value_140)
                value_142 = value_136 < value_141
                value_143 = value_142
                if not value_143:
                    break
                try:
                    value_144 = local_t2p_l12_ce5cecb714_130
                    if value_144 is None:
                        raise PortableFault(1, None)
                    value_145 = value_144._value if not value_144._state else value_144.get()
                    value_146 = local_t2p_l13_7c5e0b83ce_134
                    value_147 = value_146
                    if math.isnan(value_147):
                        value_147 = 0
                    elif math.isinf(value_147):
                        value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                    else:
                        value_147 = int(value_147)
                    value_148 = int(value_147) & ((1 << 64) - 1)
                    if value_148 < 0 or value_148 >= len(value_145.cells):
                        raise PortableFault(1, None)
                    value_149 = value_145.cells[value_148]
                    value_149 = value_149._value if not value_149._state else value_149.get()
                    if value_149 is None:
                        raise PortableFault(1, None)
                    value_150 = value_149._value if not value_149._state else value_149.get()
                    value_151 = (value_150._fields[0].get() if value_150._addressed & (1 << 0) else value_150._fields[0])
                    value_152 = value_151 == "navigator"
                    if value_152:
                        value_153 = local_t2p_l12_ce5cecb714_130
                        if value_153 is None:
                            raise PortableFault(1, None)
                        value_154 = value_153._value if not value_153._state else value_153.get()
                        value_155 = local_t2p_l13_7c5e0b83ce_134
                        value_156 = value_155
                        if math.isnan(value_156):
                            value_156 = 0
                        elif math.isinf(value_156):
                            value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                        else:
                            value_156 = int(value_156)
                        value_157 = int(value_156) & ((1 << 64) - 1)
                        if value_157 < 0 or value_157 >= len(value_154.cells):
                            raise PortableFault(1, None)
                        value_158 = value_154.cells[value_157]
                        value_158 = value_158._value if not value_158._state else value_158.get()
                        local_t2p_l14_1e0578a88a_158 = value_158
                        local_t2p_l15_c11a0aeb31_159 = 0.0
                        while True:
                            value_161 = local_t2p_l15_c11a0aeb31_159
                            value_162 = local_t2p_l3_4724bf89c3_14
                            if value_162.tag != 7:
                                raise PortableFault(1, None)
                            value_163 = (value_162._payload[0] if type(value_162._payload) is tuple else value_162._payload[0].get())
                            if value_163 is None:
                                raise PortableFault(1, None)
                            value_164 = value_163._value if not value_163._state else value_163.get()
                            value_165 = (value_164._fields[3].get() if value_164._addressed & (1 << 3) else value_164._fields[3])
                            if value_165 is None:
                                raise PortableFault(1, None)
                            value_166 = value_165._value if not value_165._state else value_165.get()
                            value_167 = len(value_166.cells)
                            value_168 = int(value_167) & ((1 << 64) - 1)
                            value_169 = float(value_168)
                            value_170 = value_161 < value_169
                            value_171 = value_170
                            if not value_171:
                                break
                            try:
                                def value_172():
                                    nonlocal local_t2p_l0_f2d30b3280_0, local_t2p_l13_7c5e0b83ce_134, local_t2p_l15_c11a0aeb31_159
                                    value_173 = local_t2p_l3_4724bf89c3_14
                                    if value_173.tag != 7:
                                        raise PortableFault(1, None)
                                    value_174 = (value_173._payload[0] if type(value_173._payload) is tuple else value_173._payload[0].get())
                                    if value_174 is None:
                                        raise PortableFault(1, None)
                                    value_175 = value_174._value if not value_174._state else value_174.get()
                                    value_176 = (value_175._fields[3].get() if value_175._addressed & (1 << 3) else value_175._fields[3])
                                    if value_176 is None:
                                        raise PortableFault(1, None)
                                    value_177 = value_176._value if not value_176._state else value_176.get()
                                    value_178 = local_t2p_l15_c11a0aeb31_159
                                    value_179 = value_178
                                    if math.isnan(value_179):
                                        value_179 = 0
                                    elif math.isinf(value_179):
                                        value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                                    else:
                                        value_179 = int(value_179)
                                    value_180 = int(value_179) & ((1 << 64) - 1)
                                    if value_180 < 0 or value_180 >= len(value_177.cells):
                                        raise PortableFault(1, None)
                                    value_181 = value_177.cells[value_180]
                                    value_181 = value_181._value if not value_181._state else value_181.get()
                                    local_t2p_l16_0ee134e0ea_181 = value_181
                                    value_183 = local_t2p_l16_0ee134e0ea_181
                                    if value_183 is None:
                                        raise PortableFault(1, None)
                                    value_184 = value_183._value if not value_183._state else value_183.get()
                                    value_185 = (value_184._fields[0].get() if value_184._addressed & (1 << 0) else value_184._fields[0])
                                    value_186 = value_185.tag
                                    value_187 = value_186 == 4
                                    value_188 = value_187
                                    if value_187:
                                        value_189 = local_t2p_l16_0ee134e0ea_181
                                        if value_189 is None:
                                            raise PortableFault(1, None)
                                        value_190 = value_189._value if not value_189._state else value_189.get()
                                        value_191 = (value_190._fields[0].get() if value_190._addressed & (1 << 0) else value_190._fields[0])
                                        if value_191.tag != 4:
                                            raise PortableFault(1, None)
                                        value_192 = (value_191._payload[0] if type(value_191._payload) is tuple else value_191._payload[0].get())
                                        value_193 = value_192 == "navigator"
                                        value_188 = value_193
                                    if value_188:
                                        value_194 = None
                                        try:
                                            value_196 = local_t2p_l16_0ee134e0ea_181
                                            if value_196 is None:
                                                raise PortableFault(1, None)
                                            value_197 = value_196._value if not value_196._state else value_196.get()
                                            value_195 = value_197
                                        except PortableFault as value_198:
                                            value_194 = value_198
                                            value_195 = None
                                        value_199 = local_t2p_l14_1e0578a88a_158
                                        if value_199 is None:
                                            raise PortableFault(1, None)
                                        value_200 = value_199._value if not value_199._state else value_199.get()
                                        value_201 = (value_200._fields[8].get() if value_200._addressed & (1 << 8) else value_200._fields[8])
                                        value_202 = local_t2p_l14_1e0578a88a_158
                                        if value_202 is None:
                                            raise PortableFault(1, None)
                                        value_203 = value_202._value if not value_202._state else value_202.get()
                                        value_204 = (value_203._fields[9].get() if value_203._addressed & (1 << 9) else value_203._fields[9])
                                        value_205 = local_t2p_l14_1e0578a88a_158
                                        if value_205 is None:
                                            raise PortableFault(1, None)
                                        value_206 = value_205._value if not value_205._state else value_205.get()
                                        value_207 = (value_206._fields[10].get() if value_206._addressed & (1 << 10) else value_206._fields[10])
                                        value_208 = local_t2p_l2_2f5406a576_10
                                        value_209 = _Cell(value_208)
                                        value_210 = local_t2p_l3_4724bf89c3_14
                                        value_211 = _Cell(value_210)
                                        def value_212(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_213 = capture0._value if not capture0._state else capture0.get()
                                                value_214 = _storage._copy_e18b50ad06c684(value_213, True)
                                                value_215 = _Cell(value_214)
                                                value_216 = capture1._value if not capture1._state else capture1.get()
                                                value_217 = _storage._copy_e18b50ad06c684(value_216, True)
                                                value_218 = _Cell(value_217)
                                                return value_212(value_215, value_218)
                                            return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18), (state, capture0, capture1,))
                                        value_219 = value_212(value_209, value_211)
                                        value_220 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_201, value_204, value_207, False, True, value_219, True)
                                        if value_194 is not None:
                                            raise value_194
                                        value_195._cell(2).value = value_220
                                        value_221 = None
                                        try:
                                            value_223 = local_t2p_l16_0ee134e0ea_181
                                            if value_223 is None:
                                                raise PortableFault(1, None)
                                            value_224 = value_223._value if not value_223._state else value_223.get()
                                            value_222 = value_224
                                        except PortableFault as value_225:
                                            value_221 = value_225
                                            value_222 = None
                                        if value_221 is not None:
                                            raise value_221
                                        value_222._cell(8).value = ""
                                        value_226 = local_t2p_l2_2f5406a576_10
                                        raise _Return(value_226)
                                    else:
                                        pass
                                value_172()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_227():
                                    nonlocal local_t2p_l0_f2d30b3280_0, local_t2p_l13_7c5e0b83ce_134, local_t2p_l15_c11a0aeb31_159
                                    value_228 = local_t2p_l15_c11a0aeb31_159
                                    value_229 = value_228 + 1.0
                                    local_t2p_l15_c11a0aeb31_159 = value_229
                                value_227()
                            except _Continue:
                                continue
                            except _Break:
                                break
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_230 = local_t2p_l13_7c5e0b83ce_134
                    value_231 = value_230 + 1.0
                    local_t2p_l13_7c5e0b83ce_134 = value_231
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_232 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original browser navigator descriptor missing", True)
        return value_232
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097 = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
        local_t2p_l18_8601e4b9fd_1 = local_t2p_l18_8601e4b9fd_1._value if not local_t2p_l18_8601e4b9fd_1._state else local_t2p_l18_8601e4b9fd_1.get()
        local_t2p_l19_4c1a73dcb3_2 = local_t2p_l19_4c1a73dcb3_2._value if not local_t2p_l19_4c1a73dcb3_2._state else local_t2p_l19_4c1a73dcb3_2.get()
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097 = True
    try:
        value_5 = local_t2p_l19_4c1a73dcb3_2
        value_6 = local_t2p_l17_abcbcd630c_0
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_5, value_6, True)
        value_8 = not (value_7)
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l18_8601e4b9fd_1
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09 = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09 = True
    try:
        value_4 = local_t2p_l22_ac72df1520_1
        value_5 = local_t2p_l21_5df930dc86_0
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_4, value_5, True)
        value_7 = not (value_6)
        if value_7:
            value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_8
        else:
            pass
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser pending-input query needs its native input owner", True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f, unit_3e8550d7330a, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f = True
    try:
        value_4 = local_t2p_l25_e68f9c066f_1
        value_5 = local_t2p_l24_80c640f929_0
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_4, value_5, True)
        value_7 = not (value_6)
        if value_7:
            value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_8
        else:
            pass
        value_9 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_89796dcaa1(state)
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_9, True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640 = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640(state):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640, unit_3e8550d7330a, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640 = True
    try:
        value_1 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_6de1bff782(state)
        local_t2p_l27_bbe1d21ecf_1 = value_1
        value_3 = _Vector([], 0)
        local_t2p_l28_fa5f01525c_3 = _Cell(value_3)
        value_5 = local_t2p_l28_fa5f01525c_3
        value_6 = value_5
        local_t2p_l29_4c5d1997b2_6 = value_6
        local_t2p_l30_f4b3324412_7 = 0.0
        while True:
            value_9 = local_t2p_l30_f4b3324412_7
            value_10 = local_t2p_l27_bbe1d21ecf_1
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_9 < value_14
            value_16 = value_15
            if not value_16:
                break
            try:
                value_17 = local_t2p_l29_4c5d1997b2_6
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l27_bbe1d21ecf_1
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l30_f4b3324412_7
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
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_24, True)
                value_26 = value_18.capacity
                try:
                    value_18.cells.append(_Cell(value_25))
                    value_27 = len(value_18.cells)
                    value_18.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                    if value_18.capacity != value_26:
                        value_18.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_28 = local_t2p_l30_f4b3324412_7
                value_29 = value_28 + 1.0
                local_t2p_l30_f4b3324412_7 = value_29
            except _Continue:
                continue
            except _Break:
                break
        value_30 = local_t2p_l29_4c5d1997b2_6
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_30, True)
        local_t2p_l31_c45a39a612_31 = value_31
        value_33 = local_t2p_l31_c45a39a612_31
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca(state, value_33, True)
        value_35 = local_t2p_l31_c45a39a612_31
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3, local_t2p_l36_817f2a98e4_4, local_t2p_l37_91a9f6584d_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
        local_t2p_l33_2273933e52_1 = local_t2p_l33_2273933e52_1._value if not local_t2p_l33_2273933e52_1._state else local_t2p_l33_2273933e52_1.get()
        local_t2p_l34_ff37ecc8ca_2 = local_t2p_l34_ff37ecc8ca_2._value if not local_t2p_l34_ff37ecc8ca_2._state else local_t2p_l34_ff37ecc8ca_2.get()
        local_t2p_l35_b2aa569bbd_3 = local_t2p_l35_b2aa569bbd_3._value if not local_t2p_l35_b2aa569bbd_3._state else local_t2p_l35_b2aa569bbd_3.get()
        local_t2p_l36_817f2a98e4_4 = local_t2p_l36_817f2a98e4_4._value if not local_t2p_l36_817f2a98e4_4._state else local_t2p_l36_817f2a98e4_4.get()
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed, unit_3e8550d7330a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed = True
    try:
        value_7 = local_t2p_l36_817f2a98e4_4
        value_8 = local_t2p_l32_adacdc6612_0
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_8, True)
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l35_b2aa569bbd_3
        value_13 = value_12 == "maxTouchPoints"
        if value_13:
            value_14 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_9649767b83(state)
            value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_14, True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l35_b2aa569bbd_3
        value_17 = value_16 == "platform"
        if value_17:
            value_18 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_7d4a92f408(state)
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_18, True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l35_b2aa569bbd_3
        value_21 = value_20 == "language"
        if value_21:
            value_22 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_6de1bff782(state)
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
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
            value_26 = value_23.cells[value_25]
            value_26 = value_26._value if not value_26._state else value_26.get()
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_26, True)
            return value_27
        else:
            pass
        value_28 = local_t2p_l35_b2aa569bbd_3
        value_29 = value_28 == "languages"
        if value_29:
            value_30 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_9fdfcb2ce6(state)
            if value_30:
                value_32 = local_t2p_l34_ff37ecc8ca_2
                value_31 = value_32
            else:
                value_33 = local_t2p_l33_2273933e52_1
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.invoke()
                value_31 = value_34
            return value_31
        else:
            pass
        value_35 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_5758b6f2e1(state)
        value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_35, True)
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18 = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3, local_t2p_l42_cf6373f4d7_4, local_t2p_l43_afdf41e8b9_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
        local_t2p_l39_f5e4bdac94_1 = local_t2p_l39_f5e4bdac94_1._value if not local_t2p_l39_f5e4bdac94_1._state else local_t2p_l39_f5e4bdac94_1.get()
        local_t2p_l42_cf6373f4d7_4 = local_t2p_l42_cf6373f4d7_4._value if not local_t2p_l42_cf6373f4d7_4._state else local_t2p_l42_cf6373f4d7_4.get()
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18 = True
    try:
        value_7 = local_t2p_l42_cf6373f4d7_4
        value_8 = value_7.tag
        value_9 = value_8 != 0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l42_cf6373f4d7_4
            value_12 = value_11.tag
            value_13 = value_12 != 1
            value_10 = value_13
        value_14 = value_10
        if value_10:
            value_15 = local_t2p_l42_cf6373f4d7_4
            value_16 = local_t2p_l39_f5e4bdac94_1
            value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_15, value_16, True)
            value_18 = not (value_17)
            value_14 = value_18
        if value_14:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l38_1ba6fabe56_0
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
