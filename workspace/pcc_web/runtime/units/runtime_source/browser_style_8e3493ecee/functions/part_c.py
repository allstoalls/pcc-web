# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, local_t2p_l29_4c5d1997b2_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
    _leaf_result = None
    value_2 = local_t2p_l29_4c5d1997b2_0
    value_3 = value_2 == 32.0
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l29_4c5d1997b2_0
        value_6 = value_5 == 9.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l29_4c5d1997b2_0
        value_9 = value_8 == 10.0
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l29_4c5d1997b2_0
        value_12 = value_11 == 12.0
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l29_4c5d1997b2_0
        value_15 = value_14 == 13.0
        value_13 = value_15
    _leaf_result = value_13
    return _leaf_result

_linked_fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978 = False
def fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2, local_t2p_l45_43479e4ff3_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
        local_t2p_l43_afdf41e8b9_1 = local_t2p_l43_afdf41e8b9_1._value if not local_t2p_l43_afdf41e8b9_1._state else local_t2p_l43_afdf41e8b9_1.get()
        local_t2p_l44_98e87f3811_2 = local_t2p_l44_98e87f3811_2._value if not local_t2p_l44_98e87f3811_2._state else local_t2p_l44_98e87f3811_2.get()
        local_t2p_l45_43479e4ff3_3 = local_t2p_l45_43479e4ff3_3._value if not local_t2p_l45_43479e4ff3_3._state else local_t2p_l45_43479e4ff3_3.get()
    global _linked_fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978, unit_1b75432f32d2, unit_42e4f92d4c43, unit_9c9d60352db0, unit_bac604d1f20d
    if not _linked_fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_8 as unit_bac604d1f20d
        _linked_fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978 = True
    try:
        value_5 = local_t2p_l43_afdf41e8b9_1
        value_6 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263(state, value_5, True)
        local_t2p_l46_1d7e83e9bb_6 = value_6
        value_8 = _Vector([], 0)
        local_t2p_l47_e24738c294_8 = _Cell(value_8)
        value_10 = local_t2p_l47_e24738c294_8
        value_11 = value_10
        local_t2p_l48_6e13c3f6c3_11 = value_11
        value_13 = local_t2p_l44_98e87f3811_2
        value_14 = value_13.encode('utf-16-le')
        def value_15(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_16 = value_15(value_14)
        local_t2p_l49_dfa465f779_16 = _Cell(value_16)
        value_18 = local_t2p_l49_dfa465f779_16
        value_19 = value_18
        local_t2p_l50_a93244f920_19 = value_19
        local_t2p_l51_495981ac44_20 = 0.0
        local_t2p_l52_4223434bf1_21 = 0.0
        while True:
            value_23 = local_t2p_l52_4223434bf1_21
            value_24 = local_t2p_l50_a93244f920_19
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = len(value_25.cells)
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = float(value_27)
            value_29 = value_23 <= value_28
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l52_4223434bf1_21
                value_32 = local_t2p_l50_a93244f920_19
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = len(value_33.cells)
                value_35 = int(value_34) & ((1 << 64) - 1)
                value_36 = float(value_35)
                value_37 = value_31 == value_36
                value_38 = value_37
                if not value_37:
                    value_39 = local_t2p_l50_a93244f920_19
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = local_t2p_l52_4223434bf1_21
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
                    value_45 = value_44 == 47.0
                    value_38 = value_45
                if value_38:
                    value_46 = local_t2p_l48_6e13c3f6c3_11
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = len(value_47.cells)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    value_50 = float(value_49)
                    value_51 = local_t2p_l46_1d7e83e9bb_6
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = len(value_52.cells)
                    value_54 = int(value_53) & ((1 << 64) - 1)
                    value_55 = float(value_54)
                    value_56 = value_50 >= value_55
                    if value_56:
                        return False
                    else:
                        pass
                    value_57 = local_t2p_l50_a93244f920_19
                    value_58 = local_t2p_l51_495981ac44_20
                    value_59 = local_t2p_l52_4223434bf1_21
                    value_60 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_57, value_58, value_59, True)
                    value_61 = unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3(state, value_60, True, True)
                    local_t2p_l53_5fc9cb59f5_61 = value_61
                    value_63 = local_t2p_l53_5fc9cb59f5_61
                    value_64 = value_63 == ""
                    if value_64:
                        return False
                    else:
                        pass
                    value_65 = local_t2p_l48_6e13c3f6c3_11
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_67 = local_t2p_l53_5fc9cb59f5_61
                    value_68 = value_66.capacity
                    try:
                        value_66.cells.append(_Cell(value_67))
                        value_69 = len(value_66.cells)
                        value_66.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                        if value_66.capacity != value_68:
                            value_66.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_70 = local_t2p_l52_4223434bf1_21
                    value_71 = value_70 + 1.0
                    local_t2p_l51_495981ac44_20 = value_71
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_72 = local_t2p_l52_4223434bf1_21
                value_73 = value_72 + 1.0
                local_t2p_l52_4223434bf1_21 = value_73
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l54_0591951947_73 = 0.0
        while True:
            value_75 = local_t2p_l54_0591951947_73
            value_76 = local_t2p_l46_1d7e83e9bb_6
            if value_76 is None:
                raise PortableFault(1, None)
            value_77 = value_76._value if not value_76._state else value_76.get()
            value_78 = len(value_77.cells)
            value_79 = int(value_78) & ((1 << 64) - 1)
            value_80 = float(value_79)
            value_81 = value_75 < value_80
            value_82 = value_81
            if not value_82:
                break
            try:
                value_83 = local_t2p_l42_cf6373f4d7_0
                value_84 = local_t2p_l46_1d7e83e9bb_6
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84._value if not value_84._state else value_84.get()
                value_86 = local_t2p_l54_0591951947_73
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
                value_90 = local_t2p_l54_0591951947_73
                value_91 = local_t2p_l48_6e13c3f6c3_11
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91._value if not value_91._state else value_91.get()
                value_93 = len(value_92.cells)
                value_94 = int(value_93) & ((1 << 64) - 1)
                value_95 = float(value_94)
                value_96 = value_90 < value_95
                if value_96:
                    value_98 = local_t2p_l48_6e13c3f6c3_11
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98._value if not value_98._state else value_98.get()
                    value_100 = local_t2p_l54_0591951947_73
                    value_101 = value_100
                    if math.isnan(value_101):
                        value_101 = 0
                    elif math.isinf(value_101):
                        value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                    else:
                        value_101 = int(value_101)
                    value_102 = int(value_101) & ((1 << 64) - 1)
                    if value_102 < 0 or value_102 >= len(value_99.cells):
                        raise PortableFault(1, None)
                    value_103 = value_99.cells[value_102]
                    value_103 = value_103._value if not value_103._state else value_103.get()
                    value_97 = value_103
                else:
                    value_97 = "auto"
                value_104 = local_t2p_l45_43479e4ff3_3
                value_105 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_put_7687____064277be36(state, value_83, value_89, value_97, value_104, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_106 = local_t2p_l54_0591951947_73
                value_107 = value_106 + 1.0
                local_t2p_l54_0591951947_73 = value_107
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5 = False
def fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
        local_t2p_l102_cfdbf1cea5_1 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
        local_t2p_l103_c6600a5705_2 = local_t2p_l103_c6600a5705_2._value if not local_t2p_l103_c6600a5705_2._state else local_t2p_l103_c6600a5705_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5, unit_6246d272c105, unit_9c9d60352db0, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5 = True
    try:
        value_4 = local_t2p_l103_c6600a5705_2
        value_5 = value_4.tag
        value_6 = value_5 == 1
        if value_6:
            value_7 = ""
        else:
            value_8 = local_t2p_l103_c6600a5705_2
            value_9 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_8, "Failed to set the 'cssText' property on 'CSSStyleDeclaration': ", True)
            value_7 = value_9
        local_t2p_l104_7e36effbcb_9 = value_7
        value_11 = None
        try:
            value_13 = local_t2p_l102_cfdbf1cea5_1
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_12 = value_14
        except PortableFault as value_15:
            value_11 = value_15
            value_12 = None
        value_16 = local_t2p_l104_7e36effbcb_9
        value_17 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36(state, value_16, True)
        if value_11 is not None:
            raise value_11
        value_12._cell(4).value = value_17
        value_18 = local_t2p_l101_11840e347f_0
        value_19 = local_t2p_l102_cfdbf1cea5_1
        value_20 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_publish_9586____05451b341a(state, value_18, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58(state, local_t2p_l568_4d938ee070_0, local_t2p_l569_e4066fede4_1, local_t2p_l570_031a6232cd_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58"
    if not _by_value:
        local_t2p_l568_4d938ee070_0 = local_t2p_l568_4d938ee070_0._value if not local_t2p_l568_4d938ee070_0._state else local_t2p_l568_4d938ee070_0.get()
        local_t2p_l569_e4066fede4_1 = local_t2p_l569_e4066fede4_1._value if not local_t2p_l569_e4066fede4_1._state else local_t2p_l569_e4066fede4_1.get()
        local_t2p_l570_031a6232cd_2 = local_t2p_l570_031a6232cd_2._value if not local_t2p_l570_031a6232cd_2._state else local_t2p_l570_031a6232cd_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58, unit_ec3a391ded23
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58 = True
    try:
        value_4 = local_t2p_l570_031a6232cd_2
        value_5 = local_t2p_l568_4d938ee070_0
        value_6 = local_t2p_l569_e4066fede4_1
        value_7 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5(state, value_4, value_5, value_6, True)
        return None
    except _Return as returned:
        return returned.value
