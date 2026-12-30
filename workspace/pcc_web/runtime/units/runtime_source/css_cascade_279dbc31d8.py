# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_css_cascade_ts_CssEnvironment_717_159bc6ba4f(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f636173636164655f7473_s437373456e7669726f6e6d656e745f373137"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_dark_e6bb5689be(self):
        return self._cell(0)

    @property
    def _slot_reducedMotion_0894d117b4(self):
        return self._cell(1)

    @property
    def _slot_width_dec0f004ea(self):
        return self._cell(2)

    @property
    def _slot_height_39e0f5efdc(self):
        return self._cell(3)

class Type_t2p_rt_css_cascade_ts_CssCondition_813___3ed0ccb3fa(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f636173636164655f7473_s437373436f6e646974696f6e5f383133"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(0)

    @property
    def _slot_node_545ea53846(self):
        return self._cell(1)

class Type_t2p_rt_css_cascade_ts_CssRule_870____1c943b1759(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f636173636164655f7473_s43737352756c655f383730"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(0)

    @property
    def _slot_selectors_505d143f5a(self):
        return self._cell(1)

    @property
    def _slot_declarations_35e2c3de69(self):
        return self._cell(2)

    @property
    def _slot_conditions_562a77a7ae(self):
        return self._cell(3)

    @property
    def _slot_order_3eeb7e96e5(self):
        return self._cell(4)

class Type_t2p_rt_css_cascade_ts_CssKeyframes_990___3fc9f70ccb(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f636173636164655f7473_s4373734b65796672616d65735f393930"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(0)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(1)

    @property
    def _slot_node_545ea53846(self):
        return self._cell(2)

    @property
    def _slot_conditions_562a77a7ae(self):
        return self._cell(3)

    @property
    def _slot_order_3eeb7e96e5(self):
        return self._cell(4)

class Type_t2p_rt_css_cascade_ts_CssProgram_1098____c248973e14(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f636173636164655f7473_s43737350726f6772616d5f31303938"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_catalog_652f550162(self):
        return self._cell(0)

    @property
    def _slot_rules_6c621d1a05(self):
        return self._cell(1)

    @property
    def _slot_keyframes_450e8e4378(self):
        return self._cell(2)

class Type_t2p_rt_css_cascade_ts_CssWinner_1188____1854411f21(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f636173636164655f7473_s43737357696e6e65725f31313838"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_found_bcc649cfdb(self):
        return self._cell(0)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(1)

    @property
    def _slot_declaration_abcd0ee1fc(self):
        return self._cell(2)

    @property
    def _slot_weight_0844df8fee(self):
        return self._cell(3)

    @property
    def _slot_important_34a989eb3e(self):
        return self._cell(4)

    @property
    def _slot_order_3eeb7e96e5(self):
        return self._cell(5)

_linked_fn_t2p_rt_css_cascade_ts_optional_1303____57e8ac06e8 = False
def fn_t2p_rt_css_cascade_ts_optional_1303____57e8ac06e8(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_css_cascade_ts_optional_1303____57e8ac06e8"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_css_cascade_ts_optional_1303____57e8ac06e8, unit_0e067794d24b
    if not _linked_fn_t2p_rt_css_cascade_ts_optional_1303____57e8ac06e8:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_rt_css_cascade_ts_optional_1303____57e8ac06e8 = True
    try:
        value_3 = local_t2p_l1_135d58562b_1
        value_4 = value_3 < 0.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l0_f2d30b3280_0
            value_7 = local_t2p_l1_135d58562b_1
            value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_6, value_7, True)
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
            value_11 = value_10 == "null"
            value_5 = value_11
        if value_5:
            value_12 = ""
        else:
            value_13 = local_t2p_l0_f2d30b3280_0
            value_14 = local_t2p_l1_135d58562b_1
            value_15 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35(state, value_13, value_14, True)
            value_12 = value_15
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_cascade_ts_copyConditions_143_6ac7d012b6(state, local_t2p_l2_2f5406a576_0, _by_value=False):
    "Generated function: fn_t2p_rt_css_cascade_ts_copyConditions_143_6ac7d012b6"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
    try:
        value_2 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_2 = _Cell(value_2)
        value_4 = local_t2p_l3_4724bf89c3_2
        value_5 = value_4
        local_t2p_l4_683efe3e44_5 = value_5
        local_t2p_l5_b0cb50bf84_6 = 0.0
        while True:
            value_8 = local_t2p_l5_b0cb50bf84_6
            value_9 = local_t2p_l2_2f5406a576_0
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
                value_16 = local_t2p_l4_683efe3e44_5
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l2_2f5406a576_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l5_b0cb50bf84_6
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
                value_24 = value_17.capacity
                try:
                    value_17.cells.append(_Cell(value_23))
                    value_25 = len(value_17.cells)
                    value_17.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                    if value_17.capacity != value_24:
                        value_17.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_26 = local_t2p_l5_b0cb50bf84_6
                value_27 = value_26 + 1.0
                local_t2p_l5_b0cb50bf84_6 = value_27
            except _Continue:
                continue
            except _Break:
                break
        value_28 = local_t2p_l4_683efe3e44_5
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_cascade_ts_feature_1585____0d63a522df = False
def fn_t2p_rt_css_cascade_ts_feature_1585____0d63a522df(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_cascade_ts_feature_1585____0d63a522df"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l7_cf2c831fd4_1 = local_t2p_l7_cf2c831fd4_1._value if not local_t2p_l7_cf2c831fd4_1._state else local_t2p_l7_cf2c831fd4_1.get()
        local_t2p_l8_73d7c64049_2 = local_t2p_l8_73d7c64049_2._value if not local_t2p_l8_73d7c64049_2._state else local_t2p_l8_73d7c64049_2.get()
    global _linked_fn_t2p_rt_css_cascade_ts_feature_1585____0d63a522df, unit_0e067794d24b, unit_978244ecfe9e, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_css_cascade_ts_feature_1585____0d63a522df:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_css_cascade_ts_feature_1585____0d63a522df = True
    try:
        value_4 = local_t2p_l6_67104717c4_0
        value_5 = local_t2p_l7_cf2c831fd4_1
        value_6 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_4, value_5, "name", True)
        local_t2p_l9_48b1474cb7_6 = value_6
        value_8 = local_t2p_l6_67104717c4_0
        value_9 = local_t2p_l7_cf2c831fd4_1
        value_10 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_8, value_9, "value", True)
        local_t2p_l10_bfb1783f2d_10 = value_10
        value_12 = local_t2p_l9_48b1474cb7_6
        value_13 = value_12 == "prefers-reduced-motion"
        if value_13:
            value_14 = local_t2p_l6_67104717c4_0
            value_15 = local_t2p_l10_bfb1783f2d_10
            value_16 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_14, value_15, "name", True)
            local_t2p_l11_3de17e38ad_16 = value_16
            value_18 = local_t2p_l11_3de17e38ad_16
            value_19 = value_18 == "reduce"
            if value_19:
                value_20 = local_t2p_l8_73d7c64049_2
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                return value_22
            else:
                pass
            value_23 = local_t2p_l11_3de17e38ad_16
            value_24 = value_23 == "no-preference"
            if value_24:
                value_25 = local_t2p_l8_73d7c64049_2
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                value_28 = not (value_27)
                return value_28
            else:
                pass
        else:
            pass
        value_29 = local_t2p_l9_48b1474cb7_6
        value_30 = value_29 == "prefers-color-scheme"
        if value_30:
            value_31 = local_t2p_l6_67104717c4_0
            value_32 = local_t2p_l10_bfb1783f2d_10
            value_33 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_31, value_32, "name", True)
            local_t2p_l12_ce5cecb714_33 = value_33
            value_35 = local_t2p_l12_ce5cecb714_33
            value_36 = value_35 == "dark"
            if value_36:
                value_37 = local_t2p_l8_73d7c64049_2
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                return value_39
            else:
                pass
            value_40 = local_t2p_l12_ce5cecb714_33
            value_41 = value_40 == "light"
            if value_41:
                value_42 = local_t2p_l8_73d7c64049_2
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                value_45 = not (value_44)
                return value_45
            else:
                pass
        else:
            pass
        value_46 = local_t2p_l9_48b1474cb7_6
        value_47 = value_46 == "width"
        value_48 = value_47
        if not value_47:
            value_49 = local_t2p_l9_48b1474cb7_6
            value_50 = value_49 == "min-width"
            value_48 = value_50
        value_51 = value_48
        if not value_48:
            value_52 = local_t2p_l9_48b1474cb7_6
            value_53 = value_52 == "max-width"
            value_51 = value_53
        value_54 = value_51
        if not value_51:
            value_55 = local_t2p_l9_48b1474cb7_6
            value_56 = value_55 == "height"
            value_54 = value_56
        value_57 = value_54
        if not value_54:
            value_58 = local_t2p_l9_48b1474cb7_6
            value_59 = value_58 == "min-height"
            value_57 = value_59
        value_60 = value_57
        if not value_57:
            value_61 = local_t2p_l9_48b1474cb7_6
            value_62 = value_61 == "max-height"
            value_60 = value_62
        if value_60:
            value_63 = local_t2p_l6_67104717c4_0
            value_64 = local_t2p_l10_bfb1783f2d_10
            value_65 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_63, value_64, "type", True)
            value_66 = value_65 != "Dimension"
            value_67 = value_66
            if not value_66:
                value_68 = local_t2p_l6_67104717c4_0
                value_69 = local_t2p_l10_bfb1783f2d_10
                value_70 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_68, value_69, "unit", True)
                value_71 = value_70 != "px"
                value_67 = value_71
            if value_67:
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS media size needs its original length conversion", True)
            else:
                pass
            value_73 = local_t2p_l6_67104717c4_0
            value_74 = local_t2p_l10_bfb1783f2d_10
            value_75 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_73, value_74, "value", True)
            value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_75, True)
            value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_76, True)
            local_t2p_l13_7c5e0b83ce_77 = value_77
            value_79 = local_t2p_l9_48b1474cb7_6
            value_80 = value_79 == "width"
            value_81 = value_80
            if not value_80:
                value_82 = local_t2p_l9_48b1474cb7_6
                value_83 = value_82 == "min-width"
                value_81 = value_83
            value_84 = value_81
            if not value_81:
                value_85 = local_t2p_l9_48b1474cb7_6
                value_86 = value_85 == "max-width"
                value_84 = value_86
            if value_84:
                value_88 = local_t2p_l8_73d7c64049_2
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88._value if not value_88._state else value_88.get()
                value_90 = (value_89._fields[2].get() if value_89._addressed & (1 << 2) else value_89._fields[2])
                value_87 = value_90
            else:
                value_91 = local_t2p_l8_73d7c64049_2
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91._value if not value_91._state else value_91.get()
                value_93 = (value_92._fields[3].get() if value_92._addressed & (1 << 3) else value_92._fields[3])
                value_87 = value_93
            local_t2p_l14_1e0578a88a_93 = value_87
            value_95 = local_t2p_l14_1e0578a88a_93
            value_96 = value_95 < 0.0
            if value_96:
                value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS media size requires the actual viewport owner", True)
            else:
                pass
            value_98 = local_t2p_l9_48b1474cb7_6
            value_99 = value_98 == "min-width"
            value_100 = value_99
            if not value_99:
                value_101 = local_t2p_l9_48b1474cb7_6
                value_102 = value_101 == "min-height"
                value_100 = value_102
            if value_100:
                value_103 = local_t2p_l14_1e0578a88a_93
                value_104 = local_t2p_l13_7c5e0b83ce_77
                value_105 = value_103 >= value_104
                return value_105
            else:
                pass
            value_106 = local_t2p_l9_48b1474cb7_6
            value_107 = value_106 == "max-width"
            value_108 = value_107
            if not value_107:
                value_109 = local_t2p_l9_48b1474cb7_6
                value_110 = value_109 == "max-height"
                value_108 = value_110
            if value_108:
                value_111 = local_t2p_l14_1e0578a88a_93
                value_112 = local_t2p_l13_7c5e0b83ce_77
                value_113 = value_111 <= value_112
                return value_113
            else:
                pass
            value_114 = local_t2p_l14_1e0578a88a_93
            value_115 = local_t2p_l13_7c5e0b83ce_77
            value_116 = value_114 == value_115
            return value_116
        else:
            pass
        value_117 = local_t2p_l9_48b1474cb7_6
        value_118 = "t2p: CSS media feature requires native environment admission: " + value_117
        value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_118, True)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_cascade_ts_condition_2808____c1f0bbb313 = False
def fn_t2p_rt_css_cascade_ts_condition_2808____c1f0bbb313(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_cascade_ts_condition_2808____c1f0bbb313"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
        local_t2p_l17_abcbcd630c_2 = local_t2p_l17_abcbcd630c_2._value if not local_t2p_l17_abcbcd630c_2._state else local_t2p_l17_abcbcd630c_2.get()
    global _linked_fn_t2p_rt_css_cascade_ts_condition_2808____c1f0bbb313, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_cascade_ts_condition_2808____c1f0bbb313:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_cascade_ts_condition_2808____c1f0bbb313 = True
    try:
        value_4 = local_t2p_l15_c11a0aeb31_0
        value_5 = local_t2p_l16_0ee134e0ea_1
        value_6 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_4, value_5, "type", True)
        local_t2p_l18_8601e4b9fd_6 = value_6
        value_8 = local_t2p_l18_8601e4b9fd_6
        value_9 = value_8 == "Feature"
        if value_9:
            value_10 = local_t2p_l15_c11a0aeb31_0
            value_11 = local_t2p_l16_0ee134e0ea_1
            value_12 = local_t2p_l17_abcbcd630c_2
            value_13 = fn_t2p_rt_css_cascade_ts_feature_1585____0d63a522df(state, value_10, value_11, value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l18_8601e4b9fd_6
        value_15 = value_14 == "Condition"
        if value_15:
            value_16 = local_t2p_l15_c11a0aeb31_0
            value_17 = local_t2p_l15_c11a0aeb31_0
            value_18 = local_t2p_l16_0ee134e0ea_1
            value_19 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_17, value_18, "children", True)
            value_20 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_16, value_19, True)
            local_t2p_l19_4c1a73dcb3_20 = value_20
            value_22 = local_t2p_l19_4c1a73dcb3_20
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_26 == 1.0
            if value_27:
                value_28 = local_t2p_l15_c11a0aeb31_0
                value_29 = local_t2p_l19_4c1a73dcb3_20
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = 0.0
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_33 = value_30.cells[value_32]
                value_33 = value_33._value if not value_33._state else value_33.get()
                value_34 = local_t2p_l17_abcbcd630c_2
                value_35 = fn_t2p_rt_css_cascade_ts_condition_2808____c1f0bbb313(state, value_28, value_33, value_34, True)
                return value_35
            else:
                pass
            value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: combined CSS media conditions require their native protocol", True)
        else:
            pass
        value_37 = local_t2p_l18_8601e4b9fd_6
        value_38 = value_37 == "MediaQuery"
        if value_38:
            value_39 = local_t2p_l15_c11a0aeb31_0
            value_40 = local_t2p_l15_c11a0aeb31_0
            value_41 = local_t2p_l16_0ee134e0ea_1
            value_42 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_40, value_41, "mediaType", True)
            value_43 = fn_t2p_rt_css_cascade_ts_optional_1303____57e8ac06e8(state, value_39, value_42, True)
            local_t2p_l20_414de710bd_43 = value_43
            value_45 = local_t2p_l15_c11a0aeb31_0
            value_46 = local_t2p_l15_c11a0aeb31_0
            value_47 = local_t2p_l16_0ee134e0ea_1
            value_48 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_46, value_47, "modifier", True)
            value_49 = fn_t2p_rt_css_cascade_ts_optional_1303____57e8ac06e8(state, value_45, value_48, True)
            local_t2p_l21_5df930dc86_49 = value_49
            value_51 = local_t2p_l20_414de710bd_43
            value_52 = value_51 != ""
            value_53 = value_52
            if value_52:
                value_54 = local_t2p_l20_414de710bd_43
                value_55 = value_54 != "screen"
                value_53 = value_55
            value_56 = value_53
            if value_53:
                value_57 = local_t2p_l20_414de710bd_43
                value_58 = value_57 != "all"
                value_56 = value_58
            value_59 = value_56
            if value_56:
                value_60 = local_t2p_l20_414de710bd_43
                value_61 = value_60 != "print"
                value_59 = value_61
            if value_59:
                value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS media type is outside the screen profile", True)
            else:
                pass
            value_63 = local_t2p_l21_5df930dc86_49
            value_64 = value_63 != ""
            value_65 = value_64
            if value_64:
                value_66 = local_t2p_l21_5df930dc86_49
                value_67 = value_66 != "only"
                value_65 = value_67
            value_68 = value_65
            if value_65:
                value_69 = local_t2p_l21_5df930dc86_49
                value_70 = value_69 != "not"
                value_68 = value_70
            if value_68:
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS media modifier is not admitted", True)
            else:
                pass
            value_72 = local_t2p_l20_414de710bd_43
            value_73 = value_72 != "print"
            local_t2p_l22_ac72df1520_73 = value_73
            value_75 = local_t2p_l15_c11a0aeb31_0
            value_76 = local_t2p_l16_0ee134e0ea_1
            value_77 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_75, value_76, "condition", True)
            local_t2p_l23_70c7383ef8_77 = value_77
            value_79 = local_t2p_l23_70c7383ef8_77
            value_80 = value_79 >= 0.0
            value_81 = value_80
            if value_80:
                value_82 = local_t2p_l15_c11a0aeb31_0
                value_83 = local_t2p_l23_70c7383ef8_77
                value_84 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_82, value_83, True)
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84._value if not value_84._state else value_84.get()
                value_86 = (value_85._fields[0].get() if value_85._addressed & (1 << 0) else value_85._fields[0])
                value_87 = value_86 != "null"
                value_81 = value_87
            if value_81:
                value_88 = local_t2p_l22_ac72df1520_73
                value_89 = value_88
                if value_88:
                    value_90 = local_t2p_l15_c11a0aeb31_0
                    value_91 = local_t2p_l23_70c7383ef8_77
                    value_92 = local_t2p_l17_abcbcd630c_2
                    value_93 = fn_t2p_rt_css_cascade_ts_condition_2808____c1f0bbb313(state, value_90, value_91, value_92, True)
                    value_89 = value_93
                local_t2p_l22_ac72df1520_73 = value_89
            else:
                pass
            value_94 = local_t2p_l21_5df930dc86_49
            value_95 = value_94 == "not"
            if value_95:
                value_97 = local_t2p_l22_ac72df1520_73
                value_98 = not (value_97)
                value_96 = value_98
            else:
                value_99 = local_t2p_l22_ac72df1520_73
                value_96 = value_99
            return value_96
        else:
            pass
        value_100 = local_t2p_l18_8601e4b9fd_6
        value_101 = value_100 == "MediaQueryList"
        if value_101:
            value_102 = local_t2p_l15_c11a0aeb31_0
            value_103 = local_t2p_l15_c11a0aeb31_0
            value_104 = local_t2p_l16_0ee134e0ea_1
            value_105 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_103, value_104, "children", True)
            value_106 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_102, value_105, True)
            local_t2p_l24_80c640f929_106 = value_106
            local_t2p_l25_e68f9c066f_107 = 0.0
            while True:
                value_109 = local_t2p_l25_e68f9c066f_107
                value_110 = local_t2p_l24_80c640f929_106
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110._value if not value_110._state else value_110.get()
                value_112 = len(value_111.cells)
                value_113 = int(value_112) & ((1 << 64) - 1)
                value_114 = float(value_113)
                value_115 = value_109 < value_114
                value_116 = value_115
                if not value_116:
                    break
                try:
                    value_117 = local_t2p_l15_c11a0aeb31_0
                    value_118 = local_t2p_l24_80c640f929_106
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118._value if not value_118._state else value_118.get()
                    value_120 = local_t2p_l25_e68f9c066f_107
                    value_121 = value_120
                    if math.isnan(value_121):
                        value_121 = 0
                    elif math.isinf(value_121):
                        value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                    else:
                        value_121 = int(value_121)
                    value_122 = int(value_121) & ((1 << 64) - 1)
                    if value_122 < 0 or value_122 >= len(value_119.cells):
                        raise PortableFault(1, None)
                    value_123 = value_119.cells[value_122]
                    value_123 = value_123._value if not value_123._state else value_123.get()
                    value_124 = local_t2p_l17_abcbcd630c_2
                    value_125 = fn_t2p_rt_css_cascade_ts_condition_2808____c1f0bbb313(state, value_117, value_123, value_124, True)
                    if value_125:
                        return True
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_126 = local_t2p_l25_e68f9c066f_107
                    value_127 = value_126 + 1.0
                    local_t2p_l25_e68f9c066f_107 = value_127
                except _Continue:
                    continue
                except _Break:
                    break
            return False
        else:
            pass
        value_128 = local_t2p_l18_8601e4b9fd_6
        value_129 = value_128 == "AtrulePrelude"
        if value_129:
            value_130 = local_t2p_l15_c11a0aeb31_0
            value_131 = local_t2p_l15_c11a0aeb31_0
            value_132 = local_t2p_l16_0ee134e0ea_1
            value_133 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_131, value_132, "children", True)
            value_134 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_130, value_133, True)
            local_t2p_l26_3953cfda15_134 = value_134
            value_136 = local_t2p_l26_3953cfda15_134
            if value_136 is None:
                raise PortableFault(1, None)
            value_137 = value_136._value if not value_136._state else value_136.get()
            value_138 = len(value_137.cells)
            value_139 = int(value_138) & ((1 << 64) - 1)
            value_140 = float(value_139)
            value_141 = value_140 == 1.0
            if value_141:
                value_142 = local_t2p_l15_c11a0aeb31_0
                value_143 = local_t2p_l26_3953cfda15_134
                if value_143 is None:
                    raise PortableFault(1, None)
                value_144 = value_143._value if not value_143._state else value_143.get()
                value_145 = 0.0
                if math.isnan(value_145):
                    value_145 = 0
                elif math.isinf(value_145):
                    value_145 = ((1 << 64) - 1) if value_145 > 0 else 0
                else:
                    value_145 = int(value_145)
                value_146 = int(value_145) & ((1 << 64) - 1)
                if value_146 < 0 or value_146 >= len(value_144.cells):
                    raise PortableFault(1, None)
                value_147 = value_144.cells[value_146]
                value_147 = value_147._value if not value_147._state else value_147.get()
                value_148 = local_t2p_l17_abcbcd630c_2
                value_149 = fn_t2p_rt_css_cascade_ts_condition_2808____c1f0bbb313(state, value_142, value_147, value_148, True)
                return value_149
            else:
                pass
        else:
            pass
        value_150 = local_t2p_l18_8601e4b9fd_6
        value_151 = "t2p: CSS media syntax requires admission: " + value_150
        value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_151, True)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_cascade_ts_cssConditions_4180_f1305076e7(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_cascade_ts_cssConditions_4180_f1305076e7"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
        local_t2p_l28_fa5f01525c_1 = local_t2p_l28_fa5f01525c_1._value if not local_t2p_l28_fa5f01525c_1._state else local_t2p_l28_fa5f01525c_1.get()
    try:
        local_t2p_l29_4c5d1997b2_2 = 0.0
        while True:
            value_4 = local_t2p_l29_4c5d1997b2_2
            value_5 = local_t2p_l27_bbe1d21ecf_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_4 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l27_bbe1d21ecf_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l29_4c5d1997b2_2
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
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                value_20 = local_t2p_l27_bbe1d21ecf_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l29_4c5d1997b2_2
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
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                value_28 = local_t2p_l28_fa5f01525c_1
                value_29 = fn_t2p_rt_css_cascade_ts_condition_2808____c1f0bbb313(state, value_19, value_27, value_28, True)
                value_30 = not (value_29)
                if value_30:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_31 = local_t2p_l29_4c5d1997b2_2
                value_32 = value_31 + 1.0
                local_t2p_l29_4c5d1997b2_2 = value_32
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_cascade_ts_source_4365____ed49402a6a = False
def fn_t2p_rt_css_cascade_ts_source_4365____ed49402a6a(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, _by_value=False):
    "Generated function: fn_t2p_rt_css_cascade_ts_source_4365____ed49402a6a"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
    global _linked_fn_t2p_rt_css_cascade_ts_source_4365____ed49402a6a, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_cascade_ts_source_4365____ed49402a6a:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_cascade_ts_source_4365____ed49402a6a = True
    try:
        local_t2p_l32_adacdc6612_2 = 0.0
        while True:
            value_4 = local_t2p_l32_adacdc6612_2
            value_5 = local_t2p_l30_f4b3324412_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_4 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l30_f4b3324412_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l32_adacdc6612_2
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
                local_t2p_l33_2273933e52_25 = value_25
                value_27 = local_t2p_l33_2273933e52_25
                value_28 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_27, 0.0, "path", True)
                value_29 = local_t2p_l31_c45a39a612_1
                value_30 = value_28 == value_29
                if value_30:
                    value_31 = local_t2p_l33_2273933e52_25
                    return value_31
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_32 = local_t2p_l32_adacdc6612_2
                value_33 = value_32 + 1.0
                local_t2p_l32_adacdc6612_2 = value_33
            except _Continue:
                continue
            except _Break:
                break
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS import is outside its captured source graph", True)
        value_35 = local_t2p_l30_f4b3324412_0
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = 0.0
        if math.isnan(value_41):
            value_41 = 0
        elif math.isinf(value_41):
            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
        else:
            value_41 = int(value_41)
        value_42 = int(value_41) & ((1 << 64) - 1)
        if value_42 < 0 or value_42 >= len(value_40.cells):
            raise PortableFault(1, None)
        value_43 = value_40.cells[value_42]
        value_43 = value_43._value if not value_43._state else value_43.get()
        return value_43
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_cascade_ts_importPath_4658____f8bea4c051 = False
def fn_t2p_rt_css_cascade_ts_importPath_4658____f8bea4c051(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_css_cascade_ts_importPath_4658____f8bea4c051"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
    global _linked_fn_t2p_rt_css_cascade_ts_importPath_4658____f8bea4c051, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_cascade_ts_importPath_4658____f8bea4c051:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_cascade_ts_importPath_4658____f8bea4c051 = True
    try:
        value_3 = local_t2p_l34_ff37ecc8ca_0
        value_4 = local_t2p_l34_ff37ecc8ca_0
        value_5 = local_t2p_l34_ff37ecc8ca_0
        value_6 = local_t2p_l35_b2aa569bbd_1
        value_7 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_5, value_6, "prelude", True)
        value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_4, value_7, "children", True)
        value_9 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_3, value_8, True)
        local_t2p_l36_817f2a98e4_9 = value_9
        value_11 = local_t2p_l36_817f2a98e4_9
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_15 != 1.0
        if value_16:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: conditional CSS imports require their original layer/media protocol", True)
        else:
            pass
        value_18 = local_t2p_l34_ff37ecc8ca_0
        value_19 = local_t2p_l36_817f2a98e4_9
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = 0.0
        if math.isnan(value_21):
            value_21 = 0
        elif math.isinf(value_21):
            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
        else:
            value_21 = int(value_21)
        value_22 = int(value_21) & ((1 << 64) - 1)
        if value_22 < 0 or value_22 >= len(value_20.cells):
            raise PortableFault(1, None)
        value_23 = value_20.cells[value_22]
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_18, value_23, "type", True)
        local_t2p_l37_91a9f6584d_24 = value_24
        value_26 = local_t2p_l37_91a9f6584d_24
        value_27 = value_26 != "Url"
        value_28 = value_27
        if value_27:
            value_29 = local_t2p_l37_91a9f6584d_24
            value_30 = value_29 != "String"
            value_28 = value_30
        if value_28:
            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS import needs its original URL", True)
        else:
            pass
        value_32 = local_t2p_l34_ff37ecc8ca_0
        value_33 = local_t2p_l36_817f2a98e4_9
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = 0.0
        if math.isnan(value_35):
            value_35 = 0
        elif math.isinf(value_35):
            value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
        else:
            value_35 = int(value_35)
        value_36 = int(value_35) & ((1 << 64) - 1)
        if value_36 < 0 or value_36 >= len(value_34.cells):
            raise PortableFault(1, None)
        value_37 = value_34.cells[value_36]
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_32, value_37, "value", True)
        local_t2p_l38_1ba6fabe56_38 = value_38
        value_40 = local_t2p_l34_ff37ecc8ca_0
        value_41 = local_t2p_l34_ff37ecc8ca_0
        value_42 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_41, 0.0, "references", True)
        value_43 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_40, value_42, True)
        local_t2p_l39_f5e4bdac94_43 = value_43
        local_t2p_l40_8779ef86a9_44 = 0.0
        while True:
            value_46 = local_t2p_l40_8779ef86a9_44
            value_47 = local_t2p_l39_f5e4bdac94_43
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = len(value_48.cells)
            value_50 = int(value_49) & ((1 << 64) - 1)
            value_51 = float(value_50)
            value_52 = value_46 < value_51
            value_53 = value_52
            if not value_53:
                break
            try:
                value_54 = local_t2p_l34_ff37ecc8ca_0
                value_55 = local_t2p_l39_f5e4bdac94_43
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = local_t2p_l40_8779ef86a9_44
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
                value_61 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_54, value_60, "kind", True)
                value_62 = value_61 == "import"
                value_63 = value_62
                if value_62:
                    value_64 = local_t2p_l34_ff37ecc8ca_0
                    value_65 = local_t2p_l39_f5e4bdac94_43
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_67 = local_t2p_l40_8779ef86a9_44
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
                    value_71 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_64, value_70, "specifier", True)
                    value_72 = local_t2p_l38_1ba6fabe56_38
                    value_73 = value_71 == value_72
                    value_63 = value_73
                if value_63:
                    value_74 = local_t2p_l34_ff37ecc8ca_0
                    value_75 = local_t2p_l39_f5e4bdac94_43
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75._value if not value_75._state else value_75.get()
                    value_77 = local_t2p_l40_8779ef86a9_44
                    value_78 = value_77
                    if math.isnan(value_78):
                        value_78 = 0
                    elif math.isinf(value_78):
                        value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                    else:
                        value_78 = int(value_78)
                    value_79 = int(value_78) & ((1 << 64) - 1)
                    if value_79 < 0 or value_79 >= len(value_76.cells):
                        raise PortableFault(1, None)
                    value_80 = value_76.cells[value_79]
                    value_80 = value_80._value if not value_80._state else value_80.get()
                    value_81 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_74, value_80, "status", True)
                    value_82 = value_81 != "captured-stylesheet"
                    if value_82:
                        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS import was not captured", True)
                    else:
                        pass
                    value_84 = local_t2p_l34_ff37ecc8ca_0
                    value_85 = local_t2p_l39_f5e4bdac94_43
                    if value_85 is None:
                        raise PortableFault(1, None)
                    value_86 = value_85._value if not value_85._state else value_85.get()
                    value_87 = local_t2p_l40_8779ef86a9_44
                    value_88 = value_87
                    if math.isnan(value_88):
                        value_88 = 0
                    elif math.isinf(value_88):
                        value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                    else:
                        value_88 = int(value_88)
                    value_89 = int(value_88) & ((1 << 64) - 1)
                    if value_89 < 0 or value_89 >= len(value_86.cells):
                        raise PortableFault(1, None)
                    value_90 = value_86.cells[value_89]
                    value_90 = value_90._value if not value_90._state else value_90.get()
                    value_91 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_84, value_90, "path", True)
                    return value_91
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_92 = local_t2p_l40_8779ef86a9_44
                value_93 = value_92 + 1.0
                local_t2p_l40_8779ef86a9_44 = value_93
            except _Continue:
                continue
            except _Break:
                break
        value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS import compiler reference missing", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_cascade_ts_gather_5480____b3506377da = False
def fn_t2p_rt_css_cascade_ts_gather_5480____b3506377da(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_css_cascade_ts_gather_5480____b3506377da"
    if not _by_value:
        local_t2p_l41_2e65edf862_0 = local_t2p_l41_2e65edf862_0._value if not local_t2p_l41_2e65edf862_0._state else local_t2p_l41_2e65edf862_0.get()
        local_t2p_l42_cf6373f4d7_1 = local_t2p_l42_cf6373f4d7_1._value if not local_t2p_l42_cf6373f4d7_1._state else local_t2p_l42_cf6373f4d7_1.get()
        local_t2p_l43_afdf41e8b9_2 = local_t2p_l43_afdf41e8b9_2._value if not local_t2p_l43_afdf41e8b9_2._state else local_t2p_l43_afdf41e8b9_2.get()
        local_t2p_l44_98e87f3811_3 = local_t2p_l44_98e87f3811_3._value if not local_t2p_l44_98e87f3811_3._state else local_t2p_l44_98e87f3811_3.get()
        local_t2p_l45_43479e4ff3_4 = local_t2p_l45_43479e4ff3_4._value if not local_t2p_l45_43479e4ff3_4._state else local_t2p_l45_43479e4ff3_4.get()
    global _linked_fn_t2p_rt_css_cascade_ts_gather_5480____b3506377da, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_cascade_ts_gather_5480____b3506377da:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_cascade_ts_gather_5480____b3506377da = True
    try:
        value_6 = local_t2p_l42_cf6373f4d7_1
        value_7 = local_t2p_l43_afdf41e8b9_2
        value_8 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_6, value_7, True)
        local_t2p_l46_1d7e83e9bb_8 = value_8
        local_t2p_l47_e24738c294_9 = 0.0
        while True:
            value_11 = local_t2p_l47_e24738c294_9
            value_12 = local_t2p_l46_1d7e83e9bb_8
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_11 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l46_1d7e83e9bb_8
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l47_e24738c294_9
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
                local_t2p_l48_6e13c3f6c3_24 = value_24
                value_26 = local_t2p_l42_cf6373f4d7_1
                value_27 = local_t2p_l48_6e13c3f6c3_24
                value_28 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_26, value_27, "type", True)
                local_t2p_l49_dfa465f779_28 = value_28
                value_30 = local_t2p_l49_dfa465f779_28
                value_31 = value_30 == "Rule"
                if value_31:
                    value_32 = local_t2p_l42_cf6373f4d7_1
                    value_33 = local_t2p_l48_6e13c3f6c3_24
                    value_34 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_32, value_33, "prelude", True)
                    local_t2p_l50_a93244f920_34 = value_34
                    value_36 = local_t2p_l42_cf6373f4d7_1
                    value_37 = local_t2p_l50_a93244f920_34
                    value_38 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_36, value_37, "type", True)
                    value_39 = value_38 != "SelectorList"
                    if value_39:
                        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS style selector list is missing", True)
                    else:
                        pass
                    value_41 = local_t2p_l42_cf6373f4d7_1
                    value_42 = local_t2p_l42_cf6373f4d7_1
                    value_43 = local_t2p_l42_cf6373f4d7_1
                    value_44 = local_t2p_l48_6e13c3f6c3_24
                    value_45 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_43, value_44, "block", True)
                    value_46 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_42, value_45, "children", True)
                    value_47 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_41, value_46, True)
                    local_t2p_l51_495981ac44_47 = value_47
                    local_t2p_l52_4223434bf1_48 = 0.0
                    while True:
                        value_50 = local_t2p_l52_4223434bf1_48
                        value_51 = local_t2p_l51_495981ac44_47
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51._value if not value_51._state else value_51.get()
                        value_53 = len(value_52.cells)
                        value_54 = int(value_53) & ((1 << 64) - 1)
                        value_55 = float(value_54)
                        value_56 = value_50 < value_55
                        value_57 = value_56
                        if not value_57:
                            break
                        try:
                            value_58 = local_t2p_l42_cf6373f4d7_1
                            value_59 = local_t2p_l51_495981ac44_47
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59._value if not value_59._state else value_59.get()
                            value_61 = local_t2p_l52_4223434bf1_48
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
                            value_65 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_58, value_64, "type", True)
                            value_66 = value_65 != "Declaration"
                            if value_66:
                                def value_67():
                                    nonlocal local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l47_e24738c294_9, local_t2p_l48_6e13c3f6c3_24, local_t2p_l49_dfa465f779_28, local_t2p_l50_a93244f920_34, local_t2p_l52_4223434bf1_48
                                    value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: nested CSS rules require their original scope", True)
                                value_67()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_69 = local_t2p_l52_4223434bf1_48
                            value_70 = value_69 + 1.0
                            local_t2p_l52_4223434bf1_48 = value_70
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_71 = local_t2p_l41_2e65edf862_0
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71._value if not value_71._state else value_71.get()
                    value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73._value if not value_73._state else value_73.get()
                    value_75 = local_t2p_l42_cf6373f4d7_1
                    value_76 = local_t2p_l42_cf6373f4d7_1
                    value_77 = local_t2p_l42_cf6373f4d7_1
                    value_78 = local_t2p_l50_a93244f920_34
                    value_79 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_77, value_78, "children", True)
                    value_80 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_76, value_79, True)
                    value_81 = local_t2p_l51_495981ac44_47
                    value_82 = local_t2p_l44_98e87f3811_3
                    value_83 = fn_t2p_rt_css_cascade_ts_copyConditions_143_6ac7d012b6(state, value_82, True)
                    value_84 = local_t2p_l41_2e65edf862_0
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84._value if not value_84._state else value_84.get()
                    value_86 = (value_85._fields[1].get() if value_85._addressed & (1 << 1) else value_85._fields[1])
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86._value if not value_86._state else value_86.get()
                    value_88 = len(value_87.cells)
                    value_89 = int(value_88) & ((1 << 64) - 1)
                    value_90 = float(value_89)
                    value_91 = Type_t2p_rt_css_cascade_ts_CssRule_870____1c943b1759(value_75, value_80, value_81, value_83, value_90)
                    local_t2p_l53_5fc9cb59f5_91 = _Cell(value_91)
                    value_93 = local_t2p_l53_5fc9cb59f5_91
                    value_94 = value_93
                    value_95 = value_74.capacity
                    try:
                        value_74.cells.append(_Cell(value_94))
                        value_96 = len(value_74.cells)
                        value_74.capacity = value_95 if value_96 <= value_95 else max(value_96, max(1, value_95 * 2))
                        if value_74.capacity != value_95:
                            value_74.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_97 = local_t2p_l49_dfa465f779_28
                    value_98 = value_97 == "Atrule"
                    if value_98:
                        value_99 = local_t2p_l42_cf6373f4d7_1
                        value_100 = local_t2p_l48_6e13c3f6c3_24
                        value_101 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_99, value_100, "name", True)
                        local_t2p_l54_0591951947_101 = value_101
                        value_103 = local_t2p_l54_0591951947_101
                        value_104 = value_103 == "font-face"
                        if value_104:
                            raise _Continue()
                        else:
                            pass
                        value_105 = local_t2p_l54_0591951947_101
                        value_106 = value_105 == "import"
                        if value_106:
                            value_107 = local_t2p_l42_cf6373f4d7_1
                            value_108 = local_t2p_l48_6e13c3f6c3_24
                            value_109 = fn_t2p_rt_css_cascade_ts_importPath_4658____f8bea4c051(state, value_107, value_108, True)
                            local_t2p_l55_88de113ff7_109 = value_109
                            local_t2p_l56_3eec12e389_110 = False
                            local_t2p_l57_b6d032597d_111 = 0.0
                            while True:
                                value_113 = local_t2p_l57_b6d032597d_111
                                value_114 = local_t2p_l45_43479e4ff3_4
                                if value_114 is None:
                                    raise PortableFault(1, None)
                                value_115 = value_114._value if not value_114._state else value_114.get()
                                value_116 = len(value_115.cells)
                                value_117 = int(value_116) & ((1 << 64) - 1)
                                value_118 = float(value_117)
                                value_119 = value_113 < value_118
                                value_120 = value_119
                                if not value_120:
                                    break
                                try:
                                    def value_121():
                                        nonlocal local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l47_e24738c294_9, local_t2p_l48_6e13c3f6c3_24, local_t2p_l49_dfa465f779_28, local_t2p_l54_0591951947_101, local_t2p_l55_88de113ff7_109, local_t2p_l56_3eec12e389_110, local_t2p_l57_b6d032597d_111
                                        value_122 = local_t2p_l45_43479e4ff3_4
                                        if value_122 is None:
                                            raise PortableFault(1, None)
                                        value_123 = value_122._value if not value_122._state else value_122.get()
                                        value_124 = local_t2p_l57_b6d032597d_111
                                        value_125 = value_124
                                        if math.isnan(value_125):
                                            value_125 = 0
                                        elif math.isinf(value_125):
                                            value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                                        else:
                                            value_125 = int(value_125)
                                        value_126 = int(value_125) & ((1 << 64) - 1)
                                        if value_126 < 0 or value_126 >= len(value_123.cells):
                                            raise PortableFault(1, None)
                                        value_127 = value_123.cells[value_126]
                                        value_127 = value_127._value if not value_127._state else value_127.get()
                                        value_128 = local_t2p_l55_88de113ff7_109
                                        value_129 = value_127 == value_128
                                        if value_129:
                                            local_t2p_l56_3eec12e389_110 = True
                                        else:
                                            pass
                                    value_121()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    def value_130():
                                        nonlocal local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l47_e24738c294_9, local_t2p_l48_6e13c3f6c3_24, local_t2p_l49_dfa465f779_28, local_t2p_l54_0591951947_101, local_t2p_l55_88de113ff7_109, local_t2p_l56_3eec12e389_110, local_t2p_l57_b6d032597d_111
                                        value_131 = local_t2p_l57_b6d032597d_111
                                        value_132 = value_131 + 1.0
                                        local_t2p_l57_b6d032597d_111 = value_132
                                    value_130()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                            value_133 = local_t2p_l56_3eec12e389_110
                            if value_133:
                                def value_134():
                                    nonlocal local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l47_e24738c294_9, local_t2p_l48_6e13c3f6c3_24, local_t2p_l49_dfa465f779_28, local_t2p_l54_0591951947_101, local_t2p_l55_88de113ff7_109, local_t2p_l56_3eec12e389_110
                                    raise _Continue()
                                value_134()
                            else:
                                pass
                            value_135 = local_t2p_l45_43479e4ff3_4
                            if value_135 is None:
                                raise PortableFault(1, None)
                            value_136 = value_135._value if not value_135._state else value_135.get()
                            value_137 = len(value_136.cells)
                            value_138 = int(value_137) & ((1 << 64) - 1)
                            value_139 = float(value_138)
                            value_140 = value_139 >= 64.0
                            if value_140:
                                def value_141():
                                    nonlocal local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l47_e24738c294_9, local_t2p_l48_6e13c3f6c3_24, local_t2p_l49_dfa465f779_28, local_t2p_l54_0591951947_101, local_t2p_l55_88de113ff7_109, local_t2p_l56_3eec12e389_110
                                    value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS import nesting exceeds its source profile", True)
                                value_141()
                            else:
                                pass
                            value_143 = local_t2p_l41_2e65edf862_0
                            value_144 = local_t2p_l55_88de113ff7_109
                            value_145 = fn_t2p_rt_css_cascade_ts_source_4365____ed49402a6a(state, value_143, value_144, True)
                            local_t2p_l58_6c79e4146d_145 = value_145
                            value_147 = local_t2p_l45_43479e4ff3_4
                            if value_147 is None:
                                raise PortableFault(1, None)
                            value_148 = value_147._value if not value_147._state else value_147.get()
                            value_149 = local_t2p_l55_88de113ff7_109
                            value_150 = value_148.capacity
                            try:
                                value_148.cells.append(_Cell(value_149))
                                value_151 = len(value_148.cells)
                                value_148.capacity = value_150 if value_151 <= value_150 else max(value_151, max(1, value_150 * 2))
                                if value_148.capacity != value_150:
                                    value_148.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                            value_152 = local_t2p_l41_2e65edf862_0
                            value_153 = local_t2p_l58_6c79e4146d_145
                            value_154 = local_t2p_l58_6c79e4146d_145
                            value_155 = local_t2p_l58_6c79e4146d_145
                            value_156 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_155, 0.0, "ast", True)
                            value_157 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_154, value_156, "children", True)
                            value_158 = local_t2p_l44_98e87f3811_3
                            value_159 = local_t2p_l45_43479e4ff3_4
                            value_160 = fn_t2p_rt_css_cascade_ts_gather_5480____b3506377da(state, value_152, value_153, value_157, value_158, value_159, True)
                            value_161 = local_t2p_l45_43479e4ff3_4
                            if value_161 is None:
                                raise PortableFault(1, None)
                            value_162 = value_161._value if not value_161._state else value_161.get()
                            value_163 = len(value_162.cells)
                            value_164 = int(value_163) & ((1 << 64) - 1)
                            value_165 = value_164 > 0
                            if value_165:
                                def value_166():
                                    nonlocal local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l47_e24738c294_9, local_t2p_l48_6e13c3f6c3_24, local_t2p_l49_dfa465f779_28, local_t2p_l54_0591951947_101, local_t2p_l55_88de113ff7_109, local_t2p_l56_3eec12e389_110
                                    value_167 = local_t2p_l45_43479e4ff3_4
                                    value_168 = local_t2p_l45_43479e4ff3_4
                                    if value_168 is None:
                                        raise PortableFault(1, None)
                                    value_169 = value_168._value if not value_168._state else value_168.get()
                                    value_170 = len(value_169.cells)
                                    value_171 = int(value_170) & ((1 << 64) - 1)
                                    value_172 = value_171 - 1
                                    value_173 = int(value_172) & ((1 << 64) - 1)
                                    if value_167 is None:
                                        raise PortableFault(1, None)
                                    value_174 = value_167._value if not value_167._state else value_167.get()
                                    if value_173 < 0 or value_173 > len(value_174.cells):
                                        raise PortableFault(1, None)
                                    for value_175 in value_174.cells[value_173:]:
                                        value_175.clear()
                                    del value_174.cells[value_173:]
                                value_166()
                            else:
                                pass
                        else:
                            value_176 = local_t2p_l54_0591951947_101
                            value_177 = value_176 == "media"
                            if value_177:
                                value_178 = local_t2p_l44_98e87f3811_3
                                value_179 = fn_t2p_rt_css_cascade_ts_copyConditions_143_6ac7d012b6(state, value_178, True)
                                local_t2p_l59_1390630493_179 = value_179
                                value_181 = local_t2p_l59_1390630493_179
                                if value_181 is None:
                                    raise PortableFault(1, None)
                                value_182 = value_181._value if not value_181._state else value_181.get()
                                def value_183():
                                    nonlocal local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l47_e24738c294_9, local_t2p_l48_6e13c3f6c3_24, local_t2p_l49_dfa465f779_28, local_t2p_l54_0591951947_101
                                    value_184 = local_t2p_l42_cf6373f4d7_1
                                    value_185 = local_t2p_l42_cf6373f4d7_1
                                    value_186 = local_t2p_l48_6e13c3f6c3_24
                                    value_187 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_185, value_186, "prelude", True)
                                    value_188 = Type_t2p_rt_css_cascade_ts_CssCondition_813___3ed0ccb3fa(value_184, value_187)
                                    local_t2p_l60_9f8a8b22eb_188 = _Cell(value_188)
                                    value_190 = local_t2p_l60_9f8a8b22eb_188
                                    value_191 = value_190
                                    return value_191
                                value_192 = value_183()
                                value_193 = value_182.capacity
                                try:
                                    value_182.cells.append(_Cell(value_192))
                                    value_194 = len(value_182.cells)
                                    value_182.capacity = value_193 if value_194 <= value_193 else max(value_194, max(1, value_193 * 2))
                                    if value_182.capacity != value_193:
                                        value_182.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                                value_195 = local_t2p_l41_2e65edf862_0
                                value_196 = local_t2p_l42_cf6373f4d7_1
                                value_197 = local_t2p_l42_cf6373f4d7_1
                                value_198 = local_t2p_l42_cf6373f4d7_1
                                value_199 = local_t2p_l48_6e13c3f6c3_24
                                value_200 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_198, value_199, "block", True)
                                value_201 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_197, value_200, "children", True)
                                value_202 = local_t2p_l59_1390630493_179
                                value_203 = local_t2p_l45_43479e4ff3_4
                                value_204 = fn_t2p_rt_css_cascade_ts_gather_5480____b3506377da(state, value_195, value_196, value_201, value_202, value_203, True)
                            else:
                                value_205 = local_t2p_l54_0591951947_101
                                value_206 = value_205 == "keyframes"
                                if value_206:
                                    def value_207():
                                        nonlocal local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l47_e24738c294_9, local_t2p_l48_6e13c3f6c3_24, local_t2p_l49_dfa465f779_28, local_t2p_l54_0591951947_101
                                        value_208 = local_t2p_l42_cf6373f4d7_1
                                        value_209 = local_t2p_l42_cf6373f4d7_1
                                        value_210 = local_t2p_l42_cf6373f4d7_1
                                        value_211 = local_t2p_l48_6e13c3f6c3_24
                                        value_212 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_210, value_211, "prelude", True)
                                        value_213 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_209, value_212, "children", True)
                                        value_214 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_208, value_213, True)
                                        local_t2p_l61_2f58a2b6a6_214 = value_214
                                        value_216 = local_t2p_l61_2f58a2b6a6_214
                                        if value_216 is None:
                                            raise PortableFault(1, None)
                                        value_217 = value_216._value if not value_216._state else value_216.get()
                                        value_218 = len(value_217.cells)
                                        value_219 = int(value_218) & ((1 << 64) - 1)
                                        value_220 = float(value_219)
                                        value_221 = value_220 != 1.0
                                        if value_221:
                                            value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS keyframe name requires original syntax", True)
                                        else:
                                            pass
                                        value_223 = local_t2p_l61_2f58a2b6a6_214
                                        if value_223 is None:
                                            raise PortableFault(1, None)
                                        value_224 = value_223._value if not value_223._state else value_223.get()
                                        value_225 = 0.0
                                        if math.isnan(value_225):
                                            value_225 = 0
                                        elif math.isinf(value_225):
                                            value_225 = ((1 << 64) - 1) if value_225 > 0 else 0
                                        else:
                                            value_225 = int(value_225)
                                        value_226 = int(value_225) & ((1 << 64) - 1)
                                        if value_226 < 0 or value_226 >= len(value_224.cells):
                                            raise PortableFault(1, None)
                                        value_227 = value_224.cells[value_226]
                                        value_227 = value_227._value if not value_227._state else value_227.get()
                                        local_t2p_l62_b3013a9588_227 = value_227
                                        value_229 = local_t2p_l42_cf6373f4d7_1
                                        value_230 = local_t2p_l62_b3013a9588_227
                                        value_231 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_229, value_230, "type", True)
                                        local_t2p_l63_db453540ac_231 = value_231
                                        value_233 = local_t2p_l63_db453540ac_231
                                        value_234 = value_233 != "Identifier"
                                        value_235 = value_234
                                        if value_234:
                                            value_236 = local_t2p_l63_db453540ac_231
                                            value_237 = value_236 != "String"
                                            value_235 = value_237
                                        if value_235:
                                            value_238 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS keyframe name is not admitted", True)
                                        else:
                                            pass
                                        value_239 = local_t2p_l41_2e65edf862_0
                                        if value_239 is None:
                                            raise PortableFault(1, None)
                                        value_240 = value_239._value if not value_239._state else value_239.get()
                                        value_241 = (value_240._fields[2].get() if value_240._addressed & (1 << 2) else value_240._fields[2])
                                        if value_241 is None:
                                            raise PortableFault(1, None)
                                        value_242 = value_241._value if not value_241._state else value_241.get()
                                        value_243 = local_t2p_l42_cf6373f4d7_1
                                        value_244 = local_t2p_l42_cf6373f4d7_1
                                        value_245 = local_t2p_l62_b3013a9588_227
                                        value_246 = local_t2p_l63_db453540ac_231
                                        value_247 = value_246 == "String"
                                        if value_247:
                                            value_248 = "value"
                                        else:
                                            value_248 = "name"
                                        value_249 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_244, value_245, value_248, True)
                                        value_250 = local_t2p_l48_6e13c3f6c3_24
                                        value_251 = local_t2p_l44_98e87f3811_3
                                        value_252 = fn_t2p_rt_css_cascade_ts_copyConditions_143_6ac7d012b6(state, value_251, True)
                                        value_253 = local_t2p_l41_2e65edf862_0
                                        if value_253 is None:
                                            raise PortableFault(1, None)
                                        value_254 = value_253._value if not value_253._state else value_253.get()
                                        value_255 = (value_254._fields[2].get() if value_254._addressed & (1 << 2) else value_254._fields[2])
                                        if value_255 is None:
                                            raise PortableFault(1, None)
                                        value_256 = value_255._value if not value_255._state else value_255.get()
                                        value_257 = len(value_256.cells)
                                        value_258 = int(value_257) & ((1 << 64) - 1)
                                        value_259 = float(value_258)
                                        value_260 = Type_t2p_rt_css_cascade_ts_CssKeyframes_990___3fc9f70ccb(value_243, value_249, value_250, value_252, value_259)
                                        local_t2p_l64_adcd6ff785_260 = _Cell(value_260)
                                        value_262 = local_t2p_l64_adcd6ff785_260
                                        value_263 = value_262
                                        value_264 = value_242.capacity
                                        try:
                                            value_242.cells.append(_Cell(value_263))
                                            value_265 = len(value_242.cells)
                                            value_242.capacity = value_264 if value_265 <= value_264 else max(value_265, max(1, value_264 * 2))
                                            if value_242.capacity != value_264:
                                                value_242.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    value_207()
                                else:
                                    def value_266():
                                        nonlocal local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l47_e24738c294_9, local_t2p_l48_6e13c3f6c3_24, local_t2p_l49_dfa465f779_28, local_t2p_l54_0591951947_101
                                        value_267 = local_t2p_l54_0591951947_101
                                        value_268 = "t2p: CSS at-rule needs its original activation protocol: " + value_267
                                        value_269 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_268, True)
                                    value_266()
                    else:
                        value_270 = local_t2p_l49_dfa465f779_28
                        value_271 = "t2p: CSS stylesheet node is not admitted: " + value_270
                        value_272 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_271, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_273 = local_t2p_l47_e24738c294_9
                value_274 = value_273 + 1.0
                local_t2p_l47_e24738c294_9 = value_274
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_cascade_ts_cssProgram_7710____0ca14f2e06 = False
def fn_t2p_rt_css_cascade_ts_cssProgram_7710____0ca14f2e06(state, local_t2p_l65_f9c133897b_0, _by_value=False):
    "Generated function: fn_t2p_rt_css_cascade_ts_cssProgram_7710____0ca14f2e06"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
    global _linked_fn_t2p_rt_css_cascade_ts_cssProgram_7710____0ca14f2e06, unit_0e067794d24b
    if not _linked_fn_t2p_rt_css_cascade_ts_cssProgram_7710____0ca14f2e06:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_rt_css_cascade_ts_cssProgram_7710____0ca14f2e06 = True
    try:
        value_2 = local_t2p_l65_f9c133897b_0
        value_3 = _Vector([], 0)
        local_t2p_l66_5e235f308e_3 = _Cell(value_3)
        value_5 = local_t2p_l66_5e235f308e_3
        value_6 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l67_c324e1f797_7 = _Cell(value_7)
        value_9 = local_t2p_l67_c324e1f797_7
        value_10 = value_9
        value_11 = Type_t2p_rt_css_cascade_ts_CssProgram_1098____c248973e14(value_2, value_6, value_10)
        local_t2p_l68_7c1e8a52bd_11 = _Cell(value_11)
        value_13 = local_t2p_l68_7c1e8a52bd_11
        value_14 = value_13
        local_t2p_l69_b7c6e616fa_14 = value_14
        local_t2p_l70_df915044d4_15 = 0.0
        while True:
            value_17 = local_t2p_l70_df915044d4_15
            value_18 = local_t2p_l65_f9c133897b_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_17 < value_24
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = local_t2p_l69_b7c6e616fa_14
                value_28 = local_t2p_l65_f9c133897b_0
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = local_t2p_l70_df915044d4_15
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
                value_36 = fn_t2p_rt_css_cascade_ts_source_4365____ed49402a6a(state, value_27, value_35, True)
                local_t2p_l71_410ee583b3_36 = value_36
                value_38 = local_t2p_l65_f9c133897b_0
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = local_t2p_l70_df915044d4_15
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
                value_46 = _Cell(value_45)
                value_47 = _Vector([value_46], 1)
                local_t2p_l72_8a8b358134_47 = _Cell(value_47)
                value_49 = local_t2p_l72_8a8b358134_47
                value_50 = value_49
                local_t2p_l73_0c46b7f83c_50 = value_50
                value_52 = _Vector([], 0)
                local_t2p_l74_dfd2936577_52 = _Cell(value_52)
                value_54 = local_t2p_l74_dfd2936577_52
                value_55 = value_54
                local_t2p_l75_8904cfc5f1_55 = value_55
                value_57 = local_t2p_l69_b7c6e616fa_14
                value_58 = local_t2p_l71_410ee583b3_36
                value_59 = local_t2p_l71_410ee583b3_36
                value_60 = local_t2p_l71_410ee583b3_36
                value_61 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_60, 0.0, "ast", True)
                value_62 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_59, value_61, "children", True)
                value_63 = local_t2p_l75_8904cfc5f1_55
                value_64 = local_t2p_l73_0c46b7f83c_50
                value_65 = fn_t2p_rt_css_cascade_ts_gather_5480____b3506377da(state, value_57, value_58, value_62, value_63, value_64, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_66 = local_t2p_l70_df915044d4_15
                value_67 = value_66 + 1.0
                local_t2p_l70_df915044d4_15 = value_67
            except _Continue:
                continue
            except _Break:
                break
        value_68 = local_t2p_l69_b7c6e616fa_14
        return value_68
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_cascade_ts_animationProperty__187fa3419d(state, local_t2p_l76_7abea40ec6_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_cascade_ts_animationProperty__187fa3419d"
    if not _by_value:
        local_t2p_l76_7abea40ec6_0 = local_t2p_l76_7abea40ec6_0._value if not local_t2p_l76_7abea40ec6_0._state else local_t2p_l76_7abea40ec6_0.get()
    try:
        value_2 = [_Cell(item) for item in ("animation-name", "animation-duration", "animation-delay", "animation-iteration-count", "animation-direction", "animation-fill-mode", "animation-play-state", "animation-timing-function",)]
        value_3 = _Vector(value_2, 8)
        local_t2p_l77_93acd82ba8_3 = _Cell(value_3)
        value_5 = local_t2p_l77_93acd82ba8_3
        value_6 = value_5
        local_t2p_l78_74f2c69a00_6 = value_6
        local_t2p_l79_e582939d8a_7 = 0.0
        while True:
            value_9 = local_t2p_l79_e582939d8a_7
            value_10 = local_t2p_l78_74f2c69a00_6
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
                value_17 = local_t2p_l78_74f2c69a00_6
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l79_e582939d8a_7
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
                value_23 = local_t2p_l76_7abea40ec6_0
                value_24 = value_22 == value_23
                if value_24:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_25 = local_t2p_l79_e582939d8a_7
                value_26 = value_25 + 1.0
                local_t2p_l79_e582939d8a_7 = value_26
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_cascade_ts_custom_8413____2dae050ea0(state, local_t2p_l80_57d75c6e32_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_cascade_ts_custom_8413____2dae050ea0"
    if not _by_value:
        local_t2p_l80_57d75c6e32_0 = local_t2p_l80_57d75c6e32_0._value if not local_t2p_l80_57d75c6e32_0._state else local_t2p_l80_57d75c6e32_0.get()
    try:
        value_2 = local_t2p_l80_57d75c6e32_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l81_ac80d6242e_5 = _Cell(value_5)
        value_7 = local_t2p_l81_ac80d6242e_5
        value_8 = value_7
        local_t2p_l82_620cd159b2_8 = value_8
        value_10 = local_t2p_l82_620cd159b2_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 >= 2.0
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l82_620cd159b2_8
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
            value_22 = value_21 == 45.0
            value_16 = value_22
        value_23 = value_16
        if value_16:
            value_24 = local_t2p_l82_620cd159b2_8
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
            value_29 = value_28 == 45.0
            value_23 = value_29
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_cascade_ts_cssProperty_8550___58f050dbe6 = False
def fn_t2p_rt_css_cascade_ts_cssProperty_8550___58f050dbe6(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_css_cascade_ts_cssProperty_8550___58f050dbe6"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
        local_t2p_l84_b80febd6a6_1 = local_t2p_l84_b80febd6a6_1._value if not local_t2p_l84_b80febd6a6_1._state else local_t2p_l84_b80febd6a6_1.get()
    global _linked_fn_t2p_rt_css_cascade_ts_cssProperty_8550___58f050dbe6, unit_0e067794d24b, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_cascade_ts_cssProperty_8550___58f050dbe6:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_cascade_ts_cssProperty_8550___58f050dbe6 = True
    try:
        value_3 = local_t2p_l83_8862fa430a_0
        value_4 = local_t2p_l84_b80febd6a6_1
        value_5 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_3, value_4, "property", True)
        local_t2p_l85_d19e62c43f_5 = value_5
        value_7 = local_t2p_l85_d19e62c43f_5
        value_8 = fn_t2p_rt_css_cascade_ts_custom_8413____2dae050ea0(state, value_7, True)
        if value_8:
            value_10 = local_t2p_l85_d19e62c43f_5
            value_9 = value_10
        else:
            value_11 = local_t2p_l85_d19e62c43f_5
            value_12 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_11, True)
            value_9 = value_12
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_cascade_ts_affects_8714____cbc5bc6190(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_css_cascade_ts_affects_8714____cbc5bc6190"
    if not _by_value:
        local_t2p_l86_e42fdd540d_0 = local_t2p_l86_e42fdd540d_0._value if not local_t2p_l86_e42fdd540d_0._state else local_t2p_l86_e42fdd540d_0.get()
        local_t2p_l87_b8501ed3b0_1 = local_t2p_l87_b8501ed3b0_1._value if not local_t2p_l87_b8501ed3b0_1._state else local_t2p_l87_b8501ed3b0_1.get()
    try:
        value_3 = local_t2p_l86_e42fdd540d_0
        value_4 = local_t2p_l87_b8501ed3b0_1
        value_5 = value_3 == value_4
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l86_e42fdd540d_0
            value_8 = value_7 == "all"
            value_9 = value_8
            if value_8:
                value_10 = local_t2p_l87_b8501ed3b0_1
                value_11 = fn_t2p_rt_css_cascade_ts_custom_8413____2dae050ea0(state, value_10, True)
                value_12 = not (value_11)
                value_9 = value_12
            value_13 = value_9
            if value_9:
                value_14 = local_t2p_l87_b8501ed3b0_1
                value_15 = value_14 != "direction"
                value_13 = value_15
            value_16 = value_13
            if value_13:
                value_17 = local_t2p_l87_b8501ed3b0_1
                value_18 = value_17 != "unicode-bidi"
                value_16 = value_18
            value_6 = value_16
        value_19 = value_6
        if not value_6:
            value_20 = local_t2p_l86_e42fdd540d_0
            value_21 = value_20 == "animation"
            value_22 = value_21
            if value_21:
                value_23 = local_t2p_l87_b8501ed3b0_1
                value_24 = fn_t2p_rt_css_cascade_ts_animationProperty__187fa3419d(state, value_23, True)
                value_22 = value_24
            value_19 = value_22
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354 = False
def fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2, local_t2p_l91_73f9084c56_3, local_t2p_l92_887e886a3b_4, _by_value=False):
    "Generated function: fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354"
    if not _by_value:
        local_t2p_l88_53a4f681e3_0 = local_t2p_l88_53a4f681e3_0._value if not local_t2p_l88_53a4f681e3_0._state else local_t2p_l88_53a4f681e3_0.get()
        local_t2p_l89_8ab40717a2_1 = local_t2p_l89_8ab40717a2_1._value if not local_t2p_l89_8ab40717a2_1._state else local_t2p_l89_8ab40717a2_1.get()
        local_t2p_l90_7eadb0def4_2 = local_t2p_l90_7eadb0def4_2._value if not local_t2p_l90_7eadb0def4_2._state else local_t2p_l90_7eadb0def4_2.get()
        local_t2p_l91_73f9084c56_3 = local_t2p_l91_73f9084c56_3._value if not local_t2p_l91_73f9084c56_3._state else local_t2p_l91_73f9084c56_3.get()
        local_t2p_l92_887e886a3b_4 = local_t2p_l92_887e886a3b_4._value if not local_t2p_l92_887e886a3b_4._state else local_t2p_l92_887e886a3b_4.get()
    global _linked_fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354 = True
    try:
        value_6 = local_t2p_l89_8ab40717a2_1
        value_7 = local_t2p_l90_7eadb0def4_2
        value_8 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_6, value_7, "style", True)
        local_t2p_l93_bae8f70828_8 = value_8
        value_10 = local_t2p_l93_bae8f70828_8
        value_11 = value_10.tag
        value_12 = value_11 == 4
        value_13 = value_12
        if value_12:
            value_14 = local_t2p_l93_bae8f70828_8
            if value_14.tag != 4:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            value_16 = value_15 != ""
            value_13 = value_16
        if value_13:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: inline CSS needs its declaration parser and cascade owner", True)
        else:
            pass
        value_18 = local_t2p_l88_53a4f681e3_0
        value_19 = local_t2p_l89_8ab40717a2_1
        value_20 = local_t2p_l90_7eadb0def4_2
        value_21 = local_t2p_l91_73f9084c56_3
        value_22 = local_t2p_l92_887e886a3b_4
        value_23 = fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_6352ba4549(state, value_18, value_19, value_20, value_21, value_22, True)
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_6352ba4549 = False
def fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_6352ba4549(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3, local_t2p_l98_fb80d8a83a_4, _by_value=False):
    "Generated function: fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_6352ba4549"
    if not _by_value:
        local_t2p_l94_457d2acd90_0 = local_t2p_l94_457d2acd90_0._value if not local_t2p_l94_457d2acd90_0._state else local_t2p_l94_457d2acd90_0.get()
        local_t2p_l95_83189293b8_1 = local_t2p_l95_83189293b8_1._value if not local_t2p_l95_83189293b8_1._state else local_t2p_l95_83189293b8_1.get()
        local_t2p_l96_15cb31a92e_2 = local_t2p_l96_15cb31a92e_2._value if not local_t2p_l96_15cb31a92e_2._state else local_t2p_l96_15cb31a92e_2.get()
        local_t2p_l97_710aa6b62f_3 = local_t2p_l97_710aa6b62f_3._value if not local_t2p_l97_710aa6b62f_3._state else local_t2p_l97_710aa6b62f_3.get()
        local_t2p_l98_fb80d8a83a_4 = local_t2p_l98_fb80d8a83a_4._value if not local_t2p_l98_fb80d8a83a_4._state else local_t2p_l98_fb80d8a83a_4.get()
    global _linked_fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_6352ba4549, unit_0e067794d24b, unit_2a43c07b2c6b, unit_3aedb8bf3be5
    if not _linked_fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_6352ba4549:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import css_animation_values_05f1d5d21f as unit_2a43c07b2c6b
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        _linked_fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_6352ba4549 = True
    try:
        value_6 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(0.0, 0.0, 0.0)
        local_t2p_l99_92f082e013_6 = _Cell(value_6)
        value_8 = local_t2p_l99_92f082e013_6
        value_9 = value_8
        local_t2p_l100_b145b592de_9 = value_9
        value_11 = _Vector([], 0)
        local_t2p_l101_11840e347f_11 = _Cell(value_11)
        value_13 = local_t2p_l101_11840e347f_11
        value_14 = value_13
        value_15 = unit_0e067794d24b.Type_t2p_rt_css_data_ts_CssData_317____200f4f825d(value_14)
        local_t2p_l102_cfdbf1cea5_15 = _Cell(value_15)
        value_17 = local_t2p_l102_cfdbf1cea5_15
        value_18 = value_17
        local_t2p_l103_c6600a5705_18 = value_18
        value_20 = local_t2p_l103_c6600a5705_18
        value_21 = -(1.0)
        value_22 = local_t2p_l100_b145b592de_9
        value_23 = -(1.0)
        value_24 = Type_t2p_rt_css_cascade_ts_CssWinner_1188____1854411f21(False, value_20, value_21, value_22, False, value_23)
        local_t2p_l104_7e36effbcb_24 = _Cell(value_24)
        value_26 = local_t2p_l104_7e36effbcb_24
        value_27 = value_26
        local_t2p_l105_94afa48e74_27 = value_27
        local_t2p_l106_ce297db04e_28 = 0.0
        while True:
            value_30 = local_t2p_l106_ce297db04e_28
            value_31 = local_t2p_l94_457d2acd90_0
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = len(value_34.cells)
            value_36 = int(value_35) & ((1 << 64) - 1)
            value_37 = float(value_36)
            value_38 = value_30 < value_37
            value_39 = value_38
            if not value_39:
                break
            try:
                value_40 = local_t2p_l94_457d2acd90_0
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = local_t2p_l106_ce297db04e_28
                value_45 = value_44
                if math.isnan(value_45):
                    value_45 = 0
                elif math.isinf(value_45):
                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                else:
                    value_45 = int(value_45)
                value_46 = int(value_45) & ((1 << 64) - 1)
                if value_46 < 0 or value_46 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_47 = value_43.cells[value_46]
                value_47 = value_47._value if not value_47._state else value_47.get()
                local_t2p_l107_4e12ac27c8_47 = value_47
                local_t2p_l108_d9cd7b3475_48 = False
                local_t2p_l109_9cb708f1bd_49 = 0.0
                while True:
                    value_51 = local_t2p_l109_9cb708f1bd_49
                    value_52 = local_t2p_l107_4e12ac27c8_47
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54._value if not value_54._state else value_54.get()
                    value_56 = len(value_55.cells)
                    value_57 = int(value_56) & ((1 << 64) - 1)
                    value_58 = float(value_57)
                    value_59 = value_51 < value_58
                    value_60 = value_59
                    if not value_60:
                        break
                    try:
                        value_61 = local_t2p_l107_4e12ac27c8_47
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61._value if not value_61._state else value_61.get()
                        value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
                        value_64 = local_t2p_l107_4e12ac27c8_47
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64._value if not value_64._state else value_64.get()
                        value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66._value if not value_66._state else value_66.get()
                        value_68 = local_t2p_l109_9cb708f1bd_49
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
                        value_72 = fn_t2p_rt_css_cascade_ts_cssProperty_8550___58f050dbe6(state, value_63, value_71, True)
                        local_t2p_l110_ea352cdc7a_72 = value_72
                        value_74 = local_t2p_l110_ea352cdc7a_72
                        value_75 = local_t2p_l97_710aa6b62f_3
                        value_76 = fn_t2p_rt_css_cascade_ts_affects_8714____cbc5bc6190(state, value_74, value_75, True)
                        if value_76:
                            local_t2p_l108_d9cd7b3475_48 = True
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_77 = local_t2p_l109_9cb708f1bd_49
                        value_78 = value_77 + 1.0
                        local_t2p_l109_9cb708f1bd_49 = value_78
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_79 = local_t2p_l108_d9cd7b3475_48
                value_80 = not (value_79)
                value_81 = value_80
                if not value_80:
                    value_82 = local_t2p_l107_4e12ac27c8_47
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82._value if not value_82._state else value_82.get()
                    value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                    value_85 = local_t2p_l98_fb80d8a83a_4
                    value_86 = fn_t2p_rt_css_cascade_ts_cssConditions_4180_f1305076e7(state, value_84, value_85, True)
                    value_87 = not (value_86)
                    value_81 = value_87
                if value_81:
                    raise _Continue()
                else:
                    pass
                local_t2p_l111_90fcc95819_87 = False
                value_89 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(0.0, 0.0, 0.0)
                local_t2p_l112_d2555c70f0_89 = _Cell(value_89)
                value_91 = local_t2p_l112_d2555c70f0_89
                value_92 = value_91
                local_t2p_l113_2af19f2002_92 = _Cell(value_92)
                local_t2p_l114_c1b047f1d0_93 = 0.0
                while True:
                    value_95 = local_t2p_l114_c1b047f1d0_93
                    value_96 = local_t2p_l107_4e12ac27c8_47
                    if value_96 is None:
                        raise PortableFault(1, None)
                    value_97 = value_96._value if not value_96._state else value_96.get()
                    value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98._value if not value_98._state else value_98.get()
                    value_100 = len(value_99.cells)
                    value_101 = int(value_100) & ((1 << 64) - 1)
                    value_102 = float(value_101)
                    value_103 = value_95 < value_102
                    value_104 = value_103
                    if not value_104:
                        break
                    try:
                        value_105 = local_t2p_l107_4e12ac27c8_47
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105._value if not value_105._state else value_105.get()
                        value_107 = (value_106._fields[0].get() if value_106._addressed & (1 << 0) else value_106._fields[0])
                        value_108 = local_t2p_l107_4e12ac27c8_47
                        if value_108 is None:
                            raise PortableFault(1, None)
                        value_109 = value_108._value if not value_108._state else value_108.get()
                        value_110 = (value_109._fields[1].get() if value_109._addressed & (1 << 1) else value_109._fields[1])
                        if value_110 is None:
                            raise PortableFault(1, None)
                        value_111 = value_110._value if not value_110._state else value_110.get()
                        value_112 = local_t2p_l114_c1b047f1d0_93
                        value_113 = value_112
                        if math.isnan(value_113):
                            value_113 = 0
                        elif math.isinf(value_113):
                            value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                        else:
                            value_113 = int(value_113)
                        value_114 = int(value_113) & ((1 << 64) - 1)
                        if value_114 < 0 or value_114 >= len(value_111.cells):
                            raise PortableFault(1, None)
                        value_115 = value_111.cells[value_114]
                        value_115 = value_115._value if not value_115._state else value_115.get()
                        value_116 = local_t2p_l95_83189293b8_1
                        value_117 = local_t2p_l96_15cb31a92e_2
                        value_118 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssMatches_9799__3879410f48(state, value_107, value_115, value_116, value_117, True)
                        if value_118:
                            value_119 = local_t2p_l107_4e12ac27c8_47
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119._value if not value_119._state else value_119.get()
                            value_121 = (value_120._fields[0].get() if value_120._addressed & (1 << 0) else value_120._fields[0])
                            value_122 = local_t2p_l107_4e12ac27c8_47
                            if value_122 is None:
                                raise PortableFault(1, None)
                            value_123 = value_122._value if not value_122._state else value_122.get()
                            value_124 = (value_123._fields[1].get() if value_123._addressed & (1 << 1) else value_123._fields[1])
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124._value if not value_124._state else value_124.get()
                            value_126 = local_t2p_l114_c1b047f1d0_93
                            value_127 = value_126
                            if math.isnan(value_127):
                                value_127 = 0
                            elif math.isinf(value_127):
                                value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                            else:
                                value_127 = int(value_127)
                            value_128 = int(value_127) & ((1 << 64) - 1)
                            if value_128 < 0 or value_128 >= len(value_125.cells):
                                raise PortableFault(1, None)
                            value_129 = value_125.cells[value_128]
                            value_129 = value_129._value if not value_129._state else value_129.get()
                            value_130 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssSpecificity_1_4812aeedf1(state, value_121, value_129, True)
                            local_t2p_l115_7d3eede67d_130 = value_130
                            value_132 = local_t2p_l111_90fcc95819_87
                            value_133 = not (value_132)
                            value_134 = value_133
                            if not value_133:
                                value_135 = local_t2p_l115_7d3eede67d_130
                                value_136 = local_t2p_l113_2af19f2002_92._value if not local_t2p_l113_2af19f2002_92._state else local_t2p_l113_2af19f2002_92.get()
                                value_137 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssWeightGreater_9ad37091aa(state, value_135, value_136, True)
                                value_134 = value_137
                            if value_134:
                                def value_138():
                                    nonlocal local_t2p_l106_ce297db04e_28, local_t2p_l108_d9cd7b3475_48, local_t2p_l111_90fcc95819_87, local_t2p_l114_c1b047f1d0_93, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3, local_t2p_l98_fb80d8a83a_4
                                    value_139 = local_t2p_l115_7d3eede67d_130
                                    local_t2p_l113_2af19f2002_92._value = value_139
                                    local_t2p_l113_2af19f2002_92._state = 0
                                value_138()
                            else:
                                pass
                            local_t2p_l111_90fcc95819_87 = True
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_140 = local_t2p_l114_c1b047f1d0_93
                        value_141 = value_140 + 1.0
                        local_t2p_l114_c1b047f1d0_93 = value_141
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_142 = local_t2p_l111_90fcc95819_87
                value_143 = not (value_142)
                if value_143:
                    raise _Continue()
                else:
                    pass
                local_t2p_l116_1b5eaeac14_143 = 0.0
                while True:
                    value_145 = local_t2p_l116_1b5eaeac14_143
                    value_146 = local_t2p_l107_4e12ac27c8_47
                    if value_146 is None:
                        raise PortableFault(1, None)
                    value_147 = value_146._value if not value_146._state else value_146.get()
                    value_148 = (value_147._fields[2].get() if value_147._addressed & (1 << 2) else value_147._fields[2])
                    if value_148 is None:
                        raise PortableFault(1, None)
                    value_149 = value_148._value if not value_148._state else value_148.get()
                    value_150 = len(value_149.cells)
                    value_151 = int(value_150) & ((1 << 64) - 1)
                    value_152 = float(value_151)
                    value_153 = value_145 < value_152
                    value_154 = value_153
                    if not value_154:
                        break
                    try:
                        value_155 = local_t2p_l107_4e12ac27c8_47
                        if value_155 is None:
                            raise PortableFault(1, None)
                        value_156 = value_155._value if not value_155._state else value_155.get()
                        value_157 = (value_156._fields[2].get() if value_156._addressed & (1 << 2) else value_156._fields[2])
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157._value if not value_157._state else value_157.get()
                        value_159 = local_t2p_l116_1b5eaeac14_143
                        value_160 = value_159
                        if math.isnan(value_160):
                            value_160 = 0
                        elif math.isinf(value_160):
                            value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                        else:
                            value_160 = int(value_160)
                        value_161 = int(value_160) & ((1 << 64) - 1)
                        if value_161 < 0 or value_161 >= len(value_158.cells):
                            raise PortableFault(1, None)
                        value_162 = value_158.cells[value_161]
                        value_162 = value_162._value if not value_162._state else value_162.get()
                        local_t2p_l117_eddef7ff3e_162 = value_162
                        value_164 = local_t2p_l107_4e12ac27c8_47
                        if value_164 is None:
                            raise PortableFault(1, None)
                        value_165 = value_164._value if not value_164._state else value_164.get()
                        value_166 = (value_165._fields[0].get() if value_165._addressed & (1 << 0) else value_165._fields[0])
                        value_167 = local_t2p_l117_eddef7ff3e_162
                        value_168 = fn_t2p_rt_css_cascade_ts_cssProperty_8550___58f050dbe6(state, value_166, value_167, True)
                        local_t2p_l118_0f6ac37989_168 = value_168
                        value_170 = local_t2p_l118_0f6ac37989_168
                        value_171 = local_t2p_l97_710aa6b62f_3
                        value_172 = fn_t2p_rt_css_cascade_ts_affects_8714____cbc5bc6190(state, value_170, value_171, True)
                        value_173 = not (value_172)
                        if value_173:
                            raise _Continue()
                        else:
                            pass
                        value_174 = local_t2p_l118_0f6ac37989_168
                        value_175 = unit_2a43c07b2c6b.fn_t2p_rt_css_animation_values_ts_cssAnimat_c6592efd69(state, value_174, True)
                        value_176 = value_175
                        if not value_175:
                            value_177 = local_t2p_l118_0f6ac37989_168
                            value_178 = value_177 == "all"
                            value_176 = value_178
                        value_179 = value_176
                        if value_176:
                            value_180 = local_t2p_l107_4e12ac27c8_47
                            if value_180 is None:
                                raise PortableFault(1, None)
                            value_181 = value_180._value if not value_180._state else value_180.get()
                            value_182 = (value_181._fields[0].get() if value_181._addressed & (1 << 0) else value_181._fields[0])
                            value_183 = local_t2p_l117_eddef7ff3e_162
                            value_184 = unit_2a43c07b2c6b.fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6(state, value_182, value_183, True)
                            if value_184 is None:
                                raise PortableFault(1, None)
                            value_185 = value_184._value if not value_184._state else value_184.get()
                            value_186 = (value_185._fields[0].get() if value_185._addressed & (1 << 0) else value_185._fields[0])
                            value_187 = not (value_186)
                            value_179 = value_187
                        if value_179:
                            raise _Continue()
                        else:
                            pass
                        value_188 = local_t2p_l107_4e12ac27c8_47
                        if value_188 is None:
                            raise PortableFault(1, None)
                        value_189 = value_188._value if not value_188._state else value_188.get()
                        value_190 = (value_189._fields[0].get() if value_189._addressed & (1 << 0) else value_189._fields[0])
                        value_191 = local_t2p_l107_4e12ac27c8_47
                        if value_191 is None:
                            raise PortableFault(1, None)
                        value_192 = value_191._value if not value_191._state else value_191.get()
                        value_193 = (value_192._fields[0].get() if value_192._addressed & (1 << 0) else value_192._fields[0])
                        value_194 = local_t2p_l117_eddef7ff3e_162
                        value_195 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_193, value_194, "important", True)
                        value_196 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_190, value_195, True)
                        if value_196 is None:
                            raise PortableFault(1, None)
                        value_197 = value_196._value if not value_196._state else value_196.get()
                        value_198 = (value_197._fields[1].get() if value_197._addressed & (1 << 1) else value_197._fields[1])
                        value_199 = value_198 == "true"
                        local_t2p_l119_ee62bc8e3f_199 = value_199
                        value_201 = local_t2p_l105_94afa48e74_27
                        if value_201 is None:
                            raise PortableFault(1, None)
                        value_202 = value_201._value if not value_201._state else value_201.get()
                        value_203 = (value_202._fields[0].get() if value_202._addressed & (1 << 0) else value_202._fields[0])
                        value_204 = value_203
                        if value_203:
                            value_205 = local_t2p_l105_94afa48e74_27
                            if value_205 is None:
                                raise PortableFault(1, None)
                            value_206 = value_205._value if not value_205._state else value_205.get()
                            value_207 = (value_206._fields[4].get() if value_206._addressed & (1 << 4) else value_206._fields[4])
                            value_208 = value_207
                            if value_207:
                                value_209 = local_t2p_l119_ee62bc8e3f_199
                                value_210 = not (value_209)
                                value_208 = value_210
                            value_211 = value_208
                            if not value_208:
                                value_212 = local_t2p_l105_94afa48e74_27
                                if value_212 is None:
                                    raise PortableFault(1, None)
                                value_213 = value_212._value if not value_212._state else value_212.get()
                                value_214 = (value_213._fields[4].get() if value_213._addressed & (1 << 4) else value_213._fields[4])
                                value_215 = local_t2p_l119_ee62bc8e3f_199
                                value_216 = value_214 == value_215
                                value_217 = value_216
                                if value_216:
                                    value_218 = local_t2p_l105_94afa48e74_27
                                    if value_218 is None:
                                        raise PortableFault(1, None)
                                    value_219 = value_218._value if not value_218._state else value_218.get()
                                    value_220 = (value_219._fields[3].get() if value_219._addressed & (1 << 3) else value_219._fields[3])
                                    value_221 = local_t2p_l113_2af19f2002_92._value if not local_t2p_l113_2af19f2002_92._state else local_t2p_l113_2af19f2002_92.get()
                                    value_222 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssWeightGreater_9ad37091aa(state, value_220, value_221, True)
                                    value_217 = value_222
                                value_211 = value_217
                            value_204 = value_211
                        if value_204:
                            raise _Continue()
                        else:
                            pass
                        value_223 = None
                        try:
                            value_225 = local_t2p_l105_94afa48e74_27
                            if value_225 is None:
                                raise PortableFault(1, None)
                            value_226 = value_225._value if not value_225._state else value_225.get()
                            value_224 = value_226
                        except PortableFault as value_227:
                            value_223 = value_227
                            value_224 = None
                        if value_223 is not None:
                            raise value_223
                        value_224._cell(0).value = True
                        value_228 = None
                        try:
                            value_230 = local_t2p_l105_94afa48e74_27
                            if value_230 is None:
                                raise PortableFault(1, None)
                            value_231 = value_230._value if not value_230._state else value_230.get()
                            value_229 = value_231
                        except PortableFault as value_232:
                            value_228 = value_232
                            value_229 = None
                        value_233 = local_t2p_l107_4e12ac27c8_47
                        if value_233 is None:
                            raise PortableFault(1, None)
                        value_234 = value_233._value if not value_233._state else value_233.get()
                        value_235 = (value_234._fields[0].get() if value_234._addressed & (1 << 0) else value_234._fields[0])
                        if value_228 is not None:
                            raise value_228
                        value_229._cell(1).value = value_235
                        value_236 = None
                        try:
                            value_238 = local_t2p_l105_94afa48e74_27
                            if value_238 is None:
                                raise PortableFault(1, None)
                            value_239 = value_238._value if not value_238._state else value_238.get()
                            value_237 = value_239
                        except PortableFault as value_240:
                            value_236 = value_240
                            value_237 = None
                        value_241 = local_t2p_l117_eddef7ff3e_162
                        if value_236 is not None:
                            raise value_236
                        value_237._cell(2).value = value_241
                        value_242 = None
                        try:
                            value_244 = local_t2p_l105_94afa48e74_27
                            if value_244 is None:
                                raise PortableFault(1, None)
                            value_245 = value_244._value if not value_244._state else value_244.get()
                            value_243 = value_245
                        except PortableFault as value_246:
                            value_242 = value_246
                            value_243 = None
                        value_247 = local_t2p_l113_2af19f2002_92._value if not local_t2p_l113_2af19f2002_92._state else local_t2p_l113_2af19f2002_92.get()
                        if value_242 is not None:
                            raise value_242
                        value_243._cell(3).value = value_247
                        value_248 = None
                        try:
                            value_250 = local_t2p_l105_94afa48e74_27
                            if value_250 is None:
                                raise PortableFault(1, None)
                            value_251 = value_250._value if not value_250._state else value_250.get()
                            value_249 = value_251
                        except PortableFault as value_252:
                            value_248 = value_252
                            value_249 = None
                        value_253 = local_t2p_l119_ee62bc8e3f_199
                        if value_248 is not None:
                            raise value_248
                        value_249._cell(4).value = value_253
                        value_254 = None
                        try:
                            value_256 = local_t2p_l105_94afa48e74_27
                            if value_256 is None:
                                raise PortableFault(1, None)
                            value_257 = value_256._value if not value_256._state else value_256.get()
                            value_255 = value_257
                        except PortableFault as value_258:
                            value_254 = value_258
                            value_255 = None
                        value_259 = local_t2p_l107_4e12ac27c8_47
                        if value_259 is None:
                            raise PortableFault(1, None)
                        value_260 = value_259._value if not value_259._state else value_259.get()
                        value_261 = (value_260._fields[4].get() if value_260._addressed & (1 << 4) else value_260._fields[4])
                        if value_254 is not None:
                            raise value_254
                        value_255._cell(5).value = value_261
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_262 = local_t2p_l116_1b5eaeac14_143
                        value_263 = value_262 + 1.0
                        local_t2p_l116_1b5eaeac14_143 = value_263
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_264 = local_t2p_l106_ce297db04e_28
                value_265 = value_264 + 1.0
                local_t2p_l106_ce297db04e_28 = value_265
            except _Continue:
                continue
            except _Break:
                break
        value_266 = local_t2p_l105_94afa48e74_27
        return value_266
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_cascade_ts_cssKeyframe_10966__653c1bb2b8(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_css_cascade_ts_cssKeyframe_10966__653c1bb2b8"
    if not _by_value:
        local_t2p_l120_83e9545801_0 = local_t2p_l120_83e9545801_0._value if not local_t2p_l120_83e9545801_0._state else local_t2p_l120_83e9545801_0.get()
        local_t2p_l121_e79894b9e9_1 = local_t2p_l121_e79894b9e9_1._value if not local_t2p_l121_e79894b9e9_1._state else local_t2p_l121_e79894b9e9_1.get()
        local_t2p_l122_6062ad4e09_2 = local_t2p_l122_6062ad4e09_2._value if not local_t2p_l122_6062ad4e09_2._state else local_t2p_l122_6062ad4e09_2.get()
    try:
        value_4 = local_t2p_l120_83e9545801_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = len(value_7.cells)
        value_9 = int(value_8) & ((1 << 64) - 1)
        value_10 = float(value_9)
        value_11 = value_10 - 1.0
        local_t2p_l123_b768544202_11 = value_11
        while True:
            value_13 = local_t2p_l123_b768544202_11
            value_14 = value_13 >= 0.0
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l120_83e9545801_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l123_b768544202_11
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
                value_26 = local_t2p_l121_e79894b9e9_1
                value_27 = value_25 == value_26
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l120_83e9545801_0
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = local_t2p_l123_b768544202_11
                    value_34 = value_33
                    if math.isnan(value_34):
                        value_34 = 0
                    elif math.isinf(value_34):
                        value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                    else:
                        value_34 = int(value_34)
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    if value_35 < 0 or value_35 >= len(value_32.cells):
                        raise PortableFault(1, None)
                    value_36 = value_32.cells[value_35]
                    value_36 = value_36._value if not value_36._state else value_36.get()
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                    value_39 = local_t2p_l122_6062ad4e09_2
                    value_40 = fn_t2p_rt_css_cascade_ts_cssConditions_4180_f1305076e7(state, value_38, value_39, True)
                    value_28 = value_40
                if value_28:
                    value_41 = local_t2p_l123_b768544202_11
                    return value_41
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_42 = local_t2p_l123_b768544202_11
                value_43 = value_42 - 1.0
                local_t2p_l123_b768544202_11 = value_43
            except _Continue:
                continue
            except _Break:
                break
        value_44 = -(1.0)
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
