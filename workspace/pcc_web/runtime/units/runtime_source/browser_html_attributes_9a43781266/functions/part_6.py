# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e = False
def fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e = True
    try:
        value_3 = local_t2p_l25_e68f9c066f_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l26_3953cfda15_1
        value_7 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_6, True)
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[8].get() if value_8._addressed & (1 << 8) else value_8._fields[8])
        local_t2p_l27_bbe1d21ecf_9 = value_9
        value_11 = _Vector([], 0)
        local_t2p_l28_fa5f01525c_11 = _Cell(value_11)
        value_13 = local_t2p_l28_fa5f01525c_11
        value_14 = value_13
        local_t2p_l29_4c5d1997b2_14 = value_14
        local_t2p_l30_f4b3324412_15 = 0.0
        while True:
            value_17 = local_t2p_l30_f4b3324412_15
            value_18 = local_t2p_l27_bbe1d21ecf_9
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_17 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l27_bbe1d21ecf_9
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l30_f4b3324412_15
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
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                value_33 = value_32.encode('utf-16-le')
                def value_34(raw):
                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                value_35 = value_34(value_33)
                local_t2p_l31_c45a39a612_35 = _Cell(value_35)
                value_37 = local_t2p_l31_c45a39a612_35
                value_38 = value_37
                local_t2p_l32_adacdc6612_38 = value_38
                value_40 = local_t2p_l32_adacdc6612_38
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = len(value_41.cells)
                value_43 = int(value_42) & ((1 << 64) - 1)
                value_44 = float(value_43)
                value_45 = value_44 < 5.0
                value_46 = value_45
                if not value_45:
                    value_47 = local_t2p_l32_adacdc6612_38
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = 0.0
                    if math.isnan(value_49):
                        value_49 = 0
                    elif math.isinf(value_49):
                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                    else:
                        value_49 = int(value_49)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    value_51 = 5.0
                    if math.isnan(value_51):
                        value_51 = 0
                    elif math.isinf(value_51):
                        value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                    else:
                        value_51 = int(value_51)
                    value_52 = int(value_51) & ((1 << 64) - 1)
                    if value_50 < 0 or value_52 < value_50 or value_52 > len(value_48.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_53 = bytearray()
                    for value_54 in range(value_50, value_52):
                        value_55 = value_48.cells[value_54]
                        value_55 = value_55._value if not value_55._state else value_55.get()
                        if not (0 <= value_55 <= 65535) or int(value_55) != value_55:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_56 = int(value_55)
                        value_53.append(value_56 & 255)
                        value_53.append(value_56 >> 8)
                    try:
                        value_57 = value_53.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_58 = value_57 != "data-"
                    value_46 = value_58
                value_59 = value_46
                if not value_46:
                    value_60 = local_t2p_l27_bbe1d21ecf_9
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = local_t2p_l30_f4b3324412_15
                    value_63 = value_62
                    if math.isnan(value_63):
                        value_63 = 0
                    elif math.isinf(value_63):
                        value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                    else:
                        value_63 = int(value_63)
                    value_64 = int(value_63) & ((1 << 64) - 1)
                    if value_64 < 0 or value_64 >= len(value_61.cells):
                        raise PortableFault(1, None)
                    value_65 = value_61.cells[value_64]
                    value_65 = value_65._value if not value_65._state else value_65.get()
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
                    value_68 = value_67 != ""
                    value_59 = value_68
                if value_59:
                    raise _Continue()
                else:
                    pass
                value_69 = _Vector([], 0)
                local_t2p_l33_2273933e52_69 = _Cell(value_69)
                value_71 = local_t2p_l33_2273933e52_69
                value_72 = value_71
                local_t2p_l34_ff37ecc8ca_72 = value_72
                local_t2p_l35_b2aa569bbd_73 = True
                local_t2p_l36_817f2a98e4_74 = 5.0
                while True:
                    value_76 = local_t2p_l36_817f2a98e4_74
                    value_77 = local_t2p_l32_adacdc6612_38
                    if value_77 is None:
                        raise PortableFault(1, None)
                    value_78 = value_77._value if not value_77._state else value_77.get()
                    value_79 = len(value_78.cells)
                    value_80 = int(value_79) & ((1 << 64) - 1)
                    value_81 = float(value_80)
                    value_82 = value_76 < value_81
                    value_83 = value_82
                    if not value_83:
                        break
                    try:
                        value_84 = local_t2p_l32_adacdc6612_38
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84._value if not value_84._state else value_84.get()
                        value_86 = local_t2p_l36_817f2a98e4_74
                        value_87 = value_86
                        if math.isnan(value_87):
                            value_87 = 0
                        elif math.isinf(value_87):
                            value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                        else:
                            value_87 = int(value_87)
                        value_88 = int(value_87) & ((1 << 64) - 1)
                        if value_88 < 0 or value_88 >= len(value_85.cells):
                            raise PortableFault(1, None)
                        value_89 = value_85.cells[value_88]
                        value_89 = value_89._value if not value_89._state else value_89.get()
                        local_t2p_l37_91a9f6584d_89 = value_89
                        value_91 = local_t2p_l37_91a9f6584d_89
                        value_92 = value_91 >= 65.0
                        value_93 = value_92
                        if value_92:
                            value_94 = local_t2p_l37_91a9f6584d_89
                            value_95 = value_94 <= 90.0
                            value_93 = value_95
                        if value_93:
                            local_t2p_l35_b2aa569bbd_73 = False
                            raise _Break()
                        else:
                            pass
                        value_96 = local_t2p_l37_91a9f6584d_89
                        value_97 = value_96 == 45.0
                        value_98 = value_97
                        if value_97:
                            value_99 = local_t2p_l36_817f2a98e4_74
                            value_100 = value_99 + 1.0
                            value_101 = local_t2p_l32_adacdc6612_38
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101._value if not value_101._state else value_101.get()
                            value_103 = len(value_102.cells)
                            value_104 = int(value_103) & ((1 << 64) - 1)
                            value_105 = float(value_104)
                            value_106 = value_100 < value_105
                            value_98 = value_106
                        value_107 = value_98
                        if value_98:
                            value_108 = local_t2p_l32_adacdc6612_38
                            if value_108 is None:
                                raise PortableFault(1, None)
                            value_109 = value_108._value if not value_108._state else value_108.get()
                            value_110 = local_t2p_l36_817f2a98e4_74
                            value_111 = value_110 + 1.0
                            value_112 = value_111
                            if math.isnan(value_112):
                                value_112 = 0
                            elif math.isinf(value_112):
                                value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                            else:
                                value_112 = int(value_112)
                            value_113 = int(value_112) & ((1 << 64) - 1)
                            if value_113 < 0 or value_113 >= len(value_109.cells):
                                raise PortableFault(1, None)
                            value_114 = value_109.cells[value_113]
                            value_114 = value_114._value if not value_114._state else value_114.get()
                            value_115 = value_114 >= 97.0
                            value_107 = value_115
                        value_116 = value_107
                        if value_107:
                            value_117 = local_t2p_l32_adacdc6612_38
                            if value_117 is None:
                                raise PortableFault(1, None)
                            value_118 = value_117._value if not value_117._state else value_117.get()
                            value_119 = local_t2p_l36_817f2a98e4_74
                            value_120 = value_119 + 1.0
                            value_121 = value_120
                            if math.isnan(value_121):
                                value_121 = 0
                            elif math.isinf(value_121):
                                value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                            else:
                                value_121 = int(value_121)
                            value_122 = int(value_121) & ((1 << 64) - 1)
                            if value_122 < 0 or value_122 >= len(value_118.cells):
                                raise PortableFault(1, None)
                            value_123 = value_118.cells[value_122]
                            value_123 = value_123._value if not value_123._state else value_123.get()
                            value_124 = value_123 <= 122.0
                            value_116 = value_124
                        if value_116:
                            value_125 = local_t2p_l36_817f2a98e4_74
                            value_126 = value_125 + 1.0
                            local_t2p_l36_817f2a98e4_74 = value_126
                            value_127 = local_t2p_l34_ff37ecc8ca_72
                            if value_127 is None:
                                raise PortableFault(1, None)
                            value_128 = value_127._value if not value_127._state else value_127.get()
                            value_129 = local_t2p_l32_adacdc6612_38
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129._value if not value_129._state else value_129.get()
                            value_131 = local_t2p_l36_817f2a98e4_74
                            value_132 = value_131
                            if math.isnan(value_132):
                                value_132 = 0
                            elif math.isinf(value_132):
                                value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                            else:
                                value_132 = int(value_132)
                            value_133 = int(value_132) & ((1 << 64) - 1)
                            if value_133 < 0 or value_133 >= len(value_130.cells):
                                raise PortableFault(1, None)
                            value_134 = value_130.cells[value_133]
                            value_134 = value_134._value if not value_134._state else value_134.get()
                            value_135 = value_134 - 32.0
                            value_136 = value_128.capacity
                            try:
                                value_128.cells.append(_Cell(value_135))
                                value_137 = len(value_128.cells)
                                value_128.capacity = value_136 if value_137 <= value_136 else max(value_137, max(1, value_136 * 2))
                                if value_128.capacity != value_136:
                                    value_128.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            value_138 = local_t2p_l34_ff37ecc8ca_72
                            if value_138 is None:
                                raise PortableFault(1, None)
                            value_139 = value_138._value if not value_138._state else value_138.get()
                            value_140 = local_t2p_l37_91a9f6584d_89
                            value_141 = value_139.capacity
                            try:
                                value_139.cells.append(_Cell(value_140))
                                value_142 = len(value_139.cells)
                                value_139.capacity = value_141 if value_142 <= value_141 else max(value_142, max(1, value_141 * 2))
                                if value_139.capacity != value_141:
                                    value_139.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_143 = local_t2p_l36_817f2a98e4_74
                        value_144 = value_143 + 1.0
                        local_t2p_l36_817f2a98e4_74 = value_144
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_145 = local_t2p_l35_b2aa569bbd_73
                if value_145:
                    value_146 = local_t2p_l29_4c5d1997b2_14
                    if value_146 is None:
                        raise PortableFault(1, None)
                    value_147 = value_146._value if not value_146._state else value_146.get()
                    value_148 = local_t2p_l34_ff37ecc8ca_72
                    if value_148 is None:
                        raise PortableFault(1, None)
                    value_149 = value_148._value if not value_148._state else value_148.get()
                    value_150 = 0.0
                    if math.isnan(value_150):
                        value_150 = 0
                    elif math.isinf(value_150):
                        value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                    else:
                        value_150 = int(value_150)
                    value_151 = int(value_150) & ((1 << 64) - 1)
                    value_152 = local_t2p_l34_ff37ecc8ca_72
                    if value_152 is None:
                        raise PortableFault(1, None)
                    value_153 = value_152._value if not value_152._state else value_152.get()
                    value_154 = len(value_153.cells)
                    value_155 = int(value_154) & ((1 << 64) - 1)
                    value_156 = float(value_155)
                    value_157 = value_156
                    if math.isnan(value_157):
                        value_157 = 0
                    elif math.isinf(value_157):
                        value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
                    else:
                        value_157 = int(value_157)
                    value_158 = int(value_157) & ((1 << 64) - 1)
                    if value_151 < 0 or value_158 < value_151 or value_158 > len(value_149.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_159 = bytearray()
                    for value_160 in range(value_151, value_158):
                        value_161 = value_149.cells[value_160]
                        value_161 = value_161._value if not value_161._state else value_161.get()
                        if not (0 <= value_161 <= 65535) or int(value_161) != value_161:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_162 = int(value_161)
                        value_159.append(value_162 & 255)
                        value_159.append(value_162 >> 8)
                    try:
                        value_163 = value_159.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_164 = value_147.capacity
                    try:
                        value_147.cells.append(_Cell(value_163))
                        value_165 = len(value_147.cells)
                        value_147.capacity = value_164 if value_165 <= value_164 else max(value_165, max(1, value_164 * 2))
                        if value_147.capacity != value_164:
                            value_147.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_166 = local_t2p_l30_f4b3324412_15
                value_167 = value_166 + 1.0
                local_t2p_l30_f4b3324412_15 = value_167
            except _Continue:
                continue
            except _Break:
                break
        value_168 = local_t2p_l29_4c5d1997b2_14
        return value_168
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9(state, local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2, local_t2p_l186_9ff616a9ae_3, local_t2p_l187_a8ac76b31e_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9"
    if not _by_value:
        local_t2p_l183_c8ce4b4dfb_0 = local_t2p_l183_c8ce4b4dfb_0._value if not local_t2p_l183_c8ce4b4dfb_0._state else local_t2p_l183_c8ce4b4dfb_0.get()
        local_t2p_l184_b59a86a168_1 = local_t2p_l184_b59a86a168_1._value if not local_t2p_l184_b59a86a168_1._state else local_t2p_l184_b59a86a168_1.get()
        local_t2p_l185_cf50a3ed13_2 = local_t2p_l185_cf50a3ed13_2._value if not local_t2p_l185_cf50a3ed13_2._state else local_t2p_l185_cf50a3ed13_2.get()
        local_t2p_l186_9ff616a9ae_3 = local_t2p_l186_9ff616a9ae_3._value if not local_t2p_l186_9ff616a9ae_3._state else local_t2p_l186_9ff616a9ae_3.get()
        local_t2p_l187_a8ac76b31e_4 = local_t2p_l187_a8ac76b31e_4._value if not local_t2p_l187_a8ac76b31e_4._state else local_t2p_l187_a8ac76b31e_4.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9 = True
    try:
        value_6 = local_t2p_l187_a8ac76b31e_4
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l186_9ff616a9ae_3
            value_9 = not (value_8)
            value_7 = value_9
        if value_7:
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: custom dataset descriptors need a named property descriptor", True)
            return None
        else:
            pass
        value_11 = local_t2p_l183_c8ce4b4dfb_0
        value_12 = local_t2p_l184_b59a86a168_1
        value_13 = local_t2p_l185_cf50a3ed13_2
        if value_11 is None:
            raise PortableFault(1, None)
        value_14 = value_11.invoke(value_12, value_13)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2(state, local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot assign to a read-only NamedNodeMap index", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0(state, local_t2p_l375_d66d67585e_0, local_t2p_l376_fb16f85676_1, local_t2p_l377_3c3776ac74_2, local_t2p_l378_4cbf8bf8ea_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0"
    if not _by_value:
        local_t2p_l375_d66d67585e_0 = local_t2p_l375_d66d67585e_0._value if not local_t2p_l375_d66d67585e_0._state else local_t2p_l375_d66d67585e_0.get()
        local_t2p_l376_fb16f85676_1 = local_t2p_l376_fb16f85676_1._value if not local_t2p_l376_fb16f85676_1._state else local_t2p_l376_fb16f85676_1.get()
        local_t2p_l377_3c3776ac74_2 = local_t2p_l377_3c3776ac74_2._value if not local_t2p_l377_3c3776ac74_2._state else local_t2p_l377_3c3776ac74_2.get()
        local_t2p_l378_4cbf8bf8ea_3 = local_t2p_l378_4cbf8bf8ea_3._value if not local_t2p_l378_4cbf8bf8ea_3._state else local_t2p_l378_4cbf8bf8ea_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0 = True
    try:
        value_5 = local_t2p_l375_d66d67585e_0
        value_6 = local_t2p_l377_3c3776ac74_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6)
        local_t2p_l379_bc5cb47596_7 = value_7
        value_9 = local_t2p_l378_4cbf8bf8ea_3
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_13 == 0.0
        if value_14:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to execute 'getNamedItem' on 'NamedNodeMap': 1 argument required, but only 0 present.", True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l376_fb16f85676_1
        value_17 = local_t2p_l379_bc5cb47596_7
        value_18 = local_t2p_l378_4cbf8bf8ea_3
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
        value_23 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_22, "Failed to execute 'getNamedItem' on 'NamedNodeMap': ", True)
        if value_16 is None:
            raise PortableFault(1, None)
        value_24 = value_16.invoke(value_17, value_23)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7(state, local_t2p_l448_5962b1b3fa_0, local_t2p_l449_a4336b834a_1, local_t2p_l450_ac16e4845a_2, local_t2p_l451_be64301109_3) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7 = True
    try:
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: HTMLCollection expando definition needs Web IDL storage", True)
        return None
    except _Return as returned:
        return returned.value
