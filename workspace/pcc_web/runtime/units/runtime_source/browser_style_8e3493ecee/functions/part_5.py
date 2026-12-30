# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b = False
def fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b(state, local_t2p_l1_135d58562b_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b, unit_6246d272c105
    if not _linked_fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        _linked_fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        value_3 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_gridAxis_1955____f6f21b95ae(state, value_2, True)
        value_4 = value_3
        if not value_3:
            value_5 = local_t2p_l1_135d58562b_0
            value_6 = value_5 == "grid-area"
            value_4 = value_6
        value_7 = value_4
        if not value_4:
            value_8 = local_t2p_l1_135d58562b_0
            value_9 = value_8 == "grid-column-start"
            value_7 = value_9
        value_10 = value_7
        if not value_7:
            value_11 = local_t2p_l1_135d58562b_0
            value_12 = value_11 == "grid-column-end"
            value_10 = value_12
        value_13 = value_10
        if not value_10:
            value_14 = local_t2p_l1_135d58562b_0
            value_15 = value_14 == "grid-row-start"
            value_13 = value_15
        value_16 = value_13
        if not value_13:
            value_17 = local_t2p_l1_135d58562b_0
            value_18 = value_17 == "grid-row-end"
            value_16 = value_18
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43 = False
def fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43(state, local_t2p_l432_a407c87dff_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43"
    if not _by_value:
        local_t2p_l432_a407c87dff_0 = local_t2p_l432_a407c87dff_0._value if not local_t2p_l432_a407c87dff_0._state else local_t2p_l432_a407c87dff_0.get()
    global _linked_fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43, unit_9c9d60352db0
    if not _linked_fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        _linked_fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43 = True
    try:
        value_2 = local_t2p_l432_a407c87dff_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l433_9754cc4ce1_5 = _Cell(value_5)
        value_7 = local_t2p_l433_9754cc4ce1_5
        value_8 = value_7
        local_t2p_l434_82ee72bd7a_8 = value_8
        value_10 = local_t2p_l434_82ee72bd7a_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 >= 19.0
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l434_82ee72bd7a_8
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = local_t2p_l434_82ee72bd7a_8
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_23 - 19.0
            value_25 = value_24
            if math.isnan(value_25):
                value_25 = 0
            elif math.isinf(value_25):
                value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
            else:
                value_25 = int(value_25)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = local_t2p_l434_82ee72bd7a_8
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = len(value_28.cells)
            value_30 = int(value_29) & ((1 << 64) - 1)
            value_31 = float(value_30)
            value_32 = value_31
            if math.isnan(value_32):
                value_32 = 0
            elif math.isinf(value_32):
                value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
            else:
                value_32 = int(value_32)
            value_33 = int(value_32) & ((1 << 64) - 1)
            if value_26 < 0 or value_33 < value_26 or value_33 > len(value_18.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_34 = bytearray()
            for value_35 in range(value_26, value_33):
                value_36 = value_18.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                if not (0 <= value_36 <= 65535) or int(value_36) != value_36:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_37 = int(value_36)
                value_34.append(value_37 & 255)
                value_34.append(value_37 >> 8)
            try:
                value_38 = value_34.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_39 = value_38 == "::-webkit-scrollbar"
            value_16 = value_39
        if value_16:
            return "::-webkit-scrollbar"
        else:
            pass
        value_40 = local_t2p_l434_82ee72bd7a_8
        value_41 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_surfaceRelation__fa5a47c0d6(state, value_40, True)
        value_42 = value_41 + 1.0
        local_t2p_l435_db9aa165d2_42 = value_42
        value_44 = local_t2p_l435_db9aa165d2_42
        value_45 = local_t2p_l434_82ee72bd7a_8
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = len(value_46.cells)
        value_48 = int(value_47) & ((1 << 64) - 1)
        value_49 = float(value_48)
        value_50 = value_44 >= value_49
        if value_50:
            return ""
        else:
            pass
        value_51 = local_t2p_l434_82ee72bd7a_8
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = local_t2p_l435_db9aa165d2_42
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
        value_57 = value_56 == 58.0
        if value_57:
            value_58 = local_t2p_l432_a407c87dff_0
            value_59 = value_58 == ":root"
            value_60 = value_59
            if not value_59:
                value_61 = local_t2p_l432_a407c87dff_0
                value_62 = value_61 == ":scope"
                value_60 = value_62
            if value_60:
                return ":root"
            else:
                pass
            value_63 = local_t2p_l434_82ee72bd7a_8
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = local_t2p_l435_db9aa165d2_42
            value_66 = value_65
            if math.isnan(value_66):
                value_66 = 0
            elif math.isinf(value_66):
                value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
            else:
                value_66 = int(value_66)
            value_67 = int(value_66) & ((1 << 64) - 1)
            value_68 = local_t2p_l434_82ee72bd7a_8
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = len(value_69.cells)
            value_71 = int(value_70) & ((1 << 64) - 1)
            value_72 = float(value_71)
            value_73 = value_72
            if math.isnan(value_73):
                value_73 = 0
            elif math.isinf(value_73):
                value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
            else:
                value_73 = int(value_73)
            value_74 = int(value_73) & ((1 << 64) - 1)
            if value_67 < 0 or value_74 < value_67 or value_74 > len(value_64.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_75 = bytearray()
            for value_76 in range(value_67, value_74):
                value_77 = value_64.cells[value_76]
                value_77 = value_77._value if not value_77._state else value_77.get()
                if not (0 <= value_77 <= 65535) or int(value_77) != value_77:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_78 = int(value_77)
                value_75.append(value_78 & 255)
                value_75.append(value_78 >> 8)
            try:
                value_79 = value_75.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            local_t2p_l436_f9299e6a57_79 = value_79
            value_81 = local_t2p_l436_f9299e6a57_79
            value_82 = value_81 == ":empty"
            value_83 = value_82
            if not value_82:
                value_84 = local_t2p_l436_f9299e6a57_79
                value_85 = value_84 == ":disabled"
                value_83 = value_85
            value_86 = value_83
            if not value_83:
                value_87 = local_t2p_l436_f9299e6a57_79
                value_88 = value_87 == ":enabled"
                value_86 = value_88
            value_89 = value_86
            if not value_86:
                value_90 = local_t2p_l435_db9aa165d2_42
                value_91 = value_90 + 7.0
                value_92 = local_t2p_l434_82ee72bd7a_8
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_94 = len(value_93.cells)
                value_95 = int(value_94) & ((1 << 64) - 1)
                value_96 = float(value_95)
                value_97 = value_91 <= value_96
                value_98 = value_97
                if value_97:
                    value_99 = local_t2p_l434_82ee72bd7a_8
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99._value if not value_99._state else value_99.get()
                    value_101 = local_t2p_l435_db9aa165d2_42
                    value_102 = value_101
                    if math.isnan(value_102):
                        value_102 = 0
                    elif math.isinf(value_102):
                        value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                    else:
                        value_102 = int(value_102)
                    value_103 = int(value_102) & ((1 << 64) - 1)
                    value_104 = local_t2p_l435_db9aa165d2_42
                    value_105 = value_104 + 7.0
                    value_106 = value_105
                    if math.isnan(value_106):
                        value_106 = 0
                    elif math.isinf(value_106):
                        value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                    else:
                        value_106 = int(value_106)
                    value_107 = int(value_106) & ((1 << 64) - 1)
                    if value_103 < 0 or value_107 < value_103 or value_107 > len(value_100.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_108 = bytearray()
                    for value_109 in range(value_103, value_107):
                        value_110 = value_100.cells[value_109]
                        value_110 = value_110._value if not value_110._state else value_110.get()
                        if not (0 <= value_110 <= 65535) or int(value_110) != value_110:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_111 = int(value_110)
                        value_108.append(value_111 & 255)
                        value_108.append(value_111 >> 8)
                    try:
                        value_112 = value_108.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_113 = value_112 == ":where("
                    value_98 = value_113
                value_89 = value_98
            if value_89:
                return "*"
            else:
                pass
            return ""
        else:
            pass
        value_114 = local_t2p_l434_82ee72bd7a_8
        if value_114 is None:
            raise PortableFault(1, None)
        value_115 = value_114._value if not value_114._state else value_114.get()
        value_116 = local_t2p_l435_db9aa165d2_42
        value_117 = value_116
        if math.isnan(value_117):
            value_117 = 0
        elif math.isinf(value_117):
            value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
        else:
            value_117 = int(value_117)
        value_118 = int(value_117) & ((1 << 64) - 1)
        if value_118 < 0 or value_118 >= len(value_115.cells):
            raise PortableFault(1, None)
        value_119 = value_115.cells[value_118]
        value_119 = value_119._value if not value_119._state else value_119.get()
        value_120 = value_119 == 42.0
        if value_120:
            return "*"
        else:
            pass
        value_121 = local_t2p_l435_db9aa165d2_42
        value_122 = value_121 + 1.0
        local_t2p_l437_889804e607_122 = value_122
        while True:
            value_124 = local_t2p_l437_889804e607_122
            value_125 = local_t2p_l434_82ee72bd7a_8
            if value_125 is None:
                raise PortableFault(1, None)
            value_126 = value_125._value if not value_125._state else value_125.get()
            value_127 = len(value_126.cells)
            value_128 = int(value_127) & ((1 << 64) - 1)
            value_129 = float(value_128)
            value_130 = value_124 < value_129
            value_131 = value_130
            if value_130:
                value_132 = local_t2p_l434_82ee72bd7a_8
                if value_132 is None:
                    raise PortableFault(1, None)
                value_133 = value_132._value if not value_132._state else value_132.get()
                value_134 = local_t2p_l437_889804e607_122
                value_135 = value_134
                if math.isnan(value_135):
                    value_135 = 0
                elif math.isinf(value_135):
                    value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                else:
                    value_135 = int(value_135)
                value_136 = int(value_135) & ((1 << 64) - 1)
                if value_136 < 0 or value_136 >= len(value_133.cells):
                    raise PortableFault(1, None)
                value_137 = value_133.cells[value_136]
                value_137 = value_137._value if not value_137._state else value_137.get()
                value_138 = value_137 != 46.0
                value_131 = value_138
            value_139 = value_131
            if value_131:
                value_140 = local_t2p_l434_82ee72bd7a_8
                if value_140 is None:
                    raise PortableFault(1, None)
                value_141 = value_140._value if not value_140._state else value_140.get()
                value_142 = local_t2p_l437_889804e607_122
                value_143 = value_142
                if math.isnan(value_143):
                    value_143 = 0
                elif math.isinf(value_143):
                    value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                else:
                    value_143 = int(value_143)
                value_144 = int(value_143) & ((1 << 64) - 1)
                if value_144 < 0 or value_144 >= len(value_141.cells):
                    raise PortableFault(1, None)
                value_145 = value_141.cells[value_144]
                value_145 = value_145._value if not value_145._state else value_145.get()
                value_146 = value_145 != 35.0
                value_139 = value_146
            value_147 = value_139
            if value_139:
                value_148 = local_t2p_l434_82ee72bd7a_8
                if value_148 is None:
                    raise PortableFault(1, None)
                value_149 = value_148._value if not value_148._state else value_148.get()
                value_150 = local_t2p_l437_889804e607_122
                value_151 = value_150
                if math.isnan(value_151):
                    value_151 = 0
                elif math.isinf(value_151):
                    value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
                else:
                    value_151 = int(value_151)
                value_152 = int(value_151) & ((1 << 64) - 1)
                if value_152 < 0 or value_152 >= len(value_149.cells):
                    raise PortableFault(1, None)
                value_153 = value_149.cells[value_152]
                value_153 = value_153._value if not value_153._state else value_153.get()
                value_154 = value_153 != 91.0
                value_147 = value_154
            value_155 = value_147
            if value_147:
                value_156 = local_t2p_l434_82ee72bd7a_8
                if value_156 is None:
                    raise PortableFault(1, None)
                value_157 = value_156._value if not value_156._state else value_156.get()
                value_158 = local_t2p_l437_889804e607_122
                value_159 = value_158
                if math.isnan(value_159):
                    value_159 = 0
                elif math.isinf(value_159):
                    value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                else:
                    value_159 = int(value_159)
                value_160 = int(value_159) & ((1 << 64) - 1)
                if value_160 < 0 or value_160 >= len(value_157.cells):
                    raise PortableFault(1, None)
                value_161 = value_157.cells[value_160]
                value_161 = value_161._value if not value_161._state else value_161.get()
                value_162 = value_161 != 58.0
                value_155 = value_162
            value_163 = value_155
            if value_155:
                value_164 = local_t2p_l434_82ee72bd7a_8
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164._value if not value_164._state else value_164.get()
                value_166 = local_t2p_l437_889804e607_122
                value_167 = value_166
                if math.isnan(value_167):
                    value_167 = 0
                elif math.isinf(value_167):
                    value_167 = ((1 << 64) - 1) if value_167 > 0 else 0
                else:
                    value_167 = int(value_167)
                value_168 = int(value_167) & ((1 << 64) - 1)
                if value_168 < 0 or value_168 >= len(value_165.cells):
                    raise PortableFault(1, None)
                value_169 = value_165.cells[value_168]
                value_169 = value_169._value if not value_169._state else value_169.get()
                value_170 = value_169 != 61.0
                value_163 = value_170
            value_171 = value_163
            if value_163:
                value_172 = local_t2p_l434_82ee72bd7a_8
                if value_172 is None:
                    raise PortableFault(1, None)
                value_173 = value_172._value if not value_172._state else value_172.get()
                value_174 = local_t2p_l437_889804e607_122
                value_175 = value_174
                if math.isnan(value_175):
                    value_175 = 0
                elif math.isinf(value_175):
                    value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
                else:
                    value_175 = int(value_175)
                value_176 = int(value_175) & ((1 << 64) - 1)
                if value_176 < 0 or value_176 >= len(value_173.cells):
                    raise PortableFault(1, None)
                value_177 = value_173.cells[value_176]
                value_177 = value_177._value if not value_177._state else value_177.get()
                value_178 = value_177 != 93.0
                value_171 = value_178
            value_179 = value_171
            if not value_179:
                break
            try:
                value_180 = local_t2p_l437_889804e607_122
                value_181 = value_180 + 1.0
                local_t2p_l437_889804e607_122 = value_181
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
        value_182 = local_t2p_l434_82ee72bd7a_8
        if value_182 is None:
            raise PortableFault(1, None)
        value_183 = value_182._value if not value_182._state else value_182.get()
        value_184 = local_t2p_l435_db9aa165d2_42
        value_185 = value_184
        if math.isnan(value_185):
            value_185 = 0
        elif math.isinf(value_185):
            value_185 = ((1 << 64) - 1) if value_185 > 0 else 0
        else:
            value_185 = int(value_185)
        value_186 = int(value_185) & ((1 << 64) - 1)
        value_187 = local_t2p_l437_889804e607_122
        value_188 = value_187
        if math.isnan(value_188):
            value_188 = 0
        elif math.isinf(value_188):
            value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
        else:
            value_188 = int(value_188)
        value_189 = int(value_188) & ((1 << 64) - 1)
        if value_186 < 0 or value_189 < value_186 or value_189 > len(value_183.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_190 = bytearray()
        for value_191 in range(value_186, value_189):
            value_192 = value_183.cells[value_191]
            value_192 = value_192._value if not value_192._state else value_192.get()
            if not (0 <= value_192 <= 65535) or int(value_192) != value_192:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_193 = int(value_192)
            value_190.append(value_193 & 255)
            value_190.append(value_193 >> 8)
        try:
            value_194 = value_190.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_194
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d(state, local_t2p_l521_fb7dbd9e24_0) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d, unit_2287a2607fec
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_7 as unit_2287a2607fec
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d = True
    try:
        value_2 = unit_2287a2607fec.fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a(state)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786(state, local_t2p_l549_ee579b0f4e_0, local_t2p_l550_f2642d36b1_1, local_t2p_l551_4aa9d21e64_2, local_t2p_l552_26016538c9_3, local_t2p_l553_2a47907632_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786"
    if not _by_value:
        local_t2p_l549_ee579b0f4e_0 = local_t2p_l549_ee579b0f4e_0._value if not local_t2p_l549_ee579b0f4e_0._state else local_t2p_l549_ee579b0f4e_0.get()
        local_t2p_l550_f2642d36b1_1 = local_t2p_l550_f2642d36b1_1._value if not local_t2p_l550_f2642d36b1_1._state else local_t2p_l550_f2642d36b1_1.get()
        local_t2p_l551_4aa9d21e64_2 = local_t2p_l551_4aa9d21e64_2._value if not local_t2p_l551_4aa9d21e64_2._state else local_t2p_l551_4aa9d21e64_2.get()
        local_t2p_l552_26016538c9_3 = local_t2p_l552_26016538c9_3._value if not local_t2p_l552_26016538c9_3._state else local_t2p_l552_26016538c9_3.get()
        local_t2p_l553_2a47907632_4 = local_t2p_l553_2a47907632_4._value if not local_t2p_l553_2a47907632_4._state else local_t2p_l553_2a47907632_4.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786, unit_557cc4ea44b0, unit_5d0161522735, unit_a3f5c78ce292, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_ca9d0aa8d6b4, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_4 as unit_5d0161522735
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786 = True
    try:
        value_6 = local_t2p_l550_f2642d36b1_1
        value_7 = local_t2p_l552_26016538c9_3
        value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_6, value_7, "Element", True)
        local_t2p_l554_0f472eb6b2_8 = value_8
        value_10 = local_t2p_l550_f2642d36b1_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = local_t2p_l554_0f472eb6b2_8
        value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_12, value_13, True)
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
        value_17 = local_t2p_l551_4aa9d21e64_2
        value_18 = value_16 != value_17
        if value_18:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l552_26016538c9_3
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "style", True)
        local_t2p_l555_dfdcbc3755_21 = value_21
        value_23 = local_t2p_l549_ee579b0f4e_0
        value_24 = local_t2p_l549_ee579b0f4e_0
        value_25 = local_t2p_l555_dfdcbc3755_21
        value_26 = unit_5d0161522735.fn_t2p_rt_browser_style_ts_state_10496____82d5921842(state, value_24, value_25, True)
        value_27 = local_t2p_l553_2a47907632_4
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = 0.0
        if math.isnan(value_29):
            value_29 = 0
        elif math.isinf(value_29):
            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
        else:
            value_29 = int(value_29)
        value_30 = int(value_29) & ((1 << 64) - 1)
        if value_30 < 0 or value_30 >= len(value_28.cells):
            raise PortableFault(1, None)
        value_31 = value_28.cells[value_30]
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5(state, value_23, value_26, value_31, True)
        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9(state, local_t2p_l621_978a7447ec_0, local_t2p_l622_45ac3b43a3_1, local_t2p_l623_9ee99d117b_2, local_t2p_l624_a8286437f2_3, local_t2p_l625_0c37b66775_4, local_t2p_l626_61cc1c48af_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9"
    if not _by_value:
        local_t2p_l621_978a7447ec_0 = local_t2p_l621_978a7447ec_0._value if not local_t2p_l621_978a7447ec_0._state else local_t2p_l621_978a7447ec_0.get()
        local_t2p_l622_45ac3b43a3_1 = local_t2p_l622_45ac3b43a3_1._value if not local_t2p_l622_45ac3b43a3_1._state else local_t2p_l622_45ac3b43a3_1.get()
        local_t2p_l623_9ee99d117b_2 = local_t2p_l623_9ee99d117b_2._value if not local_t2p_l623_9ee99d117b_2._state else local_t2p_l623_9ee99d117b_2.get()
        local_t2p_l624_a8286437f2_3 = local_t2p_l624_a8286437f2_3._value if not local_t2p_l624_a8286437f2_3._state else local_t2p_l624_a8286437f2_3.get()
        local_t2p_l625_0c37b66775_4 = local_t2p_l625_0c37b66775_4._value if not local_t2p_l625_0c37b66775_4._state else local_t2p_l625_0c37b66775_4.get()
        local_t2p_l626_61cc1c48af_5 = local_t2p_l626_61cc1c48af_5._value if not local_t2p_l626_61cc1c48af_5._state else local_t2p_l626_61cc1c48af_5.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9, unit_51fda80c043a, unit_978244ecfe9e, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9 = True
    try:
        value_7 = local_t2p_l626_61cc1c48af_5
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_8, "", True)
        local_t2p_l627_ec02110cf1_9 = value_9
        value_11 = local_t2p_l627_ec02110cf1_9
        value_12 = value_11 == "background-color"
        if value_12:
            value_13 = local_t2p_l621_978a7447ec_0
            value_14 = local_t2p_l625_0c37b66775_4
            if value_13 is None:
                raise PortableFault(1, None)
            value_15 = value_13.invoke(value_14)
            return value_15
        else:
            pass
        value_16 = local_t2p_l627_ec02110cf1_9
        value_17 = value_16 == "visibility"
        value_18 = value_17
        if not value_17:
            value_19 = local_t2p_l627_ec02110cf1_9
            value_20 = value_19 == "scroll-padding-top"
            value_18 = value_20
        value_21 = value_18
        if not value_18:
            value_22 = local_t2p_l627_ec02110cf1_9
            value_23 = value_22 == "scroll-padding-bottom"
            value_21 = value_23
        if value_21:
            value_24 = local_t2p_l622_45ac3b43a3_1
            value_25 = local_t2p_l625_0c37b66775_4
            value_26 = local_t2p_l627_ec02110cf1_9
            if value_24 is None:
                raise PortableFault(1, None)
            value_27 = value_24.invoke(value_25, value_26)
            return value_27
        else:
            pass
        local_t2p_l628_7e537a3793_27 = 0.0
        while True:
            value_29 = local_t2p_l628_7e537a3793_27
            value_30 = local_t2p_l623_9ee99d117b_2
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
                value_37 = local_t2p_l627_ec02110cf1_9
                value_38 = local_t2p_l623_9ee99d117b_2
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = local_t2p_l628_7e537a3793_27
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
                value_44 = value_37 == value_43
                if value_44:
                    value_45 = local_t2p_l624_a8286437f2_3
                    value_46 = local_t2p_l625_0c37b66775_4
                    value_47 = local_t2p_l628_7e537a3793_27
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_48 = value_45.invoke(value_46, value_47)
                    return value_48
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_49 = local_t2p_l628_7e537a3793_27
                value_50 = value_49 + 1.0
                local_t2p_l628_7e537a3793_27 = value_50
            except _Continue:
                continue
            except _Break:
                break
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: requested computed CSS property is not bound", True)
        return value_51
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
