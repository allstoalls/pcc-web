# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_placement_2524___03cd137729 = False
def fn_t2p_rt_browser_style_ts_placement_2524___03cd137729(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_placement_2524___03cd137729"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l7_cf2c831fd4_1 = local_t2p_l7_cf2c831fd4_1._value if not local_t2p_l7_cf2c831fd4_1._state else local_t2p_l7_cf2c831fd4_1.get()
        local_t2p_l8_73d7c64049_2 = local_t2p_l8_73d7c64049_2._value if not local_t2p_l8_73d7c64049_2._state else local_t2p_l8_73d7c64049_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_placement_2524___03cd137729, unit_1b75432f32d2
    if not _linked_fn_t2p_rt_browser_style_ts_placement_2524___03cd137729:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        _linked_fn_t2p_rt_browser_style_ts_placement_2524___03cd137729 = True
    try:
        value_4 = local_t2p_l7_cf2c831fd4_1
        value_5 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263(state, value_4, True)
        local_t2p_l9_48b1474cb7_5 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l10_bfb1783f2d_7 = _Cell(value_7)
        value_9 = local_t2p_l10_bfb1783f2d_7
        value_10 = value_9
        local_t2p_l11_3de17e38ad_10 = value_10
        local_t2p_l12_ce5cecb714_11 = 0.0
        while True:
            value_13 = local_t2p_l12_ce5cecb714_11
            value_14 = local_t2p_l9_48b1474cb7_5
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                local_t2p_l13_7c5e0b83ce_20 = 0.0
                while True:
                    value_22 = local_t2p_l13_7c5e0b83ce_20
                    value_23 = local_t2p_l6_67104717c4_0
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23._value if not value_23._state else value_23.get()
                    value_25 = len(value_24.cells)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    value_27 = float(value_26)
                    value_28 = value_22 < value_27
                    value_29 = value_28
                    if not value_29:
                        break
                    try:
                        value_30 = local_t2p_l6_67104717c4_0
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30._value if not value_30._state else value_30.get()
                        value_32 = local_t2p_l13_7c5e0b83ce_20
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
                        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                        value_38 = local_t2p_l9_48b1474cb7_5
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_40 = local_t2p_l12_ce5cecb714_11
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
                        value_45 = value_44
                        if value_44:
                            value_46 = local_t2p_l6_67104717c4_0
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46._value if not value_46._state else value_46.get()
                            value_48 = local_t2p_l13_7c5e0b83ce_20
                            value_49 = value_48
                            if math.isnan(value_49):
                                value_49 = 0
                            elif math.isinf(value_49):
                                value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                            else:
                                value_49 = int(value_49)
                            value_50 = int(value_49) & ((1 << 64) - 1)
                            if value_50 < 0 or value_50 >= len(value_47.cells):
                                raise PortableFault(1, None)
                            value_51 = value_47.cells[value_50]
                            value_51 = value_51._value if not value_51._state else value_51.get()
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51._value if not value_51._state else value_51.get()
                            value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
                            value_54 = local_t2p_l8_73d7c64049_2
                            value_55 = value_53 == value_54
                            value_45 = value_55
                        if value_45:
                            value_56 = local_t2p_l11_3de17e38ad_10
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56._value if not value_56._state else value_56.get()
                            value_58 = local_t2p_l6_67104717c4_0
                            if value_58 is None:
                                raise PortableFault(1, None)
                            value_59 = value_58._value if not value_58._state else value_58.get()
                            value_60 = local_t2p_l13_7c5e0b83ce_20
                            value_61 = value_60
                            if math.isnan(value_61):
                                value_61 = 0
                            elif math.isinf(value_61):
                                value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                            else:
                                value_61 = int(value_61)
                            value_62 = int(value_61) & ((1 << 64) - 1)
                            if value_62 < 0 or value_62 >= len(value_59.cells):
                                raise PortableFault(1, None)
                            value_63 = value_59.cells[value_62]
                            value_63 = value_63._value if not value_63._state else value_63.get()
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63._value if not value_63._state else value_63.get()
                            value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
                            value_66 = value_57.capacity
                            try:
                                value_57.cells.append(_Cell(value_65))
                                value_67 = len(value_57.cells)
                                value_57.capacity = value_66 if value_67 <= value_66 else max(value_67, max(1, value_66 * 2))
                                if value_57.capacity != value_66:
                                    value_57.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_68 = local_t2p_l13_7c5e0b83ce_20
                        value_69 = value_68 + 1.0
                        local_t2p_l13_7c5e0b83ce_20 = value_69
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_70 = local_t2p_l12_ce5cecb714_11
                value_71 = value_70 + 1.0
                local_t2p_l12_ce5cecb714_11 = value_71
            except _Continue:
                continue
            except _Break:
                break
        value_72 = local_t2p_l11_3de17e38ad_10
        if value_72 is None:
            raise PortableFault(1, None)
        value_73 = value_72._value if not value_72._state else value_72.get()
        value_74 = len(value_73.cells)
        value_75 = int(value_74) & ((1 << 64) - 1)
        value_76 = float(value_75)
        value_77 = local_t2p_l9_48b1474cb7_5
        if value_77 is None:
            raise PortableFault(1, None)
        value_78 = value_77._value if not value_77._state else value_77.get()
        value_79 = len(value_78.cells)
        value_80 = int(value_79) & ((1 << 64) - 1)
        value_81 = float(value_80)
        value_82 = value_76 != value_81
        if value_82:
            return ""
        else:
            pass
        value_83 = local_t2p_l11_3de17e38ad_10
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83._value if not value_83._state else value_83.get()
        value_85 = len(value_84.cells)
        value_86 = int(value_85) & ((1 << 64) - 1)
        value_87 = float(value_86)
        local_t2p_l14_1e0578a88a_87 = value_87
        while True:
            value_89 = local_t2p_l14_1e0578a88a_87
            value_90 = value_89 > 1.0
            value_91 = value_90
            if value_90:
                value_92 = local_t2p_l11_3de17e38ad_10
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_94 = local_t2p_l14_1e0578a88a_87
                value_95 = value_94 - 1.0
                value_96 = value_95
                if math.isnan(value_96):
                    value_96 = 0
                elif math.isinf(value_96):
                    value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                else:
                    value_96 = int(value_96)
                value_97 = int(value_96) & ((1 << 64) - 1)
                if value_97 < 0 or value_97 >= len(value_93.cells):
                    raise PortableFault(1, None)
                value_98 = value_93.cells[value_97]
                value_98 = value_98._value if not value_98._state else value_98.get()
                value_99 = value_98 == "auto"
                value_91 = value_99
            value_100 = value_91
            if not value_100:
                break
            try:
                value_101 = local_t2p_l14_1e0578a88a_87
                value_102 = value_101 - 1.0
                local_t2p_l14_1e0578a88a_87 = value_102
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
        value_103 = local_t2p_l11_3de17e38ad_10
        if value_103 is None:
            raise PortableFault(1, None)
        value_104 = value_103._value if not value_103._state else value_103.get()
        value_105 = 0.0
        if math.isnan(value_105):
            value_105 = 0
        elif math.isinf(value_105):
            value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
        else:
            value_105 = int(value_105)
        value_106 = int(value_105) & ((1 << 64) - 1)
        if value_106 < 0 or value_106 >= len(value_104.cells):
            raise PortableFault(1, None)
        value_107 = value_104.cells[value_106]
        value_107 = value_107._value if not value_107._state else value_107.get()
        local_t2p_l15_c11a0aeb31_107 = value_107
        local_t2p_l16_0ee134e0ea_108 = 1.0
        while True:
            value_110 = local_t2p_l16_0ee134e0ea_108
            value_111 = local_t2p_l14_1e0578a88a_87
            value_112 = value_110 < value_111
            value_113 = value_112
            if not value_113:
                break
            try:
                value_114 = local_t2p_l15_c11a0aeb31_107
                value_115 = local_t2p_l11_3de17e38ad_10
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115._value if not value_115._state else value_115.get()
                value_117 = local_t2p_l16_0ee134e0ea_108
                value_118 = value_117
                if math.isnan(value_118):
                    value_118 = 0
                elif math.isinf(value_118):
                    value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                else:
                    value_118 = int(value_118)
                value_119 = int(value_118) & ((1 << 64) - 1)
                if value_119 < 0 or value_119 >= len(value_116.cells):
                    raise PortableFault(1, None)
                value_120 = value_116.cells[value_119]
                value_120 = value_120._value if not value_120._state else value_120.get()
                value_121 = " / " + value_120
                value_122 = value_114 + value_121
                local_t2p_l15_c11a0aeb31_107 = value_122
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_123 = local_t2p_l16_0ee134e0ea_108
                value_124 = value_123 + 1.0
                local_t2p_l16_0ee134e0ea_108 = value_124
            except _Continue:
                continue
            except _Break:
                break
        value_125 = local_t2p_l15_c11a0aeb31_107
        return value_125
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b = False
def fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b(state, local_t2p_l17_abcbcd630c_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
    global _linked_fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b, unit_98bdfc8f3ce0
    if not _linked_fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        _linked_fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b = True
    try:
        local_t2p_l18_8601e4b9fd_1 = ""
        local_t2p_l19_4c1a73dcb3_2 = False
        local_t2p_l20_414de710bd_3 = False
        local_t2p_l21_5df930dc86_4 = 0.0
        while True:
            value_6 = local_t2p_l21_5df930dc86_4
            value_7 = local_t2p_l17_abcbcd630c_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_6 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l17_abcbcd630c_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = local_t2p_l21_5df930dc86_4
                value_17 = value_16
                if math.isnan(value_17):
                    value_17 = 0
                elif math.isinf(value_17):
                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                else:
                    value_17 = int(value_17)
                value_18 = int(value_17) & ((1 << 64) - 1)
                if value_18 < 0 or value_18 >= len(value_15.cells):
                    raise PortableFault(1, None)
                value_19 = value_15.cells[value_18]
                value_19 = value_19._value if not value_19._state else value_19.get()
                local_t2p_l22_ac72df1520_19 = value_19
                value_21 = local_t2p_l22_ac72df1520_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                local_t2p_l23_70c7383ef8_23 = value_23
                value_25 = local_t2p_l22_ac72df1520_19
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                local_t2p_l24_80c640f929_27 = value_27
                value_29 = local_t2p_l23_70c7383ef8_23
                value_30 = unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b(state, value_29, True)
                if value_30:
                    value_31 = local_t2p_l23_70c7383ef8_23
                    value_32 = value_31 == "grid-column-start"
                    value_33 = value_32
                    if not value_32:
                        value_34 = local_t2p_l23_70c7383ef8_23
                        value_35 = value_34 == "grid-column-end"
                        value_33 = value_35
                    local_t2p_l25_e68f9c066f_35 = value_33
                    value_37 = local_t2p_l25_e68f9c066f_35
                    if value_37:
                        value_39 = local_t2p_l19_4c1a73dcb3_2
                        value_38 = value_39
                    else:
                        value_40 = local_t2p_l20_414de710bd_3
                        value_38 = value_40
                    if value_38:
                        raise _Continue()
                    else:
                        pass
                    value_41 = local_t2p_l17_abcbcd630c_0
                    value_42 = local_t2p_l22_ac72df1520_19
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                    value_45 = fn_t2p_rt_browser_style_ts_placement_2524___03cd137729(state, value_41, "grid-area", value_44, True)
                    local_t2p_l26_3953cfda15_45 = value_45
                    value_47 = local_t2p_l26_3953cfda15_45
                    value_48 = value_47 != ""
                    if value_48:
                        local_t2p_l23_70c7383ef8_23 = "grid-area"
                        value_49 = local_t2p_l26_3953cfda15_45
                        local_t2p_l24_80c640f929_27 = value_49
                        local_t2p_l19_4c1a73dcb3_2 = True
                        local_t2p_l20_414de710bd_3 = True
                    else:
                        value_50 = local_t2p_l25_e68f9c066f_35
                        if value_50:
                            value_51 = "grid-column"
                        else:
                            value_51 = "grid-row"
                        local_t2p_l27_bbe1d21ecf_51 = value_51
                        value_53 = local_t2p_l17_abcbcd630c_0
                        value_54 = local_t2p_l27_bbe1d21ecf_51
                        value_55 = local_t2p_l22_ac72df1520_19
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55._value if not value_55._state else value_55.get()
                        value_57 = (value_56._fields[2].get() if value_56._addressed & (1 << 2) else value_56._fields[2])
                        value_58 = fn_t2p_rt_browser_style_ts_placement_2524___03cd137729(state, value_53, value_54, value_57, True)
                        local_t2p_l28_fa5f01525c_58 = value_58
                        value_60 = local_t2p_l28_fa5f01525c_58
                        value_61 = value_60 != ""
                        if value_61:
                            value_62 = local_t2p_l27_bbe1d21ecf_51
                            local_t2p_l23_70c7383ef8_23 = value_62
                            value_63 = local_t2p_l28_fa5f01525c_58
                            local_t2p_l24_80c640f929_27 = value_63
                            value_64 = local_t2p_l25_e68f9c066f_35
                            if value_64:
                                def value_65():
                                    nonlocal local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3, local_t2p_l21_5df930dc86_4, local_t2p_l23_70c7383ef8_23, local_t2p_l24_80c640f929_27, local_t2p_l25_e68f9c066f_35, local_t2p_l26_3953cfda15_45, local_t2p_l27_bbe1d21ecf_51, local_t2p_l28_fa5f01525c_58
                                    local_t2p_l19_4c1a73dcb3_2 = True
                                value_65()
                            else:
                                def value_66():
                                    nonlocal local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3, local_t2p_l21_5df930dc86_4, local_t2p_l23_70c7383ef8_23, local_t2p_l24_80c640f929_27, local_t2p_l25_e68f9c066f_35, local_t2p_l26_3953cfda15_45, local_t2p_l27_bbe1d21ecf_51, local_t2p_l28_fa5f01525c_58
                                    local_t2p_l20_414de710bd_3 = True
                                value_66()
                        else:
                            pass
                else:
                    pass
                value_67 = local_t2p_l23_70c7383ef8_23
                value_68 = value_67 == "overflow-x"
                value_69 = value_68
                if value_68:
                    value_70 = local_t2p_l21_5df930dc86_4
                    value_71 = value_70 + 1.0
                    value_72 = local_t2p_l17_abcbcd630c_0
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72._value if not value_72._state else value_72.get()
                    value_74 = len(value_73.cells)
                    value_75 = int(value_74) & ((1 << 64) - 1)
                    value_76 = float(value_75)
                    value_77 = value_71 < value_76
                    value_69 = value_77
                value_78 = value_69
                if value_69:
                    value_79 = local_t2p_l17_abcbcd630c_0
                    if value_79 is None:
                        raise PortableFault(1, None)
                    value_80 = value_79._value if not value_79._state else value_79.get()
                    value_81 = local_t2p_l21_5df930dc86_4
                    value_82 = value_81 + 1.0
                    value_83 = value_82
                    if math.isnan(value_83):
                        value_83 = 0
                    elif math.isinf(value_83):
                        value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                    else:
                        value_83 = int(value_83)
                    value_84 = int(value_83) & ((1 << 64) - 1)
                    if value_84 < 0 or value_84 >= len(value_80.cells):
                        raise PortableFault(1, None)
                    value_85 = value_80.cells[value_84]
                    value_85 = value_85._value if not value_85._state else value_85.get()
                    if value_85 is None:
                        raise PortableFault(1, None)
                    value_86 = value_85._value if not value_85._state else value_85.get()
                    value_87 = (value_86._fields[0].get() if value_86._addressed & (1 << 0) else value_86._fields[0])
                    value_88 = value_87 == "overflow-y"
                    value_78 = value_88
                value_89 = value_78
                if value_78:
                    value_90 = local_t2p_l17_abcbcd630c_0
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90._value if not value_90._state else value_90.get()
                    value_92 = local_t2p_l21_5df930dc86_4
                    value_93 = value_92 + 1.0
                    value_94 = value_93
                    if math.isnan(value_94):
                        value_94 = 0
                    elif math.isinf(value_94):
                        value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                    else:
                        value_94 = int(value_94)
                    value_95 = int(value_94) & ((1 << 64) - 1)
                    if value_95 < 0 or value_95 >= len(value_91.cells):
                        raise PortableFault(1, None)
                    value_96 = value_91.cells[value_95]
                    value_96 = value_96._value if not value_96._state else value_96.get()
                    if value_96 is None:
                        raise PortableFault(1, None)
                    value_97 = value_96._value if not value_96._state else value_96.get()
                    value_98 = (value_97._fields[2].get() if value_97._addressed & (1 << 2) else value_97._fields[2])
                    value_99 = local_t2p_l22_ac72df1520_19
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99._value if not value_99._state else value_99.get()
                    value_101 = (value_100._fields[2].get() if value_100._addressed & (1 << 2) else value_100._fields[2])
                    value_102 = value_98 == value_101
                    value_89 = value_102
                if value_89:
                    local_t2p_l23_70c7383ef8_23 = "overflow"
                    value_103 = local_t2p_l21_5df930dc86_4
                    value_104 = value_103 + 1.0
                    local_t2p_l21_5df930dc86_4 = value_104
                    value_105 = local_t2p_l17_abcbcd630c_0
                    if value_105 is None:
                        raise PortableFault(1, None)
                    value_106 = value_105._value if not value_105._state else value_105.get()
                    value_107 = local_t2p_l21_5df930dc86_4
                    value_108 = value_107
                    if math.isnan(value_108):
                        value_108 = 0
                    elif math.isinf(value_108):
                        value_108 = ((1 << 64) - 1) if value_108 > 0 else 0
                    else:
                        value_108 = int(value_108)
                    value_109 = int(value_108) & ((1 << 64) - 1)
                    if value_109 < 0 or value_109 >= len(value_106.cells):
                        raise PortableFault(1, None)
                    value_110 = value_106.cells[value_109]
                    value_110 = value_110._value if not value_110._state else value_110.get()
                    if value_110 is None:
                        raise PortableFault(1, None)
                    value_111 = value_110._value if not value_110._state else value_110.get()
                    value_112 = (value_111._fields[1].get() if value_111._addressed & (1 << 1) else value_111._fields[1])
                    value_113 = local_t2p_l24_80c640f929_27
                    value_114 = value_112 != value_113
                    if value_114:
                        value_115 = local_t2p_l24_80c640f929_27
                        value_116 = local_t2p_l17_abcbcd630c_0
                        if value_116 is None:
                            raise PortableFault(1, None)
                        value_117 = value_116._value if not value_116._state else value_116.get()
                        value_118 = local_t2p_l21_5df930dc86_4
                        value_119 = value_118
                        if math.isnan(value_119):
                            value_119 = 0
                        elif math.isinf(value_119):
                            value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                        else:
                            value_119 = int(value_119)
                        value_120 = int(value_119) & ((1 << 64) - 1)
                        if value_120 < 0 or value_120 >= len(value_117.cells):
                            raise PortableFault(1, None)
                        value_121 = value_117.cells[value_120]
                        value_121 = value_121._value if not value_121._state else value_121.get()
                        if value_121 is None:
                            raise PortableFault(1, None)
                        value_122 = value_121._value if not value_121._state else value_121.get()
                        value_123 = (value_122._fields[1].get() if value_122._addressed & (1 << 1) else value_122._fields[1])
                        value_124 = " " + value_123
                        value_125 = value_115 + value_124
                        local_t2p_l24_80c640f929_27 = value_125
                    else:
                        pass
                else:
                    pass
                value_126 = local_t2p_l18_8601e4b9fd_1
                value_127 = local_t2p_l18_8601e4b9fd_1
                value_128 = value_127 == ""
                if value_128:
                    value_129 = ""
                else:
                    value_129 = " "
                value_130 = local_t2p_l23_70c7383ef8_23
                value_131 = value_129 + value_130
                value_132 = value_131 + ": "
                value_133 = local_t2p_l24_80c640f929_27
                value_134 = value_132 + value_133
                value_135 = local_t2p_l22_ac72df1520_19
                if value_135 is None:
                    raise PortableFault(1, None)
                value_136 = value_135._value if not value_135._state else value_135.get()
                value_137 = (value_136._fields[2].get() if value_136._addressed & (1 << 2) else value_136._fields[2])
                if value_137:
                    value_138 = " !important"
                else:
                    value_138 = ""
                value_139 = value_134 + value_138
                value_140 = value_139 + ";"
                value_141 = value_126 + value_140
                local_t2p_l18_8601e4b9fd_1 = value_141
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_142 = local_t2p_l21_5df930dc86_4
                value_143 = value_142 + 1.0
                local_t2p_l21_5df930dc86_4 = value_143
            except _Continue:
                continue
            except _Break:
                break
        value_144 = local_t2p_l18_8601e4b9fd_1
        return value_144
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_style_ts_jsBrowserStylesR_d95ef3a9b3(state, local_t2p_l176_e12fe5541c_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserStylesR_d95ef3a9b3"
    if not _by_value:
        local_t2p_l176_e12fe5541c_0 = local_t2p_l176_e12fe5541c_0._value if not local_t2p_l176_e12fe5541c_0._state else local_t2p_l176_e12fe5541c_0.get()
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l176_e12fe5541c_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = _Vector([], 0)
        local_t2p_l177_6943ff4e80_7 = _Cell(value_7)
        value_9 = local_t2p_l177_6943ff4e80_7
        value_10 = value_9
        if value_2 is not None:
            raise value_2
        value_3._cell(1).value = value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5 = False
def fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5(state, local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5"
    if not _by_value:
        local_t2p_l258_e93f55970c_0 = local_t2p_l258_e93f55970c_0._value if not local_t2p_l258_e93f55970c_0._state else local_t2p_l258_e93f55970c_0.get()
        local_t2p_l259_a965fa378c_1 = local_t2p_l259_a965fa378c_1._value if not local_t2p_l259_a965fa378c_1._state else local_t2p_l259_a965fa378c_1.get()
        local_t2p_l260_14554628c3_2 = local_t2p_l260_14554628c3_2._value if not local_t2p_l260_14554628c3_2._state else local_t2p_l260_14554628c3_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5, unit_42e4f92d4c43, unit_abede5e06c06
    if not _linked_fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_3 as unit_abede5e06c06
        _linked_fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5 = True
    try:
        value_4 = local_t2p_l258_e93f55970c_0
        value_5 = value_4.encode('utf-16-le')
        def value_6(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_7 = value_6(value_5)
        local_t2p_l261_2cf8e99793_7 = _Cell(value_7)
        value_9 = local_t2p_l261_2cf8e99793_7
        value_10 = value_9
        local_t2p_l262_1a84a42345_10 = value_10
        local_t2p_l263_8a9df07565_11 = 0.0
        local_t2p_l264_f5e4a8caf5_12 = 0.0
        local_t2p_l265_b22032509d_13 = 0.0
        local_t2p_l266_fee92970db_14 = 0.0
        local_t2p_l267_652bd99482_15 = 0.0
        while True:
            value_17 = local_t2p_l267_652bd99482_15
            value_18 = local_t2p_l262_1a84a42345_10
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
                value_25 = local_t2p_l262_1a84a42345_10
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l267_652bd99482_15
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
                local_t2p_l268_7121389634_30 = value_30
                value_32 = local_t2p_l268_7121389634_30
                value_33 = value_32 == 92.0
                if value_33:
                    value_34 = local_t2p_l267_652bd99482_15
                    value_35 = value_34 + 1.0
                    local_t2p_l267_652bd99482_15 = value_35
                    raise _Continue()
                else:
                    pass
                value_36 = local_t2p_l266_fee92970db_14
                value_37 = value_36 != 0.0
                if value_37:
                    value_38 = local_t2p_l268_7121389634_30
                    value_39 = local_t2p_l266_fee92970db_14
                    value_40 = value_38 == value_39
                    if value_40:
                        local_t2p_l266_fee92970db_14 = 0.0
                    else:
                        pass
                    raise _Continue()
                else:
                    pass
                value_41 = local_t2p_l268_7121389634_30
                value_42 = value_41 == 34.0
                value_43 = value_42
                if not value_42:
                    value_44 = local_t2p_l268_7121389634_30
                    value_45 = value_44 == 39.0
                    value_43 = value_45
                if value_43:
                    value_46 = local_t2p_l268_7121389634_30
                    local_t2p_l266_fee92970db_14 = value_46
                    raise _Continue()
                else:
                    pass
                value_47 = local_t2p_l268_7121389634_30
                value_48 = value_47 == 47.0
                value_49 = value_48
                if value_48:
                    value_50 = local_t2p_l267_652bd99482_15
                    value_51 = value_50 + 1.0
                    value_52 = local_t2p_l262_1a84a42345_10
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = len(value_53.cells)
                    value_55 = int(value_54) & ((1 << 64) - 1)
                    value_56 = float(value_55)
                    value_57 = value_51 < value_56
                    value_49 = value_57
                value_58 = value_49
                if value_49:
                    value_59 = local_t2p_l262_1a84a42345_10
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59._value if not value_59._state else value_59.get()
                    value_61 = local_t2p_l267_652bd99482_15
                    value_62 = value_61 + 1.0
                    value_63 = value_62
                    if math.isnan(value_63):
                        value_63 = 0
                    elif math.isinf(value_63):
                        value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                    else:
                        value_63 = int(value_63)
                    value_64 = int(value_63) & ((1 << 64) - 1)
                    if value_64 < 0 or value_64 >= len(value_60.cells):
                        raise PortableFault(1, None)
                    value_65 = value_60.cells[value_64]
                    value_65 = value_65._value if not value_65._state else value_65.get()
                    value_66 = value_65 == 42.0
                    value_58 = value_66
                if value_58:
                    value_67 = local_t2p_l267_652bd99482_15
                    value_68 = value_67 + 2.0
                    local_t2p_l267_652bd99482_15 = value_68
                    while True:
                        value_69 = local_t2p_l267_652bd99482_15
                        value_70 = value_69 + 1.0
                        value_71 = local_t2p_l262_1a84a42345_10
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71._value if not value_71._state else value_71.get()
                        value_73 = len(value_72.cells)
                        value_74 = int(value_73) & ((1 << 64) - 1)
                        value_75 = float(value_74)
                        value_76 = value_70 < value_75
                        value_77 = value_76
                        if value_76:
                            value_78 = local_t2p_l262_1a84a42345_10
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78._value if not value_78._state else value_78.get()
                            value_80 = local_t2p_l267_652bd99482_15
                            value_81 = value_80
                            if math.isnan(value_81):
                                value_81 = 0
                            elif math.isinf(value_81):
                                value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                            else:
                                value_81 = int(value_81)
                            value_82 = int(value_81) & ((1 << 64) - 1)
                            if value_82 < 0 or value_82 >= len(value_79.cells):
                                raise PortableFault(1, None)
                            value_83 = value_79.cells[value_82]
                            value_83 = value_83._value if not value_83._state else value_83.get()
                            value_84 = value_83 == 42.0
                            value_85 = value_84
                            if value_84:
                                value_86 = local_t2p_l262_1a84a42345_10
                                if value_86 is None:
                                    raise PortableFault(1, None)
                                value_87 = value_86._value if not value_86._state else value_86.get()
                                value_88 = local_t2p_l267_652bd99482_15
                                value_89 = value_88 + 1.0
                                value_90 = value_89
                                if math.isnan(value_90):
                                    value_90 = 0
                                elif math.isinf(value_90):
                                    value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                else:
                                    value_90 = int(value_90)
                                value_91 = int(value_90) & ((1 << 64) - 1)
                                if value_91 < 0 or value_91 >= len(value_87.cells):
                                    raise PortableFault(1, None)
                                value_92 = value_87.cells[value_91]
                                value_92 = value_92._value if not value_92._state else value_92.get()
                                value_93 = value_92 == 47.0
                                value_85 = value_93
                            value_94 = not (value_85)
                            value_77 = value_94
                        value_95 = value_77
                        if not value_95:
                            break
                        try:
                            value_96 = local_t2p_l267_652bd99482_15
                            value_97 = value_96 + 1.0
                            local_t2p_l267_652bd99482_15 = value_97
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
                    value_98 = local_t2p_l267_652bd99482_15
                    value_99 = value_98 + 1.0
                    local_t2p_l267_652bd99482_15 = value_99
                    value_100 = local_t2p_l264_f5e4a8caf5_12
                    value_101 = value_100 == 0.0
                    if value_101:
                        value_102 = local_t2p_l267_652bd99482_15
                        value_103 = value_102 + 1.0
                        local_t2p_l263_8a9df07565_11 = value_103
                    else:
                        pass
                    raise _Continue()
                else:
                    pass
                value_104 = local_t2p_l268_7121389634_30
                value_105 = value_104 == 59.0
                value_106 = value_105
                if value_105:
                    value_107 = local_t2p_l264_f5e4a8caf5_12
                    value_108 = value_107 == 0.0
                    value_106 = value_108
                if value_106:
                    value_109 = local_t2p_l267_652bd99482_15
                    value_110 = value_109 + 1.0
                    local_t2p_l263_8a9df07565_11 = value_110
                    raise _Continue()
                else:
                    pass
                value_111 = local_t2p_l268_7121389634_30
                value_112 = value_111 == 123.0
                if value_112:
                    value_113 = local_t2p_l264_f5e4a8caf5_12
                    value_114 = value_113 == 0.0
                    if value_114:
                        value_115 = local_t2p_l267_652bd99482_15
                        local_t2p_l265_b22032509d_13 = value_115
                    else:
                        pass
                    value_116 = local_t2p_l264_f5e4a8caf5_12
                    value_117 = value_116 + 1.0
                    local_t2p_l264_f5e4a8caf5_12 = value_117
                    raise _Continue()
                else:
                    pass
                value_118 = local_t2p_l268_7121389634_30
                value_119 = value_118 != 125.0
                value_120 = value_119
                if not value_119:
                    value_121 = local_t2p_l264_f5e4a8caf5_12
                    value_122 = value_121 == 0.0
                    value_120 = value_122
                if value_120:
                    raise _Continue()
                else:
                    pass
                value_123 = local_t2p_l264_f5e4a8caf5_12
                value_124 = value_123 - 1.0
                local_t2p_l264_f5e4a8caf5_12 = value_124
                value_125 = local_t2p_l264_f5e4a8caf5_12
                value_126 = value_125 != 0.0
                if value_126:
                    raise _Continue()
                else:
                    pass
                value_127 = local_t2p_l262_1a84a42345_10
                value_128 = local_t2p_l263_8a9df07565_11
                value_129 = local_t2p_l265_b22032509d_13
                value_130 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_127, value_128, value_129, True)
                local_t2p_l269_2fffba3d24_130 = value_130
                value_132 = local_t2p_l269_2fffba3d24_130
                value_133 = value_132 == "@media(prefers-color-scheme:dark)"
                value_134 = value_133
                if not value_133:
                    value_135 = local_t2p_l269_2fffba3d24_130
                    value_136 = value_135 == "@media(prefers-color-scheme:light)"
                    value_134 = value_136
                if value_134:
                    value_137 = local_t2p_l259_a965fa378c_1
                    value_138 = local_t2p_l269_2fffba3d24_130
                    value_139 = value_138 == "@media(prefers-color-scheme:dark)"
                    value_140 = value_137 == value_139
                    if value_140:
                        value_141 = local_t2p_l262_1a84a42345_10
                        if value_141 is None:
                            raise PortableFault(1, None)
                        value_142 = value_141._value if not value_141._state else value_141.get()
                        value_143 = local_t2p_l265_b22032509d_13
                        value_144 = value_143 + 1.0
                        value_145 = value_144
                        if math.isnan(value_145):
                            value_145 = 0
                        elif math.isinf(value_145):
                            value_145 = ((1 << 64) - 1) if value_145 > 0 else 0
                        else:
                            value_145 = int(value_145)
                        value_146 = int(value_145) & ((1 << 64) - 1)
                        value_147 = local_t2p_l267_652bd99482_15
                        value_148 = value_147
                        if math.isnan(value_148):
                            value_148 = 0
                        elif math.isinf(value_148):
                            value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                        else:
                            value_148 = int(value_148)
                        value_149 = int(value_148) & ((1 << 64) - 1)
                        if value_146 < 0 or value_149 < value_146 or value_149 > len(value_142.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_150 = bytearray()
                        for value_151 in range(value_146, value_149):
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
                        value_155 = local_t2p_l259_a965fa378c_1
                        value_156 = local_t2p_l260_14554628c3_2
                        value_157 = fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5(state, value_154, value_155, value_156, True)
                    else:
                        pass
                else:
                    value_158 = local_t2p_l269_2fffba3d24_130
                    value_159 = value_158 != ""
                    value_160 = value_159
                    if value_159:
                        value_161 = local_t2p_l262_1a84a42345_10
                        if value_161 is None:
                            raise PortableFault(1, None)
                        value_162 = value_161._value if not value_161._state else value_161.get()
                        value_163 = local_t2p_l263_8a9df07565_11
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
                        value_167 = value_166 == 64.0
                        value_160 = value_167
                    value_168 = value_160
                    if value_160:
                        value_169 = local_t2p_l269_2fffba3d24_130
                        value_170 = unit_abede5e06c06.fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca(state, value_169, True)
                        value_168 = value_170
                    if value_168:
                        value_171 = local_t2p_l262_1a84a42345_10
                        if value_171 is None:
                            raise PortableFault(1, None)
                        value_172 = value_171._value if not value_171._state else value_171.get()
                        value_173 = local_t2p_l265_b22032509d_13
                        value_174 = value_173 + 1.0
                        value_175 = value_174
                        if math.isnan(value_175):
                            value_175 = 0
                        elif math.isinf(value_175):
                            value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
                        else:
                            value_175 = int(value_175)
                        value_176 = int(value_175) & ((1 << 64) - 1)
                        value_177 = local_t2p_l267_652bd99482_15
                        value_178 = value_177
                        if math.isnan(value_178):
                            value_178 = 0
                        elif math.isinf(value_178):
                            value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                        else:
                            value_178 = int(value_178)
                        value_179 = int(value_178) & ((1 << 64) - 1)
                        if value_176 < 0 or value_179 < value_176 or value_179 > len(value_172.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_180 = bytearray()
                        for value_181 in range(value_176, value_179):
                            value_182 = value_172.cells[value_181]
                            value_182 = value_182._value if not value_182._state else value_182.get()
                            if not (0 <= value_182 <= 65535) or int(value_182) != value_182:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_183 = int(value_182)
                            value_180.append(value_183 & 255)
                            value_180.append(value_183 >> 8)
                        try:
                            value_184 = value_180.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_185 = local_t2p_l259_a965fa378c_1
                        value_186 = local_t2p_l260_14554628c3_2
                        value_187 = fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5(state, value_184, value_185, value_186, True)
                    else:
                        value_188 = local_t2p_l269_2fffba3d24_130
                        value_189 = value_188 != ""
                        value_190 = value_189
                        if value_189:
                            value_191 = local_t2p_l262_1a84a42345_10
                            if value_191 is None:
                                raise PortableFault(1, None)
                            value_192 = value_191._value if not value_191._state else value_191.get()
                            value_193 = local_t2p_l263_8a9df07565_11
                            value_194 = value_193
                            if math.isnan(value_194):
                                value_194 = 0
                            elif math.isinf(value_194):
                                value_194 = ((1 << 64) - 1) if value_194 > 0 else 0
                            else:
                                value_194 = int(value_194)
                            value_195 = int(value_194) & ((1 << 64) - 1)
                            if value_195 < 0 or value_195 >= len(value_192.cells):
                                raise PortableFault(1, None)
                            value_196 = value_192.cells[value_195]
                            value_196 = value_196._value if not value_196._state else value_196.get()
                            value_197 = value_196 != 64.0
                            value_190 = value_197
                        if value_190:
                            value_198 = _Vector([], 0)
                            local_t2p_l270_e75ef8568a_198 = _Cell(value_198)
                            value_200 = local_t2p_l270_e75ef8568a_198
                            value_201 = value_200
                            local_t2p_l271_bf8de92c10_201 = value_201
                            local_t2p_l272_de3e04135b_202 = 0.0
                            value_204 = local_t2p_l263_8a9df07565_11
                            local_t2p_l273_599ca134c8_204 = value_204
                            while True:
                                value_206 = local_t2p_l273_599ca134c8_204
                                value_207 = local_t2p_l265_b22032509d_13
                                value_208 = value_206 <= value_207
                                value_209 = value_208
                                if not value_209:
                                    break
                                try:
                                    def value_210():
                                        nonlocal local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2, local_t2p_l263_8a9df07565_11, local_t2p_l264_f5e4a8caf5_12, local_t2p_l265_b22032509d_13, local_t2p_l266_fee92970db_14, local_t2p_l267_652bd99482_15, local_t2p_l268_7121389634_30, local_t2p_l269_2fffba3d24_130, local_t2p_l272_de3e04135b_202, local_t2p_l273_599ca134c8_204
                                        value_211 = local_t2p_l262_1a84a42345_10
                                        if value_211 is None:
                                            raise PortableFault(1, None)
                                        value_212 = value_211._value if not value_211._state else value_211.get()
                                        value_213 = local_t2p_l273_599ca134c8_204
                                        value_214 = value_213
                                        if math.isnan(value_214):
                                            value_214 = 0
                                        elif math.isinf(value_214):
                                            value_214 = ((1 << 64) - 1) if value_214 > 0 else 0
                                        else:
                                            value_214 = int(value_214)
                                        value_215 = int(value_214) & ((1 << 64) - 1)
                                        if value_215 < 0 or value_215 >= len(value_212.cells):
                                            raise PortableFault(1, None)
                                        value_216 = value_212.cells[value_215]
                                        value_216 = value_216._value if not value_216._state else value_216.get()
                                        value_217 = value_216 == 40.0
                                        value_218 = value_217
                                        if not value_217:
                                            value_219 = local_t2p_l262_1a84a42345_10
                                            if value_219 is None:
                                                raise PortableFault(1, None)
                                            value_220 = value_219._value if not value_219._state else value_219.get()
                                            value_221 = local_t2p_l273_599ca134c8_204
                                            value_222 = value_221
                                            if math.isnan(value_222):
                                                value_222 = 0
                                            elif math.isinf(value_222):
                                                value_222 = ((1 << 64) - 1) if value_222 > 0 else 0
                                            else:
                                                value_222 = int(value_222)
                                            value_223 = int(value_222) & ((1 << 64) - 1)
                                            if value_223 < 0 or value_223 >= len(value_220.cells):
                                                raise PortableFault(1, None)
                                            value_224 = value_220.cells[value_223]
                                            value_224 = value_224._value if not value_224._state else value_224.get()
                                            value_225 = value_224 == 91.0
                                            value_218 = value_225
                                        if value_218:
                                            value_226 = local_t2p_l272_de3e04135b_202
                                            value_227 = value_226 + 1.0
                                            local_t2p_l272_de3e04135b_202 = value_227
                                        else:
                                            pass
                                        value_228 = local_t2p_l262_1a84a42345_10
                                        if value_228 is None:
                                            raise PortableFault(1, None)
                                        value_229 = value_228._value if not value_228._state else value_228.get()
                                        value_230 = local_t2p_l273_599ca134c8_204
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
                                        value_234 = value_233 == 41.0
                                        value_235 = value_234
                                        if not value_234:
                                            value_236 = local_t2p_l262_1a84a42345_10
                                            if value_236 is None:
                                                raise PortableFault(1, None)
                                            value_237 = value_236._value if not value_236._state else value_236.get()
                                            value_238 = local_t2p_l273_599ca134c8_204
                                            value_239 = value_238
                                            if math.isnan(value_239):
                                                value_239 = 0
                                            elif math.isinf(value_239):
                                                value_239 = ((1 << 64) - 1) if value_239 > 0 else 0
                                            else:
                                                value_239 = int(value_239)
                                            value_240 = int(value_239) & ((1 << 64) - 1)
                                            if value_240 < 0 or value_240 >= len(value_237.cells):
                                                raise PortableFault(1, None)
                                            value_241 = value_237.cells[value_240]
                                            value_241 = value_241._value if not value_241._state else value_241.get()
                                            value_242 = value_241 == 93.0
                                            value_235 = value_242
                                        if value_235:
                                            value_243 = local_t2p_l272_de3e04135b_202
                                            value_244 = value_243 - 1.0
                                            local_t2p_l272_de3e04135b_202 = value_244
                                        else:
                                            pass
                                        value_245 = local_t2p_l273_599ca134c8_204
                                        value_246 = local_t2p_l265_b22032509d_13
                                        value_247 = value_245 == value_246
                                        value_248 = value_247
                                        if not value_247:
                                            value_249 = local_t2p_l262_1a84a42345_10
                                            if value_249 is None:
                                                raise PortableFault(1, None)
                                            value_250 = value_249._value if not value_249._state else value_249.get()
                                            value_251 = local_t2p_l273_599ca134c8_204
                                            value_252 = value_251
                                            if math.isnan(value_252):
                                                value_252 = 0
                                            elif math.isinf(value_252):
                                                value_252 = ((1 << 64) - 1) if value_252 > 0 else 0
                                            else:
                                                value_252 = int(value_252)
                                            value_253 = int(value_252) & ((1 << 64) - 1)
                                            if value_253 < 0 or value_253 >= len(value_250.cells):
                                                raise PortableFault(1, None)
                                            value_254 = value_250.cells[value_253]
                                            value_254 = value_254._value if not value_254._state else value_254.get()
                                            value_255 = value_254 == 44.0
                                            value_256 = value_255
                                            if value_255:
                                                value_257 = local_t2p_l272_de3e04135b_202
                                                value_258 = value_257 == 0.0
                                                value_256 = value_258
                                            value_248 = value_256
                                        if value_248:
                                            value_259 = local_t2p_l262_1a84a42345_10
                                            value_260 = local_t2p_l263_8a9df07565_11
                                            value_261 = local_t2p_l273_599ca134c8_204
                                            value_262 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_259, value_260, value_261, True)
                                            local_t2p_l274_814c01004e_262 = value_262
                                            value_264 = local_t2p_l274_814c01004e_262
                                            value_265 = value_264 != ""
                                            if value_265:
                                                value_266 = local_t2p_l271_bf8de92c10_201
                                                if value_266 is None:
                                                    raise PortableFault(1, None)
                                                value_267 = value_266._value if not value_266._state else value_266.get()
                                                value_268 = local_t2p_l274_814c01004e_262
                                                value_269 = value_267.capacity
                                                try:
                                                    value_267.cells.append(_Cell(value_268))
                                                    value_270 = len(value_267.cells)
                                                    value_267.capacity = value_269 if value_270 <= value_269 else max(value_270, max(1, value_269 * 2))
                                                    if value_267.capacity != value_269:
                                                        value_267.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                            else:
                                                pass
                                            value_271 = local_t2p_l273_599ca134c8_204
                                            value_272 = value_271 + 1.0
                                            local_t2p_l263_8a9df07565_11 = value_272
                                        else:
                                            pass
                                    value_210()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    def value_273():
                                        nonlocal local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1, local_t2p_l260_14554628c3_2, local_t2p_l263_8a9df07565_11, local_t2p_l264_f5e4a8caf5_12, local_t2p_l265_b22032509d_13, local_t2p_l266_fee92970db_14, local_t2p_l267_652bd99482_15, local_t2p_l268_7121389634_30, local_t2p_l269_2fffba3d24_130, local_t2p_l272_de3e04135b_202, local_t2p_l273_599ca134c8_204
                                        value_274 = local_t2p_l273_599ca134c8_204
                                        value_275 = value_274 + 1.0
                                        local_t2p_l273_599ca134c8_204 = value_275
                                    value_273()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                            value_276 = local_t2p_l260_14554628c3_2
                            value_277 = local_t2p_l271_bf8de92c10_201
                            value_278 = local_t2p_l262_1a84a42345_10
                            if value_278 is None:
                                raise PortableFault(1, None)
                            value_279 = value_278._value if not value_278._state else value_278.get()
                            value_280 = local_t2p_l265_b22032509d_13
                            value_281 = value_280 + 1.0
                            value_282 = value_281
                            if math.isnan(value_282):
                                value_282 = 0
                            elif math.isinf(value_282):
                                value_282 = ((1 << 64) - 1) if value_282 > 0 else 0
                            else:
                                value_282 = int(value_282)
                            value_283 = int(value_282) & ((1 << 64) - 1)
                            value_284 = local_t2p_l267_652bd99482_15
                            value_285 = value_284
                            if math.isnan(value_285):
                                value_285 = 0
                            elif math.isinf(value_285):
                                value_285 = ((1 << 64) - 1) if value_285 > 0 else 0
                            else:
                                value_285 = int(value_285)
                            value_286 = int(value_285) & ((1 << 64) - 1)
                            if value_283 < 0 or value_286 < value_283 or value_286 > len(value_279.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_287 = bytearray()
                            for value_288 in range(value_283, value_286):
                                value_289 = value_279.cells[value_288]
                                value_289 = value_289._value if not value_289._state else value_289.get()
                                if not (0 <= value_289 <= 65535) or int(value_289) != value_289:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_290 = int(value_289)
                                value_287.append(value_290 & 255)
                                value_287.append(value_290 >> 8)
                            try:
                                value_291 = value_287.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            if value_276 is None:
                                raise PortableFault(1, None)
                            value_292 = value_276.invoke(value_277, value_291)
                        else:
                            pass
                value_293 = local_t2p_l267_652bd99482_15
                value_294 = value_293 + 1.0
                local_t2p_l263_8a9df07565_11 = value_294
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_295 = local_t2p_l267_652bd99482_15
                value_296 = value_295 + 1.0
                local_t2p_l267_652bd99482_15 = value_296
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d = False
def fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d(state, local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d"
    if not _by_value:
        local_t2p_l458_738c2d6f83_0 = local_t2p_l458_738c2d6f83_0._value if not local_t2p_l458_738c2d6f83_0._state else local_t2p_l458_738c2d6f83_0.get()
        local_t2p_l459_f025a8fe43_1 = local_t2p_l459_f025a8fe43_1._value if not local_t2p_l459_f025a8fe43_1._state else local_t2p_l459_f025a8fe43_1.get()
        local_t2p_l460_9b507ad7c4_2 = local_t2p_l460_9b507ad7c4_2._value if not local_t2p_l460_9b507ad7c4_2._state else local_t2p_l460_9b507ad7c4_2.get()
        local_t2p_l461_2459c399db_3 = local_t2p_l461_2459c399db_3._value if not local_t2p_l461_2459c399db_3._state else local_t2p_l461_2459c399db_3.get()
    global _linked_fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d, unit_1b75432f32d2, unit_71732140551d, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d = True
    try:
        local_t2p_l462_8dbc4a143e_4 = False
        local_t2p_l463_04970c883d_5 = 0.0
        while True:
            value_7 = local_t2p_l463_04970c883d_5
            value_8 = local_t2p_l461_2459c399db_3
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = value_7 < value_12
            value_14 = value_13
            if value_13:
                value_15 = local_t2p_l462_8dbc4a143e_4
                value_16 = not (value_15)
                value_14 = value_16
            value_17 = value_14
            if not value_17:
                break
            try:
                value_18 = local_t2p_l461_2459c399db_3
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l463_04970c883d_5
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_23 = value_19.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                local_t2p_l464_06b95a23fa_25 = value_25
                local_t2p_l465_674f3ec0aa_26 = 0.0
                while True:
                    value_28 = local_t2p_l465_674f3ec0aa_26
                    value_29 = local_t2p_l464_06b95a23fa_25
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = len(value_30.cells)
                    value_32 = int(value_31) & ((1 << 64) - 1)
                    value_33 = float(value_32)
                    value_34 = value_28 < value_33
                    value_35 = value_34
                    if not value_35:
                        break
                    try:
                        value_36 = local_t2p_l464_06b95a23fa_25
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36._value if not value_36._state else value_36.get()
                        value_38 = local_t2p_l465_674f3ec0aa_26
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
                        local_t2p_l466_b2a921a891_41 = value_41
                        value_43 = local_t2p_l466_b2a921a891_41
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43._value if not value_43._state else value_43.get()
                        value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                        value_46 = value_45 == "scrollbar-gutter"
                        value_47 = value_46
                        if not value_46:
                            value_48 = local_t2p_l466_b2a921a891_41
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48._value if not value_48._state else value_48.get()
                            value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                            value_51 = value_50 == "overflow"
                            value_52 = value_51
                            if not value_51:
                                value_53 = local_t2p_l466_b2a921a891_41
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53._value if not value_53._state else value_53.get()
                                value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                                value_56 = value_55 == "overflow-y"
                                value_52 = value_56
                            value_57 = value_52
                            if value_52:
                                value_58 = local_t2p_l466_b2a921a891_41
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58._value if not value_58._state else value_58.get()
                                value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                                value_61 = value_60 == "scroll"
                                value_57 = value_61
                            value_47 = value_57
                        if value_47:
                            local_t2p_l462_8dbc4a143e_4 = True
                            raise _Break()
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_62 = local_t2p_l465_674f3ec0aa_26
                        value_63 = value_62 + 1.0
                        local_t2p_l465_674f3ec0aa_26 = value_63
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_64 = local_t2p_l463_04970c883d_5
                value_65 = value_64 + 1.0
                local_t2p_l463_04970c883d_5 = value_65
            except _Continue:
                continue
            except _Break:
                break
        value_66 = local_t2p_l462_8dbc4a143e_4
        value_67 = not (value_66)
        if value_67:
            return None
        else:
            pass
        value_68 = -(1.0)
        local_t2p_l467_77efe3b9a4_68 = value_68
        local_t2p_l468_2160f67ed6_69 = 0.0
        while True:
            value_71 = local_t2p_l468_2160f67ed6_69
            value_72 = local_t2p_l460_9b507ad7c4_2
            if value_72 is None:
                raise PortableFault(1, None)
            value_73 = value_72._value if not value_72._state else value_72.get()
            value_74 = len(value_73.cells)
            value_75 = int(value_74) & ((1 << 64) - 1)
            value_76 = float(value_75)
            value_77 = value_71 < value_76
            value_78 = value_77
            if not value_78:
                break
            try:
                value_79 = local_t2p_l460_9b507ad7c4_2
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = local_t2p_l468_2160f67ed6_69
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
                local_t2p_l469_aa49a37ac2_84 = value_84
                value_86 = local_t2p_l469_aa49a37ac2_84
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = (value_87._fields[0].get() if value_87._addressed & (1 << 0) else value_87._fields[0])
                value_89 = value_88 == "*"
                if value_89:
                    value_90 = 0.0
                else:
                    value_91 = local_t2p_l458_738c2d6f83_0
                    value_92 = local_t2p_l459_f025a8fe43_1
                    value_93 = local_t2p_l469_aa49a37ac2_84
                    if value_93 is None:
                        raise PortableFault(1, None)
                    value_94 = value_93._value if not value_93._state else value_93.get()
                    value_95 = (value_94._fields[0].get() if value_94._addressed & (1 << 0) else value_94._fields[0])
                    value_96 = unit_71732140551d.fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, value_91, value_92, value_95, True)
                    value_90 = value_96
                local_t2p_l470_0dc2b312c2_96 = value_90
                value_98 = local_t2p_l470_0dc2b312c2_96
                value_99 = value_98 < 0.0
                if value_99:
                    raise _Continue()
                else:
                    pass
                value_100 = local_t2p_l469_aa49a37ac2_84
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100._value if not value_100._state else value_100.get()
                value_102 = (value_101._fields[1].get() if value_101._addressed & (1 << 1) else value_101._fields[1])
                local_t2p_l471_c83676c4ec_102 = value_102
                value_104 = local_t2p_l467_77efe3b9a4_68
                value_105 = local_t2p_l469_aa49a37ac2_84
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105._value if not value_105._state else value_105.get()
                value_107 = (value_106._fields[2].get() if value_106._addressed & (1 << 2) else value_106._fields[2])
                value_108 = value_104 == value_107
                if value_108:
                    value_109 = local_t2p_l470_0dc2b312c2_96
                    value_110 = value_109 + 1.0
                    value_111 = local_t2p_l461_2459c399db_3
                    if value_111 is None:
                        raise PortableFault(1, None)
                    value_112 = value_111._value if not value_111._state else value_111.get()
                    value_113 = local_t2p_l461_2459c399db_3
                    if value_113 is None:
                        raise PortableFault(1, None)
                    value_114 = value_113._value if not value_113._state else value_113.get()
                    value_115 = len(value_114.cells)
                    value_116 = int(value_115) & ((1 << 64) - 1)
                    value_117 = float(value_116)
                    value_118 = value_117 - 1.0
                    value_119 = value_118
                    if math.isnan(value_119):
                        value_119 = 0
                    elif math.isinf(value_119):
                        value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                    else:
                        value_119 = int(value_119)
                    value_120 = int(value_119) & ((1 << 64) - 1)
                    if value_120 < 0 or value_120 >= len(value_112.cells):
                        raise PortableFault(1, None)
                    value_121 = value_112.cells[value_120]
                    value_121 = value_121._value if not value_121._state else value_121.get()
                    if value_121 is None:
                        raise PortableFault(1, None)
                    value_122 = value_121._value if not value_121._state else value_121.get()
                    value_123 = (value_122._fields[1].get() if value_122._addressed & (1 << 1) else value_122._fields[1])
                    value_124 = value_110 > value_123
                    if value_124:
                        value_125 = None
                        try:
                            value_127 = local_t2p_l461_2459c399db_3
                            if value_127 is None:
                                raise PortableFault(1, None)
                            value_128 = value_127._value if not value_127._state else value_127.get()
                            value_129 = local_t2p_l461_2459c399db_3
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129._value if not value_129._state else value_129.get()
                            value_131 = len(value_130.cells)
                            value_132 = int(value_131) & ((1 << 64) - 1)
                            value_133 = float(value_132)
                            value_134 = value_133 - 1.0
                            value_135 = value_134
                            if math.isnan(value_135):
                                value_135 = 0
                            elif math.isinf(value_135):
                                value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                            else:
                                value_135 = int(value_135)
                            value_136 = int(value_135) & ((1 << 64) - 1)
                            if value_136 < 0 or value_136 >= len(value_128.cells):
                                raise PortableFault(1, None)
                            value_137 = value_128.cells[value_136]
                            value_137 = value_137._value if not value_137._state else value_137.get()
                            if value_137 is None:
                                raise PortableFault(1, None)
                            value_138 = value_137._value if not value_137._state else value_137.get()
                            value_126 = value_138
                        except PortableFault as value_139:
                            value_125 = value_139
                            value_126 = None
                        value_140 = local_t2p_l470_0dc2b312c2_96
                        value_141 = value_140 + 1.0
                        if value_125 is not None:
                            raise value_125
                        value_126._cell(1).value = value_141
                    else:
                        pass
                    raise _Continue()
                else:
                    pass
                value_142 = local_t2p_l471_c83676c4ec_102
                if value_142 is None:
                    raise PortableFault(1, None)
                value_143 = value_142._value if not value_142._state else value_142.get()
                value_144 = (value_143._fields[3].get() if value_143._addressed & (1 << 3) else value_143._fields[3])
                value_145 = not (value_144)
                if value_145:
                    value_146 = None
                    try:
                        value_148 = local_t2p_l471_c83676c4ec_102
                        if value_148 is None:
                            raise PortableFault(1, None)
                        value_149 = value_148._value if not value_148._state else value_148.get()
                        value_147 = value_149
                    except PortableFault as value_150:
                        value_146 = value_150
                        value_147 = None
                    value_151 = local_t2p_l471_c83676c4ec_102
                    if value_151 is None:
                        raise PortableFault(1, None)
                    value_152 = value_151._value if not value_151._state else value_151.get()
                    value_153 = (value_152._fields[2].get() if value_152._addressed & (1 << 2) else value_152._fields[2])
                    value_154 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885(state, value_153, True, True)
                    if value_146 is not None:
                        raise value_146
                    value_147._cell(4).value = value_154
                    value_155 = None
                    try:
                        value_157 = local_t2p_l471_c83676c4ec_102
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157._value if not value_157._state else value_157.get()
                        value_156 = value_158
                    except PortableFault as value_159:
                        value_155 = value_159
                        value_156 = None
                    if value_155 is not None:
                        raise value_155
                    value_156._cell(3).value = True
                else:
                    pass
                value_160 = local_t2p_l461_2459c399db_3
                if value_160 is None:
                    raise PortableFault(1, None)
                value_161 = value_160._value if not value_160._state else value_160.get()
                value_162 = local_t2p_l470_0dc2b312c2_96
                value_163 = value_162 + 1.0
                value_164 = local_t2p_l471_c83676c4ec_102
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164._value if not value_164._state else value_164.get()
                value_166 = (value_165._fields[4].get() if value_165._addressed & (1 << 4) else value_165._fields[4])
                value_167 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("::-webkit-scrollbar", value_163, value_166)
                local_t2p_l472_0e053d156a_167 = _Cell(value_167)
                value_169 = local_t2p_l472_0e053d156a_167
                value_170 = value_169
                value_171 = value_161.capacity
                try:
                    value_161.cells.append(_Cell(value_170))
                    value_172 = len(value_161.cells)
                    value_161.capacity = value_171 if value_172 <= value_171 else max(value_172, max(1, value_171 * 2))
                    if value_161.capacity != value_171:
                        value_161.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_173 = local_t2p_l469_aa49a37ac2_84
                if value_173 is None:
                    raise PortableFault(1, None)
                value_174 = value_173._value if not value_173._state else value_173.get()
                value_175 = (value_174._fields[2].get() if value_174._addressed & (1 << 2) else value_174._fields[2])
                local_t2p_l467_77efe3b9a4_68 = value_175
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_176 = local_t2p_l468_2160f67ed6_69
                value_177 = value_176 + 1.0
                local_t2p_l468_2160f67ed6_69 = value_177
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc(state, local_t2p_l532_691e756ac2_0, local_t2p_l533_ecda6dd5e5_1, local_t2p_l534_4bfc2a95c8_2, local_t2p_l535_ce7ac7303c_3) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc, unit_2287a2607fec
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_7 as unit_2287a2607fec
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc = True
    try:
        value_5 = unit_2287a2607fec.fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a(state)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca(state, local_t2p_l650_18d74559bc_0, local_t2p_l651_34cfb1359f_1, local_t2p_l652_5894f26a25_2, local_t2p_l653_07b27e793e_3, local_t2p_l654_678a640f03_4, local_t2p_l655_353af15445_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca"
    if not _by_value:
        local_t2p_l650_18d74559bc_0 = local_t2p_l650_18d74559bc_0._value if not local_t2p_l650_18d74559bc_0._state else local_t2p_l650_18d74559bc_0.get()
        local_t2p_l651_34cfb1359f_1 = local_t2p_l651_34cfb1359f_1._value if not local_t2p_l651_34cfb1359f_1._state else local_t2p_l651_34cfb1359f_1.get()
        local_t2p_l652_5894f26a25_2 = local_t2p_l652_5894f26a25_2._value if not local_t2p_l652_5894f26a25_2._state else local_t2p_l652_5894f26a25_2.get()
        local_t2p_l653_07b27e793e_3 = local_t2p_l653_07b27e793e_3._value if not local_t2p_l653_07b27e793e_3._state else local_t2p_l653_07b27e793e_3.get()
        local_t2p_l654_678a640f03_4 = local_t2p_l654_678a640f03_4._value if not local_t2p_l654_678a640f03_4._state else local_t2p_l654_678a640f03_4.get()
        local_t2p_l655_353af15445_5 = local_t2p_l655_353af15445_5._value if not local_t2p_l655_353af15445_5._state else local_t2p_l655_353af15445_5.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca, unit_71732140551d
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca = True
    try:
        local_t2p_l656_cd98ff9fb5_6 = 0.0
        while True:
            value_8 = local_t2p_l656_cd98ff9fb5_6
            value_9 = local_t2p_l653_07b27e793e_3
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_8 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l653_07b27e793e_3
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l656_cd98ff9fb5_6
                value_19 = value_18
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                value_22 = local_t2p_l655_353af15445_5
                value_23 = value_21 == value_22
                if value_23:
                    value_24 = local_t2p_l654_678a640f03_4
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24._value if not value_24._state else value_24.get()
                    value_26 = local_t2p_l656_cd98ff9fb5_6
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
                    return value_29
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_30 = local_t2p_l656_cd98ff9fb5_6
                value_31 = value_30 + 1.0
                local_t2p_l656_cd98ff9fb5_6 = value_31
            except _Continue:
                continue
            except _Break:
                break
        value_32 = local_t2p_l650_18d74559bc_0
        value_33 = local_t2p_l655_353af15445_5
        value_34 = local_t2p_l651_34cfb1359f_1
        value_35 = local_t2p_l652_5894f26a25_2
        value_36 = unit_71732140551d.fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e(state, value_32, value_33, value_34, value_35, True)
        local_t2p_l657_7d4f4a1a81_36 = value_36
        value_38 = local_t2p_l653_07b27e793e_3
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = local_t2p_l655_353af15445_5
        value_41 = value_39.capacity
        try:
            value_39.cells.append(_Cell(value_40))
            value_42 = len(value_39.cells)
            value_39.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
            if value_39.capacity != value_41:
                value_39.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_43 = local_t2p_l654_678a640f03_4
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = local_t2p_l657_7d4f4a1a81_36
        value_46 = value_44.capacity
        try:
            value_44.cells.append(_Cell(value_45))
            value_47 = len(value_44.cells)
            value_44.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
            if value_44.capacity != value_46:
                value_44.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_48 = local_t2p_l657_7d4f4a1a81_36
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
