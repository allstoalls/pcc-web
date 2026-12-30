# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773 = False
def fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773 = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = value_4 >= 0.0
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l0_f2d30b3280_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
            value_10 = value_9 <= 4294967295.0
            value_6 = value_10
        value_11 = not (value_6)
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l0_f2d30b3280_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
            if 1.0 == 0.0:
                value_16 = float('nan')
            else:
                try:
                    value_16 = math.fmod(value_15, 1.0)
                except ValueError:
                    value_16 = float('nan')
            value_17 = value_16 != 0.0
            value_12 = value_17
        value_18 = value_12
        if not value_12:
            value_19 = local_t2p_l0_f2d30b3280_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
            value_22 = value_21 >= 0.0
            value_23 = value_22
            if value_22:
                value_24 = local_t2p_l0_f2d30b3280_0
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                value_27 = value_26 <= 2147483647.0
                value_23 = value_27
            value_28 = not (value_23)
            value_18 = value_28
        value_29 = value_18
        if not value_18:
            value_30 = local_t2p_l0_f2d30b3280_0
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
            if 1.0 == 0.0:
                value_33 = float('nan')
            else:
                try:
                    value_33 = math.fmod(value_32, 1.0)
                except ValueError:
                    value_33 = float('nan')
            value_34 = value_33 != 0.0
            value_29 = value_34
        if value_29:
            value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser interval phase requires exact signed63 clock words", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe = False
def fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe(state, local_t2p_l1_135d58562b_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        value_3 = value_2 >= 0.0
        value_4 = value_3
        if value_3:
            value_5 = local_t2p_l1_135d58562b_0
            value_6 = value_5 <= 2147483647.0
            value_4 = value_6
        value_7 = not (value_4)
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l1_135d58562b_0
            if 1.0 == 0.0:
                value_10 = float('nan')
            else:
                try:
                    value_10 = math.fmod(value_9, 1.0)
                except ValueError:
                    value_10 = float('nan')
            value_11 = value_10 != 0.0
            value_8 = value_11
        if value_8:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser interval phase requires a normalized signed32 delay", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5 = False
def fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    global _linked_fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5, unit_8e554d95005e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5 = True
    try:
        value_3 = local_t2p_l3_4724bf89c3_1
        if 4294967296.0 == 0.0:
            value_4 = float('nan')
        else:
            try:
                value_4 = math.fmod(value_3, 4294967296.0)
            except ValueError:
                value_4 = float('nan')
        local_t2p_l4_683efe3e44_4 = value_4
        value_6 = local_t2p_l2_2f5406a576_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = local_t2p_l4_683efe3e44_4
        value_10 = value_8 + value_9
        local_t2p_l5_b0cb50bf84_10 = value_10
        value_12 = local_t2p_l5_b0cb50bf84_10
        if 4294967296.0 == 0.0:
            value_13 = float('nan')
        else:
            try:
                value_13 = math.fmod(value_12, 4294967296.0)
            except ValueError:
                value_13 = float('nan')
        local_t2p_l6_67104717c4_13 = value_13
        value_15 = local_t2p_l2_2f5406a576_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = local_t2p_l3_4724bf89c3_1
        value_19 = local_t2p_l4_683efe3e44_4
        value_20 = value_18 - value_19
        if 4294967296.0 == 0.0:
            value_21 = float('nan') if value_20 == 0.0 or math.isnan(value_20) else math.copysign(float('inf'), value_20 * math.copysign(1.0, 4294967296.0))
        else:
            value_21 = value_20 / 4294967296.0
        value_22 = value_17 + value_21
        value_23 = local_t2p_l5_b0cb50bf84_10
        value_24 = local_t2p_l6_67104717c4_13
        value_25 = value_23 - value_24
        if 4294967296.0 == 0.0:
            value_26 = float('nan') if value_25 == 0.0 or math.isnan(value_25) else math.copysign(float('inf'), value_25 * math.copysign(1.0, 4294967296.0))
        else:
            value_26 = value_25 / 4294967296.0
        value_27 = value_22 + value_26
        local_t2p_l7_cf2c831fd4_27 = value_27
        value_29 = local_t2p_l7_cf2c831fd4_27
        value_30 = value_29 > 2147483647.0
        if value_30:
            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser interval phase exceeds the monotonic clock range", True)
            value_32 = local_t2p_l2_2f5406a576_0
            return value_32
        else:
            pass
        value_33 = local_t2p_l6_67104717c4_13
        value_34 = local_t2p_l7_cf2c831fd4_27
        value_35 = unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(value_33, value_34)
        local_t2p_l8_73d7c64049_35 = _Cell(value_35)
        value_37 = local_t2p_l8_73d7c64049_35
        value_38 = value_37
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de = False
def fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
        local_t2p_l10_bfb1783f2d_1 = local_t2p_l10_bfb1783f2d_1._value if not local_t2p_l10_bfb1783f2d_1._state else local_t2p_l10_bfb1783f2d_1.get()
        local_t2p_l11_3de17e38ad_2 = local_t2p_l11_3de17e38ad_2._value if not local_t2p_l11_3de17e38ad_2._state else local_t2p_l11_3de17e38ad_2.get()
        local_t2p_l12_ce5cecb714_3 = local_t2p_l12_ce5cecb714_3._value if not local_t2p_l12_ce5cecb714_3._state else local_t2p_l12_ce5cecb714_3.get()
    global _linked_fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de = True
    try:
        value_5 = local_t2p_l9_48b1474cb7_0
        value_6 = fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773(state, value_5, True)
        value_7 = local_t2p_l10_bfb1783f2d_1
        value_8 = fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773(state, value_7, True)
        value_9 = local_t2p_l11_3de17e38ad_2
        value_10 = fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe(state, value_9, True)
        value_11 = local_t2p_l12_ce5cecb714_3
        value_12 = fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe(state, value_11, True)
        value_13 = local_t2p_l12_ce5cecb714_3
        value_14 = local_t2p_l11_3de17e38ad_2
        value_15 = value_13 < value_14
        if value_15:
            value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser interval phase cannot shorten its selected period", True)
            value_17 = local_t2p_l10_bfb1783f2d_1
            return value_17
        else:
            pass
        value_18 = local_t2p_l10_bfb1783f2d_1
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
        value_21 = local_t2p_l9_48b1474cb7_0
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
        value_24 = value_20 < value_23
        value_25 = value_24
        if not value_24:
            value_26 = local_t2p_l10_bfb1783f2d_1
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
            value_29 = local_t2p_l9_48b1474cb7_0
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
            value_32 = value_28 == value_31
            value_33 = value_32
            if value_32:
                value_34 = local_t2p_l10_bfb1783f2d_1
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                value_37 = local_t2p_l9_48b1474cb7_0
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                value_40 = value_36 < value_39
                value_33 = value_40
            value_25 = value_33
        if value_25:
            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser interval phase cannot fire before its current deadline", True)
            value_42 = local_t2p_l10_bfb1783f2d_1
            return value_42
        else:
            pass
        value_43 = local_t2p_l11_3de17e38ad_2
        value_44 = value_43 == 0.0
        if value_44:
            value_45 = local_t2p_l10_bfb1783f2d_1
            value_46 = local_t2p_l12_ce5cecb714_3
            value_47 = value_46 * 1000000.0
            value_48 = fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5(state, value_45, value_47, True)
            return value_48
        else:
            pass
        value_49 = local_t2p_l11_3de17e38ad_2
        value_50 = value_49 * 1000000.0
        local_t2p_l13_7c5e0b83ce_50 = value_50
        value_52 = local_t2p_l10_bfb1783f2d_1
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
        value_55 = local_t2p_l9_48b1474cb7_0
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
        value_58 = value_54 - value_57
        local_t2p_l14_1e0578a88a_58 = value_58
        value_60 = local_t2p_l10_bfb1783f2d_1
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
        value_63 = local_t2p_l9_48b1474cb7_0
        if value_63 is None:
            raise PortableFault(1, None)
        value_64 = value_63._value if not value_63._state else value_63.get()
        value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
        value_66 = value_62 - value_65
        local_t2p_l15_c11a0aeb31_66 = value_66
        value_68 = local_t2p_l14_1e0578a88a_58
        value_69 = value_68 < 0.0
        if value_69:
            value_70 = local_t2p_l14_1e0578a88a_58
            value_71 = value_70 + 4294967296.0
            local_t2p_l14_1e0578a88a_58 = value_71
            value_72 = local_t2p_l15_c11a0aeb31_66
            value_73 = value_72 - 1.0
            local_t2p_l15_c11a0aeb31_66 = value_73
        else:
            pass
        value_74 = local_t2p_l15_c11a0aeb31_66
        value_75 = local_t2p_l13_7c5e0b83ce_50
        if value_75 == 0.0:
            value_76 = float('nan')
        else:
            try:
                value_76 = math.fmod(value_74, value_75)
            except ValueError:
                value_76 = float('nan')
        local_t2p_l16_0ee134e0ea_76 = value_76
        local_t2p_l17_abcbcd630c_77 = 2147483648.0
        local_t2p_l18_8601e4b9fd_78 = 0.0
        while True:
            value_80 = local_t2p_l18_8601e4b9fd_78
            value_81 = value_80 < 32.0
            value_82 = value_81
            if not value_82:
                break
            try:
                local_t2p_l19_4c1a73dcb3_82 = 0.0
                value_84 = local_t2p_l14_1e0578a88a_58
                value_85 = local_t2p_l17_abcbcd630c_77
                value_86 = value_84 >= value_85
                if value_86:
                    value_87 = local_t2p_l14_1e0578a88a_58
                    value_88 = local_t2p_l17_abcbcd630c_77
                    value_89 = value_87 - value_88
                    local_t2p_l14_1e0578a88a_58 = value_89
                    local_t2p_l19_4c1a73dcb3_82 = 1.0
                else:
                    pass
                value_90 = local_t2p_l16_0ee134e0ea_76
                value_91 = value_90 * 2.0
                value_92 = local_t2p_l19_4c1a73dcb3_82
                value_93 = value_91 + value_92
                value_94 = local_t2p_l13_7c5e0b83ce_50
                if value_94 == 0.0:
                    value_95 = float('nan')
                else:
                    try:
                        value_95 = math.fmod(value_93, value_94)
                    except ValueError:
                        value_95 = float('nan')
                local_t2p_l16_0ee134e0ea_76 = value_95
                value_96 = local_t2p_l17_abcbcd630c_77
                if 2.0 == 0.0:
                    value_97 = float('nan') if value_96 == 0.0 or math.isnan(value_96) else math.copysign(float('inf'), value_96 * math.copysign(1.0, 2.0))
                else:
                    value_97 = value_96 / 2.0
                local_t2p_l17_abcbcd630c_77 = value_97
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_98 = local_t2p_l18_8601e4b9fd_78
                value_99 = value_98 + 1.0
                local_t2p_l18_8601e4b9fd_78 = value_99
            except _Continue:
                continue
            except _Break:
                break
        value_100 = local_t2p_l13_7c5e0b83ce_50
        if 20.0 == 0.0:
            value_101 = float('nan') if value_100 == 0.0 or math.isnan(value_100) else math.copysign(float('inf'), value_100 * math.copysign(1.0, 20.0))
        else:
            value_101 = value_100 / 20.0
        local_t2p_l20_414de710bd_101 = value_101
        value_103 = local_t2p_l16_0ee134e0ea_76
        value_104 = local_t2p_l20_414de710bd_101
        value_105 = value_103 + value_104
        value_106 = local_t2p_l13_7c5e0b83ce_50
        if value_106 == 0.0:
            value_107 = float('nan')
        else:
            try:
                value_107 = math.fmod(value_105, value_106)
            except ValueError:
                value_107 = float('nan')
        local_t2p_l16_0ee134e0ea_76 = value_107
        value_108 = local_t2p_l20_414de710bd_101
        value_109 = local_t2p_l16_0ee134e0ea_76
        value_110 = value_109 == 0.0
        if value_110:
            value_111 = 0.0
        else:
            value_112 = local_t2p_l13_7c5e0b83ce_50
            value_113 = local_t2p_l16_0ee134e0ea_76
            value_114 = value_112 - value_113
            value_111 = value_114
        value_115 = value_108 + value_111
        local_t2p_l21_5df930dc86_115 = value_115
        value_117 = local_t2p_l10_bfb1783f2d_1
        value_118 = local_t2p_l21_5df930dc86_115
        value_119 = local_t2p_l12_ce5cecb714_3
        value_120 = local_t2p_l11_3de17e38ad_2
        value_121 = value_119 - value_120
        value_122 = value_121 * 1000000.0
        value_123 = value_118 + value_122
        value_124 = fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5(state, value_117, value_123, True)
        return value_124
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
