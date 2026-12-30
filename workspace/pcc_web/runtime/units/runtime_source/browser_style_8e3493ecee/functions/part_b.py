# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_style_ts_gridAxis_1955____f6f21b95ae(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_gridAxis_1955____f6f21b95ae"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    _leaf_result = None
    value_2 = local_t2p_l0_f2d30b3280_0
    value_3 = value_2 == "grid-row"
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l0_f2d30b3280_0
        value_6 = value_5 == "grid-column"
        value_4 = value_6
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36 = False
def fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36(state, local_t2p_l70_df915044d4_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
    global _linked_fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36, unit_2287a2607fec, unit_42e4f92d4c43, unit_98bdfc8f3ce0, unit_9c9d60352db0, unit_ca9d0aa8d6b4, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_7 as unit_2287a2607fec
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36 = True
    try:
        value_2 = local_t2p_l70_df915044d4_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l71_410ee583b3_5 = _Cell(value_5)
        value_7 = local_t2p_l71_410ee583b3_5
        value_8 = value_7
        local_t2p_l72_8a8b358134_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l73_0c46b7f83c_10 = _Cell(value_10)
        value_12 = local_t2p_l73_0c46b7f83c_10
        value_13 = value_12
        local_t2p_l74_dfd2936577_13 = value_13
        value_15 = _Vector([], 0)
        local_t2p_l75_8904cfc5f1_15 = _Cell(value_15)
        value_17 = local_t2p_l75_8904cfc5f1_15
        value_18 = value_17
        local_t2p_l76_7abea40ec6_18 = value_18
        local_t2p_l77_93acd82ba8_19 = 0.0
        local_t2p_l78_74f2c69a00_20 = 0.0
        while True:
            value_22 = local_t2p_l78_74f2c69a00_20
            value_23 = local_t2p_l72_8a8b358134_8
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = value_22 <= value_27
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l78_74f2c69a00_20
                value_31 = local_t2p_l72_8a8b358134_8
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_30 < value_35
                value_37 = value_36
                if value_36:
                    value_38 = local_t2p_l72_8a8b358134_8
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = local_t2p_l78_74f2c69a00_20
                    value_41 = value_40
                    if math.isnan(value_41):
                        value_41 = 0
                    elif math.isinf(value_41):
                        value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                    else:
                        value_41 = int(value_41)
                    value_42 = int(value_41) & ((1 << 64) - 1)
                    if value_42 < 0 or value_42 >= len(value_39.cells):
                        raise PortableFault(1, None)
                    value_43 = value_39.cells[value_42]
                    value_43 = value_43._value if not value_43._state else value_43.get()
                    value_44 = value_43 != 59.0
                    value_37 = value_44
                if value_37:
                    raise _Continue()
                else:
                    pass
                value_45 = local_t2p_l77_93acd82ba8_19
                local_t2p_l79_e582939d8a_45 = value_45
                while True:
                    value_47 = local_t2p_l79_e582939d8a_45
                    value_48 = local_t2p_l78_74f2c69a00_20
                    value_49 = value_47 < value_48
                    value_50 = value_49
                    if value_49:
                        value_51 = local_t2p_l72_8a8b358134_8
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51._value if not value_51._state else value_51.get()
                        value_53 = local_t2p_l79_e582939d8a_45
                        value_54 = value_53
                        if math.isnan(value_54):
                            value_54 = 0
                        elif math.isinf(value_54):
                            value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                        else:
                            value_54 = int(value_54)
                        value_55 = int(value_54) & ((1 << 64) - 1)
                        if value_55 < 0 or value_55 >= len(value_52.cells):
                            raise PortableFault(1, None)
                        value_56 = value_52.cells[value_55]
                        value_56 = value_56._value if not value_56._state else value_56.get()
                        value_57 = value_56 != 58.0
                        value_50 = value_57
                    value_58 = value_50
                    if not value_58:
                        break
                    try:
                        value_59 = local_t2p_l79_e582939d8a_45
                        value_60 = value_59 + 1.0
                        local_t2p_l79_e582939d8a_45 = value_60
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
                value_61 = local_t2p_l79_e582939d8a_45
                value_62 = local_t2p_l78_74f2c69a00_20
                value_63 = value_61 < value_62
                if value_63:
                    value_64 = local_t2p_l72_8a8b358134_8
                    value_65 = local_t2p_l77_93acd82ba8_19
                    value_66 = local_t2p_l79_e582939d8a_45
                    value_67 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_64, value_65, value_66, True)
                    local_t2p_l80_57d75c6e32_67 = value_67
                    value_69 = local_t2p_l80_57d75c6e32_67
                    value_70 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, value_69, True)
                    if value_70:
                        value_72 = local_t2p_l80_57d75c6e32_67
                        value_71 = value_72
                    else:
                        value_73 = local_t2p_l80_57d75c6e32_67
                        value_74 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_73, True)
                        value_71 = value_74
                    local_t2p_l81_ac80d6242e_74 = value_71
                    value_76 = local_t2p_l79_e582939d8a_45
                    value_77 = value_76 + 1.0
                    local_t2p_l82_620cd159b2_77 = value_77
                    while True:
                        value_79 = local_t2p_l82_620cd159b2_77
                        value_80 = local_t2p_l78_74f2c69a00_20
                        value_81 = value_79 < value_80
                        value_82 = value_81
                        if value_81:
                            value_83 = local_t2p_l72_8a8b358134_8
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83._value if not value_83._state else value_83.get()
                            value_85 = local_t2p_l82_620cd159b2_77
                            value_86 = value_85
                            if math.isnan(value_86):
                                value_86 = 0
                            elif math.isinf(value_86):
                                value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                            else:
                                value_86 = int(value_86)
                            value_87 = int(value_86) & ((1 << 64) - 1)
                            if value_87 < 0 or value_87 >= len(value_84.cells):
                                raise PortableFault(1, None)
                            value_88 = value_84.cells[value_87]
                            value_88 = value_88._value if not value_88._state else value_88.get()
                            value_89 = value_88 != 33.0
                            value_82 = value_89
                        value_90 = value_82
                        if not value_90:
                            break
                        try:
                            value_91 = local_t2p_l82_620cd159b2_77
                            value_92 = value_91 + 1.0
                            local_t2p_l82_620cd159b2_77 = value_92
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
                    value_93 = local_t2p_l72_8a8b358134_8
                    value_94 = local_t2p_l79_e582939d8a_45
                    value_95 = value_94 + 1.0
                    value_96 = local_t2p_l82_620cd159b2_77
                    value_97 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_93, value_95, value_96, True)
                    local_t2p_l83_8862fa430a_97 = value_97
                    value_99 = local_t2p_l82_620cd159b2_77
                    value_100 = local_t2p_l78_74f2c69a00_20
                    value_101 = value_99 < value_100
                    value_102 = value_101
                    if value_101:
                        value_103 = local_t2p_l72_8a8b358134_8
                        value_104 = local_t2p_l82_620cd159b2_77
                        value_105 = value_104 + 1.0
                        value_106 = local_t2p_l78_74f2c69a00_20
                        value_107 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_103, value_105, value_106, True)
                        value_108 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_107, True)
                        value_109 = value_108 == "important"
                        value_102 = value_109
                    local_t2p_l84_b80febd6a6_109 = value_102
                    value_111 = local_t2p_l81_ac80d6242e_74
                    value_112 = value_111 != ""
                    value_113 = value_112
                    if value_112:
                        value_114 = local_t2p_l83_8862fa430a_97
                        value_115 = value_114 != ""
                        value_113 = value_115
                    value_116 = value_113
                    if value_113:
                        value_117 = local_t2p_l82_620cd159b2_77
                        value_118 = local_t2p_l78_74f2c69a00_20
                        value_119 = value_117 == value_118
                        value_120 = value_119
                        if not value_119:
                            value_121 = local_t2p_l84_b80febd6a6_109
                            value_120 = value_121
                        value_116 = value_120
                    if value_116:
                        value_122 = local_t2p_l84_b80febd6a6_109
                        if value_122:
                            value_124 = local_t2p_l76_7abea40ec6_18
                            value_123 = value_124
                        else:
                            value_125 = local_t2p_l74_dfd2936577_13
                            value_123 = value_125
                        local_t2p_l85_d19e62c43f_125 = value_123
                        value_127 = local_t2p_l81_ac80d6242e_74
                        value_128 = unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b(state, value_127, True)
                        if value_128:
                            value_129 = local_t2p_l85_d19e62c43f_125
                            value_130 = local_t2p_l81_ac80d6242e_74
                            value_131 = local_t2p_l83_8862fa430a_97
                            value_132 = local_t2p_l84_b80febd6a6_109
                            value_133 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978(state, value_129, value_130, value_131, value_132, True)
                        else:
                            value_134 = local_t2p_l81_ac80d6242e_74
                            value_135 = local_t2p_l83_8862fa430a_97
                            value_136 = unit_2287a2607fec.fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491(state, value_134, value_135, True)
                            local_t2p_l86_e42fdd540d_136 = value_136
                            value_138 = local_t2p_l81_ac80d6242e_74
                            value_139 = value_138 == "overflow"
                            if value_139:
                                def value_140():
                                    nonlocal local_t2p_l70_df915044d4_0, local_t2p_l77_93acd82ba8_19, local_t2p_l78_74f2c69a00_20, local_t2p_l79_e582939d8a_45, local_t2p_l80_57d75c6e32_67, local_t2p_l81_ac80d6242e_74, local_t2p_l82_620cd159b2_77, local_t2p_l83_8862fa430a_97, local_t2p_l84_b80febd6a6_109, local_t2p_l86_e42fdd540d_136
                                    value_141 = local_t2p_l85_d19e62c43f_125
                                    value_142 = local_t2p_l86_e42fdd540d_136
                                    value_143 = local_t2p_l84_b80febd6a6_109
                                    value_144 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_put_7687____064277be36(state, value_141, "overflow-x", value_142, value_143, True)
                                    value_145 = local_t2p_l85_d19e62c43f_125
                                    value_146 = local_t2p_l86_e42fdd540d_136
                                    value_147 = local_t2p_l84_b80febd6a6_109
                                    value_148 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_put_7687____064277be36(state, value_145, "overflow-y", value_146, value_147, True)
                                value_140()
                            else:
                                def value_149():
                                    nonlocal local_t2p_l70_df915044d4_0, local_t2p_l77_93acd82ba8_19, local_t2p_l78_74f2c69a00_20, local_t2p_l79_e582939d8a_45, local_t2p_l80_57d75c6e32_67, local_t2p_l81_ac80d6242e_74, local_t2p_l82_620cd159b2_77, local_t2p_l83_8862fa430a_97, local_t2p_l84_b80febd6a6_109, local_t2p_l86_e42fdd540d_136
                                    value_150 = local_t2p_l86_e42fdd540d_136
                                    value_151 = value_150 != ""
                                    if value_151:
                                        value_152 = local_t2p_l85_d19e62c43f_125
                                        value_153 = local_t2p_l81_ac80d6242e_74
                                        value_154 = local_t2p_l86_e42fdd540d_136
                                        value_155 = local_t2p_l84_b80febd6a6_109
                                        value_156 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_put_7687____064277be36(state, value_152, value_153, value_154, value_155, True)
                                    else:
                                        pass
                                value_149()
                    else:
                        pass
                else:
                    pass
                value_157 = local_t2p_l78_74f2c69a00_20
                value_158 = value_157 + 1.0
                local_t2p_l77_93acd82ba8_19 = value_158
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_159 = local_t2p_l78_74f2c69a00_20
                value_160 = value_159 + 1.0
                local_t2p_l78_74f2c69a00_20 = value_160
            except _Continue:
                continue
            except _Break:
                break
        value_161 = _Vector([], 0)
        local_t2p_l87_b8501ed3b0_161 = _Cell(value_161)
        value_163 = local_t2p_l87_b8501ed3b0_161
        value_164 = value_163
        local_t2p_l88_53a4f681e3_164 = value_164
        local_t2p_l89_8ab40717a2_165 = 0.0
        while True:
            value_167 = local_t2p_l89_8ab40717a2_165
            value_168 = local_t2p_l74_dfd2936577_13
            if value_168 is None:
                raise PortableFault(1, None)
            value_169 = value_168._value if not value_168._state else value_168.get()
            value_170 = len(value_169.cells)
            value_171 = int(value_170) & ((1 << 64) - 1)
            value_172 = float(value_171)
            value_173 = value_167 < value_172
            value_174 = value_173
            if not value_174:
                break
            try:
                local_t2p_l90_7eadb0def4_174 = False
                local_t2p_l91_73f9084c56_175 = 0.0
                while True:
                    value_177 = local_t2p_l91_73f9084c56_175
                    value_178 = local_t2p_l76_7abea40ec6_18
                    if value_178 is None:
                        raise PortableFault(1, None)
                    value_179 = value_178._value if not value_178._state else value_178.get()
                    value_180 = len(value_179.cells)
                    value_181 = int(value_180) & ((1 << 64) - 1)
                    value_182 = float(value_181)
                    value_183 = value_177 < value_182
                    value_184 = value_183
                    if not value_184:
                        break
                    try:
                        value_185 = local_t2p_l74_dfd2936577_13
                        if value_185 is None:
                            raise PortableFault(1, None)
                        value_186 = value_185._value if not value_185._state else value_185.get()
                        value_187 = local_t2p_l89_8ab40717a2_165
                        value_188 = value_187
                        if math.isnan(value_188):
                            value_188 = 0
                        elif math.isinf(value_188):
                            value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
                        else:
                            value_188 = int(value_188)
                        value_189 = int(value_188) & ((1 << 64) - 1)
                        if value_189 < 0 or value_189 >= len(value_186.cells):
                            raise PortableFault(1, None)
                        value_190 = value_186.cells[value_189]
                        value_190 = value_190._value if not value_190._state else value_190.get()
                        if value_190 is None:
                            raise PortableFault(1, None)
                        value_191 = value_190._value if not value_190._state else value_190.get()
                        value_192 = (value_191._fields[0].get() if value_191._addressed & (1 << 0) else value_191._fields[0])
                        value_193 = local_t2p_l76_7abea40ec6_18
                        if value_193 is None:
                            raise PortableFault(1, None)
                        value_194 = value_193._value if not value_193._state else value_193.get()
                        value_195 = local_t2p_l91_73f9084c56_175
                        value_196 = value_195
                        if math.isnan(value_196):
                            value_196 = 0
                        elif math.isinf(value_196):
                            value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                        else:
                            value_196 = int(value_196)
                        value_197 = int(value_196) & ((1 << 64) - 1)
                        if value_197 < 0 or value_197 >= len(value_194.cells):
                            raise PortableFault(1, None)
                        value_198 = value_194.cells[value_197]
                        value_198 = value_198._value if not value_198._state else value_198.get()
                        if value_198 is None:
                            raise PortableFault(1, None)
                        value_199 = value_198._value if not value_198._state else value_198.get()
                        value_200 = (value_199._fields[0].get() if value_199._addressed & (1 << 0) else value_199._fields[0])
                        value_201 = value_192 == value_200
                        if value_201:
                            local_t2p_l90_7eadb0def4_174 = True
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_202 = local_t2p_l91_73f9084c56_175
                        value_203 = value_202 + 1.0
                        local_t2p_l91_73f9084c56_175 = value_203
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_204 = local_t2p_l90_7eadb0def4_174
                value_205 = not (value_204)
                if value_205:
                    value_206 = local_t2p_l88_53a4f681e3_164
                    if value_206 is None:
                        raise PortableFault(1, None)
                    value_207 = value_206._value if not value_206._state else value_206.get()
                    value_208 = local_t2p_l74_dfd2936577_13
                    if value_208 is None:
                        raise PortableFault(1, None)
                    value_209 = value_208._value if not value_208._state else value_208.get()
                    value_210 = local_t2p_l89_8ab40717a2_165
                    value_211 = value_210
                    if math.isnan(value_211):
                        value_211 = 0
                    elif math.isinf(value_211):
                        value_211 = ((1 << 64) - 1) if value_211 > 0 else 0
                    else:
                        value_211 = int(value_211)
                    value_212 = int(value_211) & ((1 << 64) - 1)
                    if value_212 < 0 or value_212 >= len(value_209.cells):
                        raise PortableFault(1, None)
                    value_213 = value_209.cells[value_212]
                    value_213 = value_213._value if not value_213._state else value_213.get()
                    value_214 = value_207.capacity
                    try:
                        value_207.cells.append(_Cell(value_213))
                        value_215 = len(value_207.cells)
                        value_207.capacity = value_214 if value_215 <= value_214 else max(value_215, max(1, value_214 * 2))
                        if value_207.capacity != value_214:
                            value_207.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_216 = local_t2p_l89_8ab40717a2_165
                value_217 = value_216 + 1.0
                local_t2p_l89_8ab40717a2_165 = value_217
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l92_887e886a3b_217 = 0.0
        while True:
            value_219 = local_t2p_l92_887e886a3b_217
            value_220 = local_t2p_l76_7abea40ec6_18
            if value_220 is None:
                raise PortableFault(1, None)
            value_221 = value_220._value if not value_220._state else value_220.get()
            value_222 = len(value_221.cells)
            value_223 = int(value_222) & ((1 << 64) - 1)
            value_224 = float(value_223)
            value_225 = value_219 < value_224
            value_226 = value_225
            if not value_226:
                break
            try:
                value_227 = local_t2p_l88_53a4f681e3_164
                if value_227 is None:
                    raise PortableFault(1, None)
                value_228 = value_227._value if not value_227._state else value_227.get()
                value_229 = local_t2p_l76_7abea40ec6_18
                if value_229 is None:
                    raise PortableFault(1, None)
                value_230 = value_229._value if not value_229._state else value_229.get()
                value_231 = local_t2p_l92_887e886a3b_217
                value_232 = value_231
                if math.isnan(value_232):
                    value_232 = 0
                elif math.isinf(value_232):
                    value_232 = ((1 << 64) - 1) if value_232 > 0 else 0
                else:
                    value_232 = int(value_232)
                value_233 = int(value_232) & ((1 << 64) - 1)
                if value_233 < 0 or value_233 >= len(value_230.cells):
                    raise PortableFault(1, None)
                value_234 = value_230.cells[value_233]
                value_234 = value_234._value if not value_234._state else value_234.get()
                value_235 = value_228.capacity
                try:
                    value_228.cells.append(_Cell(value_234))
                    value_236 = len(value_228.cells)
                    value_228.capacity = value_235 if value_236 <= value_235 else max(value_236, max(1, value_235 * 2))
                    if value_228.capacity != value_235:
                        value_228.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_237 = local_t2p_l92_887e886a3b_217
                value_238 = value_237 + 1.0
                local_t2p_l92_887e886a3b_217 = value_238
            except _Continue:
                continue
            except _Break:
                break
        value_239 = local_t2p_l88_53a4f681e3_164
        return value_239
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3 = False
def fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3"
    if not _by_value:
        local_t2p_l93_bae8f70828_0 = local_t2p_l93_bae8f70828_0._value if not local_t2p_l93_bae8f70828_0._state else local_t2p_l93_bae8f70828_0.get()
        local_t2p_l94_457d2acd90_1 = local_t2p_l94_457d2acd90_1._value if not local_t2p_l94_457d2acd90_1._state else local_t2p_l94_457d2acd90_1.get()
    global _linked_fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3 = True
    try:
        value_3 = local_t2p_l93_bae8f70828_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l94_457d2acd90_1
        value_11 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_9, value_10, "style", True)
        local_t2p_l95_83189293b8_11 = value_11
        value_13 = local_t2p_l95_83189293b8_11
        value_14 = value_13.tag
        value_15 = value_14 == 4
        if value_15:
            value_17 = local_t2p_l95_83189293b8_11
            if value_17.tag != 4:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            value_16 = value_18
        else:
            value_16 = ""
        local_t2p_l96_15cb31a92e_18 = value_16
        local_t2p_l97_710aa6b62f_19 = 0.0
        while True:
            value_21 = local_t2p_l97_710aa6b62f_19
            value_22 = local_t2p_l93_bae8f70828_0
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = len(value_25.cells)
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = float(value_27)
            value_29 = value_21 < value_28
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l93_bae8f70828_0
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = local_t2p_l97_710aa6b62f_19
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
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                value_41 = local_t2p_l94_457d2acd90_1
                value_42 = value_40 == value_41
                if value_42:
                    value_43 = local_t2p_l93_bae8f70828_0
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_47 = local_t2p_l97_710aa6b62f_19
                    value_48 = value_47
                    if math.isnan(value_48):
                        value_48 = 0
                    elif math.isinf(value_48):
                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                    else:
                        value_48 = int(value_48)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    if value_49 < 0 or value_49 >= len(value_46.cells):
                        raise PortableFault(1, None)
                    value_50 = value_46.cells[value_49]
                    value_50 = value_50._value if not value_50._state else value_50.get()
                    local_t2p_l98_fb80d8a83a_50 = value_50
                    value_52 = local_t2p_l98_fb80d8a83a_50
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                    value_55 = local_t2p_l96_15cb31a92e_18
                    value_56 = value_54 != value_55
                    if value_56:
                        value_57 = None
                        try:
                            value_59 = local_t2p_l98_fb80d8a83a_50
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59._value if not value_59._state else value_59.get()
                            value_58 = value_60
                        except PortableFault as value_61:
                            value_57 = value_61
                            value_58 = None
                        value_62 = local_t2p_l96_15cb31a92e_18
                        value_63 = fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36(state, value_62, True)
                        if value_57 is not None:
                            raise value_57
                        value_58._cell(4).value = value_63
                        value_64 = None
                        try:
                            value_66 = local_t2p_l98_fb80d8a83a_50
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66._value if not value_66._state else value_66.get()
                            value_65 = value_67
                        except PortableFault as value_68:
                            value_64 = value_68
                            value_65 = None
                        value_69 = local_t2p_l96_15cb31a92e_18
                        if value_64 is not None:
                            raise value_64
                        value_65._cell(3).value = value_69
                    else:
                        pass
                    value_70 = local_t2p_l98_fb80d8a83a_50
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70._value if not value_70._state else value_70.get()
                    value_72 = (value_71._fields[4].get() if value_71._addressed & (1 << 4) else value_71._fields[4])
                    return value_72
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_73 = local_t2p_l97_710aa6b62f_19
                value_74 = value_73 + 1.0
                local_t2p_l97_710aa6b62f_19 = value_74
            except _Continue:
                continue
            except _Break:
                break
        value_75 = local_t2p_l96_15cb31a92e_18
        value_76 = fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36(state, value_75, True)
        return value_76
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe = False
def fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe(state, local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe"
    if not _by_value:
        local_t2p_l128_3a025aedb1_0 = local_t2p_l128_3a025aedb1_0._value if not local_t2p_l128_3a025aedb1_0._state else local_t2p_l128_3a025aedb1_0.get()
        local_t2p_l129_56603719a4_1 = local_t2p_l129_56603719a4_1._value if not local_t2p_l129_56603719a4_1._state else local_t2p_l129_56603719a4_1.get()
        local_t2p_l130_57da4bd172_2 = local_t2p_l130_57da4bd172_2._value if not local_t2p_l130_57da4bd172_2._state else local_t2p_l130_57da4bd172_2.get()
        local_t2p_l131_8161343142_3 = local_t2p_l131_8161343142_3._value if not local_t2p_l131_8161343142_3._state else local_t2p_l131_8161343142_3.get()
    global _linked_fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe, unit_1b75432f32d2, unit_2287a2607fec, unit_42e4f92d4c43, unit_4d89f1d7a209, unit_5d0161522735, unit_98bdfc8f3ce0, unit_9c9d60352db0, unit_b1718dedae56, unit_c5fed1039dd5, unit_ca9d0aa8d6b4, unit_d4a918f8e741, unit_eb89fb697373, unit_ec3a391ded23, unit_f3e69b8f1871, unit_f6a110660695
    if not _linked_fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_7 as unit_2287a2607fec
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_4 as unit_5d0161522735
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_d as unit_f6a110660695
        _linked_fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe = True
    try:
        value_5 = local_t2p_l128_3a025aedb1_0
        value_6 = local_t2p_l129_56603719a4_1
        value_7 = unit_5d0161522735.fn_t2p_rt_browser_style_ts_state_10496____82d5921842(state, value_5, value_6, True)
        local_t2p_l132_5f21fb8a24_7 = value_7
        value_9 = local_t2p_l130_57da4bd172_2
        value_10 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, "CSSStyleDeclaration", value_9, True)
        local_t2p_l133_93c8fd8dd5_10 = value_10
        value_12 = local_t2p_l131_8161343142_3
        value_13 = local_t2p_l130_57da4bd172_2
        value_14 = value_13 == "setProperty"
        if value_14:
            value_15 = 2.0
        else:
            value_15 = 1.0
        value_16 = local_t2p_l133_93c8fd8dd5_10
        value_17 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_12, value_15, value_16, True)
        value_18 = local_t2p_l130_57da4bd172_2
        value_19 = value_18 == "item"
        if value_19:
            value_20 = local_t2p_l131_8161343142_3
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
            value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_24, True)
            local_t2p_l134_a802cd0be7_25 = value_25
            value_27 = local_t2p_l128_3a025aedb1_0
            value_28 = local_t2p_l132_5f21fb8a24_7
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
            value_31 = fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, value_27, value_30, True)
            local_t2p_l135_096085a258_31 = value_31
            value_33 = local_t2p_l134_a802cd0be7_25
            value_34 = local_t2p_l135_096085a258_31
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = len(value_35.cells)
            value_37 = int(value_36) & ((1 << 64) - 1)
            value_38 = float(value_37)
            value_39 = value_33 < value_38
            if value_39:
                value_41 = local_t2p_l135_096085a258_31
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = local_t2p_l134_a802cd0be7_25
                value_44 = value_43
                if math.isnan(value_44):
                    value_44 = 0
                elif math.isinf(value_44):
                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                else:
                    value_44 = int(value_44)
                value_45 = int(value_44) & ((1 << 64) - 1)
                if value_45 < 0 or value_45 >= len(value_42.cells):
                    raise PortableFault(1, None)
                value_46 = value_42.cells[value_45]
                value_46 = value_46._value if not value_46._state else value_46.get()
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                value_40 = value_48
            else:
                value_40 = ""
            value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_40, True)
            return value_49
        else:
            pass
        value_50 = local_t2p_l131_8161343142_3
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = 0.0
        if math.isnan(value_52):
            value_52 = 0
        elif math.isinf(value_52):
            value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
        else:
            value_52 = int(value_52)
        value_53 = int(value_52) & ((1 << 64) - 1)
        if value_53 < 0 or value_53 >= len(value_51.cells):
            raise PortableFault(1, None)
        value_54 = value_51.cells[value_53]
        value_54 = value_54._value if not value_54._state else value_54.get()
        value_55 = local_t2p_l133_93c8fd8dd5_10
        value_56 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_54, value_55, True)
        local_t2p_l136_ae846fa7aa_56 = value_56
        value_58 = local_t2p_l136_ae846fa7aa_56
        value_59 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, value_58, True)
        if value_59:
            value_61 = local_t2p_l136_ae846fa7aa_56
            value_60 = value_61
        else:
            value_62 = local_t2p_l136_ae846fa7aa_56
            value_63 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_62, True)
            value_60 = value_63
        local_t2p_l137_81d478ef98_63 = value_60
        local_t2p_l138_ca7e7b6362_64 = ""
        local_t2p_l139_5521bc3a57_65 = ""
        value_67 = local_t2p_l130_57da4bd172_2
        value_68 = value_67 == "setProperty"
        if value_68:
            value_69 = local_t2p_l131_8161343142_3
            if value_69 is None:
                raise PortableFault(1, None)
            value_70 = value_69._value if not value_69._state else value_69.get()
            value_71 = 1.0
            if math.isnan(value_71):
                value_71 = 0
            elif math.isinf(value_71):
                value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
            else:
                value_71 = int(value_71)
            value_72 = int(value_71) & ((1 << 64) - 1)
            if value_72 < 0 or value_72 >= len(value_70.cells):
                raise PortableFault(1, None)
            value_73 = value_70.cells[value_72]
            value_73 = value_73._value if not value_73._state else value_73.get()
            value_74 = value_73.tag
            value_75 = value_74 != 1
            if value_75:
                value_76 = local_t2p_l131_8161343142_3
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76._value if not value_76._state else value_76.get()
                value_78 = 1.0
                if math.isnan(value_78):
                    value_78 = 0
                elif math.isinf(value_78):
                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                else:
                    value_78 = int(value_78)
                value_79 = int(value_78) & ((1 << 64) - 1)
                if value_79 < 0 or value_79 >= len(value_77.cells):
                    raise PortableFault(1, None)
                value_80 = value_77.cells[value_79]
                value_80 = value_80._value if not value_80._state else value_80.get()
                value_81 = local_t2p_l133_93c8fd8dd5_10
                value_82 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_80, value_81, True)
                local_t2p_l138_ca7e7b6362_64 = value_82
            else:
                pass
            value_83 = local_t2p_l131_8161343142_3
            if value_83 is None:
                raise PortableFault(1, None)
            value_84 = value_83._value if not value_83._state else value_83.get()
            value_85 = len(value_84.cells)
            value_86 = int(value_85) & ((1 << 64) - 1)
            value_87 = float(value_86)
            value_88 = value_87 > 2.0
            value_89 = value_88
            if value_88:
                value_90 = local_t2p_l131_8161343142_3
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90._value if not value_90._state else value_90.get()
                value_92 = 2.0
                if math.isnan(value_92):
                    value_92 = 0
                elif math.isinf(value_92):
                    value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                else:
                    value_92 = int(value_92)
                value_93 = int(value_92) & ((1 << 64) - 1)
                if value_93 < 0 or value_93 >= len(value_91.cells):
                    raise PortableFault(1, None)
                value_94 = value_91.cells[value_93]
                value_94 = value_94._value if not value_94._state else value_94.get()
                value_95 = value_94.tag
                value_96 = value_95 != 1
                value_89 = value_96
            value_97 = value_89
            if value_89:
                value_98 = local_t2p_l131_8161343142_3
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98._value if not value_98._state else value_98.get()
                value_100 = 2.0
                if math.isnan(value_100):
                    value_100 = 0
                elif math.isinf(value_100):
                    value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                else:
                    value_100 = int(value_100)
                value_101 = int(value_100) & ((1 << 64) - 1)
                if value_101 < 0 or value_101 >= len(value_99.cells):
                    raise PortableFault(1, None)
                value_102 = value_99.cells[value_101]
                value_102 = value_102._value if not value_102._state else value_102.get()
                value_103 = value_102.tag
                value_104 = value_103 != 0
                value_97 = value_104
            if value_97:
                value_105 = local_t2p_l131_8161343142_3
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105._value if not value_105._state else value_105.get()
                value_107 = 2.0
                if math.isnan(value_107):
                    value_107 = 0
                elif math.isinf(value_107):
                    value_107 = ((1 << 64) - 1) if value_107 > 0 else 0
                else:
                    value_107 = int(value_107)
                value_108 = int(value_107) & ((1 << 64) - 1)
                if value_108 < 0 or value_108 >= len(value_106.cells):
                    raise PortableFault(1, None)
                value_109 = value_106.cells[value_108]
                value_109 = value_109._value if not value_109._state else value_109.get()
                value_110 = local_t2p_l133_93c8fd8dd5_10
                value_111 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_109, value_110, True)
                value_112 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_111, True)
                local_t2p_l139_5521bc3a57_65 = value_112
            else:
                pass
        else:
            pass
        value_113 = local_t2p_l128_3a025aedb1_0
        value_114 = local_t2p_l132_5f21fb8a24_7
        if value_114 is None:
            raise PortableFault(1, None)
        value_115 = value_114._value if not value_114._state else value_114.get()
        value_116 = (value_115._fields[2].get() if value_115._addressed & (1 << 2) else value_115._fields[2])
        value_117 = fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, value_113, value_116, True)
        local_t2p_l140_e536a2cffc_117 = value_117
        value_119 = -(1.0)
        local_t2p_l141_870182163f_119 = value_119
        local_t2p_l142_7614050236_120 = 0.0
        while True:
            value_122 = local_t2p_l142_7614050236_120
            value_123 = local_t2p_l140_e536a2cffc_117
            if value_123 is None:
                raise PortableFault(1, None)
            value_124 = value_123._value if not value_123._state else value_123.get()
            value_125 = len(value_124.cells)
            value_126 = int(value_125) & ((1 << 64) - 1)
            value_127 = float(value_126)
            value_128 = value_122 < value_127
            value_129 = value_128
            if not value_129:
                break
            try:
                value_130 = local_t2p_l140_e536a2cffc_117
                if value_130 is None:
                    raise PortableFault(1, None)
                value_131 = value_130._value if not value_130._state else value_130.get()
                value_132 = local_t2p_l142_7614050236_120
                value_133 = value_132
                if math.isnan(value_133):
                    value_133 = 0
                elif math.isinf(value_133):
                    value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                else:
                    value_133 = int(value_133)
                value_134 = int(value_133) & ((1 << 64) - 1)
                if value_134 < 0 or value_134 >= len(value_131.cells):
                    raise PortableFault(1, None)
                value_135 = value_131.cells[value_134]
                value_135 = value_135._value if not value_135._state else value_135.get()
                if value_135 is None:
                    raise PortableFault(1, None)
                value_136 = value_135._value if not value_135._state else value_135.get()
                value_137 = (value_136._fields[0].get() if value_136._addressed & (1 << 0) else value_136._fields[0])
                value_138 = local_t2p_l137_81d478ef98_63
                value_139 = value_137 == value_138
                if value_139:
                    value_140 = local_t2p_l142_7614050236_120
                    local_t2p_l141_870182163f_119 = value_140
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_141 = local_t2p_l142_7614050236_120
                value_142 = value_141 + 1.0
                local_t2p_l142_7614050236_120 = value_142
            except _Continue:
                continue
            except _Break:
                break
        value_143 = local_t2p_l130_57da4bd172_2
        value_144 = value_143 == "getPropertyValue"
        if value_144:
            value_145 = local_t2p_l140_e536a2cffc_117
            value_146 = local_t2p_l137_81d478ef98_63
            value_147 = unit_f6a110660695.fn_t2p_rt_browser_style_ts_namedValue_10027_253a800ef9(state, value_145, value_146, True)
            value_148 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_147, True)
            return value_148
        else:
            pass
        value_149 = local_t2p_l137_81d478ef98_63
        value_150 = unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b(state, value_149, True)
        if value_150:
            value_151 = local_t2p_l130_57da4bd172_2
            value_152 = value_151 == "getPropertyPriority"
            if value_152:
                value_153 = local_t2p_l140_e536a2cffc_117
                value_154 = local_t2p_l137_81d478ef98_63
                value_155 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_placement_2524___03cd137729(state, value_153, value_154, True, True)
                value_156 = value_155 != ""
                if value_156:
                    value_157 = "important"
                else:
                    value_157 = ""
                value_158 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_157, True)
                return value_158
            else:
                pass
            value_159 = local_t2p_l141_870182163f_119
            value_160 = value_159 < 0.0
            if value_160:
                value_161 = ""
            else:
                value_162 = local_t2p_l140_e536a2cffc_117
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162._value if not value_162._state else value_162.get()
                value_164 = local_t2p_l141_870182163f_119
                value_165 = value_164
                if math.isnan(value_165):
                    value_165 = 0
                elif math.isinf(value_165):
                    value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                else:
                    value_165 = int(value_165)
                value_166 = int(value_165) & ((1 << 64) - 1)
                if value_166 < 0 or value_166 >= len(value_163.cells):
                    raise PortableFault(1, None)
                value_167 = value_163.cells[value_166]
                value_167 = value_167._value if not value_167._state else value_167.get()
                if value_167 is None:
                    raise PortableFault(1, None)
                value_168 = value_167._value if not value_167._state else value_167.get()
                value_169 = (value_168._fields[1].get() if value_168._addressed & (1 << 1) else value_168._fields[1])
                value_161 = value_169
            local_t2p_l143_6d81c35155_169 = value_161
            value_171 = local_t2p_l138_ca7e7b6362_64
            value_172 = value_171 == ""
            if value_172:
                value_173 = local_t2p_l137_81d478ef98_63
                value_174 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263(state, value_173, True)
                local_t2p_l144_afba9a0f90_174 = value_174
                value_176 = _Vector([], 0)
                local_t2p_l145_0cd52f4c23_176 = _Cell(value_176)
                value_178 = local_t2p_l145_0cd52f4c23_176
                value_179 = value_178
                local_t2p_l146_e0c98ecf34_179 = value_179
                local_t2p_l147_f90dc91665_180 = 0.0
                while True:
                    value_182 = local_t2p_l147_f90dc91665_180
                    value_183 = local_t2p_l140_e536a2cffc_117
                    if value_183 is None:
                        raise PortableFault(1, None)
                    value_184 = value_183._value if not value_183._state else value_183.get()
                    value_185 = len(value_184.cells)
                    value_186 = int(value_185) & ((1 << 64) - 1)
                    value_187 = float(value_186)
                    value_188 = value_182 < value_187
                    value_189 = value_188
                    if not value_189:
                        break
                    try:
                        local_t2p_l148_6d4368a803_189 = True
                        local_t2p_l149_a3697c3e83_190 = 0.0
                        while True:
                            value_192 = local_t2p_l149_a3697c3e83_190
                            value_193 = local_t2p_l144_afba9a0f90_174
                            if value_193 is None:
                                raise PortableFault(1, None)
                            value_194 = value_193._value if not value_193._state else value_193.get()
                            value_195 = len(value_194.cells)
                            value_196 = int(value_195) & ((1 << 64) - 1)
                            value_197 = float(value_196)
                            value_198 = value_192 < value_197
                            value_199 = value_198
                            if not value_199:
                                break
                            try:
                                def value_200():
                                    nonlocal local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3, local_t2p_l133_93c8fd8dd5_10, local_t2p_l136_ae846fa7aa_56, local_t2p_l137_81d478ef98_63, local_t2p_l138_ca7e7b6362_64, local_t2p_l139_5521bc3a57_65, local_t2p_l141_870182163f_119, local_t2p_l143_6d81c35155_169, local_t2p_l147_f90dc91665_180, local_t2p_l148_6d4368a803_189, local_t2p_l149_a3697c3e83_190
                                    value_201 = local_t2p_l140_e536a2cffc_117
                                    if value_201 is None:
                                        raise PortableFault(1, None)
                                    value_202 = value_201._value if not value_201._state else value_201.get()
                                    value_203 = local_t2p_l147_f90dc91665_180
                                    value_204 = value_203
                                    if math.isnan(value_204):
                                        value_204 = 0
                                    elif math.isinf(value_204):
                                        value_204 = ((1 << 64) - 1) if value_204 > 0 else 0
                                    else:
                                        value_204 = int(value_204)
                                    value_205 = int(value_204) & ((1 << 64) - 1)
                                    if value_205 < 0 or value_205 >= len(value_202.cells):
                                        raise PortableFault(1, None)
                                    value_206 = value_202.cells[value_205]
                                    value_206 = value_206._value if not value_206._state else value_206.get()
                                    if value_206 is None:
                                        raise PortableFault(1, None)
                                    value_207 = value_206._value if not value_206._state else value_206.get()
                                    value_208 = (value_207._fields[0].get() if value_207._addressed & (1 << 0) else value_207._fields[0])
                                    value_209 = local_t2p_l144_afba9a0f90_174
                                    if value_209 is None:
                                        raise PortableFault(1, None)
                                    value_210 = value_209._value if not value_209._state else value_209.get()
                                    value_211 = local_t2p_l149_a3697c3e83_190
                                    value_212 = value_211
                                    if math.isnan(value_212):
                                        value_212 = 0
                                    elif math.isinf(value_212):
                                        value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                                    else:
                                        value_212 = int(value_212)
                                    value_213 = int(value_212) & ((1 << 64) - 1)
                                    if value_213 < 0 or value_213 >= len(value_210.cells):
                                        raise PortableFault(1, None)
                                    value_214 = value_210.cells[value_213]
                                    value_214 = value_214._value if not value_214._state else value_214.get()
                                    value_215 = value_208 == value_214
                                    if value_215:
                                        local_t2p_l148_6d4368a803_189 = False
                                    else:
                                        pass
                                value_200()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_216():
                                    nonlocal local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3, local_t2p_l133_93c8fd8dd5_10, local_t2p_l136_ae846fa7aa_56, local_t2p_l137_81d478ef98_63, local_t2p_l138_ca7e7b6362_64, local_t2p_l139_5521bc3a57_65, local_t2p_l141_870182163f_119, local_t2p_l143_6d81c35155_169, local_t2p_l147_f90dc91665_180, local_t2p_l148_6d4368a803_189, local_t2p_l149_a3697c3e83_190
                                    value_217 = local_t2p_l149_a3697c3e83_190
                                    value_218 = value_217 + 1.0
                                    local_t2p_l149_a3697c3e83_190 = value_218
                                value_216()
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_219 = local_t2p_l148_6d4368a803_189
                        if value_219:
                            value_220 = local_t2p_l146_e0c98ecf34_179
                            if value_220 is None:
                                raise PortableFault(1, None)
                            value_221 = value_220._value if not value_220._state else value_220.get()
                            value_222 = local_t2p_l140_e536a2cffc_117
                            if value_222 is None:
                                raise PortableFault(1, None)
                            value_223 = value_222._value if not value_222._state else value_222.get()
                            value_224 = local_t2p_l147_f90dc91665_180
                            value_225 = value_224
                            if math.isnan(value_225):
                                value_225 = 0
                            elif math.isinf(value_225):
                                value_225 = ((1 << 64) - 1) if value_225 > 0 else 0
                            else:
                                value_225 = int(value_225)
                            value_226 = int(value_225) & ((1 << 64) - 1)
                            if value_226 < 0 or value_226 >= len(value_223.cells):
                                raise PortableFault(1, None)
                            value_227 = value_223.cells[value_226]
                            value_227 = value_227._value if not value_227._state else value_227.get()
                            value_228 = value_221.capacity
                            try:
                                value_221.cells.append(_Cell(value_227))
                                value_229 = len(value_221.cells)
                                value_221.capacity = value_228 if value_229 <= value_228 else max(value_229, max(1, value_228 * 2))
                                if value_221.capacity != value_228:
                                    value_221.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_230 = local_t2p_l147_f90dc91665_180
                        value_231 = value_230 + 1.0
                        local_t2p_l147_f90dc91665_180 = value_231
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_232 = local_t2p_l146_e0c98ecf34_179
                if value_232 is None:
                    raise PortableFault(1, None)
                value_233 = value_232._value if not value_232._state else value_232.get()
                value_234 = len(value_233.cells)
                value_235 = int(value_234) & ((1 << 64) - 1)
                value_236 = float(value_235)
                value_237 = local_t2p_l140_e536a2cffc_117
                if value_237 is None:
                    raise PortableFault(1, None)
                value_238 = value_237._value if not value_237._state else value_237.get()
                value_239 = len(value_238.cells)
                value_240 = int(value_239) & ((1 << 64) - 1)
                value_241 = float(value_240)
                value_242 = value_236 != value_241
                if value_242:
                    value_243 = None
                    try:
                        value_245 = local_t2p_l132_5f21fb8a24_7
                        if value_245 is None:
                            raise PortableFault(1, None)
                        value_246 = value_245._value if not value_245._state else value_245.get()
                        value_244 = value_246
                    except PortableFault as value_247:
                        value_243 = value_247
                        value_244 = None
                    value_248 = local_t2p_l146_e0c98ecf34_179
                    if value_243 is not None:
                        raise value_243
                    value_244._cell(4).value = value_248
                    value_249 = local_t2p_l128_3a025aedb1_0
                    value_250 = local_t2p_l132_5f21fb8a24_7
                    value_251 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_publish_9586____05451b341a(state, value_249, value_250, True)
                else:
                    pass
            else:
                value_252 = local_t2p_l139_5521bc3a57_65
                value_253 = value_252 == ""
                value_254 = value_253
                if not value_253:
                    value_255 = local_t2p_l139_5521bc3a57_65
                    value_256 = value_255 == "important"
                    value_254 = value_256
                value_257 = value_254
                if value_254:
                    value_258 = local_t2p_l140_e536a2cffc_117
                    value_259 = local_t2p_l137_81d478ef98_63
                    value_260 = local_t2p_l138_ca7e7b6362_64
                    value_261 = local_t2p_l139_5521bc3a57_65
                    value_262 = value_261 == "important"
                    value_263 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978(state, value_258, value_259, value_260, value_262, True)
                    value_257 = value_263
                if value_257:
                    value_264 = local_t2p_l128_3a025aedb1_0
                    value_265 = local_t2p_l132_5f21fb8a24_7
                    value_266 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_publish_9586____05451b341a(state, value_264, value_265, True)
                else:
                    pass
            value_267 = local_t2p_l130_57da4bd172_2
            value_268 = value_267 == "removeProperty"
            if value_268:
                value_270 = local_t2p_l143_6d81c35155_169
                value_271 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_270, True)
                value_269 = value_271
            else:
                value_272 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_269 = value_272
            return value_269
        else:
            pass
        value_273 = local_t2p_l130_57da4bd172_2
        value_274 = value_273 == "getPropertyPriority"
        if value_274:
            value_275 = local_t2p_l141_870182163f_119
            value_276 = value_275 >= 0.0
            value_277 = value_276
            if value_276:
                value_278 = local_t2p_l140_e536a2cffc_117
                if value_278 is None:
                    raise PortableFault(1, None)
                value_279 = value_278._value if not value_278._state else value_278.get()
                value_280 = local_t2p_l141_870182163f_119
                value_281 = value_280
                if math.isnan(value_281):
                    value_281 = 0
                elif math.isinf(value_281):
                    value_281 = ((1 << 64) - 1) if value_281 > 0 else 0
                else:
                    value_281 = int(value_281)
                value_282 = int(value_281) & ((1 << 64) - 1)
                if value_282 < 0 or value_282 >= len(value_279.cells):
                    raise PortableFault(1, None)
                value_283 = value_279.cells[value_282]
                value_283 = value_283._value if not value_283._state else value_283.get()
                if value_283 is None:
                    raise PortableFault(1, None)
                value_284 = value_283._value if not value_283._state else value_283.get()
                value_285 = (value_284._fields[2].get() if value_284._addressed & (1 << 2) else value_284._fields[2])
                value_277 = value_285
            if value_277:
                value_286 = "important"
            else:
                value_286 = ""
            value_287 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_286, True)
            return value_287
        else:
            pass
        value_288 = local_t2p_l141_870182163f_119
        value_289 = value_288 < 0.0
        if value_289:
            value_290 = ""
        else:
            value_291 = local_t2p_l140_e536a2cffc_117
            if value_291 is None:
                raise PortableFault(1, None)
            value_292 = value_291._value if not value_291._state else value_291.get()
            value_293 = local_t2p_l141_870182163f_119
            value_294 = value_293
            if math.isnan(value_294):
                value_294 = 0
            elif math.isinf(value_294):
                value_294 = ((1 << 64) - 1) if value_294 > 0 else 0
            else:
                value_294 = int(value_294)
            value_295 = int(value_294) & ((1 << 64) - 1)
            if value_295 < 0 or value_295 >= len(value_292.cells):
                raise PortableFault(1, None)
            value_296 = value_292.cells[value_295]
            value_296 = value_296._value if not value_296._state else value_296.get()
            if value_296 is None:
                raise PortableFault(1, None)
            value_297 = value_296._value if not value_296._state else value_296.get()
            value_298 = (value_297._fields[1].get() if value_297._addressed & (1 << 1) else value_297._fields[1])
            value_290 = value_298
        local_t2p_l150_e87f8ce08f_298 = value_290
        value_300 = local_t2p_l138_ca7e7b6362_64
        value_301 = value_300 == ""
        if value_301:
            value_302 = local_t2p_l141_870182163f_119
            value_303 = value_302 >= 0.0
            if value_303:
                value_304 = _Vector([], 0)
                local_t2p_l151_9fc4f6207a_304 = _Cell(value_304)
                value_306 = local_t2p_l151_9fc4f6207a_304
                value_307 = value_306
                local_t2p_l152_3241db987f_307 = value_307
                local_t2p_l153_32630c5be0_308 = 0.0
                while True:
                    value_310 = local_t2p_l153_32630c5be0_308
                    value_311 = local_t2p_l140_e536a2cffc_117
                    if value_311 is None:
                        raise PortableFault(1, None)
                    value_312 = value_311._value if not value_311._state else value_311.get()
                    value_313 = len(value_312.cells)
                    value_314 = int(value_313) & ((1 << 64) - 1)
                    value_315 = float(value_314)
                    value_316 = value_310 < value_315
                    value_317 = value_316
                    if not value_317:
                        break
                    try:
                        value_318 = local_t2p_l153_32630c5be0_308
                        value_319 = local_t2p_l141_870182163f_119
                        value_320 = value_318 != value_319
                        if value_320:
                            value_321 = local_t2p_l152_3241db987f_307
                            if value_321 is None:
                                raise PortableFault(1, None)
                            value_322 = value_321._value if not value_321._state else value_321.get()
                            value_323 = local_t2p_l140_e536a2cffc_117
                            if value_323 is None:
                                raise PortableFault(1, None)
                            value_324 = value_323._value if not value_323._state else value_323.get()
                            value_325 = local_t2p_l153_32630c5be0_308
                            value_326 = value_325
                            if math.isnan(value_326):
                                value_326 = 0
                            elif math.isinf(value_326):
                                value_326 = ((1 << 64) - 1) if value_326 > 0 else 0
                            else:
                                value_326 = int(value_326)
                            value_327 = int(value_326) & ((1 << 64) - 1)
                            if value_327 < 0 or value_327 >= len(value_324.cells):
                                raise PortableFault(1, None)
                            value_328 = value_324.cells[value_327]
                            value_328 = value_328._value if not value_328._state else value_328.get()
                            value_329 = value_322.capacity
                            try:
                                value_322.cells.append(_Cell(value_328))
                                value_330 = len(value_322.cells)
                                value_322.capacity = value_329 if value_330 <= value_329 else max(value_330, max(1, value_329 * 2))
                                if value_322.capacity != value_329:
                                    value_322.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_331 = local_t2p_l153_32630c5be0_308
                        value_332 = value_331 + 1.0
                        local_t2p_l153_32630c5be0_308 = value_332
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_333 = None
                try:
                    value_335 = local_t2p_l132_5f21fb8a24_7
                    if value_335 is None:
                        raise PortableFault(1, None)
                    value_336 = value_335._value if not value_335._state else value_335.get()
                    value_334 = value_336
                except PortableFault as value_337:
                    value_333 = value_337
                    value_334 = None
                value_338 = local_t2p_l152_3241db987f_307
                if value_333 is not None:
                    raise value_333
                value_334._cell(4).value = value_338
            else:
                pass
        else:
            value_339 = local_t2p_l139_5521bc3a57_65
            value_340 = value_339 != ""
            value_341 = value_340
            if value_340:
                value_342 = local_t2p_l139_5521bc3a57_65
                value_343 = value_342 != "important"
                value_341 = value_343
            if value_341:
                value_344 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                return value_344
            else:
                pass
            value_345 = local_t2p_l137_81d478ef98_63
            value_346 = local_t2p_l138_ca7e7b6362_64
            value_347 = unit_2287a2607fec.fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491(state, value_345, value_346, True)
            local_t2p_l138_ca7e7b6362_64 = value_347
            value_348 = local_t2p_l138_ca7e7b6362_64
            value_349 = value_348 == ""
            if value_349:
                value_350 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                return value_350
            else:
                pass
            value_351 = local_t2p_l137_81d478ef98_63
            value_352 = local_t2p_l138_ca7e7b6362_64
            value_353 = local_t2p_l139_5521bc3a57_65
            value_354 = value_353 == "important"
            value_355 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_Declaration_1647_ecb98acd84(value_351, value_352, value_354)
            local_t2p_l154_d6377fcd0c_355 = _Cell(value_355)
            value_357 = local_t2p_l154_d6377fcd0c_355
            value_358 = value_357
            local_t2p_l155_a896252f35_358 = value_358
            value_360 = local_t2p_l141_870182163f_119
            value_361 = value_360 < 0.0
            if value_361:
                value_362 = local_t2p_l140_e536a2cffc_117
                if value_362 is None:
                    raise PortableFault(1, None)
                value_363 = value_362._value if not value_362._state else value_362.get()
                value_364 = local_t2p_l155_a896252f35_358
                value_365 = value_363.capacity
                try:
                    value_363.cells.append(_Cell(value_364))
                    value_366 = len(value_363.cells)
                    value_363.capacity = value_365 if value_366 <= value_365 else max(value_366, max(1, value_365 * 2))
                    if value_363.capacity != value_365:
                        value_363.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            else:
                value_367 = None
                try:
                    value_369 = local_t2p_l140_e536a2cffc_117
                    if value_369 is None:
                        raise PortableFault(1, None)
                    value_370 = value_369._value if not value_369._state else value_369.get()
                    value_368 = value_370
                except PortableFault as value_371:
                    value_367 = value_371
                    value_368 = None
                value_372 = local_t2p_l141_870182163f_119
                value_373 = value_372
                if math.isnan(value_373):
                    value_373 = 0
                elif math.isinf(value_373):
                    value_373 = ((1 << 64) - 1) if value_373 > 0 else 0
                else:
                    value_373 = int(value_373)
                value_374 = int(value_373) & ((1 << 64) - 1)
                value_375 = local_t2p_l155_a896252f35_358
                if value_367 is not None:
                    raise value_367
                if value_374 < 0 or value_374 >= len(value_368.cells):
                    raise PortableFault(1, None)
                value_368.cells[value_374].value = value_375
        value_376 = local_t2p_l138_ca7e7b6362_64
        value_377 = value_376 != ""
        value_378 = value_377
        if not value_377:
            value_379 = local_t2p_l141_870182163f_119
            value_380 = value_379 >= 0.0
            value_378 = value_380
        if value_378:
            value_381 = local_t2p_l128_3a025aedb1_0
            value_382 = local_t2p_l132_5f21fb8a24_7
            value_383 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_publish_9586____05451b341a(state, value_381, value_382, True)
        else:
            pass
        value_384 = local_t2p_l130_57da4bd172_2
        value_385 = value_384 == "removeProperty"
        if value_385:
            value_387 = local_t2p_l150_e87f8ce08f_298
            value_388 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_387, True)
            value_386 = value_388
        else:
            value_389 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_386 = value_389
        return value_386
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478 = False
def fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478(state, local_t2p_l312_ab6f8b126c_0, local_t2p_l313_f74b5ddcdd_1, local_t2p_l314_1c638b37ab_2, local_t2p_l315_124c45f2b1_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478"
    if not _by_value:
        local_t2p_l312_ab6f8b126c_0 = local_t2p_l312_ab6f8b126c_0._value if not local_t2p_l312_ab6f8b126c_0._state else local_t2p_l312_ab6f8b126c_0.get()
        local_t2p_l313_f74b5ddcdd_1 = local_t2p_l313_f74b5ddcdd_1._value if not local_t2p_l313_f74b5ddcdd_1._state else local_t2p_l313_f74b5ddcdd_1.get()
        local_t2p_l314_1c638b37ab_2 = local_t2p_l314_1c638b37ab_2._value if not local_t2p_l314_1c638b37ab_2._state else local_t2p_l314_1c638b37ab_2.get()
        local_t2p_l315_124c45f2b1_3 = local_t2p_l315_124c45f2b1_3._value if not local_t2p_l315_124c45f2b1_3._state else local_t2p_l315_124c45f2b1_3.get()
    global _linked_fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478, unit_1b75432f32d2, unit_42e4f92d4c43, unit_71732140551d, unit_b1718dedae56, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478 = True
    try:
        value_5 = local_t2p_l312_ab6f8b126c_0
        value_6 = local_t2p_l314_1c638b37ab_2
        value_7 = local_t2p_l312_ab6f8b126c_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l313_f74b5ddcdd_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l315_124c45f2b1_3
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_13(value_15, value_17, value_19)
            return _Function(unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02, invoke, clone, state._function_code(unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02), (state, capture0, capture1, capture2,))
        value_20 = value_13(value_8, value_10, value_12)
        value_21 = unit_71732140551d.fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742(state, value_5, value_6, value_20, True)
        value_22 = local_t2p_l312_ab6f8b126c_0
        value_23 = local_t2p_l313_f74b5ddcdd_1
        value_24 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_22, value_23, "style", True)
        local_t2p_l316_152145f1e3_24 = value_24
        value_26 = local_t2p_l316_152145f1e3_24
        value_27 = value_26.tag
        value_28 = value_27 == 4
        if value_28:
            value_29 = local_t2p_l315_124c45f2b1_3
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = local_t2p_l316_152145f1e3_24
            if value_31.tag != 4:
                raise PortableFault(1, None)
            value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
            value_33 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885(state, value_32, False, True)
            value_34 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("", 1073741824.0, value_33)
            local_t2p_l317_421895d534_34 = _Cell(value_34)
            value_36 = local_t2p_l317_421895d534_34
            value_37 = value_36
            value_38 = value_30.capacity
            try:
                value_30.cells.append(_Cell(value_37))
                value_39 = len(value_30.cells)
                value_30.capacity = value_38 if value_39 <= value_38 else max(value_39, max(1, value_38 * 2))
                if value_30.capacity != value_38:
                    value_30.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c = False
def fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c(state, local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1, local_t2p_l361_5f6d7b4964_2, local_t2p_l362_879b73cb89_3, local_t2p_l363_609a962c3d_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c"
    if not _by_value:
        local_t2p_l359_4d42653e51_0 = local_t2p_l359_4d42653e51_0._value if not local_t2p_l359_4d42653e51_0._state else local_t2p_l359_4d42653e51_0.get()
        local_t2p_l360_0fb3d2e78f_1 = local_t2p_l360_0fb3d2e78f_1._value if not local_t2p_l360_0fb3d2e78f_1._state else local_t2p_l360_0fb3d2e78f_1.get()
        local_t2p_l361_5f6d7b4964_2 = local_t2p_l361_5f6d7b4964_2._value if not local_t2p_l361_5f6d7b4964_2._state else local_t2p_l361_5f6d7b4964_2.get()
        local_t2p_l362_879b73cb89_3 = local_t2p_l362_879b73cb89_3._value if not local_t2p_l362_879b73cb89_3._state else local_t2p_l362_879b73cb89_3.get()
        local_t2p_l363_609a962c3d_4 = local_t2p_l363_609a962c3d_4._value if not local_t2p_l363_609a962c3d_4._state else local_t2p_l363_609a962c3d_4.get()
    global _linked_fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c, unit_42e4f92d4c43, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c = True
    try:
        value_6 = local_t2p_l360_0fb3d2e78f_1
        local_t2p_l364_986e6144f4_6 = value_6
        while True:
            value_8 = local_t2p_l364_986e6144f4_6
            value_9 = value_8 > 0.0
            value_10 = value_9
            if not value_10:
                break
            try:
                value_11 = local_t2p_l359_4d42653e51_0
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                value_14 = local_t2p_l364_986e6144f4_6
                value_15 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_13, value_14, True)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                local_t2p_l364_986e6144f4_6 = value_17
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
        value_18 = local_t2p_l364_986e6144f4_6
        value_19 = value_18 < 0.0
        if value_19:
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l360_0fb3d2e78f_1
        local_t2p_l365_dc11485d25_21 = value_21
        value_23 = local_t2p_l359_4d42653e51_0
        value_24 = local_t2p_l360_0fb3d2e78f_1
        value_25 = local_t2p_l361_5f6d7b4964_2
        value_26 = local_t2p_l362_879b73cb89_3
        value_27 = local_t2p_l363_609a962c3d_4
        value_28 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e(state, value_23, value_24, value_25, value_26, value_27, True)
        local_t2p_l366_a68c10f84e_28 = value_28
        value_30 = local_t2p_l362_879b73cb89_3
        value_31 = value_30 == "visibility"
        if value_31:
            while True:
                value_32 = local_t2p_l366_a68c10f84e_28
                value_33 = value_32 == ""
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l366_a68c10f84e_28
                    value_36 = value_35 == "inherit"
                    value_34 = value_36
                value_37 = value_34
                if not value_34:
                    value_38 = local_t2p_l366_a68c10f84e_28
                    value_39 = value_38 == "unset"
                    value_37 = value_39
                value_40 = value_37
                if not value_40:
                    break
                try:
                    value_41 = local_t2p_l359_4d42653e51_0
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41._value if not value_41._state else value_41.get()
                    value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                    value_44 = local_t2p_l365_dc11485d25_21
                    value_45 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_43, value_44, True)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_47 = (value_46._fields[5].get() if value_46._addressed & (1 << 5) else value_46._fields[5])
                    local_t2p_l365_dc11485d25_21 = value_47
                    value_48 = local_t2p_l365_dc11485d25_21
                    value_49 = value_48 <= 0.0
                    if value_49:
                        value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "visible", True)
                        return value_50
                    else:
                        pass
                    value_51 = local_t2p_l359_4d42653e51_0
                    value_52 = local_t2p_l365_dc11485d25_21
                    value_53 = local_t2p_l361_5f6d7b4964_2
                    value_54 = local_t2p_l362_879b73cb89_3
                    value_55 = local_t2p_l363_609a962c3d_4
                    value_56 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e(state, value_51, value_52, value_53, value_54, value_55, True)
                    local_t2p_l366_a68c10f84e_28 = value_56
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
            value_57 = local_t2p_l366_a68c10f84e_28
            value_58 = value_57 == "initial"
            if value_58:
                value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "visible", True)
                return value_59
            else:
                pass
            value_60 = local_t2p_l366_a68c10f84e_28
            value_61 = value_60 == "visible"
            value_62 = value_61
            if not value_61:
                value_63 = local_t2p_l366_a68c10f84e_28
                value_64 = value_63 == "hidden"
                value_62 = value_64
            value_65 = value_62
            if not value_62:
                value_66 = local_t2p_l366_a68c10f84e_28
                value_67 = value_66 == "collapse"
                value_65 = value_67
            if value_65:
                value_68 = local_t2p_l366_a68c10f84e_28
                value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_68, True)
                return value_69
            else:
                pass
            value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: unresolved computed visibility", True)
            return value_70
        else:
            pass
        value_71 = local_t2p_l366_a68c10f84e_28
        value_72 = value_71 == ""
        value_73 = value_72
        if not value_72:
            value_74 = local_t2p_l366_a68c10f84e_28
            value_75 = value_74 == "auto"
            value_73 = value_75
        value_76 = value_73
        if not value_73:
            value_77 = local_t2p_l366_a68c10f84e_28
            value_78 = value_77 == "initial"
            value_76 = value_78
        value_79 = value_76
        if not value_76:
            value_80 = local_t2p_l366_a68c10f84e_28
            value_81 = value_80 == "unset"
            value_79 = value_81
        if value_79:
            value_82 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "auto", True)
            return value_82
        else:
            pass
        value_83 = local_t2p_l366_a68c10f84e_28
        value_84 = value_83 == "0"
        if value_84:
            value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "0px", True)
            return value_85
        else:
            pass
        value_86 = local_t2p_l366_a68c10f84e_28
        value_87 = value_86.encode('utf-16-le')
        def value_88(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_89 = value_88(value_87)
        local_t2p_l367_14d9630820_89 = _Cell(value_89)
        value_91 = local_t2p_l367_14d9630820_89
        value_92 = value_91
        local_t2p_l368_362cc58a57_92 = value_92
        value_94 = local_t2p_l368_362cc58a57_92
        if value_94 is None:
            raise PortableFault(1, None)
        value_95 = value_94._value if not value_94._state else value_94.get()
        value_96 = len(value_95.cells)
        value_97 = int(value_96) & ((1 << 64) - 1)
        value_98 = float(value_97)
        value_99 = value_98 > 0.0
        value_100 = value_99
        if value_99:
            value_101 = local_t2p_l368_362cc58a57_92
            if value_101 is None:
                raise PortableFault(1, None)
            value_102 = value_101._value if not value_101._state else value_101.get()
            value_103 = local_t2p_l368_362cc58a57_92
            if value_103 is None:
                raise PortableFault(1, None)
            value_104 = value_103._value if not value_103._state else value_103.get()
            value_105 = len(value_104.cells)
            value_106 = int(value_105) & ((1 << 64) - 1)
            value_107 = float(value_106)
            value_108 = value_107 - 1.0
            value_109 = value_108
            if math.isnan(value_109):
                value_109 = 0
            elif math.isinf(value_109):
                value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
            else:
                value_109 = int(value_109)
            value_110 = int(value_109) & ((1 << 64) - 1)
            if value_110 < 0 or value_110 >= len(value_102.cells):
                raise PortableFault(1, None)
            value_111 = value_102.cells[value_110]
            value_111 = value_111._value if not value_111._state else value_111.get()
            value_112 = value_111 == 37.0
            value_100 = value_112
        value_113 = value_100
        if not value_100:
            value_114 = local_t2p_l368_362cc58a57_92
            if value_114 is None:
                raise PortableFault(1, None)
            value_115 = value_114._value if not value_114._state else value_114.get()
            value_116 = len(value_115.cells)
            value_117 = int(value_116) & ((1 << 64) - 1)
            value_118 = float(value_117)
            value_119 = value_118 > 2.0
            value_120 = value_119
            if value_119:
                value_121 = local_t2p_l368_362cc58a57_92
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121._value if not value_121._state else value_121.get()
                value_123 = local_t2p_l368_362cc58a57_92
                if value_123 is None:
                    raise PortableFault(1, None)
                value_124 = value_123._value if not value_123._state else value_123.get()
                value_125 = len(value_124.cells)
                value_126 = int(value_125) & ((1 << 64) - 1)
                value_127 = float(value_126)
                value_128 = value_127 - 2.0
                value_129 = value_128
                if math.isnan(value_129):
                    value_129 = 0
                elif math.isinf(value_129):
                    value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                else:
                    value_129 = int(value_129)
                value_130 = int(value_129) & ((1 << 64) - 1)
                if value_130 < 0 or value_130 >= len(value_122.cells):
                    raise PortableFault(1, None)
                value_131 = value_122.cells[value_130]
                value_131 = value_131._value if not value_131._state else value_131.get()
                value_132 = value_131 == 112.0
                value_120 = value_132
            value_133 = value_120
            if value_120:
                value_134 = local_t2p_l368_362cc58a57_92
                if value_134 is None:
                    raise PortableFault(1, None)
                value_135 = value_134._value if not value_134._state else value_134.get()
                value_136 = local_t2p_l368_362cc58a57_92
                if value_136 is None:
                    raise PortableFault(1, None)
                value_137 = value_136._value if not value_136._state else value_136.get()
                value_138 = len(value_137.cells)
                value_139 = int(value_138) & ((1 << 64) - 1)
                value_140 = float(value_139)
                value_141 = value_140 - 1.0
                value_142 = value_141
                if math.isnan(value_142):
                    value_142 = 0
                elif math.isinf(value_142):
                    value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                else:
                    value_142 = int(value_142)
                value_143 = int(value_142) & ((1 << 64) - 1)
                if value_143 < 0 or value_143 >= len(value_135.cells):
                    raise PortableFault(1, None)
                value_144 = value_135.cells[value_143]
                value_144 = value_144._value if not value_144._state else value_144.get()
                value_145 = value_144 == 120.0
                value_133 = value_145
            value_113 = value_133
        if value_113:
            value_146 = local_t2p_l366_a68c10f84e_28
            value_147 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_146, True)
            return value_147
        else:
            pass
        value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: relative scroll padding requires a resolved CSS length", True)
        return value_148
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe = False
def fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe(state, local_t2p_l438_aa2616c465_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe"
    if not _by_value:
        local_t2p_l438_aa2616c465_0 = local_t2p_l438_aa2616c465_0._value if not local_t2p_l438_aa2616c465_0._state else local_t2p_l438_aa2616c465_0.get()
    global _linked_fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe, unit_73e301235121, unit_8bbb157562b1, unit_b1718dedae56, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe = True
    try:
        value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf(state, 512.0, True)
        local_t2p_l439_3c123da189_2 = value_2
        value_4 = _Vector([], 0)
        local_t2p_l440_8d797c0d3a_4 = _Cell(value_4)
        value_6 = local_t2p_l440_8d797c0d3a_4
        value_7 = value_6
        local_t2p_l441_8510a59661_7 = value_7
        value_9 = _Vector([], 0)
        local_t2p_l442_981916214f_9 = _Cell(value_9)
        value_11 = local_t2p_l442_981916214f_9
        value_12 = value_11
        local_t2p_l443_7cdff1acde_12 = value_12
        local_t2p_l444_0c7325cf67_13 = 0.0
        local_t2p_l445_8af2c7bced_14 = 0.0
        while True:
            value_16 = local_t2p_l445_8af2c7bced_14
            value_17 = local_t2p_l438_aa2616c465_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_16 < value_21
            value_23 = value_22
            if not value_23:
                break
            try:
                local_t2p_l446_a340583acc_23 = 0.0
                while True:
                    value_25 = local_t2p_l446_a340583acc_23
                    value_26 = local_t2p_l438_aa2616c465_0
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = local_t2p_l445_8af2c7bced_14
                    value_29 = value_28
                    if math.isnan(value_29):
                        value_29 = 0
                    elif math.isinf(value_29):
                        value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                    else:
                        value_29 = int(value_29)
                    value_30 = int(value_29) & ((1 << 64) - 1)
                    if value_30 < 0 or value_30 >= len(value_27.cells):
                        raise PortableFault(1, None)
                    value_31 = value_27.cells[value_30]
                    value_31 = value_31._value if not value_31._state else value_31.get()
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = len(value_34.cells)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    value_37 = float(value_36)
                    value_38 = value_25 < value_37
                    value_39 = value_38
                    if not value_39:
                        break
                    try:
                        value_40 = local_t2p_l438_aa2616c465_0
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40._value if not value_40._state else value_40.get()
                        value_42 = local_t2p_l445_8af2c7bced_14
                        value_43 = value_42
                        if math.isnan(value_43):
                            value_43 = 0
                        elif math.isinf(value_43):
                            value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                        else:
                            value_43 = int(value_43)
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        if value_44 < 0 or value_44 >= len(value_41.cells):
                            raise PortableFault(1, None)
                        value_45 = value_41.cells[value_44]
                        value_45 = value_45._value if not value_45._state else value_45.get()
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45._value if not value_45._state else value_45.get()
                        value_47 = (value_46._fields[2].get() if value_46._addressed & (1 << 2) else value_46._fields[2])
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47._value if not value_47._state else value_47.get()
                        value_49 = local_t2p_l446_a340583acc_23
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
                        value_52 = value_48.cells[value_51]
                        value_52 = value_52._value if not value_52._state else value_52.get()
                        local_t2p_l447_55e12650b7_52 = value_52
                        local_t2p_l448_5962b1b3fa_53 = 0.0
                        while True:
                            value_55 = local_t2p_l448_5962b1b3fa_53
                            value_56 = local_t2p_l447_55e12650b7_52
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56._value if not value_56._state else value_56.get()
                            value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                            if value_58 is None:
                                raise PortableFault(1, None)
                            value_59 = value_58._value if not value_58._state else value_58.get()
                            value_60 = len(value_59.cells)
                            value_61 = int(value_60) & ((1 << 64) - 1)
                            value_62 = float(value_61)
                            value_63 = value_55 < value_62
                            value_64 = value_63
                            if not value_64:
                                break
                            try:
                                def value_65():
                                    nonlocal local_t2p_l438_aa2616c465_0, local_t2p_l444_0c7325cf67_13, local_t2p_l445_8af2c7bced_14, local_t2p_l446_a340583acc_23, local_t2p_l448_5962b1b3fa_53
                                    value_66 = local_t2p_l447_55e12650b7_52
                                    if value_66 is None:
                                        raise PortableFault(1, None)
                                    value_67 = value_66._value if not value_66._state else value_66.get()
                                    value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68._value if not value_68._state else value_68.get()
                                    value_70 = local_t2p_l448_5962b1b3fa_53
                                    value_71 = value_70
                                    if math.isnan(value_71):
                                        value_71 = 0
                                    elif math.isinf(value_71):
                                        value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                    else:
                                        value_71 = int(value_71)
                                    value_72 = int(value_71) & ((1 << 64) - 1)
                                    if value_72 < 0 or value_72 >= len(value_69.cells):
                                        raise PortableFault(1, None)
                                    value_73 = value_69.cells[value_72]
                                    value_73 = value_73._value if not value_73._state else value_73.get()
                                    local_t2p_l449_a4336b834a_73 = value_73
                                    value_75 = local_t2p_l449_a4336b834a_73
                                    value_76 = value_75 == "::-webkit-scrollbar"
                                    if value_76:
                                        value_77 = local_t2p_l447_55e12650b7_52
                                        if value_77 is None:
                                            raise PortableFault(1, None)
                                        value_78 = value_77._value if not value_77._state else value_77.get()
                                        value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                                        if value_79 is None:
                                            raise PortableFault(1, None)
                                        value_80 = value_79._value if not value_79._state else value_79.get()
                                        value_81 = local_t2p_l448_5962b1b3fa_53
                                        value_82 = value_81
                                        if math.isnan(value_82):
                                            value_82 = 0
                                        elif math.isinf(value_82):
                                            value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                        else:
                                            value_82 = int(value_82)
                                        value_83 = int(value_82) & ((1 << 64) - 1)
                                        if value_83 < 0 or value_83 >= len(value_80.cells):
                                            raise PortableFault(1, None)
                                        value_84 = value_80.cells[value_83]
                                        value_84 = value_84._value if not value_84._state else value_84.get()
                                        value_85 = value_84.encode('utf-16-le')
                                        def value_86(raw):
                                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                        value_87 = value_86(value_85)
                                        local_t2p_l450_ac16e4845a_87 = _Cell(value_87)
                                        value_89 = local_t2p_l450_ac16e4845a_87
                                        value_90 = value_89
                                        local_t2p_l451_be64301109_90 = value_90
                                        value_92 = local_t2p_l451_be64301109_90
                                        if value_92 is None:
                                            raise PortableFault(1, None)
                                        value_93 = value_92._value if not value_92._state else value_92.get()
                                        value_94 = len(value_93.cells)
                                        value_95 = int(value_94) & ((1 << 64) - 1)
                                        value_96 = float(value_95)
                                        value_97 = value_96 == 19.0
                                        if value_97:
                                            value_98 = "*"
                                        else:
                                            value_99 = local_t2p_l451_be64301109_90
                                            if value_99 is None:
                                                raise PortableFault(1, None)
                                            value_100 = value_99._value if not value_99._state else value_99.get()
                                            value_101 = 0.0
                                            if math.isnan(value_101):
                                                value_101 = 0
                                            elif math.isinf(value_101):
                                                value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                                            else:
                                                value_101 = int(value_101)
                                            value_102 = int(value_101) & ((1 << 64) - 1)
                                            value_103 = local_t2p_l451_be64301109_90
                                            if value_103 is None:
                                                raise PortableFault(1, None)
                                            value_104 = value_103._value if not value_103._state else value_103.get()
                                            value_105 = len(value_104.cells)
                                            value_106 = int(value_105) & ((1 << 64) - 1)
                                            value_107 = float(value_106)
                                            value_108 = value_107 - 19.0
                                            value_109 = value_108
                                            if math.isnan(value_109):
                                                value_109 = 0
                                            elif math.isinf(value_109):
                                                value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                                            else:
                                                value_109 = int(value_109)
                                            value_110 = int(value_109) & ((1 << 64) - 1)
                                            if value_102 < 0 or value_110 < value_102 or value_110 > len(value_100.cells):
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_111 = bytearray()
                                            for value_112 in range(value_102, value_110):
                                                value_113 = value_100.cells[value_112]
                                                value_113 = value_113._value if not value_113._state else value_113.get()
                                                if not (0 <= value_113 <= 65535) or int(value_113) != value_113:
                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                value_114 = int(value_113)
                                                value_111.append(value_114 & 255)
                                                value_111.append(value_114 >> 8)
                                            try:
                                                value_115 = value_111.decode('utf-16-le')
                                            except UnicodeDecodeError:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_98 = value_115
                                        local_t2p_l452_bb5b1c697e_115 = value_98
                                        value_117 = local_t2p_l443_7cdff1acde_12
                                        if value_117 is None:
                                            raise PortableFault(1, None)
                                        value_118 = value_117._value if not value_117._state else value_117.get()
                                        value_119 = local_t2p_l452_bb5b1c697e_115
                                        value_120 = local_t2p_l447_55e12650b7_52
                                        value_121 = local_t2p_l444_0c7325cf67_13
                                        value_122 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_IndexedSelector__c0ee4e6d52(value_119, value_120, value_121)
                                        local_t2p_l453_89415d9cf4_122 = _Cell(value_122)
                                        value_124 = local_t2p_l453_89415d9cf4_122
                                        value_125 = value_124
                                        value_126 = value_118.capacity
                                        try:
                                            value_118.cells.append(_Cell(value_125))
                                            value_127 = len(value_118.cells)
                                            value_118.capacity = value_126 if value_127 <= value_126 else max(value_127, max(1, value_126 * 2))
                                            if value_118.capacity != value_126:
                                                value_118.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                        raise _Continue()
                                    else:
                                        pass
                                    value_128 = local_t2p_l449_a4336b834a_73
                                    value_129 = value_128 == ""
                                    if value_129:
                                        raise _Continue()
                                    else:
                                        pass
                                    value_130 = local_t2p_l439_3c123da189_2
                                    value_131 = local_t2p_l449_a4336b834a_73
                                    value_132 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_130, value_131, True)
                                    local_t2p_l454_5c168e2a85_132 = value_132
                                    value_134 = local_t2p_l454_5c168e2a85_132
                                    value_135 = value_134 < 0.0
                                    if value_135:
                                        value_136 = local_t2p_l441_8510a59661_7
                                        if value_136 is None:
                                            raise PortableFault(1, None)
                                        value_137 = value_136._value if not value_136._state else value_136.get()
                                        value_138 = len(value_137.cells)
                                        value_139 = int(value_138) & ((1 << 64) - 1)
                                        value_140 = float(value_139)
                                        local_t2p_l454_5c168e2a85_132 = value_140
                                        value_141 = local_t2p_l439_3c123da189_2
                                        value_142 = local_t2p_l449_a4336b834a_73
                                        value_143 = unit_73e301235121.fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, value_141, value_142, True)
                                        value_144 = local_t2p_l441_8510a59661_7
                                        if value_144 is None:
                                            raise PortableFault(1, None)
                                        value_145 = value_144._value if not value_144._state else value_144.get()
                                        value_146 = _Vector([], 0)
                                        local_t2p_l455_0676711305_146 = _Cell(value_146)
                                        value_148 = local_t2p_l455_0676711305_146
                                        value_149 = value_148
                                        value_150 = value_145.capacity
                                        try:
                                            value_145.cells.append(_Cell(value_149))
                                            value_151 = len(value_145.cells)
                                            value_145.capacity = value_150 if value_151 <= value_150 else max(value_151, max(1, value_150 * 2))
                                            if value_145.capacity != value_150:
                                                value_145.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    else:
                                        pass
                                    value_152 = local_t2p_l441_8510a59661_7
                                    if value_152 is None:
                                        raise PortableFault(1, None)
                                    value_153 = value_152._value if not value_152._state else value_152.get()
                                    value_154 = local_t2p_l454_5c168e2a85_132
                                    value_155 = value_154
                                    if math.isnan(value_155):
                                        value_155 = 0
                                    elif math.isinf(value_155):
                                        value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                                    else:
                                        value_155 = int(value_155)
                                    value_156 = int(value_155) & ((1 << 64) - 1)
                                    if value_156 < 0 or value_156 >= len(value_153.cells):
                                        raise PortableFault(1, None)
                                    value_157 = value_153.cells[value_156]
                                    value_157 = value_157._value if not value_157._state else value_157.get()
                                    if value_157 is None:
                                        raise PortableFault(1, None)
                                    value_158 = value_157._value if not value_157._state else value_157.get()
                                    value_159 = local_t2p_l447_55e12650b7_52
                                    if value_159 is None:
                                        raise PortableFault(1, None)
                                    value_160 = value_159._value if not value_159._state else value_159.get()
                                    value_161 = (value_160._fields[0].get() if value_160._addressed & (1 << 0) else value_160._fields[0])
                                    if value_161 is None:
                                        raise PortableFault(1, None)
                                    value_162 = value_161._value if not value_161._state else value_161.get()
                                    value_163 = local_t2p_l448_5962b1b3fa_53
                                    value_164 = value_163
                                    if math.isnan(value_164):
                                        value_164 = 0
                                    elif math.isinf(value_164):
                                        value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                                    else:
                                        value_164 = int(value_164)
                                    value_165 = int(value_164) & ((1 << 64) - 1)
                                    if value_165 < 0 or value_165 >= len(value_162.cells):
                                        raise PortableFault(1, None)
                                    value_166 = value_162.cells[value_165]
                                    value_166 = value_166._value if not value_166._state else value_166.get()
                                    value_167 = local_t2p_l447_55e12650b7_52
                                    value_168 = local_t2p_l444_0c7325cf67_13
                                    value_169 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_IndexedSelector__c0ee4e6d52(value_166, value_167, value_168)
                                    local_t2p_l456_b9221b7e47_169 = _Cell(value_169)
                                    value_171 = local_t2p_l456_b9221b7e47_169
                                    value_172 = value_171
                                    value_173 = value_158.capacity
                                    try:
                                        value_158.cells.append(_Cell(value_172))
                                        value_174 = len(value_158.cells)
                                        value_158.capacity = value_173 if value_174 <= value_173 else max(value_174, max(1, value_173 * 2))
                                        if value_158.capacity != value_173:
                                            value_158.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                value_65()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_175():
                                    nonlocal local_t2p_l438_aa2616c465_0, local_t2p_l444_0c7325cf67_13, local_t2p_l445_8af2c7bced_14, local_t2p_l446_a340583acc_23, local_t2p_l448_5962b1b3fa_53
                                    value_176 = local_t2p_l448_5962b1b3fa_53
                                    value_177 = value_176 + 1.0
                                    local_t2p_l448_5962b1b3fa_53 = value_177
                                value_175()
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_178 = local_t2p_l444_0c7325cf67_13
                        value_179 = value_178 + 1.0
                        local_t2p_l444_0c7325cf67_13 = value_179
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_180 = local_t2p_l446_a340583acc_23
                        value_181 = value_180 + 1.0
                        local_t2p_l446_a340583acc_23 = value_181
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_182 = local_t2p_l445_8af2c7bced_14
                value_183 = value_182 + 1.0
                local_t2p_l445_8af2c7bced_14 = value_183
            except _Continue:
                continue
            except _Break:
                break
        value_184 = local_t2p_l439_3c123da189_2
        value_185 = local_t2p_l441_8510a59661_7
        value_186 = local_t2p_l443_7cdff1acde_12
        value_187 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SheetIndex_46342_e9dfdea090(value_184, value_185, value_186)
        local_t2p_l457_5c93c63624_187 = _Cell(value_187)
        value_189 = local_t2p_l457_5c93c63624_187
        value_190 = value_189
        return value_190
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674 = False
def fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674(state, local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674"
    if not _by_value:
        local_t2p_l473_c953517ffb_0 = local_t2p_l473_c953517ffb_0._value if not local_t2p_l473_c953517ffb_0._state else local_t2p_l473_c953517ffb_0.get()
        local_t2p_l474_1c07885d0b_1 = local_t2p_l474_1c07885d0b_1._value if not local_t2p_l474_1c07885d0b_1._state else local_t2p_l474_1c07885d0b_1.get()
        local_t2p_l475_7e914a0058_2 = local_t2p_l475_7e914a0058_2._value if not local_t2p_l475_7e914a0058_2._state else local_t2p_l475_7e914a0058_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674, unit_1b75432f32d2, unit_b1718dedae56, unit_bc6bfd611a40, unit_ca9d0aa8d6b4, unit_ec3a391ded23
    if not _linked_fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        _linked_fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674 = True
    try:
        value_4 = local_t2p_l473_c953517ffb_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = local_t2p_l474_1c07885d0b_1
        value_9 = value_8
        if math.isnan(value_9):
            value_9 = 0
        elif math.isinf(value_9):
            value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
        else:
            value_9 = int(value_9)
        value_10 = int(value_9) & ((1 << 64) - 1)
        if value_10 < 0 or value_10 >= len(value_7.cells):
            raise PortableFault(1, None)
        value_11 = value_7.cells[value_10]
        value_11 = value_11._value if not value_11._state else value_11.get()
        local_t2p_l476_ffeb3cef7b_11 = value_11
        value_13 = _Vector([], 0)
        local_t2p_l477_c38470c0d3_13 = _Cell(value_13)
        value_15 = local_t2p_l477_c38470c0d3_13
        value_16 = value_15
        local_t2p_l478_ae37251f97_16 = value_16
        value_18 = _Vector([], 0)
        local_t2p_l479_05409d6a8c_18 = _Cell(value_18)
        value_20 = local_t2p_l479_05409d6a8c_18
        value_21 = value_20
        local_t2p_l480_3616a0eccc_21 = value_21
        value_23 = local_t2p_l474_1c07885d0b_1
        local_t2p_l481_b96326ab50_23 = value_23
        while True:
            value_25 = local_t2p_l481_b96326ab50_23
            value_26 = value_25 > 0.0
            value_27 = value_26
            if not value_27:
                break
            try:
                value_28 = local_t2p_l473_c953517ffb_0
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = local_t2p_l481_b96326ab50_23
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
                value_35 = value_31.cells[value_34]
                value_35 = value_35._value if not value_35._state else value_35.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
                local_t2p_l481_b96326ab50_23 = value_37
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
        value_38 = local_t2p_l473_c953517ffb_0
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l474_1c07885d0b_1
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l475_7e914a0058_2
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l478_ae37251f97_16
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l480_3616a0eccc_21
        value_47 = _Cell(value_46)
        def value_48(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_49 = capture0._value if not capture0._state else capture0.get()
                value_50 = _Cell(value_49)
                value_51 = capture1._value if not capture1._state else capture1.get()
                value_52 = _Cell(value_51)
                value_53 = capture2._value if not capture2._state else capture2.get()
                value_54 = _Cell(value_53)
                value_55 = capture3._value if not capture3._state else capture3.get()
                value_56 = _Cell(value_55)
                value_57 = capture4._value if not capture4._state else capture4.get()
                value_58 = _Cell(value_57)
                return value_48(value_50, value_52, value_54, value_56, value_58)
            return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294), (state, capture0, capture1, capture2, capture3, capture4,))
        value_59 = value_48(value_39, value_41, value_43, value_45, value_47)
        local_t2p_l482_951451dd01_59 = value_59
        value_61 = local_t2p_l481_b96326ab50_23
        value_62 = value_61 == 0.0
        if value_62:
            value_63 = local_t2p_l482_951451dd01_59
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63.invoke("*")
            value_65 = local_t2p_l482_951451dd01_59
            value_66 = local_t2p_l476_ffeb3cef7b_11
            if value_66 is None:
                raise PortableFault(1, None)
            value_67 = value_66._value if not value_66._state else value_66.get()
            value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
            if value_65 is None:
                raise PortableFault(1, None)
            value_69 = value_65.invoke(value_68)
            value_70 = local_t2p_l476_ffeb3cef7b_11
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = (value_71._fields[5].get() if value_71._addressed & (1 << 5) else value_71._fields[5])
            value_73 = value_72 == 0.0
            if value_73:
                value_74 = local_t2p_l482_951451dd01_59
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.invoke(":root")
            else:
                pass
            local_t2p_l483_22f2ebc3d5_75 = 0.0
            while True:
                value_77 = local_t2p_l483_22f2ebc3d5_75
                value_78 = local_t2p_l476_ffeb3cef7b_11
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = (value_79._fields[8].get() if value_79._addressed & (1 << 8) else value_79._fields[8])
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80._value if not value_80._state else value_80.get()
                value_82 = len(value_81.cells)
                value_83 = int(value_82) & ((1 << 64) - 1)
                value_84 = float(value_83)
                value_85 = value_77 < value_84
                value_86 = value_85
                if not value_86:
                    break
                try:
                    value_87 = local_t2p_l476_ffeb3cef7b_11
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87._value if not value_87._state else value_87.get()
                    value_89 = (value_88._fields[8].get() if value_88._addressed & (1 << 8) else value_88._fields[8])
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89._value if not value_89._state else value_89.get()
                    value_91 = local_t2p_l483_22f2ebc3d5_75
                    value_92 = value_91
                    if math.isnan(value_92):
                        value_92 = 0
                    elif math.isinf(value_92):
                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                    else:
                        value_92 = int(value_92)
                    value_93 = int(value_92) & ((1 << 64) - 1)
                    if value_93 < 0 or value_93 >= len(value_90.cells):
                        raise PortableFault(1, None)
                    value_94 = value_90.cells[value_93]
                    value_94 = value_94._value if not value_94._state else value_94.get()
                    local_t2p_l484_6f79ce13b2_94 = value_94
                    value_96 = local_t2p_l482_951451dd01_59
                    value_97 = local_t2p_l484_6f79ce13b2_94
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97._value if not value_97._state else value_97.get()
                    value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                    value_100 = "[" + value_99
                    if value_96 is None:
                        raise PortableFault(1, None)
                    value_101 = value_96.invoke(value_100)
                    value_102 = local_t2p_l484_6f79ce13b2_94
                    if value_102 is None:
                        raise PortableFault(1, None)
                    value_103 = value_102._value if not value_102._state else value_102.get()
                    value_104 = (value_103._fields[0].get() if value_103._addressed & (1 << 0) else value_103._fields[0])
                    value_105 = value_104 == "id"
                    if value_105:
                        value_106 = local_t2p_l482_951451dd01_59
                        value_107 = local_t2p_l484_6f79ce13b2_94
                        if value_107 is None:
                            raise PortableFault(1, None)
                        value_108 = value_107._value if not value_107._state else value_107.get()
                        value_109 = (value_108._fields[1].get() if value_108._addressed & (1 << 1) else value_108._fields[1])
                        value_110 = "#" + value_109
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_111 = value_106.invoke(value_110)
                    else:
                        pass
                    value_112 = local_t2p_l484_6f79ce13b2_94
                    if value_112 is None:
                        raise PortableFault(1, None)
                    value_113 = value_112._value if not value_112._state else value_112.get()
                    value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
                    value_115 = value_114 == "class"
                    if value_115:
                        value_116 = local_t2p_l484_6f79ce13b2_94
                        if value_116 is None:
                            raise PortableFault(1, None)
                        value_117 = value_116._value if not value_116._state else value_116.get()
                        value_118 = (value_117._fields[1].get() if value_117._addressed & (1 << 1) else value_117._fields[1])
                        value_119 = value_118.encode('utf-16-le')
                        def value_120(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_121 = value_120(value_119)
                        local_t2p_l485_5c45851d91_121 = _Cell(value_121)
                        value_123 = local_t2p_l485_5c45851d91_121
                        value_124 = value_123
                        local_t2p_l486_cac44bebe9_124 = value_124
                        local_t2p_l487_b0a398fc1c_125 = 0.0
                        local_t2p_l488_78b76163f2_126 = 0.0
                        while True:
                            value_128 = local_t2p_l488_78b76163f2_126
                            value_129 = local_t2p_l486_cac44bebe9_124
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129._value if not value_129._state else value_129.get()
                            value_131 = len(value_130.cells)
                            value_132 = int(value_131) & ((1 << 64) - 1)
                            value_133 = float(value_132)
                            value_134 = value_128 <= value_133
                            value_135 = value_134
                            if not value_135:
                                break
                            try:
                                def value_136():
                                    nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l481_b96326ab50_23, local_t2p_l483_22f2ebc3d5_75, local_t2p_l487_b0a398fc1c_125, local_t2p_l488_78b76163f2_126
                                    value_137 = local_t2p_l488_78b76163f2_126
                                    value_138 = local_t2p_l486_cac44bebe9_124
                                    if value_138 is None:
                                        raise PortableFault(1, None)
                                    value_139 = value_138._value if not value_138._state else value_138.get()
                                    value_140 = len(value_139.cells)
                                    value_141 = int(value_140) & ((1 << 64) - 1)
                                    value_142 = float(value_141)
                                    value_143 = value_137 == value_142
                                    value_144 = value_143
                                    if not value_143:
                                        value_145 = local_t2p_l486_cac44bebe9_124
                                        if value_145 is None:
                                            raise PortableFault(1, None)
                                        value_146 = value_145._value if not value_145._state else value_145.get()
                                        value_147 = local_t2p_l488_78b76163f2_126
                                        value_148 = value_147
                                        if math.isnan(value_148):
                                            value_148 = 0
                                        elif math.isinf(value_148):
                                            value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                                        else:
                                            value_148 = int(value_148)
                                        value_149 = int(value_148) & ((1 << 64) - 1)
                                        if value_149 < 0 or value_149 >= len(value_146.cells):
                                            raise PortableFault(1, None)
                                        value_150 = value_146.cells[value_149]
                                        value_150 = value_150._value if not value_150._state else value_150.get()
                                        value_151 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_150, True)
                                        value_144 = value_151
                                    if value_144:
                                        value_152 = local_t2p_l487_b0a398fc1c_125
                                        value_153 = local_t2p_l488_78b76163f2_126
                                        value_154 = value_152 < value_153
                                        if value_154:
                                            value_155 = local_t2p_l482_951451dd01_59
                                            value_156 = local_t2p_l486_cac44bebe9_124
                                            if value_156 is None:
                                                raise PortableFault(1, None)
                                            value_157 = value_156._value if not value_156._state else value_156.get()
                                            value_158 = local_t2p_l487_b0a398fc1c_125
                                            value_159 = value_158
                                            if math.isnan(value_159):
                                                value_159 = 0
                                            elif math.isinf(value_159):
                                                value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                                            else:
                                                value_159 = int(value_159)
                                            value_160 = int(value_159) & ((1 << 64) - 1)
                                            value_161 = local_t2p_l488_78b76163f2_126
                                            value_162 = value_161
                                            if math.isnan(value_162):
                                                value_162 = 0
                                            elif math.isinf(value_162):
                                                value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                                            else:
                                                value_162 = int(value_162)
                                            value_163 = int(value_162) & ((1 << 64) - 1)
                                            if value_160 < 0 or value_163 < value_160 or value_163 > len(value_157.cells):
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_164 = bytearray()
                                            for value_165 in range(value_160, value_163):
                                                value_166 = value_157.cells[value_165]
                                                value_166 = value_166._value if not value_166._state else value_166.get()
                                                if not (0 <= value_166 <= 65535) or int(value_166) != value_166:
                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                value_167 = int(value_166)
                                                value_164.append(value_167 & 255)
                                                value_164.append(value_167 >> 8)
                                            try:
                                                value_168 = value_164.decode('utf-16-le')
                                            except UnicodeDecodeError:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_169 = "." + value_168
                                            if value_155 is None:
                                                raise PortableFault(1, None)
                                            value_170 = value_155.invoke(value_169)
                                        else:
                                            pass
                                        value_171 = local_t2p_l488_78b76163f2_126
                                        value_172 = value_171 + 1.0
                                        local_t2p_l487_b0a398fc1c_125 = value_172
                                    else:
                                        pass
                                value_136()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_173():
                                    nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l481_b96326ab50_23, local_t2p_l483_22f2ebc3d5_75, local_t2p_l487_b0a398fc1c_125, local_t2p_l488_78b76163f2_126
                                    value_174 = local_t2p_l488_78b76163f2_126
                                    value_175 = value_174 + 1.0
                                    local_t2p_l488_78b76163f2_126 = value_175
                                value_173()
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
                    value_176 = local_t2p_l483_22f2ebc3d5_75
                    value_177 = value_176 + 1.0
                    local_t2p_l483_22f2ebc3d5_75 = value_177
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_178 = local_t2p_l473_c953517ffb_0
        value_179 = local_t2p_l474_1c07885d0b_1
        value_180 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_178, value_179, "style", True)
        local_t2p_l489_42336b02b8_180 = value_180
        value_182 = local_t2p_l489_42336b02b8_180
        value_183 = value_182.tag
        value_184 = value_183 == 4
        if value_184:
            value_185 = local_t2p_l478_ae37251f97_16
            if value_185 is None:
                raise PortableFault(1, None)
            value_186 = value_185._value if not value_185._state else value_185.get()
            value_187 = local_t2p_l489_42336b02b8_180
            if value_187.tag != 4:
                raise PortableFault(1, None)
            value_188 = (value_187._payload[0] if type(value_187._payload) is tuple else value_187._payload[0].get())
            value_189 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885(state, value_188, True, True)
            value_190 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("", 1073741824.0, value_189)
            local_t2p_l490_58e23165ad_190 = _Cell(value_190)
            value_192 = local_t2p_l490_58e23165ad_190
            value_193 = value_192
            value_194 = value_186.capacity
            try:
                value_186.cells.append(_Cell(value_193))
                value_195 = len(value_186.cells)
                value_186.capacity = value_194 if value_195 <= value_194 else max(value_195, max(1, value_194 * 2))
                if value_186.capacity != value_194:
                    value_186.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_196 = local_t2p_l481_b96326ab50_23
        value_197 = value_196 == 0.0
        value_198 = value_197
        if value_197:
            value_199 = local_t2p_l475_7e914a0058_2
            if value_199 is None:
                raise PortableFault(1, None)
            value_200 = value_199._value if not value_199._state else value_199.get()
            value_201 = (value_200._fields[2].get() if value_200._addressed & (1 << 2) else value_200._fields[2])
            if value_201 is None:
                raise PortableFault(1, None)
            value_202 = value_201._value if not value_201._state else value_201.get()
            value_203 = len(value_202.cells)
            value_204 = int(value_203) & ((1 << 64) - 1)
            value_205 = float(value_204)
            value_206 = value_205 > 0.0
            value_198 = value_206
        if value_198:
            value_207 = local_t2p_l473_c953517ffb_0
            value_208 = local_t2p_l474_1c07885d0b_1
            value_209 = local_t2p_l475_7e914a0058_2
            if value_209 is None:
                raise PortableFault(1, None)
            value_210 = value_209._value if not value_209._state else value_209.get()
            value_211 = (value_210._fields[2].get() if value_210._addressed & (1 << 2) else value_210._fields[2])
            value_212 = local_t2p_l478_ae37251f97_16
            value_213 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d(state, value_207, value_208, value_211, value_212, True)
        else:
            pass
        value_214 = local_t2p_l478_ae37251f97_16
        return value_214
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294(state, local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1, local_t2p_l709_b1faa52625_2, local_t2p_l710_4392852b6a_3, local_t2p_l711_e6ca9a797e_4, local_t2p_l712_bf83713cf2_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294"
    if not _by_value:
        local_t2p_l707_808941561b_0 = local_t2p_l707_808941561b_0._value if not local_t2p_l707_808941561b_0._state else local_t2p_l707_808941561b_0.get()
        local_t2p_l708_5e30f2c0b4_1 = local_t2p_l708_5e30f2c0b4_1._value if not local_t2p_l708_5e30f2c0b4_1._state else local_t2p_l708_5e30f2c0b4_1.get()
        local_t2p_l709_b1faa52625_2 = local_t2p_l709_b1faa52625_2._value if not local_t2p_l709_b1faa52625_2._state else local_t2p_l709_b1faa52625_2.get()
        local_t2p_l710_4392852b6a_3 = local_t2p_l710_4392852b6a_3._value if not local_t2p_l710_4392852b6a_3._state else local_t2p_l710_4392852b6a_3.get()
        local_t2p_l711_e6ca9a797e_4 = local_t2p_l711_e6ca9a797e_4._value if not local_t2p_l711_e6ca9a797e_4._state else local_t2p_l711_e6ca9a797e_4.get()
        local_t2p_l712_bf83713cf2_5 = local_t2p_l712_bf83713cf2_5._value if not local_t2p_l712_bf83713cf2_5._state else local_t2p_l712_bf83713cf2_5.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294, unit_1b75432f32d2, unit_71732140551d, unit_b1718dedae56, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294 = True
    try:
        value_7 = local_t2p_l709_b1faa52625_2
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l712_bf83713cf2_5
        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_9, value_10, True)
        local_t2p_l713_5ca124dbfe_11 = value_11
        value_13 = local_t2p_l713_5ca124dbfe_11
        value_14 = value_13 < 0.0
        if value_14:
            return None
        else:
            pass
        value_15 = local_t2p_l709_b1faa52625_2
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = local_t2p_l713_5ca124dbfe_11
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
        local_t2p_l714_8cfc59fefb_22 = value_22
        local_t2p_l715_cfe8407563_23 = 0.0
        while True:
            value_25 = local_t2p_l715_cfe8407563_23
            value_26 = local_t2p_l714_8cfc59fefb_22
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = len(value_27.cells)
            value_29 = int(value_28) & ((1 << 64) - 1)
            value_30 = float(value_29)
            value_31 = value_25 < value_30
            value_32 = value_31
            if not value_32:
                break
            try:
                value_33 = local_t2p_l714_8cfc59fefb_22
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = local_t2p_l715_cfe8407563_23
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
                local_t2p_l716_627dc18c6e_38 = value_38
                value_40 = local_t2p_l707_808941561b_0
                value_41 = local_t2p_l708_5e30f2c0b4_1
                value_42 = local_t2p_l716_627dc18c6e_38
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                value_45 = unit_71732140551d.fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, value_40, value_41, value_44, True)
                local_t2p_l717_52e2ccf3b4_45 = value_45
                value_47 = local_t2p_l717_52e2ccf3b4_45
                value_48 = value_47 < 0.0
                if value_48:
                    raise _Continue()
                else:
                    pass
                value_49 = local_t2p_l711_e6ca9a797e_4
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = len(value_50.cells)
                value_52 = int(value_51) & ((1 << 64) - 1)
                value_53 = float(value_52)
                local_t2p_l718_7619bdef54_53 = value_53
                while True:
                    value_55 = local_t2p_l718_7619bdef54_53
                    value_56 = value_55 > 0.0
                    value_57 = value_56
                    if value_56:
                        value_58 = local_t2p_l711_e6ca9a797e_4
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58._value if not value_58._state else value_58.get()
                        value_60 = local_t2p_l718_7619bdef54_53
                        value_61 = value_60 - 1.0
                        value_62 = value_61
                        if math.isnan(value_62):
                            value_62 = 0
                        elif math.isinf(value_62):
                            value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                        else:
                            value_62 = int(value_62)
                        value_63 = int(value_62) & ((1 << 64) - 1)
                        if value_63 < 0 or value_63 >= len(value_59.cells):
                            raise PortableFault(1, None)
                        value_64 = value_59.cells[value_63]
                        value_64 = value_64._value if not value_64._state else value_64.get()
                        value_65 = local_t2p_l716_627dc18c6e_38
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65._value if not value_65._state else value_65.get()
                        value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
                        value_68 = value_64 > value_67
                        value_57 = value_68
                    value_69 = value_57
                    if not value_69:
                        break
                    try:
                        value_70 = local_t2p_l718_7619bdef54_53
                        value_71 = value_70 - 1.0
                        local_t2p_l718_7619bdef54_53 = value_71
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
                value_72 = local_t2p_l718_7619bdef54_53
                value_73 = value_72 > 0.0
                value_74 = value_73
                if value_73:
                    value_75 = local_t2p_l711_e6ca9a797e_4
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75._value if not value_75._state else value_75.get()
                    value_77 = local_t2p_l718_7619bdef54_53
                    value_78 = value_77 - 1.0
                    value_79 = value_78
                    if math.isnan(value_79):
                        value_79 = 0
                    elif math.isinf(value_79):
                        value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                    else:
                        value_79 = int(value_79)
                    value_80 = int(value_79) & ((1 << 64) - 1)
                    if value_80 < 0 or value_80 >= len(value_76.cells):
                        raise PortableFault(1, None)
                    value_81 = value_76.cells[value_80]
                    value_81 = value_81._value if not value_81._state else value_81.get()
                    value_82 = local_t2p_l716_627dc18c6e_38
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82._value if not value_82._state else value_82.get()
                    value_84 = (value_83._fields[2].get() if value_83._addressed & (1 << 2) else value_83._fields[2])
                    value_85 = value_81 == value_84
                    value_74 = value_85
                if value_74:
                    value_86 = local_t2p_l717_52e2ccf3b4_45
                    value_87 = local_t2p_l710_4392852b6a_3
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87._value if not value_87._state else value_87.get()
                    value_89 = local_t2p_l718_7619bdef54_53
                    value_90 = value_89 - 1.0
                    value_91 = value_90
                    if math.isnan(value_91):
                        value_91 = 0
                    elif math.isinf(value_91):
                        value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                    else:
                        value_91 = int(value_91)
                    value_92 = int(value_91) & ((1 << 64) - 1)
                    if value_92 < 0 or value_92 >= len(value_88.cells):
                        raise PortableFault(1, None)
                    value_93 = value_88.cells[value_92]
                    value_93 = value_93._value if not value_93._state else value_93.get()
                    if value_93 is None:
                        raise PortableFault(1, None)
                    value_94 = value_93._value if not value_93._state else value_93.get()
                    value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                    value_96 = value_86 > value_95
                    if value_96:
                        value_97 = None
                        try:
                            value_99 = local_t2p_l710_4392852b6a_3
                            if value_99 is None:
                                raise PortableFault(1, None)
                            value_100 = value_99._value if not value_99._state else value_99.get()
                            value_101 = local_t2p_l718_7619bdef54_53
                            value_102 = value_101 - 1.0
                            value_103 = value_102
                            if math.isnan(value_103):
                                value_103 = 0
                            elif math.isinf(value_103):
                                value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                            else:
                                value_103 = int(value_103)
                            value_104 = int(value_103) & ((1 << 64) - 1)
                            if value_104 < 0 or value_104 >= len(value_100.cells):
                                raise PortableFault(1, None)
                            value_105 = value_100.cells[value_104]
                            value_105 = value_105._value if not value_105._state else value_105.get()
                            if value_105 is None:
                                raise PortableFault(1, None)
                            value_106 = value_105._value if not value_105._state else value_105.get()
                            value_98 = value_106
                        except PortableFault as value_107:
                            value_97 = value_107
                            value_98 = None
                        value_108 = local_t2p_l717_52e2ccf3b4_45
                        if value_97 is not None:
                            raise value_97
                        value_98._cell(1).value = value_108
                    else:
                        pass
                    raise _Continue()
                else:
                    pass
                value_109 = local_t2p_l716_627dc18c6e_38
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109._value if not value_109._state else value_109.get()
                value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
                local_t2p_l719_923b901014_111 = value_111
                value_113 = local_t2p_l719_923b901014_111
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113._value if not value_113._state else value_113.get()
                value_115 = (value_114._fields[3].get() if value_114._addressed & (1 << 3) else value_114._fields[3])
                value_116 = not (value_115)
                if value_116:
                    value_117 = None
                    try:
                        value_119 = local_t2p_l719_923b901014_111
                        if value_119 is None:
                            raise PortableFault(1, None)
                        value_120 = value_119._value if not value_119._state else value_119.get()
                        value_118 = value_120
                    except PortableFault as value_121:
                        value_117 = value_121
                        value_118 = None
                    value_122 = local_t2p_l719_923b901014_111
                    if value_122 is None:
                        raise PortableFault(1, None)
                    value_123 = value_122._value if not value_122._state else value_122.get()
                    value_124 = (value_123._fields[2].get() if value_123._addressed & (1 << 2) else value_123._fields[2])
                    value_125 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885(state, value_124, True, True)
                    if value_117 is not None:
                        raise value_117
                    value_118._cell(4).value = value_125
                    value_126 = None
                    try:
                        value_128 = local_t2p_l719_923b901014_111
                        if value_128 is None:
                            raise PortableFault(1, None)
                        value_129 = value_128._value if not value_128._state else value_128.get()
                        value_127 = value_129
                    except PortableFault as value_130:
                        value_126 = value_130
                        value_127 = None
                    if value_126 is not None:
                        raise value_126
                    value_127._cell(3).value = True
                else:
                    pass
                value_131 = local_t2p_l717_52e2ccf3b4_45
                value_132 = local_t2p_l719_923b901014_111
                if value_132 is None:
                    raise PortableFault(1, None)
                value_133 = value_132._value if not value_132._state else value_132.get()
                value_134 = (value_133._fields[4].get() if value_133._addressed & (1 << 4) else value_133._fields[4])
                value_135 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("", value_131, value_134)
                local_t2p_l720_5eb1284116_135 = _Cell(value_135)
                value_137 = local_t2p_l720_5eb1284116_135
                value_138 = value_137
                local_t2p_l721_7cc20d5e03_138 = value_138
                value_140 = local_t2p_l711_e6ca9a797e_4
                if value_140 is None:
                    raise PortableFault(1, None)
                value_141 = value_140._value if not value_140._state else value_140.get()
                value_142 = local_t2p_l716_627dc18c6e_38
                if value_142 is None:
                    raise PortableFault(1, None)
                value_143 = value_142._value if not value_142._state else value_142.get()
                value_144 = (value_143._fields[2].get() if value_143._addressed & (1 << 2) else value_143._fields[2])
                value_145 = value_141.capacity
                try:
                    value_141.cells.append(_Cell(value_144))
                    value_146 = len(value_141.cells)
                    value_141.capacity = value_145 if value_146 <= value_145 else max(value_146, max(1, value_145 * 2))
                    if value_141.capacity != value_145:
                        value_141.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_147 = local_t2p_l710_4392852b6a_3
                if value_147 is None:
                    raise PortableFault(1, None)
                value_148 = value_147._value if not value_147._state else value_147.get()
                value_149 = local_t2p_l721_7cc20d5e03_138
                value_150 = value_148.capacity
                try:
                    value_148.cells.append(_Cell(value_149))
                    value_151 = len(value_148.cells)
                    value_148.capacity = value_150 if value_151 <= value_150 else max(value_151, max(1, value_150 * 2))
                    if value_148.capacity != value_150:
                        value_148.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_152 = local_t2p_l711_e6ca9a797e_4
                if value_152 is None:
                    raise PortableFault(1, None)
                value_153 = value_152._value if not value_152._state else value_152.get()
                value_154 = len(value_153.cells)
                value_155 = int(value_154) & ((1 << 64) - 1)
                value_156 = float(value_155)
                value_157 = value_156 - 1.0
                local_t2p_l722_eadf510c11_157 = value_157
                while True:
                    value_159 = local_t2p_l722_eadf510c11_157
                    value_160 = local_t2p_l718_7619bdef54_53
                    value_161 = value_159 > value_160
                    value_162 = value_161
                    if not value_162:
                        break
                    try:
                        value_163 = None
                        try:
                            value_165 = local_t2p_l711_e6ca9a797e_4
                            if value_165 is None:
                                raise PortableFault(1, None)
                            value_166 = value_165._value if not value_165._state else value_165.get()
                            value_164 = value_166
                        except PortableFault as value_167:
                            value_163 = value_167
                            value_164 = None
                        value_168 = local_t2p_l722_eadf510c11_157
                        value_169 = value_168
                        if math.isnan(value_169):
                            value_169 = 0
                        elif math.isinf(value_169):
                            value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                        else:
                            value_169 = int(value_169)
                        value_170 = int(value_169) & ((1 << 64) - 1)
                        value_171 = local_t2p_l711_e6ca9a797e_4
                        if value_171 is None:
                            raise PortableFault(1, None)
                        value_172 = value_171._value if not value_171._state else value_171.get()
                        value_173 = local_t2p_l722_eadf510c11_157
                        value_174 = value_173 - 1.0
                        value_175 = value_174
                        if math.isnan(value_175):
                            value_175 = 0
                        elif math.isinf(value_175):
                            value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
                        else:
                            value_175 = int(value_175)
                        value_176 = int(value_175) & ((1 << 64) - 1)
                        if value_176 < 0 or value_176 >= len(value_172.cells):
                            raise PortableFault(1, None)
                        value_177 = value_172.cells[value_176]
                        value_177 = value_177._value if not value_177._state else value_177.get()
                        if value_163 is not None:
                            raise value_163
                        if value_170 < 0 or value_170 >= len(value_164.cells):
                            raise PortableFault(1, None)
                        value_164.cells[value_170].value = value_177
                        value_178 = None
                        try:
                            value_180 = local_t2p_l710_4392852b6a_3
                            if value_180 is None:
                                raise PortableFault(1, None)
                            value_181 = value_180._value if not value_180._state else value_180.get()
                            value_179 = value_181
                        except PortableFault as value_182:
                            value_178 = value_182
                            value_179 = None
                        value_183 = local_t2p_l722_eadf510c11_157
                        value_184 = value_183
                        if math.isnan(value_184):
                            value_184 = 0
                        elif math.isinf(value_184):
                            value_184 = ((1 << 64) - 1) if value_184 > 0 else 0
                        else:
                            value_184 = int(value_184)
                        value_185 = int(value_184) & ((1 << 64) - 1)
                        value_186 = local_t2p_l710_4392852b6a_3
                        if value_186 is None:
                            raise PortableFault(1, None)
                        value_187 = value_186._value if not value_186._state else value_186.get()
                        value_188 = local_t2p_l722_eadf510c11_157
                        value_189 = value_188 - 1.0
                        value_190 = value_189
                        if math.isnan(value_190):
                            value_190 = 0
                        elif math.isinf(value_190):
                            value_190 = ((1 << 64) - 1) if value_190 > 0 else 0
                        else:
                            value_190 = int(value_190)
                        value_191 = int(value_190) & ((1 << 64) - 1)
                        if value_191 < 0 or value_191 >= len(value_187.cells):
                            raise PortableFault(1, None)
                        value_192 = value_187.cells[value_191]
                        value_192 = value_192._value if not value_192._state else value_192.get()
                        if value_178 is not None:
                            raise value_178
                        if value_185 < 0 or value_185 >= len(value_179.cells):
                            raise PortableFault(1, None)
                        value_179.cells[value_185].value = value_192
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_193 = local_t2p_l722_eadf510c11_157
                        value_194 = value_193 - 1.0
                        local_t2p_l722_eadf510c11_157 = value_194
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_195 = None
                try:
                    value_197 = local_t2p_l711_e6ca9a797e_4
                    if value_197 is None:
                        raise PortableFault(1, None)
                    value_198 = value_197._value if not value_197._state else value_197.get()
                    value_196 = value_198
                except PortableFault as value_199:
                    value_195 = value_199
                    value_196 = None
                value_200 = local_t2p_l718_7619bdef54_53
                value_201 = value_200
                if math.isnan(value_201):
                    value_201 = 0
                elif math.isinf(value_201):
                    value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                else:
                    value_201 = int(value_201)
                value_202 = int(value_201) & ((1 << 64) - 1)
                value_203 = local_t2p_l716_627dc18c6e_38
                if value_203 is None:
                    raise PortableFault(1, None)
                value_204 = value_203._value if not value_203._state else value_203.get()
                value_205 = (value_204._fields[2].get() if value_204._addressed & (1 << 2) else value_204._fields[2])
                if value_195 is not None:
                    raise value_195
                if value_202 < 0 or value_202 >= len(value_196.cells):
                    raise PortableFault(1, None)
                value_196.cells[value_202].value = value_205
                value_206 = None
                try:
                    value_208 = local_t2p_l710_4392852b6a_3
                    if value_208 is None:
                        raise PortableFault(1, None)
                    value_209 = value_208._value if not value_208._state else value_208.get()
                    value_207 = value_209
                except PortableFault as value_210:
                    value_206 = value_210
                    value_207 = None
                value_211 = local_t2p_l718_7619bdef54_53
                value_212 = value_211
                if math.isnan(value_212):
                    value_212 = 0
                elif math.isinf(value_212):
                    value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                else:
                    value_212 = int(value_212)
                value_213 = int(value_212) & ((1 << 64) - 1)
                value_214 = local_t2p_l721_7cc20d5e03_138
                if value_206 is not None:
                    raise value_206
                if value_213 < 0 or value_213 >= len(value_207.cells):
                    raise PortableFault(1, None)
                value_207.cells[value_213].value = value_214
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_215 = local_t2p_l715_cfe8407563_23
                value_216 = value_215 + 1.0
                local_t2p_l715_cfe8407563_23 = value_216
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value
