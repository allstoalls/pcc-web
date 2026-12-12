# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773 = False
def fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773(state, local_t2p_l5525_e1cb397dc2_0) -> None:
    "Generated function: fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773"
    global _linked_fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773 = True
    with state._heap.frame(state, (local_t2p_l5525_e1cb397dc2_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5525_e1cb397dc2_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                value_5 = value_4 >= 0.0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l5525_e1cb397dc2_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    value_10 = value_9 <= 4294967295.0
                    value_6 = value_10
                value_11 = _roots.keep(not (value_6))
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l5525_e1cb397dc2_0.get()
                    _roots.operands[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _roots.operands[-1].append(value_14)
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
                    value_19 = local_t2p_l5525_e1cb397dc2_0.get()
                    _roots.operands[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                    value_22 = value_21 >= 0.0
                    value_23 = value_22
                    if value_22:
                        value_24 = local_t2p_l5525_e1cb397dc2_0.get()
                        _roots.operands[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                        value_27 = value_26 <= 2147483647.0
                        value_23 = value_27
                    value_28 = _roots.keep(not (value_23))
                    value_18 = value_28
                value_29 = value_18
                if not value_18:
                    value_30 = local_t2p_l5525_e1cb397dc2_0.get()
                    _roots.operands[-1].append(value_30)
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _roots.operands[-1].append(value_31)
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
                    with _roots.heap.statement_context:
                        value_35 = _Cell("t2p: browser interval phase requires exact signed63 clock words")
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_35)
                        _roots.operands[-1].append(value_36)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe = False
def fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe(state, local_t2p_l5526_be9e24571e_0) -> None:
    "Generated function: fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe"
    global _linked_fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe = True
    with state._heap.frame(state, (local_t2p_l5526_be9e24571e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5526_be9e24571e_0.get()
                value_3 = value_2 >= 0.0
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l5526_be9e24571e_0.get()
                    value_6 = value_5 <= 2147483647.0
                    value_4 = value_6
                value_7 = _roots.keep(not (value_4))
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l5526_be9e24571e_0.get()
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
                    with _roots.heap.statement_context:
                        value_12 = _Cell("t2p: browser interval phase requires a normalized signed32 delay")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                        _roots.operands[-1].append(value_13)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5 = False
def fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5(state, local_t2p_l5527_17d7acec87_0, local_t2p_l5528_834cc16ee2_1):
    "Generated function: fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5"
    global _linked_fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5, unit_73e301235121, unit_8e554d95005e
    if not _linked_fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        _linked_fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5 = True
    with state._heap.frame(state, (local_t2p_l5527_17d7acec87_0, local_t2p_l5528_834cc16ee2_1,)) as _roots:
        try:
            try:
                value_3 = local_t2p_l5528_834cc16ee2_1.get()
                if 4294967296.0 == 0.0:
                    value_4 = float('nan')
                else:
                    try:
                        value_4 = math.fmod(value_3, 4294967296.0)
                    except ValueError:
                        value_4 = float('nan')
                local_t2p_l5529_6ff2d847e2_4 = value_4
            finally:
                _roots.heap.poll()
            try:
                value_6 = local_t2p_l5527_17d7acec87_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                value_9 = local_t2p_l5529_6ff2d847e2_4
                value_10 = value_8 + value_9
                local_t2p_l5530_e17dcdfec4_10 = value_10
            finally:
                _roots.heap.poll()
            try:
                value_12 = local_t2p_l5530_e17dcdfec4_10
                if 4294967296.0 == 0.0:
                    value_13 = float('nan')
                else:
                    try:
                        value_13 = math.fmod(value_12, 4294967296.0)
                    except ValueError:
                        value_13 = float('nan')
                local_t2p_l5531_21314cfc2c_13 = value_13
            finally:
                _roots.heap.poll()
            try:
                value_15 = local_t2p_l5527_17d7acec87_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = local_t2p_l5528_834cc16ee2_1.get()
                value_19 = local_t2p_l5529_6ff2d847e2_4
                value_20 = value_18 - value_19
                if 4294967296.0 == 0.0:
                    value_21 = float('nan') if value_20 == 0.0 or math.isnan(value_20) else math.copysign(float('inf'), value_20 * math.copysign(1.0, 4294967296.0))
                else:
                    value_21 = value_20 / 4294967296.0
                value_22 = value_17 + value_21
                value_23 = local_t2p_l5530_e17dcdfec4_10
                value_24 = local_t2p_l5531_21314cfc2c_13
                value_25 = value_23 - value_24
                if 4294967296.0 == 0.0:
                    value_26 = float('nan') if value_25 == 0.0 or math.isnan(value_25) else math.copysign(float('inf'), value_25 * math.copysign(1.0, 4294967296.0))
                else:
                    value_26 = value_25 / 4294967296.0
                value_27 = value_22 + value_26
                local_t2p_l5532_2bbdda54c0_27 = value_27
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_29 = local_t2p_l5532_2bbdda54c0_27
                value_30 = value_29 > 2147483647.0
                if value_30:
                    with _roots.heap.statement_context:
                        value_31 = _Cell("t2p: browser interval phase exceeds the monotonic clock range")
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_31)
                        _roots.operands[-1].append(value_32)
                    try:
                        value_33 = local_t2p_l5527_17d7acec87_0.get()
                        _roots.operands[0].append(value_33)
                        return value_33
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_34 = local_t2p_l5531_21314cfc2c_13
                        value_35 = local_t2p_l5532_2bbdda54c0_27
                        value_36 = unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(value_34, value_35)
                        local_t2p_l5533_6373c4c49f_36 = _roots.bind(_Cell(value_36))
                    finally:
                        _roots.heap.poll()
                    value_38 = _roots.keep(local_t2p_l5533_6373c4c49f_36)
                    value_39 = _roots.keep(value_38)
                _roots.operands[0].append(value_39)
                return value_39
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de = False
def fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de(state, local_t2p_l5534_e693b8547c_0, local_t2p_l5535_07b0f9babc_1, local_t2p_l5536_fa15af016f_2, local_t2p_l5537_de0d8ff84b_3):
    "Generated function: fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de"
    global _linked_fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_timer_phase_ts_jsBrowserI_a8f8bde2de = True
    with state._heap.frame(state, (local_t2p_l5534_e693b8547c_0, local_t2p_l5535_07b0f9babc_1, local_t2p_l5536_fa15af016f_2, local_t2p_l5537_de0d8ff84b_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l5534_e693b8547c_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773(state, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l5535_07b0f9babc_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_timer_phase_ts_checkStamp_c425e3c773(state, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l5536_fa15af016f_2.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe(state, value_12)
            with _roots.heap.statement_context:
                value_14 = local_t2p_l5537_de0d8ff84b_3.get()
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_t2p_rt_browser_timer_phase_ts_checkDelay_b220ae78fe(state, value_15)
            with _roots.heap.statement_context:
                value_17 = local_t2p_l5537_de0d8ff84b_3.get()
                value_18 = local_t2p_l5536_fa15af016f_2.get()
                value_19 = value_17 < value_18
                if value_19:
                    with _roots.heap.statement_context:
                        value_20 = _Cell("t2p: browser interval phase cannot shorten its selected period")
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
                        _roots.operands[-1].append(value_21)
                    try:
                        value_22 = local_t2p_l5535_07b0f9babc_1.get()
                        _roots.operands[0].append(value_22)
                        return value_22
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l5535_07b0f9babc_1.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                value_26 = local_t2p_l5534_e693b8547c_0.get()
                _roots.operands[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _roots.operands[-1].append(value_27)
                value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                value_29 = value_25 < value_28
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l5535_07b0f9babc_1.get()
                    _roots.operands[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _roots.operands[-1].append(value_32)
                    value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                    value_34 = local_t2p_l5534_e693b8547c_0.get()
                    _roots.operands[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _roots.operands[-1].append(value_35)
                    value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                    value_37 = value_33 == value_36
                    value_38 = value_37
                    if value_37:
                        value_39 = local_t2p_l5535_07b0f9babc_1.get()
                        _roots.operands[-1].append(value_39)
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                        value_42 = local_t2p_l5534_e693b8547c_0.get()
                        _roots.operands[-1].append(value_42)
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        _roots.operands[-1].append(value_43)
                        value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                        value_45 = value_41 < value_44
                        value_38 = value_45
                    value_30 = value_38
                if value_30:
                    with _roots.heap.statement_context:
                        value_46 = _Cell("t2p: browser interval phase cannot fire before its current deadline")
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_46)
                        _roots.operands[-1].append(value_47)
                    try:
                        value_48 = local_t2p_l5535_07b0f9babc_1.get()
                        _roots.operands[0].append(value_48)
                        return value_48
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_49 = local_t2p_l5536_fa15af016f_2.get()
                value_50 = value_49 == 0.0
                if value_50:
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l5535_07b0f9babc_1.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = local_t2p_l5537_de0d8ff84b_3.get()
                        value_54 = value_53 * 1000000.0
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5(state, value_52, value_55)
                        _roots.operands[-1].append(value_56)
                        _roots.operands[0].append(value_56)
                        return value_56
                else:
                    pass
            try:
                value_57 = local_t2p_l5536_fa15af016f_2.get()
                value_58 = value_57 * 1000000.0
                local_t2p_l5538_9447dba6c7_58 = value_58
            finally:
                _roots.heap.poll()
            try:
                value_60 = local_t2p_l5535_07b0f9babc_1.get()
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                value_63 = local_t2p_l5534_e693b8547c_0.get()
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                value_66 = value_62 - value_65
                local_t2p_l5539_638df6e3af_66 = value_66
            finally:
                _roots.heap.poll()
            try:
                value_68 = local_t2p_l5535_07b0f9babc_1.get()
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                value_71 = local_t2p_l5534_e693b8547c_0.get()
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
                value_74 = value_70 - value_73
                local_t2p_l5540_59b4d90a49_74 = value_74
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_76 = local_t2p_l5539_638df6e3af_66
                value_77 = value_76 < 0.0
                if value_77:
                    try:
                        value_78 = local_t2p_l5539_638df6e3af_66
                        value_79 = value_78 + 4294967296.0
                        local_t2p_l5539_638df6e3af_66 = value_79
                    finally:
                        _roots.heap.poll()
                    try:
                        value_80 = local_t2p_l5540_59b4d90a49_74
                        value_81 = value_80 - 1.0
                        local_t2p_l5540_59b4d90a49_74 = value_81
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_82 = local_t2p_l5540_59b4d90a49_74
                value_83 = local_t2p_l5538_9447dba6c7_58
                if value_83 == 0.0:
                    value_84 = float('nan')
                else:
                    try:
                        value_84 = math.fmod(value_82, value_83)
                    except ValueError:
                        value_84 = float('nan')
                local_t2p_l5541_f5f1829c96_84 = value_84
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l5542_b41fa969a4_85 = 2147483648.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5543_704b93c567_86 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_88 = local_t2p_l5543_704b93c567_86
                            value_89 = value_88 < 32.0
                            value_90 = value_89
                        finally:
                            _roots.heap.poll()
                        if not value_90:
                            break
                        try:
                            try:
                                local_t2p_l5544_9e03a0bf25_90 = 0.0
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_92 = local_t2p_l5539_638df6e3af_66
                                value_93 = local_t2p_l5542_b41fa969a4_85
                                value_94 = value_92 >= value_93
                                if value_94:
                                    try:
                                        value_95 = local_t2p_l5539_638df6e3af_66
                                        value_96 = local_t2p_l5542_b41fa969a4_85
                                        value_97 = value_95 - value_96
                                        local_t2p_l5539_638df6e3af_66 = value_97
                                    finally:
                                        _roots.heap.poll()
                                    try:
                                        local_t2p_l5544_9e03a0bf25_90 = 1.0
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            try:
                                value_98 = local_t2p_l5541_f5f1829c96_84
                                value_99 = value_98 * 2.0
                                value_100 = local_t2p_l5544_9e03a0bf25_90
                                value_101 = value_99 + value_100
                                value_102 = local_t2p_l5538_9447dba6c7_58
                                if value_102 == 0.0:
                                    value_103 = float('nan')
                                else:
                                    try:
                                        value_103 = math.fmod(value_101, value_102)
                                    except ValueError:
                                        value_103 = float('nan')
                                local_t2p_l5541_f5f1829c96_84 = value_103
                            finally:
                                _roots.heap.poll()
                            try:
                                value_104 = local_t2p_l5542_b41fa969a4_85
                                if 2.0 == 0.0:
                                    value_105 = float('nan') if value_104 == 0.0 or math.isnan(value_104) else math.copysign(float('inf'), value_104 * math.copysign(1.0, 2.0))
                                else:
                                    value_105 = value_104 / 2.0
                                local_t2p_l5542_b41fa969a4_85 = value_105
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_106 = local_t2p_l5543_704b93c567_86
                                value_107 = value_106 + 1.0
                                local_t2p_l5543_704b93c567_86 = value_107
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_108 = local_t2p_l5538_9447dba6c7_58
                if 20.0 == 0.0:
                    value_109 = float('nan') if value_108 == 0.0 or math.isnan(value_108) else math.copysign(float('inf'), value_108 * math.copysign(1.0, 20.0))
                else:
                    value_109 = value_108 / 20.0
                local_t2p_l5545_b606b9f927_109 = value_109
            finally:
                _roots.heap.poll()
            try:
                value_111 = local_t2p_l5541_f5f1829c96_84
                value_112 = local_t2p_l5545_b606b9f927_109
                value_113 = value_111 + value_112
                value_114 = local_t2p_l5538_9447dba6c7_58
                if value_114 == 0.0:
                    value_115 = float('nan')
                else:
                    try:
                        value_115 = math.fmod(value_113, value_114)
                    except ValueError:
                        value_115 = float('nan')
                local_t2p_l5541_f5f1829c96_84 = value_115
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_116 = local_t2p_l5545_b606b9f927_109
                value_117 = local_t2p_l5541_f5f1829c96_84
                value_118 = value_117 == 0.0
                if value_118:
                    value_119 = 0.0
                else:
                    value_120 = local_t2p_l5538_9447dba6c7_58
                    value_121 = local_t2p_l5541_f5f1829c96_84
                    value_122 = value_120 - value_121
                    value_119 = value_122
                value_123 = value_116 + value_119
                local_t2p_l5546_92cc4db50a_123 = value_123
            with _roots.heap.statement_context:
                value_125 = local_t2p_l5535_07b0f9babc_1.get()
                _roots.operands[-1].append(value_125)
                value_126 = _Cell(value_125)
                _roots.operands[-1].append(value_126)
                value_127 = local_t2p_l5546_92cc4db50a_123
                value_128 = local_t2p_l5537_de0d8ff84b_3.get()
                value_129 = local_t2p_l5536_fa15af016f_2.get()
                value_130 = value_128 - value_129
                value_131 = value_130 * 1000000.0
                value_132 = value_127 + value_131
                value_133 = _Cell(value_132)
                _roots.operands[-1].append(value_133)
                value_134 = fn_t2p_rt_browser_timer_phase_ts_add_694____0cab7528e5(state, value_126, value_133)
                _roots.operands[-1].append(value_134)
                _roots.operands[0].append(value_134)
                return value_134
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
