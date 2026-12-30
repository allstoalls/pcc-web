# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_05d2f84d83 = False
def fn_t2p_rt_browser_document_owner_ts_jsBrows_05d2f84d83(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_jsBrows_05d2f84d83"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_05d2f84d83, unit_4e0e3de72375, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_05d2f84d83:
        from pcc_web.runtime.units.runtime_source import browser_media_c10fec1b50 as unit_4e0e3de72375
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_05d2f84d83 = True
    try:
        value_3 = local_t2p_l46_1d7e83e9bb_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = len(value_6.cells)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = float(value_8)
        value_10 = value_9 != 0.0
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser media environment is already installed", True)
        else:
            pass
        value_12 = local_t2p_l46_1d7e83e9bb_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
        value_15 = local_t2p_l47_e24738c294_1
        value_16 = unit_4e0e3de72375.fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e(state, value_14, value_15, True)
        local_t2p_l48_6e13c3f6c3_16 = value_16
        value_18 = local_t2p_l46_1d7e83e9bb_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = local_t2p_l48_6e13c3f6c3_16
        value_23 = value_21.capacity
        try:
            value_21.cells.append(_Cell(value_22))
            value_24 = len(value_21.cells)
            value_21.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
            if value_21.capacity != value_23:
                value_21.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_25 = local_t2p_l48_6e13c3f6c3_16
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c(state, local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4083379e4c = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'Crypto': Illegal constructor", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d59932d109 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_d59932d109(state, local_t2p_l229_5aaa784563_0, local_t2p_l230_8e22a7c75d_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_d59932d109"
    if not _by_value:
        local_t2p_l229_5aaa784563_0 = local_t2p_l229_5aaa784563_0._value if not local_t2p_l229_5aaa784563_0._state else local_t2p_l229_5aaa784563_0.get()
        local_t2p_l230_8e22a7c75d_1 = local_t2p_l230_8e22a7c75d_1._value if not local_t2p_l230_8e22a7c75d_1._state else local_t2p_l230_8e22a7c75d_1.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d59932d109, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d59932d109:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d59932d109 = True
    try:
        value_3 = local_t2p_l230_8e22a7c75d_1
        value_4 = local_t2p_l229_5aaa784563_0
        value_5 = _Vector([], 0)
        local_t2p_l231_a364d5672e_5 = _Cell(value_5)
        value_7 = local_t2p_l231_a364d5672e_5
        value_8 = value_7
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_3, value_4, value_8, True)
        local_t2p_l232_30d45adcf1_9 = value_9
        value_11 = local_t2p_l232_30d45adcf1_9
        value_12 = value_11.tag
        value_13 = value_12 == 3
        if value_13:
            value_14 = local_t2p_l232_30d45adcf1_9
            if value_14.tag != 3:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            value_16 = value_15 * 1000.0
            local_t2p_l233_e0ea624ee3_16 = value_16
            value_18 = local_t2p_l233_e0ea624ee3_16
            value_19 = local_t2p_l233_e0ea624ee3_16
            if 1.0 == 0.0:
                value_20 = float('nan')
            else:
                try:
                    value_20 = math.fmod(value_19, 1.0)
                except ValueError:
                    value_20 = float('nan')
            value_21 = value_18 - value_20
            if 1000.0 == 0.0:
                value_22 = float('nan') if value_21 == 0.0 or math.isnan(value_21) else math.copysign(float('inf'), value_21 * math.copysign(1.0, 1000.0))
            else:
                value_22 = value_21 / 1000.0
            return value_22
        else:
            pass
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original document clock did not return a number", True)
        return 0.0
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_3af80b6d18(state, local_t2p_l300_5837fcac6d_0, local_t2p_l301_ffbfeb1fe0_1, local_t2p_l302_10e8864d93_2, local_t2p_l303_3e82642130_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_3af80b6d18"
    if not _by_value:
        local_t2p_l300_5837fcac6d_0 = local_t2p_l300_5837fcac6d_0._value if not local_t2p_l300_5837fcac6d_0._state else local_t2p_l300_5837fcac6d_0.get()
        local_t2p_l301_ffbfeb1fe0_1 = local_t2p_l301_ffbfeb1fe0_1._value if not local_t2p_l301_ffbfeb1fe0_1._state else local_t2p_l301_ffbfeb1fe0_1.get()
        local_t2p_l302_10e8864d93_2 = local_t2p_l302_10e8864d93_2._value if not local_t2p_l302_10e8864d93_2._state else local_t2p_l302_10e8864d93_2.get()
    try:
        value_5 = local_t2p_l301_ffbfeb1fe0_1
        value_6 = local_t2p_l300_5837fcac6d_0
        value_7 = local_t2p_l302_10e8864d93_2
        if value_6 is None:
            raise PortableFault(1, None)
        value_8 = value_6.invoke(value_7)
        if value_5 is None:
            raise PortableFault(1, None)
        value_9 = value_5.invoke(value_8)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_18dee56b2d = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_18dee56b2d(state, local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4, local_t2p_l325_70cef00322_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_18dee56b2d"
    if not _by_value:
        local_t2p_l320_011cf9de93_0 = local_t2p_l320_011cf9de93_0._value if not local_t2p_l320_011cf9de93_0._state else local_t2p_l320_011cf9de93_0.get()
        local_t2p_l321_fbd27d887b_1 = local_t2p_l321_fbd27d887b_1._value if not local_t2p_l321_fbd27d887b_1._state else local_t2p_l321_fbd27d887b_1.get()
        local_t2p_l322_de35ee4485_2 = local_t2p_l322_de35ee4485_2._value if not local_t2p_l322_de35ee4485_2._state else local_t2p_l322_de35ee4485_2.get()
        local_t2p_l323_ed570822ba_3 = local_t2p_l323_ed570822ba_3._value if not local_t2p_l323_ed570822ba_3._state else local_t2p_l323_ed570822ba_3.get()
        local_t2p_l324_b4cf9a5979_4 = local_t2p_l324_b4cf9a5979_4._value if not local_t2p_l324_b4cf9a5979_4._state else local_t2p_l324_b4cf9a5979_4.get()
        local_t2p_l325_70cef00322_5 = local_t2p_l325_70cef00322_5._value if not local_t2p_l325_70cef00322_5._state else local_t2p_l325_70cef00322_5.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_18dee56b2d, unit_8be3088411c7, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_18dee56b2d:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_2 as unit_8be3088411c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_18dee56b2d = True
    try:
        local_t2p_l326_c078a6d1d4_6 = 0.0
        while True:
            value_8 = local_t2p_l326_c078a6d1d4_6
            value_9 = local_t2p_l322_de35ee4485_2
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
                value_16 = local_t2p_l322_de35ee4485_2
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l326_c078a6d1d4_6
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
                local_t2p_l327_e6eb69a503_21 = value_21
                local_t2p_l328_670452ffce_22 = False
                local_t2p_l329_66e44cccec_23 = False
                local_t2p_l330_a7a556d2e6_24 = 0.0
                while True:
                    value_26 = local_t2p_l330_a7a556d2e6_24
                    value_27 = local_t2p_l327_e6eb69a503_21
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = len(value_30.cells)
                    value_32 = int(value_31) & ((1 << 64) - 1)
                    value_33 = float(value_32)
                    value_34 = value_26 < value_33
                    value_35 = value_34
                    if not value_35:
                        break
                    try:
                        value_36 = local_t2p_l327_e6eb69a503_21
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36._value if not value_36._state else value_36.get()
                        value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_40 = local_t2p_l330_a7a556d2e6_24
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
                        local_t2p_l331_04a0b96ad3_43 = value_43
                        value_45 = local_t2p_l325_70cef00322_5
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45._value if not value_45._state else value_45.get()
                        value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                        local_t2p_l332_2e8e5cea2c_47 = value_47
                        value_49 = local_t2p_l332_2e8e5cea2c_47
                        value_50 = local_t2p_l331_04a0b96ad3_43
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50._value if not value_50._state else value_50.get()
                        value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                        value_53 = value_49 == value_52
                        local_t2p_l333_c4a0bbdee7_53 = value_53
                        while True:
                            value_55 = local_t2p_l333_c4a0bbdee7_53
                            value_56 = not (value_55)
                            value_57 = value_56
                            if value_56:
                                value_58 = local_t2p_l331_04a0b96ad3_43
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58._value if not value_58._state else value_58.get()
                                value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                                value_57 = value_60
                            value_61 = value_57
                            if value_57:
                                value_62 = local_t2p_l332_2e8e5cea2c_47
                                value_63 = value_62 >= 0.0
                                value_61 = value_63
                            value_64 = value_61
                            if not value_64:
                                break
                            try:
                                def value_65():
                                    nonlocal local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4, local_t2p_l325_70cef00322_5, local_t2p_l326_c078a6d1d4_6, local_t2p_l328_670452ffce_22, local_t2p_l329_66e44cccec_23, local_t2p_l330_a7a556d2e6_24, local_t2p_l332_2e8e5cea2c_47, local_t2p_l333_c4a0bbdee7_53
                                    local_t2p_l334_b526001ead_65 = 0.0
                                    while True:
                                        value_67 = local_t2p_l334_b526001ead_65
                                        value_68 = local_t2p_l331_04a0b96ad3_43
                                        if value_68 is None:
                                            raise PortableFault(1, None)
                                        value_69 = value_68._value if not value_68._state else value_68.get()
                                        value_70 = (value_69._fields[9].get() if value_69._addressed & (1 << 9) else value_69._fields[9])
                                        if value_70 is None:
                                            raise PortableFault(1, None)
                                        value_71 = value_70._value if not value_70._state else value_70.get()
                                        value_72 = len(value_71.cells)
                                        value_73 = int(value_72) & ((1 << 64) - 1)
                                        value_74 = float(value_73)
                                        value_75 = value_67 < value_74
                                        value_76 = value_75
                                        if not value_76:
                                            break
                                        try:
                                            value_77 = local_t2p_l331_04a0b96ad3_43
                                            if value_77 is None:
                                                raise PortableFault(1, None)
                                            value_78 = value_77._value if not value_77._state else value_77.get()
                                            value_79 = (value_78._fields[9].get() if value_78._addressed & (1 << 9) else value_78._fields[9])
                                            if value_79 is None:
                                                raise PortableFault(1, None)
                                            value_80 = value_79._value if not value_79._state else value_79.get()
                                            value_81 = local_t2p_l334_b526001ead_65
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
                                            value_85 = local_t2p_l332_2e8e5cea2c_47
                                            value_86 = value_84 == value_85
                                            if value_86:
                                                local_t2p_l333_c4a0bbdee7_53 = True
                                            else:
                                                pass
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            value_87 = local_t2p_l334_b526001ead_65
                                            value_88 = value_87 + 1.0
                                            local_t2p_l334_b526001ead_65 = value_88
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                                    value_89 = local_t2p_l320_011cf9de93_0
                                    if value_89 is None:
                                        raise PortableFault(1, None)
                                    value_90 = value_89._value if not value_89._state else value_89.get()
                                    value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                                    value_92 = local_t2p_l332_2e8e5cea2c_47
                                    value_93 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_91, value_92, True)
                                    if value_93 is None:
                                        raise PortableFault(1, None)
                                    value_94 = value_93._value if not value_93._state else value_93.get()
                                    value_95 = (value_94._fields[5].get() if value_94._addressed & (1 << 5) else value_94._fields[5])
                                    local_t2p_l332_2e8e5cea2c_47 = value_95
                                    value_96 = local_t2p_l332_2e8e5cea2c_47
                                    value_97 = local_t2p_l331_04a0b96ad3_43
                                    if value_97 is None:
                                        raise PortableFault(1, None)
                                    value_98 = value_97._value if not value_97._state else value_97.get()
                                    value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                                    value_100 = value_96 == value_99
                                    if value_100:
                                        local_t2p_l333_c4a0bbdee7_53 = True
                                    else:
                                        pass
                                value_65()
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
                        value_101 = local_t2p_l333_c4a0bbdee7_53
                        value_102 = not (value_101)
                        if value_102:
                            raise _Continue()
                        else:
                            pass
                        value_103 = local_t2p_l325_70cef00322_5
                        if value_103 is None:
                            raise PortableFault(1, None)
                        value_104 = value_103._value if not value_103._state else value_103.get()
                        value_105 = (value_104._fields[1].get() if value_104._addressed & (1 << 1) else value_104._fields[1])
                        value_106 = value_105 == "childList"
                        if value_106:
                            value_107 = local_t2p_l331_04a0b96ad3_43
                            if value_107 is None:
                                raise PortableFault(1, None)
                            value_108 = value_107._value if not value_107._state else value_107.get()
                            value_109 = (value_108._fields[1].get() if value_108._addressed & (1 << 1) else value_108._fields[1])
                            value_110 = value_109
                            if value_109:
                                value_111 = local_t2p_l325_70cef00322_5
                                if value_111 is None:
                                    raise PortableFault(1, None)
                                value_112 = value_111._value if not value_111._state else value_111.get()
                                value_113 = (value_112._fields[5].get() if value_112._addressed & (1 << 5) else value_112._fields[5])
                                if value_113 is None:
                                    raise PortableFault(1, None)
                                value_114 = value_113._value if not value_113._state else value_113.get()
                                value_115 = len(value_114.cells)
                                value_116 = int(value_115) & ((1 << 64) - 1)
                                value_117 = float(value_116)
                                value_118 = value_117 > 0.0
                                value_110 = value_118
                            if value_110:
                                def value_119():
                                    nonlocal local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4, local_t2p_l325_70cef00322_5, local_t2p_l326_c078a6d1d4_6, local_t2p_l328_670452ffce_22, local_t2p_l329_66e44cccec_23, local_t2p_l330_a7a556d2e6_24, local_t2p_l332_2e8e5cea2c_47, local_t2p_l333_c4a0bbdee7_53
                                    local_t2p_l335_a902c26e78_119 = 0.0
                                    while True:
                                        value_121 = local_t2p_l335_a902c26e78_119
                                        value_122 = local_t2p_l325_70cef00322_5
                                        if value_122 is None:
                                            raise PortableFault(1, None)
                                        value_123 = value_122._value if not value_122._state else value_122.get()
                                        value_124 = (value_123._fields[5].get() if value_123._addressed & (1 << 5) else value_123._fields[5])
                                        if value_124 is None:
                                            raise PortableFault(1, None)
                                        value_125 = value_124._value if not value_124._state else value_124.get()
                                        value_126 = len(value_125.cells)
                                        value_127 = int(value_126) & ((1 << 64) - 1)
                                        value_128 = float(value_127)
                                        value_129 = value_121 < value_128
                                        value_130 = value_129
                                        if not value_130:
                                            break
                                        try:
                                            value_131 = local_t2p_l331_04a0b96ad3_43
                                            if value_131 is None:
                                                raise PortableFault(1, None)
                                            value_132 = value_131._value if not value_131._state else value_131.get()
                                            value_133 = (value_132._fields[9].get() if value_132._addressed & (1 << 9) else value_132._fields[9])
                                            if value_133 is None:
                                                raise PortableFault(1, None)
                                            value_134 = value_133._value if not value_133._state else value_133.get()
                                            value_135 = local_t2p_l325_70cef00322_5
                                            if value_135 is None:
                                                raise PortableFault(1, None)
                                            value_136 = value_135._value if not value_135._state else value_135.get()
                                            value_137 = (value_136._fields[5].get() if value_136._addressed & (1 << 5) else value_136._fields[5])
                                            if value_137 is None:
                                                raise PortableFault(1, None)
                                            value_138 = value_137._value if not value_137._state else value_137.get()
                                            value_139 = local_t2p_l335_a902c26e78_119
                                            value_140 = value_139
                                            if math.isnan(value_140):
                                                value_140 = 0
                                            elif math.isinf(value_140):
                                                value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                                            else:
                                                value_140 = int(value_140)
                                            value_141 = int(value_140) & ((1 << 64) - 1)
                                            if value_141 < 0 or value_141 >= len(value_138.cells):
                                                raise PortableFault(1, None)
                                            value_142 = value_138.cells[value_141]
                                            value_142 = value_142._value if not value_142._state else value_142.get()
                                            value_143 = value_134.capacity
                                            try:
                                                value_134.cells.append(_Cell(value_142))
                                                value_144 = len(value_134.cells)
                                                value_134.capacity = value_143 if value_144 <= value_143 else max(value_144, max(1, value_143 * 2))
                                                if value_134.capacity != value_143:
                                                    value_134.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            value_145 = local_t2p_l335_a902c26e78_119
                                            value_146 = value_145 + 1.0
                                            local_t2p_l335_a902c26e78_119 = value_146
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                                    value_147 = local_t2p_l324_b4cf9a5979_4
                                    value_148 = local_t2p_l327_e6eb69a503_21
                                    if value_147 is None:
                                        raise PortableFault(1, None)
                                    value_149 = value_147.invoke(value_148)
                                value_119()
                            else:
                                pass
                            value_150 = local_t2p_l331_04a0b96ad3_43
                            if value_150 is None:
                                raise PortableFault(1, None)
                            value_151 = value_150._value if not value_150._state else value_150.get()
                            value_152 = (value_151._fields[2].get() if value_151._addressed & (1 << 2) else value_151._fields[2])
                            if value_152:
                                def value_153():
                                    nonlocal local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4, local_t2p_l325_70cef00322_5, local_t2p_l326_c078a6d1d4_6, local_t2p_l328_670452ffce_22, local_t2p_l329_66e44cccec_23, local_t2p_l330_a7a556d2e6_24, local_t2p_l332_2e8e5cea2c_47, local_t2p_l333_c4a0bbdee7_53
                                    local_t2p_l328_670452ffce_22 = True
                                value_153()
                            else:
                                pass
                        else:
                            value_154 = local_t2p_l325_70cef00322_5
                            if value_154 is None:
                                raise PortableFault(1, None)
                            value_155 = value_154._value if not value_154._state else value_154.get()
                            value_156 = (value_155._fields[1].get() if value_155._addressed & (1 << 1) else value_155._fields[1])
                            value_157 = value_156 == "characterData"
                            value_158 = value_157
                            if value_157:
                                value_159 = local_t2p_l331_04a0b96ad3_43
                                if value_159 is None:
                                    raise PortableFault(1, None)
                                value_160 = value_159._value if not value_159._state else value_159.get()
                                value_161 = (value_160._fields[4].get() if value_160._addressed & (1 << 4) else value_160._fields[4])
                                value_158 = value_161
                            if value_158:
                                def value_162():
                                    nonlocal local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4, local_t2p_l325_70cef00322_5, local_t2p_l326_c078a6d1d4_6, local_t2p_l328_670452ffce_22, local_t2p_l329_66e44cccec_23, local_t2p_l330_a7a556d2e6_24, local_t2p_l332_2e8e5cea2c_47, local_t2p_l333_c4a0bbdee7_53
                                    local_t2p_l328_670452ffce_22 = True
                                    value_163 = local_t2p_l329_66e44cccec_23
                                    value_164 = value_163
                                    if not value_163:
                                        value_165 = local_t2p_l331_04a0b96ad3_43
                                        if value_165 is None:
                                            raise PortableFault(1, None)
                                        value_166 = value_165._value if not value_165._state else value_165.get()
                                        value_167 = (value_166._fields[6].get() if value_166._addressed & (1 << 6) else value_166._fields[6])
                                        value_164 = value_167
                                    local_t2p_l329_66e44cccec_23 = value_164
                                value_162()
                            else:
                                def value_168():
                                    nonlocal local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4, local_t2p_l325_70cef00322_5, local_t2p_l326_c078a6d1d4_6, local_t2p_l328_670452ffce_22, local_t2p_l329_66e44cccec_23, local_t2p_l330_a7a556d2e6_24, local_t2p_l332_2e8e5cea2c_47, local_t2p_l333_c4a0bbdee7_53
                                    value_169 = local_t2p_l325_70cef00322_5
                                    if value_169 is None:
                                        raise PortableFault(1, None)
                                    value_170 = value_169._value if not value_169._state else value_169.get()
                                    value_171 = (value_170._fields[1].get() if value_170._addressed & (1 << 1) else value_170._fields[1])
                                    value_172 = value_171 == "attributes"
                                    value_173 = value_172
                                    if value_172:
                                        value_174 = local_t2p_l331_04a0b96ad3_43
                                        if value_174 is None:
                                            raise PortableFault(1, None)
                                        value_175 = value_174._value if not value_174._state else value_174.get()
                                        value_176 = (value_175._fields[3].get() if value_175._addressed & (1 << 3) else value_175._fields[3])
                                        value_173 = value_176
                                    if value_173:
                                        value_177 = local_t2p_l331_04a0b96ad3_43
                                        if value_177 is None:
                                            raise PortableFault(1, None)
                                        value_178 = value_177._value if not value_177._state else value_177.get()
                                        value_179 = (value_178._fields[7].get() if value_178._addressed & (1 << 7) else value_178._fields[7])
                                        value_180 = not (value_179)
                                        local_t2p_l336_38fbb941ca_180 = value_180
                                        local_t2p_l337_e2a8cb9c5b_181 = 0.0
                                        while True:
                                            value_183 = local_t2p_l337_e2a8cb9c5b_181
                                            value_184 = local_t2p_l331_04a0b96ad3_43
                                            if value_184 is None:
                                                raise PortableFault(1, None)
                                            value_185 = value_184._value if not value_184._state else value_184.get()
                                            value_186 = (value_185._fields[8].get() if value_185._addressed & (1 << 8) else value_185._fields[8])
                                            if value_186 is None:
                                                raise PortableFault(1, None)
                                            value_187 = value_186._value if not value_186._state else value_186.get()
                                            value_188 = len(value_187.cells)
                                            value_189 = int(value_188) & ((1 << 64) - 1)
                                            value_190 = float(value_189)
                                            value_191 = value_183 < value_190
                                            value_192 = value_191
                                            if not value_192:
                                                break
                                            try:
                                                value_193 = local_t2p_l331_04a0b96ad3_43
                                                if value_193 is None:
                                                    raise PortableFault(1, None)
                                                value_194 = value_193._value if not value_193._state else value_193.get()
                                                value_195 = (value_194._fields[8].get() if value_194._addressed & (1 << 8) else value_194._fields[8])
                                                if value_195 is None:
                                                    raise PortableFault(1, None)
                                                value_196 = value_195._value if not value_195._state else value_195.get()
                                                value_197 = local_t2p_l337_e2a8cb9c5b_181
                                                value_198 = value_197
                                                if math.isnan(value_198):
                                                    value_198 = 0
                                                elif math.isinf(value_198):
                                                    value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
                                                else:
                                                    value_198 = int(value_198)
                                                value_199 = int(value_198) & ((1 << 64) - 1)
                                                if value_199 < 0 or value_199 >= len(value_196.cells):
                                                    raise PortableFault(1, None)
                                                value_200 = value_196.cells[value_199]
                                                value_200 = value_200._value if not value_200._state else value_200.get()
                                                value_201 = local_t2p_l325_70cef00322_5
                                                if value_201 is None:
                                                    raise PortableFault(1, None)
                                                value_202 = value_201._value if not value_201._state else value_201.get()
                                                value_203 = (value_202._fields[2].get() if value_202._addressed & (1 << 2) else value_202._fields[2])
                                                value_204 = value_200 == value_203
                                                if value_204:
                                                    local_t2p_l336_38fbb941ca_180 = True
                                                else:
                                                    pass
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                value_205 = local_t2p_l337_e2a8cb9c5b_181
                                                value_206 = value_205 + 1.0
                                                local_t2p_l337_e2a8cb9c5b_181 = value_206
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                        value_207 = local_t2p_l336_38fbb941ca_180
                                        if value_207:
                                            local_t2p_l328_670452ffce_22 = True
                                            value_208 = local_t2p_l329_66e44cccec_23
                                            value_209 = value_208
                                            if not value_208:
                                                value_210 = local_t2p_l331_04a0b96ad3_43
                                                if value_210 is None:
                                                    raise PortableFault(1, None)
                                                value_211 = value_210._value if not value_210._state else value_210.get()
                                                value_212 = (value_211._fields[5].get() if value_211._addressed & (1 << 5) else value_211._fields[5])
                                                value_209 = value_212
                                            local_t2p_l329_66e44cccec_23 = value_209
                                        else:
                                            pass
                                    else:
                                        pass
                                value_168()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_213 = local_t2p_l330_a7a556d2e6_24
                        value_214 = value_213 + 1.0
                        local_t2p_l330_a7a556d2e6_24 = value_214
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_215 = local_t2p_l328_670452ffce_22
                value_216 = not (value_215)
                if value_216:
                    raise _Continue()
                else:
                    pass
                value_217 = local_t2p_l321_fbd27d887b_1
                value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                value_219 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_217, value_218, True)
                value_220 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_219, True)
                local_t2p_l338_73e917c1d2_220 = value_220
                value_222 = local_t2p_l325_70cef00322_5
                value_223 = local_t2p_l320_011cf9de93_0
                value_224 = local_t2p_l325_70cef00322_5
                if value_224 is None:
                    raise PortableFault(1, None)
                value_225 = value_224._value if not value_224._state else value_224.get()
                value_226 = (value_225._fields[4].get() if value_225._addressed & (1 << 4) else value_225._fields[4])
                value_227 = unit_8be3088411c7.fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42(state, value_223, value_226, True)
                value_228 = local_t2p_l320_011cf9de93_0
                value_229 = local_t2p_l325_70cef00322_5
                if value_229 is None:
                    raise PortableFault(1, None)
                value_230 = value_229._value if not value_229._state else value_229.get()
                value_231 = (value_230._fields[5].get() if value_230._addressed & (1 << 5) else value_230._fields[5])
                value_232 = unit_8be3088411c7.fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42(state, value_228, value_231, True)
                value_233 = local_t2p_l329_66e44cccec_23
                if value_233:
                    value_235 = local_t2p_l325_70cef00322_5
                    if value_235 is None:
                        raise PortableFault(1, None)
                    value_236 = value_235._value if not value_235._state else value_235.get()
                    value_237 = (value_236._fields[3].get() if value_236._addressed & (1 << 3) else value_236._fields[3])
                    value_234 = value_237
                else:
                    value_238 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                    value_234 = value_238
                value_239 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_RecordD_919191f4a4(value_222, value_227, value_232, value_234)
                local_t2p_l339_697156627f_239 = _Cell(value_239)
                value_241 = local_t2p_l339_697156627f_239
                value_242 = value_241
                value_243 = _Cell(value_242)
                value_244 = _Vector([value_243], 1)
                local_t2p_l340_8671252379_244 = _Cell(value_244)
                value_246 = local_t2p_l340_8671252379_244
                value_247 = value_246
                local_t2p_l341_e05c5baa67_247 = value_247
                value_249 = local_t2p_l338_73e917c1d2_220
                value_250 = value_249.tag
                value_251 = value_250 == 7
                if value_251:
                    value_252 = None
                    try:
                        value_254 = local_t2p_l338_73e917c1d2_220
                        if value_254.tag != 7:
                            raise PortableFault(1, None)
                        value_255 = (value_254._payload[0] if type(value_254._payload) is tuple else value_254._payload[0].get())
                        if value_255 is None:
                            raise PortableFault(1, None)
                        value_256 = value_255._value if not value_255._state else value_255.get()
                        value_253 = value_256
                    except PortableFault as value_257:
                        value_252 = value_257
                        value_253 = None
                    if value_252 is not None:
                        raise value_252
                    value_253._cell(10).value = True
                    value_258 = local_t2p_l323_ed570822ba_3
                    value_259 = local_t2p_l338_73e917c1d2_220
                    if value_259.tag != 7:
                        raise PortableFault(1, None)
                    value_260 = (value_259._payload[0] if type(value_259._payload) is tuple else value_259._payload[0].get())
                    value_261 = local_t2p_l341_e05c5baa67_247
                    if not isinstance(value_258, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_258.check(state._heap, value_260, 1, "t2p: invalid weak-table handle")
                    value_258.set_entry(value_260, value_261)
                else:
                    pass
                value_262 = local_t2p_l327_e6eb69a503_21
                if value_262 is None:
                    raise PortableFault(1, None)
                value_263 = value_262._value if not value_262._state else value_262.get()
                value_264 = (value_263._fields[3].get() if value_263._addressed & (1 << 3) else value_263._fields[3])
                if value_264 is None:
                    raise PortableFault(1, None)
                value_265 = value_264._value if not value_264._state else value_264.get()
                value_266 = local_t2p_l338_73e917c1d2_220
                value_267 = value_265.capacity
                try:
                    value_265.cells.append(_Cell(value_266))
                    value_268 = len(value_265.cells)
                    value_265.capacity = value_267 if value_268 <= value_267 else max(value_268, max(1, value_267 * 2))
                    if value_265.capacity != value_267:
                        value_265.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_269 = local_t2p_l324_b4cf9a5979_4
                value_270 = local_t2p_l327_e6eb69a503_21
                if value_269 is None:
                    raise PortableFault(1, None)
                value_271 = value_269.invoke(value_270)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_272 = local_t2p_l326_c078a6d1d4_6
                value_273 = value_272 + 1.0
                local_t2p_l326_c078a6d1d4_6 = value_273
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c156fa252(state, local_t2p_l342_b343c6b969_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0c156fa252"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f97502e65 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f97502e65(state, local_t2p_l380_2a14d53fa9_0, local_t2p_l381_1f63369ed3_1, local_t2p_l382_eec980ca0d_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f97502e65"
    if not _by_value:
        local_t2p_l380_2a14d53fa9_0 = local_t2p_l380_2a14d53fa9_0._value if not local_t2p_l380_2a14d53fa9_0._state else local_t2p_l380_2a14d53fa9_0.get()
        local_t2p_l381_1f63369ed3_1 = local_t2p_l381_1f63369ed3_1._value if not local_t2p_l381_1f63369ed3_1._state else local_t2p_l381_1f63369ed3_1.get()
        local_t2p_l382_eec980ca0d_2 = local_t2p_l382_eec980ca0d_2._value if not local_t2p_l382_eec980ca0d_2._state else local_t2p_l382_eec980ca0d_2.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f97502e65, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f97502e65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_3f97502e65 = True
    try:
        local_t2p_l383_c3ad26a57c_3 = "Failed to construct 'ResizeObserver': "
        value_5 = local_t2p_l382_eec980ca0d_2
        value_6 = local_t2p_l383_c3ad26a57c_3
        value_7 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_5, 1.0, value_6, True)
        value_8 = local_t2p_l382_eec980ca0d_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        local_t2p_l384_0b8bfe78f7_9 = value_9
        value_11 = local_t2p_l384_0b8bfe78f7_9
        value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_11, True)
        value_13 = not (value_12)
        if value_13:
            value_14 = local_t2p_l383_c3ad26a57c_3
            value_15 = value_14 + "parameter 1 is not of type 'Function'."
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15, True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l381_1f63369ed3_1
        value_18 = value_17.tag
        value_19 = value_18 == 7
        if value_19:
            value_20 = local_t2p_l381_1f63369ed3_1
            value_21 = local_t2p_l384_0b8bfe78f7_9
            value_22 = _Vector([], 0)
            local_t2p_l385_56d5c46ce1_22 = _Cell(value_22)
            value_24 = local_t2p_l385_56d5c46ce1_22
            value_25 = value_24
            value_26 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_ResizeS_62a72cead4(value_20, value_21, value_25)
            local_t2p_l386_24bcf44e94_26 = _Cell(value_26)
            value_28 = local_t2p_l386_24bcf44e94_26
            value_29 = value_28
            value_30 = _Cell(value_29)
            value_31 = _Vector([value_30], 1)
            local_t2p_l387_4172b1a838_31 = _Cell(value_31)
            value_33 = local_t2p_l387_4172b1a838_31
            value_34 = value_33
            local_t2p_l388_6f31287587_34 = value_34
            value_36 = None
            try:
                value_38 = local_t2p_l381_1f63369ed3_1
                if value_38.tag != 7:
                    raise PortableFault(1, None)
                value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_37 = value_40
            except PortableFault as value_41:
                value_36 = value_41
                value_37 = None
            if value_36 is not None:
                raise value_36
            value_37._cell(10).value = True
            value_42 = local_t2p_l380_2a14d53fa9_0
            value_43 = local_t2p_l381_1f63369ed3_1
            if value_43.tag != 7:
                raise PortableFault(1, None)
            value_44 = (value_43._payload[0] if type(value_43._payload) is tuple else value_43._payload[0].get())
            value_45 = local_t2p_l388_6f31287587_34
            if not isinstance(value_42, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_42.check(state._heap, value_44, 1, "t2p: invalid weak-table handle")
            value_42.set_entry(value_44, value_45)
        else:
            pass
        value_46 = local_t2p_l381_1f63369ed3_1
        return value_46
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_560af734f5(state, local_t2p_l481_b96326ab50_0, local_t2p_l482_951451dd01_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_560af734f5"
    if not _by_value:
        local_t2p_l481_b96326ab50_0 = local_t2p_l481_b96326ab50_0._value if not local_t2p_l481_b96326ab50_0._state else local_t2p_l481_b96326ab50_0.get()
        local_t2p_l482_951451dd01_1 = local_t2p_l482_951451dd01_1._value if not local_t2p_l482_951451dd01_1._state else local_t2p_l482_951451dd01_1.get()
    try:
        value_3 = local_t2p_l482_951451dd01_1
        value_4 = value_3 < 4.0
        if value_4:
            value_5 = local_t2p_l481_b96326ab50_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = local_t2p_l482_951451dd01_1
            value_8 = value_7
            if math.isnan(value_8):
                value_8 = 0
            elif math.isinf(value_8):
                value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
            else:
                value_8 = int(value_8)
            value_9 = int(value_8) & ((1 << 64) - 1)
            if value_9 < 0 or value_9 >= len(value_6.cells):
                raise PortableFault(1, None)
            value_10 = value_6.cells[value_9]
            value_10 = value_10._value if not value_10._state else value_10.get()
            return value_10
        else:
            pass
        value_11 = local_t2p_l482_951451dd01_1
        value_12 = value_11 == 4.0
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l482_951451dd01_1
            value_15 = value_14 == 6.0
            value_13 = value_15
        local_t2p_l483_22f2ebc3d5_15 = value_13
        value_17 = local_t2p_l481_b96326ab50_0
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = local_t2p_l483_22f2ebc3d5_15
        if value_19:
            value_20 = 1.0
        else:
            value_20 = 0.0
        value_21 = value_20
        if math.isnan(value_21):
            value_21 = 0
        elif math.isinf(value_21):
            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
        else:
            value_21 = int(value_21)
        value_22 = int(value_21) & ((1 << 64) - 1)
        if value_22 < 0 or value_22 >= len(value_18.cells):
            raise PortableFault(1, None)
        value_23 = value_18.cells[value_22]
        value_23 = value_23._value if not value_23._state else value_23.get()
        local_t2p_l484_6f79ce13b2_23 = value_23
        value_25 = local_t2p_l481_b96326ab50_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = local_t2p_l483_22f2ebc3d5_15
        if value_27:
            value_28 = 3.0
        else:
            value_28 = 2.0
        value_29 = value_28
        if math.isnan(value_29):
            value_29 = 0
        elif math.isinf(value_29):
            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
        else:
            value_29 = int(value_29)
        value_30 = int(value_29) & ((1 << 64) - 1)
        if value_30 < 0 or value_30 >= len(value_26.cells):
            raise PortableFault(1, None)
        value_31 = value_26.cells[value_30]
        value_31 = value_31._value if not value_31._state else value_31.get()
        local_t2p_l485_5c45851d91_31 = value_31
        value_33 = local_t2p_l485_5c45851d91_31
        value_34 = local_t2p_l485_5c45851d91_31
        value_35 = value_33 != value_34
        if value_35:
            value_36 = local_t2p_l485_5c45851d91_31
            return value_36
        else:
            pass
        value_37 = local_t2p_l482_951451dd01_1
        value_38 = value_37 == 4.0
        value_39 = value_38
        if not value_38:
            value_40 = local_t2p_l482_951451dd01_1
            value_41 = value_40 == 7.0
            value_39 = value_41
        local_t2p_l486_cac44bebe9_41 = value_39
        value_43 = local_t2p_l486_cac44bebe9_41
        value_44 = local_t2p_l485_5c45851d91_31
        value_45 = value_44 < 0.0
        value_46 = value_43 == value_45
        if value_46:
            value_48 = local_t2p_l484_6f79ce13b2_23
            value_49 = local_t2p_l485_5c45851d91_31
            value_50 = value_48 + value_49
            value_47 = value_50
        else:
            value_51 = local_t2p_l484_6f79ce13b2_23
            value_47 = value_51
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8008eae983 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_8008eae983(state, local_t2p_l530_ba9203539e_0, local_t2p_l531_fc838e851f_1, local_t2p_l532_691e756ac2_2, local_t2p_l533_ecda6dd5e5_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_8008eae983"
    if not _by_value:
        local_t2p_l530_ba9203539e_0 = local_t2p_l530_ba9203539e_0._value if not local_t2p_l530_ba9203539e_0._state else local_t2p_l530_ba9203539e_0.get()
        local_t2p_l531_fc838e851f_1 = local_t2p_l531_fc838e851f_1._value if not local_t2p_l531_fc838e851f_1._state else local_t2p_l531_fc838e851f_1.get()
        local_t2p_l532_691e756ac2_2 = local_t2p_l532_691e756ac2_2._value if not local_t2p_l532_691e756ac2_2._state else local_t2p_l532_691e756ac2_2.get()
        local_t2p_l533_ecda6dd5e5_3 = local_t2p_l533_ecda6dd5e5_3._value if not local_t2p_l533_ecda6dd5e5_3._state else local_t2p_l533_ecda6dd5e5_3.get()
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8008eae983, unit_51fda80c043a, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8008eae983:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_8008eae983 = True
    try:
        value_5 = local_t2p_l530_ba9203539e_0
        value_6 = local_t2p_l532_691e756ac2_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6, True)
        local_t2p_l534_4bfc2a95c8_7 = value_7
        value_9 = None
        try:
            value_11 = local_t2p_l534_4bfc2a95c8_7
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        value_14 = local_t2p_l531_fc838e851f_1
        value_15 = value_14
        if math.isnan(value_15):
            value_15 = 0
        elif math.isinf(value_15):
            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
        else:
            value_15 = int(value_15)
        value_16 = int(value_15) & ((1 << 64) - 1)
        value_17 = local_t2p_l533_ecda6dd5e5_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_18, True)
        if value_9 is not None:
            raise value_9
        if value_16 < 0 or value_16 >= len(value_10.cells):
            raise PortableFault(1, None)
        value_10.cells[value_16].value = value_19
        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
