# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_window_ts_BrowserCurrentE_3f429bd34e(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f77696e646f775f7473_s42726f7773657243757272656e744576656e745f393632"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

class Type_t2p_rt_browser_window_ts_JsBrowserWindow_1c20f1bc15(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f77696e646f775f7473_s4a7342726f7773657257696e646f775265666572656e63655f31303137"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(1)

    @property
    def _slot_eventTarget_541de13582(self):
        return self._cell(2)

    @property
    def _slot_swapEvent_db698a9b9c(self):
        return self._cell(3)

    @property
    def _slot_timers_e17f74aa87(self):
        return self._cell(4)

    @property
    def _slot_viewportWidth_1090cc80d0(self):
        return self._cell(5)

    @property
    def _slot_viewportHeight_b51a3a26af(self):
        return self._cell(6)

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5 = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5, unit_978244ecfe9e, unit_ac2a4879f67a, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_b56b1a9ee5 = True
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        local_t2p_l2_2f5406a576_5 = value_5
        value_7 = local_t2p_l2_2f5406a576_5
        value_8 = value_7.tag
        value_9 = value_8 != 7
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l1_135d58562b_1
            value_12 = value_11.tag
            value_13 = value_12 != 7
            value_10 = value_13
        value_14 = value_10
        if not value_10:
            value_15 = local_t2p_l1_135d58562b_1
            if value_15.tag != 7:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[6].get() if value_17._addressed & (1 << 6) else value_17._fields[6])
            value_19 = _storage._read_tag_f170232bf178d6(value_18, None)
            value_20 = value_19 != 37
            value_14 = value_20
        if value_14:
            value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser document binding requires original branded objects", True)
            return None
        else:
            pass
        value_22 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, "Window.global", True)
        local_t2p_l3_4724bf89c3_22 = value_22
        local_t2p_l4_683efe3e44_23 = 0.0
        while True:
            value_25 = local_t2p_l4_683efe3e44_23
            value_26 = local_t2p_l2_2f5406a576_5
            if value_26.tag != 7:
                raise PortableFault(1, None)
            value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = value_25 < value_33
            value_35 = value_34
            if not value_35:
                break
            try:
                value_36 = local_t2p_l2_2f5406a576_5
                if value_36.tag != 7:
                    raise PortableFault(1, None)
                value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = local_t2p_l4_683efe3e44_23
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
                local_t2p_l5_b0cb50bf84_44 = value_44
                value_46 = local_t2p_l5_b0cb50bf84_44
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                value_49 = value_48.tag
                value_50 = value_49 == 4
                value_51 = value_50
                if value_50:
                    value_52 = local_t2p_l5_b0cb50bf84_44
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                    if value_54.tag != 4:
                        raise PortableFault(1, None)
                    value_55 = (value_54._payload[0] if type(value_54._payload) is tuple else value_54._payload[0].get())
                    value_56 = value_55 == "document"
                    value_51 = value_56
                if value_51:
                    value_57 = local_t2p_l5_b0cb50bf84_44
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = (value_58._fields[8].get() if value_58._addressed & (1 << 8) else value_58._fields[8])
                    value_60 = value_59 == ""
                    value_61 = value_60
                    if not value_60:
                        value_62 = local_t2p_l5_b0cb50bf84_44
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62._value if not value_62._state else value_62.get()
                        value_64 = (value_63._fields[4].get() if value_63._addressed & (1 << 4) else value_63._fields[4])
                        value_65 = not (value_64)
                        value_61 = value_65
                    if value_61:
                        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser document binding is already initialized", True)
                        return None
                    else:
                        pass
                    local_t2p_l6_67104717c4_66 = 0.0
                    while True:
                        value_68 = local_t2p_l6_67104717c4_66
                        value_69 = local_t2p_l3_4724bf89c3_22
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69._value if not value_69._state else value_69.get()
                        value_71 = len(value_70.cells)
                        value_72 = int(value_71) & ((1 << 64) - 1)
                        value_73 = float(value_72)
                        value_74 = value_68 < value_73
                        value_75 = value_74
                        if not value_75:
                            break
                        try:
                            value_76 = local_t2p_l3_4724bf89c3_22
                            if value_76 is None:
                                raise PortableFault(1, None)
                            value_77 = value_76._value if not value_76._state else value_76.get()
                            value_78 = local_t2p_l6_67104717c4_66
                            value_79 = value_78
                            if math.isnan(value_79):
                                value_79 = 0
                            elif math.isinf(value_79):
                                value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                            else:
                                value_79 = int(value_79)
                            value_80 = int(value_79) & ((1 << 64) - 1)
                            if value_80 < 0 or value_80 >= len(value_77.cells):
                                raise PortableFault(1, None)
                            value_81 = value_77.cells[value_80]
                            value_81 = value_81._value if not value_81._state else value_81.get()
                            if value_81 is None:
                                raise PortableFault(1, None)
                            value_82 = value_81._value if not value_81._state else value_81.get()
                            value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
                            value_84 = value_83 == "document"
                            if value_84:
                                def value_85():
                                    nonlocal local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l4_683efe3e44_23, local_t2p_l6_67104717c4_66
                                    value_86 = local_t2p_l3_4724bf89c3_22
                                    if value_86 is None:
                                        raise PortableFault(1, None)
                                    value_87 = value_86._value if not value_86._state else value_86.get()
                                    value_88 = local_t2p_l6_67104717c4_66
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
                                    local_t2p_l7_cf2c831fd4_91 = value_91
                                    value_93 = None
                                    try:
                                        value_95 = local_t2p_l5_b0cb50bf84_44
                                        if value_95 is None:
                                            raise PortableFault(1, None)
                                        value_96 = value_95._value if not value_95._state else value_95.get()
                                        value_94 = value_96
                                    except PortableFault as value_97:
                                        value_93 = value_97
                                        value_94 = None
                                    value_98 = local_t2p_l7_cf2c831fd4_91
                                    if value_98 is None:
                                        raise PortableFault(1, None)
                                    value_99 = value_98._value if not value_98._state else value_98.get()
                                    value_100 = (value_99._fields[8].get() if value_99._addressed & (1 << 8) else value_99._fields[8])
                                    value_101 = local_t2p_l7_cf2c831fd4_91
                                    if value_101 is None:
                                        raise PortableFault(1, None)
                                    value_102 = value_101._value if not value_101._state else value_101.get()
                                    value_103 = (value_102._fields[9].get() if value_102._addressed & (1 << 9) else value_102._fields[9])
                                    value_104 = local_t2p_l7_cf2c831fd4_91
                                    if value_104 is None:
                                        raise PortableFault(1, None)
                                    value_105 = value_104._value if not value_104._state else value_104.get()
                                    value_106 = (value_105._fields[10].get() if value_105._addressed & (1 << 10) else value_105._fields[10])
                                    value_107 = local_t2p_l1_135d58562b_1
                                    value_108 = _Cell(value_107)
                                    value_109 = local_t2p_l2_2f5406a576_5
                                    value_110 = _Cell(value_109)
                                    def value_111(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_112 = capture0._value if not capture0._state else capture0.get()
                                            value_113 = _storage._copy_e18b50ad06c684(value_112, True)
                                            value_114 = _Cell(value_113)
                                            value_115 = capture1._value if not capture1._state else capture1.get()
                                            value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                                            value_117 = _Cell(value_116)
                                            return value_111(value_114, value_117)
                                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7), (state, capture0, capture1,))
                                    value_118 = value_111(value_108, value_110)
                                    value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_100, value_103, value_106, False, True, value_118, True)
                                    if value_93 is not None:
                                        raise value_93
                                    value_94._cell(2).value = value_119
                                    value_120 = None
                                    try:
                                        value_122 = local_t2p_l5_b0cb50bf84_44
                                        if value_122 is None:
                                            raise PortableFault(1, None)
                                        value_123 = value_122._value if not value_122._state else value_122.get()
                                        value_121 = value_123
                                    except PortableFault as value_124:
                                        value_120 = value_124
                                        value_121 = None
                                    if value_120 is not None:
                                        raise value_120
                                    value_121._cell(8).value = ""
                                    raise _Return(None)
                                value_85()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_125 = local_t2p_l6_67104717c4_66
                            value_126 = value_125 + 1.0
                            local_t2p_l6_67104717c4_66 = value_126
                        except _Continue:
                            continue
                        except _Break:
                            break
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_127 = local_t2p_l4_683efe3e44_23
                value_128 = value_127 + 1.0
                local_t2p_l4_683efe3e44_23 = value_128
            except _Continue:
                continue
            except _Break:
                break
        value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original Window document descriptor is missing", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed = False
def fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed(state, local_t2p_l8_73d7c64049_0) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed"
    global _linked_fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser Window storage is still being constructed", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0 = False
def fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0(state, local_t2p_l9_48b1474cb7_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
    global _linked_fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0 = True
    try:
        value_2 = local_t2p_l9_48b1474cb7_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        if value_4:
            value_6 = local_t2p_l9_48b1474cb7_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
            value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_8, True)
            value_5 = value_9
        else:
            value_10 = local_t2p_l9_48b1474cb7_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_12, True)
            value_5 = value_13
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19 = False
def fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
    global _linked_fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19 = True
    try:
        value_3 = local_t2p_l10_bfb1783f2d_0
        value_4 = fn_t2p_rt_browser_window_ts_propertyKey_270_c135e2c7c0(state, value_3, True)
        value_5 = local_t2p_l10_bfb1783f2d_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
        value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_10 = local_t2p_l10_bfb1783f2d_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
        value_13 = local_t2p_l10_bfb1783f2d_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
        value_16 = local_t2p_l10_bfb1783f2d_0
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
        value_19 = local_t2p_l10_bfb1783f2d_0
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
        value_22 = local_t2p_l10_bfb1783f2d_0
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[6].get() if value_23._addressed & (1 << 6) else value_23._fields[6])
        if value_24:
            value_25 = ""
        else:
            value_26 = local_t2p_l11_3de17e38ad_1
            value_27 = value_26 + "."
            value_28 = local_t2p_l10_bfb1783f2d_0
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
            value_31 = value_27 + value_30
            value_25 = value_31
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_4, value_7, value_8, value_9, value_12, value_15, value_18, value_21, value_25)
        local_t2p_l12_ce5cecb714_32 = _Cell(value_32)
        value_34 = local_t2p_l12_ce5cecb714_32
        value_35 = value_34
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_originalPropert_5583d56562 = False
def fn_t2p_rt_browser_window_ts_originalPropert_5583d56562(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_originalPropert_5583d56562"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
    global _linked_fn_t2p_rt_browser_window_ts_originalPropert_5583d56562, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_window_ts_originalPropert_5583d56562:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_window_ts_originalPropert_5583d56562 = True
    try:
        value_3 = local_t2p_l14_1e0578a88a_1
        value_4 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_3, True)
        local_t2p_l15_c11a0aeb31_4 = value_4
        value_6 = local_t2p_l13_7c5e0b83ce_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
        local_t2p_l16_0ee134e0ea_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l17_abcbcd630c_10 = _Cell(value_10)
        value_12 = local_t2p_l17_abcbcd630c_10
        value_13 = value_12
        local_t2p_l18_8601e4b9fd_13 = value_13
        local_t2p_l19_4c1a73dcb3_14 = 0.0
        while True:
            value_16 = local_t2p_l19_4c1a73dcb3_14
            value_17 = local_t2p_l15_c11a0aeb31_4
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_16 < value_21
            value_23 = value_22
            if not value_23:
                break
            try:
                value_24 = local_t2p_l15_c11a0aeb31_4
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l19_4c1a73dcb3_14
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
                local_t2p_l20_414de710bd_29 = value_29
                value_31 = local_t2p_l20_414de710bd_29
                value_32 = local_t2p_l14_1e0578a88a_1
                value_33 = fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19(state, value_31, value_32, True)
                local_t2p_l21_5df930dc86_33 = _Cell(value_33)
                local_t2p_l22_ac72df1520_34 = 0.0
                while True:
                    value_36 = local_t2p_l22_ac72df1520_34
                    value_37 = local_t2p_l16_0ee134e0ea_8
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = len(value_38.cells)
                    value_40 = int(value_39) & ((1 << 64) - 1)
                    value_41 = float(value_40)
                    value_42 = value_36 < value_41
                    value_43 = value_42
                    if not value_43:
                        break
                    try:
                        value_44 = local_t2p_l16_0ee134e0ea_8
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44._value if not value_44._state else value_44.get()
                        value_46 = local_t2p_l22_ac72df1520_34
                        value_47 = value_46
                        if math.isnan(value_47):
                            value_47 = 0
                        elif math.isinf(value_47):
                            value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                        else:
                            value_47 = int(value_47)
                        value_48 = int(value_47) & ((1 << 64) - 1)
                        if value_48 < 0 or value_48 >= len(value_45.cells):
                            raise PortableFault(1, None)
                        value_49 = value_45.cells[value_48]
                        value_49 = value_49._value if not value_49._state else value_49.get()
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                        value_52 = local_t2p_l21_5df930dc86_33._value if not local_t2p_l21_5df930dc86_33._state else local_t2p_l21_5df930dc86_33.get()
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52._value if not value_52._state else value_52.get()
                        value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                        value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_51, value_54, True)
                        if value_55:
                            value_56 = local_t2p_l16_0ee134e0ea_8
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56._value if not value_56._state else value_56.get()
                            value_58 = local_t2p_l22_ac72df1520_34
                            value_59 = value_58
                            if math.isnan(value_59):
                                value_59 = 0
                            elif math.isinf(value_59):
                                value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                            else:
                                value_59 = int(value_59)
                            value_60 = int(value_59) & ((1 << 64) - 1)
                            if value_60 < 0 or value_60 >= len(value_57.cells):
                                raise PortableFault(1, None)
                            value_61 = value_57.cells[value_60]
                            value_61 = value_61._value if not value_61._state else value_61.get()
                            local_t2p_l21_5df930dc86_33._value = value_61
                            local_t2p_l21_5df930dc86_33._state = 0
                            value_62 = local_t2p_l21_5df930dc86_33._value if not local_t2p_l21_5df930dc86_33._state else local_t2p_l21_5df930dc86_33.get()
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62._value if not value_62._state else value_62.get()
                            value_64 = (value_63._fields[4].get() if value_63._addressed & (1 << 4) else value_63._fields[4])
                            value_65 = local_t2p_l20_414de710bd_29
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65._value if not value_65._state else value_65.get()
                            value_67 = (value_66._fields[5].get() if value_66._addressed & (1 << 5) else value_66._fields[5])
                            value_68 = value_64 != value_67
                            if value_68:
                                def value_69():
                                    nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l19_4c1a73dcb3_14, local_t2p_l22_ac72df1520_34
                                    value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser Window descriptor kind changed", True)
                                    raise _Return(None)
                                value_69()
                            else:
                                pass
                            value_71 = None
                            try:
                                value_73 = local_t2p_l21_5df930dc86_33._value if not local_t2p_l21_5df930dc86_33._state else local_t2p_l21_5df930dc86_33.get()
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73._value if not value_73._state else value_73.get()
                                value_72 = value_74
                            except PortableFault as value_75:
                                value_71 = value_75
                                value_72 = None
                            value_76 = local_t2p_l20_414de710bd_29
                            if value_76 is None:
                                raise PortableFault(1, None)
                            value_77 = value_76._value if not value_76._state else value_76.get()
                            value_78 = (value_77._fields[2].get() if value_77._addressed & (1 << 2) else value_77._fields[2])
                            if value_71 is not None:
                                raise value_71
                            value_72._cell(5).value = value_78
                            value_79 = None
                            try:
                                value_81 = local_t2p_l21_5df930dc86_33._value if not local_t2p_l21_5df930dc86_33._state else local_t2p_l21_5df930dc86_33.get()
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81._value if not value_81._state else value_81.get()
                                value_80 = value_82
                            except PortableFault as value_83:
                                value_79 = value_83
                                value_80 = None
                            value_84 = local_t2p_l20_414de710bd_29
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_85 = value_84._value if not value_84._state else value_84.get()
                            value_86 = (value_85._fields[3].get() if value_85._addressed & (1 << 3) else value_85._fields[3])
                            if value_79 is not None:
                                raise value_79
                            value_80._cell(6).value = value_86
                            value_87 = None
                            try:
                                value_89 = local_t2p_l21_5df930dc86_33._value if not local_t2p_l21_5df930dc86_33._state else local_t2p_l21_5df930dc86_33.get()
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89._value if not value_89._state else value_89.get()
                                value_88 = value_90
                            except PortableFault as value_91:
                                value_87 = value_91
                                value_88 = None
                            value_92 = local_t2p_l20_414de710bd_29
                            if value_92 is None:
                                raise PortableFault(1, None)
                            value_93 = value_92._value if not value_92._state else value_92.get()
                            value_94 = (value_93._fields[4].get() if value_93._addressed & (1 << 4) else value_93._fields[4])
                            if value_87 is not None:
                                raise value_87
                            value_88._cell(7).value = value_94
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_95 = local_t2p_l22_ac72df1520_34
                        value_96 = value_95 + 1.0
                        local_t2p_l22_ac72df1520_34 = value_96
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_97 = local_t2p_l18_8601e4b9fd_13
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97._value if not value_97._state else value_97.get()
                value_99 = local_t2p_l21_5df930dc86_33._value if not local_t2p_l21_5df930dc86_33._state else local_t2p_l21_5df930dc86_33.get()
                value_100 = value_98.capacity
                try:
                    value_98.cells.append(_Cell(value_99))
                    value_101 = len(value_98.cells)
                    value_98.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                    if value_98.capacity != value_100:
                        value_98.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_102 = local_t2p_l19_4c1a73dcb3_14
                value_103 = value_102 + 1.0
                local_t2p_l19_4c1a73dcb3_14 = value_103
            except _Continue:
                continue
            except _Break:
                break
        value_104 = local_t2p_l13_7c5e0b83ce_0
        value_105 = local_t2p_l18_8601e4b9fd_13
        value_106 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_104, value_105, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5781308b4b8, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e5097580a892, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_web.runtime.units.runtime_source import browser_timers_d7ba4cf44c as unit_c5781308b4b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_9c94ff162d = True
    try:
        value_3 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_4 = Type_t2p_rt_browser_window_ts_BrowserCurrentE_3f429bd34e(value_3)
        local_t2p_l25_e68f9c066f_4 = _Cell(value_4)
        value_6 = local_t2p_l25_e68f9c066f_4
        value_7 = value_6
        local_t2p_l26_3953cfda15_7 = value_7
        value_9 = local_t2p_l26_3953cfda15_7
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2a6b1038f0(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2a6b1038f0, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2a6b1038f0), (state, capture0,))
        value_14 = value_11(value_10)
        local_t2p_l27_bbe1d21ecf_14 = value_14
        value_16 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_16, True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_17, value_18, True)
        local_t2p_l28_fa5f01525c_19 = value_19
        value_21 = local_t2p_l28_fa5f01525c_19
        value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_21, True)
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(36, ())
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_22, value_23, True)
        local_t2p_l29_4c5d1997b2_24 = value_24
        value_26 = local_t2p_l29_4c5d1997b2_24
        value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_26, True)
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_27, value_28, True)
        local_t2p_l30_f4b3324412_29 = value_29
        value_31 = local_t2p_l30_f4b3324412_29
        value_32 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_31, True)
        def value_33():
            def invoke(argument0):
                return fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed(state, _Cell(argument0))
            def clone():
                return value_33()
            return _Function(fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_unbound_2602____d948ac67ed), (state, ))
        value_34 = value_33()
        value_35 = _Cell(value_34)
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
        value_37 = _Cell(value_36)
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(35, [value_35, value_37])
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_32, value_38, True)
        local_t2p_l31_c45a39a612_39 = value_39
        value_41 = None
        try:
            value_43 = local_t2p_l31_c45a39a612_39
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_42 = value_44
        except PortableFault as value_45:
            value_41 = value_45
            value_42 = None
        if value_41 is not None:
            raise value_41
        value_42._cell(10).value = True
        value_46 = local_t2p_l31_c45a39a612_39
        value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_46, True)
        local_t2p_l32_adacdc6612_47 = value_47
        value_49 = local_t2p_l32_adacdc6612_47
        value_50 = local_t2p_l23_70c7383ef8_0
        value_51 = unit_c5781308b4b8.fn_t2p_rt_browser_timers_ts_jsBrowserTimers_0dad371760(state, value_49, value_50, True)
        local_t2p_l33_2273933e52_51 = value_51
        def value_53():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_53()
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178), (state, ))
        value_54 = value_53()
        def value_55():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_55()
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d), (state, ))
        value_56 = value_55()
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, "EventTarget", 0.0, value_54, value_56, "function EventTarget() { [native code] }", True)
        local_t2p_l34_ff37ecc8ca_57 = value_57
        def value_59():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_59()
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b), (state, ))
        value_60 = value_59()
        def value_61():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_61()
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce), (state, ))
        value_62 = value_61()
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, "Window", 0.0, value_60, value_62, "function Window() { [native code] }", True)
        local_t2p_l35_b2aa569bbd_63 = value_63
        value_65 = local_t2p_l35_b2aa569bbd_63
        value_66 = value_65.tag
        value_67 = value_66 != 7
        value_68 = value_67
        if not value_67:
            value_69 = local_t2p_l34_ff37ecc8ca_57
            value_70 = value_69.tag
            value_71 = value_70 != 7
            value_68 = value_71
        if value_68:
            value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser constructor metadata needs its callable storage", True)
            value_73 = local_t2p_l32_adacdc6612_47
            value_74 = local_t2p_l35_b2aa569bbd_63
            value_75 = local_t2p_l34_ff37ecc8ca_57
            value_76 = local_t2p_l33_2273933e52_51
            value_77 = local_t2p_l27_bbe1d21ecf_14
            value_78 = Type_t2p_rt_browser_window_ts_JsBrowserWindow_1c20f1bc15(value_73, value_74, value_75, value_77, value_76, 0.0, 0.0)
            local_t2p_l36_817f2a98e4_78 = _Cell(value_78)
            value_80 = local_t2p_l36_817f2a98e4_78
            value_81 = value_80
            return value_81
        else:
            pass
        value_82 = None
        try:
            value_84 = local_t2p_l35_b2aa569bbd_63
            if value_84.tag != 7:
                raise PortableFault(1, None)
            value_85 = (value_84._payload[0] if type(value_84._payload) is tuple else value_84._payload[0].get())
            if value_85 is None:
                raise PortableFault(1, None)
            value_86 = value_85._value if not value_85._state else value_85.get()
            value_83 = value_86
        except PortableFault as value_87:
            value_82 = value_87
            value_83 = None
        value_88 = local_t2p_l34_ff37ecc8ca_57
        if value_82 is not None:
            raise value_82
        value_83._cell(0).value = value_88
        value_89 = local_t2p_l35_b2aa569bbd_63
        if value_89.tag != 7:
            raise PortableFault(1, None)
        value_90 = (value_89._payload[0] if type(value_89._payload) is tuple else value_89._payload[0].get())
        value_91 = local_t2p_l30_f4b3324412_29
        value_92 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_91, True)
        value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_90, "prototype", value_92, False, False, False, True)
        value_94 = local_t2p_l34_ff37ecc8ca_57
        if value_94.tag != 7:
            raise PortableFault(1, None)
        value_95 = (value_94._payload[0] if type(value_94._payload) is tuple else value_94._payload[0].get())
        value_96 = local_t2p_l28_fa5f01525c_19
        value_97 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_96, True)
        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_95, "prototype", value_97, False, False, False, True)
        value_99 = local_t2p_l30_f4b3324412_29
        value_100 = local_t2p_l35_b2aa569bbd_63
        value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_99, "constructor", value_100, False, True, True, True)
        value_102 = local_t2p_l28_fa5f01525c_19
        value_103 = local_t2p_l34_ff37ecc8ca_57
        value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_102, "constructor", value_103, False, True, True, True)
        value_105 = local_t2p_l28_fa5f01525c_19
        value_106 = fn_t2p_rt_browser_window_ts_originalPropert_5583d56562(state, value_105, "EventTarget.prototype", True)
        value_107 = local_t2p_l29_4c5d1997b2_24
        value_108 = fn_t2p_rt_browser_window_ts_originalPropert_5583d56562(state, value_107, "WindowProperties", True)
        value_109 = local_t2p_l30_f4b3324412_29
        value_110 = fn_t2p_rt_browser_window_ts_originalPropert_5583d56562(state, value_109, "Window.prototype", True)
        value_111 = local_t2p_l35_b2aa569bbd_63
        if value_111.tag != 7:
            raise PortableFault(1, None)
        value_112 = (value_111._payload[0] if type(value_111._payload) is tuple else value_111._payload[0].get())
        value_113 = fn_t2p_rt_browser_window_ts_originalPropert_5583d56562(state, value_112, "Window.constructor", True)
        value_114 = local_t2p_l34_ff37ecc8ca_57
        if value_114.tag != 7:
            raise PortableFault(1, None)
        value_115 = (value_114._payload[0] if type(value_114._payload) is tuple else value_114._payload[0].get())
        value_116 = fn_t2p_rt_browser_window_ts_originalPropert_5583d56562(state, value_115, "EventTarget.constructor", True)
        value_117 = local_t2p_l23_70c7383ef8_0
        value_118 = _Cell(value_117)
        value_119 = local_t2p_l24_80c640f929_1
        value_120 = _Cell(value_119)
        value_121 = local_t2p_l32_adacdc6612_47
        value_122 = _Cell(value_121)
        value_123 = local_t2p_l33_2273933e52_51
        value_124 = _Cell(value_123)
        value_125 = local_t2p_l34_ff37ecc8ca_57
        value_126 = _Cell(value_125)
        value_127 = local_t2p_l35_b2aa569bbd_63
        value_128 = _Cell(value_127)
        def value_129(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
            def clone():
                value_130 = capture0._value if not capture0._state else capture0.get()
                value_131 = value_130.clone() if value_130 is not None else None
                value_132 = _Cell(value_131)
                value_133 = capture1._value if not capture1._state else capture1.get()
                value_134 = value_133.clone() if value_133 is not None else None
                value_135 = _Cell(value_134)
                value_136 = capture2._value if not capture2._state else capture2.get()
                value_137 = _storage._copy_e18b50ad06c684(value_136, True)
                value_138 = _Cell(value_137)
                value_139 = capture3._value if not capture3._state else capture3.get()
                value_140 = _Cell(value_139)
                value_141 = capture4._value if not capture4._state else capture4.get()
                value_142 = _storage._copy_e18b50ad06c684(value_141, True)
                value_143 = _Cell(value_142)
                value_144 = capture5._value if not capture5._state else capture5.get()
                value_145 = _storage._copy_e18b50ad06c684(value_144, True)
                value_146 = _Cell(value_145)
                return value_129(value_132, value_135, value_138, value_140, value_143, value_146)
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_147 = value_129(value_118, value_120, value_122, value_124, value_126, value_128)
        local_t2p_l37_91a9f6584d_147 = value_147
        value_149 = local_t2p_l31_c45a39a612_39
        value_150 = _Cell(value_149)
        value_151 = local_t2p_l37_91a9f6584d_147
        value_152 = _Cell(value_151)
        def value_153(capture0, capture1):
            def invoke(argument2):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_154 = capture0._value if not capture0._state else capture0.get()
                value_155 = _Cell(value_154)
                value_156 = capture1._value if not capture1._state else capture1.get()
                value_157 = value_156.clone() if value_156 is not None else None
                value_158 = _Cell(value_157)
                return value_153(value_155, value_158)
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c), (state, capture0, capture1,))
        value_159 = value_153(value_150, value_152)
        local_t2p_l38_1ba6fabe56_159 = value_159
        value_161 = None
        try:
            value_163 = local_t2p_l31_c45a39a612_39
            if value_163 is None:
                raise PortableFault(1, None)
            value_164 = value_163._value if not value_163._state else value_163.get()
            value_162 = value_164
        except PortableFault as value_165:
            value_161 = value_165
            value_162 = None
        value_166 = local_t2p_l38_1ba6fabe56_159
        value_167 = _Cell(value_166)
        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsErrorFactory_3664____61bd438cdc._empty_0
        value_169 = _Cell(value_168)
        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(35, [value_167, value_169])
        if value_161 is not None:
            raise value_161
        value_162._cell(6).value = _storage._store_f170232bf178d6(value_162._cell(6).value, value_170)
        def value_171():
            def invoke(argument0):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_8_913e978f56(state, _Cell(argument0))
            def clone():
                return value_171()
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_913e978f56, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_913e978f56), (state, ))
        value_172 = value_171()
        local_t2p_l39_f5e4bdac94_172 = value_172
        value_174 = local_t2p_l32_adacdc6612_47
        value_175 = _Cell(value_174)
        def value_176(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0(state, capture0, _Cell(argument1))
            def clone():
                value_177 = capture0._value if not capture0._state else capture0.get()
                value_178 = _storage._copy_e18b50ad06c684(value_177, True)
                value_179 = _Cell(value_178)
                return value_176(value_179)
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0), (state, capture0,))
        value_180 = value_176(value_175)
        local_t2p_l40_8779ef86a9_180 = value_180
        value_182 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, "Window.global", True)
        local_t2p_l41_2e65edf862_182 = value_182
        local_t2p_l42_cf6373f4d7_183 = 0.0
        while True:
            value_185 = local_t2p_l42_cf6373f4d7_183
            value_186 = local_t2p_l41_2e65edf862_182
            if value_186 is None:
                raise PortableFault(1, None)
            value_187 = value_186._value if not value_186._state else value_186.get()
            value_188 = len(value_187.cells)
            value_189 = int(value_188) & ((1 << 64) - 1)
            value_190 = float(value_189)
            value_191 = value_185 < value_190
            value_192 = value_191
            if not value_192:
                break
            try:
                value_193 = local_t2p_l41_2e65edf862_182
                if value_193 is None:
                    raise PortableFault(1, None)
                value_194 = value_193._value if not value_193._state else value_193.get()
                value_195 = local_t2p_l42_cf6373f4d7_183
                value_196 = value_195
                if math.isnan(value_196):
                    value_196 = 0
                elif math.isinf(value_196):
                    value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                else:
                    value_196 = int(value_196)
                value_197 = int(value_196) & ((1 << 64) - 1)
                if value_197 < 0 or value_197 >= len(value_194.cells):
                    raise PortableFault(1, None)
                value_198 = value_194.cells[value_197]
                value_198 = value_198._value if not value_198._state else value_198.get()
                local_t2p_l43_afdf41e8b9_198 = value_198
                value_200 = local_t2p_l43_afdf41e8b9_198
                value_201 = fn_t2p_rt_browser_window_ts_blank_2830____069dc24a19(state, value_200, "Window.global", True)
                local_t2p_l44_98e87f3811_201 = value_201
                value_203 = local_t2p_l43_afdf41e8b9_198
                if value_203 is None:
                    raise PortableFault(1, None)
                value_204 = value_203._value if not value_203._state else value_203.get()
                value_205 = (value_204._fields[0].get() if value_204._addressed & (1 << 0) else value_204._fields[0])
                value_206 = value_205 == "globalThis"
                if value_206:
                    value_207 = None
                    try:
                        value_209 = local_t2p_l44_98e87f3811_201
                        if value_209 is None:
                            raise PortableFault(1, None)
                        value_210 = value_209._value if not value_209._state else value_209.get()
                        value_208 = value_210
                    except PortableFault as value_211:
                        value_207 = value_211
                        value_208 = None
                    value_212 = local_t2p_l32_adacdc6612_47
                    if value_207 is not None:
                        raise value_207
                    value_208._cell(1).value = value_212
                    value_213 = None
                    try:
                        value_215 = local_t2p_l44_98e87f3811_201
                        if value_215 is None:
                            raise PortableFault(1, None)
                        value_216 = value_215._value if not value_215._state else value_215.get()
                        value_214 = value_216
                    except PortableFault as value_217:
                        value_213 = value_217
                        value_214 = None
                    if value_213 is not None:
                        raise value_213
                    value_214._cell(8).value = ""
                else:
                    value_218 = local_t2p_l43_afdf41e8b9_198
                    if value_218 is None:
                        raise PortableFault(1, None)
                    value_219 = value_218._value if not value_218._state else value_218.get()
                    value_220 = (value_219._fields[5].get() if value_219._addressed & (1 << 5) else value_219._fields[5])
                    value_221 = value_220
                    if value_220:
                        value_222 = local_t2p_l39_f5e4bdac94_172
                        value_223 = local_t2p_l43_afdf41e8b9_198
                        if value_223 is None:
                            raise PortableFault(1, None)
                        value_224 = value_223._value if not value_223._state else value_223.get()
                        value_225 = (value_224._fields[0].get() if value_224._addressed & (1 << 0) else value_224._fields[0])
                        if value_222 is None:
                            raise PortableFault(1, None)
                        value_226 = value_222.invoke(value_225)
                        value_227 = value_226
                        if not value_226:
                            value_228 = local_t2p_l43_afdf41e8b9_198
                            if value_228 is None:
                                raise PortableFault(1, None)
                            value_229 = value_228._value if not value_228._state else value_228.get()
                            value_230 = (value_229._fields[0].get() if value_229._addressed & (1 << 0) else value_229._fields[0])
                            value_231 = value_230 == "event"
                            value_227 = value_231
                        value_221 = value_227
                    if value_221:
                        value_232 = None
                        try:
                            value_234 = local_t2p_l44_98e87f3811_201
                            if value_234 is None:
                                raise PortableFault(1, None)
                            value_235 = value_234._value if not value_234._state else value_234.get()
                            value_233 = value_235
                        except PortableFault as value_236:
                            value_232 = value_236
                            value_233 = None
                        value_237 = local_t2p_l43_afdf41e8b9_198
                        if value_237 is None:
                            raise PortableFault(1, None)
                        value_238 = value_237._value if not value_237._state else value_237.get()
                        value_239 = (value_238._fields[8].get() if value_238._addressed & (1 << 8) else value_238._fields[8])
                        value_240 = local_t2p_l43_afdf41e8b9_198
                        if value_240 is None:
                            raise PortableFault(1, None)
                        value_241 = value_240._value if not value_240._state else value_240.get()
                        value_242 = (value_241._fields[9].get() if value_241._addressed & (1 << 9) else value_241._fields[9])
                        value_243 = local_t2p_l43_afdf41e8b9_198
                        if value_243 is None:
                            raise PortableFault(1, None)
                        value_244 = value_243._value if not value_243._state else value_243.get()
                        value_245 = (value_244._fields[10].get() if value_244._addressed & (1 << 10) else value_244._fields[10])
                        value_246 = local_t2p_l26_3953cfda15_7
                        value_247 = _Cell(value_246)
                        value_248 = local_t2p_l32_adacdc6612_47
                        value_249 = _Cell(value_248)
                        value_250 = local_t2p_l40_8779ef86a9_180
                        value_251 = _Cell(value_250)
                        value_252 = local_t2p_l43_afdf41e8b9_198
                        value_253 = _Cell(value_252)
                        def value_254(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5, argument6, argument7):
                                return fn_t2p_rt_browser_window_ts_t2p_static_fn_8_eddc8199ca(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                            def clone():
                                value_255 = capture0._value if not capture0._state else capture0.get()
                                value_256 = _Cell(value_255)
                                value_257 = capture1._value if not capture1._state else capture1.get()
                                value_258 = _storage._copy_e18b50ad06c684(value_257, True)
                                value_259 = _Cell(value_258)
                                value_260 = capture2._value if not capture2._state else capture2.get()
                                value_261 = value_260.clone() if value_260 is not None else None
                                value_262 = _Cell(value_261)
                                value_263 = capture3._value if not capture3._state else capture3.get()
                                value_264 = _Cell(value_263)
                                return value_254(value_256, value_259, value_262, value_264)
                            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_eddc8199ca, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_eddc8199ca), (state, capture0, capture1, capture2, capture3,))
                        value_265 = value_254(value_247, value_249, value_251, value_253)
                        value_266 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_239, value_242, value_245, False, True, value_265, True)
                        if value_232 is not None:
                            raise value_232
                        value_233._cell(2).value = value_266
                        value_267 = local_t2p_l43_afdf41e8b9_198
                        if value_267 is None:
                            raise PortableFault(1, None)
                        value_268 = value_267._value if not value_267._state else value_267.get()
                        value_269 = (value_268._fields[13].get() if value_268._addressed & (1 << 13) else value_268._fields[13])
                        value_270 = value_269 != ""
                        if value_270:
                            value_271 = None
                            try:
                                value_273 = local_t2p_l44_98e87f3811_201
                                if value_273 is None:
                                    raise PortableFault(1, None)
                                value_274 = value_273._value if not value_273._state else value_273.get()
                                value_272 = value_274
                            except PortableFault as value_275:
                                value_271 = value_275
                                value_272 = None
                            value_276 = local_t2p_l43_afdf41e8b9_198
                            if value_276 is None:
                                raise PortableFault(1, None)
                            value_277 = value_276._value if not value_276._state else value_276.get()
                            value_278 = (value_277._fields[11].get() if value_277._addressed & (1 << 11) else value_277._fields[11])
                            value_279 = local_t2p_l43_afdf41e8b9_198
                            if value_279 is None:
                                raise PortableFault(1, None)
                            value_280 = value_279._value if not value_279._state else value_279.get()
                            value_281 = (value_280._fields[12].get() if value_280._addressed & (1 << 12) else value_280._fields[12])
                            value_282 = local_t2p_l43_afdf41e8b9_198
                            if value_282 is None:
                                raise PortableFault(1, None)
                            value_283 = value_282._value if not value_282._state else value_282.get()
                            value_284 = (value_283._fields[13].get() if value_283._addressed & (1 << 13) else value_283._fields[13])
                            value_285 = local_t2p_l31_c45a39a612_39
                            value_286 = _Cell(value_285)
                            value_287 = local_t2p_l40_8779ef86a9_180
                            value_288 = _Cell(value_287)
                            value_289 = local_t2p_l43_afdf41e8b9_198
                            value_290 = _Cell(value_289)
                            def value_291(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_292 = capture0._value if not capture0._state else capture0.get()
                                    value_293 = _Cell(value_292)
                                    value_294 = capture1._value if not capture1._state else capture1.get()
                                    value_295 = value_294.clone() if value_294 is not None else None
                                    value_296 = _Cell(value_295)
                                    value_297 = capture2._value if not capture2._state else capture2.get()
                                    value_298 = _Cell(value_297)
                                    return value_291(value_293, value_296, value_298)
                                return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8), (state, capture0, capture1, capture2,))
                            value_299 = value_291(value_286, value_288, value_290)
                            value_300 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_278, value_281, value_284, False, True, value_299, True)
                            if value_271 is not None:
                                raise value_271
                            value_272._cell(3).value = value_300
                        else:
                            pass
                        value_301 = None
                        try:
                            value_303 = local_t2p_l44_98e87f3811_201
                            if value_303 is None:
                                raise PortableFault(1, None)
                            value_304 = value_303._value if not value_303._state else value_303.get()
                            value_302 = value_304
                        except PortableFault as value_305:
                            value_301 = value_305
                            value_302 = None
                        if value_301 is not None:
                            raise value_301
                        value_302._cell(8).value = ""
                    else:
                        pass
                value_306 = local_t2p_l31_c45a39a612_39
                if value_306 is None:
                    raise PortableFault(1, None)
                value_307 = value_306._value if not value_306._state else value_306.get()
                value_308 = (value_307._fields[3].get() if value_307._addressed & (1 << 3) else value_307._fields[3])
                if value_308 is None:
                    raise PortableFault(1, None)
                value_309 = value_308._value if not value_308._state else value_308.get()
                value_310 = local_t2p_l44_98e87f3811_201
                value_311 = value_309.capacity
                try:
                    value_309.cells.append(_Cell(value_310))
                    value_312 = len(value_309.cells)
                    value_309.capacity = value_311 if value_312 <= value_311 else max(value_312, max(1, value_311 * 2))
                    if value_309.capacity != value_311:
                        value_309.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_313 = local_t2p_l42_cf6373f4d7_183
                value_314 = value_313 + 1.0
                local_t2p_l42_cf6373f4d7_183 = value_314
            except _Continue:
                continue
            except _Break:
                break
        value_315 = local_t2p_l32_adacdc6612_47
        value_316 = local_t2p_l35_b2aa569bbd_63
        value_317 = local_t2p_l34_ff37ecc8ca_57
        value_318 = local_t2p_l33_2273933e52_51
        value_319 = local_t2p_l27_bbe1d21ecf_14
        value_320 = Type_t2p_rt_browser_window_ts_JsBrowserWindow_1c20f1bc15(value_315, value_316, value_317, value_319, value_318, 0.0, 0.0)
        local_t2p_l45_43479e4ff3_320 = _Cell(value_320)
        value_322 = local_t2p_l45_43479e4ff3_320
        value_323 = value_322
        return value_323
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
        local_t2p_l48_6e13c3f6c3_2 = local_t2p_l48_6e13c3f6c3_2._value if not local_t2p_l48_6e13c3f6c3_2._state else local_t2p_l48_6e13c3f6c3_2.get()
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_35dcee80dd = True
    try:
        value_4 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_4, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_6, True)
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7, True)
        local_t2p_l49_dfa465f779_8 = value_8
        value_10 = local_t2p_l49_dfa465f779_8
        value_11 = value_10.tag
        value_12 = value_11 != 7
        if value_12:
            return None
        else:
            pass
        value_13 = local_t2p_l48_6e13c3f6c3_2
        value_14 = "https://" + value_13
        local_t2p_l50_a93244f920_14 = value_14
        value_16 = local_t2p_l50_a93244f920_14
        value_17 = value_16 + "/"
        local_t2p_l51_495981ac44_17 = value_17
        value_19 = [_Cell(item) for item in ("origin", "protocol", "host", "hostname", "port", "pathname", "search", "hash", "href",)]
        value_20 = _Vector(value_19, 9)
        local_t2p_l52_4223434bf1_20 = _Cell(value_20)
        value_22 = local_t2p_l52_4223434bf1_20
        value_23 = value_22
        local_t2p_l53_5fc9cb59f5_23 = value_23
        value_25 = local_t2p_l50_a93244f920_14
        value_26 = _Cell(value_25)
        value_27 = _Cell("https:")
        value_28 = local_t2p_l48_6e13c3f6c3_2
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l48_6e13c3f6c3_2
        value_31 = _Cell(value_30)
        value_32 = _Cell("")
        value_33 = _Cell("/")
        value_34 = _Cell("")
        value_35 = _Cell("")
        value_36 = local_t2p_l51_495981ac44_17
        value_37 = _Cell(value_36)
        value_38 = _Vector([value_26, value_27, value_29, value_31, value_32, value_33, value_34, value_35, value_37], 9)
        local_t2p_l54_0591951947_38 = _Cell(value_38)
        value_40 = local_t2p_l54_0591951947_38
        value_41 = value_40
        local_t2p_l55_88de113ff7_41 = value_41
        def value_43():
            def invoke():
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678(state)
            def clone():
                return value_43()
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678), (state, ))
        value_44 = value_43()
        local_t2p_l56_3eec12e389_44 = value_44
        local_t2p_l57_b6d032597d_45 = 0.0
        while True:
            value_47 = local_t2p_l57_b6d032597d_45
            value_48 = local_t2p_l53_5fc9cb59f5_23
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = len(value_49.cells)
            value_51 = int(value_50) & ((1 << 64) - 1)
            value_52 = float(value_51)
            value_53 = value_47 < value_52
            value_54 = value_53
            if not value_54:
                break
            try:
                value_55 = local_t2p_l53_5fc9cb59f5_23
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = local_t2p_l57_b6d032597d_45
                value_58 = value_57
                if math.isnan(value_58):
                    value_58 = 0
                elif math.isinf(value_58):
                    value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                else:
                    value_58 = int(value_58)
                value_59 = int(value_58) & ((1 << 64) - 1)
                if value_59 < 0 or value_59 >= len(value_56.cells):
                    raise PortableFault(1, None)
                value_60 = value_56.cells[value_59]
                value_60 = value_60._value if not value_60._state else value_60.get()
                local_t2p_l58_6c79e4146d_60 = value_60
                value_62 = local_t2p_l55_88de113ff7_41
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = local_t2p_l57_b6d032597d_45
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
                local_t2p_l59_1390630493_67 = value_67
                value_69 = local_t2p_l58_6c79e4146d_60
                value_70 = "get " + value_69
                value_71 = local_t2p_l58_6c79e4146d_60
                value_72 = "function get " + value_71
                value_73 = value_72 + "() { [native code] }"
                value_74 = local_t2p_l49_dfa465f779_8
                value_75 = _Cell(value_74)
                value_76 = local_t2p_l59_1390630493_67
                value_77 = _Cell(value_76)
                def value_78(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_79 = capture0._value if not capture0._state else capture0.get()
                        value_80 = _storage._copy_e18b50ad06c684(value_79, True)
                        value_81 = _Cell(value_80)
                        value_82 = capture1._value if not capture1._state else capture1.get()
                        value_83 = _Cell(value_82)
                        return value_78(value_81, value_83)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018), (state, capture0, capture1,))
                value_84 = value_78(value_75, value_77)
                value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_70, 0.0, value_73, False, True, value_84, True)
                local_t2p_l60_9f8a8b22eb_85 = value_85
                value_87 = local_t2p_l58_6c79e4146d_60
                value_88 = value_87 == "origin"
                if value_88:
                    value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    value_89 = value_90
                else:
                    value_91 = local_t2p_l58_6c79e4146d_60
                    value_92 = "set " + value_91
                    value_93 = local_t2p_l58_6c79e4146d_60
                    value_94 = "function set " + value_93
                    value_95 = value_94 + "() { [native code] }"
                    value_96 = local_t2p_l56_3eec12e389_44
                    value_97 = _Cell(value_96)
                    def value_98(capture0):
                        def invoke(argument1, argument2, argument3, argument4):
                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_06ff39f0f0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                        def clone():
                            value_99 = capture0._value if not capture0._state else capture0.get()
                            value_100 = value_99.clone() if value_99 is not None else None
                            value_101 = _Cell(value_100)
                            return value_98(value_101)
                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_06ff39f0f0, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_06ff39f0f0), (state, capture0,))
                    value_102 = value_98(value_97)
                    value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_92, 1.0, value_95, False, True, value_102, True)
                    value_89 = value_103
                local_t2p_l61_2f58a2b6a6_103 = value_89
                value_105 = local_t2p_l49_dfa465f779_8
                if value_105.tag != 7:
                    raise PortableFault(1, None)
                value_106 = (value_105._payload[0] if type(value_105._payload) is tuple else value_105._payload[0].get())
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106._value if not value_106._state else value_106.get()
                value_108 = (value_107._fields[3].get() if value_107._addressed & (1 << 3) else value_107._fields[3])
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108._value if not value_108._state else value_108.get()
                value_110 = local_t2p_l58_6c79e4146d_60
                value_111 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_110, True)
                value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_113 = local_t2p_l60_9f8a8b22eb_85
                value_114 = local_t2p_l61_2f58a2b6a6_103
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_111, value_112, value_113, value_114, True, True, False, False, "")
                local_t2p_l62_b3013a9588_115 = _Cell(value_115)
                value_117 = local_t2p_l62_b3013a9588_115
                value_118 = value_117
                value_119 = value_109.capacity
                try:
                    value_109.cells.append(_Cell(value_118))
                    value_120 = len(value_109.cells)
                    value_109.capacity = value_119 if value_120 <= value_119 else max(value_120, max(1, value_119 * 2))
                    if value_109.capacity != value_119:
                        value_109.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_121 = local_t2p_l57_b6d032597d_45
                value_122 = value_121 + 1.0
                local_t2p_l57_b6d032597d_45 = value_122
            except _Continue:
                continue
            except _Break:
                break
        value_123 = local_t2p_l49_dfa465f779_8
        if value_123.tag != 7:
            raise PortableFault(1, None)
        value_124 = (value_123._payload[0] if type(value_123._payload) is tuple else value_123._payload[0].get())
        value_125 = local_t2p_l49_dfa465f779_8
        value_126 = _Cell(value_125)
        value_127 = local_t2p_l51_495981ac44_17
        value_128 = _Cell(value_127)
        def value_129(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_130 = capture0._value if not capture0._state else capture0.get()
                value_131 = _storage._copy_e18b50ad06c684(value_130, True)
                value_132 = _Cell(value_131)
                value_133 = capture1._value if not capture1._state else capture1.get()
                value_134 = _Cell(value_133)
                return value_129(value_132, value_134)
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8), (state, capture0, capture1,))
        value_135 = value_129(value_126, value_128)
        value_136 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "toString", 0.0, "function toString() { [native code] }", False, True, value_135, True)
        value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_124, "toString", value_136, True, False, False, True)
        value_138 = local_t2p_l49_dfa465f779_8
        value_139 = _Cell(value_138)
        value_140 = local_t2p_l56_3eec12e389_44
        value_141 = _Cell(value_140)
        def value_142(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_143 = capture0._value if not capture0._state else capture0.get()
                value_144 = _storage._copy_e18b50ad06c684(value_143, True)
                value_145 = _Cell(value_144)
                value_146 = capture1._value if not capture1._state else capture1.get()
                value_147 = value_146.clone() if value_146 is not None else None
                value_148 = _Cell(value_147)
                return value_142(value_145, value_148)
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4), (state, capture0, capture1,))
        value_149 = value_142(value_139, value_141)
        local_t2p_l63_db453540ac_149 = value_149
        value_151 = local_t2p_l63_db453540ac_149
        value_152 = local_t2p_l46_1d7e83e9bb_0
        if value_152 is None:
            raise PortableFault(1, None)
        value_153 = value_152._value if not value_152._state else value_152.get()
        value_154 = (value_153._fields[0].get() if value_153._addressed & (1 << 0) else value_153._fields[0])
        if value_151 is None:
            raise PortableFault(1, None)
        value_155 = value_151.invoke(value_154, True)
        value_156 = local_t2p_l63_db453540ac_149
        value_157 = local_t2p_l47_e24738c294_1
        if value_156 is None:
            raise PortableFault(1, None)
        value_158 = value_156.invoke(value_157, False)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119 = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119(state, local_t2p_l64_adcd6ff785_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119, unit_3e8550d7330a, unit_978244ecfe9e, unit_ac2a4879f67a, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_aae975e119 = True
    try:
        value_2 = local_t2p_l64_adcd6ff785_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        local_t2p_l65_f9c133897b_4 = value_4
        value_6 = local_t2p_l65_f9c133897b_4
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: viewport needs a window", True)
            return None
        else:
            pass
        value_10 = None
        try:
            value_12 = local_t2p_l64_adcd6ff785_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_11 = value_13
        except PortableFault as value_14:
            value_10 = value_14
            value_11 = None
        value_15 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_949597646e(state)
        if value_10 is not None:
            raise value_10
        value_11._cell(5).value = value_15
        value_16 = None
        try:
            value_18 = local_t2p_l64_adcd6ff785_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_17 = value_19
        except PortableFault as value_20:
            value_16 = value_20
            value_17 = None
        value_21 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_f498351c50(state)
        if value_16 is not None:
            raise value_16
        value_17._cell(6).value = value_21
        value_22 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, "Window.global", True)
        local_t2p_l66_5e235f308e_22 = value_22
        local_t2p_l67_c324e1f797_23 = 0.0
        while True:
            value_25 = local_t2p_l67_c324e1f797_23
            value_26 = local_t2p_l65_f9c133897b_4
            if value_26.tag != 7:
                raise PortableFault(1, None)
            value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = value_25 < value_33
            value_35 = value_34
            if not value_35:
                break
            try:
                value_36 = local_t2p_l65_f9c133897b_4
                if value_36.tag != 7:
                    raise PortableFault(1, None)
                value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = local_t2p_l67_c324e1f797_23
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
                local_t2p_l68_7c1e8a52bd_44 = value_44
                value_46 = local_t2p_l68_7c1e8a52bd_44
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                value_49 = value_48.tag
                value_50 = value_49 != 4
                if value_50:
                    raise _Continue()
                else:
                    pass
                value_51 = local_t2p_l68_7c1e8a52bd_44
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                if value_53.tag != 4:
                    raise PortableFault(1, None)
                value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
                local_t2p_l69_b7c6e616fa_54 = value_54
                value_56 = local_t2p_l69_b7c6e616fa_54
                value_57 = value_56 != "innerWidth"
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l69_b7c6e616fa_54
                    value_60 = value_59 != "innerHeight"
                    value_58 = value_60
                value_61 = value_58
                if value_58:
                    value_62 = local_t2p_l69_b7c6e616fa_54
                    value_63 = value_62 != "devicePixelRatio"
                    value_61 = value_63
                if value_61:
                    raise _Continue()
                else:
                    pass
                local_t2p_l70_df915044d4_63 = 0.0
                while True:
                    value_65 = local_t2p_l70_df915044d4_63
                    value_66 = local_t2p_l66_5e235f308e_22
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = len(value_67.cells)
                    value_69 = int(value_68) & ((1 << 64) - 1)
                    value_70 = float(value_69)
                    value_71 = value_65 < value_70
                    value_72 = value_71
                    if not value_72:
                        break
                    try:
                        value_73 = local_t2p_l66_5e235f308e_22
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73._value if not value_73._state else value_73.get()
                        value_75 = local_t2p_l70_df915044d4_63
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
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78._value if not value_78._state else value_78.get()
                        value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                        value_81 = local_t2p_l69_b7c6e616fa_54
                        value_82 = value_80 == value_81
                        if value_82:
                            value_83 = local_t2p_l66_5e235f308e_22
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83._value if not value_83._state else value_83.get()
                            value_85 = local_t2p_l70_df915044d4_63
                            value_86 = value_85
                            if math.isnan(value_86):
                                value_86 = 0
                            elif math.isinf(value_86):
                                value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                            else:
                                value_86 = int(value_86)
                            value_87 = int(value_86) & ((1 << 64) - 1)
                            if value_87 < 0 or value_87 >= len(value_84.cells):
                                raise PortableFault(1, None)
                            value_88 = value_84.cells[value_87]
                            value_88 = value_88._value if not value_88._state else value_88.get()
                            local_t2p_l71_410ee583b3_88 = value_88
                            value_90 = None
                            try:
                                value_92 = local_t2p_l68_7c1e8a52bd_44
                                if value_92 is None:
                                    raise PortableFault(1, None)
                                value_93 = value_92._value if not value_92._state else value_92.get()
                                value_91 = value_93
                            except PortableFault as value_94:
                                value_90 = value_94
                                value_91 = None
                            value_95 = local_t2p_l71_410ee583b3_88
                            if value_95 is None:
                                raise PortableFault(1, None)
                            value_96 = value_95._value if not value_95._state else value_95.get()
                            value_97 = (value_96._fields[8].get() if value_96._addressed & (1 << 8) else value_96._fields[8])
                            value_98 = local_t2p_l71_410ee583b3_88
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98._value if not value_98._state else value_98.get()
                            value_100 = (value_99._fields[9].get() if value_99._addressed & (1 << 9) else value_99._fields[9])
                            value_101 = local_t2p_l71_410ee583b3_88
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101._value if not value_101._state else value_101.get()
                            value_103 = (value_102._fields[10].get() if value_102._addressed & (1 << 10) else value_102._fields[10])
                            value_104 = local_t2p_l64_adcd6ff785_0
                            value_105 = _Cell(value_104)
                            value_106 = local_t2p_l65_f9c133897b_4
                            value_107 = _Cell(value_106)
                            value_108 = local_t2p_l69_b7c6e616fa_54
                            value_109 = _Cell(value_108)
                            def value_110(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_111 = capture0._value if not capture0._state else capture0.get()
                                    value_112 = _Cell(value_111)
                                    value_113 = capture1._value if not capture1._state else capture1.get()
                                    value_114 = _storage._copy_e18b50ad06c684(value_113, True)
                                    value_115 = _Cell(value_114)
                                    value_116 = capture2._value if not capture2._state else capture2.get()
                                    value_117 = _Cell(value_116)
                                    return value_110(value_112, value_115, value_117)
                                return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed), (state, capture0, capture1, capture2,))
                            value_118 = value_110(value_105, value_107, value_109)
                            value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_97, value_100, value_103, False, True, value_118, True)
                            if value_90 is not None:
                                raise value_90
                            value_91._cell(2).value = value_119
                            value_120 = None
                            try:
                                value_122 = local_t2p_l68_7c1e8a52bd_44
                                if value_122 is None:
                                    raise PortableFault(1, None)
                                value_123 = value_122._value if not value_122._state else value_122.get()
                                value_121 = value_123
                            except PortableFault as value_124:
                                value_120 = value_124
                                value_121 = None
                            value_125 = local_t2p_l71_410ee583b3_88
                            if value_125 is None:
                                raise PortableFault(1, None)
                            value_126 = value_125._value if not value_125._state else value_125.get()
                            value_127 = (value_126._fields[11].get() if value_126._addressed & (1 << 11) else value_126._fields[11])
                            value_128 = local_t2p_l71_410ee583b3_88
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128._value if not value_128._state else value_128.get()
                            value_130 = (value_129._fields[12].get() if value_129._addressed & (1 << 12) else value_129._fields[12])
                            value_131 = local_t2p_l71_410ee583b3_88
                            if value_131 is None:
                                raise PortableFault(1, None)
                            value_132 = value_131._value if not value_131._state else value_131.get()
                            value_133 = (value_132._fields[13].get() if value_132._addressed & (1 << 13) else value_132._fields[13])
                            value_134 = local_t2p_l65_f9c133897b_4
                            value_135 = _Cell(value_134)
                            value_136 = local_t2p_l69_b7c6e616fa_54
                            value_137 = _Cell(value_136)
                            def value_138(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_139 = capture0._value if not capture0._state else capture0.get()
                                    value_140 = _storage._copy_e18b50ad06c684(value_139, True)
                                    value_141 = _Cell(value_140)
                                    value_142 = capture1._value if not capture1._state else capture1.get()
                                    value_143 = _Cell(value_142)
                                    return value_138(value_141, value_143)
                                return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37), (state, capture0, capture1,))
                            value_144 = value_138(value_135, value_137)
                            value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_127, value_130, value_133, False, True, value_144, True)
                            if value_120 is not None:
                                raise value_120
                            value_121._cell(3).value = value_145
                            value_146 = None
                            try:
                                value_148 = local_t2p_l68_7c1e8a52bd_44
                                if value_148 is None:
                                    raise PortableFault(1, None)
                                value_149 = value_148._value if not value_148._state else value_148.get()
                                value_147 = value_149
                            except PortableFault as value_150:
                                value_146 = value_150
                                value_147 = None
                            if value_146 is not None:
                                raise value_146
                            value_147._cell(8).value = ""
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_151 = local_t2p_l70_df915044d4_63
                        value_152 = value_151 + 1.0
                        local_t2p_l70_df915044d4_63 = value_152
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_153 = local_t2p_l67_c324e1f797_23
                value_154 = value_153 + 1.0
                local_t2p_l67_c324e1f797_23 = value_154
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a = False
def fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a"
    if not _by_value:
        local_t2p_l72_8a8b358134_0 = local_t2p_l72_8a8b358134_0._value if not local_t2p_l72_8a8b358134_0._state else local_t2p_l72_8a8b358134_0.get()
        local_t2p_l73_0c46b7f83c_1 = local_t2p_l73_0c46b7f83c_1._value if not local_t2p_l73_0c46b7f83c_1._state else local_t2p_l73_0c46b7f83c_1.get()
        local_t2p_l74_dfd2936577_2 = local_t2p_l74_dfd2936577_2._value if not local_t2p_l74_dfd2936577_2._state else local_t2p_l74_dfd2936577_2.get()
    global _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a, unit_51fda80c043a, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_jsBrowserWindow_3400974a2a = True
    try:
        value_4 = local_t2p_l72_8a8b358134_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        local_t2p_l75_8904cfc5f1_6 = value_6
        value_8 = local_t2p_l73_0c46b7f83c_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
        value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_10, "EventTarget", True, True)
        value_12 = _Cell("onresize")
        value_13 = _Cell("onscroll")
        value_14 = _Cell("onscrollend")
        value_15 = _Vector([value_12, value_13, value_14], 3)
        local_t2p_l76_7abea40ec6_15 = _Cell(value_15)
        value_17 = local_t2p_l76_7abea40ec6_15
        value_18 = value_17
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_11, "VisualViewport.prototype", value_18, True)
        local_t2p_l77_93acd82ba8_19 = value_19
        value_21 = local_t2p_l77_93acd82ba8_19
        value_22 = _Vector([], 0)
        local_t2p_l78_74f2c69a00_22 = _Cell(value_22)
        value_24 = local_t2p_l78_74f2c69a00_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_21, "VisualViewport", value_25, True)
        local_t2p_l79_e582939d8a_26 = value_26
        def value_28():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_28()
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21), (state, ))
        value_29 = value_28()
        def value_30():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_30()
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22), (state, ))
        value_31 = value_30()
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, "VisualViewport", 0.0, value_29, value_31, "function VisualViewport() { [native code] }", True)
        local_t2p_l80_57d75c6e32_32 = value_32
        value_34 = local_t2p_l75_8904cfc5f1_6
        value_35 = value_34.tag
        value_36 = value_35 != 7
        value_37 = value_36
        if not value_36:
            value_38 = local_t2p_l80_57d75c6e32_32
            value_39 = value_38.tag
            value_40 = value_39 != 7
            value_37 = value_40
        value_41 = value_37
        if not value_37:
            value_42 = local_t2p_l77_93acd82ba8_19
            value_43 = value_42.tag
            value_44 = value_43 != 7
            value_41 = value_44
        value_45 = value_41
        if not value_41:
            value_46 = local_t2p_l79_e582939d8a_26
            value_47 = value_46.tag
            value_48 = value_47 != 7
            value_45 = value_48
        if value_45:
            value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: visual viewport requires its document realm", True)
            return None
        else:
            pass
        value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        local_t2p_l81_ac80d6242e_50 = value_50
        value_52 = local_t2p_l77_93acd82ba8_19
        value_53 = local_t2p_l81_ac80d6242e_50
        value_54 = _Cell(value_53)
        value_55 = _Vector([value_54], 1)
        local_t2p_l82_620cd159b2_55 = _Cell(value_55)
        value_57 = local_t2p_l82_620cd159b2_55
        value_58 = value_57
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_52, value_58, True)
        value_60 = local_t2p_l79_e582939d8a_26
        value_61 = local_t2p_l81_ac80d6242e_50
        value_62 = _Cell(value_61)
        value_63 = _Vector([value_62], 1)
        local_t2p_l83_8862fa430a_63 = _Cell(value_63)
        value_65 = local_t2p_l83_8862fa430a_63
        value_66 = value_65
        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_60, value_66, True)
        value_68 = local_t2p_l77_93acd82ba8_19
        if value_68.tag != 7:
            raise PortableFault(1, None)
        value_69 = (value_68._payload[0] if type(value_68._payload) is tuple else value_68._payload[0].get())
        value_70 = local_t2p_l81_ac80d6242e_50
        value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "VisualViewport", True)
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_69, value_70, value_71, False, False, True, True)
        value_73 = local_t2p_l77_93acd82ba8_19
        if value_73.tag != 7:
            raise PortableFault(1, None)
        value_74 = (value_73._payload[0] if type(value_73._payload) is tuple else value_73._payload[0].get())
        value_75 = local_t2p_l80_57d75c6e32_32
        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_74, "constructor", value_75, False, True, True, True)
        value_77 = local_t2p_l80_57d75c6e32_32
        if value_77.tag != 7:
            raise PortableFault(1, None)
        value_78 = (value_77._payload[0] if type(value_77._payload) is tuple else value_77._payload[0].get())
        value_79 = local_t2p_l77_93acd82ba8_19
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_78, "prototype", value_79, False, False, False, True)
        value_81 = None
        try:
            value_83 = local_t2p_l79_e582939d8a_26
            if value_83.tag != 7:
                raise PortableFault(1, None)
            value_84 = (value_83._payload[0] if type(value_83._payload) is tuple else value_83._payload[0].get())
            if value_84 is None:
                raise PortableFault(1, None)
            value_85 = value_84._value if not value_84._state else value_84.get()
            value_82 = value_85
        except PortableFault as value_86:
            value_81 = value_86
            value_82 = None
        if value_81 is not None:
            raise value_81
        value_82._cell(10).value = True
        value_87 = local_t2p_l73_0c46b7f83c_1
        value_88 = local_t2p_l79_e582939d8a_26
        value_89 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_87, value_88, True)
        value_90 = local_t2p_l74_dfd2936577_2
        value_91 = _Cell(value_90)
        def value_92(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6(state, capture0, _Cell(argument1))
            def clone():
                value_93 = capture0._value if not capture0._state else capture0.get()
                value_94 = _storage._copy_e18b50ad06c684(value_93, True)
                value_95 = _Cell(value_94)
                return value_92(value_95)
            return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6), (state, capture0,))
        value_96 = value_92(value_91)
        local_t2p_l84_b80febd6a6_96 = value_96
        value_98 = [_Cell(item) for item in ("width", "height", "pageLeft", "pageTop", "offsetLeft", "offsetTop", "scale",)]
        value_99 = _Vector(value_98, 7)
        local_t2p_l85_d19e62c43f_99 = _Cell(value_99)
        value_101 = local_t2p_l85_d19e62c43f_99
        value_102 = value_101
        local_t2p_l86_e42fdd540d_102 = value_102
        local_t2p_l87_b8501ed3b0_103 = 0.0
        while True:
            value_105 = local_t2p_l87_b8501ed3b0_103
            value_106 = local_t2p_l86_e42fdd540d_102
            if value_106 is None:
                raise PortableFault(1, None)
            value_107 = value_106._value if not value_106._state else value_106.get()
            value_108 = len(value_107.cells)
            value_109 = int(value_108) & ((1 << 64) - 1)
            value_110 = float(value_109)
            value_111 = value_105 < value_110
            value_112 = value_111
            if not value_112:
                break
            try:
                value_113 = local_t2p_l86_e42fdd540d_102
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113._value if not value_113._state else value_113.get()
                value_115 = local_t2p_l87_b8501ed3b0_103
                value_116 = value_115
                if math.isnan(value_116):
                    value_116 = 0
                elif math.isinf(value_116):
                    value_116 = ((1 << 64) - 1) if value_116 > 0 else 0
                else:
                    value_116 = int(value_116)
                value_117 = int(value_116) & ((1 << 64) - 1)
                if value_117 < 0 or value_117 >= len(value_114.cells):
                    raise PortableFault(1, None)
                value_118 = value_114.cells[value_117]
                value_118 = value_118._value if not value_118._state else value_118.get()
                local_t2p_l88_53a4f681e3_118 = value_118
                value_120 = local_t2p_l88_53a4f681e3_118
                value_121 = "get " + value_120
                value_122 = local_t2p_l88_53a4f681e3_118
                value_123 = "function get " + value_122
                value_124 = value_123 + "() { [native code] }"
                value_125 = local_t2p_l72_8a8b358134_0
                value_126 = _Cell(value_125)
                value_127 = local_t2p_l79_e582939d8a_26
                value_128 = _Cell(value_127)
                value_129 = local_t2p_l84_b80febd6a6_96
                value_130 = _Cell(value_129)
                value_131 = local_t2p_l88_53a4f681e3_118
                value_132 = _Cell(value_131)
                def value_133(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_134 = capture0._value if not capture0._state else capture0.get()
                        value_135 = _Cell(value_134)
                        value_136 = capture1._value if not capture1._state else capture1.get()
                        value_137 = _storage._copy_e18b50ad06c684(value_136, True)
                        value_138 = _Cell(value_137)
                        value_139 = capture2._value if not capture2._state else capture2.get()
                        value_140 = value_139.clone() if value_139 is not None else None
                        value_141 = _Cell(value_140)
                        value_142 = capture3._value if not capture3._state else capture3.get()
                        value_143 = _Cell(value_142)
                        return value_133(value_135, value_138, value_141, value_143)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3), (state, capture0, capture1, capture2, capture3,))
                value_144 = value_133(value_126, value_128, value_130, value_132)
                value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_121, 0.0, value_124, False, True, value_144, True)
                local_t2p_l89_8ab40717a2_145 = value_145
                value_147 = local_t2p_l77_93acd82ba8_19
                if value_147.tag != 7:
                    raise PortableFault(1, None)
                value_148 = (value_147._payload[0] if type(value_147._payload) is tuple else value_147._payload[0].get())
                value_149 = local_t2p_l88_53a4f681e3_118
                value_150 = local_t2p_l89_8ab40717a2_145
                value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_148, value_149, value_150, value_151, True, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_153 = local_t2p_l87_b8501ed3b0_103
                value_154 = value_153 + 1.0
                local_t2p_l87_b8501ed3b0_103 = value_154
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l90_7eadb0def4_154 = 0.0
        while True:
            value_156 = local_t2p_l90_7eadb0def4_154
            value_157 = local_t2p_l75_8904cfc5f1_6
            if value_157.tag != 7:
                raise PortableFault(1, None)
            value_158 = (value_157._payload[0] if type(value_157._payload) is tuple else value_157._payload[0].get())
            if value_158 is None:
                raise PortableFault(1, None)
            value_159 = value_158._value if not value_158._state else value_158.get()
            value_160 = (value_159._fields[3].get() if value_159._addressed & (1 << 3) else value_159._fields[3])
            if value_160 is None:
                raise PortableFault(1, None)
            value_161 = value_160._value if not value_160._state else value_160.get()
            value_162 = len(value_161.cells)
            value_163 = int(value_162) & ((1 << 64) - 1)
            value_164 = float(value_163)
            value_165 = value_156 < value_164
            value_166 = value_165
            if not value_166:
                break
            try:
                value_167 = local_t2p_l75_8904cfc5f1_6
                if value_167.tag != 7:
                    raise PortableFault(1, None)
                value_168 = (value_167._payload[0] if type(value_167._payload) is tuple else value_167._payload[0].get())
                if value_168 is None:
                    raise PortableFault(1, None)
                value_169 = value_168._value if not value_168._state else value_168.get()
                value_170 = (value_169._fields[3].get() if value_169._addressed & (1 << 3) else value_169._fields[3])
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170._value if not value_170._state else value_170.get()
                value_172 = local_t2p_l90_7eadb0def4_154
                value_173 = value_172
                if math.isnan(value_173):
                    value_173 = 0
                elif math.isinf(value_173):
                    value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                else:
                    value_173 = int(value_173)
                value_174 = int(value_173) & ((1 << 64) - 1)
                if value_174 < 0 or value_174 >= len(value_171.cells):
                    raise PortableFault(1, None)
                value_175 = value_171.cells[value_174]
                value_175 = value_175._value if not value_175._state else value_175.get()
                local_t2p_l91_73f9084c56_175 = value_175
                value_177 = local_t2p_l91_73f9084c56_175
                if value_177 is None:
                    raise PortableFault(1, None)
                value_178 = value_177._value if not value_177._state else value_177.get()
                value_179 = (value_178._fields[0].get() if value_178._addressed & (1 << 0) else value_178._fields[0])
                value_180 = value_179.tag
                value_181 = value_180 != 4
                if value_181:
                    raise _Continue()
                else:
                    pass
                value_182 = local_t2p_l91_73f9084c56_175
                if value_182 is None:
                    raise PortableFault(1, None)
                value_183 = value_182._value if not value_182._state else value_182.get()
                value_184 = (value_183._fields[0].get() if value_183._addressed & (1 << 0) else value_183._fields[0])
                if value_184.tag != 4:
                    raise PortableFault(1, None)
                value_185 = (value_184._payload[0] if type(value_184._payload) is tuple else value_184._payload[0].get())
                local_t2p_l92_887e886a3b_185 = value_185
                value_187 = local_t2p_l92_887e886a3b_185
                value_188 = value_187 == "VisualViewport"
                if value_188:
                    value_189 = None
                    try:
                        value_191 = local_t2p_l91_73f9084c56_175
                        if value_191 is None:
                            raise PortableFault(1, None)
                        value_192 = value_191._value if not value_191._state else value_191.get()
                        value_190 = value_192
                    except PortableFault as value_193:
                        value_189 = value_193
                        value_190 = None
                    value_194 = local_t2p_l80_57d75c6e32_32
                    if value_189 is not None:
                        raise value_189
                    value_190._cell(1).value = value_194
                    value_195 = None
                    try:
                        value_197 = local_t2p_l91_73f9084c56_175
                        if value_197 is None:
                            raise PortableFault(1, None)
                        value_198 = value_197._value if not value_197._state else value_197.get()
                        value_196 = value_198
                    except PortableFault as value_199:
                        value_195 = value_199
                        value_196 = None
                    if value_195 is not None:
                        raise value_195
                    value_196._cell(8).value = ""
                    raise _Continue()
                else:
                    pass
                value_200 = local_t2p_l92_887e886a3b_185
                value_201 = value_200 == "scroll"
                value_202 = value_201
                if not value_201:
                    value_203 = local_t2p_l92_887e886a3b_185
                    value_204 = value_203 == "scrollBy"
                    value_202 = value_204
                value_205 = value_202
                if not value_202:
                    value_206 = local_t2p_l92_887e886a3b_185
                    value_207 = value_206 == "scrollTo"
                    value_205 = value_207
                if value_205:
                    value_208 = None
                    try:
                        value_210 = local_t2p_l91_73f9084c56_175
                        if value_210 is None:
                            raise PortableFault(1, None)
                        value_211 = value_210._value if not value_210._state else value_210.get()
                        value_209 = value_211
                    except PortableFault as value_212:
                        value_208 = value_212
                        value_209 = None
                    value_213 = local_t2p_l92_887e886a3b_185
                    value_214 = local_t2p_l92_887e886a3b_185
                    value_215 = "function " + value_214
                    value_216 = value_215 + "() { [native code] }"
                    value_217 = local_t2p_l74_dfd2936577_2
                    value_218 = _Cell(value_217)
                    value_219 = local_t2p_l75_8904cfc5f1_6
                    value_220 = _Cell(value_219)
                    value_221 = local_t2p_l92_887e886a3b_185
                    value_222 = _Cell(value_221)
                    def value_223(capture0, capture1, capture2):
                        def invoke(argument3, argument4, argument5, argument6):
                            return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                        def clone():
                            value_224 = capture0._value if not capture0._state else capture0.get()
                            value_225 = _storage._copy_e18b50ad06c684(value_224, True)
                            value_226 = _Cell(value_225)
                            value_227 = capture1._value if not capture1._state else capture1.get()
                            value_228 = _storage._copy_e18b50ad06c684(value_227, True)
                            value_229 = _Cell(value_228)
                            value_230 = capture2._value if not capture2._state else capture2.get()
                            value_231 = _Cell(value_230)
                            return value_223(value_226, value_229, value_231)
                        return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f), (state, capture0, capture1, capture2,))
                    value_232 = value_223(value_218, value_220, value_222)
                    value_233 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_213, 0.0, value_216, False, True, value_232, True)
                    if value_208 is not None:
                        raise value_208
                    value_209._cell(1).value = value_233
                    value_234 = None
                    try:
                        value_236 = local_t2p_l91_73f9084c56_175
                        if value_236 is None:
                            raise PortableFault(1, None)
                        value_237 = value_236._value if not value_236._state else value_236.get()
                        value_235 = value_237
                    except PortableFault as value_238:
                        value_234 = value_238
                        value_235 = None
                    if value_234 is not None:
                        raise value_234
                    value_235._cell(8).value = ""
                    raise _Continue()
                else:
                    pass
                value_239 = local_t2p_l92_887e886a3b_185
                value_240 = value_239 != "visualViewport"
                value_241 = value_240
                if value_240:
                    value_242 = local_t2p_l92_887e886a3b_185
                    value_243 = value_242 != "scrollX"
                    value_241 = value_243
                value_244 = value_241
                if value_241:
                    value_245 = local_t2p_l92_887e886a3b_185
                    value_246 = value_245 != "scrollY"
                    value_244 = value_246
                value_247 = value_244
                if value_244:
                    value_248 = local_t2p_l92_887e886a3b_185
                    value_249 = value_248 != "pageXOffset"
                    value_247 = value_249
                value_250 = value_247
                if value_247:
                    value_251 = local_t2p_l92_887e886a3b_185
                    value_252 = value_251 != "pageYOffset"
                    value_250 = value_252
                if value_250:
                    raise _Continue()
                else:
                    pass
                value_253 = None
                try:
                    value_255 = local_t2p_l91_73f9084c56_175
                    if value_255 is None:
                        raise PortableFault(1, None)
                    value_256 = value_255._value if not value_255._state else value_255.get()
                    value_254 = value_256
                except PortableFault as value_257:
                    value_253 = value_257
                    value_254 = None
                value_258 = local_t2p_l92_887e886a3b_185
                value_259 = "get " + value_258
                value_260 = local_t2p_l92_887e886a3b_185
                value_261 = "function get " + value_260
                value_262 = value_261 + "() { [native code] }"
                value_263 = local_t2p_l75_8904cfc5f1_6
                value_264 = _Cell(value_263)
                value_265 = local_t2p_l79_e582939d8a_26
                value_266 = _Cell(value_265)
                value_267 = local_t2p_l84_b80febd6a6_96
                value_268 = _Cell(value_267)
                value_269 = local_t2p_l92_887e886a3b_185
                value_270 = _Cell(value_269)
                def value_271(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_272 = capture0._value if not capture0._state else capture0.get()
                        value_273 = _storage._copy_e18b50ad06c684(value_272, True)
                        value_274 = _Cell(value_273)
                        value_275 = capture1._value if not capture1._state else capture1.get()
                        value_276 = _storage._copy_e18b50ad06c684(value_275, True)
                        value_277 = _Cell(value_276)
                        value_278 = capture2._value if not capture2._state else capture2.get()
                        value_279 = value_278.clone() if value_278 is not None else None
                        value_280 = _Cell(value_279)
                        value_281 = capture3._value if not capture3._state else capture3.get()
                        value_282 = _Cell(value_281)
                        return value_271(value_274, value_277, value_280, value_282)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847), (state, capture0, capture1, capture2, capture3,))
                value_283 = value_271(value_264, value_266, value_268, value_270)
                value_284 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_259, 0.0, value_262, False, True, value_283, True)
                if value_253 is not None:
                    raise value_253
                value_254._cell(2).value = value_284
                value_285 = None
                try:
                    value_287 = local_t2p_l91_73f9084c56_175
                    if value_287 is None:
                        raise PortableFault(1, None)
                    value_288 = value_287._value if not value_287._state else value_287.get()
                    value_286 = value_288
                except PortableFault as value_289:
                    value_285 = value_289
                    value_286 = None
                value_290 = local_t2p_l92_887e886a3b_185
                value_291 = "set " + value_290
                value_292 = local_t2p_l92_887e886a3b_185
                value_293 = "function set " + value_292
                value_294 = value_293 + "() { [native code] }"
                value_295 = local_t2p_l75_8904cfc5f1_6
                value_296 = _Cell(value_295)
                value_297 = local_t2p_l92_887e886a3b_185
                value_298 = _Cell(value_297)
                def value_299(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_300 = capture0._value if not capture0._state else capture0.get()
                        value_301 = _storage._copy_e18b50ad06c684(value_300, True)
                        value_302 = _Cell(value_301)
                        value_303 = capture1._value if not capture1._state else capture1.get()
                        value_304 = _Cell(value_303)
                        return value_299(value_302, value_304)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21), (state, capture0, capture1,))
                value_305 = value_299(value_296, value_298)
                value_306 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_291, 1.0, value_294, False, True, value_305, True)
                if value_285 is not None:
                    raise value_285
                value_286._cell(3).value = value_306
                value_307 = None
                try:
                    value_309 = local_t2p_l91_73f9084c56_175
                    if value_309 is None:
                        raise PortableFault(1, None)
                    value_310 = value_309._value if not value_309._state else value_309.get()
                    value_308 = value_310
                except PortableFault as value_311:
                    value_307 = value_311
                    value_308 = None
                if value_307 is not None:
                    raise value_307
                value_308._cell(8).value = ""
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_312 = local_t2p_l90_7eadb0def4_154
                value_313 = value_312 + 1.0
                local_t2p_l90_7eadb0def4_154 = value_313
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2, local_t2p_l96_15cb31a92e_3, local_t2p_l97_710aa6b62f_4, local_t2p_l98_fb80d8a83a_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7"
    if not _by_value:
        local_t2p_l93_bae8f70828_0 = local_t2p_l93_bae8f70828_0._value if not local_t2p_l93_bae8f70828_0._state else local_t2p_l93_bae8f70828_0.get()
        local_t2p_l94_457d2acd90_1 = local_t2p_l94_457d2acd90_1._value if not local_t2p_l94_457d2acd90_1._state else local_t2p_l94_457d2acd90_1.get()
        local_t2p_l97_710aa6b62f_4 = local_t2p_l97_710aa6b62f_4._value if not local_t2p_l97_710aa6b62f_4._state else local_t2p_l97_710aa6b62f_4.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_2_b25d29c4d7 = True
    try:
        value_7 = local_t2p_l97_710aa6b62f_4
        value_8 = value_7.tag
        value_9 = value_8 != 0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l97_710aa6b62f_4
            value_12 = value_11.tag
            value_13 = value_12 != 1
            value_10 = value_13
        value_14 = value_10
        if value_10:
            value_15 = local_t2p_l97_710aa6b62f_4
            value_16 = local_t2p_l94_457d2acd90_1
            value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_15, value_16, True)
            value_18 = not (value_17)
            value_14 = value_18
        if value_14:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l93_bae8f70828_0
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2a6b1038f0(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2a6b1038f0"
    if not _by_value:
        local_t2p_l99_92f082e013_0 = local_t2p_l99_92f082e013_0._value if not local_t2p_l99_92f082e013_0._state else local_t2p_l99_92f082e013_0.get()
        local_t2p_l100_b145b592de_1 = local_t2p_l100_b145b592de_1._value if not local_t2p_l100_b145b592de_1._state else local_t2p_l100_b145b592de_1.get()
    try:
        value_3 = local_t2p_l99_92f082e013_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        local_t2p_l101_11840e347f_5 = value_5
        value_7 = None
        try:
            value_9 = local_t2p_l99_92f082e013_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = local_t2p_l100_b145b592de_1
        if value_7 is not None:
            raise value_7
        value_8._cell(0).value = value_12
        value_13 = local_t2p_l101_11840e347f_5
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178(state, local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_2bf7241178 = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser EventTarget construction needs its original event protocol", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d(state, local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_4_936626e75d = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser EventTarget construction needs its original event protocol", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_57b1492b2b = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal constructor", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_5_dde23ee8ce = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'Window': Illegal constructor", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b(state, local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, local_t2p_l112_d2555c70f0_2, local_t2p_l113_2af19f2002_3, local_t2p_l114_c1b047f1d0_4, local_t2p_l115_7d3eede67d_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b"
    if not _by_value:
        local_t2p_l110_ea352cdc7a_0 = local_t2p_l110_ea352cdc7a_0._value if not local_t2p_l110_ea352cdc7a_0._state else local_t2p_l110_ea352cdc7a_0.get()
        local_t2p_l111_90fcc95819_1 = local_t2p_l111_90fcc95819_1._value if not local_t2p_l111_90fcc95819_1._state else local_t2p_l111_90fcc95819_1.get()
        local_t2p_l114_c1b047f1d0_4 = local_t2p_l114_c1b047f1d0_4._value if not local_t2p_l114_c1b047f1d0_4._state else local_t2p_l114_c1b047f1d0_4.get()
        local_t2p_l115_7d3eede67d_5 = local_t2p_l115_7d3eede67d_5._value if not local_t2p_l115_7d3eede67d_5._state else local_t2p_l115_7d3eede67d_5.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b = True
    try:
        value_7 = local_t2p_l114_c1b047f1d0_4
        value_8 = value_7.tag
        value_9 = value_8 != 0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l114_c1b047f1d0_4
            value_12 = value_11.tag
            value_13 = value_12 != 1
            value_10 = value_13
        value_14 = value_10
        if value_10:
            value_15 = local_t2p_l114_c1b047f1d0_4
            value_16 = local_t2p_l111_90fcc95819_1
            value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_15, value_16, True)
            value_18 = not (value_17)
            value_14 = value_18
        if value_14:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l115_7d3eede67d_5
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = len(value_21.cells)
        value_23 = int(value_22) & ((1 << 64) - 1)
        value_24 = float(value_23)
        value_25 = value_24 == 0.0
        if value_25:
            value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to execute 'reportError' on 'Window': 1 argument required, but only 0 present.", True)
            return value_26
        else:
            pass
        value_27 = local_t2p_l110_ea352cdc7a_0
        value_28 = local_t2p_l115_7d3eede67d_5
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = 0.0
        if math.isnan(value_30):
            value_30 = 0
        elif math.isinf(value_30):
            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
        else:
            value_30 = int(value_30)
        value_31 = int(value_30) & ((1 << 64) - 1)
        if value_31 < 0 or value_31 >= len(value_29.cells):
            raise PortableFault(1, None)
        value_32 = value_29.cells[value_31]
        value_32 = value_32._value if not value_32._state else value_32.get()
        if value_27 is None:
            raise PortableFault(1, None)
        value_33 = value_27.invoke(value_32)
        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984(state, local_t2p_l116_1b5eaeac14_0, local_t2p_l117_eddef7ff3e_1, local_t2p_l118_0f6ac37989_2, local_t2p_l119_ee62bc8e3f_3, local_t2p_l120_83e9545801_4, local_t2p_l121_e79894b9e9_5, local_t2p_l122_6062ad4e09_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984"
    if not _by_value:
        local_t2p_l116_1b5eaeac14_0 = local_t2p_l116_1b5eaeac14_0._value if not local_t2p_l116_1b5eaeac14_0._state else local_t2p_l116_1b5eaeac14_0.get()
        local_t2p_l117_eddef7ff3e_1 = local_t2p_l117_eddef7ff3e_1._value if not local_t2p_l117_eddef7ff3e_1._state else local_t2p_l117_eddef7ff3e_1.get()
        local_t2p_l118_0f6ac37989_2 = local_t2p_l118_0f6ac37989_2._value if not local_t2p_l118_0f6ac37989_2._state else local_t2p_l118_0f6ac37989_2.get()
        local_t2p_l119_ee62bc8e3f_3 = local_t2p_l119_ee62bc8e3f_3._value if not local_t2p_l119_ee62bc8e3f_3._state else local_t2p_l119_ee62bc8e3f_3.get()
        local_t2p_l120_83e9545801_4 = local_t2p_l120_83e9545801_4._value if not local_t2p_l120_83e9545801_4._state else local_t2p_l120_83e9545801_4.get()
        local_t2p_l121_e79894b9e9_5 = local_t2p_l121_e79894b9e9_5._value if not local_t2p_l121_e79894b9e9_5._state else local_t2p_l121_e79894b9e9_5.get()
        local_t2p_l122_6062ad4e09_6 = local_t2p_l122_6062ad4e09_6._value if not local_t2p_l122_6062ad4e09_6._state else local_t2p_l122_6062ad4e09_6.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_6_337c28e984 = True
    try:
        value_8 = local_t2p_l122_6062ad4e09_6
        value_9 = value_8 == "Window"
        if value_9:
            value_10 = local_t2p_l121_e79894b9e9_5
            return value_10
        else:
            pass
        value_11 = local_t2p_l122_6062ad4e09_6
        value_12 = value_11 == "EventTarget"
        if value_12:
            value_13 = local_t2p_l120_83e9545801_4
            return value_13
        else:
            pass
        value_14 = local_t2p_l122_6062ad4e09_6
        value_15 = value_14 == "setTimeout"
        if value_15:
            value_16 = local_t2p_l119_ee62bc8e3f_3
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
            return value_18
        else:
            pass
        value_19 = local_t2p_l122_6062ad4e09_6
        value_20 = value_19 == "clearTimeout"
        if value_20:
            value_21 = local_t2p_l119_ee62bc8e3f_3
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
            return value_23
        else:
            pass
        value_24 = local_t2p_l122_6062ad4e09_6
        value_25 = value_24 == "setInterval"
        if value_25:
            value_26 = local_t2p_l119_ee62bc8e3f_3
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
            return value_28
        else:
            pass
        value_29 = local_t2p_l122_6062ad4e09_6
        value_30 = value_29 == "clearInterval"
        if value_30:
            value_31 = local_t2p_l119_ee62bc8e3f_3
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[5].get() if value_32._addressed & (1 << 5) else value_32._fields[5])
            return value_33
        else:
            pass
        value_34 = local_t2p_l122_6062ad4e09_6
        value_35 = value_34 == "queueMicrotask"
        if value_35:
            value_36 = local_t2p_l119_ee62bc8e3f_3
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = (value_37._fields[6].get() if value_37._addressed & (1 << 6) else value_37._fields[6])
            return value_38
        else:
            pass
        value_39 = local_t2p_l122_6062ad4e09_6
        value_40 = value_39 == "reportError"
        if value_40:
            value_41 = local_t2p_l116_1b5eaeac14_0
            value_42 = _Cell(value_41)
            value_43 = local_t2p_l118_0f6ac37989_2
            value_44 = _Cell(value_43)
            def value_45(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_46 = capture0._value if not capture0._state else capture0.get()
                    value_47 = value_46.clone() if value_46 is not None else None
                    value_48 = _Cell(value_47)
                    value_49 = capture1._value if not capture1._state else capture1.get()
                    value_50 = _storage._copy_e18b50ad06c684(value_49, True)
                    value_51 = _Cell(value_50)
                    return value_45(value_48, value_51)
                return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_6_b8eeb1bb2b), (state, capture0, capture1,))
            value_52 = value_45(value_42, value_44)
            value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "reportError", 1.0, "function reportError() { [native code] }", False, True, value_52, True)
            return value_53
        else:
            pass
        value_54 = local_t2p_l117_eddef7ff3e_1
        value_55 = local_t2p_l122_6062ad4e09_6
        if value_54 is None:
            raise PortableFault(1, None)
        value_56 = value_54.invoke(value_55)
        return value_56
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c(state, local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1, local_t2p_l125_dfc203f750_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c"
    if not _by_value:
        local_t2p_l123_b768544202_0 = local_t2p_l123_b768544202_0._value if not local_t2p_l123_b768544202_0._state else local_t2p_l123_b768544202_0.get()
        local_t2p_l124_90f030d837_1 = local_t2p_l124_90f030d837_1._value if not local_t2p_l124_90f030d837_1._state else local_t2p_l124_90f030d837_1.get()
        local_t2p_l125_dfc203f750_2 = local_t2p_l125_dfc203f750_2._value if not local_t2p_l125_dfc203f750_2._state else local_t2p_l125_dfc203f750_2.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_7_af35683c5c = True
    try:
        local_t2p_l126_a538c967b7_3 = 0.0
        while True:
            value_5 = local_t2p_l126_a538c967b7_3
            value_6 = local_t2p_l123_b768544202_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = value_5 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l123_b768544202_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l126_a538c967b7_3
                value_20 = value_19
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_21 < 0 or value_21 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_22 = value_18.cells[value_21]
                value_22 = value_22._value if not value_22._state else value_22.get()
                local_t2p_l127_ca7e0756c7_22 = value_22
                value_24 = local_t2p_l127_ca7e0756c7_22
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                value_27 = local_t2p_l125_dfc203f750_2
                value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_26, value_27, True)
                if value_28:
                    value_29 = local_t2p_l127_ca7e0756c7_22
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = (value_30._fields[8].get() if value_30._addressed & (1 << 8) else value_30._fields[8])
                    value_32 = value_31 == ""
                    if value_32:
                        return None
                    else:
                        pass
                    value_33 = local_t2p_l127_ca7e0756c7_22
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[4].get() if value_34._addressed & (1 << 4) else value_34._fields[4])
                    value_36 = value_35
                    if not value_35:
                        value_37 = local_t2p_l125_dfc203f750_2
                        value_38 = value_37.tag
                        value_39 = value_38 != 4
                        value_36 = value_39
                    if value_36:
                        value_40 = local_t2p_l127_ca7e0756c7_22
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40._value if not value_40._state else value_40.get()
                        value_42 = (value_41._fields[8].get() if value_41._addressed & (1 << 8) else value_41._fields[8])
                        value_43 = "t2p: " + value_42
                        value_44 = value_43 + " needs its original browser binding"
                        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_44, True)
                        return None
                    else:
                        pass
                    value_46 = None
                    try:
                        value_48 = local_t2p_l127_ca7e0756c7_22
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48._value if not value_48._state else value_48.get()
                        value_47 = value_49
                    except PortableFault as value_50:
                        value_46 = value_50
                        value_47 = None
                    value_51 = local_t2p_l124_90f030d837_1
                    value_52 = local_t2p_l125_dfc203f750_2
                    if value_52.tag != 4:
                        raise PortableFault(1, None)
                    value_53 = (value_52._payload[0] if type(value_52._payload) is tuple else value_52._payload[0].get())
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_54 = value_51.invoke(value_53)
                    if value_46 is not None:
                        raise value_46
                    value_47._cell(1).value = value_54
                    value_55 = None
                    try:
                        value_57 = local_t2p_l127_ca7e0756c7_22
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57._value if not value_57._state else value_57.get()
                        value_56 = value_58
                    except PortableFault as value_59:
                        value_55 = value_59
                        value_56 = None
                    if value_55 is not None:
                        raise value_55
                    value_56._cell(8).value = ""
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_60 = local_t2p_l126_a538c967b7_3
                value_61 = value_60 + 1.0
                local_t2p_l126_a538c967b7_3 = value_61
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_8_913e978f56(state, local_t2p_l128_3a025aedb1_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_8_913e978f56"
    if not _by_value:
        local_t2p_l128_3a025aedb1_0 = local_t2p_l128_3a025aedb1_0._value if not local_t2p_l128_3a025aedb1_0._state else local_t2p_l128_3a025aedb1_0.get()
    _leaf_result = None
    value_2 = local_t2p_l128_3a025aedb1_0
    value_3 = value_2 == "window"
    value_4 = value_3
    if not value_3:
        value_5 = local_t2p_l128_3a025aedb1_0
        value_6 = value_5 == "self"
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l128_3a025aedb1_0
        value_9 = value_8 == "frames"
        value_7 = value_9
    value_10 = value_7
    if not value_7:
        value_11 = local_t2p_l128_3a025aedb1_0
        value_12 = value_11 == "parent"
        value_10 = value_12
    value_13 = value_10
    if not value_10:
        value_14 = local_t2p_l128_3a025aedb1_0
        value_15 = value_14 == "top"
        value_13 = value_15
    _leaf_result = value_13
    return _leaf_result

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0(state, local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0"
    if not _by_value:
        local_t2p_l129_56603719a4_0 = local_t2p_l129_56603719a4_0._value if not local_t2p_l129_56603719a4_0._state else local_t2p_l129_56603719a4_0.get()
        local_t2p_l130_57da4bd172_1 = local_t2p_l130_57da4bd172_1._value if not local_t2p_l130_57da4bd172_1._state else local_t2p_l130_57da4bd172_1.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_d80a709df0 = True
    try:
        value_3 = local_t2p_l130_57da4bd172_1
        value_4 = value_3.tag
        value_5 = value_4 != 0
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l130_57da4bd172_1
            value_8 = value_7.tag
            value_9 = value_8 != 1
            value_6 = value_9
        value_10 = value_6
        if value_6:
            value_11 = local_t2p_l130_57da4bd172_1
            value_12 = local_t2p_l129_56603719a4_0
            value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_11, value_12, True)
            value_14 = not (value_13)
            value_10 = value_14
        if value_10:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_8_eddc8199ca(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4, local_t2p_l136_ae846fa7aa_5, local_t2p_l137_81d478ef98_6, local_t2p_l138_ca7e7b6362_7, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_8_eddc8199ca"
    if not _by_value:
        local_t2p_l131_8161343142_0 = local_t2p_l131_8161343142_0._value if not local_t2p_l131_8161343142_0._state else local_t2p_l131_8161343142_0.get()
        local_t2p_l132_5f21fb8a24_1 = local_t2p_l132_5f21fb8a24_1._value if not local_t2p_l132_5f21fb8a24_1._state else local_t2p_l132_5f21fb8a24_1.get()
        local_t2p_l133_93c8fd8dd5_2 = local_t2p_l133_93c8fd8dd5_2._value if not local_t2p_l133_93c8fd8dd5_2._state else local_t2p_l133_93c8fd8dd5_2.get()
        local_t2p_l134_a802cd0be7_3 = local_t2p_l134_a802cd0be7_3._value if not local_t2p_l134_a802cd0be7_3._state else local_t2p_l134_a802cd0be7_3.get()
        local_t2p_l137_81d478ef98_6 = local_t2p_l137_81d478ef98_6._value if not local_t2p_l137_81d478ef98_6._state else local_t2p_l137_81d478ef98_6.get()
    try:
        value_9 = local_t2p_l133_93c8fd8dd5_2
        value_10 = local_t2p_l137_81d478ef98_6
        if value_9 is None:
            raise PortableFault(1, None)
        value_11 = value_9.invoke(value_10)
        value_12 = local_t2p_l134_a802cd0be7_3
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
        value_15 = value_14 == "event"
        if value_15:
            value_17 = local_t2p_l131_8161343142_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
            value_16 = value_19
        else:
            value_20 = local_t2p_l132_5f21fb8a24_1
            value_16 = value_20
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3, local_t2p_l143_6d81c35155_4, local_t2p_l144_afba9a0f90_5, local_t2p_l145_0cd52f4c23_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8"
    if not _by_value:
        local_t2p_l139_5521bc3a57_0 = local_t2p_l139_5521bc3a57_0._value if not local_t2p_l139_5521bc3a57_0._state else local_t2p_l139_5521bc3a57_0.get()
        local_t2p_l140_e536a2cffc_1 = local_t2p_l140_e536a2cffc_1._value if not local_t2p_l140_e536a2cffc_1._state else local_t2p_l140_e536a2cffc_1.get()
        local_t2p_l141_870182163f_2 = local_t2p_l141_870182163f_2._value if not local_t2p_l141_870182163f_2._state else local_t2p_l141_870182163f_2.get()
        local_t2p_l144_afba9a0f90_5 = local_t2p_l144_afba9a0f90_5._value if not local_t2p_l144_afba9a0f90_5._state else local_t2p_l144_afba9a0f90_5.get()
        local_t2p_l145_0cd52f4c23_6 = local_t2p_l145_0cd52f4c23_6._value if not local_t2p_l145_0cd52f4c23_6._state else local_t2p_l145_0cd52f4c23_6.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_8_7382c821a8 = True
    try:
        value_8 = local_t2p_l140_e536a2cffc_1
        value_9 = local_t2p_l144_afba9a0f90_5
        if value_8 is None:
            raise PortableFault(1, None)
        value_10 = value_8.invoke(value_9)
        value_11 = local_t2p_l139_5521bc3a57_0
        value_12 = local_t2p_l141_870182163f_2
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_14, True)
        value_16 = local_t2p_l145_0cd52f4c23_6
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_11, value_15, value_17, True, True, True, True)
        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678(state):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_29c434e678 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: navigation needs a live document owner", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018(state, local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, local_t2p_l148_6d4368a803_2, local_t2p_l149_a3697c3e83_3, local_t2p_l150_e87f8ce08f_4, local_t2p_l151_9fc4f6207a_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018"
    if not _by_value:
        local_t2p_l146_e0c98ecf34_0 = local_t2p_l146_e0c98ecf34_0._value if not local_t2p_l146_e0c98ecf34_0._state else local_t2p_l146_e0c98ecf34_0.get()
        local_t2p_l147_f90dc91665_1 = local_t2p_l147_f90dc91665_1._value if not local_t2p_l147_f90dc91665_1._state else local_t2p_l147_f90dc91665_1.get()
        local_t2p_l150_e87f8ce08f_4 = local_t2p_l150_e87f8ce08f_4._value if not local_t2p_l150_e87f8ce08f_4._state else local_t2p_l150_e87f8ce08f_4.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b5b8854018 = True
    try:
        value_7 = local_t2p_l150_e87f8ce08f_4
        value_8 = local_t2p_l146_e0c98ecf34_0
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_8, True)
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l147_f90dc91665_1
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_12, True)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_06ff39f0f0(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2, local_t2p_l155_a896252f35_3, local_t2p_l156_cfe87aebb9_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_06ff39f0f0"
    if not _by_value:
        local_t2p_l152_3241db987f_0 = local_t2p_l152_3241db987f_0._value if not local_t2p_l152_3241db987f_0._state else local_t2p_l152_3241db987f_0.get()
    try:
        value_6 = local_t2p_l152_3241db987f_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6.invoke()
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8(state, local_t2p_l157_50fb04dc1b_0, local_t2p_l158_d72a5b5a82_1, local_t2p_l159_6525af1b89_2, local_t2p_l160_dba3228c45_3, local_t2p_l161_56399994a4_4, local_t2p_l162_8080691cd2_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8"
    if not _by_value:
        local_t2p_l157_50fb04dc1b_0 = local_t2p_l157_50fb04dc1b_0._value if not local_t2p_l157_50fb04dc1b_0._state else local_t2p_l157_50fb04dc1b_0.get()
        local_t2p_l158_d72a5b5a82_1 = local_t2p_l158_d72a5b5a82_1._value if not local_t2p_l158_d72a5b5a82_1._state else local_t2p_l158_d72a5b5a82_1.get()
        local_t2p_l161_56399994a4_4 = local_t2p_l161_56399994a4_4._value if not local_t2p_l161_56399994a4_4._state else local_t2p_l161_56399994a4_4.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_13f5ec3da8 = True
    try:
        value_7 = local_t2p_l161_56399994a4_4
        value_8 = local_t2p_l157_50fb04dc1b_0
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_8, True)
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l158_d72a5b5a82_1
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_12, True)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3, local_t2p_l167_539316a31d_4, local_t2p_l168_b0cb593167_5, local_t2p_l169_cfb1510321_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298"
    if not _by_value:
        local_t2p_l163_2b47db7f96_0 = local_t2p_l163_2b47db7f96_0._value if not local_t2p_l163_2b47db7f96_0._state else local_t2p_l163_2b47db7f96_0.get()
        local_t2p_l164_eedf7b2887_1 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
        local_t2p_l165_e9f40e69ab_2 = local_t2p_l165_e9f40e69ab_2._value if not local_t2p_l165_e9f40e69ab_2._state else local_t2p_l165_e9f40e69ab_2.get()
        local_t2p_l168_b0cb593167_5 = local_t2p_l168_b0cb593167_5._value if not local_t2p_l168_b0cb593167_5._state else local_t2p_l168_b0cb593167_5.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298 = True
    try:
        value_8 = local_t2p_l168_b0cb593167_5
        value_9 = local_t2p_l164_eedf7b2887_1
        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_8, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l165_e9f40e69ab_2
            value_14 = value_13
            if value_13:
                value_15 = local_t2p_l168_b0cb593167_5
                value_16 = value_15.tag
                value_17 = value_16 == 0
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l168_b0cb593167_5
                    value_20 = value_19.tag
                    value_21 = value_20 == 1
                    value_18 = value_21
                value_14 = value_18
            value_22 = not (value_14)
            value_12 = value_22
        if value_12:
            value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_23
        else:
            pass
        value_24 = local_t2p_l163_2b47db7f96_0
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ffa2a79869(state, local_t2p_l170_ee05324780_0, local_t2p_l171_a234491217_1, local_t2p_l172_329f1406cf_2, local_t2p_l173_06567c6827_3, local_t2p_l174_40543aba3e_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ffa2a79869"
    if not _by_value:
        local_t2p_l170_ee05324780_0 = local_t2p_l170_ee05324780_0._value if not local_t2p_l170_ee05324780_0._state else local_t2p_l170_ee05324780_0.get()
    try:
        value_6 = local_t2p_l170_ee05324780_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6.invoke()
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_0 = local_t2p_l175_9a4619eb6b_0._value if not local_t2p_l175_9a4619eb6b_0._state else local_t2p_l175_9a4619eb6b_0.get()
        local_t2p_l176_e12fe5541c_1 = local_t2p_l176_e12fe5541c_1._value if not local_t2p_l176_e12fe5541c_1._state else local_t2p_l176_e12fe5541c_1.get()
        local_t2p_l177_6943ff4e80_2 = local_t2p_l177_6943ff4e80_2._value if not local_t2p_l177_6943ff4e80_2._state else local_t2p_l177_6943ff4e80_2.get()
        local_t2p_l178_3fae759af4_3 = local_t2p_l178_3fae759af4_3._value if not local_t2p_l178_3fae759af4_3._state else local_t2p_l178_3fae759af4_3.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_346fe080e4 = True
    try:
        value_5 = local_t2p_l177_6943ff4e80_2
        value_6 = value_5.tag
        value_7 = value_6 != 7
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: location owner is missing", True)
            return None
        else:
            pass
        local_t2p_l179_3f91bb9e57_8 = 0.0
        while True:
            value_10 = local_t2p_l179_3f91bb9e57_8
            value_11 = local_t2p_l177_6943ff4e80_2
            if value_11.tag != 7:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_10 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l177_6943ff4e80_2
                if value_21.tag != 7:
                    raise PortableFault(1, None)
                value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l179_3f91bb9e57_8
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
                local_t2p_l180_1b5db7117d_29 = value_29
                value_31 = local_t2p_l180_1b5db7117d_29
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                value_34 = value_33.tag
                value_35 = value_34 != 4
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l180_1b5db7117d_29
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                    if value_39.tag != 4:
                        raise PortableFault(1, None)
                    value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
                    value_41 = value_40 != "location"
                    value_36 = value_41
                if value_36:
                    raise _Continue()
                else:
                    pass
                value_42 = local_t2p_l180_1b5db7117d_29
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[4].get() if value_43._addressed & (1 << 4) else value_43._fields[4])
                value_45 = not (value_44)
                value_46 = value_45
                if not value_45:
                    value_47 = local_t2p_l180_1b5db7117d_29
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = (value_48._fields[7].get() if value_48._addressed & (1 << 7) else value_48._fields[7])
                    value_46 = value_49
                value_50 = value_46
                if not value_46:
                    value_51 = local_t2p_l180_1b5db7117d_29
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = (value_52._fields[8].get() if value_52._addressed & (1 << 8) else value_52._fields[8])
                    value_54 = value_53 == ""
                    value_50 = value_54
                if value_50:
                    value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: expected an unbound location accessor", True)
                    return None
                else:
                    pass
                value_56 = None
                try:
                    value_58 = local_t2p_l180_1b5db7117d_29
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58._value if not value_58._state else value_58.get()
                    value_57 = value_59
                except PortableFault as value_60:
                    value_56 = value_60
                    value_57 = None
                value_61 = local_t2p_l175_9a4619eb6b_0
                value_62 = _Cell(value_61)
                value_63 = local_t2p_l177_6943ff4e80_2
                value_64 = _Cell(value_63)
                value_65 = local_t2p_l178_3fae759af4_3
                value_66 = _Cell(value_65)
                def value_67(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_68 = capture0._value if not capture0._state else capture0.get()
                        value_69 = _storage._copy_e18b50ad06c684(value_68, True)
                        value_70 = _Cell(value_69)
                        value_71 = capture1._value if not capture1._state else capture1.get()
                        value_72 = _storage._copy_e18b50ad06c684(value_71, True)
                        value_73 = _Cell(value_72)
                        value_74 = capture2._value if not capture2._state else capture2.get()
                        value_75 = _Cell(value_74)
                        return value_67(value_70, value_73, value_75)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_78aef61298), (state, capture0, capture1, capture2,))
                value_76 = value_67(value_62, value_64, value_66)
                value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get location", 0.0, "function get location() { [native code] }", False, True, value_76, True)
                if value_56 is not None:
                    raise value_56
                value_57._cell(2).value = value_77
                value_78 = None
                try:
                    value_80 = local_t2p_l180_1b5db7117d_29
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80._value if not value_80._state else value_80.get()
                    value_79 = value_81
                except PortableFault as value_82:
                    value_78 = value_82
                    value_79 = None
                value_83 = local_t2p_l176_e12fe5541c_1
                value_84 = _Cell(value_83)
                def value_85(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ffa2a79869(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_86 = capture0._value if not capture0._state else capture0.get()
                        value_87 = value_86.clone() if value_86 is not None else None
                        value_88 = _Cell(value_87)
                        return value_85(value_88)
                    return _Function(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ffa2a79869, invoke, clone, state._function_code(fn_t2p_rt_browser_window_ts_t2p_static_fn_1_ffa2a79869), (state, capture0,))
                value_89 = value_85(value_84)
                value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set location", 1.0, "function set location() { [native code] }", False, True, value_89, True)
                if value_78 is not None:
                    raise value_78
                value_79._cell(3).value = value_90
                value_91 = None
                try:
                    value_93 = local_t2p_l180_1b5db7117d_29
                    if value_93 is None:
                        raise PortableFault(1, None)
                    value_94 = value_93._value if not value_93._state else value_93.get()
                    value_92 = value_94
                except PortableFault as value_95:
                    value_91 = value_95
                    value_92 = None
                if value_91 is not None:
                    raise value_91
                value_92._cell(8).value = ""
                return None
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_96 = local_t2p_l179_3f91bb9e57_8
                value_97 = value_96 + 1.0
                local_t2p_l179_3f91bb9e57_8 = value_97
            except _Continue:
                continue
            except _Break:
                break
        value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: location accessor was not observed", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed(state, local_t2p_l181_d33c509333_0, local_t2p_l182_cadb927072_1, local_t2p_l183_c8ce4b4dfb_2, local_t2p_l184_b59a86a168_3, local_t2p_l185_cf50a3ed13_4, local_t2p_l186_9ff616a9ae_5, local_t2p_l187_a8ac76b31e_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed"
    if not _by_value:
        local_t2p_l181_d33c509333_0 = local_t2p_l181_d33c509333_0._value if not local_t2p_l181_d33c509333_0._state else local_t2p_l181_d33c509333_0.get()
        local_t2p_l182_cadb927072_1 = local_t2p_l182_cadb927072_1._value if not local_t2p_l182_cadb927072_1._state else local_t2p_l182_cadb927072_1.get()
        local_t2p_l183_c8ce4b4dfb_2 = local_t2p_l183_c8ce4b4dfb_2._value if not local_t2p_l183_c8ce4b4dfb_2._state else local_t2p_l183_c8ce4b4dfb_2.get()
        local_t2p_l186_9ff616a9ae_5 = local_t2p_l186_9ff616a9ae_5._value if not local_t2p_l186_9ff616a9ae_5._state else local_t2p_l186_9ff616a9ae_5.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed, unit_3e8550d7330a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1cd88a47ed = True
    try:
        value_8 = local_t2p_l186_9ff616a9ae_5
        value_9 = value_8.tag
        value_10 = value_9 != 0
        value_11 = value_10
        if value_10:
            value_12 = local_t2p_l186_9ff616a9ae_5
            value_13 = value_12.tag
            value_14 = value_13 != 1
            value_11 = value_14
        value_15 = value_11
        if value_11:
            value_16 = local_t2p_l186_9ff616a9ae_5
            value_17 = local_t2p_l182_cadb927072_1
            value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_16, value_17, True)
            value_19 = not (value_18)
            value_15 = value_19
        if value_15:
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l183_c8ce4b4dfb_2
        value_22 = value_21 == "innerWidth"
        if value_22:
            value_24 = local_t2p_l181_d33c509333_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
            value_23 = value_26
        else:
            value_27 = local_t2p_l183_c8ce4b4dfb_2
            value_28 = value_27 == "innerHeight"
            if value_28:
                value_30 = local_t2p_l181_d33c509333_0
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[6].get() if value_31._addressed & (1 << 6) else value_31._fields[6])
                value_29 = value_32
            else:
                value_33 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_5222125790(state)
                value_29 = value_33
            value_23 = value_29
        value_34 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_23, True)
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, local_t2p_l190_f685e4f0ec_2, local_t2p_l191_cb775d94fb_3, local_t2p_l192_b4c235048b_4, local_t2p_l193_447a231ebb_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37"
    if not _by_value:
        local_t2p_l188_42f5e9db0d_0 = local_t2p_l188_42f5e9db0d_0._value if not local_t2p_l188_42f5e9db0d_0._state else local_t2p_l188_42f5e9db0d_0.get()
        local_t2p_l189_8a5c294126_1 = local_t2p_l189_8a5c294126_1._value if not local_t2p_l189_8a5c294126_1._state else local_t2p_l189_8a5c294126_1.get()
        local_t2p_l192_b4c235048b_4 = local_t2p_l192_b4c235048b_4._value if not local_t2p_l192_b4c235048b_4._state else local_t2p_l192_b4c235048b_4.get()
        local_t2p_l193_447a231ebb_5 = local_t2p_l193_447a231ebb_5._value if not local_t2p_l193_447a231ebb_5._state else local_t2p_l193_447a231ebb_5.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_5e52bddb37 = True
    try:
        value_7 = local_t2p_l192_b4c235048b_4
        value_8 = value_7.tag
        value_9 = value_8 != 7
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l192_b4c235048b_4
            value_12 = local_t2p_l188_42f5e9db0d_0
            value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_11, value_12, True)
            value_14 = not (value_13)
            value_10 = value_14
        if value_10:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l192_b4c235048b_4
        if value_16.tag != 7:
            raise PortableFault(1, None)
        value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
        value_18 = local_t2p_l189_8a5c294126_1
        value_19 = local_t2p_l193_447a231ebb_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_17, value_18, value_20, True, True, True, True)
        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_32312cfc21 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal constructor", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22(state, local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22"
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b541efbb22 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'VisualViewport': Illegal constructor", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6(state, local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6"
    if not _by_value:
        local_t2p_l198_da5bf2b888_0 = local_t2p_l198_da5bf2b888_0._value if not local_t2p_l198_da5bf2b888_0._state else local_t2p_l198_da5bf2b888_0.get()
        local_t2p_l199_7c77063e68_1 = local_t2p_l199_7c77063e68_1._value if not local_t2p_l199_7c77063e68_1._state else local_t2p_l199_7c77063e68_1.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_640fb9bbd6 = True
    try:
        value_3 = local_t2p_l198_da5bf2b888_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "documentElement", True)
        local_t2p_l200_41909c15b8_4 = value_4
        value_6 = local_t2p_l200_41909c15b8_4
        value_7 = value_6.tag
        value_8 = value_7 == 7
        if value_8:
            value_10 = local_t2p_l200_41909c15b8_4
            value_11 = local_t2p_l199_7c77063e68_1
            if value_11:
                value_12 = "scrollLeft"
            else:
                value_12 = "scrollTop"
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, value_12, True)
            value_9 = value_13
        else:
            value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
            value_9 = value_14
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3(state, local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, local_t2p_l203_4e0e49947a_2, local_t2p_l204_5d2babe075_3, local_t2p_l205_1523613f66_4, local_t2p_l206_5d7f623191_5, local_t2p_l207_f203ca8f52_6, local_t2p_l208_22c452a454_7, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3"
    if not _by_value:
        local_t2p_l201_6cec617665_0 = local_t2p_l201_6cec617665_0._value if not local_t2p_l201_6cec617665_0._state else local_t2p_l201_6cec617665_0.get()
        local_t2p_l202_29620d5fd4_1 = local_t2p_l202_29620d5fd4_1._value if not local_t2p_l202_29620d5fd4_1._state else local_t2p_l202_29620d5fd4_1.get()
        local_t2p_l203_4e0e49947a_2 = local_t2p_l203_4e0e49947a_2._value if not local_t2p_l203_4e0e49947a_2._state else local_t2p_l203_4e0e49947a_2.get()
        local_t2p_l204_5d2babe075_3 = local_t2p_l204_5d2babe075_3._value if not local_t2p_l204_5d2babe075_3._state else local_t2p_l204_5d2babe075_3.get()
        local_t2p_l207_f203ca8f52_6 = local_t2p_l207_f203ca8f52_6._value if not local_t2p_l207_f203ca8f52_6._state else local_t2p_l207_f203ca8f52_6.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_c6054955d3 = True
    try:
        value_9 = local_t2p_l202_29620d5fd4_1
        value_10 = local_t2p_l207_f203ca8f52_6
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_9, value_10, True)
        value_12 = not (value_11)
        if value_12:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l204_5d2babe075_3
        value_15 = value_14 == "pageLeft"
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l204_5d2babe075_3
            value_18 = value_17 == "pageTop"
            value_16 = value_18
        if value_16:
            value_19 = local_t2p_l203_4e0e49947a_2
            value_20 = local_t2p_l204_5d2babe075_3
            value_21 = value_20 == "pageLeft"
            if value_19 is None:
                raise PortableFault(1, None)
            value_22 = value_19.invoke(value_21)
            return value_22
        else:
            pass
        value_23 = local_t2p_l204_5d2babe075_3
        value_24 = value_23 == "width"
        value_25 = value_24
        if not value_24:
            value_26 = local_t2p_l204_5d2babe075_3
            value_27 = value_26 == "height"
            value_25 = value_27
        if value_25:
            value_28 = local_t2p_l204_5d2babe075_3
            value_29 = value_28 == "width"
            if value_29:
                value_31 = local_t2p_l201_6cec617665_0
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[5].get() if value_32._addressed & (1 << 5) else value_32._fields[5])
                value_30 = value_33
            else:
                value_34 = local_t2p_l201_6cec617665_0
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[6].get() if value_35._addressed & (1 << 6) else value_35._fields[6])
                value_30 = value_36
            value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_30, True)
            return value_37
        else:
            pass
        value_38 = local_t2p_l204_5d2babe075_3
        value_39 = value_38 == "scale"
        if value_39:
            value_40 = 1.0
        else:
            value_40 = 0.0
        value_41 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_40, True)
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f(state, local_t2p_l209_724b6680cc_0, local_t2p_l210_0f00f135c2_1, local_t2p_l211_804722c2e7_2, local_t2p_l212_c44a312e45_3, local_t2p_l213_82c75efeee_4, local_t2p_l214_0cab2ba1c0_5, local_t2p_l215_d22d0faa12_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f"
    if not _by_value:
        local_t2p_l209_724b6680cc_0 = local_t2p_l209_724b6680cc_0._value if not local_t2p_l209_724b6680cc_0._state else local_t2p_l209_724b6680cc_0.get()
        local_t2p_l210_0f00f135c2_1 = local_t2p_l210_0f00f135c2_1._value if not local_t2p_l210_0f00f135c2_1._state else local_t2p_l210_0f00f135c2_1.get()
        local_t2p_l211_804722c2e7_2 = local_t2p_l211_804722c2e7_2._value if not local_t2p_l211_804722c2e7_2._state else local_t2p_l211_804722c2e7_2.get()
        local_t2p_l214_0cab2ba1c0_5 = local_t2p_l214_0cab2ba1c0_5._value if not local_t2p_l214_0cab2ba1c0_5._state else local_t2p_l214_0cab2ba1c0_5.get()
        local_t2p_l215_d22d0faa12_6 = local_t2p_l215_d22d0faa12_6._value if not local_t2p_l215_d22d0faa12_6._state else local_t2p_l215_d22d0faa12_6.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_b0c3329e0f = True
    try:
        value_8 = local_t2p_l214_0cab2ba1c0_5
        value_9 = value_8.tag
        value_10 = value_9 != 0
        value_11 = value_10
        if value_10:
            value_12 = local_t2p_l214_0cab2ba1c0_5
            value_13 = value_12.tag
            value_14 = value_13 != 1
            value_11 = value_14
        value_15 = value_11
        if value_11:
            value_16 = local_t2p_l214_0cab2ba1c0_5
            value_17 = local_t2p_l210_0f00f135c2_1
            value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_16, value_17, True)
            value_19 = not (value_18)
            value_15 = value_19
        if value_15:
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l209_724b6680cc_0
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "documentElement", True)
        value_23 = local_t2p_l211_804722c2e7_2
        value_24 = local_t2p_l215_d22d0faa12_6
        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_22, value_23, value_24, True)
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847(state, local_t2p_l216_8c17a7d239_0, local_t2p_l217_b4ca42f6f8_1, local_t2p_l218_d0778f7314_2, local_t2p_l219_02df5149c4_3, local_t2p_l220_e44eb8cb0e_4, local_t2p_l221_d6c300ab65_5, local_t2p_l222_6f0d581dde_6, local_t2p_l223_5ab93ccfa9_7, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847"
    if not _by_value:
        local_t2p_l216_8c17a7d239_0 = local_t2p_l216_8c17a7d239_0._value if not local_t2p_l216_8c17a7d239_0._state else local_t2p_l216_8c17a7d239_0.get()
        local_t2p_l217_b4ca42f6f8_1 = local_t2p_l217_b4ca42f6f8_1._value if not local_t2p_l217_b4ca42f6f8_1._state else local_t2p_l217_b4ca42f6f8_1.get()
        local_t2p_l218_d0778f7314_2 = local_t2p_l218_d0778f7314_2._value if not local_t2p_l218_d0778f7314_2._state else local_t2p_l218_d0778f7314_2.get()
        local_t2p_l219_02df5149c4_3 = local_t2p_l219_02df5149c4_3._value if not local_t2p_l219_02df5149c4_3._state else local_t2p_l219_02df5149c4_3.get()
        local_t2p_l222_6f0d581dde_6 = local_t2p_l222_6f0d581dde_6._value if not local_t2p_l222_6f0d581dde_6._state else local_t2p_l222_6f0d581dde_6.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_2535d4a847 = True
    try:
        value_9 = local_t2p_l222_6f0d581dde_6
        value_10 = value_9.tag
        value_11 = value_10 != 0
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l222_6f0d581dde_6
            value_14 = value_13.tag
            value_15 = value_14 != 1
            value_12 = value_15
        value_16 = value_12
        if value_12:
            value_17 = local_t2p_l222_6f0d581dde_6
            value_18 = local_t2p_l216_8c17a7d239_0
            value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_18, True)
            value_20 = not (value_19)
            value_16 = value_20
        if value_16:
            value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_21
        else:
            pass
        value_22 = local_t2p_l219_02df5149c4_3
        value_23 = value_22 == "visualViewport"
        if value_23:
            value_25 = local_t2p_l217_b4ca42f6f8_1
            value_24 = value_25
        else:
            value_26 = local_t2p_l218_d0778f7314_2
            value_27 = local_t2p_l219_02df5149c4_3
            value_28 = value_27 == "scrollX"
            value_29 = value_28
            if not value_28:
                value_30 = local_t2p_l219_02df5149c4_3
                value_31 = value_30 == "pageXOffset"
                value_29 = value_31
            if value_26 is None:
                raise PortableFault(1, None)
            value_32 = value_26.invoke(value_29)
            value_24 = value_32
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21 = False
def fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21(state, local_t2p_l224_cf6aece5de_0, local_t2p_l225_a8efe57cb0_1, local_t2p_l226_6c9e9c148d_2, local_t2p_l227_2d4d13c241_3, local_t2p_l228_6a7fb1bc94_4, local_t2p_l229_5aaa784563_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21"
    if not _by_value:
        local_t2p_l224_cf6aece5de_0 = local_t2p_l224_cf6aece5de_0._value if not local_t2p_l224_cf6aece5de_0._state else local_t2p_l224_cf6aece5de_0.get()
        local_t2p_l225_a8efe57cb0_1 = local_t2p_l225_a8efe57cb0_1._value if not local_t2p_l225_a8efe57cb0_1._state else local_t2p_l225_a8efe57cb0_1.get()
        local_t2p_l228_6a7fb1bc94_4 = local_t2p_l228_6a7fb1bc94_4._value if not local_t2p_l228_6a7fb1bc94_4._state else local_t2p_l228_6a7fb1bc94_4.get()
        local_t2p_l229_5aaa784563_5 = local_t2p_l229_5aaa784563_5._value if not local_t2p_l229_5aaa784563_5._state else local_t2p_l229_5aaa784563_5.get()
    global _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_ts_t2p_static_fn_1_1c73ef9b21 = True
    try:
        value_7 = local_t2p_l228_6a7fb1bc94_4
        value_8 = value_7.tag
        value_9 = value_8 != 7
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l228_6a7fb1bc94_4
            value_12 = local_t2p_l224_cf6aece5de_0
            value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_11, value_12, True)
            value_14 = not (value_13)
            value_10 = value_14
        if value_10:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l228_6a7fb1bc94_4
        if value_16.tag != 7:
            raise PortableFault(1, None)
        value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
        value_18 = local_t2p_l225_a8efe57cb0_1
        value_19 = local_t2p_l229_5aaa784563_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_17, value_18, value_20, True, True, True, True)
        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
