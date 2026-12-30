# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_css_data_ts_CssNode_222____d02483c93a(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f646174615f7473_s4373734e6f64655f323232"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(1)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(2)

    @property
    def _slot_parent_e47125968b(self):
        return self._cell(3)

    @property
    def _slot_children_10910087de(self):
        return self._cell(4)

class Type_t2p_rt_css_data_ts_CssData_317____200f4f825d(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f646174615f7473_s437373446174615f333137"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_nodes_45978ecb29(self):
        return self._cell(0)

class Type_t2p_rt_css_data_ts_CssCatalog_360____efa6143935(_RecordFields):
    "Source record: t2p_u7432705f72745f6373735f646174615f7473_s437373436174616c6f675f333630"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_sheets_01c01800d6(self):
        return self._cell(0)

    @property
    def _slot_roots_a4e3c20a32(self):
        return self._cell(1)

_linked_fn_t2p_rt_css_data_ts_cssData_421____71a1657a49 = False
def fn_t2p_rt_css_data_ts_cssData_421____71a1657a49(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, local_t2p_l3_4724bf89c3_3, _by_value=False):
    "Generated function: fn_t2p_rt_css_data_ts_cssData_421____71a1657a49"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
        local_t2p_l3_4724bf89c3_3 = local_t2p_l3_4724bf89c3_3._value if not local_t2p_l3_4724bf89c3_3._state else local_t2p_l3_4724bf89c3_3.get()
    global _linked_fn_t2p_rt_css_data_ts_cssData_421____71a1657a49, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_data_ts_cssData_421____71a1657a49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_data_ts_cssData_421____71a1657a49 = True
    try:
        value_5 = local_t2p_l0_f2d30b3280_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = len(value_6.cells)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = float(value_8)
        value_10 = local_t2p_l1_135d58562b_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_9 != value_14
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l0_f2d30b3280_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = local_t2p_l2_2f5406a576_2
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_21 != value_26
            value_16 = value_27
        value_28 = value_16
        if not value_16:
            value_29 = local_t2p_l0_f2d30b3280_0
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = local_t2p_l3_4724bf89c3_3
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = len(value_35.cells)
            value_37 = int(value_36) & ((1 << 64) - 1)
            value_38 = float(value_37)
            value_39 = value_33 != value_38
            value_28 = value_39
        value_40 = value_28
        if not value_28:
            value_41 = local_t2p_l0_f2d30b3280_0
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = len(value_42.cells)
            value_44 = int(value_43) & ((1 << 64) - 1)
            value_45 = float(value_44)
            value_46 = value_45 == 0.0
            value_40 = value_46
        if value_40:
            value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS data columns differ", True)
        else:
            pass
        value_48 = _Vector([], 0)
        local_t2p_l4_683efe3e44_48 = _Cell(value_48)
        value_50 = local_t2p_l4_683efe3e44_48
        value_51 = value_50
        local_t2p_l5_b0cb50bf84_51 = value_51
        local_t2p_l6_67104717c4_52 = 0.0
        while True:
            value_54 = local_t2p_l6_67104717c4_52
            value_55 = local_t2p_l0_f2d30b3280_0
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = len(value_56.cells)
            value_58 = int(value_57) & ((1 << 64) - 1)
            value_59 = float(value_58)
            value_60 = value_54 < value_59
            value_61 = value_60
            if not value_61:
                break
            try:
                value_62 = local_t2p_l3_4724bf89c3_3
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = local_t2p_l6_67104717c4_52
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
                local_t2p_l7_cf2c831fd4_67 = value_67
                value_69 = local_t2p_l7_cf2c831fd4_67
                if 1.0 == 0.0:
                    value_70 = float('nan')
                else:
                    try:
                        value_70 = math.fmod(value_69, 1.0)
                    except ValueError:
                        value_70 = float('nan')
                value_71 = value_70 != 0.0
                value_72 = value_71
                if not value_71:
                    value_73 = local_t2p_l7_cf2c831fd4_67
                    value_74 = -(1.0)
                    value_75 = value_73 < value_74
                    value_72 = value_75
                value_76 = value_72
                if not value_72:
                    value_77 = local_t2p_l7_cf2c831fd4_67
                    value_78 = local_t2p_l6_67104717c4_52
                    value_79 = value_77 >= value_78
                    value_76 = value_79
                value_80 = value_76
                if not value_76:
                    value_81 = local_t2p_l6_67104717c4_52
                    value_82 = value_81 == 0.0
                    value_83 = local_t2p_l7_cf2c831fd4_67
                    value_84 = -(1.0)
                    value_85 = value_83 == value_84
                    value_86 = value_82 != value_85
                    value_80 = value_86
                if value_80:
                    value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS data parent is outside its original tree", True)
                else:
                    pass
                value_88 = local_t2p_l5_b0cb50bf84_51
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88._value if not value_88._state else value_88.get()
                value_90 = local_t2p_l0_f2d30b3280_0
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90._value if not value_90._state else value_90.get()
                value_92 = local_t2p_l6_67104717c4_52
                value_93 = value_92
                if math.isnan(value_93):
                    value_93 = 0
                elif math.isinf(value_93):
                    value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                else:
                    value_93 = int(value_93)
                value_94 = int(value_93) & ((1 << 64) - 1)
                if value_94 < 0 or value_94 >= len(value_91.cells):
                    raise PortableFault(1, None)
                value_95 = value_91.cells[value_94]
                value_95 = value_95._value if not value_95._state else value_95.get()
                value_96 = local_t2p_l1_135d58562b_1
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96._value if not value_96._state else value_96.get()
                value_98 = local_t2p_l6_67104717c4_52
                value_99 = value_98
                if math.isnan(value_99):
                    value_99 = 0
                elif math.isinf(value_99):
                    value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                else:
                    value_99 = int(value_99)
                value_100 = int(value_99) & ((1 << 64) - 1)
                if value_100 < 0 or value_100 >= len(value_97.cells):
                    raise PortableFault(1, None)
                value_101 = value_97.cells[value_100]
                value_101 = value_101._value if not value_101._state else value_101.get()
                value_102 = local_t2p_l2_2f5406a576_2
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102._value if not value_102._state else value_102.get()
                value_104 = local_t2p_l6_67104717c4_52
                value_105 = value_104
                if math.isnan(value_105):
                    value_105 = 0
                elif math.isinf(value_105):
                    value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                else:
                    value_105 = int(value_105)
                value_106 = int(value_105) & ((1 << 64) - 1)
                if value_106 < 0 or value_106 >= len(value_103.cells):
                    raise PortableFault(1, None)
                value_107 = value_103.cells[value_106]
                value_107 = value_107._value if not value_107._state else value_107.get()
                value_108 = local_t2p_l7_cf2c831fd4_67
                value_109 = _Vector([], 0)
                local_t2p_l8_73d7c64049_109 = _Cell(value_109)
                value_111 = local_t2p_l8_73d7c64049_109
                value_112 = value_111
                value_113 = Type_t2p_rt_css_data_ts_CssNode_222____d02483c93a(value_95, value_101, value_107, value_108, value_112)
                local_t2p_l9_48b1474cb7_113 = _Cell(value_113)
                value_115 = local_t2p_l9_48b1474cb7_113
                value_116 = value_115
                value_117 = value_89.capacity
                try:
                    value_89.cells.append(_Cell(value_116))
                    value_118 = len(value_89.cells)
                    value_89.capacity = value_117 if value_118 <= value_117 else max(value_118, max(1, value_117 * 2))
                    if value_89.capacity != value_117:
                        value_89.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_119 = local_t2p_l7_cf2c831fd4_67
                value_120 = value_119 >= 0.0
                if value_120:
                    value_121 = local_t2p_l5_b0cb50bf84_51
                    if value_121 is None:
                        raise PortableFault(1, None)
                    value_122 = value_121._value if not value_121._state else value_121.get()
                    value_123 = local_t2p_l7_cf2c831fd4_67
                    value_124 = value_123
                    if math.isnan(value_124):
                        value_124 = 0
                    elif math.isinf(value_124):
                        value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                    else:
                        value_124 = int(value_124)
                    value_125 = int(value_124) & ((1 << 64) - 1)
                    if value_125 < 0 or value_125 >= len(value_122.cells):
                        raise PortableFault(1, None)
                    value_126 = value_122.cells[value_125]
                    value_126 = value_126._value if not value_126._state else value_126.get()
                    if value_126 is None:
                        raise PortableFault(1, None)
                    value_127 = value_126._value if not value_126._state else value_126.get()
                    value_128 = (value_127._fields[4].get() if value_127._addressed & (1 << 4) else value_127._fields[4])
                    if value_128 is None:
                        raise PortableFault(1, None)
                    value_129 = value_128._value if not value_128._state else value_128.get()
                    value_130 = local_t2p_l6_67104717c4_52
                    value_131 = value_129.capacity
                    try:
                        value_129.cells.append(_Cell(value_130))
                        value_132 = len(value_129.cells)
                        value_129.capacity = value_131 if value_132 <= value_131 else max(value_132, max(1, value_131 * 2))
                        if value_129.capacity != value_131:
                            value_129.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_133 = local_t2p_l6_67104717c4_52
                value_134 = value_133 + 1.0
                local_t2p_l6_67104717c4_52 = value_134
            except _Continue:
                continue
            except _Break:
                break
        value_135 = local_t2p_l5_b0cb50bf84_51
        value_136 = Type_t2p_rt_css_data_ts_CssData_317____200f4f825d(value_135)
        local_t2p_l10_bfb1783f2d_136 = _Cell(value_136)
        value_138 = local_t2p_l10_bfb1783f2d_136
        value_139 = value_138
        return value_139
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_data_ts_cssCatalog_1025____b272e0f104(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, _by_value=False):
    "Generated function: fn_t2p_rt_css_data_ts_cssCatalog_1025____b272e0f104"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
    try:
        value_3 = local_t2p_l11_3de17e38ad_0
        value_4 = local_t2p_l12_ce5cecb714_1
        value_5 = Type_t2p_rt_css_data_ts_CssCatalog_360____efa6143935(value_3, value_4)
        local_t2p_l13_7c5e0b83ce_5 = _Cell(value_5)
        value_7 = local_t2p_l13_7c5e0b83ce_5
        value_8 = value_7
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169 = False
def fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, _by_value=False):
    "Generated function: fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l15_c11a0aeb31_1 = local_t2p_l15_c11a0aeb31_1._value if not local_t2p_l15_c11a0aeb31_1._state else local_t2p_l15_c11a0aeb31_1.get()
    global _linked_fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169 = True
    try:
        value_3 = local_t2p_l15_c11a0aeb31_1
        value_4 = value_3 < 0.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l15_c11a0aeb31_1
            value_7 = local_t2p_l14_1e0578a88a_0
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
            value_14 = value_6 >= value_13
            value_5 = value_14
        value_15 = value_5
        if not value_5:
            value_16 = local_t2p_l15_c11a0aeb31_1
            if 1.0 == 0.0:
                value_17 = float('nan')
            else:
                try:
                    value_17 = math.fmod(value_16, 1.0)
                except ValueError:
                    value_17 = float('nan')
            value_18 = value_17 != 0.0
            value_15 = value_18
        if value_15:
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS node is outside its original data", True)
        else:
            pass
        value_20 = local_t2p_l14_1e0578a88a_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = local_t2p_l15_c11a0aeb31_1
        value_25 = value_24
        if math.isnan(value_25):
            value_25 = 0
        elif math.isinf(value_25):
            value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
        else:
            value_25 = int(value_25)
        value_26 = int(value_25) & ((1 << 64) - 1)
        if value_26 < 0 or value_26 >= len(value_23.cells):
            raise PortableFault(1, None)
        value_27 = value_23.cells[value_26]
        value_27 = value_27._value if not value_27._state else value_27.get()
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2 = False
def fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l18_8601e4b9fd_2 = local_t2p_l18_8601e4b9fd_2._value if not local_t2p_l18_8601e4b9fd_2._state else local_t2p_l18_8601e4b9fd_2.get()
    global _linked_fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2 = True
    try:
        value_4 = local_t2p_l16_0ee134e0ea_0
        value_5 = local_t2p_l17_abcbcd630c_1
        value_6 = fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_4, value_5, True)
        local_t2p_l19_4c1a73dcb3_6 = value_6
        value_8 = local_t2p_l19_4c1a73dcb3_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        value_11 = value_10 != "object"
        if value_11:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS field requires original object syntax", True)
        else:
            pass
        local_t2p_l20_414de710bd_12 = 0.0
        while True:
            value_14 = local_t2p_l20_414de710bd_12
            value_15 = local_t2p_l19_4c1a73dcb3_6
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[4].get() if value_16._addressed & (1 << 4) else value_16._fields[4])
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_14 < value_21
            value_23 = value_22
            if not value_23:
                break
            try:
                value_24 = local_t2p_l19_4c1a73dcb3_6
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[4].get() if value_25._addressed & (1 << 4) else value_25._fields[4])
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l20_414de710bd_12
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_31 = value_27.cells[value_30]
                value_31 = value_31._value if not value_31._state else value_31.get()
                local_t2p_l21_5df930dc86_31 = value_31
                value_33 = local_t2p_l16_0ee134e0ea_0
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = local_t2p_l21_5df930dc86_31
                value_38 = value_37
                if math.isnan(value_38):
                    value_38 = 0
                elif math.isinf(value_38):
                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                else:
                    value_38 = int(value_38)
                value_39 = int(value_38) & ((1 << 64) - 1)
                if value_39 < 0 or value_39 >= len(value_36.cells):
                    raise PortableFault(1, None)
                value_40 = value_36.cells[value_39]
                value_40 = value_40._value if not value_40._state else value_40.get()
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = (value_41._fields[2].get() if value_41._addressed & (1 << 2) else value_41._fields[2])
                value_43 = local_t2p_l18_8601e4b9fd_2
                value_44 = value_42 == value_43
                if value_44:
                    value_45 = local_t2p_l21_5df930dc86_31
                    return value_45
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_46 = local_t2p_l20_414de710bd_12
                value_47 = value_46 + 1.0
                local_t2p_l20_414de710bd_12 = value_47
            except _Continue:
                continue
            except _Break:
                break
        value_48 = -(1.0)
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35 = False
def fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
    global _linked_fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35 = True
    try:
        value_3 = local_t2p_l22_ac72df1520_0
        value_4 = local_t2p_l23_70c7383ef8_1
        value_5 = fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_3, value_4, True)
        local_t2p_l24_80c640f929_5 = value_5
        value_7 = local_t2p_l24_80c640f929_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = value_9 != "string"
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS text requires an original string", True)
        else:
            pass
        value_12 = local_t2p_l24_80c640f929_5
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
        local_t2p_l27_bbe1d21ecf_2 = local_t2p_l27_bbe1d21ecf_2._value if not local_t2p_l27_bbe1d21ecf_2._state else local_t2p_l27_bbe1d21ecf_2.get()
    try:
        value_4 = local_t2p_l25_e68f9c066f_0
        value_5 = local_t2p_l25_e68f9c066f_0
        value_6 = local_t2p_l26_3953cfda15_1
        value_7 = local_t2p_l27_bbe1d21ecf_2
        value_8 = fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_5, value_6, value_7, True)
        value_9 = fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35(state, value_4, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb = False
def fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, _by_value=False):
    "Generated function: fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
    global _linked_fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb = True
    try:
        value_3 = local_t2p_l28_fa5f01525c_0
        value_4 = local_t2p_l29_4c5d1997b2_1
        value_5 = fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_3, value_4, True)
        local_t2p_l30_f4b3324412_5 = value_5
        value_7 = local_t2p_l30_f4b3324412_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = value_9 != "array"
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS list requires original array syntax", True)
        else:
            pass
        value_12 = local_t2p_l30_f4b3324412_5
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
