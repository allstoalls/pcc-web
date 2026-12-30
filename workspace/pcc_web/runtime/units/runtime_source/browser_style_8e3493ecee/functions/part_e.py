# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_style_ts_compoundValue_11_10f0dc5673(state, local_t2p_l120_83e9545801_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_compoundValue_11_10f0dc5673"
    if not _by_value:
        local_t2p_l120_83e9545801_0 = local_t2p_l120_83e9545801_0._value if not local_t2p_l120_83e9545801_0._state else local_t2p_l120_83e9545801_0.get()
    try:
        value_2 = local_t2p_l120_83e9545801_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l121_e79894b9e9_5 = _Cell(value_5)
        value_7 = local_t2p_l121_e79894b9e9_5
        value_8 = value_7
        local_t2p_l122_6062ad4e09_8 = value_8
        value_10 = local_t2p_l122_6062ad4e09_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 == 0.0
        if value_15:
            return False
        else:
            pass
        local_t2p_l123_b768544202_15 = 0.0
        local_t2p_l124_90f030d837_16 = 0.0
        local_t2p_l125_dfc203f750_17 = 0.0
        while True:
            value_19 = local_t2p_l125_dfc203f750_17
            value_20 = local_t2p_l122_6062ad4e09_8
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_19 < value_24
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = local_t2p_l122_6062ad4e09_8
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l125_dfc203f750_17
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                if value_31 < 0 or value_31 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_32 = value_28.cells[value_31]
                value_32 = value_32._value if not value_32._state else value_32.get()
                local_t2p_l126_a538c967b7_32 = value_32
                value_34 = local_t2p_l126_a538c967b7_32
                value_35 = value_34 == 0.0
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l126_a538c967b7_32
                    value_38 = value_37 == 59.0
                    value_36 = value_38
                value_39 = value_36
                if not value_36:
                    value_40 = local_t2p_l126_a538c967b7_32
                    value_41 = value_40 == 33.0
                    value_39 = value_41
                value_42 = value_39
                if not value_39:
                    value_43 = local_t2p_l126_a538c967b7_32
                    value_44 = value_43 == 123.0
                    value_42 = value_44
                value_45 = value_42
                if not value_42:
                    value_46 = local_t2p_l126_a538c967b7_32
                    value_47 = value_46 == 125.0
                    value_45 = value_47
                value_48 = value_45
                if not value_45:
                    value_49 = local_t2p_l126_a538c967b7_32
                    value_50 = value_49 == 92.0
                    value_48 = value_50
                if value_48:
                    return False
                else:
                    pass
                value_51 = local_t2p_l123_b768544202_15
                value_52 = value_51 != 0.0
                if value_52:
                    value_53 = local_t2p_l126_a538c967b7_32
                    value_54 = local_t2p_l123_b768544202_15
                    value_55 = value_53 == value_54
                    if value_55:
                        local_t2p_l123_b768544202_15 = 0.0
                    else:
                        value_56 = local_t2p_l126_a538c967b7_32
                        value_57 = value_56 == 10.0
                        value_58 = value_57
                        if not value_57:
                            value_59 = local_t2p_l126_a538c967b7_32
                            value_60 = value_59 == 13.0
                            value_58 = value_60
                        if value_58:
                            return False
                        else:
                            pass
                    raise _Continue()
                else:
                    pass
                value_61 = local_t2p_l126_a538c967b7_32
                value_62 = value_61 == 34.0
                value_63 = value_62
                if not value_62:
                    value_64 = local_t2p_l126_a538c967b7_32
                    value_65 = value_64 == 39.0
                    value_63 = value_65
                if value_63:
                    value_66 = local_t2p_l126_a538c967b7_32
                    local_t2p_l123_b768544202_15 = value_66
                else:
                    value_67 = local_t2p_l126_a538c967b7_32
                    value_68 = value_67 == 40.0
                    if value_68:
                        value_69 = local_t2p_l124_90f030d837_16
                        value_70 = value_69 + 1.0
                        local_t2p_l124_90f030d837_16 = value_70
                    else:
                        value_71 = local_t2p_l126_a538c967b7_32
                        value_72 = value_71 == 41.0
                        if value_72:
                            value_73 = local_t2p_l124_90f030d837_16
                            value_74 = value_73 == 0.0
                            if value_74:
                                return False
                            else:
                                pass
                            value_75 = local_t2p_l124_90f030d837_16
                            value_76 = value_75 - 1.0
                            local_t2p_l124_90f030d837_16 = value_76
                        else:
                            value_77 = local_t2p_l126_a538c967b7_32
                            value_78 = value_77 == 47.0
                            value_79 = value_78
                            if value_78:
                                value_80 = local_t2p_l125_dfc203f750_17
                                value_81 = value_80 + 1.0
                                value_82 = local_t2p_l122_6062ad4e09_8
                                if value_82 is None:
                                    raise PortableFault(1, None)
                                value_83 = value_82._value if not value_82._state else value_82.get()
                                value_84 = len(value_83.cells)
                                value_85 = int(value_84) & ((1 << 64) - 1)
                                value_86 = float(value_85)
                                value_87 = value_81 < value_86
                                value_79 = value_87
                            value_88 = value_79
                            if value_79:
                                value_89 = local_t2p_l122_6062ad4e09_8
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89._value if not value_89._state else value_89.get()
                                value_91 = local_t2p_l125_dfc203f750_17
                                value_92 = value_91 + 1.0
                                value_93 = value_92
                                if math.isnan(value_93):
                                    value_93 = 0
                                elif math.isinf(value_93):
                                    value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                else:
                                    value_93 = int(value_93)
                                value_94 = int(value_93) & ((1 << 64) - 1)
                                if value_94 < 0 or value_94 >= len(value_90.cells):
                                    raise PortableFault(1, None)
                                value_95 = value_90.cells[value_94]
                                value_95 = value_95._value if not value_95._state else value_95.get()
                                value_96 = value_95 == 42.0
                                value_88 = value_96
                            if value_88:
                                return False
                            else:
                                pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_97 = local_t2p_l125_dfc203f750_17
                value_98 = value_97 + 1.0
                local_t2p_l125_dfc203f750_17 = value_98
            except _Continue:
                continue
            except _Break:
                break
        value_99 = local_t2p_l123_b768544202_15
        value_100 = value_99 == 0.0
        value_101 = value_100
        if value_100:
            value_102 = local_t2p_l124_90f030d837_16
            value_103 = value_102 == 0.0
            value_101 = value_103
        return value_101
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99 = False
def fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99(state, local_t2p_l184_b59a86a168_0, local_t2p_l185_cf50a3ed13_1, local_t2p_l186_9ff616a9ae_2, local_t2p_l187_a8ac76b31e_3, local_t2p_l188_42f5e9db0d_4, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99"
    if not _by_value:
        local_t2p_l184_b59a86a168_0 = local_t2p_l184_b59a86a168_0._value if not local_t2p_l184_b59a86a168_0._state else local_t2p_l184_b59a86a168_0.get()
        local_t2p_l185_cf50a3ed13_1 = local_t2p_l185_cf50a3ed13_1._value if not local_t2p_l185_cf50a3ed13_1._state else local_t2p_l185_cf50a3ed13_1.get()
        local_t2p_l186_9ff616a9ae_2 = local_t2p_l186_9ff616a9ae_2._value if not local_t2p_l186_9ff616a9ae_2._state else local_t2p_l186_9ff616a9ae_2.get()
        local_t2p_l188_42f5e9db0d_4 = local_t2p_l188_42f5e9db0d_4._value if not local_t2p_l188_42f5e9db0d_4._state else local_t2p_l188_42f5e9db0d_4.get()
    global _linked_fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99, unit_42e4f92d4c43
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        _linked_fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99 = True
    try:
        local_t2p_l189_8a5c294126_5 = 0.0
        local_t2p_l190_f685e4f0ec_6 = 0.0
        value_8 = local_t2p_l187_a8ac76b31e_3._value if not local_t2p_l187_a8ac76b31e_3._state else local_t2p_l187_a8ac76b31e_3.get()
        local_t2p_l191_cb775d94fb_8 = value_8
        while True:
            value_10 = local_t2p_l191_cb775d94fb_8
            value_11 = local_t2p_l188_42f5e9db0d_4
            value_12 = value_10 <= value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l191_cb775d94fb_8
                value_15 = local_t2p_l188_42f5e9db0d_4
                value_16 = value_14 == value_15
                if value_16:
                    value_17 = 44.0
                else:
                    value_18 = local_t2p_l186_9ff616a9ae_2
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_20 = local_t2p_l191_cb775d94fb_8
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
                    value_17 = value_23
                local_t2p_l192_b4c235048b_23 = value_17
                value_25 = local_t2p_l192_b4c235048b_23
                value_26 = value_25 == 92.0
                if value_26:
                    value_27 = local_t2p_l191_cb775d94fb_8
                    value_28 = value_27 + 1.0
                    local_t2p_l191_cb775d94fb_8 = value_28
                    raise _Continue()
                else:
                    pass
                value_29 = local_t2p_l190_f685e4f0ec_6
                value_30 = value_29 != 0.0
                if value_30:
                    value_31 = local_t2p_l190_f685e4f0ec_6
                    value_32 = local_t2p_l192_b4c235048b_23
                    value_33 = value_31 == value_32
                    if value_33:
                        local_t2p_l190_f685e4f0ec_6 = 0.0
                    else:
                        pass
                    raise _Continue()
                else:
                    pass
                value_34 = local_t2p_l192_b4c235048b_23
                value_35 = value_34 == 34.0
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l192_b4c235048b_23
                    value_38 = value_37 == 39.0
                    value_36 = value_38
                if value_36:
                    value_39 = local_t2p_l192_b4c235048b_23
                    local_t2p_l190_f685e4f0ec_6 = value_39
                    raise _Continue()
                else:
                    pass
                value_40 = local_t2p_l192_b4c235048b_23
                value_41 = value_40 == 40.0
                value_42 = value_41
                if not value_41:
                    value_43 = local_t2p_l192_b4c235048b_23
                    value_44 = value_43 == 91.0
                    value_42 = value_44
                if value_42:
                    value_45 = local_t2p_l189_8a5c294126_5
                    value_46 = value_45 + 1.0
                    local_t2p_l189_8a5c294126_5 = value_46
                else:
                    pass
                value_47 = local_t2p_l192_b4c235048b_23
                value_48 = value_47 == 41.0
                value_49 = value_48
                if not value_48:
                    value_50 = local_t2p_l192_b4c235048b_23
                    value_51 = value_50 == 93.0
                    value_49 = value_51
                if value_49:
                    value_52 = local_t2p_l189_8a5c294126_5
                    value_53 = value_52 - 1.0
                    local_t2p_l189_8a5c294126_5 = value_53
                else:
                    pass
                value_54 = local_t2p_l189_8a5c294126_5
                value_55 = value_54 != 0.0
                value_56 = value_55
                if not value_55:
                    value_57 = local_t2p_l192_b4c235048b_23
                    value_58 = value_57 != 44.0
                    value_56 = value_58
                if value_56:
                    raise _Continue()
                else:
                    pass
                value_59 = local_t2p_l186_9ff616a9ae_2
                value_60 = local_t2p_l187_a8ac76b31e_3._value if not local_t2p_l187_a8ac76b31e_3._state else local_t2p_l187_a8ac76b31e_3.get()
                value_61 = local_t2p_l191_cb775d94fb_8
                value_62 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_59, value_60, value_61, True)
                local_t2p_l193_447a231ebb_62 = value_62
                value_64 = local_t2p_l193_447a231ebb_62
                value_65 = value_64 != ""
                value_66 = value_65
                if value_65:
                    value_67 = local_t2p_l184_b59a86a168_0
                    value_68 = local_t2p_l185_cf50a3ed13_1
                    value_69 = local_t2p_l193_447a231ebb_62
                    value_70 = fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, value_67, value_68, value_69, True)
                    value_71 = value_70 >= 0.0
                    value_66 = value_71
                if value_66:
                    return True
                else:
                    pass
                value_72 = local_t2p_l191_cb775d94fb_8
                value_73 = value_72 + 1.0
                local_t2p_l187_a8ac76b31e_3._value = value_73
                local_t2p_l187_a8ac76b31e_3._state = 0
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_74 = local_t2p_l191_cb775d94fb_8
                value_75 = value_74 + 1.0
                local_t2p_l191_cb775d94fb_8 = value_75
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c = False
def fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c"
    if not _by_value:
        local_t2p_l194_cfeac37c04_0 = local_t2p_l194_cfeac37c04_0._value if not local_t2p_l194_cfeac37c04_0._state else local_t2p_l194_cfeac37c04_0.get()
        local_t2p_l195_c327a541d6_1 = local_t2p_l195_c327a541d6_1._value if not local_t2p_l195_c327a541d6_1._state else local_t2p_l195_c327a541d6_1.get()
        local_t2p_l196_c7afb23433_2 = local_t2p_l196_c7afb23433_2._value if not local_t2p_l196_c7afb23433_2._state else local_t2p_l196_c7afb23433_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c, unit_3aedb8bf3be5, unit_42e4f92d4c43, unit_9c9d60352db0, unit_bc6bfd611a40, unit_ca9d0aa8d6b4
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c:
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        _linked_fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c = True
    try:
        value_4 = local_t2p_l194_cfeac37c04_0
        value_5 = local_t2p_l195_c327a541d6_1
        value_6 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_4, value_5, True)
        local_t2p_l197_205f8a75d2_6 = value_6
        value_8 = local_t2p_l196_c7afb23433_2
        value_9 = value_8.encode('utf-16-le')
        def value_10(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_11 = value_10(value_9)
        local_t2p_l198_da5bf2b888_11 = _Cell(value_11)
        value_13 = local_t2p_l198_da5bf2b888_11
        value_14 = value_13
        local_t2p_l199_7c77063e68_14 = value_14
        value_16 = local_t2p_l197_205f8a75d2_6
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
        value_19 = value_18 == ""
        if value_19:
            value_20 = -(1.0)
            return value_20
        else:
            pass
        value_21 = local_t2p_l199_7c77063e68_14
        value_22 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_surfaceRelation__fa5a47c0d6(state, value_21, True)
        local_t2p_l200_41909c15b8_22 = value_22
        value_24 = local_t2p_l200_41909c15b8_22
        value_25 = value_24 >= 0.0
        if value_25:
            value_26 = local_t2p_l199_7c77063e68_14
            value_27 = local_t2p_l200_41909c15b8_22
            value_28 = value_27 + 1.0
            value_29 = local_t2p_l199_7c77063e68_14
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_26, value_28, value_33, True)
            local_t2p_l201_6cec617665_34 = value_34
            value_36 = local_t2p_l201_6cec617665_34
            value_37 = value_36 == ""
            if value_37:
                value_38 = -(1.0)
                return value_38
            else:
                pass
            value_39 = local_t2p_l194_cfeac37c04_0
            value_40 = local_t2p_l195_c327a541d6_1
            value_41 = local_t2p_l201_6cec617665_34
            value_42 = fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, value_39, value_40, value_41, True)
            local_t2p_l202_29620d5fd4_42 = value_42
            value_44 = local_t2p_l202_29620d5fd4_42
            value_45 = value_44 < 0.0
            if value_45:
                value_46 = -(1.0)
                return value_46
            else:
                pass
            value_47 = local_t2p_l200_41909c15b8_22
            local_t2p_l203_4e0e49947a_47 = value_47
            while True:
                value_49 = local_t2p_l203_4e0e49947a_47
                value_50 = value_49 >= 0.0
                value_51 = value_50
                if value_50:
                    value_52 = local_t2p_l199_7c77063e68_14
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = local_t2p_l203_4e0e49947a_47
                    value_55 = value_54
                    if math.isnan(value_55):
                        value_55 = 0
                    elif math.isinf(value_55):
                        value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                    else:
                        value_55 = int(value_55)
                    value_56 = int(value_55) & ((1 << 64) - 1)
                    if value_56 < 0 or value_56 >= len(value_53.cells):
                        raise PortableFault(1, None)
                    value_57 = value_53.cells[value_56]
                    value_57 = value_57._value if not value_57._state else value_57.get()
                    value_58 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_57, True)
                    value_51 = value_58
                value_59 = value_51
                if not value_59:
                    break
                try:
                    value_60 = local_t2p_l203_4e0e49947a_47
                    value_61 = value_60 - 1.0
                    local_t2p_l203_4e0e49947a_47 = value_61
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
            value_62 = local_t2p_l203_4e0e49947a_47
            value_63 = value_62 < 0.0
            value_64 = value_63
            if not value_63:
                value_65 = local_t2p_l199_7c77063e68_14
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65._value if not value_65._state else value_65.get()
                value_67 = local_t2p_l203_4e0e49947a_47
                value_68 = value_67
                if math.isnan(value_68):
                    value_68 = 0
                elif math.isinf(value_68):
                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                else:
                    value_68 = int(value_68)
                value_69 = int(value_68) & ((1 << 64) - 1)
                if value_69 < 0 or value_69 >= len(value_66.cells):
                    raise PortableFault(1, None)
                value_70 = value_66.cells[value_69]
                value_70 = value_70._value if not value_70._state else value_70.get()
                value_71 = value_70 == 43.0
                value_64 = value_71
            value_72 = value_64
            if not value_64:
                value_73 = local_t2p_l199_7c77063e68_14
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73._value if not value_73._state else value_73.get()
                value_75 = local_t2p_l203_4e0e49947a_47
                value_76 = value_75
                if math.isnan(value_76):
                    value_76 = 0
                elif math.isinf(value_76):
                    value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                else:
                    value_76 = int(value_76)
                value_77 = int(value_76) & ((1 << 64) - 1)
                if value_77 < 0 or value_77 >= len(value_74.cells):
                    raise PortableFault(1, None)
                value_78 = value_74.cells[value_77]
                value_78 = value_78._value if not value_78._state else value_78.get()
                value_79 = value_78 == 126.0
                value_72 = value_79
            if value_72:
                value_80 = -(1.0)
                return value_80
            else:
                pass
            value_81 = local_t2p_l199_7c77063e68_14
            if value_81 is None:
                raise PortableFault(1, None)
            value_82 = value_81._value if not value_81._state else value_81.get()
            value_83 = local_t2p_l203_4e0e49947a_47
            value_84 = value_83
            if math.isnan(value_84):
                value_84 = 0
            elif math.isinf(value_84):
                value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
            else:
                value_84 = int(value_84)
            value_85 = int(value_84) & ((1 << 64) - 1)
            if value_85 < 0 or value_85 >= len(value_82.cells):
                raise PortableFault(1, None)
            value_86 = value_82.cells[value_85]
            value_86 = value_86._value if not value_86._state else value_86.get()
            value_87 = value_86 == 62.0
            local_t2p_l204_5d2babe075_87 = value_87
            value_89 = local_t2p_l199_7c77063e68_14
            value_90 = local_t2p_l204_5d2babe075_87
            if value_90:
                value_92 = local_t2p_l203_4e0e49947a_47
                value_91 = value_92
            else:
                value_93 = local_t2p_l203_4e0e49947a_47
                value_94 = value_93 + 1.0
                value_91 = value_94
            value_95 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_89, 0.0, value_91, True)
            local_t2p_l205_1523613f66_95 = value_95
            value_97 = local_t2p_l205_1523613f66_95
            value_98 = value_97 == ""
            if value_98:
                value_99 = -(1.0)
                return value_99
            else:
                pass
            value_100 = local_t2p_l197_205f8a75d2_6
            if value_100 is None:
                raise PortableFault(1, None)
            value_101 = value_100._value if not value_100._state else value_100.get()
            value_102 = (value_101._fields[5].get() if value_101._addressed & (1 << 5) else value_101._fields[5])
            local_t2p_l206_5d7f623191_102 = value_102
            while True:
                value_104 = local_t2p_l206_5d7f623191_102
                value_105 = value_104 > 0.0
                value_106 = value_105
                if not value_106:
                    break
                try:
                    value_107 = local_t2p_l194_cfeac37c04_0
                    value_108 = local_t2p_l206_5d7f623191_102
                    value_109 = local_t2p_l205_1523613f66_95
                    value_110 = fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, value_107, value_108, value_109, True)
                    local_t2p_l207_f203ca8f52_110 = value_110
                    value_112 = local_t2p_l207_f203ca8f52_110
                    value_113 = value_112 >= 0.0
                    if value_113:
                        value_114 = local_t2p_l207_f203ca8f52_110
                        value_115 = local_t2p_l202_29620d5fd4_42
                        value_116 = value_114 + value_115
                        return value_116
                    else:
                        pass
                    value_117 = local_t2p_l204_5d2babe075_87
                    if value_117:
                        value_118 = -(1.0)
                        return value_118
                    else:
                        pass
                    value_119 = local_t2p_l194_cfeac37c04_0
                    value_120 = local_t2p_l206_5d7f623191_102
                    value_121 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_119, value_120, True)
                    if value_121 is None:
                        raise PortableFault(1, None)
                    value_122 = value_121._value if not value_121._state else value_121.get()
                    value_123 = (value_122._fields[5].get() if value_122._addressed & (1 << 5) else value_122._fields[5])
                    local_t2p_l206_5d7f623191_102 = value_123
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
            value_124 = -(1.0)
            return value_124
        else:
            pass
        local_t2p_l208_22c452a454_124 = 0.0
        local_t2p_l209_724b6680cc_125 = 0.0
        local_t2p_l210_0f00f135c2_126 = 0.0
        while True:
            value_128 = local_t2p_l210_0f00f135c2_126
            value_129 = local_t2p_l199_7c77063e68_14
            if value_129 is None:
                raise PortableFault(1, None)
            value_130 = value_129._value if not value_129._state else value_129.get()
            value_131 = len(value_130.cells)
            value_132 = int(value_131) & ((1 << 64) - 1)
            value_133 = float(value_132)
            value_134 = value_128 < value_133
            value_135 = value_134
            if value_134:
                value_136 = local_t2p_l199_7c77063e68_14
                if value_136 is None:
                    raise PortableFault(1, None)
                value_137 = value_136._value if not value_136._state else value_136.get()
                value_138 = local_t2p_l210_0f00f135c2_126
                value_139 = value_138
                if math.isnan(value_139):
                    value_139 = 0
                elif math.isinf(value_139):
                    value_139 = ((1 << 64) - 1) if value_139 > 0 else 0
                else:
                    value_139 = int(value_139)
                value_140 = int(value_139) & ((1 << 64) - 1)
                if value_140 < 0 or value_140 >= len(value_137.cells):
                    raise PortableFault(1, None)
                value_141 = value_137.cells[value_140]
                value_141 = value_141._value if not value_141._state else value_141.get()
                value_142 = value_141 != 91.0
                value_135 = value_142
            value_143 = value_135
            if value_135:
                value_144 = local_t2p_l199_7c77063e68_14
                if value_144 is None:
                    raise PortableFault(1, None)
                value_145 = value_144._value if not value_144._state else value_144.get()
                value_146 = local_t2p_l210_0f00f135c2_126
                value_147 = value_146
                if math.isnan(value_147):
                    value_147 = 0
                elif math.isinf(value_147):
                    value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                else:
                    value_147 = int(value_147)
                value_148 = int(value_147) & ((1 << 64) - 1)
                if value_148 < 0 or value_148 >= len(value_145.cells):
                    raise PortableFault(1, None)
                value_149 = value_145.cells[value_148]
                value_149 = value_149._value if not value_149._state else value_149.get()
                value_150 = value_149 != 46.0
                value_143 = value_150
            value_151 = value_143
            if value_143:
                value_152 = local_t2p_l199_7c77063e68_14
                if value_152 is None:
                    raise PortableFault(1, None)
                value_153 = value_152._value if not value_152._state else value_152.get()
                value_154 = local_t2p_l210_0f00f135c2_126
                value_155 = value_154
                if math.isnan(value_155):
                    value_155 = 0
                elif math.isinf(value_155):
                    value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                else:
                    value_155 = int(value_155)
                value_156 = int(value_155) & ((1 << 64) - 1)
                if value_156 < 0 or value_156 >= len(value_153.cells):
                    raise PortableFault(1, None)
                value_157 = value_153.cells[value_156]
                value_157 = value_157._value if not value_157._state else value_157.get()
                value_158 = value_157 != 35.0
                value_151 = value_158
            value_159 = value_151
            if value_151:
                value_160 = local_t2p_l199_7c77063e68_14
                if value_160 is None:
                    raise PortableFault(1, None)
                value_161 = value_160._value if not value_160._state else value_160.get()
                value_162 = local_t2p_l210_0f00f135c2_126
                value_163 = value_162
                if math.isnan(value_163):
                    value_163 = 0
                elif math.isinf(value_163):
                    value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                else:
                    value_163 = int(value_163)
                value_164 = int(value_163) & ((1 << 64) - 1)
                if value_164 < 0 or value_164 >= len(value_161.cells):
                    raise PortableFault(1, None)
                value_165 = value_161.cells[value_164]
                value_165 = value_165._value if not value_165._state else value_165.get()
                value_166 = value_165 != 58.0
                value_159 = value_166
            value_167 = value_159
            if not value_167:
                break
            try:
                value_168 = local_t2p_l210_0f00f135c2_126
                value_169 = value_168 + 1.0
                local_t2p_l210_0f00f135c2_126 = value_169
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
        value_170 = local_t2p_l199_7c77063e68_14
        if value_170 is None:
            raise PortableFault(1, None)
        value_171 = value_170._value if not value_170._state else value_170.get()
        value_172 = local_t2p_l208_22c452a454_124
        value_173 = value_172
        if math.isnan(value_173):
            value_173 = 0
        elif math.isinf(value_173):
            value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
        else:
            value_173 = int(value_173)
        value_174 = int(value_173) & ((1 << 64) - 1)
        value_175 = local_t2p_l210_0f00f135c2_126
        value_176 = value_175
        if math.isnan(value_176):
            value_176 = 0
        elif math.isinf(value_176):
            value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
        else:
            value_176 = int(value_176)
        value_177 = int(value_176) & ((1 << 64) - 1)
        if value_174 < 0 or value_177 < value_174 or value_177 > len(value_171.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_178 = bytearray()
        for value_179 in range(value_174, value_177):
            value_180 = value_171.cells[value_179]
            value_180 = value_180._value if not value_180._state else value_180.get()
            if not (0 <= value_180 <= 65535) or int(value_180) != value_180:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_181 = int(value_180)
            value_178.append(value_181 & 255)
            value_178.append(value_181 >> 8)
        try:
            value_182 = value_178.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        local_t2p_l211_804722c2e7_182 = value_182
        value_184 = local_t2p_l211_804722c2e7_182
        value_185 = local_t2p_l197_205f8a75d2_6
        if value_185 is None:
            raise PortableFault(1, None)
        value_186 = value_185._value if not value_185._state else value_185.get()
        value_187 = (value_186._fields[2].get() if value_186._addressed & (1 << 2) else value_186._fields[2])
        value_188 = value_184 == value_187
        if value_188:
            value_189 = local_t2p_l209_724b6680cc_125
            value_190 = value_189 + 1.0
            local_t2p_l209_724b6680cc_125 = value_190
        else:
            value_191 = local_t2p_l211_804722c2e7_182
            value_192 = value_191 != "*"
            value_193 = value_192
            if value_192:
                value_194 = local_t2p_l211_804722c2e7_182
                value_195 = value_194 != ""
                value_193 = value_195
            if value_193:
                value_196 = -(1.0)
                return value_196
            else:
                pass
        while True:
            value_197 = local_t2p_l210_0f00f135c2_126
            value_198 = local_t2p_l199_7c77063e68_14
            if value_198 is None:
                raise PortableFault(1, None)
            value_199 = value_198._value if not value_198._state else value_198.get()
            value_200 = len(value_199.cells)
            value_201 = int(value_200) & ((1 << 64) - 1)
            value_202 = float(value_201)
            value_203 = value_197 < value_202
            value_204 = value_203
            if not value_204:
                break
            try:
                value_205 = local_t2p_l199_7c77063e68_14
                if value_205 is None:
                    raise PortableFault(1, None)
                value_206 = value_205._value if not value_205._state else value_205.get()
                value_207 = local_t2p_l210_0f00f135c2_126
                value_208 = value_207
                if math.isnan(value_208):
                    value_208 = 0
                elif math.isinf(value_208):
                    value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
                else:
                    value_208 = int(value_208)
                value_209 = int(value_208) & ((1 << 64) - 1)
                if value_209 < 0 or value_209 >= len(value_206.cells):
                    raise PortableFault(1, None)
                value_210 = value_206.cells[value_209]
                value_210 = value_210._value if not value_210._state else value_210.get()
                value_211 = value_210 == 58.0
                if value_211:
                    value_212 = local_t2p_l210_0f00f135c2_126
                    local_t2p_l208_22c452a454_124 = value_212
                    value_213 = local_t2p_l210_0f00f135c2_126
                    value_214 = value_213 + 1.0
                    local_t2p_l210_0f00f135c2_126 = value_214
                    while True:
                        value_215 = local_t2p_l210_0f00f135c2_126
                        value_216 = local_t2p_l199_7c77063e68_14
                        if value_216 is None:
                            raise PortableFault(1, None)
                        value_217 = value_216._value if not value_216._state else value_216.get()
                        value_218 = len(value_217.cells)
                        value_219 = int(value_218) & ((1 << 64) - 1)
                        value_220 = float(value_219)
                        value_221 = value_215 < value_220
                        value_222 = value_221
                        if value_221:
                            value_223 = local_t2p_l199_7c77063e68_14
                            if value_223 is None:
                                raise PortableFault(1, None)
                            value_224 = value_223._value if not value_223._state else value_223.get()
                            value_225 = local_t2p_l210_0f00f135c2_126
                            value_226 = value_225
                            if math.isnan(value_226):
                                value_226 = 0
                            elif math.isinf(value_226):
                                value_226 = ((1 << 64) - 1) if value_226 > 0 else 0
                            else:
                                value_226 = int(value_226)
                            value_227 = int(value_226) & ((1 << 64) - 1)
                            if value_227 < 0 or value_227 >= len(value_224.cells):
                                raise PortableFault(1, None)
                            value_228 = value_224.cells[value_227]
                            value_228 = value_228._value if not value_228._state else value_228.get()
                            value_229 = value_228 != 40.0
                            value_222 = value_229
                        value_230 = value_222
                        if value_222:
                            value_231 = local_t2p_l199_7c77063e68_14
                            if value_231 is None:
                                raise PortableFault(1, None)
                            value_232 = value_231._value if not value_231._state else value_231.get()
                            value_233 = local_t2p_l210_0f00f135c2_126
                            value_234 = value_233
                            if math.isnan(value_234):
                                value_234 = 0
                            elif math.isinf(value_234):
                                value_234 = ((1 << 64) - 1) if value_234 > 0 else 0
                            else:
                                value_234 = int(value_234)
                            value_235 = int(value_234) & ((1 << 64) - 1)
                            if value_235 < 0 or value_235 >= len(value_232.cells):
                                raise PortableFault(1, None)
                            value_236 = value_232.cells[value_235]
                            value_236 = value_236._value if not value_236._state else value_236.get()
                            value_237 = value_236 != 91.0
                            value_230 = value_237
                        value_238 = value_230
                        if value_230:
                            value_239 = local_t2p_l199_7c77063e68_14
                            if value_239 is None:
                                raise PortableFault(1, None)
                            value_240 = value_239._value if not value_239._state else value_239.get()
                            value_241 = local_t2p_l210_0f00f135c2_126
                            value_242 = value_241
                            if math.isnan(value_242):
                                value_242 = 0
                            elif math.isinf(value_242):
                                value_242 = ((1 << 64) - 1) if value_242 > 0 else 0
                            else:
                                value_242 = int(value_242)
                            value_243 = int(value_242) & ((1 << 64) - 1)
                            if value_243 < 0 or value_243 >= len(value_240.cells):
                                raise PortableFault(1, None)
                            value_244 = value_240.cells[value_243]
                            value_244 = value_244._value if not value_244._state else value_244.get()
                            value_245 = value_244 != 46.0
                            value_238 = value_245
                        value_246 = value_238
                        if value_238:
                            value_247 = local_t2p_l199_7c77063e68_14
                            if value_247 is None:
                                raise PortableFault(1, None)
                            value_248 = value_247._value if not value_247._state else value_247.get()
                            value_249 = local_t2p_l210_0f00f135c2_126
                            value_250 = value_249
                            if math.isnan(value_250):
                                value_250 = 0
                            elif math.isinf(value_250):
                                value_250 = ((1 << 64) - 1) if value_250 > 0 else 0
                            else:
                                value_250 = int(value_250)
                            value_251 = int(value_250) & ((1 << 64) - 1)
                            if value_251 < 0 or value_251 >= len(value_248.cells):
                                raise PortableFault(1, None)
                            value_252 = value_248.cells[value_251]
                            value_252 = value_252._value if not value_252._state else value_252.get()
                            value_253 = value_252 != 35.0
                            value_246 = value_253
                        value_254 = value_246
                        if value_246:
                            value_255 = local_t2p_l199_7c77063e68_14
                            if value_255 is None:
                                raise PortableFault(1, None)
                            value_256 = value_255._value if not value_255._state else value_255.get()
                            value_257 = local_t2p_l210_0f00f135c2_126
                            value_258 = value_257
                            if math.isnan(value_258):
                                value_258 = 0
                            elif math.isinf(value_258):
                                value_258 = ((1 << 64) - 1) if value_258 > 0 else 0
                            else:
                                value_258 = int(value_258)
                            value_259 = int(value_258) & ((1 << 64) - 1)
                            if value_259 < 0 or value_259 >= len(value_256.cells):
                                raise PortableFault(1, None)
                            value_260 = value_256.cells[value_259]
                            value_260 = value_260._value if not value_260._state else value_260.get()
                            value_261 = value_260 != 58.0
                            value_254 = value_261
                        value_262 = value_254
                        if not value_262:
                            break
                        try:
                            value_263 = local_t2p_l210_0f00f135c2_126
                            value_264 = value_263 + 1.0
                            local_t2p_l210_0f00f135c2_126 = value_264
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
                    value_265 = local_t2p_l199_7c77063e68_14
                    if value_265 is None:
                        raise PortableFault(1, None)
                    value_266 = value_265._value if not value_265._state else value_265.get()
                    value_267 = local_t2p_l208_22c452a454_124
                    value_268 = value_267
                    if math.isnan(value_268):
                        value_268 = 0
                    elif math.isinf(value_268):
                        value_268 = ((1 << 64) - 1) if value_268 > 0 else 0
                    else:
                        value_268 = int(value_268)
                    value_269 = int(value_268) & ((1 << 64) - 1)
                    value_270 = local_t2p_l210_0f00f135c2_126
                    value_271 = value_270
                    if math.isnan(value_271):
                        value_271 = 0
                    elif math.isinf(value_271):
                        value_271 = ((1 << 64) - 1) if value_271 > 0 else 0
                    else:
                        value_271 = int(value_271)
                    value_272 = int(value_271) & ((1 << 64) - 1)
                    if value_269 < 0 or value_272 < value_269 or value_272 > len(value_266.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_273 = bytearray()
                    for value_274 in range(value_269, value_272):
                        value_275 = value_266.cells[value_274]
                        value_275 = value_275._value if not value_275._state else value_275.get()
                        if not (0 <= value_275 <= 65535) or int(value_275) != value_275:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_276 = int(value_275)
                        value_273.append(value_276 & 255)
                        value_273.append(value_276 >> 8)
                    try:
                        value_277 = value_273.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    local_t2p_l212_c44a312e45_277 = value_277
                    value_279 = local_t2p_l212_c44a312e45_277
                    value_280 = value_279 == ":root"
                    value_281 = value_280
                    if not value_280:
                        value_282 = local_t2p_l212_c44a312e45_277
                        value_283 = value_282 == ":scope"
                        value_281 = value_283
                    if value_281:
                        value_284 = local_t2p_l197_205f8a75d2_6
                        if value_284 is None:
                            raise PortableFault(1, None)
                        value_285 = value_284._value if not value_284._state else value_284.get()
                        value_286 = (value_285._fields[5].get() if value_285._addressed & (1 << 5) else value_285._fields[5])
                        value_287 = value_286 != 0.0
                        if value_287:
                            value_288 = -(1.0)
                            return value_288
                        else:
                            pass
                        value_289 = local_t2p_l209_724b6680cc_125
                        value_290 = value_289 + 1024.0
                        local_t2p_l209_724b6680cc_125 = value_290
                        raise _Continue()
                    else:
                        pass
                    value_291 = local_t2p_l212_c44a312e45_277
                    value_292 = value_291 == ":disabled"
                    value_293 = value_292
                    if not value_292:
                        value_294 = local_t2p_l212_c44a312e45_277
                        value_295 = value_294 == ":enabled"
                        value_293 = value_295
                    if value_293:
                        value_296 = local_t2p_l194_cfeac37c04_0
                        value_297 = local_t2p_l195_c327a541d6_1
                        value_298 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssControlState__9565962207(state, value_296, value_297, True)
                        value_299 = local_t2p_l212_c44a312e45_277
                        value_300 = value_299 == ":disabled"
                        if value_300:
                            value_301 = 1.0
                        else:
                            value_301 = 0.0
                        value_302 = value_298 != value_301
                        if value_302:
                            value_303 = -(1.0)
                            return value_303
                        else:
                            pass
                        value_304 = local_t2p_l209_724b6680cc_125
                        value_305 = value_304 + 1024.0
                        local_t2p_l209_724b6680cc_125 = value_305
                        raise _Continue()
                    else:
                        pass
                    value_306 = local_t2p_l212_c44a312e45_277
                    value_307 = value_306 == ":empty"
                    if value_307:
                        local_t2p_l213_82c75efeee_307 = 0.0
                        while True:
                            value_309 = local_t2p_l213_82c75efeee_307
                            value_310 = local_t2p_l197_205f8a75d2_6
                            if value_310 is None:
                                raise PortableFault(1, None)
                            value_311 = value_310._value if not value_310._state else value_310.get()
                            value_312 = (value_311._fields[6].get() if value_311._addressed & (1 << 6) else value_311._fields[6])
                            if value_312 is None:
                                raise PortableFault(1, None)
                            value_313 = value_312._value if not value_312._state else value_312.get()
                            value_314 = len(value_313.cells)
                            value_315 = int(value_314) & ((1 << 64) - 1)
                            value_316 = float(value_315)
                            value_317 = value_309 < value_316
                            value_318 = value_317
                            if not value_318:
                                break
                            try:
                                value_319 = local_t2p_l194_cfeac37c04_0
                                value_320 = local_t2p_l197_205f8a75d2_6
                                if value_320 is None:
                                    raise PortableFault(1, None)
                                value_321 = value_320._value if not value_320._state else value_320.get()
                                value_322 = (value_321._fields[6].get() if value_321._addressed & (1 << 6) else value_321._fields[6])
                                if value_322 is None:
                                    raise PortableFault(1, None)
                                value_323 = value_322._value if not value_322._state else value_322.get()
                                value_324 = local_t2p_l213_82c75efeee_307
                                value_325 = value_324
                                if math.isnan(value_325):
                                    value_325 = 0
                                elif math.isinf(value_325):
                                    value_325 = ((1 << 64) - 1) if value_325 > 0 else 0
                                else:
                                    value_325 = int(value_325)
                                value_326 = int(value_325) & ((1 << 64) - 1)
                                if value_326 < 0 or value_326 >= len(value_323.cells):
                                    raise PortableFault(1, None)
                                value_327 = value_323.cells[value_326]
                                value_327 = value_327._value if not value_327._state else value_327.get()
                                value_328 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_319, value_327, True)
                                local_t2p_l214_0cab2ba1c0_328 = value_328
                                value_330 = local_t2p_l214_0cab2ba1c0_328
                                if value_330 is None:
                                    raise PortableFault(1, None)
                                value_331 = value_330._value if not value_330._state else value_330.get()
                                value_332 = (value_331._fields[2].get() if value_331._addressed & (1 << 2) else value_331._fields[2])
                                value_333 = value_332 != ""
                                value_334 = value_333
                                if not value_333:
                                    value_335 = local_t2p_l214_0cab2ba1c0_328
                                    if value_335 is None:
                                        raise PortableFault(1, None)
                                    value_336 = value_335._value if not value_335._state else value_335.get()
                                    value_337 = (value_336._fields[1].get() if value_336._addressed & (1 << 1) else value_336._fields[1])
                                    value_338 = value_337 == "#text"
                                    value_339 = value_338
                                    if value_338:
                                        value_340 = local_t2p_l214_0cab2ba1c0_328
                                        if value_340 is None:
                                            raise PortableFault(1, None)
                                        value_341 = value_340._value if not value_340._state else value_340.get()
                                        value_342 = (value_341._fields[4].get() if value_341._addressed & (1 << 4) else value_341._fields[4])
                                        value_343 = value_342 != ""
                                        value_339 = value_343
                                    value_334 = value_339
                                if value_334:
                                    def value_344():
                                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l200_41909c15b8_22, local_t2p_l208_22c452a454_124, local_t2p_l209_724b6680cc_125, local_t2p_l210_0f00f135c2_126, local_t2p_l211_804722c2e7_182, local_t2p_l212_c44a312e45_277, local_t2p_l213_82c75efeee_307
                                        value_345 = -(1.0)
                                        return (value_345,)
                                    _forwarded = value_344()
                                    if _forwarded is not None:
                                        return _forwarded[0]
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_346 = local_t2p_l213_82c75efeee_307
                                value_347 = value_346 + 1.0
                                local_t2p_l213_82c75efeee_307 = value_347
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_348 = local_t2p_l209_724b6680cc_125
                        value_349 = value_348 + 1024.0
                        local_t2p_l209_724b6680cc_125 = value_349
                        raise _Continue()
                    else:
                        pass
                    value_350 = local_t2p_l212_c44a312e45_277
                    value_351 = value_350 != ":where"
                    value_352 = value_351
                    if not value_351:
                        value_353 = local_t2p_l210_0f00f135c2_126
                        value_354 = local_t2p_l199_7c77063e68_14
                        if value_354 is None:
                            raise PortableFault(1, None)
                        value_355 = value_354._value if not value_354._state else value_354.get()
                        value_356 = len(value_355.cells)
                        value_357 = int(value_356) & ((1 << 64) - 1)
                        value_358 = float(value_357)
                        value_359 = value_353 == value_358
                        value_352 = value_359
                    value_360 = value_352
                    if not value_352:
                        value_361 = local_t2p_l199_7c77063e68_14
                        if value_361 is None:
                            raise PortableFault(1, None)
                        value_362 = value_361._value if not value_361._state else value_361.get()
                        value_363 = local_t2p_l210_0f00f135c2_126
                        value_364 = value_363
                        if math.isnan(value_364):
                            value_364 = 0
                        elif math.isinf(value_364):
                            value_364 = ((1 << 64) - 1) if value_364 > 0 else 0
                        else:
                            value_364 = int(value_364)
                        value_365 = int(value_364) & ((1 << 64) - 1)
                        if value_365 < 0 or value_365 >= len(value_362.cells):
                            raise PortableFault(1, None)
                        value_366 = value_362.cells[value_365]
                        value_366 = value_366._value if not value_366._state else value_366.get()
                        value_367 = value_366 != 40.0
                        value_360 = value_367
                    if value_360:
                        value_368 = -(1.0)
                        return value_368
                    else:
                        pass
                    value_369 = local_t2p_l210_0f00f135c2_126
                    value_370 = value_369 + 1.0
                    local_t2p_l210_0f00f135c2_126 = value_370
                    value_371 = local_t2p_l210_0f00f135c2_126
                    local_t2p_l208_22c452a454_124 = value_371
                    local_t2p_l215_d22d0faa12_371 = 1.0
                    local_t2p_l216_8c17a7d239_372 = 0.0
                    while True:
                        value_374 = local_t2p_l210_0f00f135c2_126
                        value_375 = local_t2p_l199_7c77063e68_14
                        if value_375 is None:
                            raise PortableFault(1, None)
                        value_376 = value_375._value if not value_375._state else value_375.get()
                        value_377 = len(value_376.cells)
                        value_378 = int(value_377) & ((1 << 64) - 1)
                        value_379 = float(value_378)
                        value_380 = value_374 < value_379
                        value_381 = value_380
                        if not value_381:
                            break
                        try:
                            value_382 = local_t2p_l199_7c77063e68_14
                            if value_382 is None:
                                raise PortableFault(1, None)
                            value_383 = value_382._value if not value_382._state else value_382.get()
                            value_384 = local_t2p_l210_0f00f135c2_126
                            value_385 = value_384
                            if math.isnan(value_385):
                                value_385 = 0
                            elif math.isinf(value_385):
                                value_385 = ((1 << 64) - 1) if value_385 > 0 else 0
                            else:
                                value_385 = int(value_385)
                            value_386 = int(value_385) & ((1 << 64) - 1)
                            if value_386 < 0 or value_386 >= len(value_383.cells):
                                raise PortableFault(1, None)
                            value_387 = value_383.cells[value_386]
                            value_387 = value_387._value if not value_387._state else value_387.get()
                            local_t2p_l217_b4ca42f6f8_387 = value_387
                            value_389 = local_t2p_l217_b4ca42f6f8_387
                            value_390 = value_389 == 92.0
                            if value_390:
                                value_391 = local_t2p_l210_0f00f135c2_126
                                value_392 = value_391 + 2.0
                                local_t2p_l210_0f00f135c2_126 = value_392
                                raise _Continue()
                            else:
                                pass
                            value_393 = local_t2p_l216_8c17a7d239_372
                            value_394 = value_393 != 0.0
                            if value_394:
                                value_395 = local_t2p_l217_b4ca42f6f8_387
                                value_396 = local_t2p_l216_8c17a7d239_372
                                value_397 = value_395 == value_396
                                if value_397:
                                    def value_398():
                                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l200_41909c15b8_22, local_t2p_l208_22c452a454_124, local_t2p_l209_724b6680cc_125, local_t2p_l210_0f00f135c2_126, local_t2p_l211_804722c2e7_182, local_t2p_l212_c44a312e45_277, local_t2p_l215_d22d0faa12_371, local_t2p_l216_8c17a7d239_372, local_t2p_l217_b4ca42f6f8_387
                                        local_t2p_l216_8c17a7d239_372 = 0.0
                                    value_398()
                                else:
                                    pass
                            else:
                                value_399 = local_t2p_l217_b4ca42f6f8_387
                                value_400 = value_399 == 34.0
                                value_401 = value_400
                                if not value_400:
                                    value_402 = local_t2p_l217_b4ca42f6f8_387
                                    value_403 = value_402 == 39.0
                                    value_401 = value_403
                                if value_401:
                                    def value_404():
                                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l200_41909c15b8_22, local_t2p_l208_22c452a454_124, local_t2p_l209_724b6680cc_125, local_t2p_l210_0f00f135c2_126, local_t2p_l211_804722c2e7_182, local_t2p_l212_c44a312e45_277, local_t2p_l215_d22d0faa12_371, local_t2p_l216_8c17a7d239_372, local_t2p_l217_b4ca42f6f8_387
                                        value_405 = local_t2p_l217_b4ca42f6f8_387
                                        local_t2p_l216_8c17a7d239_372 = value_405
                                    value_404()
                                else:
                                    def value_406():
                                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l200_41909c15b8_22, local_t2p_l208_22c452a454_124, local_t2p_l209_724b6680cc_125, local_t2p_l210_0f00f135c2_126, local_t2p_l211_804722c2e7_182, local_t2p_l212_c44a312e45_277, local_t2p_l215_d22d0faa12_371, local_t2p_l216_8c17a7d239_372, local_t2p_l217_b4ca42f6f8_387
                                        value_407 = local_t2p_l217_b4ca42f6f8_387
                                        value_408 = value_407 == 40.0
                                        if value_408:
                                            value_409 = local_t2p_l215_d22d0faa12_371
                                            value_410 = value_409 + 1.0
                                            local_t2p_l215_d22d0faa12_371 = value_410
                                        else:
                                            value_411 = local_t2p_l217_b4ca42f6f8_387
                                            value_412 = value_411 == 41.0
                                            if value_412:
                                                value_413 = local_t2p_l215_d22d0faa12_371
                                                value_414 = value_413 - 1.0
                                                local_t2p_l215_d22d0faa12_371 = value_414
                                                value_415 = local_t2p_l215_d22d0faa12_371
                                                value_416 = value_415 == 0.0
                                                if value_416:
                                                    raise _Break()
                                                else:
                                                    pass
                                            else:
                                                pass
                                    value_406()
                            value_417 = local_t2p_l210_0f00f135c2_126
                            value_418 = value_417 + 1.0
                            local_t2p_l210_0f00f135c2_126 = value_418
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
                    value_419 = local_t2p_l210_0f00f135c2_126
                    value_420 = local_t2p_l199_7c77063e68_14
                    if value_420 is None:
                        raise PortableFault(1, None)
                    value_421 = value_420._value if not value_420._state else value_420.get()
                    value_422 = len(value_421.cells)
                    value_423 = int(value_422) & ((1 << 64) - 1)
                    value_424 = float(value_423)
                    value_425 = value_419 >= value_424
                    value_426 = value_425
                    if not value_425:
                        value_427 = local_t2p_l194_cfeac37c04_0
                        value_428 = local_t2p_l195_c327a541d6_1
                        value_429 = local_t2p_l199_7c77063e68_14
                        value_430 = local_t2p_l208_22c452a454_124
                        value_431 = _Cell(value_430)
                        value_432 = local_t2p_l210_0f00f135c2_126
                        value_433 = fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99(state, value_427, value_428, value_429, value_431, value_432, True)
                        value_434 = not (value_433)
                        value_426 = value_434
                    if value_426:
                        value_435 = -(1.0)
                        return value_435
                    else:
                        pass
                    value_436 = local_t2p_l210_0f00f135c2_126
                    value_437 = value_436 + 1.0
                    local_t2p_l210_0f00f135c2_126 = value_437
                    raise _Continue()
                else:
                    pass
                value_438 = local_t2p_l199_7c77063e68_14
                if value_438 is None:
                    raise PortableFault(1, None)
                value_439 = value_438._value if not value_438._state else value_438.get()
                value_440 = local_t2p_l210_0f00f135c2_126
                value_441 = value_440
                if math.isnan(value_441):
                    value_441 = 0
                elif math.isinf(value_441):
                    value_441 = ((1 << 64) - 1) if value_441 > 0 else 0
                else:
                    value_441 = int(value_441)
                value_442 = int(value_441) & ((1 << 64) - 1)
                if value_442 < 0 or value_442 >= len(value_439.cells):
                    raise PortableFault(1, None)
                value_443 = value_439.cells[value_442]
                value_443 = value_443._value if not value_443._state else value_443.get()
                value_444 = value_443 == 46.0
                value_445 = value_444
                if not value_444:
                    value_446 = local_t2p_l199_7c77063e68_14
                    if value_446 is None:
                        raise PortableFault(1, None)
                    value_447 = value_446._value if not value_446._state else value_446.get()
                    value_448 = local_t2p_l210_0f00f135c2_126
                    value_449 = value_448
                    if math.isnan(value_449):
                        value_449 = 0
                    elif math.isinf(value_449):
                        value_449 = ((1 << 64) - 1) if value_449 > 0 else 0
                    else:
                        value_449 = int(value_449)
                    value_450 = int(value_449) & ((1 << 64) - 1)
                    if value_450 < 0 or value_450 >= len(value_447.cells):
                        raise PortableFault(1, None)
                    value_451 = value_447.cells[value_450]
                    value_451 = value_451._value if not value_451._state else value_451.get()
                    value_452 = value_451 == 35.0
                    value_445 = value_452
                if value_445:
                    value_453 = local_t2p_l199_7c77063e68_14
                    if value_453 is None:
                        raise PortableFault(1, None)
                    value_454 = value_453._value if not value_453._state else value_453.get()
                    value_455 = local_t2p_l210_0f00f135c2_126
                    value_456 = value_455
                    if math.isnan(value_456):
                        value_456 = 0
                    elif math.isinf(value_456):
                        value_456 = ((1 << 64) - 1) if value_456 > 0 else 0
                    else:
                        value_456 = int(value_456)
                    value_457 = int(value_456) & ((1 << 64) - 1)
                    if value_457 < 0 or value_457 >= len(value_454.cells):
                        raise PortableFault(1, None)
                    value_458 = value_454.cells[value_457]
                    value_458 = value_458._value if not value_458._state else value_458.get()
                    value_459 = value_458 == 35.0
                    local_t2p_l218_d0778f7314_459 = value_459
                    value_461 = local_t2p_l210_0f00f135c2_126
                    value_462 = value_461 + 1.0
                    local_t2p_l210_0f00f135c2_126 = value_462
                    value_463 = local_t2p_l210_0f00f135c2_126
                    local_t2p_l208_22c452a454_124 = value_463
                    while True:
                        value_464 = local_t2p_l210_0f00f135c2_126
                        value_465 = local_t2p_l199_7c77063e68_14
                        if value_465 is None:
                            raise PortableFault(1, None)
                        value_466 = value_465._value if not value_465._state else value_465.get()
                        value_467 = len(value_466.cells)
                        value_468 = int(value_467) & ((1 << 64) - 1)
                        value_469 = float(value_468)
                        value_470 = value_464 < value_469
                        value_471 = value_470
                        if value_470:
                            value_472 = local_t2p_l199_7c77063e68_14
                            if value_472 is None:
                                raise PortableFault(1, None)
                            value_473 = value_472._value if not value_472._state else value_472.get()
                            value_474 = local_t2p_l210_0f00f135c2_126
                            value_475 = value_474
                            if math.isnan(value_475):
                                value_475 = 0
                            elif math.isinf(value_475):
                                value_475 = ((1 << 64) - 1) if value_475 > 0 else 0
                            else:
                                value_475 = int(value_475)
                            value_476 = int(value_475) & ((1 << 64) - 1)
                            if value_476 < 0 or value_476 >= len(value_473.cells):
                                raise PortableFault(1, None)
                            value_477 = value_473.cells[value_476]
                            value_477 = value_477._value if not value_477._state else value_477.get()
                            value_478 = value_477 != 91.0
                            value_471 = value_478
                        value_479 = value_471
                        if value_471:
                            value_480 = local_t2p_l199_7c77063e68_14
                            if value_480 is None:
                                raise PortableFault(1, None)
                            value_481 = value_480._value if not value_480._state else value_480.get()
                            value_482 = local_t2p_l210_0f00f135c2_126
                            value_483 = value_482
                            if math.isnan(value_483):
                                value_483 = 0
                            elif math.isinf(value_483):
                                value_483 = ((1 << 64) - 1) if value_483 > 0 else 0
                            else:
                                value_483 = int(value_483)
                            value_484 = int(value_483) & ((1 << 64) - 1)
                            if value_484 < 0 or value_484 >= len(value_481.cells):
                                raise PortableFault(1, None)
                            value_485 = value_481.cells[value_484]
                            value_485 = value_485._value if not value_485._state else value_485.get()
                            value_486 = value_485 != 46.0
                            value_479 = value_486
                        value_487 = value_479
                        if value_479:
                            value_488 = local_t2p_l199_7c77063e68_14
                            if value_488 is None:
                                raise PortableFault(1, None)
                            value_489 = value_488._value if not value_488._state else value_488.get()
                            value_490 = local_t2p_l210_0f00f135c2_126
                            value_491 = value_490
                            if math.isnan(value_491):
                                value_491 = 0
                            elif math.isinf(value_491):
                                value_491 = ((1 << 64) - 1) if value_491 > 0 else 0
                            else:
                                value_491 = int(value_491)
                            value_492 = int(value_491) & ((1 << 64) - 1)
                            if value_492 < 0 or value_492 >= len(value_489.cells):
                                raise PortableFault(1, None)
                            value_493 = value_489.cells[value_492]
                            value_493 = value_493._value if not value_493._state else value_493.get()
                            value_494 = value_493 != 35.0
                            value_487 = value_494
                        value_495 = value_487
                        if value_487:
                            value_496 = local_t2p_l199_7c77063e68_14
                            if value_496 is None:
                                raise PortableFault(1, None)
                            value_497 = value_496._value if not value_496._state else value_496.get()
                            value_498 = local_t2p_l210_0f00f135c2_126
                            value_499 = value_498
                            if math.isnan(value_499):
                                value_499 = 0
                            elif math.isinf(value_499):
                                value_499 = ((1 << 64) - 1) if value_499 > 0 else 0
                            else:
                                value_499 = int(value_499)
                            value_500 = int(value_499) & ((1 << 64) - 1)
                            if value_500 < 0 or value_500 >= len(value_497.cells):
                                raise PortableFault(1, None)
                            value_501 = value_497.cells[value_500]
                            value_501 = value_501._value if not value_501._state else value_501.get()
                            value_502 = value_501 != 58.0
                            value_495 = value_502
                        value_503 = value_495
                        if not value_503:
                            break
                        try:
                            value_504 = local_t2p_l210_0f00f135c2_126
                            value_505 = value_504 + 1.0
                            local_t2p_l210_0f00f135c2_126 = value_505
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
                    value_506 = local_t2p_l194_cfeac37c04_0
                    value_507 = local_t2p_l195_c327a541d6_1
                    value_508 = local_t2p_l218_d0778f7314_459
                    if value_508:
                        value_509 = "id"
                    else:
                        value_509 = "class"
                    value_510 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da(state, value_506, value_507, value_509, True)
                    local_t2p_l219_02df5149c4_510 = value_510
                    value_512 = local_t2p_l219_02df5149c4_510
                    value_513 = value_512.tag
                    value_514 = value_513 != 4
                    value_515 = value_514
                    if not value_514:
                        value_516 = local_t2p_l210_0f00f135c2_126
                        value_517 = local_t2p_l208_22c452a454_124
                        value_518 = value_516 == value_517
                        value_515 = value_518
                    if value_515:
                        value_519 = -(1.0)
                        return value_519
                    else:
                        pass
                    value_520 = local_t2p_l199_7c77063e68_14
                    if value_520 is None:
                        raise PortableFault(1, None)
                    value_521 = value_520._value if not value_520._state else value_520.get()
                    value_522 = local_t2p_l208_22c452a454_124
                    value_523 = value_522
                    if math.isnan(value_523):
                        value_523 = 0
                    elif math.isinf(value_523):
                        value_523 = ((1 << 64) - 1) if value_523 > 0 else 0
                    else:
                        value_523 = int(value_523)
                    value_524 = int(value_523) & ((1 << 64) - 1)
                    value_525 = local_t2p_l210_0f00f135c2_126
                    value_526 = value_525
                    if math.isnan(value_526):
                        value_526 = 0
                    elif math.isinf(value_526):
                        value_526 = ((1 << 64) - 1) if value_526 > 0 else 0
                    else:
                        value_526 = int(value_526)
                    value_527 = int(value_526) & ((1 << 64) - 1)
                    if value_524 < 0 or value_527 < value_524 or value_527 > len(value_521.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_528 = bytearray()
                    for value_529 in range(value_524, value_527):
                        value_530 = value_521.cells[value_529]
                        value_530 = value_530._value if not value_530._state else value_530.get()
                        if not (0 <= value_530 <= 65535) or int(value_530) != value_530:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_531 = int(value_530)
                        value_528.append(value_531 & 255)
                        value_528.append(value_531 >> 8)
                    try:
                        value_532 = value_528.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    local_t2p_l220_e44eb8cb0e_532 = value_532
                    value_534 = local_t2p_l218_d0778f7314_459
                    if value_534:
                        value_535 = local_t2p_l219_02df5149c4_510
                        if value_535.tag != 4:
                            raise PortableFault(1, None)
                        value_536 = (value_535._payload[0] if type(value_535._payload) is tuple else value_535._payload[0].get())
                        value_537 = local_t2p_l220_e44eb8cb0e_532
                        value_538 = value_536 != value_537
                        if value_538:
                            value_539 = -(1.0)
                            return value_539
                        else:
                            pass
                        value_540 = local_t2p_l209_724b6680cc_125
                        value_541 = value_540 + 1048576.0
                        local_t2p_l209_724b6680cc_125 = value_541
                    else:
                        value_542 = local_t2p_l219_02df5149c4_510
                        if value_542.tag != 4:
                            raise PortableFault(1, None)
                        value_543 = (value_542._payload[0] if type(value_542._payload) is tuple else value_542._payload[0].get())
                        value_544 = value_543.encode('utf-16-le')
                        def value_545(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_546 = value_545(value_544)
                        local_t2p_l221_d6c300ab65_546 = _Cell(value_546)
                        value_548 = local_t2p_l221_d6c300ab65_546
                        value_549 = value_548
                        local_t2p_l222_6f0d581dde_549 = value_549
                        local_t2p_l223_5ab93ccfa9_550 = 0.0
                        local_t2p_l224_cf6aece5de_551 = False
                        local_t2p_l225_a8efe57cb0_552 = 0.0
                        while True:
                            value_554 = local_t2p_l225_a8efe57cb0_552
                            value_555 = local_t2p_l222_6f0d581dde_549
                            if value_555 is None:
                                raise PortableFault(1, None)
                            value_556 = value_555._value if not value_555._state else value_555.get()
                            value_557 = len(value_556.cells)
                            value_558 = int(value_557) & ((1 << 64) - 1)
                            value_559 = float(value_558)
                            value_560 = value_554 <= value_559
                            value_561 = value_560
                            if not value_561:
                                break
                            try:
                                def value_562():
                                    nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l200_41909c15b8_22, local_t2p_l208_22c452a454_124, local_t2p_l209_724b6680cc_125, local_t2p_l210_0f00f135c2_126, local_t2p_l211_804722c2e7_182, local_t2p_l218_d0778f7314_459, local_t2p_l220_e44eb8cb0e_532, local_t2p_l223_5ab93ccfa9_550, local_t2p_l224_cf6aece5de_551, local_t2p_l225_a8efe57cb0_552
                                    value_563 = local_t2p_l225_a8efe57cb0_552
                                    value_564 = local_t2p_l222_6f0d581dde_549
                                    if value_564 is None:
                                        raise PortableFault(1, None)
                                    value_565 = value_564._value if not value_564._state else value_564.get()
                                    value_566 = len(value_565.cells)
                                    value_567 = int(value_566) & ((1 << 64) - 1)
                                    value_568 = float(value_567)
                                    value_569 = value_563 == value_568
                                    value_570 = value_569
                                    if not value_569:
                                        value_571 = local_t2p_l222_6f0d581dde_549
                                        if value_571 is None:
                                            raise PortableFault(1, None)
                                        value_572 = value_571._value if not value_571._state else value_571.get()
                                        value_573 = local_t2p_l225_a8efe57cb0_552
                                        value_574 = value_573
                                        if math.isnan(value_574):
                                            value_574 = 0
                                        elif math.isinf(value_574):
                                            value_574 = ((1 << 64) - 1) if value_574 > 0 else 0
                                        else:
                                            value_574 = int(value_574)
                                        value_575 = int(value_574) & ((1 << 64) - 1)
                                        if value_575 < 0 or value_575 >= len(value_572.cells):
                                            raise PortableFault(1, None)
                                        value_576 = value_572.cells[value_575]
                                        value_576 = value_576._value if not value_576._state else value_576.get()
                                        value_577 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_576, True)
                                        value_570 = value_577
                                    if value_570:
                                        value_578 = local_t2p_l223_5ab93ccfa9_550
                                        value_579 = local_t2p_l225_a8efe57cb0_552
                                        value_580 = value_578 < value_579
                                        value_581 = value_580
                                        if value_580:
                                            value_582 = local_t2p_l222_6f0d581dde_549
                                            if value_582 is None:
                                                raise PortableFault(1, None)
                                            value_583 = value_582._value if not value_582._state else value_582.get()
                                            value_584 = local_t2p_l223_5ab93ccfa9_550
                                            value_585 = value_584
                                            if math.isnan(value_585):
                                                value_585 = 0
                                            elif math.isinf(value_585):
                                                value_585 = ((1 << 64) - 1) if value_585 > 0 else 0
                                            else:
                                                value_585 = int(value_585)
                                            value_586 = int(value_585) & ((1 << 64) - 1)
                                            value_587 = local_t2p_l225_a8efe57cb0_552
                                            value_588 = value_587
                                            if math.isnan(value_588):
                                                value_588 = 0
                                            elif math.isinf(value_588):
                                                value_588 = ((1 << 64) - 1) if value_588 > 0 else 0
                                            else:
                                                value_588 = int(value_588)
                                            value_589 = int(value_588) & ((1 << 64) - 1)
                                            if value_586 < 0 or value_589 < value_586 or value_589 > len(value_583.cells):
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_590 = bytearray()
                                            for value_591 in range(value_586, value_589):
                                                value_592 = value_583.cells[value_591]
                                                value_592 = value_592._value if not value_592._state else value_592.get()
                                                if not (0 <= value_592 <= 65535) or int(value_592) != value_592:
                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                value_593 = int(value_592)
                                                value_590.append(value_593 & 255)
                                                value_590.append(value_593 >> 8)
                                            try:
                                                value_594 = value_590.decode('utf-16-le')
                                            except UnicodeDecodeError:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_595 = local_t2p_l220_e44eb8cb0e_532
                                            value_596 = value_594 == value_595
                                            value_581 = value_596
                                        if value_581:
                                            local_t2p_l224_cf6aece5de_551 = True
                                        else:
                                            pass
                                        value_597 = local_t2p_l225_a8efe57cb0_552
                                        value_598 = value_597 + 1.0
                                        local_t2p_l223_5ab93ccfa9_550 = value_598
                                    else:
                                        pass
                                value_562()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_599():
                                    nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l200_41909c15b8_22, local_t2p_l208_22c452a454_124, local_t2p_l209_724b6680cc_125, local_t2p_l210_0f00f135c2_126, local_t2p_l211_804722c2e7_182, local_t2p_l218_d0778f7314_459, local_t2p_l220_e44eb8cb0e_532, local_t2p_l223_5ab93ccfa9_550, local_t2p_l224_cf6aece5de_551, local_t2p_l225_a8efe57cb0_552
                                    value_600 = local_t2p_l225_a8efe57cb0_552
                                    value_601 = value_600 + 1.0
                                    local_t2p_l225_a8efe57cb0_552 = value_601
                                value_599()
                            except _Continue:
                                continue
                            except _Break:
                                break
                        value_602 = local_t2p_l224_cf6aece5de_551
                        value_603 = not (value_602)
                        if value_603:
                            value_604 = -(1.0)
                            return value_604
                        else:
                            pass
                        value_605 = local_t2p_l209_724b6680cc_125
                        value_606 = value_605 + 1024.0
                        local_t2p_l209_724b6680cc_125 = value_606
                    raise _Continue()
                else:
                    pass
                value_607 = local_t2p_l199_7c77063e68_14
                if value_607 is None:
                    raise PortableFault(1, None)
                value_608 = value_607._value if not value_607._state else value_607.get()
                value_609 = local_t2p_l210_0f00f135c2_126
                value_610 = value_609
                if math.isnan(value_610):
                    value_610 = 0
                elif math.isinf(value_610):
                    value_610 = ((1 << 64) - 1) if value_610 > 0 else 0
                else:
                    value_610 = int(value_610)
                value_611 = int(value_610) & ((1 << 64) - 1)
                if value_611 < 0 or value_611 >= len(value_608.cells):
                    raise PortableFault(1, None)
                value_612 = value_608.cells[value_611]
                value_612 = value_612._value if not value_612._state else value_612.get()
                value_613 = value_612 != 91.0
                if value_613:
                    value_614 = -(1.0)
                    return value_614
                else:
                    pass
                value_615 = local_t2p_l210_0f00f135c2_126
                value_616 = value_615 + 1.0
                local_t2p_l210_0f00f135c2_126 = value_616
                value_617 = local_t2p_l210_0f00f135c2_126
                local_t2p_l208_22c452a454_124 = value_617
                while True:
                    value_618 = local_t2p_l210_0f00f135c2_126
                    value_619 = local_t2p_l199_7c77063e68_14
                    if value_619 is None:
                        raise PortableFault(1, None)
                    value_620 = value_619._value if not value_619._state else value_619.get()
                    value_621 = len(value_620.cells)
                    value_622 = int(value_621) & ((1 << 64) - 1)
                    value_623 = float(value_622)
                    value_624 = value_618 < value_623
                    value_625 = value_624
                    if value_624:
                        value_626 = local_t2p_l199_7c77063e68_14
                        if value_626 is None:
                            raise PortableFault(1, None)
                        value_627 = value_626._value if not value_626._state else value_626.get()
                        value_628 = local_t2p_l210_0f00f135c2_126
                        value_629 = value_628
                        if math.isnan(value_629):
                            value_629 = 0
                        elif math.isinf(value_629):
                            value_629 = ((1 << 64) - 1) if value_629 > 0 else 0
                        else:
                            value_629 = int(value_629)
                        value_630 = int(value_629) & ((1 << 64) - 1)
                        if value_630 < 0 or value_630 >= len(value_627.cells):
                            raise PortableFault(1, None)
                        value_631 = value_627.cells[value_630]
                        value_631 = value_631._value if not value_631._state else value_631.get()
                        value_632 = value_631 != 93.0
                        value_625 = value_632
                    value_633 = value_625
                    if value_625:
                        value_634 = local_t2p_l199_7c77063e68_14
                        if value_634 is None:
                            raise PortableFault(1, None)
                        value_635 = value_634._value if not value_634._state else value_634.get()
                        value_636 = local_t2p_l210_0f00f135c2_126
                        value_637 = value_636
                        if math.isnan(value_637):
                            value_637 = 0
                        elif math.isinf(value_637):
                            value_637 = ((1 << 64) - 1) if value_637 > 0 else 0
                        else:
                            value_637 = int(value_637)
                        value_638 = int(value_637) & ((1 << 64) - 1)
                        if value_638 < 0 or value_638 >= len(value_635.cells):
                            raise PortableFault(1, None)
                        value_639 = value_635.cells[value_638]
                        value_639 = value_639._value if not value_639._state else value_639.get()
                        value_640 = value_639 != 61.0
                        value_633 = value_640
                    value_641 = value_633
                    if not value_641:
                        break
                    try:
                        value_642 = local_t2p_l210_0f00f135c2_126
                        value_643 = value_642 + 1.0
                        local_t2p_l210_0f00f135c2_126 = value_643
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
                value_644 = local_t2p_l210_0f00f135c2_126
                value_645 = local_t2p_l199_7c77063e68_14
                if value_645 is None:
                    raise PortableFault(1, None)
                value_646 = value_645._value if not value_645._state else value_645.get()
                value_647 = len(value_646.cells)
                value_648 = int(value_647) & ((1 << 64) - 1)
                value_649 = float(value_648)
                value_650 = value_644 >= value_649
                if value_650:
                    value_651 = -(1.0)
                    return value_651
                else:
                    pass
                value_652 = local_t2p_l194_cfeac37c04_0
                value_653 = local_t2p_l195_c327a541d6_1
                value_654 = local_t2p_l199_7c77063e68_14
                value_655 = local_t2p_l208_22c452a454_124
                value_656 = local_t2p_l210_0f00f135c2_126
                value_657 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_654, value_655, value_656, True)
                value_658 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_selectorAttribut_1d4bc440da(state, value_652, value_653, value_657, True)
                local_t2p_l226_6c9e9c148d_658 = value_658
                value_660 = local_t2p_l226_6c9e9c148d_658
                value_661 = value_660.tag
                value_662 = value_661 != 4
                if value_662:
                    value_663 = -(1.0)
                    return value_663
                else:
                    pass
                value_664 = local_t2p_l199_7c77063e68_14
                if value_664 is None:
                    raise PortableFault(1, None)
                value_665 = value_664._value if not value_664._state else value_664.get()
                value_666 = local_t2p_l210_0f00f135c2_126
                value_667 = value_666
                if math.isnan(value_667):
                    value_667 = 0
                elif math.isinf(value_667):
                    value_667 = ((1 << 64) - 1) if value_667 > 0 else 0
                else:
                    value_667 = int(value_667)
                value_668 = int(value_667) & ((1 << 64) - 1)
                if value_668 < 0 or value_668 >= len(value_665.cells):
                    raise PortableFault(1, None)
                value_669 = value_665.cells[value_668]
                value_669 = value_669._value if not value_669._state else value_669.get()
                value_670 = value_669 == 61.0
                if value_670:
                    value_671 = local_t2p_l210_0f00f135c2_126
                    value_672 = value_671 + 1.0
                    local_t2p_l210_0f00f135c2_126 = value_672
                    value_673 = local_t2p_l210_0f00f135c2_126
                    local_t2p_l208_22c452a454_124 = value_673
                    while True:
                        value_674 = local_t2p_l210_0f00f135c2_126
                        value_675 = local_t2p_l199_7c77063e68_14
                        if value_675 is None:
                            raise PortableFault(1, None)
                        value_676 = value_675._value if not value_675._state else value_675.get()
                        value_677 = len(value_676.cells)
                        value_678 = int(value_677) & ((1 << 64) - 1)
                        value_679 = float(value_678)
                        value_680 = value_674 < value_679
                        value_681 = value_680
                        if value_680:
                            value_682 = local_t2p_l199_7c77063e68_14
                            if value_682 is None:
                                raise PortableFault(1, None)
                            value_683 = value_682._value if not value_682._state else value_682.get()
                            value_684 = local_t2p_l210_0f00f135c2_126
                            value_685 = value_684
                            if math.isnan(value_685):
                                value_685 = 0
                            elif math.isinf(value_685):
                                value_685 = ((1 << 64) - 1) if value_685 > 0 else 0
                            else:
                                value_685 = int(value_685)
                            value_686 = int(value_685) & ((1 << 64) - 1)
                            if value_686 < 0 or value_686 >= len(value_683.cells):
                                raise PortableFault(1, None)
                            value_687 = value_683.cells[value_686]
                            value_687 = value_687._value if not value_687._state else value_687.get()
                            value_688 = value_687 != 93.0
                            value_681 = value_688
                        value_689 = value_681
                        if not value_689:
                            break
                        try:
                            value_690 = local_t2p_l210_0f00f135c2_126
                            value_691 = value_690 + 1.0
                            local_t2p_l210_0f00f135c2_126 = value_691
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
                    value_692 = local_t2p_l210_0f00f135c2_126
                    value_693 = local_t2p_l199_7c77063e68_14
                    if value_693 is None:
                        raise PortableFault(1, None)
                    value_694 = value_693._value if not value_693._state else value_693.get()
                    value_695 = len(value_694.cells)
                    value_696 = int(value_695) & ((1 << 64) - 1)
                    value_697 = float(value_696)
                    value_698 = value_692 >= value_697
                    if value_698:
                        value_699 = -(1.0)
                        return value_699
                    else:
                        pass
                    value_700 = local_t2p_l208_22c452a454_124
                    value_701 = value_700 + 1.0
                    value_702 = local_t2p_l210_0f00f135c2_126
                    value_703 = value_701 < value_702
                    value_704 = value_703
                    if value_703:
                        value_705 = local_t2p_l199_7c77063e68_14
                        if value_705 is None:
                            raise PortableFault(1, None)
                        value_706 = value_705._value if not value_705._state else value_705.get()
                        value_707 = local_t2p_l208_22c452a454_124
                        value_708 = value_707
                        if math.isnan(value_708):
                            value_708 = 0
                        elif math.isinf(value_708):
                            value_708 = ((1 << 64) - 1) if value_708 > 0 else 0
                        else:
                            value_708 = int(value_708)
                        value_709 = int(value_708) & ((1 << 64) - 1)
                        if value_709 < 0 or value_709 >= len(value_706.cells):
                            raise PortableFault(1, None)
                        value_710 = value_706.cells[value_709]
                        value_710 = value_710._value if not value_710._state else value_710.get()
                        value_711 = value_710 == 34.0
                        value_712 = value_711
                        if not value_711:
                            value_713 = local_t2p_l199_7c77063e68_14
                            if value_713 is None:
                                raise PortableFault(1, None)
                            value_714 = value_713._value if not value_713._state else value_713.get()
                            value_715 = local_t2p_l208_22c452a454_124
                            value_716 = value_715
                            if math.isnan(value_716):
                                value_716 = 0
                            elif math.isinf(value_716):
                                value_716 = ((1 << 64) - 1) if value_716 > 0 else 0
                            else:
                                value_716 = int(value_716)
                            value_717 = int(value_716) & ((1 << 64) - 1)
                            if value_717 < 0 or value_717 >= len(value_714.cells):
                                raise PortableFault(1, None)
                            value_718 = value_714.cells[value_717]
                            value_718 = value_718._value if not value_718._state else value_718.get()
                            value_719 = value_718 == 39.0
                            value_712 = value_719
                        value_704 = value_712
                    value_720 = value_704
                    if value_704:
                        value_721 = local_t2p_l199_7c77063e68_14
                        if value_721 is None:
                            raise PortableFault(1, None)
                        value_722 = value_721._value if not value_721._state else value_721.get()
                        value_723 = local_t2p_l210_0f00f135c2_126
                        value_724 = value_723 - 1.0
                        value_725 = value_724
                        if math.isnan(value_725):
                            value_725 = 0
                        elif math.isinf(value_725):
                            value_725 = ((1 << 64) - 1) if value_725 > 0 else 0
                        else:
                            value_725 = int(value_725)
                        value_726 = int(value_725) & ((1 << 64) - 1)
                        if value_726 < 0 or value_726 >= len(value_722.cells):
                            raise PortableFault(1, None)
                        value_727 = value_722.cells[value_726]
                        value_727 = value_727._value if not value_727._state else value_727.get()
                        value_728 = local_t2p_l199_7c77063e68_14
                        if value_728 is None:
                            raise PortableFault(1, None)
                        value_729 = value_728._value if not value_728._state else value_728.get()
                        value_730 = local_t2p_l208_22c452a454_124
                        value_731 = value_730
                        if math.isnan(value_731):
                            value_731 = 0
                        elif math.isinf(value_731):
                            value_731 = ((1 << 64) - 1) if value_731 > 0 else 0
                        else:
                            value_731 = int(value_731)
                        value_732 = int(value_731) & ((1 << 64) - 1)
                        if value_732 < 0 or value_732 >= len(value_729.cells):
                            raise PortableFault(1, None)
                        value_733 = value_729.cells[value_732]
                        value_733 = value_733._value if not value_733._state else value_733.get()
                        value_734 = value_727 == value_733
                        value_720 = value_734
                    if value_720:
                        value_735 = local_t2p_l226_6c9e9c148d_658
                        if value_735.tag != 4:
                            raise PortableFault(1, None)
                        value_736 = (value_735._payload[0] if type(value_735._payload) is tuple else value_735._payload[0].get())
                        value_737 = local_t2p_l199_7c77063e68_14
                        if value_737 is None:
                            raise PortableFault(1, None)
                        value_738 = value_737._value if not value_737._state else value_737.get()
                        value_739 = local_t2p_l208_22c452a454_124
                        value_740 = value_739 + 1.0
                        value_741 = value_740
                        if math.isnan(value_741):
                            value_741 = 0
                        elif math.isinf(value_741):
                            value_741 = ((1 << 64) - 1) if value_741 > 0 else 0
                        else:
                            value_741 = int(value_741)
                        value_742 = int(value_741) & ((1 << 64) - 1)
                        value_743 = local_t2p_l210_0f00f135c2_126
                        value_744 = value_743 - 1.0
                        value_745 = value_744
                        if math.isnan(value_745):
                            value_745 = 0
                        elif math.isinf(value_745):
                            value_745 = ((1 << 64) - 1) if value_745 > 0 else 0
                        else:
                            value_745 = int(value_745)
                        value_746 = int(value_745) & ((1 << 64) - 1)
                        if value_742 < 0 or value_746 < value_742 or value_746 > len(value_738.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_747 = bytearray()
                        for value_748 in range(value_742, value_746):
                            value_749 = value_738.cells[value_748]
                            value_749 = value_749._value if not value_749._state else value_749.get()
                            if not (0 <= value_749 <= 65535) or int(value_749) != value_749:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_750 = int(value_749)
                            value_747.append(value_750 & 255)
                            value_747.append(value_750 >> 8)
                        try:
                            value_751 = value_747.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_752 = value_736 != value_751
                        if value_752:
                            value_753 = -(1.0)
                            return value_753
                        else:
                            pass
                    else:
                        value_754 = local_t2p_l226_6c9e9c148d_658
                        if value_754.tag != 4:
                            raise PortableFault(1, None)
                        value_755 = (value_754._payload[0] if type(value_754._payload) is tuple else value_754._payload[0].get())
                        value_756 = local_t2p_l199_7c77063e68_14
                        value_757 = local_t2p_l208_22c452a454_124
                        value_758 = local_t2p_l210_0f00f135c2_126
                        value_759 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_756, value_757, value_758, True)
                        value_760 = value_755 != value_759
                        if value_760:
                            value_761 = -(1.0)
                            return value_761
                        else:
                            pass
                else:
                    pass
                value_762 = local_t2p_l209_724b6680cc_125
                value_763 = value_762 + 1024.0
                local_t2p_l209_724b6680cc_125 = value_763
                value_764 = local_t2p_l210_0f00f135c2_126
                value_765 = value_764 + 1.0
                local_t2p_l210_0f00f135c2_126 = value_765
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
        value_766 = local_t2p_l209_724b6680cc_125
        return value_766
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742 = False
def fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742(state, local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, local_t2p_l303_3e82642130_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742"
    if not _by_value:
        local_t2p_l301_ffbfeb1fe0_0 = local_t2p_l301_ffbfeb1fe0_0._value if not local_t2p_l301_ffbfeb1fe0_0._state else local_t2p_l301_ffbfeb1fe0_0.get()
        local_t2p_l302_10e8864d93_1 = local_t2p_l302_10e8864d93_1._value if not local_t2p_l302_10e8864d93_1._state else local_t2p_l302_10e8864d93_1.get()
        local_t2p_l303_3e82642130_2 = local_t2p_l303_3e82642130_2._value if not local_t2p_l303_3e82642130_2._state else local_t2p_l303_3e82642130_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742, unit_9d7bd3f8a7be, unit_ca9d0aa8d6b4
    if not _linked_fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_9 as unit_9d7bd3f8a7be
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        _linked_fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742 = True
    try:
        value_4 = local_t2p_l301_ffbfeb1fe0_0
        value_5 = local_t2p_l302_10e8864d93_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l303_3e82642130_2
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2):
                return unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = value_12.clone() if value_12 is not None else None
                value_14 = _Cell(value_13)
                return value_9(value_11, value_14)
            return _Function(unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58, invoke, clone, state._function_code(unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58), (state, capture0, capture1,))
        value_15 = value_9(value_6, value_8)
        value_16 = unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d(state, value_4, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e = False
def fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e(state, local_t2p_l379_bc5cb47596_0, local_t2p_l380_2a14d53fa9_1, local_t2p_l381_1f63369ed3_2, local_t2p_l382_eec980ca0d_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e"
    if not _by_value:
        local_t2p_l379_bc5cb47596_0 = local_t2p_l379_bc5cb47596_0._value if not local_t2p_l379_bc5cb47596_0._state else local_t2p_l379_bc5cb47596_0.get()
        local_t2p_l380_2a14d53fa9_1 = local_t2p_l380_2a14d53fa9_1._value if not local_t2p_l380_2a14d53fa9_1._state else local_t2p_l380_2a14d53fa9_1.get()
        local_t2p_l381_1f63369ed3_2 = local_t2p_l381_1f63369ed3_2._value if not local_t2p_l381_1f63369ed3_2._state else local_t2p_l381_1f63369ed3_2.get()
        local_t2p_l382_eec980ca0d_3 = local_t2p_l382_eec980ca0d_3._value if not local_t2p_l382_eec980ca0d_3._state else local_t2p_l382_eec980ca0d_3.get()
    global _linked_fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e, unit_0e067794d24b, unit_6246d272c105, unit_79b938eedb28, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e = True
    try:
        value_5 = _Vector([], 0)
        local_t2p_l383_c3ad26a57c_5 = _Cell(value_5)
        value_7 = local_t2p_l383_c3ad26a57c_5
        value_8 = value_7
        local_t2p_l384_0b8bfe78f7_8 = value_8
        value_10 = [_Cell(item) for item in ("display", "width", "height", "margin", "padding", "border", "position", "transform", "max-width", "max-height", "min-width", "min-height",)]
        value_11 = _Vector(value_10, 12)
        local_t2p_l385_56d5c46ce1_11 = _Cell(value_11)
        value_13 = local_t2p_l385_56d5c46ce1_11
        value_14 = value_13
        local_t2p_l386_24bcf44e94_14 = value_14
        local_t2p_l387_4172b1a838_15 = 0.0
        while True:
            value_17 = local_t2p_l387_4172b1a838_15
            value_18 = local_t2p_l381_1f63369ed3_2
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
                value_25 = local_t2p_l381_1f63369ed3_2
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l387_4172b1a838_15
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
                local_t2p_l388_6f31287587_30 = value_30
                value_32 = local_t2p_l388_6f31287587_30
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.invoke()
                value_36 = local_t2p_l388_6f31287587_30
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                value_41 = local_t2p_l388_6f31287587_30
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                value_46 = local_t2p_l382_eec980ca0d_3
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = (value_47._fields[5].get() if value_47._addressed & (1 << 5) else value_47._fields[5])
                value_49 = local_t2p_l382_eec980ca0d_3
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = (value_50._fields[6].get() if value_50._addressed & (1 << 6) else value_50._fields[6])
                value_52 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_717_159bc6ba4f(value_40, value_45, value_48, value_51)
                local_t2p_l389_3da7494dc8_52 = _Cell(value_52)
                value_54 = local_t2p_l389_3da7494dc8_52
                value_55 = value_54
                local_t2p_l390_a7b6cdc305_55 = value_55
                local_t2p_l391_0a6d4143c5_56 = 0.0
                while True:
                    value_58 = local_t2p_l391_0a6d4143c5_56
                    value_59 = local_t2p_l386_24bcf44e94_14
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59._value if not value_59._state else value_59.get()
                    value_61 = len(value_60.cells)
                    value_62 = int(value_61) & ((1 << 64) - 1)
                    value_63 = float(value_62)
                    value_64 = value_58 < value_63
                    value_65 = value_64
                    if not value_65:
                        break
                    try:
                        value_66 = local_t2p_l386_24bcf44e94_14
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66._value if not value_66._state else value_66.get()
                        value_68 = local_t2p_l391_0a6d4143c5_56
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
                        local_t2p_l392_0156687b58_71 = value_71
                        value_73 = local_t2p_l388_6f31287587_30
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73._value if not value_73._state else value_73.get()
                        value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                        value_76 = local_t2p_l379_bc5cb47596_0
                        value_77 = local_t2p_l380_2a14d53fa9_1
                        value_78 = local_t2p_l392_0156687b58_71
                        value_79 = local_t2p_l390_a7b6cdc305_55
                        value_80 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_6352ba4549(state, value_75, value_76, value_77, value_78, value_79, True)
                        local_t2p_l393_684f42a4bb_80 = value_80
                        value_82 = local_t2p_l393_684f42a4bb_80
                        if value_82 is None:
                            raise PortableFault(1, None)
                        value_83 = value_82._value if not value_82._state else value_82.get()
                        value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                        value_85 = not (value_84)
                        if value_85:
                            raise _Continue()
                        else:
                            pass
                        value_86 = local_t2p_l393_684f42a4bb_80
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86._value if not value_86._state else value_86.get()
                        value_88 = (value_87._fields[1].get() if value_87._addressed & (1 << 1) else value_87._fields[1])
                        local_t2p_l394_ee865972b1_88 = value_88
                        value_90 = local_t2p_l394_ee865972b1_88
                        value_91 = local_t2p_l393_684f42a4bb_80
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91._value if not value_91._state else value_91.get()
                        value_93 = (value_92._fields[2].get() if value_92._addressed & (1 << 2) else value_92._fields[2])
                        value_94 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_90, value_93, "value", True)
                        local_t2p_l395_a63f6b0a08_94 = value_94
                        value_96 = local_t2p_l394_ee865972b1_88
                        value_97 = local_t2p_l394_ee865972b1_88
                        value_98 = local_t2p_l395_a63f6b0a08_94
                        value_99 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_97, value_98, "children", True)
                        value_100 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_96, value_99, True)
                        local_t2p_l396_9ca710b6bd_100 = value_100
                        local_t2p_l397_42544d1d8d_101 = "unsupported"
                        value_103 = local_t2p_l396_9ca710b6bd_100
                        if value_103 is None:
                            raise PortableFault(1, None)
                        value_104 = value_103._value if not value_103._state else value_103.get()
                        value_105 = len(value_104.cells)
                        value_106 = int(value_105) & ((1 << 64) - 1)
                        value_107 = float(value_106)
                        value_108 = value_107 == 1.0
                        if value_108:
                            value_109 = local_t2p_l396_9ca710b6bd_100
                            if value_109 is None:
                                raise PortableFault(1, None)
                            value_110 = value_109._value if not value_109._state else value_109.get()
                            value_111 = 0.0
                            if math.isnan(value_111):
                                value_111 = 0
                            elif math.isinf(value_111):
                                value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                            else:
                                value_111 = int(value_111)
                            value_112 = int(value_111) & ((1 << 64) - 1)
                            if value_112 < 0 or value_112 >= len(value_110.cells):
                                raise PortableFault(1, None)
                            value_113 = value_110.cells[value_112]
                            value_113 = value_113._value if not value_113._state else value_113.get()
                            local_t2p_l398_6356d2a8f4_113 = value_113
                            value_115 = local_t2p_l394_ee865972b1_88
                            value_116 = local_t2p_l398_6356d2a8f4_113
                            value_117 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_115, value_116, "type", True)
                            local_t2p_l399_3667e9a70a_117 = value_117
                            value_119 = local_t2p_l399_3667e9a70a_117
                            value_120 = value_119 == "Identifier"
                            if value_120:
                                def value_121():
                                    nonlocal local_t2p_l379_bc5cb47596_0, local_t2p_l380_2a14d53fa9_1, local_t2p_l381_1f63369ed3_2, local_t2p_l382_eec980ca0d_3, local_t2p_l387_4172b1a838_15, local_t2p_l391_0a6d4143c5_56, local_t2p_l392_0156687b58_71, local_t2p_l395_a63f6b0a08_94, local_t2p_l397_42544d1d8d_101, local_t2p_l398_6356d2a8f4_113, local_t2p_l399_3667e9a70a_117
                                    value_122 = local_t2p_l394_ee865972b1_88
                                    value_123 = local_t2p_l398_6356d2a8f4_113
                                    value_124 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_122, value_123, "name", True)
                                    local_t2p_l397_42544d1d8d_101 = value_124
                                value_121()
                            else:
                                pass
                            value_125 = local_t2p_l399_3667e9a70a_117
                            value_126 = value_125 == "Number"
                            if value_126:
                                def value_127():
                                    nonlocal local_t2p_l379_bc5cb47596_0, local_t2p_l380_2a14d53fa9_1, local_t2p_l381_1f63369ed3_2, local_t2p_l382_eec980ca0d_3, local_t2p_l387_4172b1a838_15, local_t2p_l391_0a6d4143c5_56, local_t2p_l392_0156687b58_71, local_t2p_l395_a63f6b0a08_94, local_t2p_l397_42544d1d8d_101, local_t2p_l398_6356d2a8f4_113, local_t2p_l399_3667e9a70a_117
                                    value_128 = local_t2p_l394_ee865972b1_88
                                    value_129 = local_t2p_l398_6356d2a8f4_113
                                    value_130 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_128, value_129, "value", True)
                                    local_t2p_l397_42544d1d8d_101 = value_130
                                value_127()
                            else:
                                pass
                            value_131 = local_t2p_l399_3667e9a70a_117
                            value_132 = value_131 == "Percentage"
                            if value_132:
                                def value_133():
                                    nonlocal local_t2p_l379_bc5cb47596_0, local_t2p_l380_2a14d53fa9_1, local_t2p_l381_1f63369ed3_2, local_t2p_l382_eec980ca0d_3, local_t2p_l387_4172b1a838_15, local_t2p_l391_0a6d4143c5_56, local_t2p_l392_0156687b58_71, local_t2p_l395_a63f6b0a08_94, local_t2p_l397_42544d1d8d_101, local_t2p_l398_6356d2a8f4_113, local_t2p_l399_3667e9a70a_117
                                    value_134 = local_t2p_l394_ee865972b1_88
                                    value_135 = local_t2p_l398_6356d2a8f4_113
                                    value_136 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_134, value_135, "value", True)
                                    value_137 = value_136 + "%"
                                    local_t2p_l397_42544d1d8d_101 = value_137
                                value_133()
                            else:
                                pass
                            value_138 = local_t2p_l399_3667e9a70a_117
                            value_139 = value_138 == "Dimension"
                            if value_139:
                                def value_140():
                                    nonlocal local_t2p_l379_bc5cb47596_0, local_t2p_l380_2a14d53fa9_1, local_t2p_l381_1f63369ed3_2, local_t2p_l382_eec980ca0d_3, local_t2p_l387_4172b1a838_15, local_t2p_l391_0a6d4143c5_56, local_t2p_l392_0156687b58_71, local_t2p_l395_a63f6b0a08_94, local_t2p_l397_42544d1d8d_101, local_t2p_l398_6356d2a8f4_113, local_t2p_l399_3667e9a70a_117
                                    value_141 = local_t2p_l394_ee865972b1_88
                                    value_142 = local_t2p_l398_6356d2a8f4_113
                                    value_143 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_141, value_142, "value", True)
                                    value_144 = local_t2p_l394_ee865972b1_88
                                    value_145 = local_t2p_l398_6356d2a8f4_113
                                    value_146 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_144, value_145, "unit", True)
                                    value_147 = value_143 + value_146
                                    local_t2p_l397_42544d1d8d_101 = value_147
                                value_140()
                            else:
                                pass
                        else:
                            pass
                        value_148 = local_t2p_l393_684f42a4bb_80
                        if value_148 is None:
                            raise PortableFault(1, None)
                        value_149 = value_148._value if not value_148._state else value_148.get()
                        value_150 = (value_149._fields[3].get() if value_149._addressed & (1 << 3) else value_149._fields[3])
                        local_t2p_l400_502dc902b0_150 = value_150
                        value_152 = local_t2p_l384_0b8bfe78f7_8
                        if value_152 is None:
                            raise PortableFault(1, None)
                        value_153 = value_152._value if not value_152._state else value_152.get()
                        value_154 = local_t2p_l400_502dc902b0_150
                        if value_154 is None:
                            raise PortableFault(1, None)
                        value_155 = value_154._value if not value_154._state else value_154.get()
                        value_156 = (value_155._fields[0].get() if value_155._addressed & (1 << 0) else value_155._fields[0])
                        value_157 = value_156 * 1048576.0
                        value_158 = local_t2p_l400_502dc902b0_150
                        if value_158 is None:
                            raise PortableFault(1, None)
                        value_159 = value_158._value if not value_158._state else value_158.get()
                        value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                        value_161 = value_160 * 1024.0
                        value_162 = value_157 + value_161
                        value_163 = local_t2p_l400_502dc902b0_150
                        if value_163 is None:
                            raise PortableFault(1, None)
                        value_164 = value_163._value if not value_163._state else value_163.get()
                        value_165 = (value_164._fields[2].get() if value_164._addressed & (1 << 2) else value_164._fields[2])
                        value_166 = value_162 + value_165
                        def value_167():
                            nonlocal local_t2p_l379_bc5cb47596_0, local_t2p_l380_2a14d53fa9_1, local_t2p_l381_1f63369ed3_2, local_t2p_l382_eec980ca0d_3, local_t2p_l387_4172b1a838_15, local_t2p_l391_0a6d4143c5_56, local_t2p_l392_0156687b58_71, local_t2p_l395_a63f6b0a08_94, local_t2p_l397_42544d1d8d_101
                            value_168 = local_t2p_l392_0156687b58_71
                            value_169 = local_t2p_l397_42544d1d8d_101
                            value_170 = local_t2p_l393_684f42a4bb_80
                            if value_170 is None:
                                raise PortableFault(1, None)
                            value_171 = value_170._value if not value_170._state else value_170.get()
                            value_172 = (value_171._fields[4].get() if value_171._addressed & (1 << 4) else value_171._fields[4])
                            value_173 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_Declaration_1647_ecb98acd84(value_168, value_169, value_172)
                            local_t2p_l401_708029a851_173 = _Cell(value_173)
                            value_175 = local_t2p_l401_708029a851_173
                            value_176 = value_175
                            value_177 = _Cell(value_176)
                            value_178 = _Vector([value_177], 1)
                            local_t2p_l402_f15f260e94_178 = _Cell(value_178)
                            value_180 = local_t2p_l402_f15f260e94_178
                            value_181 = value_180
                            return value_181
                        value_182 = value_167()
                        value_183 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("", value_166, value_182)
                        local_t2p_l403_6b35d8057f_183 = _Cell(value_183)
                        value_185 = local_t2p_l403_6b35d8057f_183
                        value_186 = value_185
                        value_187 = value_153.capacity
                        try:
                            value_153.cells.append(_Cell(value_186))
                            value_188 = len(value_153.cells)
                            value_153.capacity = value_187 if value_188 <= value_187 else max(value_188, max(1, value_187 * 2))
                            if value_153.capacity != value_187:
                                value_153.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_189 = local_t2p_l391_0a6d4143c5_56
                        value_190 = value_189 + 1.0
                        local_t2p_l391_0a6d4143c5_56 = value_190
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_191 = local_t2p_l387_4172b1a838_15
                value_192 = value_191 + 1.0
                local_t2p_l387_4172b1a838_15 = value_192
            except _Continue:
                continue
            except _Break:
                break
        value_193 = local_t2p_l379_bc5cb47596_0
        value_194 = local_t2p_l380_2a14d53fa9_1
        value_195 = local_t2p_l381_1f63369ed3_2
        if value_195 is None:
            raise PortableFault(1, None)
        value_196 = value_195._value if not value_195._state else value_195.get()
        value_197 = len(value_196.cells)
        value_198 = int(value_197) & ((1 << 64) - 1)
        value_199 = float(value_198)
        value_200 = value_199 > 0.0
        value_201 = value_200
        if value_200:
            value_202 = local_t2p_l381_1f63369ed3_2
            if value_202 is None:
                raise PortableFault(1, None)
            value_203 = value_202._value if not value_202._state else value_202.get()
            value_204 = 0.0
            if math.isnan(value_204):
                value_204 = 0
            elif math.isinf(value_204):
                value_204 = ((1 << 64) - 1) if value_204 > 0 else 0
            else:
                value_204 = int(value_204)
            value_205 = int(value_204) & ((1 << 64) - 1)
            if value_205 < 0 or value_205 >= len(value_203.cells):
                raise PortableFault(1, None)
            value_206 = value_203.cells[value_205]
            value_206 = value_206._value if not value_206._state else value_206.get()
            if value_206 is None:
                raise PortableFault(1, None)
            value_207 = value_206._value if not value_206._state else value_206.get()
            value_208 = (value_207._fields[2].get() if value_207._addressed & (1 << 2) else value_207._fields[2])
            if value_208 is None:
                raise PortableFault(1, None)
            value_209 = value_208._value if not value_208._state else value_208.get()
            value_210 = (value_209._fields[0].get() if value_209._addressed & (1 << 0) else value_209._fields[0])
            value_201 = value_210
        value_211 = local_t2p_l384_0b8bfe78f7_8
        value_212 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478(state, value_193, value_194, value_201, value_211, True)
        value_213 = local_t2p_l384_0b8bfe78f7_8
        return value_213
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a = False
def fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, local_t2p_l406_d8306e591d_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a"
    if not _by_value:
        local_t2p_l404_5f22ac6c13_0 = local_t2p_l404_5f22ac6c13_0._value if not local_t2p_l404_5f22ac6c13_0._state else local_t2p_l404_5f22ac6c13_0.get()
        local_t2p_l405_1e5446f27f_1 = local_t2p_l405_1e5446f27f_1._value if not local_t2p_l405_1e5446f27f_1._state else local_t2p_l405_1e5446f27f_1.get()
        local_t2p_l406_d8306e591d_2 = local_t2p_l406_d8306e591d_2._value if not local_t2p_l406_d8306e591d_2._state else local_t2p_l406_d8306e591d_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a = True
    try:
        value_4 = local_t2p_l404_5f22ac6c13_0
        value_5 = value_4 == ""
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l404_5f22ac6c13_0
            value_8 = value_7 == "auto"
            value_6 = value_8
        if value_6:
            value_9 = local_t2p_l406_d8306e591d_2
            return value_9
        else:
            pass
        value_10 = local_t2p_l404_5f22ac6c13_0
        value_11 = value_10 == "0"
        if value_11:
            return 0.0
        else:
            pass
        value_12 = local_t2p_l404_5f22ac6c13_0
        value_13 = value_12.encode('utf-16-le')
        def value_14(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_15 = value_14(value_13)
        local_t2p_l407_abe4c55afc_15 = _Cell(value_15)
        value_17 = local_t2p_l407_abe4c55afc_15
        value_18 = value_17
        local_t2p_l408_0278637f05_18 = value_18
        value_20 = local_t2p_l408_0278637f05_18
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = len(value_21.cells)
        value_23 = int(value_22) & ((1 << 64) - 1)
        value_24 = float(value_23)
        local_t2p_l409_9f61996219_24 = value_24
        value_26 = -(1.0)
        local_t2p_l410_988862de5b_26 = value_26
        local_t2p_l411_d1da75cbbd_27 = 0.0
        value_29 = local_t2p_l409_9f61996219_24
        value_30 = value_29 > 1.0
        value_31 = value_30
        if value_30:
            value_32 = local_t2p_l408_0278637f05_18
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = local_t2p_l409_9f61996219_24
            value_35 = value_34 - 1.0
            value_36 = value_35
            if math.isnan(value_36):
                value_36 = 0
            elif math.isinf(value_36):
                value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
            else:
                value_36 = int(value_36)
            value_37 = int(value_36) & ((1 << 64) - 1)
            if value_37 < 0 or value_37 >= len(value_33.cells):
                raise PortableFault(1, None)
            value_38 = value_33.cells[value_37]
            value_38 = value_38._value if not value_38._state else value_38.get()
            value_39 = value_38 == 37.0
            value_31 = value_39
        if value_31:
            value_40 = local_t2p_l405_1e5446f27f_1
            local_t2p_l410_988862de5b_26 = value_40
            local_t2p_l411_d1da75cbbd_27 = 1.0
        else:
            pass
        value_41 = local_t2p_l409_9f61996219_24
        value_42 = value_41 > 2.0
        value_43 = value_42
        if value_42:
            value_44 = local_t2p_l408_0278637f05_18
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = local_t2p_l409_9f61996219_24
            value_47 = value_46 - 2.0
            value_48 = value_47
            if math.isnan(value_48):
                value_48 = 0
            elif math.isinf(value_48):
                value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
            else:
                value_48 = int(value_48)
            value_49 = int(value_48) & ((1 << 64) - 1)
            if value_49 < 0 or value_49 >= len(value_45.cells):
                raise PortableFault(1, None)
            value_50 = value_45.cells[value_49]
            value_50 = value_50._value if not value_50._state else value_50.get()
            value_51 = value_50 == 112.0
            value_43 = value_51
        value_52 = value_43
        if value_43:
            value_53 = local_t2p_l408_0278637f05_18
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = local_t2p_l409_9f61996219_24
            value_56 = value_55 - 1.0
            value_57 = value_56
            if math.isnan(value_57):
                value_57 = 0
            elif math.isinf(value_57):
                value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
            else:
                value_57 = int(value_57)
            value_58 = int(value_57) & ((1 << 64) - 1)
            if value_58 < 0 or value_58 >= len(value_54.cells):
                raise PortableFault(1, None)
            value_59 = value_54.cells[value_58]
            value_59 = value_59._value if not value_59._state else value_59.get()
            value_60 = value_59 == 120.0
            value_52 = value_60
        if value_52:
            local_t2p_l410_988862de5b_26 = 1.0
            local_t2p_l411_d1da75cbbd_27 = 2.0
        else:
            pass
        value_61 = local_t2p_l410_988862de5b_26
        value_62 = value_61 < 0.0
        if value_62:
            value_63 = -(1.0)
            return value_63
        else:
            pass
        value_64 = local_t2p_l408_0278637f05_18
        if value_64 is None:
            raise PortableFault(1, None)
        value_65 = value_64._value if not value_64._state else value_64.get()
        value_66 = 0.0
        if math.isnan(value_66):
            value_66 = 0
        elif math.isinf(value_66):
            value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
        else:
            value_66 = int(value_66)
        value_67 = int(value_66) & ((1 << 64) - 1)
        value_68 = local_t2p_l409_9f61996219_24
        value_69 = local_t2p_l411_d1da75cbbd_27
        value_70 = value_68 - value_69
        value_71 = value_70
        if math.isnan(value_71):
            value_71 = 0
        elif math.isinf(value_71):
            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
        else:
            value_71 = int(value_71)
        value_72 = int(value_71) & ((1 << 64) - 1)
        if value_67 < 0 or value_72 < value_67 or value_72 > len(value_65.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_73 = bytearray()
        for value_74 in range(value_67, value_72):
            value_75 = value_65.cells[value_74]
            value_75 = value_75._value if not value_75._state else value_75.get()
            if not (0 <= value_75 <= 65535) or int(value_75) != value_75:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_76 = int(value_75)
            value_73.append(value_76 & 255)
            value_73.append(value_76 >> 8)
        try:
            value_77 = value_73.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_77, True)
        value_79 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_78, True)
        local_t2p_l412_d6f2a82f83_79 = value_79
        value_81 = local_t2p_l412_d6f2a82f83_79
        value_82 = value_81 >= 0.0
        if value_82:
            value_84 = local_t2p_l412_d6f2a82f83_79
            value_85 = local_t2p_l410_988862de5b_26
            value_86 = value_84 * value_85
            value_87 = local_t2p_l411_d1da75cbbd_27
            value_88 = value_87 == 1.0
            if value_88:
                value_89 = 100.0
            else:
                value_89 = 1.0
            if value_89 == 0.0:
                value_90 = float('nan') if value_86 == 0.0 or math.isnan(value_86) else math.copysign(float('inf'), value_86 * math.copysign(1.0, value_89))
            else:
                value_90 = value_86 / value_89
            value_83 = value_90
        else:
            value_91 = -(1.0)
            value_83 = value_91
        return value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790(state, local_t2p_l508_c00033ee7a_0, local_t2p_l509_30ff9f5cf5_1, local_t2p_l510_f728cb540b_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790"
    if not _by_value:
        local_t2p_l508_c00033ee7a_0 = local_t2p_l508_c00033ee7a_0._value if not local_t2p_l508_c00033ee7a_0._state else local_t2p_l508_c00033ee7a_0.get()
        local_t2p_l509_30ff9f5cf5_1 = local_t2p_l509_30ff9f5cf5_1._value if not local_t2p_l509_30ff9f5cf5_1._state else local_t2p_l509_30ff9f5cf5_1.get()
        local_t2p_l510_f728cb540b_2 = local_t2p_l510_f728cb540b_2._value if not local_t2p_l510_f728cb540b_2._state else local_t2p_l510_f728cb540b_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790, unit_6246d272c105, unit_9d7bd3f8a7be, unit_c5fed1039dd5, unit_f3e69b8f1871, unit_f6a110660695
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_9 as unit_9d7bd3f8a7be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_d as unit_f6a110660695
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790 = True
    try:
        value_4 = local_t2p_l508_c00033ee7a_0
        value_5 = local_t2p_l509_30ff9f5cf5_1
        value_6 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, value_4, value_5, True)
        local_t2p_l511_fda375da5f_6 = value_6
        value_8 = local_t2p_l510_f728cb540b_2
        value_9 = value_8.tag
        value_10 = value_9 == 4
        if value_10:
            local_t2p_l512_06d1e42187_10 = 0.0
            while True:
                value_12 = local_t2p_l512_06d1e42187_10
                value_13 = local_t2p_l511_fda375da5f_6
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
                    value_20 = local_t2p_l512_06d1e42187_10
                    local_t2p_l513_e75f8ec5d5_20 = value_20
                    value_22 = local_t2p_l513_e75f8ec5d5_20
                    value_23 = value_22 == 0.0
                    if value_23:
                        value_24 = "0"
                    else:
                        value_25 = local_t2p_l513_e75f8ec5d5_20
                        value_26 = _t2p_float_text(value_25, 64, "Decimal")
                        value_24 = value_26
                    value_27 = value_24
                    value_28 = "" + value_27
                    value_29 = local_t2p_l510_f728cb540b_2
                    if value_29.tag != 4:
                        raise PortableFault(1, None)
                    value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
                    value_31 = value_28 == value_30
                    if value_31:
                        value_32 = local_t2p_l511_fda375da5f_6
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32._value if not value_32._state else value_32.get()
                        value_34 = local_t2p_l512_06d1e42187_10
                        value_35 = value_34
                        if math.isnan(value_35):
                            value_35 = 0
                        elif math.isinf(value_35):
                            value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                        else:
                            value_35 = int(value_35)
                        value_36 = int(value_35) & ((1 << 64) - 1)
                        if value_36 < 0 or value_36 >= len(value_33.cells):
                            raise PortableFault(1, None)
                        value_37 = value_33.cells[value_36]
                        value_37 = value_37._value if not value_37._state else value_37.get()
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37._value if not value_37._state else value_37.get()
                        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_39, True)
                        return value_40
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_41 = local_t2p_l512_06d1e42187_10
                    value_42 = value_41 + 1.0
                    local_t2p_l512_06d1e42187_10 = value_42
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_43 = local_t2p_l510_f728cb540b_2
        value_44 = value_43.tag
        value_45 = value_44 == 4
        if value_45:
            local_t2p_l514_a1b60fd3d9_45 = 0.0
            while True:
                value_47 = local_t2p_l514_a1b60fd3d9_45
                value_48 = local_t2p_l508_c00033ee7a_0
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = (value_49._fields[2].get() if value_49._addressed & (1 << 2) else value_49._fields[2])
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = len(value_51.cells)
                value_53 = int(value_52) & ((1 << 64) - 1)
                value_54 = float(value_53)
                value_55 = value_47 < value_54
                value_56 = value_55
                if not value_56:
                    break
                try:
                    value_57 = local_t2p_l508_c00033ee7a_0
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = (value_58._fields[2].get() if value_58._addressed & (1 << 2) else value_58._fields[2])
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59._value if not value_59._state else value_59.get()
                    value_61 = local_t2p_l514_a1b60fd3d9_45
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
                    value_65 = local_t2p_l510_f728cb540b_2
                    if value_65.tag != 4:
                        raise PortableFault(1, None)
                    value_66 = (value_65._payload[0] if type(value_65._payload) is tuple else value_65._payload[0].get())
                    value_67 = value_64 == value_66
                    if value_67:
                        value_68 = local_t2p_l511_fda375da5f_6
                        value_69 = local_t2p_l510_f728cb540b_2
                        if value_69.tag != 4:
                            raise PortableFault(1, None)
                        value_70 = (value_69._payload[0] if type(value_69._payload) is tuple else value_69._payload[0].get())
                        value_71 = unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_cssName_11753____a87eb0678c(state, value_70, True)
                        value_72 = unit_f6a110660695.fn_t2p_rt_browser_style_ts_namedValue_10027_253a800ef9(state, value_68, value_71, True)
                        value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_72, True)
                        return value_73
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_74 = local_t2p_l514_a1b60fd3d9_45
                    value_75 = value_74 + 1.0
                    local_t2p_l514_a1b60fd3d9_45 = value_75
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_76
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6(state, local_t2p_l723_b1605f31d7_0, local_t2p_l724_f6c3da6884_1, local_t2p_l725_4c74794d5e_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6"
    if not _by_value:
        local_t2p_l723_b1605f31d7_0 = local_t2p_l723_b1605f31d7_0._value if not local_t2p_l723_b1605f31d7_0._state else local_t2p_l723_b1605f31d7_0.get()
        local_t2p_l724_f6c3da6884_1 = local_t2p_l724_f6c3da6884_1._value if not local_t2p_l724_f6c3da6884_1._state else local_t2p_l724_f6c3da6884_1.get()
        local_t2p_l725_4c74794d5e_2 = local_t2p_l725_4c74794d5e_2._value if not local_t2p_l725_4c74794d5e_2._state else local_t2p_l725_4c74794d5e_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6, unit_98bdfc8f3ce0, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6 = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l726_e7c44aaf9c_4 = _Cell(value_4)
        value_6 = local_t2p_l726_e7c44aaf9c_4
        value_7 = value_6
        local_t2p_l727_e2574c6b2b_7 = value_7
        local_t2p_l728_caa1846780_8 = 0.0
        while True:
            value_10 = local_t2p_l728_caa1846780_8
            value_11 = local_t2p_l724_f6c3da6884_1
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = len(value_12.cells)
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = value_10 < value_15
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l727_e2574c6b2b_7
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l724_f6c3da6884_1
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l728_caa1846780_8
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
                value_26 = unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43(state, value_25, True)
                value_27 = value_19.capacity
                try:
                    value_19.cells.append(_Cell(value_26))
                    value_28 = len(value_19.cells)
                    value_19.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
                    if value_19.capacity != value_27:
                        value_19.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_29 = local_t2p_l728_caa1846780_8
                value_30 = value_29 + 1.0
                local_t2p_l728_caa1846780_8 = value_30
            except _Continue:
                continue
            except _Break:
                break
        value_31 = local_t2p_l723_b1605f31d7_0
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = local_t2p_l724_f6c3da6884_1
        value_34 = local_t2p_l727_e2574c6b2b_7
        value_35 = local_t2p_l725_4c74794d5e_2
        value_36 = _Vector([], 0)
        local_t2p_l729_b24802e782_36 = _Cell(value_36)
        value_38 = local_t2p_l729_b24802e782_36
        value_39 = value_38
        value_40 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_LiveRule_46168___7649426a62(value_33, value_34, value_35, False, value_39)
        local_t2p_l730_a369769739_40 = _Cell(value_40)
        value_42 = local_t2p_l730_a369769739_40
        value_43 = value_42
        value_44 = value_32.capacity
        try:
            value_32.cells.append(_Cell(value_43))
            value_45 = len(value_32.cells)
            value_32.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
            if value_32.capacity != value_44:
                value_32.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value
