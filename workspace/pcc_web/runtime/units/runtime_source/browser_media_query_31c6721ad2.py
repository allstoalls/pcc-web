# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_media_query_ts_JsBrowserM_c7938c7313(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6d656469615f71756572795f7473_s4a7342726f777365724d6564696151756572795f343831"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_media_721c9525ad(self):
        return self._cell(0)

    @property
    def _slot_light_99a7026172(self):
        return self._cell(1)

    @property
    def _slot_dark_e6bb5689be(self):
        return self._cell(2)

class Type_t2p_rt_browser_media_query_ts_Tokens_553_09e1c40526(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6d656469615f71756572795f7473_s546f6b656e735f353533"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(0)

    @property
    def _slot_at_b1d6b91b67(self):
        return self._cell(1)

    @property
    def _slot_valid_ec654fac95(self):
        return self._cell(2)

def fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
    try:
        value_4 = local_t2p_l0_f2d30b3280_0
        value_5 = local_t2p_l1_135d58562b_1
        value_6 = local_t2p_l2_2f5406a576_2
        value_7 = Type_t2p_rt_browser_media_query_ts_JsBrowserM_c7938c7313(value_4, value_5, value_6)
        local_t2p_l3_4724bf89c3_7 = _Cell(value_7)
        value_9 = local_t2p_l3_4724bf89c3_7
        value_10 = value_9
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_query_ts_tokens_722_f736242930 = False
def fn_t2p_rt_browser_media_query_ts_tokens_722_f736242930(state, local_t2p_l4_683efe3e44_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_query_ts_tokens_722_f736242930"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
    global _linked_fn_t2p_rt_browser_media_query_ts_tokens_722_f736242930, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_media_query_ts_tokens_722_f736242930:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_media_query_ts_tokens_722_f736242930 = True
    try:
        value_2 = local_t2p_l4_683efe3e44_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l5_b0cb50bf84_5 = _Cell(value_5)
        value_7 = local_t2p_l5_b0cb50bf84_5
        value_8 = value_7
        local_t2p_l6_67104717c4_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_10 = _Cell(value_10)
        value_12 = local_t2p_l7_cf2c831fd4_10
        value_13 = value_12
        local_t2p_l8_73d7c64049_13 = value_13
        local_t2p_l9_48b1474cb7_14 = 0.0
        while True:
            value_16 = local_t2p_l9_48b1474cb7_14
            value_17 = local_t2p_l6_67104717c4_8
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
                value_24 = local_t2p_l6_67104717c4_8
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l9_48b1474cb7_14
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
                local_t2p_l10_bfb1783f2d_29 = value_29
                value_31 = local_t2p_l10_bfb1783f2d_29
                value_32 = value_31 == 9.0
                value_33 = value_32
                if not value_32:
                    value_34 = local_t2p_l10_bfb1783f2d_29
                    value_35 = value_34 == 10.0
                    value_33 = value_35
                value_36 = value_33
                if not value_33:
                    value_37 = local_t2p_l10_bfb1783f2d_29
                    value_38 = value_37 == 12.0
                    value_36 = value_38
                value_39 = value_36
                if not value_36:
                    value_40 = local_t2p_l10_bfb1783f2d_29
                    value_41 = value_40 == 13.0
                    value_39 = value_41
                value_42 = value_39
                if not value_39:
                    value_43 = local_t2p_l10_bfb1783f2d_29
                    value_44 = value_43 == 32.0
                    value_42 = value_44
                if value_42:
                    value_45 = local_t2p_l9_48b1474cb7_14
                    value_46 = value_45 + 1.0
                    local_t2p_l9_48b1474cb7_14 = value_46
                    raise _Continue()
                else:
                    pass
                value_47 = local_t2p_l10_bfb1783f2d_29
                value_48 = value_47 == 40.0
                value_49 = value_48
                if not value_48:
                    value_50 = local_t2p_l10_bfb1783f2d_29
                    value_51 = value_50 == 41.0
                    value_49 = value_51
                value_52 = value_49
                if not value_49:
                    value_53 = local_t2p_l10_bfb1783f2d_29
                    value_54 = value_53 == 58.0
                    value_52 = value_54
                value_55 = value_52
                if not value_52:
                    value_56 = local_t2p_l10_bfb1783f2d_29
                    value_57 = value_56 == 44.0
                    value_55 = value_57
                if value_55:
                    value_58 = local_t2p_l8_73d7c64049_13
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58._value if not value_58._state else value_58.get()
                    value_60 = local_t2p_l6_67104717c4_8
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = local_t2p_l9_48b1474cb7_14
                    value_63 = value_62
                    if math.isnan(value_63):
                        value_63 = 0
                    elif math.isinf(value_63):
                        value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                    else:
                        value_63 = int(value_63)
                    value_64 = int(value_63) & ((1 << 64) - 1)
                    value_65 = local_t2p_l9_48b1474cb7_14
                    value_66 = value_65 + 1.0
                    value_67 = value_66
                    if math.isnan(value_67):
                        value_67 = 0
                    elif math.isinf(value_67):
                        value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                    else:
                        value_67 = int(value_67)
                    value_68 = int(value_67) & ((1 << 64) - 1)
                    if value_64 < 0 or value_68 < value_64 or value_68 > len(value_61.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_69 = bytearray()
                    for value_70 in range(value_64, value_68):
                        value_71 = value_61.cells[value_70]
                        value_71 = value_71._value if not value_71._state else value_71.get()
                        if not (0 <= value_71 <= 65535) or int(value_71) != value_71:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_72 = int(value_71)
                        value_69.append(value_72 & 255)
                        value_69.append(value_72 >> 8)
                    try:
                        value_73 = value_69.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_74 = value_59.capacity
                    try:
                        value_59.cells.append(_Cell(value_73))
                        value_75 = len(value_59.cells)
                        value_59.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                        if value_59.capacity != value_74:
                            value_59.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_76 = local_t2p_l9_48b1474cb7_14
                    value_77 = value_76 + 1.0
                    local_t2p_l9_48b1474cb7_14 = value_77
                    raise _Continue()
                else:
                    pass
                value_78 = local_t2p_l9_48b1474cb7_14
                local_t2p_l11_3de17e38ad_78 = value_78
                value_80 = local_t2p_l8_73d7c64049_13
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80._value if not value_80._state else value_80.get()
                value_82 = len(value_81.cells)
                value_83 = int(value_82) & ((1 << 64) - 1)
                value_84 = float(value_83)
                value_85 = value_84 >= 2.0
                value_86 = value_85
                if value_85:
                    value_87 = local_t2p_l8_73d7c64049_13
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87._value if not value_87._state else value_87.get()
                    value_89 = local_t2p_l8_73d7c64049_13
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89._value if not value_89._state else value_89.get()
                    value_91 = len(value_90.cells)
                    value_92 = int(value_91) & ((1 << 64) - 1)
                    value_93 = float(value_92)
                    value_94 = value_93 - 2.0
                    value_95 = value_94
                    if math.isnan(value_95):
                        value_95 = 0
                    elif math.isinf(value_95):
                        value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                    else:
                        value_95 = int(value_95)
                    value_96 = int(value_95) & ((1 << 64) - 1)
                    if value_96 < 0 or value_96 >= len(value_88.cells):
                        raise PortableFault(1, None)
                    value_97 = value_88.cells[value_96]
                    value_97 = value_97._value if not value_97._state else value_97.get()
                    value_98 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_97, True)
                    value_99 = value_98 == "resolution"
                    value_86 = value_99
                value_100 = value_86
                if value_86:
                    value_101 = local_t2p_l8_73d7c64049_13
                    if value_101 is None:
                        raise PortableFault(1, None)
                    value_102 = value_101._value if not value_101._state else value_101.get()
                    value_103 = local_t2p_l8_73d7c64049_13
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
                    value_112 = value_111 == ":"
                    value_100 = value_112
                local_t2p_l12_ce5cecb714_112 = value_100
                while True:
                    value_114 = local_t2p_l9_48b1474cb7_14
                    value_115 = local_t2p_l6_67104717c4_8
                    if value_115 is None:
                        raise PortableFault(1, None)
                    value_116 = value_115._value if not value_115._state else value_115.get()
                    value_117 = len(value_116.cells)
                    value_118 = int(value_117) & ((1 << 64) - 1)
                    value_119 = float(value_118)
                    value_120 = value_114 < value_119
                    value_121 = value_120
                    if not value_121:
                        break
                    try:
                        value_122 = local_t2p_l6_67104717c4_8
                        if value_122 is None:
                            raise PortableFault(1, None)
                        value_123 = value_122._value if not value_122._state else value_122.get()
                        value_124 = local_t2p_l9_48b1474cb7_14
                        value_125 = value_124
                        if math.isnan(value_125):
                            value_125 = 0
                        elif math.isinf(value_125):
                            value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                        else:
                            value_125 = int(value_125)
                        value_126 = int(value_125) & ((1 << 64) - 1)
                        if value_126 < 0 or value_126 >= len(value_123.cells):
                            raise PortableFault(1, None)
                        value_127 = value_123.cells[value_126]
                        value_127 = value_127._value if not value_127._state else value_127.get()
                        local_t2p_l13_7c5e0b83ce_127 = value_127
                        value_129 = local_t2p_l13_7c5e0b83ce_127
                        value_130 = value_129 >= 65.0
                        value_131 = value_130
                        if value_130:
                            value_132 = local_t2p_l13_7c5e0b83ce_127
                            value_133 = value_132 <= 90.0
                            value_131 = value_133
                        value_134 = value_131
                        if not value_131:
                            value_135 = local_t2p_l13_7c5e0b83ce_127
                            value_136 = value_135 >= 97.0
                            value_137 = value_136
                            if value_136:
                                value_138 = local_t2p_l13_7c5e0b83ce_127
                                value_139 = value_138 <= 122.0
                                value_137 = value_139
                            value_134 = value_137
                        value_140 = value_134
                        if not value_134:
                            value_141 = local_t2p_l13_7c5e0b83ce_127
                            value_142 = value_141 == 45.0
                            value_140 = value_142
                        value_143 = value_140
                        if not value_140:
                            value_144 = local_t2p_l13_7c5e0b83ce_127
                            value_145 = value_144 == 95.0
                            value_143 = value_145
                        value_146 = value_143
                        if not value_143:
                            value_147 = local_t2p_l12_ce5cecb714_112
                            value_148 = value_147
                            if value_147:
                                value_149 = local_t2p_l13_7c5e0b83ce_127
                                value_150 = value_149 >= 48.0
                                value_148 = value_150
                            value_151 = value_148
                            if value_148:
                                value_152 = local_t2p_l13_7c5e0b83ce_127
                                value_153 = value_152 <= 57.0
                                value_151 = value_153
                            value_146 = value_151
                        value_154 = not (value_146)
                        if value_154:
                            raise _Break()
                        else:
                            pass
                        value_155 = local_t2p_l9_48b1474cb7_14
                        value_156 = value_155 + 1.0
                        local_t2p_l9_48b1474cb7_14 = value_156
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
                value_157 = local_t2p_l9_48b1474cb7_14
                value_158 = local_t2p_l11_3de17e38ad_78
                value_159 = value_157 == value_158
                if value_159:
                    value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: media query token/feature is outside the qualified browser grammar", True)
                    value_161 = _Vector([], 0)
                    local_t2p_l14_1e0578a88a_161 = _Cell(value_161)
                    value_163 = local_t2p_l14_1e0578a88a_161
                    value_164 = value_163
                    value_165 = Type_t2p_rt_browser_media_query_ts_Tokens_553_09e1c40526(value_164, 0.0, False)
                    local_t2p_l15_c11a0aeb31_165 = _Cell(value_165)
                    value_167 = local_t2p_l15_c11a0aeb31_165
                    value_168 = value_167
                    return value_168
                else:
                    pass
                value_169 = local_t2p_l8_73d7c64049_13
                if value_169 is None:
                    raise PortableFault(1, None)
                value_170 = value_169._value if not value_169._state else value_169.get()
                value_171 = local_t2p_l6_67104717c4_8
                if value_171 is None:
                    raise PortableFault(1, None)
                value_172 = value_171._value if not value_171._state else value_171.get()
                value_173 = local_t2p_l11_3de17e38ad_78
                value_174 = value_173
                if math.isnan(value_174):
                    value_174 = 0
                elif math.isinf(value_174):
                    value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                else:
                    value_174 = int(value_174)
                value_175 = int(value_174) & ((1 << 64) - 1)
                value_176 = local_t2p_l9_48b1474cb7_14
                value_177 = value_176
                if math.isnan(value_177):
                    value_177 = 0
                elif math.isinf(value_177):
                    value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                else:
                    value_177 = int(value_177)
                value_178 = int(value_177) & ((1 << 64) - 1)
                if value_175 < 0 or value_178 < value_175 or value_178 > len(value_172.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_179 = bytearray()
                for value_180 in range(value_175, value_178):
                    value_181 = value_172.cells[value_180]
                    value_181 = value_181._value if not value_181._state else value_181.get()
                    if not (0 <= value_181 <= 65535) or int(value_181) != value_181:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_182 = int(value_181)
                    value_179.append(value_182 & 255)
                    value_179.append(value_182 >> 8)
                try:
                    value_183 = value_179.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_184 = value_170.capacity
                try:
                    value_170.cells.append(_Cell(value_183))
                    value_185 = len(value_170.cells)
                    value_170.capacity = value_184 if value_185 <= value_184 else max(value_185, max(1, value_184 * 2))
                    if value_170.capacity != value_184:
                        value_170.owner = object()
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
        value_186 = local_t2p_l8_73d7c64049_13
        value_187 = Type_t2p_rt_browser_media_query_ts_Tokens_553_09e1c40526(value_186, 0.0, True)
        local_t2p_l16_0ee134e0ea_187 = _Cell(value_187)
        value_189 = local_t2p_l16_0ee134e0ea_187
        value_190 = value_189
        return value_190
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba = False
def fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, local_t2p_l17_abcbcd630c_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
    global _linked_fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba:
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba = True
    try:
        value_2 = local_t2p_l17_abcbcd630c_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        value_5 = local_t2p_l17_abcbcd630c_0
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
        if value_12:
            value_14 = local_t2p_l17_abcbcd630c_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = local_t2p_l17_abcbcd630c_0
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
            value_24 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_23, True)
            value_13 = value_24
        else:
            value_13 = ""
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, local_t2p_l18_8601e4b9fd_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
    try:
        value_2 = local_t2p_l18_8601e4b9fd_0
        value_3 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_2, True)
        local_t2p_l19_4c1a73dcb3_3 = value_3
        value_5 = None
        try:
            value_7 = local_t2p_l18_8601e4b9fd_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = local_t2p_l18_8601e4b9fd_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
        value_13 = value_12 + 1.0
        if value_5 is not None:
            raise value_5
        value_6._cell(1).value = value_13
        value_14 = local_t2p_l19_4c1a73dcb3_3
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_media_query_ts_original_1_ccaab7501a(state, local_t2p_l20_414de710bd_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_media_query_ts_original_1_ccaab7501a"
    if not _by_value:
        local_t2p_l20_414de710bd_0 = local_t2p_l20_414de710bd_0._value if not local_t2p_l20_414de710bd_0._state else local_t2p_l20_414de710bd_0.get()
    try:
        value_2 = local_t2p_l20_414de710bd_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        value_5 = local_t2p_l20_414de710bd_0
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
        if value_12:
            value_14 = local_t2p_l20_414de710bd_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = local_t2p_l20_414de710bd_0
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
            value_13 = value_23
        else:
            value_13 = ""
        local_t2p_l21_5df930dc86_23 = value_13
        value_25 = None
        try:
            value_27 = local_t2p_l20_414de710bd_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_26 = value_28
        except PortableFault as value_29:
            value_25 = value_29
            value_26 = None
        value_30 = local_t2p_l20_414de710bd_0
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
        value_33 = value_32 + 1.0
        if value_25 is not None:
            raise value_25
        value_26._cell(1).value = value_33
        value_34 = local_t2p_l21_5df930dc86_23
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_query_ts_feature_18_8b5a264647 = False
def fn_t2p_rt_browser_media_query_ts_feature_18_8b5a264647(state, local_t2p_l22_ac72df1520_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_query_ts_feature_18_8b5a264647"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
    global _linked_fn_t2p_rt_browser_media_query_ts_feature_18_8b5a264647, unit_3e8550d7330a, unit_978244ecfe9e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_media_query_ts_feature_18_8b5a264647:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_media_query_ts_feature_18_8b5a264647 = True
    try:
        value_2 = local_t2p_l22_ac72df1520_0
        value_3 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_2, True)
        value_4 = value_3 != "("
        if value_4:
            value_5 = None
            try:
                value_7 = local_t2p_l22_ac72df1520_0
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7._value if not value_7._state else value_7.get()
                value_6 = value_8
            except PortableFault as value_9:
                value_5 = value_9
                value_6 = None
            if value_5 is not None:
                raise value_5
            value_6._cell(2).value = False
            value_10 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "not all", False, False, True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l22_ac72df1520_0
        value_12 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_11, True)
        value_13 = value_12 == ")"
        if value_13:
            value_14 = local_t2p_l22_ac72df1520_0
            value_15 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_14, True)
            value_16 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "()", False, False, True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l22_ac72df1520_0
        value_18 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_17, True)
        local_t2p_l23_70c7383ef8_18 = value_18
        value_20 = local_t2p_l23_70c7383ef8_18
        value_21 = value_20 == ""
        value_22 = value_21
        if not value_21:
            value_23 = local_t2p_l23_70c7383ef8_18
            value_24 = value_23 == ")"
            value_22 = value_24
        value_25 = value_22
        if not value_22:
            value_26 = local_t2p_l23_70c7383ef8_18
            value_27 = value_26 == "("
            value_25 = value_27
        value_28 = value_25
        if not value_25:
            value_29 = local_t2p_l23_70c7383ef8_18
            value_30 = value_29 == ","
            value_28 = value_30
        value_31 = value_28
        if not value_28:
            value_32 = local_t2p_l23_70c7383ef8_18
            value_33 = value_32 == ":"
            value_31 = value_33
        if value_31:
            value_34 = None
            try:
                value_36 = local_t2p_l22_ac72df1520_0
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_35 = value_37
            except PortableFault as value_38:
                value_34 = value_38
                value_35 = None
            if value_34 is not None:
                raise value_34
            value_35._cell(2).value = False
            value_39 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "not all", False, False, True)
            return value_39
        else:
            pass
        value_40 = local_t2p_l23_70c7383ef8_18
        value_41 = value_40 != "prefers-color-scheme"
        if value_41:
            value_42 = local_t2p_l22_ac72df1520_0
            value_43 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_42, True)
            value_44 = value_43 == ":"
            if value_44:
                value_45 = local_t2p_l22_ac72df1520_0
                value_46 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_45, True)
                value_47 = local_t2p_l22_ac72df1520_0
                value_48 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_47, True)
                local_t2p_l24_80c640f929_48 = value_48
                value_50 = local_t2p_l23_70c7383ef8_18
                value_51 = local_t2p_l24_80c640f929_48
                value_52 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_2ba2b1cb8f(state, value_50, value_51, True)
                local_t2p_l25_e68f9c066f_52 = value_52
                value_54 = local_t2p_l25_e68f9c066f_52
                value_55 = value_54 >= 0.0
                value_56 = value_55
                if value_55:
                    value_57 = local_t2p_l22_ac72df1520_0
                    value_58 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_57, True)
                    value_59 = value_58 == ")"
                    value_56 = value_59
                if value_56:
                    value_60 = local_t2p_l23_70c7383ef8_18
                    value_61 = "(" + value_60
                    value_62 = value_61 + ": "
                    value_63 = local_t2p_l24_80c640f929_48
                    value_64 = value_62 + value_63
                    value_65 = value_64 + ")"
                    value_66 = local_t2p_l25_e68f9c066f_52
                    value_67 = value_66 == 1.0
                    value_68 = local_t2p_l25_e68f9c066f_52
                    value_69 = value_68 == 1.0
                    value_70 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, value_65, value_67, value_69, True)
                    return value_70
                else:
                    pass
            else:
                pass
            value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: media feature needs original evaluation and serialization admission", True)
            value_72 = None
            try:
                value_74 = local_t2p_l22_ac72df1520_0
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74._value if not value_74._state else value_74.get()
                value_73 = value_75
            except PortableFault as value_76:
                value_72 = value_76
                value_73 = None
            if value_72 is not None:
                raise value_72
            value_73._cell(2).value = False
            value_77 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "", False, False, True)
            return value_77
        else:
            pass
        value_78 = local_t2p_l22_ac72df1520_0
        value_79 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_78, True)
        value_80 = value_79 == ")"
        if value_80:
            value_81 = local_t2p_l22_ac72df1520_0
            value_82 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_81, True)
            value_83 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "(prefers-color-scheme)", True, True, True)
            return value_83
        else:
            pass
        value_84 = local_t2p_l22_ac72df1520_0
        value_85 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_84, True)
        value_86 = value_85 != ":"
        if value_86:
            value_87 = None
            try:
                value_89 = local_t2p_l22_ac72df1520_0
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89._value if not value_89._state else value_89.get()
                value_88 = value_90
            except PortableFault as value_91:
                value_87 = value_91
                value_88 = None
            if value_87 is not None:
                raise value_87
            value_88._cell(2).value = False
            value_92 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "not all", False, False, True)
            return value_92
        else:
            pass
        value_93 = local_t2p_l22_ac72df1520_0
        value_94 = fn_t2p_rt_browser_media_query_ts_original_1_ccaab7501a(state, value_93, True)
        local_t2p_l26_3953cfda15_94 = value_94
        value_96 = local_t2p_l26_3953cfda15_94
        value_97 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_96, True)
        local_t2p_l27_bbe1d21ecf_97 = value_97
        value_99 = local_t2p_l27_bbe1d21ecf_97
        value_100 = value_99 == "dark"
        value_101 = value_100
        if not value_100:
            value_102 = local_t2p_l27_bbe1d21ecf_97
            value_103 = value_102 == "light"
            value_101 = value_103
        if value_101:
            value_105 = local_t2p_l27_bbe1d21ecf_97
            value_104 = value_105
        else:
            value_106 = local_t2p_l26_3953cfda15_94
            value_104 = value_106
        local_t2p_l28_fa5f01525c_106 = value_104
        value_108 = local_t2p_l22_ac72df1520_0
        value_109 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_108, True)
        value_110 = value_109 != ")"
        value_111 = value_110
        if not value_110:
            value_112 = local_t2p_l28_fa5f01525c_106
            value_113 = value_112 == ""
            value_111 = value_113
        value_114 = value_111
        if not value_111:
            value_115 = local_t2p_l28_fa5f01525c_106
            value_116 = value_115 == "("
            value_114 = value_116
        value_117 = value_114
        if not value_114:
            value_118 = local_t2p_l28_fa5f01525c_106
            value_119 = value_118 == ","
            value_117 = value_119
        value_120 = value_117
        if not value_117:
            value_121 = local_t2p_l28_fa5f01525c_106
            value_122 = value_121 == ":"
            value_120 = value_122
        if value_120:
            value_123 = None
            try:
                value_125 = local_t2p_l22_ac72df1520_0
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125._value if not value_125._state else value_125.get()
                value_124 = value_126
            except PortableFault as value_127:
                value_123 = value_127
                value_124 = None
            if value_123 is not None:
                raise value_123
            value_124._cell(2).value = False
            value_128 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "not all", False, False, True)
            return value_128
        else:
            pass
        value_129 = local_t2p_l28_fa5f01525c_106
        value_130 = "(prefers-color-scheme: " + value_129
        value_131 = value_130 + ")"
        value_132 = local_t2p_l28_fa5f01525c_106
        value_133 = value_132 == "light"
        value_134 = local_t2p_l28_fa5f01525c_106
        value_135 = value_134 == "dark"
        value_136 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, value_131, value_133, value_135, True)
        return value_136
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_query_ts_query_2941_8ea7973333 = False
def fn_t2p_rt_browser_media_query_ts_query_2941_8ea7973333(state, local_t2p_l29_4c5d1997b2_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_query_ts_query_2941_8ea7973333"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
    global _linked_fn_t2p_rt_browser_media_query_ts_query_2941_8ea7973333, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_media_query_ts_query_2941_8ea7973333:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_media_query_ts_query_2941_8ea7973333 = True
    try:
        local_t2p_l30_f4b3324412_1 = ""
        value_3 = local_t2p_l29_4c5d1997b2_0
        value_4 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_3, True)
        value_5 = value_4 == "not"
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l29_4c5d1997b2_0
            value_8 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_7, True)
            value_9 = value_8 == "only"
            value_6 = value_9
        if value_6:
            value_10 = local_t2p_l29_4c5d1997b2_0
            value_11 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_10, True)
            local_t2p_l30_f4b3324412_1 = value_11
        else:
            pass
        value_12 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "", True, True, True)
        local_t2p_l31_c45a39a612_12 = _Cell(value_12)
        local_t2p_l32_adacdc6612_13 = False
        local_t2p_l33_2273933e52_14 = False
        value_16 = local_t2p_l29_4c5d1997b2_0
        value_17 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_16, True)
        value_18 = value_17 != "("
        if value_18:
            value_19 = local_t2p_l29_4c5d1997b2_0
            value_20 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_19, True)
            local_t2p_l34_ff37ecc8ca_20 = value_20
            local_t2p_l32_adacdc6612_13 = True
            value_22 = local_t2p_l34_ff37ecc8ca_20
            value_23 = value_22 == ""
            value_24 = value_23
            if not value_23:
                value_25 = local_t2p_l34_ff37ecc8ca_20
                value_26 = value_25 == ","
                value_24 = value_26
            value_27 = value_24
            if not value_24:
                value_28 = local_t2p_l34_ff37ecc8ca_20
                value_29 = value_28 == ")"
                value_27 = value_29
            value_30 = value_27
            if not value_27:
                value_31 = local_t2p_l34_ff37ecc8ca_20
                value_32 = value_31 == ":"
                value_30 = value_32
            value_33 = value_30
            if not value_30:
                value_34 = local_t2p_l34_ff37ecc8ca_20
                value_35 = value_34 == "not"
                value_33 = value_35
            value_36 = value_33
            if not value_33:
                value_37 = local_t2p_l34_ff37ecc8ca_20
                value_38 = value_37 == "only"
                value_36 = value_38
            value_39 = value_36
            if not value_36:
                value_40 = local_t2p_l34_ff37ecc8ca_20
                value_41 = value_40 == "and"
                value_39 = value_41
            value_42 = value_39
            if not value_39:
                value_43 = local_t2p_l34_ff37ecc8ca_20
                value_44 = value_43 == "or"
                value_42 = value_44
            if value_42:
                value_45 = None
                try:
                    value_47 = local_t2p_l29_4c5d1997b2_0
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_46 = value_48
                except PortableFault as value_49:
                    value_45 = value_49
                    value_46 = None
                if value_45 is not None:
                    raise value_45
                value_46._cell(2).value = False
                value_50 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "not all", False, False, True)
                return value_50
            else:
                pass
            value_51 = local_t2p_l34_ff37ecc8ca_20
            value_52 = local_t2p_l34_ff37ecc8ca_20
            value_53 = value_52 == "all"
            value_54 = value_53
            if not value_53:
                value_55 = local_t2p_l34_ff37ecc8ca_20
                value_56 = value_55 == "screen"
                value_54 = value_56
            value_57 = local_t2p_l34_ff37ecc8ca_20
            value_58 = value_57 == "all"
            value_59 = value_58
            if not value_58:
                value_60 = local_t2p_l34_ff37ecc8ca_20
                value_61 = value_60 == "screen"
                value_59 = value_61
            value_62 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, value_51, value_54, value_59, True)
            local_t2p_l31_c45a39a612_12._value = value_62
            local_t2p_l31_c45a39a612_12._state = 0
        else:
            value_63 = local_t2p_l29_4c5d1997b2_0
            value_64 = fn_t2p_rt_browser_media_query_ts_feature_18_8b5a264647(state, value_63, True)
            local_t2p_l31_c45a39a612_12._value = value_64
            local_t2p_l31_c45a39a612_12._state = 0
            value_65 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
            value_68 = not (value_67)
            value_69 = value_68
            if value_68:
                value_70 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70._value if not value_70._state else value_70.get()
                value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                value_73 = not (value_72)
                value_69 = value_73
            local_t2p_l33_2273933e52_14 = value_69
        value_74 = local_t2p_l32_adacdc6612_13
        value_75 = not (value_74)
        value_76 = value_75
        if value_75:
            value_77 = local_t2p_l30_f4b3324412_1
            value_78 = value_77 == "only"
            value_76 = value_78
        if value_76:
            value_79 = None
            try:
                value_81 = local_t2p_l29_4c5d1997b2_0
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81._value if not value_81._state else value_81.get()
                value_80 = value_82
            except PortableFault as value_83:
                value_79 = value_83
                value_80 = None
            if value_79 is not None:
                raise value_79
            value_80._cell(2).value = False
            value_84 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "not all", False, False, True)
            return value_84
        else:
            pass
        local_t2p_l35_b2aa569bbd_84 = ""
        while True:
            value_86 = local_t2p_l29_4c5d1997b2_0
            value_87 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_86, True)
            value_88 = value_87 == "and"
            value_89 = value_88
            if not value_88:
                value_90 = local_t2p_l29_4c5d1997b2_0
                value_91 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_90, True)
                value_92 = value_91 == "or"
                value_89 = value_92
            value_93 = value_89
            if not value_93:
                break
            try:
                value_94 = local_t2p_l32_adacdc6612_13
                value_95 = not (value_94)
                value_96 = value_95
                if value_95:
                    value_97 = local_t2p_l30_f4b3324412_1
                    value_98 = value_97 == "not"
                    value_96 = value_98
                if value_96:
                    value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: media negation grouping needs its original grammar", True)
                    value_100 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "", False, False, True)
                    return value_100
                else:
                    pass
                value_101 = local_t2p_l29_4c5d1997b2_0
                value_102 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_101, True)
                local_t2p_l36_817f2a98e4_102 = value_102
                value_104 = local_t2p_l32_adacdc6612_13
                value_105 = value_104
                if value_104:
                    value_106 = local_t2p_l36_817f2a98e4_102
                    value_107 = value_106 != "and"
                    value_105 = value_107
                value_108 = value_105
                if not value_105:
                    value_109 = local_t2p_l35_b2aa569bbd_84
                    value_110 = value_109 != ""
                    value_111 = value_110
                    if value_110:
                        value_112 = local_t2p_l36_817f2a98e4_102
                        value_113 = local_t2p_l35_b2aa569bbd_84
                        value_114 = value_112 != value_113
                        value_111 = value_114
                    value_108 = value_111
                if value_108:
                    value_115 = None
                    try:
                        value_117 = local_t2p_l29_4c5d1997b2_0
                        if value_117 is None:
                            raise PortableFault(1, None)
                        value_118 = value_117._value if not value_117._state else value_117.get()
                        value_116 = value_118
                    except PortableFault as value_119:
                        value_115 = value_119
                        value_116 = None
                    if value_115 is not None:
                        raise value_115
                    value_116._cell(2).value = False
                    value_120 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "not all", False, False, True)
                    return value_120
                else:
                    pass
                value_121 = local_t2p_l36_817f2a98e4_102
                local_t2p_l35_b2aa569bbd_84 = value_121
                value_122 = local_t2p_l29_4c5d1997b2_0
                value_123 = fn_t2p_rt_browser_media_query_ts_feature_18_8b5a264647(state, value_122, True)
                local_t2p_l37_91a9f6584d_123 = value_123
                value_125 = local_t2p_l37_91a9f6584d_123
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125._value if not value_125._state else value_125.get()
                value_127 = (value_126._fields[1].get() if value_126._addressed & (1 << 1) else value_126._fields[1])
                value_128 = not (value_127)
                value_129 = value_128
                if value_128:
                    value_130 = local_t2p_l37_91a9f6584d_123
                    if value_130 is None:
                        raise PortableFault(1, None)
                    value_131 = value_130._value if not value_130._state else value_130.get()
                    value_132 = (value_131._fields[2].get() if value_131._addressed & (1 << 2) else value_131._fields[2])
                    value_133 = not (value_132)
                    value_129 = value_133
                if value_129:
                    local_t2p_l33_2273933e52_14 = True
                else:
                    pass
                value_134 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
                if value_134 is None:
                    raise PortableFault(1, None)
                value_135 = value_134._value if not value_134._state else value_134.get()
                value_136 = (value_135._fields[0].get() if value_135._addressed & (1 << 0) else value_135._fields[0])
                value_137 = value_136 + " "
                value_138 = local_t2p_l36_817f2a98e4_102
                value_139 = value_137 + value_138
                value_140 = value_139 + " "
                value_141 = local_t2p_l37_91a9f6584d_123
                if value_141 is None:
                    raise PortableFault(1, None)
                value_142 = value_141._value if not value_141._state else value_141.get()
                value_143 = (value_142._fields[0].get() if value_142._addressed & (1 << 0) else value_142._fields[0])
                value_144 = value_140 + value_143
                value_145 = local_t2p_l36_817f2a98e4_102
                value_146 = value_145 == "and"
                if value_146:
                    value_148 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
                    if value_148 is None:
                        raise PortableFault(1, None)
                    value_149 = value_148._value if not value_148._state else value_148.get()
                    value_150 = (value_149._fields[1].get() if value_149._addressed & (1 << 1) else value_149._fields[1])
                    value_151 = value_150
                    if value_150:
                        value_152 = local_t2p_l37_91a9f6584d_123
                        if value_152 is None:
                            raise PortableFault(1, None)
                        value_153 = value_152._value if not value_152._state else value_152.get()
                        value_154 = (value_153._fields[1].get() if value_153._addressed & (1 << 1) else value_153._fields[1])
                        value_151 = value_154
                    value_147 = value_151
                else:
                    value_155 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
                    if value_155 is None:
                        raise PortableFault(1, None)
                    value_156 = value_155._value if not value_155._state else value_155.get()
                    value_157 = (value_156._fields[1].get() if value_156._addressed & (1 << 1) else value_156._fields[1])
                    value_158 = value_157
                    if not value_157:
                        value_159 = local_t2p_l37_91a9f6584d_123
                        if value_159 is None:
                            raise PortableFault(1, None)
                        value_160 = value_159._value if not value_159._state else value_159.get()
                        value_161 = (value_160._fields[1].get() if value_160._addressed & (1 << 1) else value_160._fields[1])
                        value_158 = value_161
                    value_147 = value_158
                value_162 = local_t2p_l36_817f2a98e4_102
                value_163 = value_162 == "and"
                if value_163:
                    value_165 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
                    if value_165 is None:
                        raise PortableFault(1, None)
                    value_166 = value_165._value if not value_165._state else value_165.get()
                    value_167 = (value_166._fields[2].get() if value_166._addressed & (1 << 2) else value_166._fields[2])
                    value_168 = value_167
                    if value_167:
                        value_169 = local_t2p_l37_91a9f6584d_123
                        if value_169 is None:
                            raise PortableFault(1, None)
                        value_170 = value_169._value if not value_169._state else value_169.get()
                        value_171 = (value_170._fields[2].get() if value_170._addressed & (1 << 2) else value_170._fields[2])
                        value_168 = value_171
                    value_164 = value_168
                else:
                    value_172 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
                    if value_172 is None:
                        raise PortableFault(1, None)
                    value_173 = value_172._value if not value_172._state else value_172.get()
                    value_174 = (value_173._fields[2].get() if value_173._addressed & (1 << 2) else value_173._fields[2])
                    value_175 = value_174
                    if not value_174:
                        value_176 = local_t2p_l37_91a9f6584d_123
                        if value_176 is None:
                            raise PortableFault(1, None)
                        value_177 = value_176._value if not value_176._state else value_176.get()
                        value_178 = (value_177._fields[2].get() if value_177._addressed & (1 << 2) else value_177._fields[2])
                        value_175 = value_178
                    value_164 = value_175
                value_179 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, value_144, value_147, value_164, True)
                local_t2p_l31_c45a39a612_12._value = value_179
                local_t2p_l31_c45a39a612_12._state = 0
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
        value_180 = local_t2p_l30_f4b3324412_1
        value_181 = value_180 == "not"
        value_182 = value_181
        if value_181:
            value_183 = local_t2p_l33_2273933e52_14
            value_182 = value_183
        if value_182:
            value_184 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: negation of an unknown media condition needs its original three-valued semantics", True)
        else:
            pass
        value_185 = local_t2p_l30_f4b3324412_1
        value_186 = value_185 != ""
        if value_186:
            value_187 = local_t2p_l30_f4b3324412_1
            value_188 = value_187 + " "
            value_189 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
            if value_189 is None:
                raise PortableFault(1, None)
            value_190 = value_189._value if not value_189._state else value_189.get()
            value_191 = (value_190._fields[0].get() if value_190._addressed & (1 << 0) else value_190._fields[0])
            value_192 = value_188 + value_191
            value_193 = local_t2p_l30_f4b3324412_1
            value_194 = value_193 == "not"
            if value_194:
                value_196 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
                if value_196 is None:
                    raise PortableFault(1, None)
                value_197 = value_196._value if not value_196._state else value_196.get()
                value_198 = (value_197._fields[1].get() if value_197._addressed & (1 << 1) else value_197._fields[1])
                value_199 = not (value_198)
                value_195 = value_199
            else:
                value_200 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
                if value_200 is None:
                    raise PortableFault(1, None)
                value_201 = value_200._value if not value_200._state else value_200.get()
                value_202 = (value_201._fields[1].get() if value_201._addressed & (1 << 1) else value_201._fields[1])
                value_195 = value_202
            value_203 = local_t2p_l30_f4b3324412_1
            value_204 = value_203 == "not"
            if value_204:
                value_206 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
                if value_206 is None:
                    raise PortableFault(1, None)
                value_207 = value_206._value if not value_206._state else value_206.get()
                value_208 = (value_207._fields[2].get() if value_207._addressed & (1 << 2) else value_207._fields[2])
                value_209 = not (value_208)
                value_205 = value_209
            else:
                value_210 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
                if value_210 is None:
                    raise PortableFault(1, None)
                value_211 = value_210._value if not value_210._state else value_210.get()
                value_212 = (value_211._fields[2].get() if value_211._addressed & (1 << 2) else value_211._fields[2])
                value_205 = value_212
            value_213 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, value_192, value_195, value_205, True)
            local_t2p_l31_c45a39a612_12._value = value_213
            local_t2p_l31_c45a39a612_12._state = 0
        else:
            pass
        value_214 = local_t2p_l31_c45a39a612_12._value if not local_t2p_l31_c45a39a612_12._state else local_t2p_l31_c45a39a612_12.get()
        return value_214
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_media_query_ts_jsBrowserP_1dcc9998b7(state, local_t2p_l38_1ba6fabe56_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_query_ts_jsBrowserP_1dcc9998b7"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
    try:
        value_2 = local_t2p_l38_1ba6fabe56_0
        value_3 = fn_t2p_rt_browser_media_query_ts_tokens_722_f736242930(state, value_2, True)
        local_t2p_l39_f5e4bdac94_3 = value_3
        value_5 = local_t2p_l39_f5e4bdac94_3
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
        value_12 = value_11 == 0.0
        if value_12:
            value_13 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "", True, True, True)
            return value_13
        else:
            pass
        local_t2p_l40_8779ef86a9_13 = ""
        local_t2p_l41_2e65edf862_14 = False
        local_t2p_l42_cf6373f4d7_15 = False
        while True:
            value_17 = local_t2p_l39_f5e4bdac94_3
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
            value_20 = local_t2p_l39_f5e4bdac94_3
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_19 < value_26
            value_28 = value_27
            if not value_28:
                break
            try:
                value_29 = None
                try:
                    value_31 = local_t2p_l39_f5e4bdac94_3
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_30 = value_32
                except PortableFault as value_33:
                    value_29 = value_33
                    value_30 = None
                if value_29 is not None:
                    raise value_29
                value_30._cell(2).value = True
                value_34 = local_t2p_l39_f5e4bdac94_3
                value_35 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_34, True)
                value_36 = value_35 == ","
                if value_36:
                    value_38 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "not all", False, False, True)
                    value_37 = value_38
                else:
                    value_39 = local_t2p_l39_f5e4bdac94_3
                    value_40 = fn_t2p_rt_browser_media_query_ts_query_2941_8ea7973333(state, value_39, True)
                    value_37 = value_40
                local_t2p_l43_afdf41e8b9_40 = _Cell(value_37)
                value_42 = local_t2p_l39_f5e4bdac94_3
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                value_45 = not (value_44)
                value_46 = value_45
                if not value_45:
                    value_47 = local_t2p_l39_f5e4bdac94_3
                    value_48 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_47, True)
                    value_49 = value_48 != ""
                    value_50 = value_49
                    if value_49:
                        value_51 = local_t2p_l39_f5e4bdac94_3
                        value_52 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_51, True)
                        value_53 = value_52 != ","
                        value_50 = value_53
                    value_46 = value_50
                if value_46:
                    while True:
                        value_54 = local_t2p_l39_f5e4bdac94_3
                        value_55 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_54, True)
                        value_56 = value_55 != ""
                        value_57 = value_56
                        if value_56:
                            value_58 = local_t2p_l39_f5e4bdac94_3
                            value_59 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_58, True)
                            value_60 = value_59 != ","
                            value_57 = value_60
                        value_61 = value_57
                        if not value_61:
                            break
                        try:
                            value_62 = local_t2p_l39_f5e4bdac94_3
                            value_63 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_62, True)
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
                    value_64 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, "not all", False, False, True)
                    local_t2p_l43_afdf41e8b9_40._value = value_64
                    local_t2p_l43_afdf41e8b9_40._state = 0
                else:
                    pass
                value_65 = local_t2p_l40_8779ef86a9_13
                value_66 = local_t2p_l40_8779ef86a9_13
                value_67 = value_66 == ""
                if value_67:
                    value_68 = ""
                else:
                    value_68 = ", "
                value_69 = local_t2p_l43_afdf41e8b9_40._value if not local_t2p_l43_afdf41e8b9_40._state else local_t2p_l43_afdf41e8b9_40.get()
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                value_72 = value_68 + value_71
                value_73 = value_65 + value_72
                local_t2p_l40_8779ef86a9_13 = value_73
                value_74 = local_t2p_l41_2e65edf862_14
                value_75 = value_74
                if not value_74:
                    value_76 = local_t2p_l43_afdf41e8b9_40._value if not local_t2p_l43_afdf41e8b9_40._state else local_t2p_l43_afdf41e8b9_40.get()
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76._value if not value_76._state else value_76.get()
                    value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                    value_75 = value_78
                local_t2p_l41_2e65edf862_14 = value_75
                value_79 = local_t2p_l42_cf6373f4d7_15
                value_80 = value_79
                if not value_79:
                    value_81 = local_t2p_l43_afdf41e8b9_40._value if not local_t2p_l43_afdf41e8b9_40._state else local_t2p_l43_afdf41e8b9_40.get()
                    if value_81 is None:
                        raise PortableFault(1, None)
                    value_82 = value_81._value if not value_81._state else value_81.get()
                    value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                    value_80 = value_83
                local_t2p_l42_cf6373f4d7_15 = value_80
                value_84 = local_t2p_l39_f5e4bdac94_3
                value_85 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_84, True)
                value_86 = value_85 == ","
                if value_86:
                    value_87 = local_t2p_l39_f5e4bdac94_3
                    value_88 = fn_t2p_rt_browser_media_query_ts_take_1661__053e0c078d(state, value_87, True)
                    value_89 = local_t2p_l39_f5e4bdac94_3
                    value_90 = fn_t2p_rt_browser_media_query_ts_peek_1562__99a46246ba(state, value_89, True)
                    value_91 = value_90 == ""
                    if value_91:
                        value_92 = local_t2p_l40_8779ef86a9_13
                        value_93 = value_92 + ", not all"
                        local_t2p_l40_8779ef86a9_13 = value_93
                        raise _Break()
                    else:
                        pass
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
        value_94 = local_t2p_l40_8779ef86a9_13
        value_95 = local_t2p_l41_2e65edf862_14
        value_96 = local_t2p_l42_cf6373f4d7_15
        value_97 = fn_t2p_rt_browser_media_query_ts_node_620___fde3a3978f(state, value_94, value_95, value_96, True)
        return value_97
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
