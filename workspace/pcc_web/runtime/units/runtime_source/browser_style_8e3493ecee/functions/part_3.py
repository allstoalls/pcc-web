# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca = False
def fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca(state, local_t2p_l243_ca8ea9adc4_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca"
    if not _by_value:
        local_t2p_l243_ca8ea9adc4_0 = local_t2p_l243_ca8ea9adc4_0._value if not local_t2p_l243_ca8ea9adc4_0._state else local_t2p_l243_ca8ea9adc4_0.get()
    global _linked_fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca, unit_42e4f92d4c43, unit_c5fed1039dd5, unit_ca9d0aa8d6b4, unit_eb829ee37b31, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca = True
    try:
        value_2 = local_t2p_l243_ca8ea9adc4_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l244_a1c0e986e2_5 = _Cell(value_5)
        value_7 = local_t2p_l244_a1c0e986e2_5
        value_8 = value_7
        local_t2p_l245_2dbae27358_8 = value_8
        value_10 = local_t2p_l245_2dbae27358_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 < 13.0
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l245_2dbae27358_8
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = 0.0
            if math.isnan(value_19):
                value_19 = 0
            elif math.isinf(value_19):
                value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
            else:
                value_19 = int(value_19)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = 9.0
            if math.isnan(value_21):
                value_21 = 0
            elif math.isinf(value_21):
                value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
            else:
                value_21 = int(value_21)
            value_22 = int(value_21) & ((1 << 64) - 1)
            if value_20 < 0 or value_22 < value_20 or value_22 > len(value_18.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_23 = bytearray()
            for value_24 in range(value_20, value_22):
                value_25 = value_18.cells[value_24]
                value_25 = value_25._value if not value_25._state else value_25.get()
                if not (0 <= value_25 <= 65535) or int(value_25) != value_25:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_26 = int(value_25)
                value_23.append(value_26 & 255)
                value_23.append(value_26 >> 8)
            try:
                value_27 = value_23.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_28 = value_27 != "@supports"
            value_16 = value_28
        value_29 = value_16
        if not value_16:
            value_30 = local_t2p_l245_2dbae27358_8
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = local_t2p_l245_2dbae27358_8
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = len(value_33.cells)
            value_35 = int(value_34) & ((1 << 64) - 1)
            value_36 = float(value_35)
            value_37 = value_36 - 1.0
            value_38 = value_37
            if math.isnan(value_38):
                value_38 = 0
            elif math.isinf(value_38):
                value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
            else:
                value_38 = int(value_38)
            value_39 = int(value_38) & ((1 << 64) - 1)
            if value_39 < 0 or value_39 >= len(value_31.cells):
                raise PortableFault(1, None)
            value_40 = value_31.cells[value_39]
            value_40 = value_40._value if not value_40._state else value_40.get()
            value_41 = value_40 != 41.0
            value_29 = value_41
        if value_29:
            return False
        else:
            pass
        local_t2p_l246_0cb76d6b74_41 = 9.0
        while True:
            value_43 = local_t2p_l246_0cb76d6b74_41
            value_44 = local_t2p_l245_2dbae27358_8
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = len(value_45.cells)
            value_47 = int(value_46) & ((1 << 64) - 1)
            value_48 = float(value_47)
            value_49 = value_43 < value_48
            value_50 = value_49
            if value_49:
                value_51 = local_t2p_l245_2dbae27358_8
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = local_t2p_l246_0cb76d6b74_41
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
                value_57 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_56, True)
                value_50 = value_57
            value_58 = value_50
            if not value_58:
                break
            try:
                value_59 = local_t2p_l246_0cb76d6b74_41
                value_60 = value_59 + 1.0
                local_t2p_l246_0cb76d6b74_41 = value_60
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
        value_61 = local_t2p_l245_2dbae27358_8
        if value_61 is None:
            raise PortableFault(1, None)
        value_62 = value_61._value if not value_61._state else value_61.get()
        value_63 = local_t2p_l246_0cb76d6b74_41
        value_64 = value_63
        if math.isnan(value_64):
            value_64 = 0
        elif math.isinf(value_64):
            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
        else:
            value_64 = int(value_64)
        value_65 = int(value_64) & ((1 << 64) - 1)
        if value_65 < 0 or value_65 >= len(value_62.cells):
            raise PortableFault(1, None)
        value_66 = value_62.cells[value_65]
        value_66 = value_66._value if not value_66._state else value_66.get()
        value_67 = value_66 != 40.0
        if value_67:
            return False
        else:
            pass
        value_68 = local_t2p_l246_0cb76d6b74_41
        value_69 = value_68 + 1.0
        local_t2p_l247_8ba40fafca_69 = value_69
        while True:
            value_71 = local_t2p_l247_8ba40fafca_69
            value_72 = local_t2p_l245_2dbae27358_8
            if value_72 is None:
                raise PortableFault(1, None)
            value_73 = value_72._value if not value_72._state else value_72.get()
            value_74 = len(value_73.cells)
            value_75 = int(value_74) & ((1 << 64) - 1)
            value_76 = float(value_75)
            value_77 = value_71 < value_76
            value_78 = value_77
            if value_77:
                value_79 = local_t2p_l245_2dbae27358_8
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = local_t2p_l247_8ba40fafca_69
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
                value_85 = value_84 != 58.0
                value_78 = value_85
            value_86 = value_78
            if not value_86:
                break
            try:
                value_87 = local_t2p_l247_8ba40fafca_69
                value_88 = value_87 + 1.0
                local_t2p_l247_8ba40fafca_69 = value_88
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
        value_89 = local_t2p_l247_8ba40fafca_69
        value_90 = local_t2p_l245_2dbae27358_8
        if value_90 is None:
            raise PortableFault(1, None)
        value_91 = value_90._value if not value_90._state else value_90.get()
        value_92 = len(value_91.cells)
        value_93 = int(value_92) & ((1 << 64) - 1)
        value_94 = float(value_93)
        value_95 = value_89 == value_94
        value_96 = value_95
        if not value_95:
            value_97 = local_t2p_l245_2dbae27358_8
            value_98 = local_t2p_l246_0cb76d6b74_41
            value_99 = value_98 + 1.0
            value_100 = local_t2p_l247_8ba40fafca_69
            value_101 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_97, value_99, value_100, True)
            value_102 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_101, True)
            value_103 = value_102 != "corner-shape"
            value_96 = value_103
        if value_96:
            return False
        else:
            pass
        value_104 = local_t2p_l245_2dbae27358_8
        value_105 = local_t2p_l247_8ba40fafca_69
        value_106 = value_105 + 1.0
        value_107 = local_t2p_l245_2dbae27358_8
        if value_107 is None:
            raise PortableFault(1, None)
        value_108 = value_107._value if not value_107._state else value_107.get()
        value_109 = len(value_108.cells)
        value_110 = int(value_109) & ((1 << 64) - 1)
        value_111 = float(value_110)
        value_112 = value_111 - 1.0
        value_113 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_104, value_106, value_112, True)
        value_114 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_113, True)
        local_t2p_l248_babe08786a_114 = value_114
        value_116 = local_t2p_l248_babe08786a_114
        value_117 = value_116 == "round"
        value_118 = value_117
        if not value_117:
            value_119 = local_t2p_l248_babe08786a_114
            value_120 = value_119 == "squircle"
            value_118 = value_120
        if value_118:
            return True
        else:
            pass
        value_121 = local_t2p_l248_babe08786a_114
        value_122 = value_121.encode('utf-16-le')
        def value_123(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_124 = value_123(value_122)
        local_t2p_l249_fdaedc4341_124 = _Cell(value_124)
        value_126 = local_t2p_l249_fdaedc4341_124
        value_127 = value_126
        local_t2p_l250_56655f14ae_127 = value_127
        value_129 = local_t2p_l250_56655f14ae_127
        if value_129 is None:
            raise PortableFault(1, None)
        value_130 = value_129._value if not value_129._state else value_129.get()
        value_131 = len(value_130.cells)
        value_132 = int(value_131) & ((1 << 64) - 1)
        value_133 = float(value_132)
        value_134 = value_133 < 15.0
        value_135 = value_134
        if not value_134:
            value_136 = local_t2p_l250_56655f14ae_127
            if value_136 is None:
                raise PortableFault(1, None)
            value_137 = value_136._value if not value_136._state else value_136.get()
            value_138 = 0.0
            if math.isnan(value_138):
                value_138 = 0
            elif math.isinf(value_138):
                value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
            else:
                value_138 = int(value_138)
            value_139 = int(value_138) & ((1 << 64) - 1)
            value_140 = 13.0
            if math.isnan(value_140):
                value_140 = 0
            elif math.isinf(value_140):
                value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
            else:
                value_140 = int(value_140)
            value_141 = int(value_140) & ((1 << 64) - 1)
            if value_139 < 0 or value_141 < value_139 or value_141 > len(value_137.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_142 = bytearray()
            for value_143 in range(value_139, value_141):
                value_144 = value_137.cells[value_143]
                value_144 = value_144._value if not value_144._state else value_144.get()
                if not (0 <= value_144 <= 65535) or int(value_144) != value_144:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_145 = int(value_144)
                value_142.append(value_145 & 255)
                value_142.append(value_145 >> 8)
            try:
                value_146 = value_142.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_147 = value_146 != "superellipse("
            value_135 = value_147
        value_148 = value_135
        if not value_135:
            value_149 = local_t2p_l250_56655f14ae_127
            if value_149 is None:
                raise PortableFault(1, None)
            value_150 = value_149._value if not value_149._state else value_149.get()
            value_151 = local_t2p_l250_56655f14ae_127
            if value_151 is None:
                raise PortableFault(1, None)
            value_152 = value_151._value if not value_151._state else value_151.get()
            value_153 = len(value_152.cells)
            value_154 = int(value_153) & ((1 << 64) - 1)
            value_155 = float(value_154)
            value_156 = value_155 - 1.0
            value_157 = value_156
            if math.isnan(value_157):
                value_157 = 0
            elif math.isinf(value_157):
                value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
            else:
                value_157 = int(value_157)
            value_158 = int(value_157) & ((1 << 64) - 1)
            if value_158 < 0 or value_158 >= len(value_150.cells):
                raise PortableFault(1, None)
            value_159 = value_150.cells[value_158]
            value_159 = value_159._value if not value_159._state else value_159.get()
            value_160 = value_159 != 41.0
            value_148 = value_160
        if value_148:
            return False
        else:
            pass
        value_161 = local_t2p_l250_56655f14ae_127
        value_162 = local_t2p_l250_56655f14ae_127
        if value_162 is None:
            raise PortableFault(1, None)
        value_163 = value_162._value if not value_162._state else value_162.get()
        value_164 = len(value_163.cells)
        value_165 = int(value_164) & ((1 << 64) - 1)
        value_166 = float(value_165)
        value_167 = value_166 - 1.0
        value_168 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_161, 13.0, value_167, True)
        local_t2p_l251_ee109d0e5e_168 = value_168
        value_170 = local_t2p_l251_ee109d0e5e_168
        value_171 = value_170 == ""
        if value_171:
            return False
        else:
            pass
        value_172 = local_t2p_l251_ee109d0e5e_168
        value_173 = value_172.encode('utf-16-le')
        def value_174(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_175 = value_174(value_173)
        local_t2p_l252_8ef0626be3_175 = _Cell(value_175)
        value_177 = local_t2p_l252_8ef0626be3_175
        value_178 = value_177
        local_t2p_l253_976a7ba71d_178 = value_178
        local_t2p_l254_9eb1c5a67d_179 = False
        local_t2p_l255_f3b5395029_180 = 0.0
        local_t2p_l256_f6bd75e590_181 = 0.0
        while True:
            value_183 = local_t2p_l256_f6bd75e590_181
            value_184 = local_t2p_l253_976a7ba71d_178
            if value_184 is None:
                raise PortableFault(1, None)
            value_185 = value_184._value if not value_184._state else value_184.get()
            value_186 = len(value_185.cells)
            value_187 = int(value_186) & ((1 << 64) - 1)
            value_188 = float(value_187)
            value_189 = value_183 < value_188
            value_190 = value_189
            if not value_190:
                break
            try:
                value_191 = local_t2p_l256_f6bd75e590_181
                value_192 = value_191 == 0.0
                value_193 = value_192
                if value_192:
                    value_194 = local_t2p_l253_976a7ba71d_178
                    if value_194 is None:
                        raise PortableFault(1, None)
                    value_195 = value_194._value if not value_194._state else value_194.get()
                    value_196 = local_t2p_l256_f6bd75e590_181
                    value_197 = value_196
                    if math.isnan(value_197):
                        value_197 = 0
                    elif math.isinf(value_197):
                        value_197 = ((1 << 64) - 1) if value_197 > 0 else 0
                    else:
                        value_197 = int(value_197)
                    value_198 = int(value_197) & ((1 << 64) - 1)
                    if value_198 < 0 or value_198 >= len(value_195.cells):
                        raise PortableFault(1, None)
                    value_199 = value_195.cells[value_198]
                    value_199 = value_199._value if not value_199._state else value_199.get()
                    value_200 = value_199 == 43.0
                    value_193 = value_200
                if value_193:
                    raise _Continue()
                else:
                    pass
                value_201 = local_t2p_l253_976a7ba71d_178
                if value_201 is None:
                    raise PortableFault(1, None)
                value_202 = value_201._value if not value_201._state else value_201.get()
                value_203 = local_t2p_l256_f6bd75e590_181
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
                value_207 = value_206 == 46.0
                value_208 = value_207
                if value_207:
                    value_209 = local_t2p_l254_9eb1c5a67d_179
                    value_210 = not (value_209)
                    value_208 = value_210
                value_211 = value_208
                if value_208:
                    value_212 = local_t2p_l256_f6bd75e590_181
                    value_213 = value_212 + 1.0
                    value_214 = local_t2p_l253_976a7ba71d_178
                    if value_214 is None:
                        raise PortableFault(1, None)
                    value_215 = value_214._value if not value_214._state else value_214.get()
                    value_216 = len(value_215.cells)
                    value_217 = int(value_216) & ((1 << 64) - 1)
                    value_218 = float(value_217)
                    value_219 = value_213 < value_218
                    value_211 = value_219
                if value_211:
                    local_t2p_l254_9eb1c5a67d_179 = True
                    raise _Continue()
                else:
                    pass
                value_220 = local_t2p_l253_976a7ba71d_178
                if value_220 is None:
                    raise PortableFault(1, None)
                value_221 = value_220._value if not value_220._state else value_220.get()
                value_222 = local_t2p_l256_f6bd75e590_181
                value_223 = value_222
                if math.isnan(value_223):
                    value_223 = 0
                elif math.isinf(value_223):
                    value_223 = ((1 << 64) - 1) if value_223 > 0 else 0
                else:
                    value_223 = int(value_223)
                value_224 = int(value_223) & ((1 << 64) - 1)
                if value_224 < 0 or value_224 >= len(value_221.cells):
                    raise PortableFault(1, None)
                value_225 = value_221.cells[value_224]
                value_225 = value_225._value if not value_225._state else value_225.get()
                value_226 = value_225 < 48.0
                value_227 = value_226
                if not value_226:
                    value_228 = local_t2p_l253_976a7ba71d_178
                    if value_228 is None:
                        raise PortableFault(1, None)
                    value_229 = value_228._value if not value_228._state else value_228.get()
                    value_230 = local_t2p_l256_f6bd75e590_181
                    value_231 = value_230
                    if math.isnan(value_231):
                        value_231 = 0
                    elif math.isinf(value_231):
                        value_231 = ((1 << 64) - 1) if value_231 > 0 else 0
                    else:
                        value_231 = int(value_231)
                    value_232 = int(value_231) & ((1 << 64) - 1)
                    if value_232 < 0 or value_232 >= len(value_229.cells):
                        raise PortableFault(1, None)
                    value_233 = value_229.cells[value_232]
                    value_233 = value_233._value if not value_233._state else value_233.get()
                    value_234 = value_233 > 57.0
                    value_227 = value_234
                if value_227:
                    return False
                else:
                    pass
                value_235 = local_t2p_l255_f3b5395029_180
                value_236 = value_235 + 1.0
                local_t2p_l255_f3b5395029_180 = value_236
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_237 = local_t2p_l256_f6bd75e590_181
                value_238 = value_237 + 1.0
                local_t2p_l256_f6bd75e590_181 = value_238
            except _Continue:
                continue
            except _Break:
                break
        value_239 = local_t2p_l255_f3b5395029_180
        value_240 = value_239 == 0.0
        if value_240:
            return False
        else:
            pass
        value_241 = local_t2p_l251_ee109d0e5e_168
        value_242 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_241, True)
        value_243 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_242, True)
        local_t2p_l257_5f50f1db47_243 = value_243
        value_245 = local_t2p_l257_5f50f1db47_243
        value_246 = value_245 >= 0.0
        value_247 = value_246
        if value_246:
            value_248 = local_t2p_l257_5f50f1db47_243
            value_249 = value_248 <= 8.0
            value_247 = value_249
        return value_247
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a(state, local_t2p_l589_4a5b73129b_0, local_t2p_l590_c8a82b8591_1, local_t2p_l591_f4ccb114d8_2, local_t2p_l592_8741627745_3, local_t2p_l593_49880a0aff_4, local_t2p_l594_2eb9e74e20_5, local_t2p_l595_702cd2a90c_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a"
    if not _by_value:
        local_t2p_l589_4a5b73129b_0 = local_t2p_l589_4a5b73129b_0._value if not local_t2p_l589_4a5b73129b_0._state else local_t2p_l589_4a5b73129b_0.get()
        local_t2p_l590_c8a82b8591_1 = local_t2p_l590_c8a82b8591_1._value if not local_t2p_l590_c8a82b8591_1._state else local_t2p_l590_c8a82b8591_1.get()
        local_t2p_l591_f4ccb114d8_2 = local_t2p_l591_f4ccb114d8_2._value if not local_t2p_l591_f4ccb114d8_2._state else local_t2p_l591_f4ccb114d8_2.get()
        local_t2p_l592_8741627745_3 = local_t2p_l592_8741627745_3._value if not local_t2p_l592_8741627745_3._state else local_t2p_l592_8741627745_3.get()
        local_t2p_l593_49880a0aff_4 = local_t2p_l593_49880a0aff_4._value if not local_t2p_l593_49880a0aff_4._state else local_t2p_l593_49880a0aff_4.get()
        local_t2p_l594_2eb9e74e20_5 = local_t2p_l594_2eb9e74e20_5._value if not local_t2p_l594_2eb9e74e20_5._state else local_t2p_l594_2eb9e74e20_5.get()
        local_t2p_l595_702cd2a90c_6 = local_t2p_l595_702cd2a90c_6._value if not local_t2p_l595_702cd2a90c_6._state else local_t2p_l595_702cd2a90c_6.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a, unit_6246d272c105, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a = True
    try:
        value_8 = local_t2p_l594_2eb9e74e20_5
        value_9 = local_t2p_l593_49880a0aff_4
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_8, value_9, True)
        value_11 = not (value_10)
        if value_11:
            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l590_c8a82b8591_1
        value_14 = local_t2p_l592_8741627745_3
        value_15 = local_t2p_l589_4a5b73129b_0
        value_16 = local_t2p_l595_702cd2a90c_6
        value_17 = local_t2p_l591_f4ccb114d8_2
        value_18 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c(state, value_13, value_14, value_15, value_16, value_17, True)
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9(state, local_t2p_l740_230f100a43_0, local_t2p_l741_e8080ec6eb_1, local_t2p_l742_10aee942ea_2, local_t2p_l743_aba8945b7f_3, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9"
    if not _by_value:
        local_t2p_l740_230f100a43_0 = local_t2p_l740_230f100a43_0._value if not local_t2p_l740_230f100a43_0._state else local_t2p_l740_230f100a43_0.get()
        local_t2p_l741_e8080ec6eb_1 = local_t2p_l741_e8080ec6eb_1._value if not local_t2p_l741_e8080ec6eb_1._state else local_t2p_l741_e8080ec6eb_1.get()
        local_t2p_l742_10aee942ea_2 = local_t2p_l742_10aee942ea_2._value if not local_t2p_l742_10aee942ea_2._state else local_t2p_l742_10aee942ea_2.get()
        local_t2p_l743_aba8945b7f_3 = local_t2p_l743_aba8945b7f_3._value if not local_t2p_l743_aba8945b7f_3._state else local_t2p_l743_aba8945b7f_3.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9, unit_6246d272c105
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9 = True
    try:
        value_5 = local_t2p_l742_10aee942ea_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = local_t2p_l740_230f100a43_0
        value_8 = local_t2p_l743_aba8945b7f_3
        value_9 = local_t2p_l741_e8080ec6eb_1
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674(state, value_7, value_8, value_10, True)
        value_12 = value_6.capacity
        try:
            value_6.cells.append(_Cell(value_11))
            value_13 = len(value_6.cells)
            value_6.capacity = value_12 if value_13 <= value_12 else max(value_13, max(1, value_12 * 2))
            if value_6.capacity != value_12:
                value_6.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
