# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263 = False
def fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263(state, local_t2p_l2_2f5406a576_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
    global _linked_fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263, unit_6246d272c105
    if not _linked_fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        _linked_fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263 = True
    try:
        value_2 = local_t2p_l2_2f5406a576_0
        value_3 = value_2 == "grid-area"
        if value_3:
            value_4 = [_Cell(item) for item in ("grid-row-start", "grid-column-start", "grid-row-end", "grid-column-end",)]
            value_5 = _Vector(value_4, 4)
            local_t2p_l3_4724bf89c3_5 = _Cell(value_5)
            value_7 = local_t2p_l3_4724bf89c3_5
            value_8 = value_7
            return value_8
        else:
            pass
        value_9 = local_t2p_l2_2f5406a576_0
        value_10 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_gridAxis_1955____f6f21b95ae(state, value_9, True)
        if value_10:
            value_11 = local_t2p_l2_2f5406a576_0
            value_12 = value_11 + "-start"
            value_13 = _Cell(value_12)
            value_14 = local_t2p_l2_2f5406a576_0
            value_15 = value_14 + "-end"
            value_16 = _Cell(value_15)
            value_17 = _Vector([value_13, value_16], 2)
            local_t2p_l4_683efe3e44_17 = _Cell(value_17)
            value_19 = local_t2p_l4_683efe3e44_17
            value_20 = value_19
            return value_20
        else:
            pass
        value_21 = local_t2p_l2_2f5406a576_0
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l5_b0cb50bf84_23 = _Cell(value_23)
        value_25 = local_t2p_l5_b0cb50bf84_23
        value_26 = value_25
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885 = False
def fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885"
    if not _by_value:
        local_t2p_l227_2d4d13c241_0 = local_t2p_l227_2d4d13c241_0._value if not local_t2p_l227_2d4d13c241_0._state else local_t2p_l227_2d4d13c241_0.get()
        local_t2p_l228_6a7fb1bc94_1 = local_t2p_l228_6a7fb1bc94_1._value if not local_t2p_l228_6a7fb1bc94_1._state else local_t2p_l228_6a7fb1bc94_1.get()
    global _linked_fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885, unit_39a64f92dd72, unit_42e4f92d4c43, unit_b1718dedae56, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_6 as unit_39a64f92dd72
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l229_5aaa784563_3 = _Cell(value_3)
        value_5 = local_t2p_l229_5aaa784563_3
        value_6 = value_5
        local_t2p_l230_8e22a7c75d_6 = value_6
        value_8 = local_t2p_l227_2d4d13c241_0
        value_9 = value_8.encode('utf-16-le')
        def value_10(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_11 = value_10(value_9)
        local_t2p_l231_a364d5672e_11 = _Cell(value_11)
        value_13 = local_t2p_l231_a364d5672e_11
        value_14 = value_13
        local_t2p_l232_30d45adcf1_14 = value_14
        local_t2p_l233_e0ea624ee3_15 = 0.0
        local_t2p_l234_99f8724dff_16 = 0.0
        local_t2p_l235_26c22d455c_17 = 0.0
        local_t2p_l236_fe30b3e5b5_18 = 0.0
        while True:
            value_20 = local_t2p_l236_fe30b3e5b5_18
            value_21 = local_t2p_l232_30d45adcf1_14
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = len(value_22.cells)
            value_24 = int(value_23) & ((1 << 64) - 1)
            value_25 = float(value_24)
            value_26 = value_20 <= value_25
            value_27 = value_26
            if not value_27:
                break
            try:
                value_28 = local_t2p_l236_fe30b3e5b5_18
                value_29 = local_t2p_l232_30d45adcf1_14
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = len(value_30.cells)
                value_32 = int(value_31) & ((1 << 64) - 1)
                value_33 = float(value_32)
                value_34 = value_28 == value_33
                if value_34:
                    value_35 = 59.0
                else:
                    value_36 = local_t2p_l232_30d45adcf1_14
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = local_t2p_l236_fe30b3e5b5_18
                    value_39 = value_38
                    if math.isnan(value_39):
                        value_39 = 0
                    elif math.isinf(value_39):
                        value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                    else:
                        value_39 = int(value_39)
                    value_40 = int(value_39) & ((1 << 64) - 1)
                    if value_40 < 0 or value_40 >= len(value_37.cells):
                        raise PortableFault(1, None)
                    value_41 = value_37.cells[value_40]
                    value_41 = value_41._value if not value_41._state else value_41.get()
                    value_35 = value_41
                local_t2p_l237_c486ecb3d7_41 = value_35
                value_43 = local_t2p_l237_c486ecb3d7_41
                value_44 = value_43 == 92.0
                if value_44:
                    value_45 = local_t2p_l236_fe30b3e5b5_18
                    value_46 = value_45 + 1.0
                    local_t2p_l236_fe30b3e5b5_18 = value_46
                    raise _Continue()
                else:
                    pass
                value_47 = local_t2p_l234_99f8724dff_16
                value_48 = value_47 != 0.0
                if value_48:
                    value_49 = local_t2p_l237_c486ecb3d7_41
                    value_50 = local_t2p_l234_99f8724dff_16
                    value_51 = value_49 == value_50
                    if value_51:
                        local_t2p_l234_99f8724dff_16 = 0.0
                    else:
                        pass
                    raise _Continue()
                else:
                    pass
                value_52 = local_t2p_l237_c486ecb3d7_41
                value_53 = value_52 == 34.0
                value_54 = value_53
                if not value_53:
                    value_55 = local_t2p_l237_c486ecb3d7_41
                    value_56 = value_55 == 39.0
                    value_54 = value_56
                if value_54:
                    value_57 = local_t2p_l237_c486ecb3d7_41
                    local_t2p_l234_99f8724dff_16 = value_57
                    raise _Continue()
                else:
                    pass
                value_58 = local_t2p_l237_c486ecb3d7_41
                value_59 = value_58 == 40.0
                if value_59:
                    value_60 = local_t2p_l235_26c22d455c_17
                    value_61 = value_60 + 1.0
                    local_t2p_l235_26c22d455c_17 = value_61
                else:
                    pass
                value_62 = local_t2p_l237_c486ecb3d7_41
                value_63 = value_62 == 41.0
                if value_63:
                    value_64 = local_t2p_l235_26c22d455c_17
                    value_65 = value_64 - 1.0
                    local_t2p_l235_26c22d455c_17 = value_65
                else:
                    pass
                value_66 = local_t2p_l237_c486ecb3d7_41
                value_67 = value_66 != 59.0
                value_68 = value_67
                if not value_67:
                    value_69 = local_t2p_l235_26c22d455c_17
                    value_70 = value_69 != 0.0
                    value_68 = value_70
                if value_68:
                    raise _Continue()
                else:
                    pass
                value_71 = local_t2p_l233_e0ea624ee3_15
                local_t2p_l238_82cc8a8f4f_71 = value_71
                while True:
                    value_73 = local_t2p_l238_82cc8a8f4f_71
                    value_74 = local_t2p_l236_fe30b3e5b5_18
                    value_75 = value_73 < value_74
                    value_76 = value_75
                    if value_75:
                        value_77 = local_t2p_l232_30d45adcf1_14
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77._value if not value_77._state else value_77.get()
                        value_79 = local_t2p_l238_82cc8a8f4f_71
                        value_80 = value_79
                        if math.isnan(value_80):
                            value_80 = 0
                        elif math.isinf(value_80):
                            value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                        else:
                            value_80 = int(value_80)
                        value_81 = int(value_80) & ((1 << 64) - 1)
                        if value_81 < 0 or value_81 >= len(value_78.cells):
                            raise PortableFault(1, None)
                        value_82 = value_78.cells[value_81]
                        value_82 = value_82._value if not value_82._state else value_82.get()
                        value_83 = value_82 != 58.0
                        value_76 = value_83
                    value_84 = value_76
                    if not value_84:
                        break
                    try:
                        value_85 = local_t2p_l238_82cc8a8f4f_71
                        value_86 = value_85 + 1.0
                        local_t2p_l238_82cc8a8f4f_71 = value_86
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
                value_87 = local_t2p_l232_30d45adcf1_14
                value_88 = local_t2p_l233_e0ea624ee3_15
                value_89 = local_t2p_l238_82cc8a8f4f_71
                value_90 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_87, value_88, value_89, True)
                local_t2p_l239_4a1fc9c484_90 = value_90
                value_92 = local_t2p_l236_fe30b3e5b5_18
                value_93 = value_92 + 1.0
                local_t2p_l233_e0ea624ee3_15 = value_93
                value_94 = local_t2p_l238_82cc8a8f4f_71
                value_95 = local_t2p_l236_fe30b3e5b5_18
                value_96 = value_94 == value_95
                value_97 = value_96
                if not value_96:
                    value_98 = local_t2p_l239_4a1fc9c484_90
                    value_99 = value_98 == ""
                    value_97 = value_99
                value_100 = value_97
                if not value_97:
                    value_101 = local_t2p_l228_6a7fb1bc94_1
                    value_102 = not (value_101)
                    value_103 = value_102
                    if value_102:
                        value_104 = local_t2p_l239_4a1fc9c484_90
                        value_105 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, value_104, True)
                        value_106 = value_105
                        if not value_105:
                            value_107 = local_t2p_l239_4a1fc9c484_90
                            value_108 = value_107 == "background-color"
                            value_106 = value_108
                        value_109 = value_106
                        if not value_106:
                            value_110 = local_t2p_l239_4a1fc9c484_90
                            value_111 = value_110 == "background"
                            value_109 = value_111
                        value_112 = value_109
                        if not value_109:
                            value_113 = local_t2p_l239_4a1fc9c484_90
                            value_114 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_boxProperty_3912_4ca47e92aa(state, value_113, True)
                            value_112 = value_114
                        value_115 = not (value_112)
                        value_103 = value_115
                    value_100 = value_103
                if value_100:
                    raise _Continue()
                else:
                    pass
                value_116 = local_t2p_l236_fe30b3e5b5_18
                local_t2p_l240_b2de68daa3_116 = value_116
                while True:
                    value_118 = local_t2p_l240_b2de68daa3_116
                    value_119 = local_t2p_l238_82cc8a8f4f_71
                    value_120 = value_119 + 1.0
                    value_121 = value_118 > value_120
                    value_122 = value_121
                    if value_121:
                        value_123 = local_t2p_l232_30d45adcf1_14
                        if value_123 is None:
                            raise PortableFault(1, None)
                        value_124 = value_123._value if not value_123._state else value_123.get()
                        value_125 = local_t2p_l240_b2de68daa3_116
                        value_126 = value_125 - 1.0
                        value_127 = value_126
                        if math.isnan(value_127):
                            value_127 = 0
                        elif math.isinf(value_127):
                            value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                        else:
                            value_127 = int(value_127)
                        value_128 = int(value_127) & ((1 << 64) - 1)
                        if value_128 < 0 or value_128 >= len(value_124.cells):
                            raise PortableFault(1, None)
                        value_129 = value_124.cells[value_128]
                        value_129 = value_129._value if not value_129._state else value_129.get()
                        value_130 = value_129 != 33.0
                        value_122 = value_130
                    value_131 = value_122
                    if not value_131:
                        break
                    try:
                        value_132 = local_t2p_l240_b2de68daa3_116
                        value_133 = value_132 - 1.0
                        local_t2p_l240_b2de68daa3_116 = value_133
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
                value_134 = local_t2p_l240_b2de68daa3_116
                value_135 = local_t2p_l238_82cc8a8f4f_71
                value_136 = value_135 + 1.0
                value_137 = value_134 > value_136
                value_138 = value_137
                if value_137:
                    value_139 = local_t2p_l232_30d45adcf1_14
                    value_140 = local_t2p_l240_b2de68daa3_116
                    value_141 = local_t2p_l236_fe30b3e5b5_18
                    value_142 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_139, value_140, value_141, True)
                    value_143 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_142, True)
                    value_144 = value_143 == "important"
                    value_138 = value_144
                local_t2p_l241_ea025e53d8_144 = value_138
                value_146 = local_t2p_l230_8e22a7c75d_6
                if value_146 is None:
                    raise PortableFault(1, None)
                value_147 = value_146._value if not value_146._state else value_146.get()
                value_148 = local_t2p_l228_6a7fb1bc94_1
                value_149 = not (value_148)
                value_150 = value_149
                if value_149:
                    value_151 = local_t2p_l239_4a1fc9c484_90
                    value_152 = value_151 == "background"
                    value_150 = value_152
                if value_150:
                    value_153 = "background-color"
                else:
                    value_154 = local_t2p_l239_4a1fc9c484_90
                    value_153 = value_154
                value_155 = local_t2p_l232_30d45adcf1_14
                value_156 = local_t2p_l238_82cc8a8f4f_71
                value_157 = value_156 + 1.0
                value_158 = local_t2p_l241_ea025e53d8_144
                if value_158:
                    value_160 = local_t2p_l240_b2de68daa3_116
                    value_161 = value_160 - 1.0
                    value_159 = value_161
                else:
                    value_162 = local_t2p_l236_fe30b3e5b5_18
                    value_159 = value_162
                value_163 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_155, value_157, value_159, True)
                value_164 = local_t2p_l241_ea025e53d8_144
                value_165 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_Declaration_1647_ecb98acd84(value_153, value_163, value_164)
                local_t2p_l242_b6edf2537f_165 = _Cell(value_165)
                value_167 = local_t2p_l242_b6edf2537f_165
                value_168 = value_167
                value_169 = value_147.capacity
                try:
                    value_147.cells.append(_Cell(value_168))
                    value_170 = len(value_147.cells)
                    value_147.capacity = value_169 if value_170 <= value_169 else max(value_170, max(1, value_169 * 2))
                    if value_147.capacity != value_169:
                        value_147.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_171 = local_t2p_l236_fe30b3e5b5_18
                value_172 = value_171 + 1.0
                local_t2p_l236_fe30b3e5b5_18 = value_172
            except _Continue:
                continue
            except _Break:
                break
        value_173 = local_t2p_l230_8e22a7c75d_6
        return value_173
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289 = False
def fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289(state, local_t2p_l369_94f30f14f9_0, local_t2p_l370_2b87c65c33_1, local_t2p_l371_6ecd3c440e_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289"
    if not _by_value:
        local_t2p_l369_94f30f14f9_0 = local_t2p_l369_94f30f14f9_0._value if not local_t2p_l369_94f30f14f9_0._state else local_t2p_l369_94f30f14f9_0.get()
        local_t2p_l370_2b87c65c33_1 = local_t2p_l370_2b87c65c33_1._value if not local_t2p_l370_2b87c65c33_1._state else local_t2p_l370_2b87c65c33_1.get()
        local_t2p_l371_6ecd3c440e_2 = local_t2p_l371_6ecd3c440e_2._value if not local_t2p_l371_6ecd3c440e_2._state else local_t2p_l371_6ecd3c440e_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289, unit_39a64f92dd72, unit_978244ecfe9e, unit_ac2a4879f67a, unit_bac604d1f20d
    if not _linked_fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_6 as unit_39a64f92dd72
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_8 as unit_bac604d1f20d
        _linked_fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289 = True
    try:
        value_4 = local_t2p_l369_94f30f14f9_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
        local_t2p_l372_e9c71ca793_6 = value_6
        value_8 = local_t2p_l369_94f30f14f9_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
        local_t2p_l373_fd1ef3ff75_10 = value_10
        value_12 = local_t2p_l373_fd1ef3ff75_10
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
        value_15 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f(state, value_14, True)
        local_t2p_l374_9ec5c4477e_15 = value_15
        value_17 = local_t2p_l370_2b87c65c33_1
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l371_6ecd3c440e_2
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l372_e9c71ca793_6
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l373_fd1ef3ff75_10
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l374_9ec5c4477e_15
        value_26 = _Cell(value_25)
        def value_27(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6, argument7, argument8):
                return unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_28 = capture0._value if not capture0._state else capture0.get()
                value_29 = _Cell(value_28)
                value_30 = capture1._value if not capture1._state else capture1.get()
                value_31 = value_30.clone() if value_30 is not None else None
                value_32 = _Cell(value_31)
                value_33 = capture2._value if not capture2._state else capture2.get()
                value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                value_35 = _Cell(value_34)
                value_36 = capture3._value if not capture3._state else capture3.get()
                value_37 = _Cell(value_36)
                value_38 = capture4._value if not capture4._state else capture4.get()
                value_39 = value_38.clone() if value_38 is not None else None
                value_40 = _Cell(value_39)
                return value_27(value_29, value_32, value_35, value_37, value_40)
            return _Function(unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978, invoke, clone, state._function_code(unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978), (state, capture0, capture1, capture2, capture3, capture4,))
        value_41 = value_27(value_18, value_20, value_22, value_24, value_26)
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getComputedStyle", 1.0, "function getComputedStyle() { [native code] }", False, True, value_41, True)
        local_t2p_l375_d66d67585e_42 = value_42
        value_44 = local_t2p_l372_e9c71ca793_6
        value_45 = value_44.tag
        value_46 = value_45 == 7
        if value_46:
            local_t2p_l376_fb16f85676_46 = 0.0
            while True:
                value_48 = local_t2p_l376_fb16f85676_46
                value_49 = local_t2p_l372_e9c71ca793_6
                if value_49.tag != 7:
                    raise PortableFault(1, None)
                value_50 = (value_49._payload[0] if type(value_49._payload) is tuple else value_49._payload[0].get())
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = len(value_53.cells)
                value_55 = int(value_54) & ((1 << 64) - 1)
                value_56 = float(value_55)
                value_57 = value_48 < value_56
                value_58 = value_57
                if not value_58:
                    break
                try:
                    value_59 = local_t2p_l372_e9c71ca793_6
                    if value_59.tag != 7:
                        raise PortableFault(1, None)
                    value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = (value_61._fields[3].get() if value_61._addressed & (1 << 3) else value_61._fields[3])
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62._value if not value_62._state else value_62.get()
                    value_64 = local_t2p_l376_fb16f85676_46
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
                    local_t2p_l377_3c3776ac74_67 = value_67
                    value_69 = local_t2p_l377_3c3776ac74_67
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69._value if not value_69._state else value_69.get()
                    value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                    value_72 = value_71.tag
                    value_73 = value_72 == 4
                    value_74 = value_73
                    if value_73:
                        value_75 = local_t2p_l377_3c3776ac74_67
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75._value if not value_75._state else value_75.get()
                        value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                        if value_77.tag != 4:
                            raise PortableFault(1, None)
                        value_78 = (value_77._payload[0] if type(value_77._payload) is tuple else value_77._payload[0].get())
                        value_79 = value_78 == "getComputedStyle"
                        value_74 = value_79
                    if value_74:
                        value_80 = None
                        try:
                            value_82 = local_t2p_l377_3c3776ac74_67
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82._value if not value_82._state else value_82.get()
                            value_81 = value_83
                        except PortableFault as value_84:
                            value_80 = value_84
                            value_81 = None
                        value_85 = local_t2p_l375_d66d67585e_42
                        if value_80 is not None:
                            raise value_80
                        value_81._cell(1).value = value_85
                        value_86 = None
                        try:
                            value_88 = local_t2p_l377_3c3776ac74_67
                            if value_88 is None:
                                raise PortableFault(1, None)
                            value_89 = value_88._value if not value_88._state else value_88.get()
                            value_87 = value_89
                        except PortableFault as value_90:
                            value_86 = value_90
                            value_87 = None
                        if value_86 is not None:
                            raise value_86
                        value_87._cell(8).value = ""
                        return None
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_91 = local_t2p_l376_fb16f85676_46
                    value_92 = value_91 + 1.0
                    local_t2p_l376_fb16f85676_46 = value_92
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original Window getComputedStyle descriptor absent", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4 = False
def fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4(state, local_t2p_l419_2e543eb58d_0, local_t2p_l420_2323411c5e_1, local_t2p_l421_8683cd7679_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4"
    if not _by_value:
        local_t2p_l419_2e543eb58d_0 = local_t2p_l419_2e543eb58d_0._value if not local_t2p_l419_2e543eb58d_0._state else local_t2p_l419_2e543eb58d_0.get()
        local_t2p_l420_2323411c5e_1 = local_t2p_l420_2323411c5e_1._value if not local_t2p_l420_2323411c5e_1._state else local_t2p_l420_2323411c5e_1.get()
        local_t2p_l421_8683cd7679_2 = local_t2p_l421_8683cd7679_2._value if not local_t2p_l421_8683cd7679_2._state else local_t2p_l421_8683cd7679_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4, unit_39a64f92dd72, unit_9d7bd3f8a7be, unit_ec3a391ded23
    if not _linked_fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_6 as unit_39a64f92dd72
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_9 as unit_9d7bd3f8a7be
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        _linked_fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4 = True
    try:
        value_4 = -(1.0)
        local_t2p_l422_e0d8907585_4 = _Cell(value_4)
        value_6 = -(1.0)
        local_t2p_l423_fc274b76e1_6 = _Cell(value_6)
        value_8 = -(1.0)
        local_t2p_l424_7b20a309d4_8 = _Cell(value_8)
        value_10 = -(1.0)
        local_t2p_l425_ecf64a3b95_10 = _Cell(value_10)
        value_12 = _Vector([], 0)
        local_t2p_l426_7af04a8f4d_12 = _Cell(value_12)
        value_14 = local_t2p_l426_7af04a8f4d_12
        value_15 = value_14
        local_t2p_l427_7597dba74e_15 = value_15
        value_17 = _Vector([], 0)
        local_t2p_l428_bb839307d8_17 = _Cell(value_17)
        value_19 = local_t2p_l428_bb839307d8_17
        value_20 = value_19
        local_t2p_l429_566fb868c4_20 = value_20
        value_22 = local_t2p_l419_2e543eb58d_0
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l420_2323411c5e_1
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l421_8683cd7679_2
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l427_7597dba74e_15
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l429_566fb868c4_20
        value_31 = _Cell(value_30)
        def value_32(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                value_35 = capture1._value if not capture1._state else capture1.get()
                value_36 = _Cell(value_35)
                value_37 = capture2._value if not capture2._state else capture2.get()
                value_38 = _Cell(value_37)
                value_39 = capture3._value if not capture3._state else capture3.get()
                value_40 = _Cell(value_39)
                value_41 = capture4._value if not capture4._state else capture4.get()
                value_42 = _Cell(value_41)
                return value_32(value_34, value_36, value_38, value_40, value_42)
            return _Function(unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca, invoke, clone, state._function_code(unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca), (state, capture0, capture1, capture2, capture3, capture4,))
        value_43 = value_32(value_23, value_25, value_27, value_29, value_31)
        local_t2p_l430_688a88d892_43 = value_43
        value_45 = local_t2p_l419_2e543eb58d_0
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l430_688a88d892_43
        value_48 = _Cell(value_47)
        def value_49(capture0, capture1):
            def invoke(argument2):
                return unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _Cell(value_50)
                value_52 = capture1._value if not capture1._state else capture1.get()
                value_53 = value_52.clone() if value_52 is not None else None
                value_54 = _Cell(value_53)
                return value_49(value_51, value_54)
            return _Function(unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7, invoke, clone, state._function_code(unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7), (state, capture0, capture1,))
        value_55 = value_49(value_46, value_48)
        local_t2p_l431_a3c7a6ae7b_55 = value_55
        value_57 = local_t2p_l419_2e543eb58d_0
        value_58 = _Cell(value_57)
        value_59 = local_t2p_l420_2323411c5e_1
        value_60 = _Cell(value_59)
        value_61 = local_t2p_l421_8683cd7679_2
        value_62 = _Cell(value_61)
        value_63 = local_t2p_l422_e0d8907585_4
        value_64 = _Cell(value_63)
        value_65 = local_t2p_l423_fc274b76e1_6
        value_66 = _Cell(value_65)
        value_67 = local_t2p_l424_7b20a309d4_8
        value_68 = _Cell(value_67)
        value_69 = local_t2p_l425_ecf64a3b95_10
        value_70 = _Cell(value_69)
        value_71 = local_t2p_l427_7597dba74e_15
        value_72 = _Cell(value_71)
        value_73 = local_t2p_l429_566fb868c4_20
        value_74 = _Cell(value_73)
        value_75 = local_t2p_l430_688a88d892_43
        value_76 = _Cell(value_75)
        value_77 = local_t2p_l431_a3c7a6ae7b_55
        value_78 = _Cell(value_77)
        def value_79(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
            def invoke(argument11):
                return unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
            def clone():
                value_80 = capture0._value if not capture0._state else capture0.get()
                value_81 = _Cell(value_80)
                value_82 = capture1._value if not capture1._state else capture1.get()
                value_83 = _Cell(value_82)
                value_84 = capture2._value if not capture2._state else capture2.get()
                value_85 = _Cell(value_84)
                value_86 = capture3._value if not capture3._state else capture3.get()
                value_87 = _Cell(value_86)
                value_88 = capture4._value if not capture4._state else capture4.get()
                value_89 = _Cell(value_88)
                value_90 = capture5._value if not capture5._state else capture5.get()
                value_91 = _Cell(value_90)
                value_92 = capture6._value if not capture6._state else capture6.get()
                value_93 = _Cell(value_92)
                value_94 = capture7._value if not capture7._state else capture7.get()
                value_95 = _Cell(value_94)
                value_96 = capture8._value if not capture8._state else capture8.get()
                value_97 = _Cell(value_96)
                value_98 = capture9._value if not capture9._state else capture9.get()
                value_99 = value_98.clone() if value_98 is not None else None
                value_100 = _Cell(value_99)
                value_101 = capture10._value if not capture10._state else capture10.get()
                value_102 = value_101.clone() if value_101 is not None else None
                value_103 = _Cell(value_102)
                return value_79(value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_100, value_103)
            return _Function(unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2, invoke, clone, state._function_code(unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
        value_104 = value_79(value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78)
        return value_104
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_style_ts_t2p_static_fn_36_95650047d1(state, local_t2p_l596_a29b823e1a_0, local_t2p_l597_1c17ea01e4_1, local_t2p_l598_9c43c683aa_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_36_95650047d1"
    if not _by_value:
        local_t2p_l596_a29b823e1a_0 = local_t2p_l596_a29b823e1a_0._value if not local_t2p_l596_a29b823e1a_0._state else local_t2p_l596_a29b823e1a_0.get()
        local_t2p_l597_1c17ea01e4_1 = local_t2p_l597_1c17ea01e4_1._value if not local_t2p_l597_1c17ea01e4_1._state else local_t2p_l597_1c17ea01e4_1.get()
    try:
        value_4 = local_t2p_l596_a29b823e1a_0
        value_5 = local_t2p_l597_1c17ea01e4_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5, "visibility")
        return value_6
        return None
    except _Return as returned:
        return returned.value
