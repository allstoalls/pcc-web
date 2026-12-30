# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3 = False
def fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
        local_t2p_l36_817f2a98e4_1 = local_t2p_l36_817f2a98e4_1._value if not local_t2p_l36_817f2a98e4_1._state else local_t2p_l36_817f2a98e4_1.get()
    global _linked_fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3:
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3 = True
    try:
        value_3 = local_t2p_l35_b2aa569bbd_0
        value_4 = value_3 == ""
        if value_4:
            return ""
        else:
            pass
        value_5 = local_t2p_l36_817f2a98e4_1
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l35_b2aa569bbd_0
            value_8 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_7, True)
            value_9 = value_8 == "auto"
            value_6 = value_9
        if value_6:
            return "auto"
        else:
            pass
        value_10 = local_t2p_l35_b2aa569bbd_0
        value_11 = value_10.encode('utf-16-le')
        def value_12(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_13 = value_12(value_11)
        local_t2p_l37_91a9f6584d_13 = _Cell(value_13)
        value_15 = local_t2p_l37_91a9f6584d_13
        value_16 = value_15
        local_t2p_l38_1ba6fabe56_16 = value_16
        value_18 = local_t2p_l38_1ba6fabe56_16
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
        value_23 = value_22 == 45.0
        value_24 = value_23
        if not value_23:
            value_25 = local_t2p_l38_1ba6fabe56_16
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = 0.0
            if math.isnan(value_27):
                value_27 = 0
            elif math.isinf(value_27):
                value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
            else:
                value_27 = int(value_27)
            value_28 = int(value_27) & ((1 << 64) - 1)
            if value_28 < 0 or value_28 >= len(value_26.cells):
                raise PortableFault(1, None)
            value_29 = value_26.cells[value_28]
            value_29 = value_29._value if not value_29._state else value_29.get()
            value_30 = value_29 == 43.0
            value_24 = value_30
        if value_24:
            value_31 = 1.0
        else:
            value_31 = 0.0
        local_t2p_l39_f5e4bdac94_31 = value_31
        local_t2p_l40_8779ef86a9_32 = 0.0
        value_34 = local_t2p_l39_f5e4bdac94_31
        value_35 = local_t2p_l38_1ba6fabe56_16
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = len(value_36.cells)
        value_38 = int(value_37) & ((1 << 64) - 1)
        value_39 = float(value_38)
        value_40 = value_34 >= value_39
        if value_40:
            return ""
        else:
            pass
        while True:
            value_41 = local_t2p_l39_f5e4bdac94_31
            value_42 = local_t2p_l38_1ba6fabe56_16
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = len(value_43.cells)
            value_45 = int(value_44) & ((1 << 64) - 1)
            value_46 = float(value_45)
            value_47 = value_41 < value_46
            value_48 = value_47
            if not value_48:
                break
            try:
                value_49 = local_t2p_l38_1ba6fabe56_16
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = local_t2p_l39_f5e4bdac94_31
                value_52 = value_51
                if math.isnan(value_52):
                    value_52 = 0
                elif math.isinf(value_52):
                    value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                else:
                    value_52 = int(value_52)
                value_53 = int(value_52) & ((1 << 64) - 1)
                if value_53 < 0 or value_53 >= len(value_50.cells):
                    raise PortableFault(1, None)
                value_54 = value_50.cells[value_53]
                value_54 = value_54._value if not value_54._state else value_54.get()
                value_55 = value_54 < 48.0
                value_56 = value_55
                if not value_55:
                    value_57 = local_t2p_l38_1ba6fabe56_16
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = local_t2p_l39_f5e4bdac94_31
                    value_60 = value_59
                    if math.isnan(value_60):
                        value_60 = 0
                    elif math.isinf(value_60):
                        value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                    else:
                        value_60 = int(value_60)
                    value_61 = int(value_60) & ((1 << 64) - 1)
                    if value_61 < 0 or value_61 >= len(value_58.cells):
                        raise PortableFault(1, None)
                    value_62 = value_58.cells[value_61]
                    value_62 = value_62._value if not value_62._state else value_62.get()
                    value_63 = value_62 > 57.0
                    value_56 = value_63
                if value_56:
                    return ""
                else:
                    pass
                value_64 = local_t2p_l40_8779ef86a9_32
                value_65 = value_64 * 10.0
                value_66 = local_t2p_l38_1ba6fabe56_16
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = local_t2p_l39_f5e4bdac94_31
                value_69 = value_68
                if math.isnan(value_69):
                    value_69 = 0
                elif math.isinf(value_69):
                    value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                else:
                    value_69 = int(value_69)
                value_70 = int(value_69) & ((1 << 64) - 1)
                if value_70 < 0 or value_70 >= len(value_67.cells):
                    raise PortableFault(1, None)
                value_71 = value_67.cells[value_70]
                value_71 = value_71._value if not value_71._state else value_71.get()
                value_72 = value_65 + value_71
                value_73 = value_72 - 48.0
                local_t2p_l40_8779ef86a9_32 = value_73
                value_74 = local_t2p_l40_8779ef86a9_32
                value_75 = value_74 > 2147483647.0
                if value_75:
                    return ""
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_76 = local_t2p_l39_f5e4bdac94_31
                value_77 = value_76 + 1.0
                local_t2p_l39_f5e4bdac94_31 = value_77
            except _Continue:
                continue
            except _Break:
                break
        value_78 = local_t2p_l40_8779ef86a9_32
        value_79 = value_78 == 0.0
        if value_79:
            value_80 = local_t2p_l36_817f2a98e4_1
            if value_80:
                value_81 = ""
            else:
                value_81 = "0"
            return value_81
        else:
            pass
        value_82 = local_t2p_l38_1ba6fabe56_16
        if value_82 is None:
            raise PortableFault(1, None)
        value_83 = value_82._value if not value_82._state else value_82.get()
        value_84 = 0.0
        if math.isnan(value_84):
            value_84 = 0
        elif math.isinf(value_84):
            value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
        else:
            value_84 = int(value_84)
        value_85 = int(value_84) & ((1 << 64) - 1)
        if value_85 < 0 or value_85 >= len(value_83.cells):
            raise PortableFault(1, None)
        value_86 = value_83.cells[value_85]
        value_86 = value_86._value if not value_86._state else value_86.get()
        value_87 = value_86 == 45.0
        if value_87:
            value_88 = "-"
        else:
            value_88 = ""
        value_89 = local_t2p_l40_8779ef86a9_32
        local_t2p_l41_2e65edf862_89 = value_89
        value_91 = local_t2p_l41_2e65edf862_89
        value_92 = value_91 == 0.0
        if value_92:
            value_93 = "0"
        else:
            value_94 = local_t2p_l41_2e65edf862_89
            value_95 = _t2p_float_text(value_94, 64, "Decimal")
            value_93 = value_95
        value_96 = value_93
        value_97 = value_88 + value_96
        return value_97
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66 = False
def fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, local_t2p_l286_8dc26dbca8_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66"
    if not _by_value:
        local_t2p_l284_dfa7d30a39_0 = local_t2p_l284_dfa7d30a39_0._value if not local_t2p_l284_dfa7d30a39_0._state else local_t2p_l284_dfa7d30a39_0.get()
        local_t2p_l285_2425caa580_1 = local_t2p_l285_2425caa580_1._value if not local_t2p_l285_2425caa580_1._state else local_t2p_l285_2425caa580_1.get()
        local_t2p_l286_8dc26dbca8_2 = local_t2p_l286_8dc26dbca8_2._value if not local_t2p_l286_8dc26dbca8_2._state else local_t2p_l286_8dc26dbca8_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66, unit_42e4f92d4c43, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66 = True
    try:
        value_4 = local_t2p_l285_2425caa580_1
        value_5 = value_4 == ""
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l285_2425caa580_1
            value_8 = value_7 == "transparent"
            value_6 = value_8
        if value_6:
            return "rgba(0, 0, 0, 0)"
        else:
            pass
        value_9 = local_t2p_l285_2425caa580_1
        value_10 = value_9.encode('utf-16-le')
        def value_11(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_12 = value_11(value_10)
        local_t2p_l287_01dde00aec_12 = _Cell(value_12)
        value_14 = local_t2p_l287_01dde00aec_12
        value_15 = value_14
        local_t2p_l288_8122bdc4d3_15 = value_15
        value_17 = local_t2p_l288_8122bdc4d3_15
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = len(value_18.cells)
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = value_21 > 5.0
        value_23 = value_22
        if value_22:
            value_24 = local_t2p_l288_8122bdc4d3_15
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = 0.0
            if math.isnan(value_26):
                value_26 = 0
            elif math.isinf(value_26):
                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
            else:
                value_26 = int(value_26)
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = 4.0
            if math.isnan(value_28):
                value_28 = 0
            elif math.isinf(value_28):
                value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
            else:
                value_28 = int(value_28)
            value_29 = int(value_28) & ((1 << 64) - 1)
            if value_27 < 0 or value_29 < value_27 or value_29 > len(value_25.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_30 = bytearray()
            for value_31 in range(value_27, value_29):
                value_32 = value_25.cells[value_31]
                value_32 = value_32._value if not value_32._state else value_32.get()
                if not (0 <= value_32 <= 65535) or int(value_32) != value_32:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_33 = int(value_32)
                value_30.append(value_33 & 255)
                value_30.append(value_33 >> 8)
            try:
                value_34 = value_30.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_35 = value_34 == "var("
            value_23 = value_35
        value_36 = value_23
        if value_23:
            value_37 = local_t2p_l288_8122bdc4d3_15
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = local_t2p_l288_8122bdc4d3_15
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = len(value_40.cells)
            value_42 = int(value_41) & ((1 << 64) - 1)
            value_43 = float(value_42)
            value_44 = value_43 - 1.0
            value_45 = value_44
            if math.isnan(value_45):
                value_45 = 0
            elif math.isinf(value_45):
                value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
            else:
                value_45 = int(value_45)
            value_46 = int(value_45) & ((1 << 64) - 1)
            if value_46 < 0 or value_46 >= len(value_38.cells):
                raise PortableFault(1, None)
            value_47 = value_38.cells[value_46]
            value_47 = value_47._value if not value_47._state else value_47.get()
            value_48 = value_47 == 41.0
            value_36 = value_48
        if value_36:
            local_t2p_l289_4cb4af9464_48 = 4.0
            while True:
                value_50 = local_t2p_l289_4cb4af9464_48
                value_51 = local_t2p_l288_8122bdc4d3_15
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = len(value_52.cells)
                value_54 = int(value_53) & ((1 << 64) - 1)
                value_55 = float(value_54)
                value_56 = value_55 - 1.0
                value_57 = value_50 < value_56
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l288_8122bdc4d3_15
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59._value if not value_59._state else value_59.get()
                    value_61 = local_t2p_l289_4cb4af9464_48
                    value_62 = value_61
                    if math.isnan(value_62):
                        value_62 = 0
                    elif math.isinf(value_62):
                        value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                    else:
                        value_62 = int(value_62)
                    value_63 = int(value_62) & ((1 << 64) - 1)
                    if value_63 < 0 or value_63 >= len(value_60.cells):
                        raise PortableFault(1, None)
                    value_64 = value_60.cells[value_63]
                    value_64 = value_64._value if not value_64._state else value_64.get()
                    value_65 = value_64 != 44.0
                    value_58 = value_65
                value_66 = value_58
                if not value_66:
                    break
                try:
                    value_67 = local_t2p_l289_4cb4af9464_48
                    value_68 = value_67 + 1.0
                    local_t2p_l289_4cb4af9464_48 = value_68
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
            value_69 = local_t2p_l288_8122bdc4d3_15
            value_70 = local_t2p_l289_4cb4af9464_48
            value_71 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_69, 4.0, value_70, True)
            local_t2p_l290_3751000242_71 = value_71
            value_73 = local_t2p_l290_3751000242_71
            value_74 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, value_73, True)
            value_75 = not (value_74)
            if value_75:
                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: unsupported CSS variable syntax", True)
                return ""
            else:
                pass
            local_t2p_l291_5809a249c8_76 = 0.0
            while True:
                value_78 = local_t2p_l291_5809a249c8_76
                value_79 = local_t2p_l286_8dc26dbca8_2
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = len(value_80.cells)
                value_82 = int(value_81) & ((1 << 64) - 1)
                value_83 = float(value_82)
                value_84 = value_78 < value_83
                value_85 = value_84
                if not value_85:
                    break
                try:
                    value_86 = local_t2p_l286_8dc26dbca8_2
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86._value if not value_86._state else value_86.get()
                    value_88 = local_t2p_l291_5809a249c8_76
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
                    value_92 = local_t2p_l290_3751000242_71
                    value_93 = value_91 == value_92
                    if value_93:
                        return "rgba(0, 0, 0, 0)"
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_94 = local_t2p_l291_5809a249c8_76
                    value_95 = value_94 + 1.0
                    local_t2p_l291_5809a249c8_76 = value_95
                except _Continue:
                    continue
                except _Break:
                    break
            value_96 = local_t2p_l286_8dc26dbca8_2
            if value_96 is None:
                raise PortableFault(1, None)
            value_97 = value_96._value if not value_96._state else value_96.get()
            value_98 = local_t2p_l290_3751000242_71
            value_99 = value_97.capacity
            try:
                value_97.cells.append(_Cell(value_98))
                value_100 = len(value_97.cells)
                value_97.capacity = value_99 if value_100 <= value_99 else max(value_100, max(1, value_99 * 2))
                if value_97.capacity != value_99:
                    value_97.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_101 = local_t2p_l284_dfa7d30a39_0
            value_102 = local_t2p_l290_3751000242_71
            value_103 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_101, value_102, True)
            local_t2p_l292_88a9b18506_103 = value_103
            value_105 = local_t2p_l292_88a9b18506_103
            value_106 = value_105 == ""
            value_107 = value_106
            if value_106:
                value_108 = local_t2p_l289_4cb4af9464_48
                value_109 = local_t2p_l288_8122bdc4d3_15
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109._value if not value_109._state else value_109.get()
                value_111 = len(value_110.cells)
                value_112 = int(value_111) & ((1 << 64) - 1)
                value_113 = float(value_112)
                value_114 = value_113 - 1.0
                value_115 = value_108 < value_114
                value_107 = value_115
            if value_107:
                value_116 = local_t2p_l284_dfa7d30a39_0
                value_117 = local_t2p_l288_8122bdc4d3_15
                value_118 = local_t2p_l289_4cb4af9464_48
                value_119 = value_118 + 1.0
                value_120 = local_t2p_l288_8122bdc4d3_15
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_122 = len(value_121.cells)
                value_123 = int(value_122) & ((1 << 64) - 1)
                value_124 = float(value_123)
                value_125 = value_124 - 1.0
                value_126 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_117, value_119, value_125, True)
                value_127 = local_t2p_l286_8dc26dbca8_2
                value_128 = fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66(state, value_116, value_126, value_127, True)
                return value_128
            else:
                pass
            value_129 = local_t2p_l284_dfa7d30a39_0
            value_130 = local_t2p_l292_88a9b18506_103
            value_131 = local_t2p_l286_8dc26dbca8_2
            value_132 = fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66(state, value_129, value_130, value_131, True)
            return value_132
        else:
            pass
        value_133 = local_t2p_l288_8122bdc4d3_15
        if value_133 is None:
            raise PortableFault(1, None)
        value_134 = value_133._value if not value_133._state else value_133.get()
        value_135 = len(value_134.cells)
        value_136 = int(value_135) & ((1 << 64) - 1)
        value_137 = float(value_136)
        value_138 = value_137 == 4.0
        value_139 = value_138
        if not value_138:
            value_140 = local_t2p_l288_8122bdc4d3_15
            if value_140 is None:
                raise PortableFault(1, None)
            value_141 = value_140._value if not value_140._state else value_140.get()
            value_142 = len(value_141.cells)
            value_143 = int(value_142) & ((1 << 64) - 1)
            value_144 = float(value_143)
            value_145 = value_144 == 7.0
            value_139 = value_145
        value_146 = value_139
        if value_139:
            value_147 = local_t2p_l288_8122bdc4d3_15
            if value_147 is None:
                raise PortableFault(1, None)
            value_148 = value_147._value if not value_147._state else value_147.get()
            value_149 = 0.0
            if math.isnan(value_149):
                value_149 = 0
            elif math.isinf(value_149):
                value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
            else:
                value_149 = int(value_149)
            value_150 = int(value_149) & ((1 << 64) - 1)
            if value_150 < 0 or value_150 >= len(value_148.cells):
                raise PortableFault(1, None)
            value_151 = value_148.cells[value_150]
            value_151 = value_151._value if not value_151._state else value_151.get()
            value_152 = value_151 == 35.0
            value_146 = value_152
        if value_146:
            value_153 = _Vector([], 0)
            local_t2p_l293_f687b2b006_153 = _Cell(value_153)
            value_155 = local_t2p_l293_f687b2b006_153
            value_156 = value_155
            local_t2p_l294_45012bf809_156 = value_156
            local_t2p_l295_2000fa4f39_157 = 1.0
            while True:
                value_159 = local_t2p_l295_2000fa4f39_157
                value_160 = local_t2p_l288_8122bdc4d3_15
                if value_160 is None:
                    raise PortableFault(1, None)
                value_161 = value_160._value if not value_160._state else value_160.get()
                value_162 = len(value_161.cells)
                value_163 = int(value_162) & ((1 << 64) - 1)
                value_164 = float(value_163)
                value_165 = value_159 < value_164
                value_166 = value_165
                if not value_166:
                    break
                try:
                    value_167 = local_t2p_l288_8122bdc4d3_15
                    if value_167 is None:
                        raise PortableFault(1, None)
                    value_168 = value_167._value if not value_167._state else value_167.get()
                    value_169 = local_t2p_l295_2000fa4f39_157
                    value_170 = value_169
                    if math.isnan(value_170):
                        value_170 = 0
                    elif math.isinf(value_170):
                        value_170 = ((1 << 64) - 1) if value_170 > 0 else 0
                    else:
                        value_170 = int(value_170)
                    value_171 = int(value_170) & ((1 << 64) - 1)
                    if value_171 < 0 or value_171 >= len(value_168.cells):
                        raise PortableFault(1, None)
                    value_172 = value_168.cells[value_171]
                    value_172 = value_172._value if not value_172._state else value_172.get()
                    local_t2p_l296_e9b6d1fa5b_172 = value_172
                    value_174 = local_t2p_l296_e9b6d1fa5b_172
                    value_175 = value_174 >= 48.0
                    value_176 = value_175
                    if value_175:
                        value_177 = local_t2p_l296_e9b6d1fa5b_172
                        value_178 = value_177 <= 57.0
                        value_176 = value_178
                    if value_176:
                        value_180 = local_t2p_l296_e9b6d1fa5b_172
                        value_181 = value_180 - 48.0
                        value_179 = value_181
                    else:
                        value_182 = local_t2p_l296_e9b6d1fa5b_172
                        value_183 = value_182 >= 65.0
                        value_184 = value_183
                        if value_183:
                            value_185 = local_t2p_l296_e9b6d1fa5b_172
                            value_186 = value_185 <= 70.0
                            value_184 = value_186
                        if value_184:
                            value_188 = local_t2p_l296_e9b6d1fa5b_172
                            value_189 = value_188 - 55.0
                            value_187 = value_189
                        else:
                            value_190 = local_t2p_l296_e9b6d1fa5b_172
                            value_191 = value_190 >= 97.0
                            value_192 = value_191
                            if value_191:
                                value_193 = local_t2p_l296_e9b6d1fa5b_172
                                value_194 = value_193 <= 102.0
                                value_192 = value_194
                            if value_192:
                                value_196 = local_t2p_l296_e9b6d1fa5b_172
                                value_197 = value_196 - 87.0
                                value_195 = value_197
                            else:
                                value_198 = -(1.0)
                                value_195 = value_198
                            value_187 = value_195
                        value_179 = value_187
                    local_t2p_l297_2848b409cc_198 = value_179
                    value_200 = local_t2p_l297_2848b409cc_198
                    value_201 = value_200 < 0.0
                    if value_201:
                        value_202 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid computed color digit", True)
                    else:
                        pass
                    value_203 = local_t2p_l288_8122bdc4d3_15
                    if value_203 is None:
                        raise PortableFault(1, None)
                    value_204 = value_203._value if not value_203._state else value_203.get()
                    value_205 = len(value_204.cells)
                    value_206 = int(value_205) & ((1 << 64) - 1)
                    value_207 = float(value_206)
                    value_208 = value_207 == 4.0
                    if value_208:
                        value_209 = local_t2p_l294_45012bf809_156
                        if value_209 is None:
                            raise PortableFault(1, None)
                        value_210 = value_209._value if not value_209._state else value_209.get()
                        value_211 = local_t2p_l297_2848b409cc_198
                        value_212 = value_211 * 17.0
                        value_213 = value_210.capacity
                        try:
                            value_210.cells.append(_Cell(value_212))
                            value_214 = len(value_210.cells)
                            value_210.capacity = value_213 if value_214 <= value_213 else max(value_214, max(1, value_213 * 2))
                            if value_210.capacity != value_213:
                                value_210.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        value_215 = local_t2p_l295_2000fa4f39_157
                        if 2.0 == 0.0:
                            value_216 = float('nan')
                        else:
                            try:
                                value_216 = math.fmod(value_215, 2.0)
                            except ValueError:
                                value_216 = float('nan')
                        value_217 = value_216 == 1.0
                        if value_217:
                            value_218 = local_t2p_l294_45012bf809_156
                            if value_218 is None:
                                raise PortableFault(1, None)
                            value_219 = value_218._value if not value_218._state else value_218.get()
                            value_220 = local_t2p_l297_2848b409cc_198
                            value_221 = value_220 * 16.0
                            value_222 = value_219.capacity
                            try:
                                value_219.cells.append(_Cell(value_221))
                                value_223 = len(value_219.cells)
                                value_219.capacity = value_222 if value_223 <= value_222 else max(value_223, max(1, value_222 * 2))
                                if value_219.capacity != value_222:
                                    value_219.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            value_224 = None
                            try:
                                value_226 = local_t2p_l294_45012bf809_156
                                if value_226 is None:
                                    raise PortableFault(1, None)
                                value_227 = value_226._value if not value_226._state else value_226.get()
                                value_225 = value_227
                            except PortableFault as value_228:
                                value_224 = value_228
                                value_225 = None
                            value_229 = local_t2p_l294_45012bf809_156
                            if value_229 is None:
                                raise PortableFault(1, None)
                            value_230 = value_229._value if not value_229._state else value_229.get()
                            value_231 = len(value_230.cells)
                            value_232 = int(value_231) & ((1 << 64) - 1)
                            value_233 = float(value_232)
                            value_234 = value_233 - 1.0
                            value_235 = value_234
                            if math.isnan(value_235):
                                value_235 = 0
                            elif math.isinf(value_235):
                                value_235 = ((1 << 64) - 1) if value_235 > 0 else 0
                            else:
                                value_235 = int(value_235)
                            value_236 = int(value_235) & ((1 << 64) - 1)
                            value_237 = local_t2p_l294_45012bf809_156
                            if value_237 is None:
                                raise PortableFault(1, None)
                            value_238 = value_237._value if not value_237._state else value_237.get()
                            value_239 = local_t2p_l294_45012bf809_156
                            if value_239 is None:
                                raise PortableFault(1, None)
                            value_240 = value_239._value if not value_239._state else value_239.get()
                            value_241 = len(value_240.cells)
                            value_242 = int(value_241) & ((1 << 64) - 1)
                            value_243 = float(value_242)
                            value_244 = value_243 - 1.0
                            value_245 = value_244
                            if math.isnan(value_245):
                                value_245 = 0
                            elif math.isinf(value_245):
                                value_245 = ((1 << 64) - 1) if value_245 > 0 else 0
                            else:
                                value_245 = int(value_245)
                            value_246 = int(value_245) & ((1 << 64) - 1)
                            if value_246 < 0 or value_246 >= len(value_238.cells):
                                raise PortableFault(1, None)
                            value_247 = value_238.cells[value_246]
                            value_247 = value_247._value if not value_247._state else value_247.get()
                            value_248 = local_t2p_l297_2848b409cc_198
                            value_249 = value_247 + value_248
                            if value_224 is not None:
                                raise value_224
                            if value_236 < 0 or value_236 >= len(value_225.cells):
                                raise PortableFault(1, None)
                            value_225.cells[value_236].value = value_249
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_250 = local_t2p_l295_2000fa4f39_157
                    value_251 = value_250 + 1.0
                    local_t2p_l295_2000fa4f39_157 = value_251
                except _Continue:
                    continue
                except _Break:
                    break
            value_252 = local_t2p_l294_45012bf809_156
            if value_252 is None:
                raise PortableFault(1, None)
            value_253 = value_252._value if not value_252._state else value_252.get()
            value_254 = 0.0
            if math.isnan(value_254):
                value_254 = 0
            elif math.isinf(value_254):
                value_254 = ((1 << 64) - 1) if value_254 > 0 else 0
            else:
                value_254 = int(value_254)
            value_255 = int(value_254) & ((1 << 64) - 1)
            if value_255 < 0 or value_255 >= len(value_253.cells):
                raise PortableFault(1, None)
            value_256 = value_253.cells[value_255]
            value_256 = value_256._value if not value_256._state else value_256.get()
            local_t2p_l298_485020c907_256 = value_256
            value_258 = local_t2p_l298_485020c907_256
            value_259 = value_258 == 0.0
            if value_259:
                value_260 = "0"
            else:
                value_261 = local_t2p_l298_485020c907_256
                value_262 = _t2p_float_text(value_261, 64, "Decimal")
                value_260 = value_262
            value_263 = value_260
            value_264 = "rgb(" + value_263
            value_265 = value_264 + ", "
            value_266 = local_t2p_l294_45012bf809_156
            if value_266 is None:
                raise PortableFault(1, None)
            value_267 = value_266._value if not value_266._state else value_266.get()
            value_268 = 1.0
            if math.isnan(value_268):
                value_268 = 0
            elif math.isinf(value_268):
                value_268 = ((1 << 64) - 1) if value_268 > 0 else 0
            else:
                value_268 = int(value_268)
            value_269 = int(value_268) & ((1 << 64) - 1)
            if value_269 < 0 or value_269 >= len(value_267.cells):
                raise PortableFault(1, None)
            value_270 = value_267.cells[value_269]
            value_270 = value_270._value if not value_270._state else value_270.get()
            local_t2p_l299_75376850f1_270 = value_270
            value_272 = local_t2p_l299_75376850f1_270
            value_273 = value_272 == 0.0
            if value_273:
                value_274 = "0"
            else:
                value_275 = local_t2p_l299_75376850f1_270
                value_276 = _t2p_float_text(value_275, 64, "Decimal")
                value_274 = value_276
            value_277 = value_274
            value_278 = value_265 + value_277
            value_279 = value_278 + ", "
            value_280 = local_t2p_l294_45012bf809_156
            if value_280 is None:
                raise PortableFault(1, None)
            value_281 = value_280._value if not value_280._state else value_280.get()
            value_282 = 2.0
            if math.isnan(value_282):
                value_282 = 0
            elif math.isinf(value_282):
                value_282 = ((1 << 64) - 1) if value_282 > 0 else 0
            else:
                value_282 = int(value_282)
            value_283 = int(value_282) & ((1 << 64) - 1)
            if value_283 < 0 or value_283 >= len(value_281.cells):
                raise PortableFault(1, None)
            value_284 = value_281.cells[value_283]
            value_284 = value_284._value if not value_284._state else value_284.get()
            local_t2p_l300_5837fcac6d_284 = value_284
            value_286 = local_t2p_l300_5837fcac6d_284
            value_287 = value_286 == 0.0
            if value_287:
                value_288 = "0"
            else:
                value_289 = local_t2p_l300_5837fcac6d_284
                value_290 = _t2p_float_text(value_289, 64, "Decimal")
                value_288 = value_290
            value_291 = value_288
            value_292 = value_279 + value_291
            value_293 = value_292 + ")"
            return value_293
        else:
            pass
        value_294 = local_t2p_l285_2425caa580_1
        value_295 = "t2p: computed background requires an additional color syntax: " + value_294
        value_296 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_295, True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d(state, local_t2p_l515_5a7553e71f_0, local_t2p_l516_ae30b01bc5_1, local_t2p_l517_0d317d136f_2, local_t2p_l518_0660c091ee_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d"
    if not _by_value:
        local_t2p_l515_5a7553e71f_0 = local_t2p_l515_5a7553e71f_0._value if not local_t2p_l515_5a7553e71f_0._state else local_t2p_l515_5a7553e71f_0.get()
        local_t2p_l516_ae30b01bc5_1 = local_t2p_l516_ae30b01bc5_1._value if not local_t2p_l516_ae30b01bc5_1._state else local_t2p_l516_ae30b01bc5_1.get()
        local_t2p_l517_0d317d136f_2 = local_t2p_l517_0d317d136f_2._value if not local_t2p_l517_0d317d136f_2._state else local_t2p_l517_0d317d136f_2.get()
        local_t2p_l518_0660c091ee_3 = local_t2p_l518_0660c091ee_3._value if not local_t2p_l518_0660c091ee_3._state else local_t2p_l518_0660c091ee_3.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d, unit_2287a2607fec, unit_6246d272c105, unit_978244ecfe9e, unit_98bdfc8f3ce0, unit_9d7bd3f8a7be, unit_c5fed1039dd5, unit_ca9d0aa8d6b4
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_7 as unit_2287a2607fec
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_9 as unit_9d7bd3f8a7be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d = True
    try:
        value_5 = local_t2p_l517_0d317d136f_2
        value_6 = value_5.tag
        value_7 = value_6 != 4
        if value_7:
            value_8 = unit_2287a2607fec.fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a(state)
            return None
        else:
            pass
        value_9 = local_t2p_l517_0d317d136f_2
        if value_9.tag != 4:
            raise PortableFault(1, None)
        value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
        value_11 = value_10 == "cssText"
        if value_11:
            value_12 = local_t2p_l515_5a7553e71f_0
            value_13 = local_t2p_l516_ae30b01bc5_1
            value_14 = local_t2p_l518_0660c091ee_3
            value_15 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5(state, value_12, value_13, value_14, True)
            return None
        else:
            pass
        value_16 = local_t2p_l517_0d317d136f_2
        if value_16.tag != 4:
            raise PortableFault(1, None)
        value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
        value_18 = unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_cssName_11753____a87eb0678c(state, value_17, True)
        local_t2p_l519_8cffd8b1b1_18 = value_18
        value_20 = local_t2p_l519_8cffd8b1b1_18
        value_21 = value_20 == "visibility"
        value_22 = value_21
        if not value_21:
            value_23 = local_t2p_l519_8cffd8b1b1_18
            value_24 = value_23 == "user-select"
            value_22 = value_24
        value_25 = value_22
        if not value_22:
            value_26 = local_t2p_l519_8cffd8b1b1_18
            value_27 = value_26 == "white-space"
            value_25 = value_27
        value_28 = value_25
        if not value_25:
            value_29 = local_t2p_l519_8cffd8b1b1_18
            value_30 = value_29 == "word-break"
            value_28 = value_30
        value_31 = value_28
        if not value_28:
            value_32 = local_t2p_l519_8cffd8b1b1_18
            value_33 = value_32 == "scroll-behavior"
            value_31 = value_33
        value_34 = value_31
        if not value_31:
            value_35 = local_t2p_l519_8cffd8b1b1_18
            value_36 = value_35 == "overflow-anchor"
            value_34 = value_36
        value_37 = value_34
        if not value_34:
            value_38 = local_t2p_l519_8cffd8b1b1_18
            value_39 = unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b(state, value_38, True)
            value_37 = value_39
        value_40 = value_37
        if not value_37:
            value_41 = local_t2p_l519_8cffd8b1b1_18
            value_42 = value_41 == "order"
            value_40 = value_42
        value_43 = value_40
        if not value_40:
            value_44 = local_t2p_l519_8cffd8b1b1_18
            value_45 = value_44 == "color-scheme"
            value_43 = value_45
        value_46 = value_43
        if not value_43:
            value_47 = local_t2p_l519_8cffd8b1b1_18
            value_48 = value_47 == "width"
            value_46 = value_48
        value_49 = value_46
        if not value_46:
            value_50 = local_t2p_l519_8cffd8b1b1_18
            value_51 = value_50 == "height"
            value_49 = value_51
        value_52 = value_49
        if not value_49:
            value_53 = local_t2p_l519_8cffd8b1b1_18
            value_54 = value_53 == "position"
            value_52 = value_54
        value_55 = value_52
        if not value_52:
            value_56 = local_t2p_l519_8cffd8b1b1_18
            value_57 = value_56 == "overflow-x"
            value_55 = value_57
        value_58 = value_55
        if not value_55:
            value_59 = local_t2p_l519_8cffd8b1b1_18
            value_60 = value_59 == "overflow-y"
            value_58 = value_60
        value_61 = value_58
        if not value_58:
            value_62 = local_t2p_l519_8cffd8b1b1_18
            value_63 = value_62 == "display"
            value_61 = value_63
        value_64 = value_61
        if not value_61:
            value_65 = local_t2p_l519_8cffd8b1b1_18
            value_66 = value_65 == "grid-template-columns"
            value_64 = value_66
        value_67 = value_64
        if not value_64:
            value_68 = local_t2p_l519_8cffd8b1b1_18
            value_69 = value_68 == "grid-template-rows"
            value_67 = value_69
        value_70 = value_67
        if not value_67:
            value_71 = local_t2p_l519_8cffd8b1b1_18
            value_72 = value_71 == "anchor-name"
            value_70 = value_72
        value_73 = value_70
        if not value_70:
            value_74 = local_t2p_l519_8cffd8b1b1_18
            value_75 = value_74 == "position-anchor"
            value_73 = value_75
        value_76 = value_73
        if not value_73:
            value_77 = local_t2p_l519_8cffd8b1b1_18
            value_78 = value_77 == "min-height"
            value_76 = value_78
        value_79 = value_76
        if not value_76:
            value_80 = local_t2p_l519_8cffd8b1b1_18
            value_81 = value_80 == "max-height"
            value_79 = value_81
        value_82 = value_79
        if not value_79:
            value_83 = local_t2p_l519_8cffd8b1b1_18
            value_84 = value_83 == "min-width"
            value_82 = value_84
        value_85 = value_82
        if not value_82:
            value_86 = local_t2p_l519_8cffd8b1b1_18
            value_87 = value_86 == "max-width"
            value_85 = value_87
        value_88 = value_85
        if not value_85:
            value_89 = local_t2p_l519_8cffd8b1b1_18
            value_90 = value_89 == "left"
            value_88 = value_90
        value_91 = value_88
        if not value_88:
            value_92 = local_t2p_l519_8cffd8b1b1_18
            value_93 = value_92 == "right"
            value_91 = value_93
        value_94 = value_91
        if not value_91:
            value_95 = local_t2p_l519_8cffd8b1b1_18
            value_96 = value_95 == "top"
            value_94 = value_96
        value_97 = value_94
        if not value_94:
            value_98 = local_t2p_l519_8cffd8b1b1_18
            value_99 = value_98 == "bottom"
            value_97 = value_99
        if value_97:
            value_100 = local_t2p_l515_5a7553e71f_0
            value_101 = local_t2p_l516_ae30b01bc5_1
            if value_101 is None:
                raise PortableFault(1, None)
            value_102 = value_101._value if not value_101._state else value_101.get()
            value_103 = (value_102._fields[0].get() if value_102._addressed & (1 << 0) else value_102._fields[0])
            value_104 = local_t2p_l519_8cffd8b1b1_18
            value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_104, True)
            value_106 = _Cell(value_105)
            value_107 = local_t2p_l518_0660c091ee_3
            value_108 = _Cell(value_107)
            value_109 = _Vector([value_106, value_108], 2)
            local_t2p_l520_24a0ed1c81_109 = _Cell(value_109)
            value_111 = local_t2p_l520_24a0ed1c81_109
            value_112 = value_111
            value_113 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe(state, value_100, value_103, "setProperty", value_112, True)
            return None
        else:
            pass
        value_114 = local_t2p_l519_8cffd8b1b1_18
        value_115 = "t2p: inline CSS declaration mutation needs its parser and activation owner: " + value_114
        value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_115, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945(state, local_t2p_l605_f3210bc4db_0, local_t2p_l606_548bfca67e_1, local_t2p_l607_d1388aeabe_2, local_t2p_l608_0813a5c274_3, local_t2p_l609_8eb6f84026_4, local_t2p_l610_8fcb7e5587_5, local_t2p_l611_023b6f0a0f_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945"
    if not _by_value:
        local_t2p_l605_f3210bc4db_0 = local_t2p_l605_f3210bc4db_0._value if not local_t2p_l605_f3210bc4db_0._state else local_t2p_l605_f3210bc4db_0.get()
        local_t2p_l606_548bfca67e_1 = local_t2p_l606_548bfca67e_1._value if not local_t2p_l606_548bfca67e_1._state else local_t2p_l606_548bfca67e_1.get()
        local_t2p_l607_d1388aeabe_2 = local_t2p_l607_d1388aeabe_2._value if not local_t2p_l607_d1388aeabe_2._state else local_t2p_l607_d1388aeabe_2.get()
        local_t2p_l608_0813a5c274_3 = local_t2p_l608_0813a5c274_3._value if not local_t2p_l608_0813a5c274_3._state else local_t2p_l608_0813a5c274_3.get()
        local_t2p_l609_8eb6f84026_4 = local_t2p_l609_8eb6f84026_4._value if not local_t2p_l609_8eb6f84026_4._state else local_t2p_l609_8eb6f84026_4.get()
        local_t2p_l610_8fcb7e5587_5 = local_t2p_l610_8fcb7e5587_5._value if not local_t2p_l610_8fcb7e5587_5._state else local_t2p_l610_8fcb7e5587_5.get()
        local_t2p_l611_023b6f0a0f_6 = local_t2p_l611_023b6f0a0f_6._value if not local_t2p_l611_023b6f0a0f_6._state else local_t2p_l611_023b6f0a0f_6.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945, unit_978244ecfe9e, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945 = True
    try:
        value_8 = local_t2p_l610_8fcb7e5587_5
        value_9 = local_t2p_l608_0813a5c274_3
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_8, value_9, True)
        value_11 = not (value_10)
        if value_11:
            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l607_d1388aeabe_2
        local_t2p_l612_762577214f_13 = value_13
        while True:
            value_15 = local_t2p_l612_762577214f_13
            value_16 = value_15 > 0.0
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l606_548bfca67e_1
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                value_21 = local_t2p_l612_762577214f_13
                value_22 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_20, value_21, True)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
                local_t2p_l612_762577214f_13 = value_24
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
        value_25 = local_t2p_l612_762577214f_13
        value_26 = value_25 < 0.0
        if value_26:
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
            return value_27
        else:
            pass
        value_28 = local_t2p_l605_f3210bc4db_0
        value_29 = local_t2p_l607_d1388aeabe_2
        if value_28 is None:
            raise PortableFault(1, None)
        value_30 = value_28.invoke(value_29)
        local_t2p_l613_d8b1291d46_30 = value_30
        value_32 = local_t2p_l613_d8b1291d46_30
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = len(value_33.cells)
        value_35 = int(value_34) & ((1 << 64) - 1)
        value_36 = float(value_35)
        value_37 = value_36 != 1.0
        if value_37:
            value_38 = local_t2p_l609_8eb6f84026_4
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_40 = local_t2p_l611_023b6f0a0f_6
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
            value_44 = "t2p: computed length requires a measured CSS box: " + value_43
            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_44, True)
            return value_45
        else:
            pass
        value_46 = local_t2p_l613_d8b1291d46_30
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = 0.0
        if math.isnan(value_48):
            value_48 = 0
        elif math.isinf(value_48):
            value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
        else:
            value_48 = int(value_48)
        value_49 = int(value_48) & ((1 << 64) - 1)
        if value_49 < 0 or value_49 >= len(value_47.cells):
            raise PortableFault(1, None)
        value_50 = value_47.cells[value_49]
        value_50 = value_50._value if not value_50._state else value_50.get()
        local_t2p_l614_a15f3c9119_50 = value_50
        value_52 = local_t2p_l611_023b6f0a0f_6
        value_53 = value_52 == 0.0
        if value_53:
            value_55 = local_t2p_l614_a15f3c9119_50
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = (value_56._fields[4].get() if value_56._addressed & (1 << 4) else value_56._fields[4])
            value_54 = value_57
        else:
            value_58 = local_t2p_l611_023b6f0a0f_6
            value_59 = value_58 == 1.0
            if value_59:
                value_61 = local_t2p_l614_a15f3c9119_50
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61._value if not value_61._state else value_61.get()
                value_63 = (value_62._fields[5].get() if value_62._addressed & (1 << 5) else value_62._fields[5])
                value_60 = value_63
            else:
                value_64 = local_t2p_l611_023b6f0a0f_6
                value_65 = value_64 == 2.0
                if value_65:
                    value_67 = local_t2p_l614_a15f3c9119_50
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67._value if not value_67._state else value_67.get()
                    value_69 = (value_68._fields[6].get() if value_68._addressed & (1 << 6) else value_68._fields[6])
                    value_66 = value_69
                else:
                    value_70 = local_t2p_l611_023b6f0a0f_6
                    value_71 = value_70 == 3.0
                    if value_71:
                        value_73 = local_t2p_l614_a15f3c9119_50
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73._value if not value_73._state else value_73.get()
                        value_75 = (value_74._fields[7].get() if value_74._addressed & (1 << 7) else value_74._fields[7])
                        value_72 = value_75
                    else:
                        value_76 = local_t2p_l614_a15f3c9119_50
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76._value if not value_76._state else value_76.get()
                        value_78 = (value_77._fields[8].get() if value_77._addressed & (1 << 8) else value_77._fields[8])
                        value_72 = value_78
                    value_66 = value_72
                value_60 = value_66
            value_54 = value_60
        local_t2p_l615_35d3ad9da5_78 = value_54
        value_80 = local_t2p_l615_35d3ad9da5_78
        local_t2p_l616_95e6760c10_80 = value_80
        value_82 = local_t2p_l616_95e6760c10_80
        value_83 = value_82 == 0.0
        if value_83:
            value_84 = "0"
        else:
            value_85 = local_t2p_l616_95e6760c10_80
            value_86 = _t2p_float_text(value_85, 64, "Decimal")
            value_84 = value_86
        value_87 = value_84
        value_88 = "" + value_87
        value_89 = value_88 + "px"
        value_90 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_89, True)
        return value_90
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978(state, local_t2p_l629_84820646ce_0, local_t2p_l630_3cf3c6f06c_1, local_t2p_l631_a651988f89_2, local_t2p_l632_8be0073996_3, local_t2p_l633_e0a42c7c9f_4, local_t2p_l634_a026369f9e_5, local_t2p_l635_82f0ee5a18_6, local_t2p_l636_6650c94c34_7, local_t2p_l637_47b830c661_8, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978"
    if not _by_value:
        local_t2p_l629_84820646ce_0 = local_t2p_l629_84820646ce_0._value if not local_t2p_l629_84820646ce_0._state else local_t2p_l629_84820646ce_0.get()
        local_t2p_l630_3cf3c6f06c_1 = local_t2p_l630_3cf3c6f06c_1._value if not local_t2p_l630_3cf3c6f06c_1._state else local_t2p_l630_3cf3c6f06c_1.get()
        local_t2p_l631_a651988f89_2 = local_t2p_l631_a651988f89_2._value if not local_t2p_l631_a651988f89_2._state else local_t2p_l631_a651988f89_2.get()
        local_t2p_l632_8be0073996_3 = local_t2p_l632_8be0073996_3._value if not local_t2p_l632_8be0073996_3._state else local_t2p_l632_8be0073996_3.get()
        local_t2p_l633_e0a42c7c9f_4 = local_t2p_l633_e0a42c7c9f_4._value if not local_t2p_l633_e0a42c7c9f_4._state else local_t2p_l633_e0a42c7c9f_4.get()
        local_t2p_l636_6650c94c34_7 = local_t2p_l636_6650c94c34_7._value if not local_t2p_l636_6650c94c34_7._state else local_t2p_l636_6650c94c34_7.get()
        local_t2p_l637_47b830c661_8 = local_t2p_l637_47b830c661_8._value if not local_t2p_l637_47b830c661_8._state else local_t2p_l637_47b830c661_8.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978, unit_1b75432f32d2, unit_232313f05355, unit_42e4f92d4c43, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_98bdfc8f3ce0, unit_9c9d60352db0, unit_a3f5c78ce292, unit_abede5e06c06, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d4a918f8e741, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871, unit_f6a110660695
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_3 as unit_abede5e06c06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_d as unit_f6a110660695
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978 = True
    try:
        value_10 = local_t2p_l636_6650c94c34_7
        value_11 = value_10.tag
        value_12 = value_11 != 0
        value_13 = value_12
        if value_12:
            value_14 = local_t2p_l636_6650c94c34_7
            value_15 = value_14.tag
            value_16 = value_15 != 1
            value_13 = value_16
        value_17 = value_13
        if value_13:
            value_18 = local_t2p_l636_6650c94c34_7
            value_19 = local_t2p_l631_a651988f89_2
            value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_18, value_19, True)
            value_21 = not (value_20)
            value_17 = value_21
        if value_17:
            value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_22
        else:
            pass
        value_23 = local_t2p_l637_47b830c661_8
        value_24 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_23, 1.0, "Failed to execute 'getComputedStyle' on 'Window': ", True)
        value_25 = local_t2p_l632_8be0073996_3
        value_26 = local_t2p_l637_47b830c661_8
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = 0.0
        if math.isnan(value_28):
            value_28 = 0
        elif math.isinf(value_28):
            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
        else:
            value_28 = int(value_28)
        value_29 = int(value_28) & ((1 << 64) - 1)
        if value_29 < 0 or value_29 >= len(value_27.cells):
            raise PortableFault(1, None)
        value_30 = value_27.cells[value_29]
        value_30 = value_30._value if not value_30._state else value_30.get()
        value_31 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_25, value_30, "Element", True)
        local_t2p_l638_6444e06f1d_31 = value_31
        value_33 = local_t2p_l637_47b830c661_8
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_33, 1.0, True)
        local_t2p_l639_d53044111a_34 = value_34
        value_36 = local_t2p_l639_d53044111a_34
        value_37 = value_36.tag
        value_38 = value_37 != 0
        value_39 = value_38
        if value_38:
            value_40 = local_t2p_l639_d53044111a_34
            value_41 = value_40.tag
            value_42 = value_41 != 1
            value_39 = value_42
        value_43 = value_39
        if value_39:
            value_44 = local_t2p_l639_d53044111a_34
            value_45 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_44, "", True)
            value_46 = value_45 != ""
            value_43 = value_46
        if value_43:
            value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: pseudo-element style needs its own render owner", True)
            return value_47
        else:
            pass
        value_48 = local_t2p_l632_8be0073996_3
        value_49 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_48, "CSSStyleDeclaration", True, True)
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_49, value_50, True)
        value_52 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_51, True)
        local_t2p_l640_85f8367caa_52 = value_52
        value_54 = local_t2p_l640_85f8367caa_52
        value_55 = value_54.tag
        value_56 = value_55 != 7
        if value_56:
            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing computed style object", True)
            return value_57
        else:
            pass
        value_58 = None
        try:
            value_60 = local_t2p_l640_85f8367caa_52
            if value_60.tag != 7:
                raise PortableFault(1, None)
            value_61 = (value_60._payload[0] if type(value_60._payload) is tuple else value_60._payload[0].get())
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_59 = value_62
        except PortableFault as value_63:
            value_58 = value_63
            value_59 = None
        if value_58 is not None:
            raise value_58
        value_59._cell(10).value = True
        value_64 = local_t2p_l629_84820646ce_0
        value_65 = _Cell(value_64)
        value_66 = local_t2p_l632_8be0073996_3
        value_67 = _Cell(value_66)
        value_68 = local_t2p_l638_6444e06f1d_31
        value_69 = _Cell(value_68)
        value_70 = local_t2p_l640_85f8367caa_52
        value_71 = _Cell(value_70)
        def value_72(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_35_84c07e7181(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_73 = capture0._value if not capture0._state else capture0.get()
                value_74 = _Cell(value_73)
                value_75 = capture1._value if not capture1._state else capture1.get()
                value_76 = _Cell(value_75)
                value_77 = capture2._value if not capture2._state else capture2.get()
                value_78 = _Cell(value_77)
                value_79 = capture3._value if not capture3._state else capture3.get()
                value_80 = _storage._copy_e18b50ad06c684(value_79, True)
                value_81 = _Cell(value_80)
                return value_72(value_74, value_76, value_78, value_81)
            return _Function(unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_35_84c07e7181, invoke, clone, state._function_code(unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_35_84c07e7181), (state, capture0, capture1, capture2, capture3,))
        value_82 = value_72(value_65, value_67, value_69, value_71)
        local_t2p_l641_85da2fe7a1_82 = value_82
        value_84 = local_t2p_l640_85f8367caa_52
        if value_84.tag != 7:
            raise PortableFault(1, None)
        value_85 = (value_84._payload[0] if type(value_84._payload) is tuple else value_84._payload[0].get())
        value_86 = local_t2p_l641_85da2fe7a1_82
        value_87 = _Cell(value_86)
        def value_88(capture0):
            def invoke(argument1, argument2):
                return unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9b252a2a4e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_89 = capture0._value if not capture0._state else capture0.get()
                value_90 = value_89.clone() if value_89 is not None else None
                value_91 = _Cell(value_90)
                return value_88(value_91)
            return _Function(unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9b252a2a4e, invoke, clone, state._function_code(unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9b252a2a4e), (state, capture0,))
        value_92 = value_88(value_87)
        value_93 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get backgroundColor", 0.0, value_92, True)
        value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_85, "backgroundColor", value_93, value_94, True, True)
        value_96 = local_t2p_l629_84820646ce_0
        value_97 = _Cell(value_96)
        value_98 = local_t2p_l632_8be0073996_3
        value_99 = _Cell(value_98)
        value_100 = local_t2p_l633_e0a42c7c9f_4
        value_101 = _Cell(value_100)
        value_102 = local_t2p_l638_6444e06f1d_31
        value_103 = _Cell(value_102)
        value_104 = local_t2p_l640_85f8367caa_52
        value_105 = _Cell(value_104)
        def value_106(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6):
                return unit_abede5e06c06.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
            def clone():
                value_107 = capture0._value if not capture0._state else capture0.get()
                value_108 = _Cell(value_107)
                value_109 = capture1._value if not capture1._state else capture1.get()
                value_110 = _Cell(value_109)
                value_111 = capture2._value if not capture2._state else capture2.get()
                value_112 = value_111.clone() if value_111 is not None else None
                value_113 = _Cell(value_112)
                value_114 = capture3._value if not capture3._state else capture3.get()
                value_115 = _Cell(value_114)
                value_116 = capture4._value if not capture4._state else capture4.get()
                value_117 = _storage._copy_e18b50ad06c684(value_116, True)
                value_118 = _Cell(value_117)
                return value_106(value_108, value_110, value_113, value_115, value_118)
            return _Function(unit_abede5e06c06.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a, invoke, clone, state._function_code(unit_abede5e06c06.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a), (state, capture0, capture1, capture2, capture3, capture4,))
        value_119 = value_106(value_97, value_99, value_101, value_103, value_105)
        local_t2p_l642_998f1173c8_119 = value_119
        value_121 = local_t2p_l640_85f8367caa_52
        if value_121.tag != 7:
            raise PortableFault(1, None)
        value_122 = (value_121._payload[0] if type(value_121._payload) is tuple else value_121._payload[0].get())
        value_123 = local_t2p_l642_998f1173c8_119
        value_124 = _Cell(value_123)
        def value_125(capture0):
            def invoke(argument1, argument2):
                return unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_95650047d1(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_126 = capture0._value if not capture0._state else capture0.get()
                value_127 = value_126.clone() if value_126 is not None else None
                value_128 = _Cell(value_127)
                return value_125(value_128)
            return _Function(unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_95650047d1, invoke, clone, state._function_code(unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_95650047d1), (state, capture0,))
        value_129 = value_125(value_124)
        value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get visibility", 0.0, value_129, True)
        value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_122, "visibility", value_130, value_131, True, True)
        value_133 = local_t2p_l640_85f8367caa_52
        if value_133.tag != 7:
            raise PortableFault(1, None)
        value_134 = (value_133._payload[0] if type(value_133._payload) is tuple else value_133._payload[0].get())
        value_135 = local_t2p_l642_998f1173c8_119
        value_136 = _Cell(value_135)
        def value_137(capture0):
            def invoke(argument1, argument2):
                return unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_5f92627286(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_138 = capture0._value if not capture0._state else capture0.get()
                value_139 = value_138.clone() if value_138 is not None else None
                value_140 = _Cell(value_139)
                return value_137(value_140)
            return _Function(unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_5f92627286, invoke, clone, state._function_code(unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_5f92627286), (state, capture0,))
        value_141 = value_137(value_136)
        value_142 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get scrollPaddingTop", 0.0, value_141, True)
        value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_134, "scrollPaddingTop", value_142, value_143, True, True)
        value_145 = local_t2p_l640_85f8367caa_52
        if value_145.tag != 7:
            raise PortableFault(1, None)
        value_146 = (value_145._payload[0] if type(value_145._payload) is tuple else value_145._payload[0].get())
        value_147 = local_t2p_l642_998f1173c8_119
        value_148 = _Cell(value_147)
        def value_149(capture0):
            def invoke(argument1, argument2):
                return unit_f6a110660695.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_c5dd6f45e0(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_150 = capture0._value if not capture0._state else capture0.get()
                value_151 = value_150.clone() if value_150 is not None else None
                value_152 = _Cell(value_151)
                return value_149(value_152)
            return _Function(unit_f6a110660695.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_c5dd6f45e0, invoke, clone, state._function_code(unit_f6a110660695.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_c5dd6f45e0), (state, capture0,))
        value_153 = value_149(value_148)
        value_154 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get scrollPaddingBottom", 0.0, value_153, True)
        value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_146, "scrollPaddingBottom", value_154, value_155, True, True)
        value_157 = [_Cell(item) for item in ("paddingLeft", "paddingTop", "paddingRight", "paddingBottom", "columnGap",)]
        value_158 = _Vector(value_157, 5)
        local_t2p_l643_9b82357b6d_158 = _Cell(value_158)
        value_160 = local_t2p_l643_9b82357b6d_158
        value_161 = value_160
        local_t2p_l644_1fb6468999_161 = value_161
        value_163 = [_Cell(item) for item in ("padding-left", "padding-top", "padding-right", "padding-bottom", "column-gap",)]
        value_164 = _Vector(value_163, 5)
        local_t2p_l645_e74e9d1d11_164 = _Cell(value_164)
        value_166 = local_t2p_l645_e74e9d1d11_164
        value_167 = value_166
        local_t2p_l646_9f9576e58c_167 = value_167
        value_169 = local_t2p_l630_3cf3c6f06c_1
        value_170 = _Cell(value_169)
        value_171 = local_t2p_l632_8be0073996_3
        value_172 = _Cell(value_171)
        value_173 = local_t2p_l638_6444e06f1d_31
        value_174 = _Cell(value_173)
        value_175 = local_t2p_l640_85f8367caa_52
        value_176 = _Cell(value_175)
        value_177 = local_t2p_l646_9f9576e58c_167
        value_178 = _Cell(value_177)
        def value_179(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6):
                return fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
            def clone():
                value_180 = capture0._value if not capture0._state else capture0.get()
                value_181 = value_180.clone() if value_180 is not None else None
                value_182 = _Cell(value_181)
                value_183 = capture1._value if not capture1._state else capture1.get()
                value_184 = _Cell(value_183)
                value_185 = capture2._value if not capture2._state else capture2.get()
                value_186 = _Cell(value_185)
                value_187 = capture3._value if not capture3._state else capture3.get()
                value_188 = _storage._copy_e18b50ad06c684(value_187, True)
                value_189 = _Cell(value_188)
                value_190 = capture4._value if not capture4._state else capture4.get()
                value_191 = _Cell(value_190)
                return value_179(value_182, value_184, value_186, value_189, value_191)
            return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945), (state, capture0, capture1, capture2, capture3, capture4,))
        value_192 = value_179(value_170, value_172, value_174, value_176, value_178)
        local_t2p_l647_f7fab69391_192 = value_192
        local_t2p_l648_ad779565a6_193 = 0.0
        while True:
            value_195 = local_t2p_l648_ad779565a6_193
            value_196 = local_t2p_l644_1fb6468999_161
            if value_196 is None:
                raise PortableFault(1, None)
            value_197 = value_196._value if not value_196._state else value_196.get()
            value_198 = len(value_197.cells)
            value_199 = int(value_198) & ((1 << 64) - 1)
            value_200 = float(value_199)
            value_201 = value_195 < value_200
            value_202 = value_201
            if not value_202:
                break
            try:
                value_203 = local_t2p_l648_ad779565a6_193
                local_t2p_l649_05842a0753_203 = value_203
                value_205 = local_t2p_l640_85f8367caa_52
                if value_205.tag != 7:
                    raise PortableFault(1, None)
                value_206 = (value_205._payload[0] if type(value_205._payload) is tuple else value_205._payload[0].get())
                value_207 = local_t2p_l644_1fb6468999_161
                if value_207 is None:
                    raise PortableFault(1, None)
                value_208 = value_207._value if not value_207._state else value_207.get()
                value_209 = local_t2p_l648_ad779565a6_193
                value_210 = value_209
                if math.isnan(value_210):
                    value_210 = 0
                elif math.isinf(value_210):
                    value_210 = ((1 << 64) - 1) if value_210 > 0 else 0
                else:
                    value_210 = int(value_210)
                value_211 = int(value_210) & ((1 << 64) - 1)
                if value_211 < 0 or value_211 >= len(value_208.cells):
                    raise PortableFault(1, None)
                value_212 = value_208.cells[value_211]
                value_212 = value_212._value if not value_212._state else value_212.get()
                value_213 = local_t2p_l644_1fb6468999_161
                if value_213 is None:
                    raise PortableFault(1, None)
                value_214 = value_213._value if not value_213._state else value_213.get()
                value_215 = local_t2p_l648_ad779565a6_193
                value_216 = value_215
                if math.isnan(value_216):
                    value_216 = 0
                elif math.isinf(value_216):
                    value_216 = ((1 << 64) - 1) if value_216 > 0 else 0
                else:
                    value_216 = int(value_216)
                value_217 = int(value_216) & ((1 << 64) - 1)
                if value_217 < 0 or value_217 >= len(value_214.cells):
                    raise PortableFault(1, None)
                value_218 = value_214.cells[value_217]
                value_218 = value_218._value if not value_218._state else value_218.get()
                value_219 = "get " + value_218
                value_220 = local_t2p_l647_f7fab69391_192
                value_221 = _Cell(value_220)
                value_222 = local_t2p_l649_05842a0753_203
                value_223 = _Cell(value_222)
                def value_224(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_37_f4104bcc21(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_225 = capture0._value if not capture0._state else capture0.get()
                        value_226 = value_225.clone() if value_225 is not None else None
                        value_227 = _Cell(value_226)
                        value_228 = capture1._value if not capture1._state else capture1.get()
                        value_229 = _Cell(value_228)
                        return value_224(value_227, value_229)
                    return _Function(unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_37_f4104bcc21, invoke, clone, state._function_code(unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_37_f4104bcc21), (state, capture0, capture1,))
                value_230 = value_224(value_221, value_223)
                value_231 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_219, 0.0, value_230, True)
                value_232 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_233 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_206, value_212, value_231, value_232, True, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_234 = local_t2p_l648_ad779565a6_193
                value_235 = value_234 + 1.0
                local_t2p_l648_ad779565a6_193 = value_235
            except _Continue:
                continue
            except _Break:
                break
        value_236 = local_t2p_l640_85f8367caa_52
        if value_236.tag != 7:
            raise PortableFault(1, None)
        value_237 = (value_236._payload[0] if type(value_236._payload) is tuple else value_236._payload[0].get())
        value_238 = local_t2p_l641_85da2fe7a1_82
        value_239 = _Cell(value_238)
        value_240 = local_t2p_l642_998f1173c8_119
        value_241 = _Cell(value_240)
        value_242 = local_t2p_l646_9f9576e58c_167
        value_243 = _Cell(value_242)
        value_244 = local_t2p_l647_f7fab69391_192
        value_245 = _Cell(value_244)
        def value_246(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_247 = capture0._value if not capture0._state else capture0.get()
                value_248 = value_247.clone() if value_247 is not None else None
                value_249 = _Cell(value_248)
                value_250 = capture1._value if not capture1._state else capture1.get()
                value_251 = value_250.clone() if value_250 is not None else None
                value_252 = _Cell(value_251)
                value_253 = capture2._value if not capture2._state else capture2.get()
                value_254 = _Cell(value_253)
                value_255 = capture3._value if not capture3._state else capture3.get()
                value_256 = value_255.clone() if value_255 is not None else None
                value_257 = _Cell(value_256)
                return value_246(value_249, value_252, value_254, value_257)
            return _Function(unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9, invoke, clone, state._function_code(unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9), (state, capture0, capture1, capture2, capture3,))
        value_258 = value_246(value_239, value_241, value_243, value_245)
        value_259 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "getPropertyValue", 1.0, value_258, True)
        value_260 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_237, "getPropertyValue", value_259, False, True, True, True)
        value_261 = local_t2p_l640_85f8367caa_52
        return value_261
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
