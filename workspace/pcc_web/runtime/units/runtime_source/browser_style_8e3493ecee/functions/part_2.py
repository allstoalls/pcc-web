# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131 = False
def fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
        local_t2p_l32_adacdc6612_2 = local_t2p_l32_adacdc6612_2._value if not local_t2p_l32_adacdc6612_2._state else local_t2p_l32_adacdc6612_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131, unit_ca9d0aa8d6b4
    if not _linked_fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        _linked_fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131 = True
    try:
        value_4 = local_t2p_l31_c45a39a612_1
        local_t2p_l33_2273933e52_4 = value_4
        value_6 = local_t2p_l32_adacdc6612_2
        local_t2p_l34_ff37ecc8ca_6 = value_6
        while True:
            value_8 = local_t2p_l33_2273933e52_4
            value_9 = local_t2p_l34_ff37ecc8ca_6
            value_10 = value_8 < value_9
            value_11 = value_10
            if value_10:
                value_12 = local_t2p_l30_f4b3324412_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l33_2273933e52_4
                value_15 = value_14
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_17 = value_13.cells[value_16]
                value_17 = value_17._value if not value_17._state else value_17.get()
                value_18 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_17, True)
                value_11 = value_18
            value_19 = value_11
            if not value_19:
                break
            try:
                value_20 = local_t2p_l33_2273933e52_4
                value_21 = value_20 + 1.0
                local_t2p_l33_2273933e52_4 = value_21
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
        while True:
            value_22 = local_t2p_l34_ff37ecc8ca_6
            value_23 = local_t2p_l33_2273933e52_4
            value_24 = value_22 > value_23
            value_25 = value_24
            if value_24:
                value_26 = local_t2p_l30_f4b3324412_0
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l34_ff37ecc8ca_6
                value_29 = value_28 - 1.0
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                if value_31 < 0 or value_31 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_32 = value_27.cells[value_31]
                value_32 = value_32._value if not value_32._state else value_32.get()
                value_33 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_32, True)
                value_25 = value_33
            value_34 = value_25
            if not value_34:
                break
            try:
                value_35 = local_t2p_l34_ff37ecc8ca_6
                value_36 = value_35 - 1.0
                local_t2p_l34_ff37ecc8ca_6 = value_36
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
        value_37 = local_t2p_l30_f4b3324412_0
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = local_t2p_l33_2273933e52_4
        value_40 = value_39
        if math.isnan(value_40):
            value_40 = 0
        elif math.isinf(value_40):
            value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
        else:
            value_40 = int(value_40)
        value_41 = int(value_40) & ((1 << 64) - 1)
        value_42 = local_t2p_l34_ff37ecc8ca_6
        value_43 = value_42
        if math.isnan(value_43):
            value_43 = 0
        elif math.isinf(value_43):
            value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
        else:
            value_43 = int(value_43)
        value_44 = int(value_43) & ((1 << 64) - 1)
        if value_41 < 0 or value_44 < value_41 or value_44 > len(value_38.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_45 = bytearray()
        for value_46 in range(value_41, value_44):
            value_47 = value_38.cells[value_46]
            value_47 = value_47._value if not value_47._state else value_47.get()
            if not (0 <= value_47 <= 65535) or int(value_47) != value_47:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_48 = int(value_47)
            value_45.append(value_48 & 255)
            value_45.append(value_48 >> 8)
        try:
            value_49 = value_45.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_49
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, local_t2p_l115_7d3eede67d_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9"
    if not _by_value:
        local_t2p_l115_7d3eede67d_0 = local_t2p_l115_7d3eede67d_0._value if not local_t2p_l115_7d3eede67d_0._state else local_t2p_l115_7d3eede67d_0.get()
    try:
        value_2 = local_t2p_l115_7d3eede67d_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l116_1b5eaeac14_5 = _Cell(value_5)
        value_7 = local_t2p_l116_1b5eaeac14_5
        value_8 = value_7
        local_t2p_l117_eddef7ff3e_8 = value_8
        value_10 = local_t2p_l117_eddef7ff3e_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 < 3.0
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l117_eddef7ff3e_8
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
            if value_20 < 0 or value_20 >= len(value_18.cells):
                raise PortableFault(1, None)
            value_21 = value_18.cells[value_20]
            value_21 = value_21._value if not value_21._state else value_21.get()
            value_22 = value_21 != 45.0
            value_16 = value_22
        value_23 = value_16
        if not value_16:
            value_24 = local_t2p_l117_eddef7ff3e_8
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = 1.0
            if math.isnan(value_26):
                value_26 = 0
            elif math.isinf(value_26):
                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
            else:
                value_26 = int(value_26)
            value_27 = int(value_26) & ((1 << 64) - 1)
            if value_27 < 0 or value_27 >= len(value_25.cells):
                raise PortableFault(1, None)
            value_28 = value_25.cells[value_27]
            value_28 = value_28._value if not value_28._state else value_28.get()
            value_29 = value_28 != 45.0
            value_23 = value_29
        if value_23:
            return False
        else:
            pass
        local_t2p_l118_0f6ac37989_29 = 2.0
        while True:
            value_31 = local_t2p_l118_0f6ac37989_29
            value_32 = local_t2p_l117_eddef7ff3e_8
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = len(value_33.cells)
            value_35 = int(value_34) & ((1 << 64) - 1)
            value_36 = float(value_35)
            value_37 = value_31 < value_36
            value_38 = value_37
            if not value_38:
                break
            try:
                value_39 = local_t2p_l117_eddef7ff3e_8
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = local_t2p_l118_0f6ac37989_29
                value_42 = value_41
                if math.isnan(value_42):
                    value_42 = 0
                elif math.isinf(value_42):
                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                else:
                    value_42 = int(value_42)
                value_43 = int(value_42) & ((1 << 64) - 1)
                if value_43 < 0 or value_43 >= len(value_40.cells):
                    raise PortableFault(1, None)
                value_44 = value_40.cells[value_43]
                value_44 = value_44._value if not value_44._state else value_44.get()
                local_t2p_l119_ee62bc8e3f_44 = value_44
                value_46 = local_t2p_l119_ee62bc8e3f_44
                value_47 = value_46 != 45.0
                value_48 = value_47
                if value_47:
                    value_49 = local_t2p_l119_ee62bc8e3f_44
                    value_50 = value_49 != 95.0
                    value_48 = value_50
                value_51 = value_48
                if value_48:
                    value_52 = local_t2p_l119_ee62bc8e3f_44
                    value_53 = value_52 >= 48.0
                    value_54 = value_53
                    if value_53:
                        value_55 = local_t2p_l119_ee62bc8e3f_44
                        value_56 = value_55 <= 57.0
                        value_54 = value_56
                    value_57 = not (value_54)
                    value_51 = value_57
                value_58 = value_51
                if value_51:
                    value_59 = local_t2p_l119_ee62bc8e3f_44
                    value_60 = value_59 >= 65.0
                    value_61 = value_60
                    if value_60:
                        value_62 = local_t2p_l119_ee62bc8e3f_44
                        value_63 = value_62 <= 90.0
                        value_61 = value_63
                    value_64 = not (value_61)
                    value_58 = value_64
                value_65 = value_58
                if value_58:
                    value_66 = local_t2p_l119_ee62bc8e3f_44
                    value_67 = value_66 >= 97.0
                    value_68 = value_67
                    if value_67:
                        value_69 = local_t2p_l119_ee62bc8e3f_44
                        value_70 = value_69 <= 122.0
                        value_68 = value_70
                    value_71 = not (value_68)
                    value_65 = value_71
                if value_65:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_72 = local_t2p_l118_0f6ac37989_29
                value_73 = value_72 + 1.0
                local_t2p_l118_0f6ac37989_29 = value_73
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, local_t2p_l275_13f950b6f8_0, local_t2p_l276_55f02fefb6_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57"
    if not _by_value:
        local_t2p_l275_13f950b6f8_0 = local_t2p_l275_13f950b6f8_0._value if not local_t2p_l275_13f950b6f8_0._state else local_t2p_l275_13f950b6f8_0.get()
        local_t2p_l276_55f02fefb6_1 = local_t2p_l276_55f02fefb6_1._value if not local_t2p_l276_55f02fefb6_1._state else local_t2p_l276_55f02fefb6_1.get()
    try:
        value_3 = -(1.0)
        local_t2p_l277_0aa4415d08_3 = value_3
        local_t2p_l278_ed361bf816_4 = False
        local_t2p_l279_6d31a1df08_5 = ""
        local_t2p_l280_ccb2842d97_6 = 0.0
        while True:
            value_8 = local_t2p_l280_ccb2842d97_6
            value_9 = local_t2p_l275_13f950b6f8_0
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
                value_16 = local_t2p_l275_13f950b6f8_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l280_ccb2842d97_6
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
                local_t2p_l281_864fd093f5_21 = value_21
                value_23 = local_t2p_l281_864fd093f5_21
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                value_26 = value_25 != ""
                if value_26:
                    raise _Continue()
                else:
                    pass
                local_t2p_l282_eccd916f33_26 = 0.0
                while True:
                    value_28 = local_t2p_l282_eccd916f33_26
                    value_29 = local_t2p_l281_864fd093f5_21
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = len(value_32.cells)
                    value_34 = int(value_33) & ((1 << 64) - 1)
                    value_35 = float(value_34)
                    value_36 = value_28 < value_35
                    value_37 = value_36
                    if not value_37:
                        break
                    try:
                        value_38 = local_t2p_l281_864fd093f5_21
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40._value if not value_40._state else value_40.get()
                        value_42 = local_t2p_l282_eccd916f33_26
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
                        local_t2p_l283_a60f7df81f_45 = value_45
                        value_47 = local_t2p_l283_a60f7df81f_45
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47._value if not value_47._state else value_47.get()
                        value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                        value_50 = local_t2p_l276_55f02fefb6_1
                        value_51 = value_49 != value_50
                        value_52 = value_51
                        if not value_51:
                            value_53 = local_t2p_l278_ed361bf816_4
                            value_54 = value_53
                            if value_53:
                                value_55 = local_t2p_l283_a60f7df81f_45
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55._value if not value_55._state else value_55.get()
                                value_57 = (value_56._fields[2].get() if value_56._addressed & (1 << 2) else value_56._fields[2])
                                value_58 = not (value_57)
                                value_54 = value_58
                            value_52 = value_54
                        value_59 = value_52
                        if not value_52:
                            value_60 = local_t2p_l283_a60f7df81f_45
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60._value if not value_60._state else value_60.get()
                            value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                            value_63 = local_t2p_l278_ed361bf816_4
                            value_64 = value_62 == value_63
                            value_65 = value_64
                            if value_64:
                                value_66 = local_t2p_l281_864fd093f5_21
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66._value if not value_66._state else value_66.get()
                                value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                                value_69 = local_t2p_l277_0aa4415d08_3
                                value_70 = value_68 < value_69
                                value_65 = value_70
                            value_59 = value_65
                        if value_59:
                            raise _Continue()
                        else:
                            pass
                        value_71 = local_t2p_l283_a60f7df81f_45
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71._value if not value_71._state else value_71.get()
                        value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
                        local_t2p_l279_6d31a1df08_5 = value_73
                        value_74 = local_t2p_l283_a60f7df81f_45
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74._value if not value_74._state else value_74.get()
                        value_76 = (value_75._fields[2].get() if value_75._addressed & (1 << 2) else value_75._fields[2])
                        local_t2p_l278_ed361bf816_4 = value_76
                        value_77 = local_t2p_l281_864fd093f5_21
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77._value if not value_77._state else value_77.get()
                        value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                        local_t2p_l277_0aa4415d08_3 = value_79
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_80 = local_t2p_l282_eccd916f33_26
                        value_81 = value_80 + 1.0
                        local_t2p_l282_eccd916f33_26 = value_81
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_82 = local_t2p_l280_ccb2842d97_6
                value_83 = value_82 + 1.0
                local_t2p_l280_ccb2842d97_6 = value_83
            except _Continue:
                continue
            except _Break:
                break
        value_84 = local_t2p_l279_6d31a1df08_5
        return value_84
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e = False
def fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e(state, local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3, local_t2p_l341_e05c5baa67_4, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e"
    if not _by_value:
        local_t2p_l337_e2a8cb9c5b_0 = local_t2p_l337_e2a8cb9c5b_0._value if not local_t2p_l337_e2a8cb9c5b_0._state else local_t2p_l337_e2a8cb9c5b_0.get()
        local_t2p_l338_73e917c1d2_1 = local_t2p_l338_73e917c1d2_1._value if not local_t2p_l338_73e917c1d2_1._state else local_t2p_l338_73e917c1d2_1.get()
        local_t2p_l339_697156627f_2 = local_t2p_l339_697156627f_2._value if not local_t2p_l339_697156627f_2._state else local_t2p_l339_697156627f_2.get()
        local_t2p_l340_8671252379_3 = local_t2p_l340_8671252379_3._value if not local_t2p_l340_8671252379_3._state else local_t2p_l340_8671252379_3.get()
        local_t2p_l341_e05c5baa67_4 = local_t2p_l341_e05c5baa67_4._value if not local_t2p_l341_e05c5baa67_4._state else local_t2p_l341_e05c5baa67_4.get()
    global _linked_fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e, unit_0e067794d24b, unit_79b938eedb28, unit_978244ecfe9e, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e = True
    try:
        value_6 = _Vector([], 0)
        local_t2p_l342_b343c6b969_6 = _Cell(value_6)
        value_8 = local_t2p_l342_b343c6b969_6
        value_9 = value_8
        local_t2p_l343_a5205c3b57_9 = value_9
        local_t2p_l344_14dfc5db96_10 = 0.0
        while True:
            value_12 = local_t2p_l344_14dfc5db96_10
            value_13 = local_t2p_l339_697156627f_2
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = len(value_14.cells)
            value_16 = int(value_15) & ((1 << 64) - 1)
            value_17 = float(value_16)
            value_18 = value_12 < value_17
            value_19 = value_18
            if not value_19:
                break
            try:
                value_20 = local_t2p_l339_697156627f_2
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l344_14dfc5db96_10
                value_23 = value_22
                if math.isnan(value_23):
                    value_23 = 0
                elif math.isinf(value_23):
                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                else:
                    value_23 = int(value_23)
                value_24 = int(value_23) & ((1 << 64) - 1)
                if value_24 < 0 or value_24 >= len(value_21.cells):
                    raise PortableFault(1, None)
                value_25 = value_21.cells[value_24]
                value_25 = value_25._value if not value_25._state else value_25.get()
                local_t2p_l345_3f7dd99a61_25 = value_25
                value_27 = local_t2p_l345_3f7dd99a61_25
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[4].get() if value_28._addressed & (1 << 4) else value_28._fields[4])
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.invoke()
                value_31 = local_t2p_l345_3f7dd99a61_25
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                value_34 = local_t2p_l337_e2a8cb9c5b_0
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                value_37 = local_t2p_l338_73e917c1d2_1
                value_38 = local_t2p_l340_8671252379_3
                value_39 = local_t2p_l345_3f7dd99a61_25
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                value_42 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_6352ba4549(state, value_33, value_36, value_37, value_38, value_41, True)
                local_t2p_l346_6915abd1f2_42 = value_42
                value_44 = local_t2p_l346_6915abd1f2_42
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                value_47 = not (value_46)
                if value_47:
                    raise _Continue()
                else:
                    pass
                value_48 = local_t2p_l346_6915abd1f2_42
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                local_t2p_l347_8684e3be51_50 = value_50
                value_52 = local_t2p_l347_8684e3be51_50
                value_53 = local_t2p_l346_6915abd1f2_42
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                value_56 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_52, value_55, "value", True)
                local_t2p_l348_5ae7dcd2e8_56 = value_56
                value_58 = local_t2p_l347_8684e3be51_50
                value_59 = local_t2p_l347_8684e3be51_50
                value_60 = local_t2p_l348_5ae7dcd2e8_56
                value_61 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_59, value_60, "children", True)
                value_62 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_58, value_61, True)
                local_t2p_l349_5e2d6d5316_62 = value_62
                value_64 = local_t2p_l349_5e2d6d5316_62
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = len(value_65.cells)
                value_67 = int(value_66) & ((1 << 64) - 1)
                value_68 = float(value_67)
                value_69 = value_68 != 1.0
                if value_69:
                    value_70 = local_t2p_l340_8671252379_3
                    value_71 = "t2p: compound computed value needs a resolved expression: " + value_70
                    value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_71, True)
                    return ""
                else:
                    pass
                value_73 = local_t2p_l349_5e2d6d5316_62
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73._value if not value_73._state else value_73.get()
                value_75 = 0.0
                if math.isnan(value_75):
                    value_75 = 0
                elif math.isinf(value_75):
                    value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                else:
                    value_75 = int(value_75)
                value_76 = int(value_75) & ((1 << 64) - 1)
                if value_76 < 0 or value_76 >= len(value_74.cells):
                    raise PortableFault(1, None)
                value_77 = value_74.cells[value_76]
                value_77 = value_77._value if not value_77._state else value_77.get()
                local_t2p_l350_8dda48208b_77 = value_77
                value_79 = local_t2p_l347_8684e3be51_50
                value_80 = local_t2p_l350_8dda48208b_77
                value_81 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_79, value_80, "type", True)
                local_t2p_l351_b2d5fd1391_81 = value_81
                value_83 = local_t2p_l351_b2d5fd1391_81
                value_84 = value_83 == "Identifier"
                if value_84:
                    value_86 = local_t2p_l347_8684e3be51_50
                    value_87 = local_t2p_l350_8dda48208b_77
                    value_88 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_86, value_87, "name", True)
                    value_85 = value_88
                else:
                    value_89 = local_t2p_l347_8684e3be51_50
                    value_90 = local_t2p_l350_8dda48208b_77
                    value_91 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_89, value_90, "value", True)
                    value_92 = local_t2p_l351_b2d5fd1391_81
                    value_93 = value_92 == "Percentage"
                    if value_93:
                        value_94 = "%"
                    else:
                        value_95 = local_t2p_l351_b2d5fd1391_81
                        value_96 = value_95 == "Dimension"
                        if value_96:
                            value_98 = local_t2p_l347_8684e3be51_50
                            value_99 = local_t2p_l350_8dda48208b_77
                            value_100 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_98, value_99, "unit", True)
                            value_97 = value_100
                        else:
                            value_97 = ""
                        value_94 = value_97
                    value_101 = value_91 + value_94
                    value_85 = value_101
                local_t2p_l352_a99d0414e6_101 = value_85
                value_103 = local_t2p_l346_6915abd1f2_42
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103._value if not value_103._state else value_103.get()
                value_105 = (value_104._fields[3].get() if value_104._addressed & (1 << 3) else value_104._fields[3])
                local_t2p_l353_e7ab0aad91_105 = value_105
                value_107 = local_t2p_l343_a5205c3b57_9
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107._value if not value_107._state else value_107.get()
                value_109 = local_t2p_l353_e7ab0aad91_105
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109._value if not value_109._state else value_109.get()
                value_111 = (value_110._fields[0].get() if value_110._addressed & (1 << 0) else value_110._fields[0])
                value_112 = value_111 * 1048576.0
                value_113 = local_t2p_l353_e7ab0aad91_105
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113._value if not value_113._state else value_113.get()
                value_115 = (value_114._fields[1].get() if value_114._addressed & (1 << 1) else value_114._fields[1])
                value_116 = value_115 * 1024.0
                value_117 = value_112 + value_116
                value_118 = local_t2p_l353_e7ab0aad91_105
                if value_118 is None:
                    raise PortableFault(1, None)
                value_119 = value_118._value if not value_118._state else value_118.get()
                value_120 = (value_119._fields[2].get() if value_119._addressed & (1 << 2) else value_119._fields[2])
                value_121 = value_117 + value_120
                value_122 = local_t2p_l340_8671252379_3
                value_123 = local_t2p_l352_a99d0414e6_101
                value_124 = local_t2p_l346_6915abd1f2_42
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124._value if not value_124._state else value_124.get()
                value_126 = (value_125._fields[4].get() if value_125._addressed & (1 << 4) else value_125._fields[4])
                value_127 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_Declaration_1647_ecb98acd84(value_122, value_123, value_126)
                local_t2p_l354_3cc7795cc5_127 = _Cell(value_127)
                value_129 = local_t2p_l354_3cc7795cc5_127
                value_130 = value_129
                value_131 = _Cell(value_130)
                value_132 = _Vector([value_131], 1)
                local_t2p_l355_f589554cb5_132 = _Cell(value_132)
                value_134 = local_t2p_l355_f589554cb5_132
                value_135 = value_134
                value_136 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("", value_121, value_135)
                local_t2p_l356_bd67c8ae33_136 = _Cell(value_136)
                value_138 = local_t2p_l356_bd67c8ae33_136
                value_139 = value_138
                value_140 = value_108.capacity
                try:
                    value_108.cells.append(_Cell(value_139))
                    value_141 = len(value_108.cells)
                    value_108.capacity = value_140 if value_141 <= value_140 else max(value_141, max(1, value_140 * 2))
                    if value_108.capacity != value_140:
                        value_108.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_142 = local_t2p_l344_14dfc5db96_10
                value_143 = value_142 + 1.0
                local_t2p_l344_14dfc5db96_10 = value_143
            except _Continue:
                continue
            except _Break:
                break
        value_144 = local_t2p_l341_e05c5baa67_4
        value_145 = local_t2p_l339_697156627f_2
        if value_145 is None:
            raise PortableFault(1, None)
        value_146 = value_145._value if not value_145._state else value_145.get()
        value_147 = len(value_146.cells)
        value_148 = int(value_147) & ((1 << 64) - 1)
        value_149 = float(value_148)
        value_150 = value_149 > 0.0
        value_151 = value_150
        if value_150:
            value_152 = local_t2p_l339_697156627f_2
            if value_152 is None:
                raise PortableFault(1, None)
            value_153 = value_152._value if not value_152._state else value_152.get()
            value_154 = 0.0
            if math.isnan(value_154):
                value_154 = 0
            elif math.isinf(value_154):
                value_154 = ((1 << 64) - 1) if value_154 > 0 else 0
            else:
                value_154 = int(value_154)
            value_155 = int(value_154) & ((1 << 64) - 1)
            if value_155 < 0 or value_155 >= len(value_153.cells):
                raise PortableFault(1, None)
            value_156 = value_153.cells[value_155]
            value_156 = value_156._value if not value_156._state else value_156.get()
            if value_156 is None:
                raise PortableFault(1, None)
            value_157 = value_156._value if not value_156._state else value_156.get()
            value_158 = (value_157._fields[2].get() if value_157._addressed & (1 << 2) else value_157._fields[2])
            if value_158 is None:
                raise PortableFault(1, None)
            value_159 = value_158._value if not value_158._state else value_158.get()
            value_160 = (value_159._fields[0].get() if value_159._addressed & (1 << 0) else value_159._fields[0])
            value_151 = value_160
        if value_144 is None:
            raise PortableFault(1, None)
        value_161 = value_144.invoke(value_151)
        if value_161 is None:
            raise PortableFault(1, None)
        value_162 = value_161._value if not value_161._state else value_161.get()
        value_163 = local_t2p_l338_73e917c1d2_1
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
        local_t2p_l357_942e417ea2_166 = value_166
        local_t2p_l358_0a0b7adb78_167 = 0.0
        while True:
            value_169 = local_t2p_l358_0a0b7adb78_167
            value_170 = local_t2p_l357_942e417ea2_166
            if value_170 is None:
                raise PortableFault(1, None)
            value_171 = value_170._value if not value_170._state else value_170.get()
            value_172 = len(value_171.cells)
            value_173 = int(value_172) & ((1 << 64) - 1)
            value_174 = float(value_173)
            value_175 = value_169 < value_174
            value_176 = value_175
            if not value_176:
                break
            try:
                value_177 = local_t2p_l343_a5205c3b57_9
                if value_177 is None:
                    raise PortableFault(1, None)
                value_178 = value_177._value if not value_177._state else value_177.get()
                value_179 = local_t2p_l357_942e417ea2_166
                if value_179 is None:
                    raise PortableFault(1, None)
                value_180 = value_179._value if not value_179._state else value_179.get()
                value_181 = local_t2p_l358_0a0b7adb78_167
                value_182 = value_181
                if math.isnan(value_182):
                    value_182 = 0
                elif math.isinf(value_182):
                    value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                else:
                    value_182 = int(value_182)
                value_183 = int(value_182) & ((1 << 64) - 1)
                if value_183 < 0 or value_183 >= len(value_180.cells):
                    raise PortableFault(1, None)
                value_184 = value_180.cells[value_183]
                value_184 = value_184._value if not value_184._state else value_184.get()
                value_185 = value_178.capacity
                try:
                    value_178.cells.append(_Cell(value_184))
                    value_186 = len(value_178.cells)
                    value_178.capacity = value_185 if value_186 <= value_185 else max(value_186, max(1, value_185 * 2))
                    if value_178.capacity != value_185:
                        value_178.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_187 = local_t2p_l358_0a0b7adb78_167
                value_188 = value_187 + 1.0
                local_t2p_l358_0a0b7adb78_167 = value_188
            except _Continue:
                continue
            except _Break:
                break
        value_189 = local_t2p_l343_a5205c3b57_9
        value_190 = local_t2p_l340_8671252379_3
        value_191 = fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_189, value_190, True)
        return value_191
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02(state, local_t2p_l571_1d9b267f7c_0, local_t2p_l572_9c6a68fa26_1, local_t2p_l573_faea95a5e7_2, local_t2p_l574_0796ad2be3_3, local_t2p_l575_47f4bb310b_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02"
    if not _by_value:
        local_t2p_l571_1d9b267f7c_0 = local_t2p_l571_1d9b267f7c_0._value if not local_t2p_l571_1d9b267f7c_0._state else local_t2p_l571_1d9b267f7c_0.get()
        local_t2p_l572_9c6a68fa26_1 = local_t2p_l572_9c6a68fa26_1._value if not local_t2p_l572_9c6a68fa26_1._state else local_t2p_l572_9c6a68fa26_1.get()
        local_t2p_l573_faea95a5e7_2 = local_t2p_l573_faea95a5e7_2._value if not local_t2p_l573_faea95a5e7_2._state else local_t2p_l573_faea95a5e7_2.get()
        local_t2p_l574_0796ad2be3_3 = local_t2p_l574_0796ad2be3_3._value if not local_t2p_l574_0796ad2be3_3._state else local_t2p_l574_0796ad2be3_3.get()
        local_t2p_l575_47f4bb310b_4 = local_t2p_l575_47f4bb310b_4._value if not local_t2p_l575_47f4bb310b_4._state else local_t2p_l575_47f4bb310b_4.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02, unit_1b75432f32d2, unit_71732140551d, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02 = True
    try:
        value_6 = -(1.0)
        local_t2p_l576_40d0b7954d_6 = value_6
        local_t2p_l577_ad277bd12b_7 = 0.0
        while True:
            value_9 = local_t2p_l577_ad277bd12b_7
            value_10 = local_t2p_l574_0796ad2be3_3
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
                value_17 = local_t2p_l571_1d9b267f7c_0
                value_18 = local_t2p_l572_9c6a68fa26_1
                value_19 = local_t2p_l574_0796ad2be3_3
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l577_ad277bd12b_7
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
                value_25 = unit_71732140551d.fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, value_17, value_18, value_24, True)
                local_t2p_l578_3cf192e1e4_25 = value_25
                value_27 = local_t2p_l578_3cf192e1e4_25
                value_28 = local_t2p_l576_40d0b7954d_6
                value_29 = value_27 > value_28
                if value_29:
                    value_30 = local_t2p_l578_3cf192e1e4_25
                    local_t2p_l576_40d0b7954d_6 = value_30
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_31 = local_t2p_l577_ad277bd12b_7
                value_32 = value_31 + 1.0
                local_t2p_l577_ad277bd12b_7 = value_32
            except _Continue:
                continue
            except _Break:
                break
        value_33 = local_t2p_l576_40d0b7954d_6
        value_34 = value_33 >= 0.0
        if value_34:
            value_35 = local_t2p_l573_faea95a5e7_2
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = local_t2p_l576_40d0b7954d_6
            value_38 = local_t2p_l575_47f4bb310b_4
            value_39 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885(state, value_38, False, True)
            value_40 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("", value_37, value_39)
            local_t2p_l579_5663c96628_40 = _Cell(value_40)
            value_42 = local_t2p_l579_5663c96628_40
            value_43 = value_42
            value_44 = value_36.capacity
            try:
                value_36.cells.append(_Cell(value_43))
                value_45 = len(value_36.cells)
                value_36.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                if value_36.capacity != value_44:
                    value_36.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_style_ts_t2p_static_fn_36_5f92627286(state, local_t2p_l599_5709d435a3_0, local_t2p_l600_fe6a3b0fe8_1, local_t2p_l601_17bd24895f_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_36_5f92627286"
    if not _by_value:
        local_t2p_l599_5709d435a3_0 = local_t2p_l599_5709d435a3_0._value if not local_t2p_l599_5709d435a3_0._state else local_t2p_l599_5709d435a3_0.get()
        local_t2p_l600_fe6a3b0fe8_1 = local_t2p_l600_fe6a3b0fe8_1._value if not local_t2p_l600_fe6a3b0fe8_1._state else local_t2p_l600_fe6a3b0fe8_1.get()
    try:
        value_4 = local_t2p_l599_5709d435a3_0
        value_5 = local_t2p_l600_fe6a3b0fe8_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5, "scroll-padding-top")
        return value_6
        return None
    except _Return as returned:
        return returned.value
