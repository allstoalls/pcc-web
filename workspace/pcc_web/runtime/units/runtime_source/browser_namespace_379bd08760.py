# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6e616d6573706163655f7473_s4a735175616c69666965644e616d655f333239"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_prefix_e7a2e8b216(self):
        return self._cell(0)

    @property
    def _slot_local_25bf8e1a23(self):
        return self._cell(1)

    @property
    def _slot_error_ca00fccfb4(self):
        return self._cell(2)

class Type_t2p_rt_browser_namespace_ts_XmlInput_265_ff75973086(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6e616d6573706163655f7473_s586d6c496e7075745f32363535"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_units_c981a30c0e(self):
        return self._cell(0)

    @property
    def _slot_at_b1d6b91b67(self):
        return self._cell(1)

_linked_fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91 = False
def fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91(state, local_t2p_l0_f2d30b3280_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91 = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l1_135d58562b_5 = _Cell(value_5)
        value_7 = local_t2p_l1_135d58562b_5
        value_8 = value_7
        local_t2p_l2_2f5406a576_8 = value_8
        value_10 = local_t2p_l2_2f5406a576_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 == 0.0
        if value_15:
            value_16 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7("", "", "The qualified name provided is empty.")
            local_t2p_l3_4724bf89c3_16 = _Cell(value_16)
            value_18 = local_t2p_l3_4724bf89c3_16
            value_19 = value_18
            return value_19
        else:
            pass
        value_20 = -(1.0)
        local_t2p_l4_683efe3e44_20 = value_20
        local_t2p_l5_b0cb50bf84_21 = 0.0
        while True:
            value_23 = local_t2p_l5_b0cb50bf84_21
            value_24 = local_t2p_l2_2f5406a576_8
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
                value_31 = local_t2p_l2_2f5406a576_8
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l5_b0cb50bf84_21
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
                value_37 = value_36 > 127.0
                if value_37:
                    value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: non-ASCII qualified-name validation needs its native profile", True)
                    value_39 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7("", "", "")
                    local_t2p_l6_67104717c4_39 = _Cell(value_39)
                    value_41 = local_t2p_l6_67104717c4_39
                    value_42 = value_41
                    return value_42
                else:
                    pass
                value_43 = local_t2p_l2_2f5406a576_8
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = local_t2p_l5_b0cb50bf84_21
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
                value_49 = value_48 == 58.0
                if value_49:
                    value_50 = local_t2p_l4_683efe3e44_20
                    value_51 = value_50 >= 0.0
                    if value_51:
                        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: multiple-colon qualified names need the original provider protocol", True)
                        value_53 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7("", "", "")
                        local_t2p_l7_cf2c831fd4_53 = _Cell(value_53)
                        value_55 = local_t2p_l7_cf2c831fd4_53
                        value_56 = value_55
                        return value_56
                    else:
                        pass
                    value_57 = local_t2p_l5_b0cb50bf84_21
                    local_t2p_l4_683efe3e44_20 = value_57
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_58 = local_t2p_l5_b0cb50bf84_21
                value_59 = value_58 + 1.0
                local_t2p_l5_b0cb50bf84_21 = value_59
            except _Continue:
                continue
            except _Break:
                break
        value_60 = local_t2p_l4_683efe3e44_20
        value_61 = value_60 == 0.0
        if value_61:
            value_62 = local_t2p_l0_f2d30b3280_0
            value_63 = "The qualified name provided ('" + value_62
            value_64 = value_63 + "') has an empty namespace prefix."
            value_65 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7("", "", value_64)
            local_t2p_l8_73d7c64049_65 = _Cell(value_65)
            value_67 = local_t2p_l8_73d7c64049_65
            value_68 = value_67
            return value_68
        else:
            pass
        value_69 = local_t2p_l4_683efe3e44_20
        value_70 = local_t2p_l2_2f5406a576_8
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = len(value_71.cells)
        value_73 = int(value_72) & ((1 << 64) - 1)
        value_74 = float(value_73)
        value_75 = value_74 - 1.0
        value_76 = value_69 == value_75
        if value_76:
            value_77 = local_t2p_l0_f2d30b3280_0
            value_78 = "The qualified name provided ('" + value_77
            value_79 = value_78 + "') has an empty local name."
            value_80 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7("", "", value_79)
            local_t2p_l9_48b1474cb7_80 = _Cell(value_80)
            value_82 = local_t2p_l9_48b1474cb7_80
            value_83 = value_82
            return value_83
        else:
            pass
        local_t2p_l10_bfb1783f2d_83 = 0.0
        while True:
            value_85 = local_t2p_l10_bfb1783f2d_83
            value_86 = local_t2p_l2_2f5406a576_8
            if value_86 is None:
                raise PortableFault(1, None)
            value_87 = value_86._value if not value_86._state else value_86.get()
            value_88 = len(value_87.cells)
            value_89 = int(value_88) & ((1 << 64) - 1)
            value_90 = float(value_89)
            value_91 = value_85 < value_90
            value_92 = value_91
            if not value_92:
                break
            try:
                value_93 = local_t2p_l2_2f5406a576_8
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93._value if not value_93._state else value_93.get()
                value_95 = local_t2p_l10_bfb1783f2d_83
                value_96 = value_95
                if math.isnan(value_96):
                    value_96 = 0
                elif math.isinf(value_96):
                    value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                else:
                    value_96 = int(value_96)
                value_97 = int(value_96) & ((1 << 64) - 1)
                if value_97 < 0 or value_97 >= len(value_94.cells):
                    raise PortableFault(1, None)
                value_98 = value_94.cells[value_97]
                value_98 = value_98._value if not value_98._state else value_98.get()
                local_t2p_l11_3de17e38ad_98 = value_98
                value_100 = local_t2p_l10_bfb1783f2d_83
                value_101 = value_100 == 0.0
                value_102 = value_101
                if not value_101:
                    value_103 = local_t2p_l10_bfb1783f2d_83
                    value_104 = local_t2p_l4_683efe3e44_20
                    value_105 = value_104 + 1.0
                    value_106 = value_103 == value_105
                    value_102 = value_106
                local_t2p_l12_ce5cecb714_106 = value_102
                value_108 = local_t2p_l11_3de17e38ad_98
                value_109 = value_108 == 58.0
                if value_109:
                    raise _Continue()
                else:
                    pass
                value_110 = local_t2p_l11_3de17e38ad_98
                value_111 = value_110 == 95.0
                value_112 = value_111
                if not value_111:
                    value_113 = local_t2p_l11_3de17e38ad_98
                    value_114 = value_113 >= 65.0
                    value_115 = value_114
                    if value_114:
                        value_116 = local_t2p_l11_3de17e38ad_98
                        value_117 = value_116 <= 90.0
                        value_115 = value_117
                    value_112 = value_115
                value_118 = value_112
                if not value_112:
                    value_119 = local_t2p_l11_3de17e38ad_98
                    value_120 = value_119 >= 97.0
                    value_121 = value_120
                    if value_120:
                        value_122 = local_t2p_l11_3de17e38ad_98
                        value_123 = value_122 <= 122.0
                        value_121 = value_123
                    value_118 = value_121
                if value_118:
                    raise _Continue()
                else:
                    pass
                value_124 = local_t2p_l12_ce5cecb714_106
                value_125 = not (value_124)
                value_126 = value_125
                if value_125:
                    value_127 = local_t2p_l11_3de17e38ad_98
                    value_128 = value_127 == 45.0
                    value_129 = value_128
                    if not value_128:
                        value_130 = local_t2p_l11_3de17e38ad_98
                        value_131 = value_130 == 46.0
                        value_129 = value_131
                    value_132 = value_129
                    if not value_129:
                        value_133 = local_t2p_l11_3de17e38ad_98
                        value_134 = value_133 >= 48.0
                        value_135 = value_134
                        if value_134:
                            value_136 = local_t2p_l11_3de17e38ad_98
                            value_137 = value_136 <= 57.0
                            value_135 = value_137
                        value_132 = value_135
                    value_126 = value_132
                if value_126:
                    raise _Continue()
                else:
                    pass
                value_138 = local_t2p_l0_f2d30b3280_0
                value_139 = "The qualified name provided ('" + value_138
                value_140 = value_139 + "') contains the invalid character '"
                value_141 = local_t2p_l2_2f5406a576_8
                if value_141 is None:
                    raise PortableFault(1, None)
                value_142 = value_141._value if not value_141._state else value_141.get()
                value_143 = local_t2p_l10_bfb1783f2d_83
                value_144 = value_143
                if math.isnan(value_144):
                    value_144 = 0
                elif math.isinf(value_144):
                    value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                else:
                    value_144 = int(value_144)
                value_145 = int(value_144) & ((1 << 64) - 1)
                value_146 = local_t2p_l10_bfb1783f2d_83
                value_147 = value_146 + 1.0
                value_148 = value_147
                if math.isnan(value_148):
                    value_148 = 0
                elif math.isinf(value_148):
                    value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                else:
                    value_148 = int(value_148)
                value_149 = int(value_148) & ((1 << 64) - 1)
                if value_145 < 0 or value_149 < value_145 or value_149 > len(value_142.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_150 = bytearray()
                for value_151 in range(value_145, value_149):
                    value_152 = value_142.cells[value_151]
                    value_152 = value_152._value if not value_152._state else value_152.get()
                    if not (0 <= value_152 <= 65535) or int(value_152) != value_152:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_153 = int(value_152)
                    value_150.append(value_153 & 255)
                    value_150.append(value_153 >> 8)
                try:
                    value_154 = value_150.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_155 = value_140 + value_154
                value_156 = value_155 + "'."
                value_157 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7("", "", value_156)
                local_t2p_l13_7c5e0b83ce_157 = _Cell(value_157)
                value_159 = local_t2p_l13_7c5e0b83ce_157
                value_160 = value_159
                return value_160
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_161 = local_t2p_l10_bfb1783f2d_83
                value_162 = value_161 + 1.0
                local_t2p_l10_bfb1783f2d_83 = value_162
            except _Continue:
                continue
            except _Break:
                break
        value_163 = local_t2p_l4_683efe3e44_20
        value_164 = value_163 < 0.0
        if value_164:
            value_165 = ""
        else:
            value_166 = local_t2p_l2_2f5406a576_8
            if value_166 is None:
                raise PortableFault(1, None)
            value_167 = value_166._value if not value_166._state else value_166.get()
            value_168 = 0.0
            if math.isnan(value_168):
                value_168 = 0
            elif math.isinf(value_168):
                value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
            else:
                value_168 = int(value_168)
            value_169 = int(value_168) & ((1 << 64) - 1)
            value_170 = local_t2p_l4_683efe3e44_20
            value_171 = value_170
            if math.isnan(value_171):
                value_171 = 0
            elif math.isinf(value_171):
                value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
            else:
                value_171 = int(value_171)
            value_172 = int(value_171) & ((1 << 64) - 1)
            if value_169 < 0 or value_172 < value_169 or value_172 > len(value_167.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_173 = bytearray()
            for value_174 in range(value_169, value_172):
                value_175 = value_167.cells[value_174]
                value_175 = value_175._value if not value_175._state else value_175.get()
                if not (0 <= value_175 <= 65535) or int(value_175) != value_175:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_176 = int(value_175)
                value_173.append(value_176 & 255)
                value_173.append(value_176 >> 8)
            try:
                value_177 = value_173.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_165 = value_177
        value_178 = local_t2p_l2_2f5406a576_8
        if value_178 is None:
            raise PortableFault(1, None)
        value_179 = value_178._value if not value_178._state else value_178.get()
        value_180 = local_t2p_l4_683efe3e44_20
        value_181 = value_180 + 1.0
        value_182 = value_181
        if math.isnan(value_182):
            value_182 = 0
        elif math.isinf(value_182):
            value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
        else:
            value_182 = int(value_182)
        value_183 = int(value_182) & ((1 << 64) - 1)
        value_184 = local_t2p_l2_2f5406a576_8
        if value_184 is None:
            raise PortableFault(1, None)
        value_185 = value_184._value if not value_184._state else value_184.get()
        value_186 = len(value_185.cells)
        value_187 = int(value_186) & ((1 << 64) - 1)
        value_188 = float(value_187)
        value_189 = value_188
        if math.isnan(value_189):
            value_189 = 0
        elif math.isinf(value_189):
            value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
        else:
            value_189 = int(value_189)
        value_190 = int(value_189) & ((1 << 64) - 1)
        if value_183 < 0 or value_190 < value_183 or value_190 > len(value_179.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_191 = bytearray()
        for value_192 in range(value_183, value_190):
            value_193 = value_179.cells[value_192]
            value_193 = value_193._value if not value_193._state else value_193.get()
            if not (0 <= value_193 <= 65535) or int(value_193) != value_193:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_194 = int(value_193)
            value_191.append(value_194 & 255)
            value_191.append(value_194 >> 8)
        try:
            value_195 = value_191.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_196 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7(value_165, value_195, "")
        local_t2p_l14_1e0578a88a_196 = _Cell(value_196)
        value_198 = local_t2p_l14_1e0578a88a_196
        value_199 = value_198
        return value_199
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_namespace_ts_jsBrowserNam_0e77d5e869(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_namespace_ts_jsBrowserNam_0e77d5e869"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
        local_t2p_l17_abcbcd630c_2 = local_t2p_l17_abcbcd630c_2._value if not local_t2p_l17_abcbcd630c_2._state else local_t2p_l17_abcbcd630c_2.get()
    _leaf_result = None
    value_4 = local_t2p_l16_0ee134e0ea_1
    value_5 = value_4 != ""
    value_6 = value_5
    if value_5:
        value_7 = local_t2p_l15_c11a0aeb31_0
        value_8 = value_7 == ""
        value_6 = value_8
    value_9 = value_6
    if not value_6:
        value_10 = local_t2p_l16_0ee134e0ea_1
        value_11 = value_10 == "xml"
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l15_c11a0aeb31_0
            value_14 = value_13 != "http://www.w3.org/XML/1998/namespace"
            value_12 = value_14
        value_9 = value_12
    value_15 = value_9
    if not value_9:
        value_16 = local_t2p_l16_0ee134e0ea_1
        value_17 = value_16 == "xmlns"
        value_18 = value_17
        if not value_17:
            value_19 = local_t2p_l17_abcbcd630c_2
            value_20 = value_19 == "xmlns"
            value_18 = value_20
        value_21 = value_18
        if value_18:
            value_22 = local_t2p_l15_c11a0aeb31_0
            value_23 = value_22 != "http://www.w3.org/2000/xmlns/"
            value_21 = value_23
        value_15 = value_21
    value_24 = value_15
    if not value_15:
        value_25 = local_t2p_l15_c11a0aeb31_0
        value_26 = value_25 == "http://www.w3.org/2000/xmlns/"
        value_27 = value_26
        if value_26:
            value_28 = local_t2p_l16_0ee134e0ea_1
            value_29 = value_28 != "xmlns"
            value_27 = value_29
        value_30 = value_27
        if value_27:
            value_31 = local_t2p_l17_abcbcd630c_2
            value_32 = value_31 != "xmlns"
            value_30 = value_32
        value_24 = value_30
    value_33 = not (value_24)
    _leaf_result = value_33
    return _leaf_result

def fn_t2p_rt_browser_namespace_ts_jsBrowserPre_c3531421ef(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_namespace_ts_jsBrowserPre_c3531421ef"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
        local_t2p_l19_4c1a73dcb3_1 = local_t2p_l19_4c1a73dcb3_1._value if not local_t2p_l19_4c1a73dcb3_1._state else local_t2p_l19_4c1a73dcb3_1.get()
    try:
        value_3 = local_t2p_l18_8601e4b9fd_0
        value_4 = local_t2p_l19_4c1a73dcb3_1
        value_5 = value_3 == value_4
        if value_5:
            return ""
        else:
            pass
        value_6 = local_t2p_l18_8601e4b9fd_0
        value_7 = value_6.encode('utf-16-le')
        def value_8(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_9 = value_8(value_7)
        local_t2p_l20_414de710bd_9 = _Cell(value_9)
        value_11 = local_t2p_l20_414de710bd_9
        value_12 = value_11
        local_t2p_l21_5df930dc86_12 = value_12
        value_14 = local_t2p_l19_4c1a73dcb3_1
        value_15 = value_14.encode('utf-16-le')
        def value_16(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_17 = value_16(value_15)
        local_t2p_l22_ac72df1520_17 = _Cell(value_17)
        value_19 = local_t2p_l22_ac72df1520_17
        value_20 = value_19
        local_t2p_l23_70c7383ef8_20 = value_20
        value_22 = local_t2p_l21_5df930dc86_12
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
        value_26 = local_t2p_l21_5df930dc86_12
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = len(value_27.cells)
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = float(value_29)
        value_31 = local_t2p_l23_70c7383ef8_20
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = len(value_32.cells)
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = float(value_34)
        value_36 = value_30 - value_35
        value_37 = value_36 - 1.0
        value_38 = value_37
        if math.isnan(value_38):
            value_38 = 0
        elif math.isinf(value_38):
            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
        else:
            value_38 = int(value_38)
        value_39 = int(value_38) & ((1 << 64) - 1)
        if value_25 < 0 or value_39 < value_25 or value_39 > len(value_23.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_40 = bytearray()
        for value_41 in range(value_25, value_39):
            value_42 = value_23.cells[value_41]
            value_42 = value_42._value if not value_42._state else value_42.get()
            if not (0 <= value_42 <= 65535) or int(value_42) != value_42:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_43 = int(value_42)
            value_40.append(value_43 & 255)
            value_40.append(value_43 >> 8)
        try:
            value_44 = value_40.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_namespace_ts_xmlSpace_270_13e47f5b6f(state, local_t2p_l24_80c640f929_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_namespace_ts_xmlSpace_270_13e47f5b6f"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
    _leaf_result = None
    value_2 = local_t2p_l24_80c640f929_0
    value_3 = value_2 == 32.0
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l24_80c640f929_0
        value_6 = value_5 == 9.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l24_80c640f929_0
        value_9 = value_8 == 10.0
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l24_80c640f929_0
        value_12 = value_11 == 13.0
        value_10 = value_12
    _leaf_result = value_10
    return _leaf_result

def fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b(state, local_t2p_l25_e68f9c066f_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
    try:
        while True:
            value_2 = local_t2p_l25_e68f9c066f_0
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2._value if not value_2._state else value_2.get()
            value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
            value_5 = local_t2p_l25_e68f9c066f_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_4 < value_11
            value_13 = value_12
            if value_12:
                value_14 = local_t2p_l25_e68f9c066f_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l25_e68f9c066f_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_23 = value_17.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                value_24 = fn_t2p_rt_browser_namespace_ts_xmlSpace_270_13e47f5b6f(state, value_23, True)
                value_13 = value_24
            value_25 = value_13
            if not value_25:
                break
            try:
                value_26 = None
                try:
                    value_28 = local_t2p_l25_e68f9c066f_0
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                value_31 = local_t2p_l25_e68f9c066f_0
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                value_34 = value_33 + 1.0
                if value_26 is not None:
                    raise value_26
                value_27._cell(1).value = value_34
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
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a = False
def fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state) -> None:
    "Generated function: fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a"
    global _linked_fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: SVG XML needs its original parser error or unsupported syntax protocol", True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_namespace_ts_xmlName_3016_ddf8e6ca20(state, local_t2p_l26_3953cfda15_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_namespace_ts_xmlName_3016_ddf8e6ca20"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
    try:
        value_2 = local_t2p_l26_3953cfda15_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        local_t2p_l27_bbe1d21ecf_4 = value_4
        while True:
            value_6 = local_t2p_l26_3953cfda15_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
            value_9 = local_t2p_l26_3953cfda15_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = len(value_12.cells)
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = value_8 < value_15
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l26_3953cfda15_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l26_3953cfda15_0
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_21.cells):
                    raise PortableFault(1, None)
                value_27 = value_21.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                local_t2p_l28_fa5f01525c_27 = value_27
                value_29 = local_t2p_l28_fa5f01525c_27
                value_30 = fn_t2p_rt_browser_namespace_ts_xmlSpace_270_13e47f5b6f(state, value_29, True)
                value_31 = value_30
                if not value_30:
                    value_32 = local_t2p_l28_fa5f01525c_27
                    value_33 = value_32 == 47.0
                    value_31 = value_33
                value_34 = value_31
                if not value_31:
                    value_35 = local_t2p_l28_fa5f01525c_27
                    value_36 = value_35 == 62.0
                    value_34 = value_36
                value_37 = value_34
                if not value_34:
                    value_38 = local_t2p_l28_fa5f01525c_27
                    value_39 = value_38 == 61.0
                    value_37 = value_39
                if value_37:
                    raise _Break()
                else:
                    pass
                value_40 = None
                try:
                    value_42 = local_t2p_l26_3953cfda15_0
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_41 = value_43
                except PortableFault as value_44:
                    value_40 = value_44
                    value_41 = None
                value_45 = local_t2p_l26_3953cfda15_0
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                value_48 = value_47 + 1.0
                if value_40 is not None:
                    raise value_40
                value_41._cell(1).value = value_48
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
        value_49 = local_t2p_l26_3953cfda15_0
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = local_t2p_l27_bbe1d21ecf_4
        value_54 = value_53
        if math.isnan(value_54):
            value_54 = 0
        elif math.isinf(value_54):
            value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
        else:
            value_54 = int(value_54)
        value_55 = int(value_54) & ((1 << 64) - 1)
        value_56 = local_t2p_l26_3953cfda15_0
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
        value_59 = value_58
        if math.isnan(value_59):
            value_59 = 0
        elif math.isinf(value_59):
            value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
        else:
            value_59 = int(value_59)
        value_60 = int(value_59) & ((1 << 64) - 1)
        if value_55 < 0 or value_60 < value_55 or value_60 > len(value_52.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_61 = bytearray()
        for value_62 in range(value_55, value_60):
            value_63 = value_52.cells[value_62]
            value_63 = value_63._value if not value_63._state else value_63.get()
            if not (0 <= value_63 <= 65535) or int(value_63) != value_63:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_64 = int(value_63)
            value_61.append(value_64 & 255)
            value_61.append(value_64 >> 8)
        try:
            value_65 = value_61.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        local_t2p_l29_4c5d1997b2_65 = value_65
        value_67 = local_t2p_l29_4c5d1997b2_65
        value_68 = fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91(state, value_67, True)
        local_t2p_l30_f4b3324412_68 = value_68
        value_70 = local_t2p_l30_f4b3324412_68
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
        value_73 = value_72 != ""
        value_74 = value_73
        if not value_73:
            value_75 = local_t2p_l30_f4b3324412_68
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
            value_78 = value_77 != ""
            value_74 = value_78
        if value_74:
            value_79 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
        else:
            pass
        value_80 = local_t2p_l29_4c5d1997b2_65
        return value_80
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_namespace_ts_xmlText_3371_0622e82d56(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_namespace_ts_xmlText_3371_0622e82d56"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
    try:
        value_3 = local_t2p_l31_c45a39a612_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        local_t2p_l33_2273933e52_5 = value_5
        value_7 = local_t2p_l31_c45a39a612_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        local_t2p_l34_ff37ecc8ca_9 = value_9
        local_t2p_l35_b2aa569bbd_10 = ""
        while True:
            value_12 = local_t2p_l31_c45a39a612_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
            value_15 = local_t2p_l33_2273933e52_5
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = len(value_16.cells)
            value_18 = int(value_17) & ((1 << 64) - 1)
            value_19 = float(value_18)
            value_20 = value_14 < value_19
            value_21 = value_20
            if value_20:
                value_22 = local_t2p_l33_2273933e52_5
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l31_c45a39a612_0
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                value_27 = value_26
                if math.isnan(value_27):
                    value_27 = 0
                elif math.isinf(value_27):
                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                else:
                    value_27 = int(value_27)
                value_28 = int(value_27) & ((1 << 64) - 1)
                if value_28 < 0 or value_28 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_29 = value_23.cells[value_28]
                value_29 = value_29._value if not value_29._state else value_29.get()
                value_30 = local_t2p_l32_adacdc6612_1
                value_31 = value_29 != value_30
                value_21 = value_31
            value_32 = value_21
            if not value_32:
                break
            try:
                value_33 = local_t2p_l33_2273933e52_5
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = local_t2p_l31_c45a39a612_0
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                value_38 = value_37
                if math.isnan(value_38):
                    value_38 = 0
                elif math.isinf(value_38):
                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                else:
                    value_38 = int(value_38)
                value_39 = int(value_38) & ((1 << 64) - 1)
                if value_39 < 0 or value_39 >= len(value_34.cells):
                    raise PortableFault(1, None)
                value_40 = value_34.cells[value_39]
                value_40 = value_40._value if not value_40._state else value_40.get()
                local_t2p_l36_817f2a98e4_40 = value_40
                value_42 = local_t2p_l36_817f2a98e4_40
                value_43 = value_42 == 60.0
                value_44 = value_43
                if not value_43:
                    value_45 = local_t2p_l36_817f2a98e4_40
                    value_46 = value_45 == 0.0
                    value_44 = value_46
                if value_44:
                    value_47 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                else:
                    pass
                value_48 = local_t2p_l36_817f2a98e4_40
                value_49 = value_48 != 38.0
                value_50 = value_49
                if value_49:
                    value_51 = local_t2p_l36_817f2a98e4_40
                    value_52 = value_51 != 13.0
                    value_50 = value_52
                value_53 = value_50
                if value_50:
                    value_54 = local_t2p_l32_adacdc6612_1
                    value_55 = value_54 == 60.0
                    value_56 = value_55
                    if not value_55:
                        value_57 = local_t2p_l36_817f2a98e4_40
                        value_58 = value_57 != 9.0
                        value_59 = value_58
                        if value_58:
                            value_60 = local_t2p_l36_817f2a98e4_40
                            value_61 = value_60 != 10.0
                            value_59 = value_61
                        value_56 = value_59
                    value_53 = value_56
                if value_53:
                    value_62 = None
                    try:
                        value_64 = local_t2p_l31_c45a39a612_0
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64._value if not value_64._state else value_64.get()
                        value_63 = value_65
                    except PortableFault as value_66:
                        value_62 = value_66
                        value_63 = None
                    value_67 = local_t2p_l31_c45a39a612_0
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67._value if not value_67._state else value_67.get()
                    value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
                    value_70 = value_69 + 1.0
                    if value_62 is not None:
                        raise value_62
                    value_63._cell(1).value = value_70
                    raise _Continue()
                else:
                    pass
                value_71 = local_t2p_l35_b2aa569bbd_10
                value_72 = local_t2p_l33_2273933e52_5
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = local_t2p_l34_ff37ecc8ca_9
                value_75 = value_74
                if math.isnan(value_75):
                    value_75 = 0
                elif math.isinf(value_75):
                    value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                else:
                    value_75 = int(value_75)
                value_76 = int(value_75) & ((1 << 64) - 1)
                value_77 = local_t2p_l31_c45a39a612_0
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                value_80 = value_79
                if math.isnan(value_80):
                    value_80 = 0
                elif math.isinf(value_80):
                    value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                else:
                    value_80 = int(value_80)
                value_81 = int(value_80) & ((1 << 64) - 1)
                if value_76 < 0 or value_81 < value_76 or value_81 > len(value_73.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_82 = bytearray()
                for value_83 in range(value_76, value_81):
                    value_84 = value_73.cells[value_83]
                    value_84 = value_84._value if not value_84._state else value_84.get()
                    if not (0 <= value_84 <= 65535) or int(value_84) != value_84:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_85 = int(value_84)
                    value_82.append(value_85 & 255)
                    value_82.append(value_85 >> 8)
                try:
                    value_86 = value_82.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_87 = value_71 + value_86
                local_t2p_l35_b2aa569bbd_10 = value_87
                value_88 = None
                try:
                    value_90 = local_t2p_l31_c45a39a612_0
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90._value if not value_90._state else value_90.get()
                    value_89 = value_91
                except PortableFault as value_92:
                    value_88 = value_92
                    value_89 = None
                value_93 = local_t2p_l31_c45a39a612_0
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93._value if not value_93._state else value_93.get()
                value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                value_96 = value_95 + 1.0
                if value_88 is not None:
                    raise value_88
                value_89._cell(1).value = value_96
                value_97 = local_t2p_l36_817f2a98e4_40
                value_98 = value_97 == 38.0
                if value_98:
                    value_99 = local_t2p_l31_c45a39a612_0
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99._value if not value_99._state else value_99.get()
                    value_101 = (value_100._fields[1].get() if value_100._addressed & (1 << 1) else value_100._fields[1])
                    local_t2p_l37_91a9f6584d_101 = value_101
                    while True:
                        value_103 = local_t2p_l31_c45a39a612_0
                        if value_103 is None:
                            raise PortableFault(1, None)
                        value_104 = value_103._value if not value_103._state else value_103.get()
                        value_105 = (value_104._fields[1].get() if value_104._addressed & (1 << 1) else value_104._fields[1])
                        value_106 = local_t2p_l33_2273933e52_5
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106._value if not value_106._state else value_106.get()
                        value_108 = len(value_107.cells)
                        value_109 = int(value_108) & ((1 << 64) - 1)
                        value_110 = float(value_109)
                        value_111 = value_105 < value_110
                        value_112 = value_111
                        if value_111:
                            value_113 = local_t2p_l33_2273933e52_5
                            if value_113 is None:
                                raise PortableFault(1, None)
                            value_114 = value_113._value if not value_113._state else value_113.get()
                            value_115 = local_t2p_l31_c45a39a612_0
                            if value_115 is None:
                                raise PortableFault(1, None)
                            value_116 = value_115._value if not value_115._state else value_115.get()
                            value_117 = (value_116._fields[1].get() if value_116._addressed & (1 << 1) else value_116._fields[1])
                            value_118 = value_117
                            if math.isnan(value_118):
                                value_118 = 0
                            elif math.isinf(value_118):
                                value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                            else:
                                value_118 = int(value_118)
                            value_119 = int(value_118) & ((1 << 64) - 1)
                            if value_119 < 0 or value_119 >= len(value_114.cells):
                                raise PortableFault(1, None)
                            value_120 = value_114.cells[value_119]
                            value_120 = value_120._value if not value_120._state else value_120.get()
                            value_121 = value_120 != 59.0
                            value_112 = value_121
                        value_122 = value_112
                        if not value_122:
                            break
                        try:
                            value_123 = None
                            try:
                                value_125 = local_t2p_l31_c45a39a612_0
                                if value_125 is None:
                                    raise PortableFault(1, None)
                                value_126 = value_125._value if not value_125._state else value_125.get()
                                value_124 = value_126
                            except PortableFault as value_127:
                                value_123 = value_127
                                value_124 = None
                            value_128 = local_t2p_l31_c45a39a612_0
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128._value if not value_128._state else value_128.get()
                            value_130 = (value_129._fields[1].get() if value_129._addressed & (1 << 1) else value_129._fields[1])
                            value_131 = value_130 + 1.0
                            if value_123 is not None:
                                raise value_123
                            value_124._cell(1).value = value_131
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
                    value_132 = local_t2p_l31_c45a39a612_0
                    if value_132 is None:
                        raise PortableFault(1, None)
                    value_133 = value_132._value if not value_132._state else value_132.get()
                    value_134 = (value_133._fields[1].get() if value_133._addressed & (1 << 1) else value_133._fields[1])
                    value_135 = local_t2p_l33_2273933e52_5
                    if value_135 is None:
                        raise PortableFault(1, None)
                    value_136 = value_135._value if not value_135._state else value_135.get()
                    value_137 = len(value_136.cells)
                    value_138 = int(value_137) & ((1 << 64) - 1)
                    value_139 = float(value_138)
                    value_140 = value_134 >= value_139
                    if value_140:
                        value_141 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                    else:
                        pass
                    value_142 = local_t2p_l33_2273933e52_5
                    if value_142 is None:
                        raise PortableFault(1, None)
                    value_143 = value_142._value if not value_142._state else value_142.get()
                    value_144 = local_t2p_l37_91a9f6584d_101
                    value_145 = value_144
                    if math.isnan(value_145):
                        value_145 = 0
                    elif math.isinf(value_145):
                        value_145 = ((1 << 64) - 1) if value_145 > 0 else 0
                    else:
                        value_145 = int(value_145)
                    value_146 = int(value_145) & ((1 << 64) - 1)
                    value_147 = local_t2p_l31_c45a39a612_0
                    if value_147 is None:
                        raise PortableFault(1, None)
                    value_148 = value_147._value if not value_147._state else value_147.get()
                    value_149 = (value_148._fields[1].get() if value_148._addressed & (1 << 1) else value_148._fields[1])
                    value_150 = value_149
                    if math.isnan(value_150):
                        value_150 = 0
                    elif math.isinf(value_150):
                        value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                    else:
                        value_150 = int(value_150)
                    value_151 = int(value_150) & ((1 << 64) - 1)
                    if value_146 < 0 or value_151 < value_146 or value_151 > len(value_143.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_152 = bytearray()
                    for value_153 in range(value_146, value_151):
                        value_154 = value_143.cells[value_153]
                        value_154 = value_154._value if not value_154._state else value_154.get()
                        if not (0 <= value_154 <= 65535) or int(value_154) != value_154:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_155 = int(value_154)
                        value_152.append(value_155 & 255)
                        value_152.append(value_155 >> 8)
                    try:
                        value_156 = value_152.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    local_t2p_l38_1ba6fabe56_156 = value_156
                    value_158 = None
                    try:
                        value_160 = local_t2p_l31_c45a39a612_0
                        if value_160 is None:
                            raise PortableFault(1, None)
                        value_161 = value_160._value if not value_160._state else value_160.get()
                        value_159 = value_161
                    except PortableFault as value_162:
                        value_158 = value_162
                        value_159 = None
                    value_163 = local_t2p_l31_c45a39a612_0
                    if value_163 is None:
                        raise PortableFault(1, None)
                    value_164 = value_163._value if not value_163._state else value_163.get()
                    value_165 = (value_164._fields[1].get() if value_164._addressed & (1 << 1) else value_164._fields[1])
                    value_166 = value_165 + 1.0
                    if value_158 is not None:
                        raise value_158
                    value_159._cell(1).value = value_166
                    value_167 = local_t2p_l38_1ba6fabe56_156
                    value_168 = value_167 == "amp"
                    if value_168:
                        value_169 = local_t2p_l35_b2aa569bbd_10
                        value_170 = value_169 + "&"
                        local_t2p_l35_b2aa569bbd_10 = value_170
                    else:
                        value_171 = local_t2p_l38_1ba6fabe56_156
                        value_172 = value_171 == "lt"
                        if value_172:
                            value_173 = local_t2p_l35_b2aa569bbd_10
                            value_174 = value_173 + "<"
                            local_t2p_l35_b2aa569bbd_10 = value_174
                        else:
                            value_175 = local_t2p_l38_1ba6fabe56_156
                            value_176 = value_175 == "gt"
                            if value_176:
                                value_177 = local_t2p_l35_b2aa569bbd_10
                                value_178 = value_177 + ">"
                                local_t2p_l35_b2aa569bbd_10 = value_178
                            else:
                                value_179 = local_t2p_l38_1ba6fabe56_156
                                value_180 = value_179 == "quot"
                                if value_180:
                                    def value_181():
                                        nonlocal local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l34_ff37ecc8ca_9, local_t2p_l35_b2aa569bbd_10, local_t2p_l36_817f2a98e4_40, local_t2p_l37_91a9f6584d_101, local_t2p_l38_1ba6fabe56_156
                                        value_182 = local_t2p_l35_b2aa569bbd_10
                                        value_183 = value_182 + "\""
                                        local_t2p_l35_b2aa569bbd_10 = value_183
                                    value_181()
                                else:
                                    def value_184():
                                        nonlocal local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l34_ff37ecc8ca_9, local_t2p_l35_b2aa569bbd_10, local_t2p_l36_817f2a98e4_40, local_t2p_l37_91a9f6584d_101, local_t2p_l38_1ba6fabe56_156
                                        value_185 = local_t2p_l38_1ba6fabe56_156
                                        value_186 = value_185 == "apos"
                                        if value_186:
                                            value_187 = local_t2p_l35_b2aa569bbd_10
                                            value_188 = value_187 + "'"
                                            local_t2p_l35_b2aa569bbd_10 = value_188
                                        else:
                                            value_189 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                    value_184()
                else:
                    value_190 = local_t2p_l36_817f2a98e4_40
                    value_191 = value_190 == 13.0
                    value_192 = value_191
                    if value_191:
                        value_193 = local_t2p_l31_c45a39a612_0
                        if value_193 is None:
                            raise PortableFault(1, None)
                        value_194 = value_193._value if not value_193._state else value_193.get()
                        value_195 = (value_194._fields[1].get() if value_194._addressed & (1 << 1) else value_194._fields[1])
                        value_196 = local_t2p_l33_2273933e52_5
                        if value_196 is None:
                            raise PortableFault(1, None)
                        value_197 = value_196._value if not value_196._state else value_196.get()
                        value_198 = len(value_197.cells)
                        value_199 = int(value_198) & ((1 << 64) - 1)
                        value_200 = float(value_199)
                        value_201 = value_195 < value_200
                        value_192 = value_201
                    value_202 = value_192
                    if value_192:
                        value_203 = local_t2p_l33_2273933e52_5
                        if value_203 is None:
                            raise PortableFault(1, None)
                        value_204 = value_203._value if not value_203._state else value_203.get()
                        value_205 = local_t2p_l31_c45a39a612_0
                        if value_205 is None:
                            raise PortableFault(1, None)
                        value_206 = value_205._value if not value_205._state else value_205.get()
                        value_207 = (value_206._fields[1].get() if value_206._addressed & (1 << 1) else value_206._fields[1])
                        value_208 = value_207
                        if math.isnan(value_208):
                            value_208 = 0
                        elif math.isinf(value_208):
                            value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
                        else:
                            value_208 = int(value_208)
                        value_209 = int(value_208) & ((1 << 64) - 1)
                        if value_209 < 0 or value_209 >= len(value_204.cells):
                            raise PortableFault(1, None)
                        value_210 = value_204.cells[value_209]
                        value_210 = value_210._value if not value_210._state else value_210.get()
                        value_211 = value_210 == 10.0
                        value_202 = value_211
                    if value_202:
                        value_212 = None
                        try:
                            value_214 = local_t2p_l31_c45a39a612_0
                            if value_214 is None:
                                raise PortableFault(1, None)
                            value_215 = value_214._value if not value_214._state else value_214.get()
                            value_213 = value_215
                        except PortableFault as value_216:
                            value_212 = value_216
                            value_213 = None
                        value_217 = local_t2p_l31_c45a39a612_0
                        if value_217 is None:
                            raise PortableFault(1, None)
                        value_218 = value_217._value if not value_217._state else value_217.get()
                        value_219 = (value_218._fields[1].get() if value_218._addressed & (1 << 1) else value_218._fields[1])
                        value_220 = value_219 + 1.0
                        if value_212 is not None:
                            raise value_212
                        value_213._cell(1).value = value_220
                    else:
                        pass
                    value_221 = local_t2p_l35_b2aa569bbd_10
                    value_222 = local_t2p_l32_adacdc6612_1
                    value_223 = value_222 == 60.0
                    if value_223:
                        value_224 = "\n"
                    else:
                        value_224 = " "
                    value_225 = value_221 + value_224
                    local_t2p_l35_b2aa569bbd_10 = value_225
                value_226 = local_t2p_l31_c45a39a612_0
                if value_226 is None:
                    raise PortableFault(1, None)
                value_227 = value_226._value if not value_226._state else value_226.get()
                value_228 = (value_227._fields[1].get() if value_227._addressed & (1 << 1) else value_227._fields[1])
                local_t2p_l34_ff37ecc8ca_9 = value_228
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
        value_229 = local_t2p_l35_b2aa569bbd_10
        value_230 = local_t2p_l33_2273933e52_5
        if value_230 is None:
            raise PortableFault(1, None)
        value_231 = value_230._value if not value_230._state else value_230.get()
        value_232 = local_t2p_l34_ff37ecc8ca_9
        value_233 = value_232
        if math.isnan(value_233):
            value_233 = 0
        elif math.isinf(value_233):
            value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
        else:
            value_233 = int(value_233)
        value_234 = int(value_233) & ((1 << 64) - 1)
        value_235 = local_t2p_l31_c45a39a612_0
        if value_235 is None:
            raise PortableFault(1, None)
        value_236 = value_235._value if not value_235._state else value_235.get()
        value_237 = (value_236._fields[1].get() if value_236._addressed & (1 << 1) else value_236._fields[1])
        value_238 = value_237
        if math.isnan(value_238):
            value_238 = 0
        elif math.isinf(value_238):
            value_238 = ((1 << 64) - 1) if value_238 > 0 else 0
        else:
            value_238 = int(value_238)
        value_239 = int(value_238) & ((1 << 64) - 1)
        if value_234 < 0 or value_239 < value_234 or value_239 > len(value_231.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_240 = bytearray()
        for value_241 in range(value_234, value_239):
            value_242 = value_231.cells[value_241]
            value_242 = value_242._value if not value_242._state else value_242.get()
            if not (0 <= value_242 <= 65535) or int(value_242) != value_242:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_243 = int(value_242)
            value_240.append(value_243 & 255)
            value_240.append(value_243 >> 8)
        try:
            value_244 = value_240.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_245 = value_229 + value_244
        return value_245
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0 = False
def fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
    global _linked_fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0, unit_aae94d9c4648, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0:
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0 = True
    try:
        value_3 = local_t2p_l40_8779ef86a9_1
        value_4 = value_3.encode('utf-16-le')
        def value_5(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_6 = value_5(value_4)
        local_t2p_l41_2e65edf862_6 = _Cell(value_6)
        value_8 = local_t2p_l41_2e65edf862_6
        value_9 = value_8
        local_t2p_l42_cf6373f4d7_9 = value_9
        value_11 = local_t2p_l42_cf6373f4d7_9
        value_12 = Type_t2p_rt_browser_namespace_ts_XmlInput_265_ff75973086(value_11, 0.0)
        local_t2p_l43_afdf41e8b9_12 = _Cell(value_12)
        value_14 = local_t2p_l43_afdf41e8b9_12
        value_15 = value_14
        local_t2p_l44_98e87f3811_15 = value_15
        value_17 = local_t2p_l39_f5e4bdac94_0
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = len(value_20.cells)
        value_22 = int(value_21) & ((1 << 64) - 1)
        value_23 = float(value_22)
        value_24 = value_23 != 1.0
        value_25 = value_24
        if not value_24:
            value_26 = local_t2p_l39_f5e4bdac94_0
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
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
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[6].get() if value_33._addressed & (1 << 6) else value_33._fields[6])
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = len(value_35.cells)
            value_37 = int(value_36) & ((1 << 64) - 1)
            value_38 = float(value_37)
            value_39 = value_38 != 0.0
            value_25 = value_39
        if value_25:
            value_40 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
        else:
            pass
        local_t2p_l45_43479e4ff3_40 = 0.0
        while True:
            value_42 = local_t2p_l44_98e87f3811_15
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
            value_45 = local_t2p_l42_cf6373f4d7_9
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = len(value_46.cells)
            value_48 = int(value_47) & ((1 << 64) - 1)
            value_49 = float(value_48)
            value_50 = value_44 < value_49
            value_51 = value_50
            if not value_51:
                break
            try:
                value_52 = local_t2p_l45_43479e4ff3_40
                value_53 = value_52 == 0.0
                if value_53:
                    value_54 = local_t2p_l44_98e87f3811_15
                    value_55 = fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b(state, value_54, True)
                else:
                    pass
                value_56 = local_t2p_l44_98e87f3811_15
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56._value if not value_56._state else value_56.get()
                value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                value_59 = local_t2p_l42_cf6373f4d7_9
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = len(value_60.cells)
                value_62 = int(value_61) & ((1 << 64) - 1)
                value_63 = float(value_62)
                value_64 = value_58 == value_63
                if value_64:
                    raise _Break()
                else:
                    pass
                value_65 = local_t2p_l42_cf6373f4d7_9
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65._value if not value_65._state else value_65.get()
                value_67 = local_t2p_l44_98e87f3811_15
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
                value_70 = value_69
                if math.isnan(value_70):
                    value_70 = 0
                elif math.isinf(value_70):
                    value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                else:
                    value_70 = int(value_70)
                value_71 = int(value_70) & ((1 << 64) - 1)
                if value_71 < 0 or value_71 >= len(value_66.cells):
                    raise PortableFault(1, None)
                value_72 = value_66.cells[value_71]
                value_72 = value_72._value if not value_72._state else value_72.get()
                value_73 = value_72 != 60.0
                if value_73:
                    value_74 = local_t2p_l45_43479e4ff3_40
                    value_75 = value_74 == 0.0
                    if value_75:
                        value_76 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                    else:
                        pass
                    value_77 = local_t2p_l39_f5e4bdac94_0
                    value_78 = local_t2p_l44_98e87f3811_15
                    value_79 = fn_t2p_rt_browser_namespace_ts_xmlText_3371_0622e82d56(state, value_78, 60.0, True)
                    value_80 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateText_1782__76331ba5d6(state, value_77, value_79, True)
                    local_t2p_l46_1d7e83e9bb_80 = value_80
                    value_82 = None
                    try:
                        value_84 = local_t2p_l39_f5e4bdac94_0
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84._value if not value_84._state else value_84.get()
                        value_86 = (value_85._fields[1].get() if value_85._addressed & (1 << 1) else value_85._fields[1])
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86._value if not value_86._state else value_86.get()
                        value_88 = local_t2p_l46_1d7e83e9bb_80
                        value_89 = value_88
                        if math.isnan(value_89):
                            value_89 = 0
                        elif math.isinf(value_89):
                            value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                        else:
                            value_89 = int(value_89)
                        value_90 = int(value_89) & ((1 << 64) - 1)
                        if value_90 < 0 or value_90 >= len(value_87.cells):
                            raise PortableFault(1, None)
                        value_91 = value_87.cells[value_90]
                        value_91 = value_91._value if not value_91._state else value_91.get()
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91._value if not value_91._state else value_91.get()
                        value_83 = value_92
                    except PortableFault as value_93:
                        value_82 = value_93
                        value_83 = None
                    value_94 = local_t2p_l45_43479e4ff3_40
                    if value_82 is not None:
                        raise value_82
                    value_83._cell(5).value = value_94
                    value_95 = local_t2p_l39_f5e4bdac94_0
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95._value if not value_95._state else value_95.get()
                    value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97._value if not value_97._state else value_97.get()
                    value_99 = local_t2p_l45_43479e4ff3_40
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
                    if value_102 is None:
                        raise PortableFault(1, None)
                    value_103 = value_102._value if not value_102._state else value_102.get()
                    value_104 = (value_103._fields[6].get() if value_103._addressed & (1 << 6) else value_103._fields[6])
                    if value_104 is None:
                        raise PortableFault(1, None)
                    value_105 = value_104._value if not value_104._state else value_104.get()
                    value_106 = local_t2p_l46_1d7e83e9bb_80
                    value_107 = value_105.capacity
                    try:
                        value_105.cells.append(_Cell(value_106))
                        value_108 = len(value_105.cells)
                        value_105.capacity = value_107 if value_108 <= value_107 else max(value_108, max(1, value_107 * 2))
                        if value_105.capacity != value_107:
                            value_105.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    raise _Continue()
                else:
                    pass
                value_109 = None
                try:
                    value_111 = local_t2p_l44_98e87f3811_15
                    if value_111 is None:
                        raise PortableFault(1, None)
                    value_112 = value_111._value if not value_111._state else value_111.get()
                    value_110 = value_112
                except PortableFault as value_113:
                    value_109 = value_113
                    value_110 = None
                value_114 = local_t2p_l44_98e87f3811_15
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = (value_115._fields[1].get() if value_115._addressed & (1 << 1) else value_115._fields[1])
                value_117 = value_116 + 1.0
                if value_109 is not None:
                    raise value_109
                value_110._cell(1).value = value_117
                value_118 = local_t2p_l44_98e87f3811_15
                if value_118 is None:
                    raise PortableFault(1, None)
                value_119 = value_118._value if not value_118._state else value_118.get()
                value_120 = (value_119._fields[1].get() if value_119._addressed & (1 << 1) else value_119._fields[1])
                value_121 = local_t2p_l42_cf6373f4d7_9
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121._value if not value_121._state else value_121.get()
                value_123 = len(value_122.cells)
                value_124 = int(value_123) & ((1 << 64) - 1)
                value_125 = float(value_124)
                value_126 = value_120 == value_125
                if value_126:
                    value_127 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                else:
                    pass
                value_128 = local_t2p_l42_cf6373f4d7_9
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128._value if not value_128._state else value_128.get()
                value_130 = local_t2p_l44_98e87f3811_15
                if value_130 is None:
                    raise PortableFault(1, None)
                value_131 = value_130._value if not value_130._state else value_130.get()
                value_132 = (value_131._fields[1].get() if value_131._addressed & (1 << 1) else value_131._fields[1])
                value_133 = value_132
                if math.isnan(value_133):
                    value_133 = 0
                elif math.isinf(value_133):
                    value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                else:
                    value_133 = int(value_133)
                value_134 = int(value_133) & ((1 << 64) - 1)
                if value_134 < 0 or value_134 >= len(value_129.cells):
                    raise PortableFault(1, None)
                value_135 = value_129.cells[value_134]
                value_135 = value_135._value if not value_135._state else value_135.get()
                value_136 = value_135 == 47.0
                if value_136:
                    value_137 = None
                    try:
                        value_139 = local_t2p_l44_98e87f3811_15
                        if value_139 is None:
                            raise PortableFault(1, None)
                        value_140 = value_139._value if not value_139._state else value_139.get()
                        value_138 = value_140
                    except PortableFault as value_141:
                        value_137 = value_141
                        value_138 = None
                    value_142 = local_t2p_l44_98e87f3811_15
                    if value_142 is None:
                        raise PortableFault(1, None)
                    value_143 = value_142._value if not value_142._state else value_142.get()
                    value_144 = (value_143._fields[1].get() if value_143._addressed & (1 << 1) else value_143._fields[1])
                    value_145 = value_144 + 1.0
                    if value_137 is not None:
                        raise value_137
                    value_138._cell(1).value = value_145
                    value_146 = local_t2p_l45_43479e4ff3_40
                    value_147 = value_146 == 0.0
                    value_148 = value_147
                    if not value_147:
                        value_149 = local_t2p_l44_98e87f3811_15
                        value_150 = fn_t2p_rt_browser_namespace_ts_xmlName_3016_ddf8e6ca20(state, value_149, True)
                        value_151 = local_t2p_l39_f5e4bdac94_0
                        if value_151 is None:
                            raise PortableFault(1, None)
                        value_152 = value_151._value if not value_151._state else value_151.get()
                        value_153 = (value_152._fields[1].get() if value_152._addressed & (1 << 1) else value_152._fields[1])
                        if value_153 is None:
                            raise PortableFault(1, None)
                        value_154 = value_153._value if not value_153._state else value_153.get()
                        value_155 = local_t2p_l45_43479e4ff3_40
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
                        if value_158 is None:
                            raise PortableFault(1, None)
                        value_159 = value_158._value if not value_158._state else value_158.get()
                        value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                        value_161 = value_150 != value_160
                        value_148 = value_161
                    if value_148:
                        value_162 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                    else:
                        pass
                    value_163 = local_t2p_l44_98e87f3811_15
                    value_164 = fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b(state, value_163, True)
                    value_165 = local_t2p_l44_98e87f3811_15
                    if value_165 is None:
                        raise PortableFault(1, None)
                    value_166 = value_165._value if not value_165._state else value_165.get()
                    value_167 = (value_166._fields[1].get() if value_166._addressed & (1 << 1) else value_166._fields[1])
                    value_168 = local_t2p_l42_cf6373f4d7_9
                    if value_168 is None:
                        raise PortableFault(1, None)
                    value_169 = value_168._value if not value_168._state else value_168.get()
                    value_170 = len(value_169.cells)
                    value_171 = int(value_170) & ((1 << 64) - 1)
                    value_172 = float(value_171)
                    value_173 = value_167 >= value_172
                    value_174 = value_173
                    if not value_173:
                        value_175 = local_t2p_l42_cf6373f4d7_9
                        if value_175 is None:
                            raise PortableFault(1, None)
                        value_176 = value_175._value if not value_175._state else value_175.get()
                        value_177 = local_t2p_l44_98e87f3811_15
                        if value_177 is None:
                            raise PortableFault(1, None)
                        value_178 = value_177._value if not value_177._state else value_177.get()
                        value_179 = (value_178._fields[1].get() if value_178._addressed & (1 << 1) else value_178._fields[1])
                        value_180 = value_179
                        if math.isnan(value_180):
                            value_180 = 0
                        elif math.isinf(value_180):
                            value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                        else:
                            value_180 = int(value_180)
                        value_181 = int(value_180) & ((1 << 64) - 1)
                        if value_181 < 0 or value_181 >= len(value_176.cells):
                            raise PortableFault(1, None)
                        value_182 = value_176.cells[value_181]
                        value_182 = value_182._value if not value_182._state else value_182.get()
                        value_183 = value_182 != 62.0
                        value_174 = value_183
                    if value_174:
                        value_184 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                    else:
                        pass
                    value_185 = None
                    try:
                        value_187 = local_t2p_l44_98e87f3811_15
                        if value_187 is None:
                            raise PortableFault(1, None)
                        value_188 = value_187._value if not value_187._state else value_187.get()
                        value_186 = value_188
                    except PortableFault as value_189:
                        value_185 = value_189
                        value_186 = None
                    value_190 = local_t2p_l44_98e87f3811_15
                    if value_190 is None:
                        raise PortableFault(1, None)
                    value_191 = value_190._value if not value_190._state else value_190.get()
                    value_192 = (value_191._fields[1].get() if value_191._addressed & (1 << 1) else value_191._fields[1])
                    value_193 = value_192 + 1.0
                    if value_185 is not None:
                        raise value_185
                    value_186._cell(1).value = value_193
                    value_194 = local_t2p_l39_f5e4bdac94_0
                    if value_194 is None:
                        raise PortableFault(1, None)
                    value_195 = value_194._value if not value_194._state else value_194.get()
                    value_196 = (value_195._fields[1].get() if value_195._addressed & (1 << 1) else value_195._fields[1])
                    if value_196 is None:
                        raise PortableFault(1, None)
                    value_197 = value_196._value if not value_196._state else value_196.get()
                    value_198 = local_t2p_l45_43479e4ff3_40
                    value_199 = value_198
                    if math.isnan(value_199):
                        value_199 = 0
                    elif math.isinf(value_199):
                        value_199 = ((1 << 64) - 1) if value_199 > 0 else 0
                    else:
                        value_199 = int(value_199)
                    value_200 = int(value_199) & ((1 << 64) - 1)
                    if value_200 < 0 or value_200 >= len(value_197.cells):
                        raise PortableFault(1, None)
                    value_201 = value_197.cells[value_200]
                    value_201 = value_201._value if not value_201._state else value_201.get()
                    if value_201 is None:
                        raise PortableFault(1, None)
                    value_202 = value_201._value if not value_201._state else value_201.get()
                    value_203 = (value_202._fields[5].get() if value_202._addressed & (1 << 5) else value_202._fields[5])
                    local_t2p_l45_43479e4ff3_40 = value_203
                    raise _Continue()
                else:
                    pass
                value_204 = local_t2p_l45_43479e4ff3_40
                value_205 = value_204 == 0.0
                value_206 = value_205
                if value_205:
                    value_207 = local_t2p_l39_f5e4bdac94_0
                    if value_207 is None:
                        raise PortableFault(1, None)
                    value_208 = value_207._value if not value_207._state else value_207.get()
                    value_209 = (value_208._fields[1].get() if value_208._addressed & (1 << 1) else value_208._fields[1])
                    if value_209 is None:
                        raise PortableFault(1, None)
                    value_210 = value_209._value if not value_209._state else value_209.get()
                    value_211 = 0.0
                    if math.isnan(value_211):
                        value_211 = 0
                    elif math.isinf(value_211):
                        value_211 = ((1 << 64) - 1) if value_211 > 0 else 0
                    else:
                        value_211 = int(value_211)
                    value_212 = int(value_211) & ((1 << 64) - 1)
                    if value_212 < 0 or value_212 >= len(value_210.cells):
                        raise PortableFault(1, None)
                    value_213 = value_210.cells[value_212]
                    value_213 = value_213._value if not value_213._state else value_213.get()
                    if value_213 is None:
                        raise PortableFault(1, None)
                    value_214 = value_213._value if not value_213._state else value_213.get()
                    value_215 = (value_214._fields[6].get() if value_214._addressed & (1 << 6) else value_214._fields[6])
                    if value_215 is None:
                        raise PortableFault(1, None)
                    value_216 = value_215._value if not value_215._state else value_215.get()
                    value_217 = len(value_216.cells)
                    value_218 = int(value_217) & ((1 << 64) - 1)
                    value_219 = float(value_218)
                    value_220 = value_219 != 0.0
                    value_206 = value_220
                if value_206:
                    value_221 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                else:
                    pass
                value_222 = local_t2p_l44_98e87f3811_15
                value_223 = fn_t2p_rt_browser_namespace_ts_xmlName_3016_ddf8e6ca20(state, value_222, True)
                local_t2p_l47_e24738c294_223 = value_223
                value_225 = local_t2p_l45_43479e4ff3_40
                value_226 = value_225 == 0.0
                value_227 = value_226
                if value_226:
                    value_228 = local_t2p_l47_e24738c294_223
                    value_229 = value_228 != "svg"
                    value_227 = value_229
                if value_227:
                    value_230 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                else:
                    pass
                value_231 = local_t2p_l39_f5e4bdac94_0
                value_232 = local_t2p_l47_e24738c294_223
                value_233 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6(state, value_231, value_232, "http://www.w3.org/2000/svg", True)
                local_t2p_l48_6e13c3f6c3_233 = value_233
                value_235 = local_t2p_l39_f5e4bdac94_0
                if value_235 is None:
                    raise PortableFault(1, None)
                value_236 = value_235._value if not value_235._state else value_235.get()
                value_237 = (value_236._fields[1].get() if value_236._addressed & (1 << 1) else value_236._fields[1])
                if value_237 is None:
                    raise PortableFault(1, None)
                value_238 = value_237._value if not value_237._state else value_237.get()
                value_239 = local_t2p_l48_6e13c3f6c3_233
                value_240 = value_239
                if math.isnan(value_240):
                    value_240 = 0
                elif math.isinf(value_240):
                    value_240 = ((1 << 64) - 1) if value_240 > 0 else 0
                else:
                    value_240 = int(value_240)
                value_241 = int(value_240) & ((1 << 64) - 1)
                if value_241 < 0 or value_241 >= len(value_238.cells):
                    raise PortableFault(1, None)
                value_242 = value_238.cells[value_241]
                value_242 = value_242._value if not value_242._state else value_242.get()
                local_t2p_l49_dfa465f779_242 = value_242
                value_244 = local_t2p_l45_43479e4ff3_40
                value_245 = value_244 != 0.0
                local_t2p_l50_a93244f920_245 = value_245
                local_t2p_l51_495981ac44_246 = False
                while True:
                    value_248 = True
                    if not value_248:
                        break
                    try:
                        value_249 = local_t2p_l44_98e87f3811_15
                        if value_249 is None:
                            raise PortableFault(1, None)
                        value_250 = value_249._value if not value_249._state else value_249.get()
                        value_251 = (value_250._fields[1].get() if value_250._addressed & (1 << 1) else value_250._fields[1])
                        local_t2p_l52_4223434bf1_251 = value_251
                        value_253 = local_t2p_l44_98e87f3811_15
                        value_254 = fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b(state, value_253, True)
                        value_255 = local_t2p_l44_98e87f3811_15
                        if value_255 is None:
                            raise PortableFault(1, None)
                        value_256 = value_255._value if not value_255._state else value_255.get()
                        value_257 = (value_256._fields[1].get() if value_256._addressed & (1 << 1) else value_256._fields[1])
                        value_258 = local_t2p_l42_cf6373f4d7_9
                        if value_258 is None:
                            raise PortableFault(1, None)
                        value_259 = value_258._value if not value_258._state else value_258.get()
                        value_260 = len(value_259.cells)
                        value_261 = int(value_260) & ((1 << 64) - 1)
                        value_262 = float(value_261)
                        value_263 = value_257 >= value_262
                        if value_263:
                            value_264 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                        else:
                            pass
                        value_265 = local_t2p_l42_cf6373f4d7_9
                        if value_265 is None:
                            raise PortableFault(1, None)
                        value_266 = value_265._value if not value_265._state else value_265.get()
                        value_267 = local_t2p_l44_98e87f3811_15
                        if value_267 is None:
                            raise PortableFault(1, None)
                        value_268 = value_267._value if not value_267._state else value_267.get()
                        value_269 = (value_268._fields[1].get() if value_268._addressed & (1 << 1) else value_268._fields[1])
                        value_270 = value_269
                        if math.isnan(value_270):
                            value_270 = 0
                        elif math.isinf(value_270):
                            value_270 = ((1 << 64) - 1) if value_270 > 0 else 0
                        else:
                            value_270 = int(value_270)
                        value_271 = int(value_270) & ((1 << 64) - 1)
                        if value_271 < 0 or value_271 >= len(value_266.cells):
                            raise PortableFault(1, None)
                        value_272 = value_266.cells[value_271]
                        value_272 = value_272._value if not value_272._state else value_272.get()
                        value_273 = value_272 == 47.0
                        if value_273:
                            local_t2p_l51_495981ac44_246 = True
                            value_274 = None
                            try:
                                value_276 = local_t2p_l44_98e87f3811_15
                                if value_276 is None:
                                    raise PortableFault(1, None)
                                value_277 = value_276._value if not value_276._state else value_276.get()
                                value_275 = value_277
                            except PortableFault as value_278:
                                value_274 = value_278
                                value_275 = None
                            value_279 = local_t2p_l44_98e87f3811_15
                            if value_279 is None:
                                raise PortableFault(1, None)
                            value_280 = value_279._value if not value_279._state else value_279.get()
                            value_281 = (value_280._fields[1].get() if value_280._addressed & (1 << 1) else value_280._fields[1])
                            value_282 = value_281 + 1.0
                            if value_274 is not None:
                                raise value_274
                            value_275._cell(1).value = value_282
                            raise _Break()
                        else:
                            pass
                        value_283 = local_t2p_l42_cf6373f4d7_9
                        if value_283 is None:
                            raise PortableFault(1, None)
                        value_284 = value_283._value if not value_283._state else value_283.get()
                        value_285 = local_t2p_l44_98e87f3811_15
                        if value_285 is None:
                            raise PortableFault(1, None)
                        value_286 = value_285._value if not value_285._state else value_285.get()
                        value_287 = (value_286._fields[1].get() if value_286._addressed & (1 << 1) else value_286._fields[1])
                        value_288 = value_287
                        if math.isnan(value_288):
                            value_288 = 0
                        elif math.isinf(value_288):
                            value_288 = ((1 << 64) - 1) if value_288 > 0 else 0
                        else:
                            value_288 = int(value_288)
                        value_289 = int(value_288) & ((1 << 64) - 1)
                        if value_289 < 0 or value_289 >= len(value_284.cells):
                            raise PortableFault(1, None)
                        value_290 = value_284.cells[value_289]
                        value_290 = value_290._value if not value_290._state else value_290.get()
                        value_291 = value_290 == 62.0
                        if value_291:
                            raise _Break()
                        else:
                            pass
                        value_292 = local_t2p_l52_4223434bf1_251
                        value_293 = local_t2p_l44_98e87f3811_15
                        if value_293 is None:
                            raise PortableFault(1, None)
                        value_294 = value_293._value if not value_293._state else value_293.get()
                        value_295 = (value_294._fields[1].get() if value_294._addressed & (1 << 1) else value_294._fields[1])
                        value_296 = value_292 == value_295
                        if value_296:
                            value_297 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                        else:
                            pass
                        value_298 = local_t2p_l44_98e87f3811_15
                        value_299 = fn_t2p_rt_browser_namespace_ts_xmlName_3016_ddf8e6ca20(state, value_298, True)
                        local_t2p_l53_5fc9cb59f5_299 = value_299
                        value_301 = local_t2p_l44_98e87f3811_15
                        value_302 = fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b(state, value_301, True)
                        value_303 = local_t2p_l44_98e87f3811_15
                        if value_303 is None:
                            raise PortableFault(1, None)
                        value_304 = value_303._value if not value_303._state else value_303.get()
                        value_305 = (value_304._fields[1].get() if value_304._addressed & (1 << 1) else value_304._fields[1])
                        value_306 = local_t2p_l42_cf6373f4d7_9
                        if value_306 is None:
                            raise PortableFault(1, None)
                        value_307 = value_306._value if not value_306._state else value_306.get()
                        value_308 = len(value_307.cells)
                        value_309 = int(value_308) & ((1 << 64) - 1)
                        value_310 = float(value_309)
                        value_311 = value_305 >= value_310
                        value_312 = value_311
                        if not value_311:
                            value_313 = local_t2p_l42_cf6373f4d7_9
                            if value_313 is None:
                                raise PortableFault(1, None)
                            value_314 = value_313._value if not value_313._state else value_313.get()
                            value_315 = local_t2p_l44_98e87f3811_15
                            if value_315 is None:
                                raise PortableFault(1, None)
                            value_316 = value_315._value if not value_315._state else value_315.get()
                            value_317 = (value_316._fields[1].get() if value_316._addressed & (1 << 1) else value_316._fields[1])
                            value_318 = value_317
                            if math.isnan(value_318):
                                value_318 = 0
                            elif math.isinf(value_318):
                                value_318 = ((1 << 64) - 1) if value_318 > 0 else 0
                            else:
                                value_318 = int(value_318)
                            value_319 = int(value_318) & ((1 << 64) - 1)
                            if value_319 < 0 or value_319 >= len(value_314.cells):
                                raise PortableFault(1, None)
                            value_320 = value_314.cells[value_319]
                            value_320 = value_320._value if not value_320._state else value_320.get()
                            value_321 = value_320 != 61.0
                            value_312 = value_321
                        if value_312:
                            value_322 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                        else:
                            pass
                        value_323 = None
                        try:
                            value_325 = local_t2p_l44_98e87f3811_15
                            if value_325 is None:
                                raise PortableFault(1, None)
                            value_326 = value_325._value if not value_325._state else value_325.get()
                            value_324 = value_326
                        except PortableFault as value_327:
                            value_323 = value_327
                            value_324 = None
                        value_328 = local_t2p_l44_98e87f3811_15
                        if value_328 is None:
                            raise PortableFault(1, None)
                        value_329 = value_328._value if not value_328._state else value_328.get()
                        value_330 = (value_329._fields[1].get() if value_329._addressed & (1 << 1) else value_329._fields[1])
                        value_331 = value_330 + 1.0
                        if value_323 is not None:
                            raise value_323
                        value_324._cell(1).value = value_331
                        value_332 = local_t2p_l44_98e87f3811_15
                        value_333 = fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b(state, value_332, True)
                        value_334 = local_t2p_l44_98e87f3811_15
                        if value_334 is None:
                            raise PortableFault(1, None)
                        value_335 = value_334._value if not value_334._state else value_334.get()
                        value_336 = (value_335._fields[1].get() if value_335._addressed & (1 << 1) else value_335._fields[1])
                        value_337 = local_t2p_l42_cf6373f4d7_9
                        if value_337 is None:
                            raise PortableFault(1, None)
                        value_338 = value_337._value if not value_337._state else value_337.get()
                        value_339 = len(value_338.cells)
                        value_340 = int(value_339) & ((1 << 64) - 1)
                        value_341 = float(value_340)
                        value_342 = value_336 >= value_341
                        if value_342:
                            value_343 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                        else:
                            pass
                        value_344 = local_t2p_l42_cf6373f4d7_9
                        if value_344 is None:
                            raise PortableFault(1, None)
                        value_345 = value_344._value if not value_344._state else value_344.get()
                        value_346 = local_t2p_l44_98e87f3811_15
                        if value_346 is None:
                            raise PortableFault(1, None)
                        value_347 = value_346._value if not value_346._state else value_346.get()
                        value_348 = (value_347._fields[1].get() if value_347._addressed & (1 << 1) else value_347._fields[1])
                        value_349 = value_348
                        if math.isnan(value_349):
                            value_349 = 0
                        elif math.isinf(value_349):
                            value_349 = ((1 << 64) - 1) if value_349 > 0 else 0
                        else:
                            value_349 = int(value_349)
                        value_350 = int(value_349) & ((1 << 64) - 1)
                        if value_350 < 0 or value_350 >= len(value_345.cells):
                            raise PortableFault(1, None)
                        value_351 = value_345.cells[value_350]
                        value_351 = value_351._value if not value_351._state else value_351.get()
                        local_t2p_l54_0591951947_351 = value_351
                        value_353 = local_t2p_l54_0591951947_351
                        value_354 = value_353 != 34.0
                        value_355 = value_354
                        if value_354:
                            value_356 = local_t2p_l54_0591951947_351
                            value_357 = value_356 != 39.0
                            value_355 = value_357
                        if value_355:
                            value_358 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                        else:
                            pass
                        value_359 = None
                        try:
                            value_361 = local_t2p_l44_98e87f3811_15
                            if value_361 is None:
                                raise PortableFault(1, None)
                            value_362 = value_361._value if not value_361._state else value_361.get()
                            value_360 = value_362
                        except PortableFault as value_363:
                            value_359 = value_363
                            value_360 = None
                        value_364 = local_t2p_l44_98e87f3811_15
                        if value_364 is None:
                            raise PortableFault(1, None)
                        value_365 = value_364._value if not value_364._state else value_364.get()
                        value_366 = (value_365._fields[1].get() if value_365._addressed & (1 << 1) else value_365._fields[1])
                        value_367 = value_366 + 1.0
                        if value_359 is not None:
                            raise value_359
                        value_360._cell(1).value = value_367
                        value_368 = local_t2p_l44_98e87f3811_15
                        value_369 = local_t2p_l54_0591951947_351
                        value_370 = fn_t2p_rt_browser_namespace_ts_xmlText_3371_0622e82d56(state, value_368, value_369, True)
                        local_t2p_l55_88de113ff7_370 = value_370
                        value_372 = local_t2p_l44_98e87f3811_15
                        if value_372 is None:
                            raise PortableFault(1, None)
                        value_373 = value_372._value if not value_372._state else value_372.get()
                        value_374 = (value_373._fields[1].get() if value_373._addressed & (1 << 1) else value_373._fields[1])
                        value_375 = local_t2p_l42_cf6373f4d7_9
                        if value_375 is None:
                            raise PortableFault(1, None)
                        value_376 = value_375._value if not value_375._state else value_375.get()
                        value_377 = len(value_376.cells)
                        value_378 = int(value_377) & ((1 << 64) - 1)
                        value_379 = float(value_378)
                        value_380 = value_374 >= value_379
                        if value_380:
                            value_381 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                        else:
                            pass
                        value_382 = None
                        try:
                            value_384 = local_t2p_l44_98e87f3811_15
                            if value_384 is None:
                                raise PortableFault(1, None)
                            value_385 = value_384._value if not value_384._state else value_384.get()
                            value_383 = value_385
                        except PortableFault as value_386:
                            value_382 = value_386
                            value_383 = None
                        value_387 = local_t2p_l44_98e87f3811_15
                        if value_387 is None:
                            raise PortableFault(1, None)
                        value_388 = value_387._value if not value_387._state else value_387.get()
                        value_389 = (value_388._fields[1].get() if value_388._addressed & (1 << 1) else value_388._fields[1])
                        value_390 = value_389 + 1.0
                        if value_382 is not None:
                            raise value_382
                        value_383._cell(1).value = value_390
                        value_391 = local_t2p_l53_5fc9cb59f5_299
                        value_392 = value_391 == "xmlns"
                        if value_392:
                            value_393 = local_t2p_l55_88de113ff7_370
                            value_394 = local_t2p_l49_dfa465f779_242
                            if value_394 is None:
                                raise PortableFault(1, None)
                            value_395 = value_394._value if not value_394._state else value_394.get()
                            value_396 = (value_395._fields[3].get() if value_395._addressed & (1 << 3) else value_395._fields[3])
                            value_397 = value_393 != value_396
                            if value_397:
                                value_398 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                            else:
                                pass
                            local_t2p_l50_a93244f920_245 = True
                        else:
                            pass
                        local_t2p_l56_3eec12e389_398 = 0.0
                        while True:
                            value_400 = local_t2p_l56_3eec12e389_398
                            value_401 = local_t2p_l49_dfa465f779_242
                            if value_401 is None:
                                raise PortableFault(1, None)
                            value_402 = value_401._value if not value_401._state else value_401.get()
                            value_403 = (value_402._fields[8].get() if value_402._addressed & (1 << 8) else value_402._fields[8])
                            if value_403 is None:
                                raise PortableFault(1, None)
                            value_404 = value_403._value if not value_403._state else value_403.get()
                            value_405 = len(value_404.cells)
                            value_406 = int(value_405) & ((1 << 64) - 1)
                            value_407 = float(value_406)
                            value_408 = value_400 < value_407
                            value_409 = value_408
                            if not value_409:
                                break
                            try:
                                value_410 = local_t2p_l49_dfa465f779_242
                                if value_410 is None:
                                    raise PortableFault(1, None)
                                value_411 = value_410._value if not value_410._state else value_410.get()
                                value_412 = (value_411._fields[8].get() if value_411._addressed & (1 << 8) else value_411._fields[8])
                                if value_412 is None:
                                    raise PortableFault(1, None)
                                value_413 = value_412._value if not value_412._state else value_412.get()
                                value_414 = local_t2p_l56_3eec12e389_398
                                value_415 = value_414
                                if math.isnan(value_415):
                                    value_415 = 0
                                elif math.isinf(value_415):
                                    value_415 = ((1 << 64) - 1) if value_415 > 0 else 0
                                else:
                                    value_415 = int(value_415)
                                value_416 = int(value_415) & ((1 << 64) - 1)
                                if value_416 < 0 or value_416 >= len(value_413.cells):
                                    raise PortableFault(1, None)
                                value_417 = value_413.cells[value_416]
                                value_417 = value_417._value if not value_417._state else value_417.get()
                                if value_417 is None:
                                    raise PortableFault(1, None)
                                value_418 = value_417._value if not value_417._state else value_417.get()
                                value_419 = (value_418._fields[0].get() if value_418._addressed & (1 << 0) else value_418._fields[0])
                                value_420 = local_t2p_l53_5fc9cb59f5_299
                                value_421 = value_419 == value_420
                                if value_421:
                                    def value_422():
                                        nonlocal local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l45_43479e4ff3_40, local_t2p_l47_e24738c294_223, local_t2p_l48_6e13c3f6c3_233, local_t2p_l50_a93244f920_245, local_t2p_l51_495981ac44_246, local_t2p_l52_4223434bf1_251, local_t2p_l53_5fc9cb59f5_299, local_t2p_l54_0591951947_351, local_t2p_l55_88de113ff7_370, local_t2p_l56_3eec12e389_398
                                        value_423 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                    value_422()
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_424 = local_t2p_l56_3eec12e389_398
                                value_425 = value_424 + 1.0
                                local_t2p_l56_3eec12e389_398 = value_425
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_426 = local_t2p_l49_dfa465f779_242
                        if value_426 is None:
                            raise PortableFault(1, None)
                        value_427 = value_426._value if not value_426._state else value_426.get()
                        value_428 = (value_427._fields[8].get() if value_427._addressed & (1 << 8) else value_427._fields[8])
                        if value_428 is None:
                            raise PortableFault(1, None)
                        value_429 = value_428._value if not value_428._state else value_428.get()
                        value_430 = local_t2p_l53_5fc9cb59f5_299
                        value_431 = local_t2p_l55_88de113ff7_370
                        value_432 = local_t2p_l53_5fc9cb59f5_299
                        value_433 = value_432 == "xmlns"
                        if value_433:
                            value_434 = "http://www.w3.org/2000/xmlns/"
                        else:
                            value_434 = ""
                        value_435 = unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomAttribute_33_69cce6807d(value_430, value_431, value_434, "", 0.0)
                        local_t2p_l57_b6d032597d_435 = _Cell(value_435)
                        value_437 = local_t2p_l57_b6d032597d_435
                        value_438 = value_437
                        value_439 = value_429.capacity
                        try:
                            value_429.cells.append(_Cell(value_438))
                            value_440 = len(value_429.cells)
                            value_429.capacity = value_439 if value_440 <= value_439 else max(value_440, max(1, value_439 * 2))
                            if value_429.capacity != value_439:
                                value_429.owner = object()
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
                value_441 = local_t2p_l50_a93244f920_245
                value_442 = not (value_441)
                value_443 = value_442
                if not value_442:
                    value_444 = local_t2p_l44_98e87f3811_15
                    if value_444 is None:
                        raise PortableFault(1, None)
                    value_445 = value_444._value if not value_444._state else value_444.get()
                    value_446 = (value_445._fields[1].get() if value_445._addressed & (1 << 1) else value_445._fields[1])
                    value_447 = local_t2p_l42_cf6373f4d7_9
                    if value_447 is None:
                        raise PortableFault(1, None)
                    value_448 = value_447._value if not value_447._state else value_447.get()
                    value_449 = len(value_448.cells)
                    value_450 = int(value_449) & ((1 << 64) - 1)
                    value_451 = float(value_450)
                    value_452 = value_446 >= value_451
                    value_443 = value_452
                value_453 = value_443
                if not value_443:
                    value_454 = local_t2p_l42_cf6373f4d7_9
                    if value_454 is None:
                        raise PortableFault(1, None)
                    value_455 = value_454._value if not value_454._state else value_454.get()
                    value_456 = local_t2p_l44_98e87f3811_15
                    if value_456 is None:
                        raise PortableFault(1, None)
                    value_457 = value_456._value if not value_456._state else value_456.get()
                    value_458 = (value_457._fields[1].get() if value_457._addressed & (1 << 1) else value_457._fields[1])
                    value_459 = value_458
                    if math.isnan(value_459):
                        value_459 = 0
                    elif math.isinf(value_459):
                        value_459 = ((1 << 64) - 1) if value_459 > 0 else 0
                    else:
                        value_459 = int(value_459)
                    value_460 = int(value_459) & ((1 << 64) - 1)
                    if value_460 < 0 or value_460 >= len(value_455.cells):
                        raise PortableFault(1, None)
                    value_461 = value_455.cells[value_460]
                    value_461 = value_461._value if not value_461._state else value_461.get()
                    value_462 = value_461 != 62.0
                    value_453 = value_462
                if value_453:
                    value_463 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                else:
                    pass
                value_464 = None
                try:
                    value_466 = local_t2p_l44_98e87f3811_15
                    if value_466 is None:
                        raise PortableFault(1, None)
                    value_467 = value_466._value if not value_466._state else value_466.get()
                    value_465 = value_467
                except PortableFault as value_468:
                    value_464 = value_468
                    value_465 = None
                value_469 = local_t2p_l44_98e87f3811_15
                if value_469 is None:
                    raise PortableFault(1, None)
                value_470 = value_469._value if not value_469._state else value_469.get()
                value_471 = (value_470._fields[1].get() if value_470._addressed & (1 << 1) else value_470._fields[1])
                value_472 = value_471 + 1.0
                if value_464 is not None:
                    raise value_464
                value_465._cell(1).value = value_472
                value_473 = local_t2p_l39_f5e4bdac94_0
                if value_473 is None:
                    raise PortableFault(1, None)
                value_474 = value_473._value if not value_473._state else value_473.get()
                value_475 = (value_474._fields[1].get() if value_474._addressed & (1 << 1) else value_474._fields[1])
                if value_475 is None:
                    raise PortableFault(1, None)
                value_476 = value_475._value if not value_475._state else value_475.get()
                value_477 = local_t2p_l45_43479e4ff3_40
                value_478 = value_477
                if math.isnan(value_478):
                    value_478 = 0
                elif math.isinf(value_478):
                    value_478 = ((1 << 64) - 1) if value_478 > 0 else 0
                else:
                    value_478 = int(value_478)
                value_479 = int(value_478) & ((1 << 64) - 1)
                if value_479 < 0 or value_479 >= len(value_476.cells):
                    raise PortableFault(1, None)
                value_480 = value_476.cells[value_479]
                value_480 = value_480._value if not value_480._state else value_480.get()
                if value_480 is None:
                    raise PortableFault(1, None)
                value_481 = value_480._value if not value_480._state else value_480.get()
                value_482 = (value_481._fields[6].get() if value_481._addressed & (1 << 6) else value_481._fields[6])
                if value_482 is None:
                    raise PortableFault(1, None)
                value_483 = value_482._value if not value_482._state else value_482.get()
                value_484 = local_t2p_l48_6e13c3f6c3_233
                value_485 = value_483.capacity
                try:
                    value_483.cells.append(_Cell(value_484))
                    value_486 = len(value_483.cells)
                    value_483.capacity = value_485 if value_486 <= value_485 else max(value_486, max(1, value_485 * 2))
                    if value_483.capacity != value_485:
                        value_483.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_487 = None
                try:
                    value_489 = local_t2p_l49_dfa465f779_242
                    if value_489 is None:
                        raise PortableFault(1, None)
                    value_490 = value_489._value if not value_489._state else value_489.get()
                    value_488 = value_490
                except PortableFault as value_491:
                    value_487 = value_491
                    value_488 = None
                value_492 = local_t2p_l45_43479e4ff3_40
                if value_487 is not None:
                    raise value_487
                value_488._cell(5).value = value_492
                value_493 = local_t2p_l51_495981ac44_246
                value_494 = not (value_493)
                if value_494:
                    value_495 = local_t2p_l48_6e13c3f6c3_233
                    local_t2p_l45_43479e4ff3_40 = value_495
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
        value_496 = local_t2p_l45_43479e4ff3_40
        value_497 = value_496 != 0.0
        value_498 = value_497
        if not value_497:
            value_499 = local_t2p_l39_f5e4bdac94_0
            if value_499 is None:
                raise PortableFault(1, None)
            value_500 = value_499._value if not value_499._state else value_499.get()
            value_501 = (value_500._fields[1].get() if value_500._addressed & (1 << 1) else value_500._fields[1])
            if value_501 is None:
                raise PortableFault(1, None)
            value_502 = value_501._value if not value_501._state else value_501.get()
            value_503 = 0.0
            if math.isnan(value_503):
                value_503 = 0
            elif math.isinf(value_503):
                value_503 = ((1 << 64) - 1) if value_503 > 0 else 0
            else:
                value_503 = int(value_503)
            value_504 = int(value_503) & ((1 << 64) - 1)
            if value_504 < 0 or value_504 >= len(value_502.cells):
                raise PortableFault(1, None)
            value_505 = value_502.cells[value_504]
            value_505 = value_505._value if not value_505._state else value_505.get()
            if value_505 is None:
                raise PortableFault(1, None)
            value_506 = value_505._value if not value_505._state else value_505.get()
            value_507 = (value_506._fields[6].get() if value_506._addressed & (1 << 6) else value_506._fields[6])
            if value_507 is None:
                raise PortableFault(1, None)
            value_508 = value_507._value if not value_507._state else value_507.get()
            value_509 = len(value_508.cells)
            value_510 = int(value_509) & ((1 << 64) - 1)
            value_511 = float(value_510)
            value_512 = value_511 != 1.0
            value_498 = value_512
        if value_498:
            value_513 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value
