# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86 = False
def fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86 = True
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l0_f2d30b3280_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = local_t2p_l0_f2d30b3280_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
        value_12 = local_t2p_l1_135d58562b_1
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_browser_members_ts_t2p_static_fn__e0102d7bbd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = value_15.clone() if value_15 is not None else None
                value_17 = _Cell(value_16)
                return value_14(value_17)
            return _Function(fn_t2p_rt_browser_members_ts_t2p_static_fn__e0102d7bbd, invoke, clone, state._function_code(fn_t2p_rt_browser_members_ts_t2p_static_fn__e0102d7bbd), (state, capture0,))
        value_18 = value_14(value_13)
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_5, value_8, value_11, False, True, value_18, True)
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be = False
def fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2, local_t2p_l5_b0cb50bf84_3, local_t2p_l6_67104717c4_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
        local_t2p_l4_683efe3e44_2 = local_t2p_l4_683efe3e44_2._value if not local_t2p_l4_683efe3e44_2._state else local_t2p_l4_683efe3e44_2.get()
        local_t2p_l5_b0cb50bf84_3 = local_t2p_l5_b0cb50bf84_3._value if not local_t2p_l5_b0cb50bf84_3._state else local_t2p_l5_b0cb50bf84_3.get()
        local_t2p_l6_67104717c4_4 = local_t2p_l6_67104717c4_4._value if not local_t2p_l6_67104717c4_4._state else local_t2p_l6_67104717c4_4.get()
    global _linked_fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be, unit_3e8550d7330a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be = True
    try:
        value_6 = local_t2p_l3_4724bf89c3_1
        value_7 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domProper_6fffc10900(state, value_6, True)
        local_t2p_l7_cf2c831fd4_7 = value_7
        local_t2p_l8_73d7c64049_8 = 0.0
        while True:
            value_10 = local_t2p_l8_73d7c64049_8
            value_11 = local_t2p_l7_cf2c831fd4_7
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
                value_18 = local_t2p_l7_cf2c831fd4_7
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l8_73d7c64049_8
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
                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                value_26 = not (value_25)
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l7_cf2c831fd4_7
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l8_73d7c64049_8
                    value_31 = value_30
                    if math.isnan(value_31):
                        value_31 = 0
                    elif math.isinf(value_31):
                        value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                    else:
                        value_31 = int(value_31)
                    value_32 = int(value_31) & ((1 << 64) - 1)
                    if value_32 < 0 or value_32 >= len(value_29.cells):
                        raise PortableFault(1, None)
                    value_33 = value_29.cells[value_32]
                    value_33 = value_33._value if not value_33._state else value_33.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                    value_36 = local_t2p_l4_683efe3e44_2
                    value_37 = value_35 == value_36
                    value_27 = value_37
                if value_27:
                    value_38 = local_t2p_l7_cf2c831fd4_7
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = local_t2p_l8_73d7c64049_8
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
                    local_t2p_l9_48b1474cb7_43 = value_43
                    value_45 = local_t2p_l5_b0cb50bf84_3
                    value_46 = value_45 == "get"
                    if value_46:
                        value_48 = local_t2p_l9_48b1474cb7_43
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48._value if not value_48._state else value_48.get()
                        value_50 = (value_49._fields[9].get() if value_49._addressed & (1 << 9) else value_49._fields[9])
                        value_47 = value_50
                    else:
                        value_51 = local_t2p_l5_b0cb50bf84_3
                        value_52 = value_51 == "set"
                        if value_52:
                            value_54 = local_t2p_l9_48b1474cb7_43
                            if value_54 is None:
                                raise PortableFault(1, None)
                            value_55 = value_54._value if not value_54._state else value_54.get()
                            value_56 = (value_55._fields[10].get() if value_55._addressed & (1 << 10) else value_55._fields[10])
                            value_53 = value_56
                        else:
                            value_57 = local_t2p_l9_48b1474cb7_43
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57._value if not value_57._state else value_57.get()
                            value_59 = (value_58._fields[8].get() if value_58._addressed & (1 << 8) else value_58._fields[8])
                            value_53 = value_59
                        value_47 = value_53
                    local_t2p_l10_bfb1783f2d_59 = value_47
                    value_61 = local_t2p_l10_bfb1783f2d_59
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61._value if not value_61._state else value_61.get()
                    value_63 = (value_62._fields[4].get() if value_62._addressed & (1 << 4) else value_62._fields[4])
                    value_64 = value_63 < 0.0
                    if value_64:
                        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original browser callable descriptor missing", True)
                        return value_65
                    else:
                        pass
                    value_66 = local_t2p_l10_bfb1783f2d_59
                    value_67 = local_t2p_l6_67104717c4_4
                    value_68 = fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86(state, value_66, value_67, True)
                    local_t2p_l11_3de17e38ad_68 = value_68
                    value_70 = local_t2p_l2_2f5406a576_0
                    value_71 = value_70.tag
                    value_72 = value_71 == 7
                    if value_72:
                        local_t2p_l12_ce5cecb714_72 = 0.0
                        while True:
                            value_74 = local_t2p_l12_ce5cecb714_72
                            value_75 = local_t2p_l2_2f5406a576_0
                            if value_75.tag != 7:
                                raise PortableFault(1, None)
                            value_76 = (value_75._payload[0] if type(value_75._payload) is tuple else value_75._payload[0].get())
                            if value_76 is None:
                                raise PortableFault(1, None)
                            value_77 = value_76._value if not value_76._state else value_76.get()
                            value_78 = (value_77._fields[3].get() if value_77._addressed & (1 << 3) else value_77._fields[3])
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78._value if not value_78._state else value_78.get()
                            value_80 = len(value_79.cells)
                            value_81 = int(value_80) & ((1 << 64) - 1)
                            value_82 = float(value_81)
                            value_83 = value_74 < value_82
                            value_84 = value_83
                            if not value_84:
                                break
                            try:
                                def value_85():
                                    nonlocal local_t2p_l12_ce5cecb714_72, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2, local_t2p_l5_b0cb50bf84_3, local_t2p_l6_67104717c4_4, local_t2p_l8_73d7c64049_8
                                    value_86 = local_t2p_l2_2f5406a576_0
                                    if value_86.tag != 7:
                                        raise PortableFault(1, None)
                                    value_87 = (value_86._payload[0] if type(value_86._payload) is tuple else value_86._payload[0].get())
                                    if value_87 is None:
                                        raise PortableFault(1, None)
                                    value_88 = value_87._value if not value_87._state else value_87.get()
                                    value_89 = (value_88._fields[3].get() if value_88._addressed & (1 << 3) else value_88._fields[3])
                                    if value_89 is None:
                                        raise PortableFault(1, None)
                                    value_90 = value_89._value if not value_89._state else value_89.get()
                                    value_91 = local_t2p_l12_ce5cecb714_72
                                    value_92 = value_91
                                    if math.isnan(value_92):
                                        value_92 = 0
                                    elif math.isinf(value_92):
                                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                    else:
                                        value_92 = int(value_92)
                                    value_93 = int(value_92) & ((1 << 64) - 1)
                                    if value_93 < 0 or value_93 >= len(value_90.cells):
                                        raise PortableFault(1, None)
                                    value_94 = value_90.cells[value_93]
                                    value_94 = value_94._value if not value_94._state else value_94.get()
                                    local_t2p_l13_7c5e0b83ce_94 = value_94
                                    value_96 = local_t2p_l13_7c5e0b83ce_94
                                    if value_96 is None:
                                        raise PortableFault(1, None)
                                    value_97 = value_96._value if not value_96._state else value_96.get()
                                    value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                                    value_99 = value_98.tag
                                    value_100 = value_99 == 4
                                    value_101 = value_100
                                    if value_100:
                                        value_102 = local_t2p_l13_7c5e0b83ce_94
                                        if value_102 is None:
                                            raise PortableFault(1, None)
                                        value_103 = value_102._value if not value_102._state else value_102.get()
                                        value_104 = (value_103._fields[0].get() if value_103._addressed & (1 << 0) else value_103._fields[0])
                                        if value_104.tag != 4:
                                            raise PortableFault(1, None)
                                        value_105 = (value_104._payload[0] if type(value_104._payload) is tuple else value_104._payload[0].get())
                                        value_106 = local_t2p_l4_683efe3e44_2
                                        value_107 = value_105 == value_106
                                        value_101 = value_107
                                    if value_101:
                                        value_108 = local_t2p_l5_b0cb50bf84_3
                                        value_109 = value_108 == "get"
                                        if value_109:
                                            value_110 = None
                                            try:
                                                value_112 = local_t2p_l13_7c5e0b83ce_94
                                                if value_112 is None:
                                                    raise PortableFault(1, None)
                                                value_113 = value_112._value if not value_112._state else value_112.get()
                                                value_111 = value_113
                                            except PortableFault as value_114:
                                                value_110 = value_114
                                                value_111 = None
                                            value_115 = local_t2p_l11_3de17e38ad_68
                                            if value_110 is not None:
                                                raise value_110
                                            value_111._cell(2).value = value_115
                                        else:
                                            value_116 = local_t2p_l5_b0cb50bf84_3
                                            value_117 = value_116 == "set"
                                            if value_117:
                                                value_118 = None
                                                try:
                                                    value_120 = local_t2p_l13_7c5e0b83ce_94
                                                    if value_120 is None:
                                                        raise PortableFault(1, None)
                                                    value_121 = value_120._value if not value_120._state else value_120.get()
                                                    value_119 = value_121
                                                except PortableFault as value_122:
                                                    value_118 = value_122
                                                    value_119 = None
                                                value_123 = local_t2p_l11_3de17e38ad_68
                                                if value_118 is not None:
                                                    raise value_118
                                                value_119._cell(3).value = value_123
                                            else:
                                                value_124 = None
                                                try:
                                                    value_126 = local_t2p_l13_7c5e0b83ce_94
                                                    if value_126 is None:
                                                        raise PortableFault(1, None)
                                                    value_127 = value_126._value if not value_126._state else value_126.get()
                                                    value_125 = value_127
                                                except PortableFault as value_128:
                                                    value_124 = value_128
                                                    value_125 = None
                                                value_129 = local_t2p_l11_3de17e38ad_68
                                                if value_124 is not None:
                                                    raise value_124
                                                value_125._cell(1).value = value_129
                                        value_130 = None
                                        try:
                                            value_132 = local_t2p_l13_7c5e0b83ce_94
                                            if value_132 is None:
                                                raise PortableFault(1, None)
                                            value_133 = value_132._value if not value_132._state else value_132.get()
                                            value_131 = value_133
                                        except PortableFault as value_134:
                                            value_130 = value_134
                                            value_131 = None
                                        if value_130 is not None:
                                            raise value_130
                                        value_131._cell(8).value = ""
                                        value_135 = local_t2p_l11_3de17e38ad_68
                                        return (value_135,)
                                    else:
                                        pass
                                _forwarded = value_85()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_136():
                                    nonlocal local_t2p_l12_ce5cecb714_72, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2, local_t2p_l5_b0cb50bf84_3, local_t2p_l6_67104717c4_4, local_t2p_l8_73d7c64049_8
                                    value_137 = local_t2p_l12_ce5cecb714_72
                                    value_138 = value_137 + 1.0
                                    local_t2p_l12_ce5cecb714_72 = value_138
                                value_136()
                            except _Continue:
                                continue
                            except _Break:
                                break
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_139 = local_t2p_l8_73d7c64049_8
                value_140 = value_139 + 1.0
                local_t2p_l8_73d7c64049_8 = value_140
            except _Continue:
                continue
            except _Break:
                break
        value_141 = local_t2p_l3_4724bf89c3_1
        value_142 = "t2p: browser member requires its original descriptor: " + value_141
        value_143 = value_142 + "."
        value_144 = local_t2p_l4_683efe3e44_2
        value_145 = value_143 + value_144
        value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_145, True)
        return value_146
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_members_ts_t2p_static_fn__e0102d7bbd(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, local_t2p_l18_8601e4b9fd_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_members_ts_t2p_static_fn__e0102d7bbd"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l17_abcbcd630c_3 = local_t2p_l17_abcbcd630c_3._value if not local_t2p_l17_abcbcd630c_3._state else local_t2p_l17_abcbcd630c_3.get()
        local_t2p_l18_8601e4b9fd_4 = local_t2p_l18_8601e4b9fd_4._value if not local_t2p_l18_8601e4b9fd_4._state else local_t2p_l18_8601e4b9fd_4.get()
    try:
        value_6 = local_t2p_l14_1e0578a88a_0
        value_7 = local_t2p_l17_abcbcd630c_3
        value_8 = local_t2p_l18_8601e4b9fd_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_9 = value_6.invoke(value_7, value_8)
        return value_9
        return None
    except _Return as returned:
        return returned.value
