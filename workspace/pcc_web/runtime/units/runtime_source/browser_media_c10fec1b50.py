# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_media_ts_QueryList_795____9a0820044e(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6d656469615f7473_s51756572794c6973745f373935"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(1)

    @property
    def _slot_query_a8b771920b(self):
        return self._cell(2)

    @property
    def _slot_reported_8e752bb981(self):
        return self._cell(3)

    @property
    def _slot_handler_3128389bb1(self):
        return self._cell(4)

    @property
    def _slot_wrapper_a622b10ddc(self):
        return self._cell(5)

class Type_t2p_rt_browser_media_ts_JsBrowserMedia_9_b5b34cb1fc(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6d656469615f7473_s4a7342726f777365724d656469615f393633"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_dark_e6bb5689be(self):
        return self._cell(1)

    @property
    def _slot_lists_4c14c4a453(self):
        return self._cell(2)

    @property
    def _slot_matchMedia_43950bb143(self):
        return self._cell(3)

def fn_t2p_rt_browser_media_ts_selected_1071____577fac4033(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_media_ts_selected_1071____577fac4033"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        if value_5:
            value_7 = local_t2p_l1_135d58562b_1
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
            value_6 = value_9
        else:
            value_10 = local_t2p_l1_135d58562b_1
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
            value_6 = value_12
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204 = False
def fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    global _linked_fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204 = True
    try:
        local_t2p_l4_683efe3e44_2 = 0.0
        while True:
            value_4 = local_t2p_l4_683efe3e44_2
            value_5 = local_t2p_l2_2f5406a576_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_4 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l2_2f5406a576_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l4_683efe3e44_2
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
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l3_4724bf89c3_1
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_23, value_24, True)
                if value_25:
                    value_26 = local_t2p_l2_2f5406a576_0
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l4_683efe3e44_2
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
                    return value_33
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_34 = local_t2p_l4_683efe3e44_2
                value_35 = value_34 + 1.0
                local_t2p_l4_683efe3e44_2 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_37 = local_t2p_l2_2f5406a576_0
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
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

_linked_fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e = False
def fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
    global _linked_fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e, unit_1b146fe98089, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_media_ts_jsBrowserMedia_1_5467d5190e = True
    try:
        value_3 = local_t2p_l5_b0cb50bf84_0
        value_4 = local_t2p_l6_67104717c4_1
        value_5 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_5 = _Cell(value_5)
        value_7 = local_t2p_l7_cf2c831fd4_5
        value_8 = value_7
        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_10 = Type_t2p_rt_browser_media_ts_JsBrowserMedia_9_b5b34cb1fc(value_3, value_4, value_8, value_9)
        local_t2p_l8_73d7c64049_10 = _Cell(value_10)
        value_12 = local_t2p_l8_73d7c64049_10
        value_13 = value_12
        local_t2p_l9_48b1474cb7_13 = value_13
        value_15 = local_t2p_l5_b0cb50bf84_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
        local_t2p_l10_bfb1783f2d_17 = value_17
        value_19 = local_t2p_l5_b0cb50bf84_0
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
        value_22 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_21, "MediaQueryList", True, True)
        local_t2p_l11_3de17e38ad_22 = value_22
        value_24 = local_t2p_l5_b0cb50bf84_0
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l9_48b1474cb7_13
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l10_bfb1783f2d_17
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l11_3de17e38ad_22
        value_31 = _Cell(value_30)
        def value_32(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                value_35 = capture1._value if not capture1._state else capture1.get()
                value_36 = _Cell(value_35)
                value_37 = capture2._value if not capture2._state else capture2.get()
                value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                value_39 = _Cell(value_38)
                value_40 = capture3._value if not capture3._state else capture3.get()
                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                value_42 = _Cell(value_41)
                return value_32(value_34, value_36, value_39, value_42)
            return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d), (state, capture0, capture1, capture2, capture3,))
        value_43 = value_32(value_25, value_27, value_29, value_31)
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "matchMedia", 1.0, "function matchMedia() { [native code] }", False, True, value_43, True)
        local_t2p_l12_ce5cecb714_44 = value_44
        value_46 = None
        try:
            value_48 = local_t2p_l9_48b1474cb7_13
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_47 = value_49
        except PortableFault as value_50:
            value_46 = value_50
            value_47 = None
        value_51 = local_t2p_l12_ce5cecb714_44
        if value_46 is not None:
            raise value_46
        value_47._cell(3).value = value_51
        value_52 = local_t2p_l9_48b1474cb7_13
        local_t2p_l13_7c5e0b83ce_52 = value_52
        value_54 = local_t2p_l10_bfb1783f2d_17
        value_55 = value_54.tag
        value_56 = value_55 == 7
        if value_56:
            local_t2p_l14_1e0578a88a_56 = 0.0
            while True:
                value_58 = local_t2p_l14_1e0578a88a_56
                value_59 = local_t2p_l10_bfb1783f2d_17
                if value_59.tag != 7:
                    raise PortableFault(1, None)
                value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_62 = (value_61._fields[3].get() if value_61._addressed & (1 << 3) else value_61._fields[3])
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = len(value_63.cells)
                value_65 = int(value_64) & ((1 << 64) - 1)
                value_66 = float(value_65)
                value_67 = value_58 < value_66
                value_68 = value_67
                if not value_68:
                    break
                try:
                    value_69 = local_t2p_l10_bfb1783f2d_17
                    if value_69.tag != 7:
                        raise PortableFault(1, None)
                    value_70 = (value_69._payload[0] if type(value_69._payload) is tuple else value_69._payload[0].get())
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70._value if not value_70._state else value_70.get()
                    value_72 = (value_71._fields[3].get() if value_71._addressed & (1 << 3) else value_71._fields[3])
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72._value if not value_72._state else value_72.get()
                    value_74 = local_t2p_l14_1e0578a88a_56
                    value_75 = value_74
                    if math.isnan(value_75):
                        value_75 = 0
                    elif math.isinf(value_75):
                        value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                    else:
                        value_75 = int(value_75)
                    value_76 = int(value_75) & ((1 << 64) - 1)
                    if value_76 < 0 or value_76 >= len(value_73.cells):
                        raise PortableFault(1, None)
                    value_77 = value_73.cells[value_76]
                    value_77 = value_77._value if not value_77._state else value_77.get()
                    local_t2p_l15_c11a0aeb31_77 = value_77
                    value_79 = local_t2p_l15_c11a0aeb31_77
                    if value_79 is None:
                        raise PortableFault(1, None)
                    value_80 = value_79._value if not value_79._state else value_79.get()
                    value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                    value_82 = value_81.tag
                    value_83 = value_82 == 4
                    value_84 = value_83
                    if value_83:
                        value_85 = local_t2p_l15_c11a0aeb31_77
                        if value_85 is None:
                            raise PortableFault(1, None)
                        value_86 = value_85._value if not value_85._state else value_85.get()
                        value_87 = (value_86._fields[0].get() if value_86._addressed & (1 << 0) else value_86._fields[0])
                        if value_87.tag != 4:
                            raise PortableFault(1, None)
                        value_88 = (value_87._payload[0] if type(value_87._payload) is tuple else value_87._payload[0].get())
                        value_89 = value_88 == "matchMedia"
                        value_84 = value_89
                    if value_84:
                        value_90 = None
                        try:
                            value_92 = local_t2p_l15_c11a0aeb31_77
                            if value_92 is None:
                                raise PortableFault(1, None)
                            value_93 = value_92._value if not value_92._state else value_92.get()
                            value_91 = value_93
                        except PortableFault as value_94:
                            value_90 = value_94
                            value_91 = None
                        value_95 = local_t2p_l12_ce5cecb714_44
                        if value_90 is not None:
                            raise value_90
                        value_91._cell(1).value = value_95
                        value_96 = None
                        try:
                            value_98 = local_t2p_l15_c11a0aeb31_77
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98._value if not value_98._state else value_98.get()
                            value_97 = value_99
                        except PortableFault as value_100:
                            value_96 = value_100
                            value_97 = None
                        if value_96 is not None:
                            raise value_96
                        value_97._cell(8).value = ""
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_101 = local_t2p_l14_1e0578a88a_56
                    value_102 = value_101 + 1.0
                    local_t2p_l14_1e0578a88a_56 = value_102
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_103 = local_t2p_l11_3de17e38ad_22
        value_104 = local_t2p_l13_7c5e0b83ce_52
        value_105 = _Cell(value_104)
        def value_106(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_107 = capture0._value if not capture0._state else capture0.get()
                value_108 = _Cell(value_107)
                return value_106(value_108)
            return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c), (state, capture0,))
        value_109 = value_106(value_105)
        value_110 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_103, "MediaQueryList.prototype", "media", "get", value_109, True)
        value_111 = local_t2p_l11_3de17e38ad_22
        value_112 = local_t2p_l13_7c5e0b83ce_52
        value_113 = _Cell(value_112)
        def value_114(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_115 = capture0._value if not capture0._state else capture0.get()
                value_116 = _Cell(value_115)
                return value_114(value_116)
            return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1), (state, capture0,))
        value_117 = value_114(value_113)
        value_118 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_111, "MediaQueryList.prototype", "matches", "get", value_117, True)
        local_t2p_l16_0ee134e0ea_118 = 0.0
        while True:
            value_120 = local_t2p_l16_0ee134e0ea_118
            value_121 = value_120 < 2.0
            value_122 = value_121
            if not value_122:
                break
            try:
                value_123 = local_t2p_l16_0ee134e0ea_118
                value_124 = value_123 == 0.0
                if value_124:
                    value_125 = "addListener"
                else:
                    value_125 = "removeListener"
                local_t2p_l17_abcbcd630c_125 = value_125
                value_127 = local_t2p_l11_3de17e38ad_22
                value_128 = local_t2p_l17_abcbcd630c_125
                value_129 = local_t2p_l5_b0cb50bf84_0
                value_130 = _Cell(value_129)
                value_131 = local_t2p_l13_7c5e0b83ce_52
                value_132 = _Cell(value_131)
                value_133 = local_t2p_l17_abcbcd630c_125
                value_134 = _Cell(value_133)
                def value_135(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_136 = capture0._value if not capture0._state else capture0.get()
                        value_137 = _Cell(value_136)
                        value_138 = capture1._value if not capture1._state else capture1.get()
                        value_139 = _Cell(value_138)
                        value_140 = capture2._value if not capture2._state else capture2.get()
                        value_141 = _Cell(value_140)
                        return value_135(value_137, value_139, value_141)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4), (state, capture0, capture1, capture2,))
                value_142 = value_135(value_130, value_132, value_134)
                value_143 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_127, "MediaQueryList.prototype", value_128, "value", value_142, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_144 = local_t2p_l16_0ee134e0ea_118
                value_145 = value_144 + 1.0
                local_t2p_l16_0ee134e0ea_118 = value_145
            except _Continue:
                continue
            except _Break:
                break
        value_146 = local_t2p_l11_3de17e38ad_22
        value_147 = local_t2p_l13_7c5e0b83ce_52
        value_148 = _Cell(value_147)
        def value_149(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_150 = capture0._value if not capture0._state else capture0.get()
                value_151 = _Cell(value_150)
                return value_149(value_151)
            return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6), (state, capture0,))
        value_152 = value_149(value_148)
        value_153 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_146, "MediaQueryList.prototype", "onchange", "get", value_152, True)
        value_154 = local_t2p_l11_3de17e38ad_22
        value_155 = local_t2p_l5_b0cb50bf84_0
        value_156 = _Cell(value_155)
        value_157 = local_t2p_l13_7c5e0b83ce_52
        value_158 = _Cell(value_157)
        def value_159(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_160 = capture0._value if not capture0._state else capture0.get()
                value_161 = _Cell(value_160)
                value_162 = capture1._value if not capture1._state else capture1.get()
                value_163 = _Cell(value_162)
                return value_159(value_161, value_163)
            return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56), (state, capture0, capture1,))
        value_164 = value_159(value_156, value_158)
        value_165 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_154, "MediaQueryList.prototype", "onchange", "set", value_164, True)
        value_166 = local_t2p_l5_b0cb50bf84_0
        if value_166 is None:
            raise PortableFault(1, None)
        value_167 = value_166._value if not value_166._state else value_166.get()
        value_168 = (value_167._fields[1].get() if value_167._addressed & (1 << 1) else value_167._fields[1])
        value_169 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_168, "MediaQueryListEvent", True, True)
        local_t2p_l18_8601e4b9fd_169 = value_169
        local_t2p_l19_4c1a73dcb3_170 = 0.0
        while True:
            value_172 = local_t2p_l19_4c1a73dcb3_170
            value_173 = value_172 < 2.0
            value_174 = value_173
            if not value_174:
                break
            try:
                value_175 = local_t2p_l19_4c1a73dcb3_170
                value_176 = value_175 == 0.0
                if value_176:
                    value_177 = "media"
                else:
                    value_177 = "matches"
                local_t2p_l20_414de710bd_177 = value_177
                value_179 = local_t2p_l18_8601e4b9fd_169
                value_180 = local_t2p_l20_414de710bd_177
                value_181 = local_t2p_l5_b0cb50bf84_0
                value_182 = _Cell(value_181)
                value_183 = local_t2p_l20_414de710bd_177
                value_184 = _Cell(value_183)
                def value_185(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_186 = capture0._value if not capture0._state else capture0.get()
                        value_187 = _Cell(value_186)
                        value_188 = capture1._value if not capture1._state else capture1.get()
                        value_189 = _Cell(value_188)
                        return value_185(value_187, value_189)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806), (state, capture0, capture1,))
                value_190 = value_185(value_182, value_184)
                value_191 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_179, "MediaQueryListEvent.prototype", value_180, "get", value_190, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_192 = local_t2p_l19_4c1a73dcb3_170
                value_193 = value_192 + 1.0
                local_t2p_l19_4c1a73dcb3_170 = value_193
            except _Continue:
                continue
            except _Break:
                break
        value_194 = local_t2p_l13_7c5e0b83ce_52
        return value_194
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_media_ts_jsBrowserMediaSe_f31dcc7f03(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_media_ts_jsBrowserMediaSe_f31dcc7f03"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l21_5df930dc86_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        value_8 = local_t2p_l22_ac72df1520_1
        if value_3 is not None:
            raise value_3
        value_4._cell(1).value = value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98 = False
def fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98(state, local_t2p_l23_70c7383ef8_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
    global _linked_fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l24_80c640f929_2 = _Cell(value_2)
        value_4 = local_t2p_l24_80c640f929_2
        value_5 = value_4
        local_t2p_l25_e68f9c066f_5 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l26_3953cfda15_7 = _Cell(value_7)
        value_9 = local_t2p_l26_3953cfda15_7
        value_10 = value_9
        local_t2p_l27_bbe1d21ecf_10 = value_10
        local_t2p_l28_fa5f01525c_11 = 0.0
        while True:
            value_13 = local_t2p_l28_fa5f01525c_11
            value_14 = local_t2p_l23_70c7383ef8_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_13 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l23_70c7383ef8_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l28_fa5f01525c_11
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
                local_t2p_l29_4c5d1997b2_30 = value_30
                value_32 = local_t2p_l23_70c7383ef8_0
                value_33 = local_t2p_l29_4c5d1997b2_30
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                value_36 = fn_t2p_rt_browser_media_ts_selected_1071____577fac4033(state, value_32, value_35, True)
                local_t2p_l30_f4b3324412_36 = value_36
                value_38 = local_t2p_l29_4c5d1997b2_30
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[3].get() if value_39._addressed & (1 << 3) else value_39._fields[3])
                value_41 = local_t2p_l30_f4b3324412_36
                value_42 = value_40 != value_41
                if value_42:
                    value_43 = None
                    try:
                        value_45 = local_t2p_l29_4c5d1997b2_30
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45._value if not value_45._state else value_45.get()
                        value_44 = value_46
                    except PortableFault as value_47:
                        value_43 = value_47
                        value_44 = None
                    value_48 = local_t2p_l30_f4b3324412_36
                    if value_43 is not None:
                        raise value_43
                    value_44._cell(3).value = value_48
                    value_49 = local_t2p_l25_e68f9c066f_5
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = local_t2p_l29_4c5d1997b2_30
                    value_52 = value_50.capacity
                    try:
                        value_50.cells.append(_Cell(value_51))
                        value_53 = len(value_50.cells)
                        value_50.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                        if value_50.capacity != value_52:
                            value_50.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_54 = local_t2p_l27_bbe1d21ecf_10
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54._value if not value_54._state else value_54.get()
                    value_56 = local_t2p_l30_f4b3324412_36
                    value_57 = value_55.capacity
                    try:
                        value_55.cells.append(_Cell(value_56))
                        value_58 = len(value_55.cells)
                        value_55.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
                        if value_55.capacity != value_57:
                            value_55.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_59 = local_t2p_l28_fa5f01525c_11
                value_60 = value_59 + 1.0
                local_t2p_l28_fa5f01525c_11 = value_60
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l31_c45a39a612_60 = 0.0
        while True:
            value_62 = local_t2p_l31_c45a39a612_60
            value_63 = local_t2p_l25_e68f9c066f_5
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = len(value_64.cells)
            value_66 = int(value_65) & ((1 << 64) - 1)
            value_67 = float(value_66)
            value_68 = value_62 < value_67
            value_69 = value_68
            if not value_69:
                break
            try:
                value_70 = local_t2p_l25_e68f9c066f_5
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70._value if not value_70._state else value_70.get()
                value_72 = local_t2p_l31_c45a39a612_60
                value_73 = value_72
                if math.isnan(value_73):
                    value_73 = 0
                elif math.isinf(value_73):
                    value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                else:
                    value_73 = int(value_73)
                value_74 = int(value_73) & ((1 << 64) - 1)
                if value_74 < 0 or value_74 >= len(value_71.cells):
                    raise PortableFault(1, None)
                value_75 = value_71.cells[value_74]
                value_75 = value_75._value if not value_75._state else value_75.get()
                local_t2p_l32_adacdc6612_75 = value_75
                value_77 = local_t2p_l23_70c7383ef8_0
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                value_80 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_79, "MediaQueryListEvent", "change", False, False, False, True, True)
                local_t2p_l33_2273933e52_80 = value_80
                value_82 = None
                try:
                    value_84 = local_t2p_l33_2273933e52_80
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84._value if not value_84._state else value_84.get()
                    value_83 = value_85
                except PortableFault as value_86:
                    value_82 = value_86
                    value_83 = None
                if value_82 is not None:
                    raise value_82
                value_83._cell(19).value = True
                value_87 = None
                try:
                    value_89 = local_t2p_l33_2273933e52_80
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89._value if not value_89._state else value_89.get()
                    value_88 = value_90
                except PortableFault as value_91:
                    value_87 = value_91
                    value_88 = None
                value_92 = local_t2p_l32_adacdc6612_75
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_94 = (value_93._fields[2].get() if value_93._addressed & (1 << 2) else value_93._fields[2])
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94._value if not value_94._state else value_94.get()
                value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
                if value_87 is not None:
                    raise value_87
                value_88._cell(17).value = value_96
                value_97 = None
                try:
                    value_99 = local_t2p_l33_2273933e52_80
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99._value if not value_99._state else value_99.get()
                    value_98 = value_100
                except PortableFault as value_101:
                    value_97 = value_101
                    value_98 = None
                value_102 = local_t2p_l27_bbe1d21ecf_10
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102._value if not value_102._state else value_102.get()
                value_104 = local_t2p_l31_c45a39a612_60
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
                if value_97 is not None:
                    raise value_97
                value_98._cell(18).value = value_107
                value_108 = local_t2p_l23_70c7383ef8_0
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108._value if not value_108._state else value_108.get()
                value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110._value if not value_110._state else value_110.get()
                value_112 = (value_111._fields[6].get() if value_111._addressed & (1 << 6) else value_111._fields[6])
                value_113 = local_t2p_l32_adacdc6612_75
                value_114 = _Cell(value_113)
                value_115 = local_t2p_l33_2273933e52_80
                value_116 = _Cell(value_115)
                def value_117(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16(state, capture0, capture1)
                    def clone():
                        value_118 = capture0._value if not capture0._state else capture0.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture1._value if not capture1._state else capture1.get()
                        value_121 = _Cell(value_120)
                        return value_117(value_119, value_121)
                    return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16), (state, capture0, capture1,))
                value_122 = value_117(value_114, value_116)
                if value_112 is None:
                    raise PortableFault(1, None)
                value_123 = value_112.invoke(value_122)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_124 = local_t2p_l31_c45a39a612_60
                value_125 = value_124 + 1.0
                local_t2p_l31_c45a39a612_60 = value_125
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_media_ts_jsBrowserMediaRe_bdb79ba1fb(state, local_t2p_l34_ff37ecc8ca_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_media_ts_jsBrowserMediaRe_bdb79ba1fb"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l34_ff37ecc8ca_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = _Vector([], 0)
        local_t2p_l35_b2aa569bbd_7 = _Cell(value_7)
        value_9 = local_t2p_l35_b2aa569bbd_7
        value_10 = value_9
        if value_2 is not None:
            raise value_2
        value_3._cell(2).value = value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, local_t2p_l41_2e65edf862_5, local_t2p_l42_cf6373f4d7_6, local_t2p_l43_afdf41e8b9_7, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
        local_t2p_l38_1ba6fabe56_2 = local_t2p_l38_1ba6fabe56_2._value if not local_t2p_l38_1ba6fabe56_2._state else local_t2p_l38_1ba6fabe56_2.get()
        local_t2p_l39_f5e4bdac94_3 = local_t2p_l39_f5e4bdac94_3._value if not local_t2p_l39_f5e4bdac94_3._state else local_t2p_l39_f5e4bdac94_3.get()
        local_t2p_l42_cf6373f4d7_6 = local_t2p_l42_cf6373f4d7_6._value if not local_t2p_l42_cf6373f4d7_6._state else local_t2p_l42_cf6373f4d7_6.get()
        local_t2p_l43_afdf41e8b9_7 = local_t2p_l43_afdf41e8b9_7._value if not local_t2p_l43_afdf41e8b9_7._state else local_t2p_l43_afdf41e8b9_7.get()
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d, unit_6ae9d39a37b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d4a918f8e741, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e0e72d9f50fd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_media_query_31c6721ad2 as unit_e0e72d9f50fd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_17_014240ee4d = True
    try:
        value_9 = local_t2p_l42_cf6373f4d7_6
        value_10 = value_9.tag
        value_11 = value_10 != 0
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l42_cf6373f4d7_6
            value_14 = value_13.tag
            value_15 = value_14 != 1
            value_12 = value_15
        value_16 = value_12
        if value_12:
            value_17 = local_t2p_l42_cf6373f4d7_6
            value_18 = local_t2p_l38_1ba6fabe56_2
            value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_18, True)
            value_20 = not (value_19)
            value_16 = value_20
        if value_16:
            value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_21
        else:
            pass
        value_22 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, "Window", "matchMedia", True)
        local_t2p_l44_98e87f3811_22 = value_22
        value_24 = local_t2p_l43_afdf41e8b9_7
        value_25 = local_t2p_l44_98e87f3811_22
        value_26 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_24, 1.0, value_25, True)
        value_27 = local_t2p_l43_afdf41e8b9_7
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = 0.0
        if math.isnan(value_29):
            value_29 = 0
        elif math.isinf(value_29):
            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
        else:
            value_29 = int(value_29)
        value_30 = int(value_29) & ((1 << 64) - 1)
        if value_30 < 0 or value_30 >= len(value_28.cells):
            raise PortableFault(1, None)
        value_31 = value_28.cells[value_30]
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = local_t2p_l44_98e87f3811_22
        value_33 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_31, value_32, True)
        value_34 = unit_e0e72d9f50fd.fn_t2p_rt_browser_media_query_ts_jsBrowserP_1dcc9998b7(state, value_33, True)
        local_t2p_l45_43479e4ff3_34 = value_34
        value_36 = local_t2p_l39_f5e4bdac94_3
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_36, value_37, True)
        value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_38, True)
        local_t2p_l46_1d7e83e9bb_39 = value_39
        value_41 = local_t2p_l46_1d7e83e9bb_39
        value_42 = value_41.tag
        value_43 = value_42 == 7
        if value_43:
            value_44 = None
            try:
                value_46 = local_t2p_l46_1d7e83e9bb_39
                if value_46.tag != 7:
                    raise PortableFault(1, None)
                value_47 = (value_46._payload[0] if type(value_46._payload) is tuple else value_46._payload[0].get())
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_45 = value_48
            except PortableFault as value_49:
                value_44 = value_49
                value_45 = None
            if value_44 is not None:
                raise value_44
            value_45._cell(10).value = True
        else:
            pass
        value_50 = local_t2p_l36_817f2a98e4_0
        value_51 = local_t2p_l46_1d7e83e9bb_39
        value_52 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_50, value_51, True)
        local_t2p_l47_e24738c294_52 = value_52
        value_54 = local_t2p_l37_91a9f6584d_1
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = (value_55._fields[2].get() if value_55._addressed & (1 << 2) else value_55._fields[2])
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = local_t2p_l46_1d7e83e9bb_39
        value_59 = local_t2p_l47_e24738c294_52
        value_60 = local_t2p_l45_43479e4ff3_34
        value_61 = local_t2p_l37_91a9f6584d_1
        value_62 = local_t2p_l45_43479e4ff3_34
        value_63 = fn_t2p_rt_browser_media_ts_selected_1071____577fac4033(state, value_61, value_62, True)
        value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_66 = Type_t2p_rt_browser_media_ts_QueryList_795____9a0820044e(value_58, value_59, value_60, value_63, value_64, value_65)
        local_t2p_l48_6e13c3f6c3_66 = _Cell(value_66)
        value_68 = local_t2p_l48_6e13c3f6c3_66
        value_69 = value_68
        value_70 = value_57.capacity
        try:
            value_57.cells.append(_Cell(value_69))
            value_71 = len(value_57.cells)
            value_57.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
            if value_57.capacity != value_70:
                value_57.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_72 = local_t2p_l46_1d7e83e9bb_39
        return value_72
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c"
    if not _by_value:
        local_t2p_l49_dfa465f779_0 = local_t2p_l49_dfa465f779_0._value if not local_t2p_l49_dfa465f779_0._state else local_t2p_l49_dfa465f779_0.get()
        local_t2p_l50_a93244f920_1 = local_t2p_l50_a93244f920_1._value if not local_t2p_l50_a93244f920_1._state else local_t2p_l50_a93244f920_1.get()
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_27_f961f7fa3c = True
    try:
        value_4 = local_t2p_l49_dfa465f779_0
        value_5 = local_t2p_l50_a93244f920_1
        value_6 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_28_82c30126e1 = True
    try:
        value_4 = local_t2p_l52_4223434bf1_0
        value_5 = local_t2p_l52_4223434bf1_0
        value_6 = local_t2p_l53_5fc9cb59f5_1
        value_7 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_5, value_6, True)
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
        value_10 = fn_t2p_rt_browser_media_ts_selected_1071____577fac4033(state, value_4, value_9, True)
        value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, local_t2p_l58_6c79e4146d_3, local_t2p_l59_1390630493_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4"
    if not _by_value:
        local_t2p_l55_88de113ff7_0 = local_t2p_l55_88de113ff7_0._value if not local_t2p_l55_88de113ff7_0._state else local_t2p_l55_88de113ff7_0.get()
        local_t2p_l56_3eec12e389_1 = local_t2p_l56_3eec12e389_1._value if not local_t2p_l56_3eec12e389_1._state else local_t2p_l56_3eec12e389_1.get()
        local_t2p_l57_b6d032597d_2 = local_t2p_l57_b6d032597d_2._value if not local_t2p_l57_b6d032597d_2._state else local_t2p_l57_b6d032597d_2.get()
        local_t2p_l58_6c79e4146d_3 = local_t2p_l58_6c79e4146d_3._value if not local_t2p_l58_6c79e4146d_3._state else local_t2p_l58_6c79e4146d_3.get()
        local_t2p_l59_1390630493_4 = local_t2p_l59_1390630493_4._value if not local_t2p_l59_1390630493_4._state else local_t2p_l59_1390630493_4.get()
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4, unit_6ae9d39a37b1, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_31_2c308adeb4 = True
    try:
        value_6 = local_t2p_l56_3eec12e389_1
        value_7 = local_t2p_l58_6c79e4146d_3
        value_8 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_6, value_7, True)
        value_9 = local_t2p_l57_b6d032597d_2
        value_10 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, "MediaQueryList", value_9, True)
        local_t2p_l60_9f8a8b22eb_10 = value_10
        value_12 = local_t2p_l59_1390630493_4
        value_13 = local_t2p_l60_9f8a8b22eb_10
        value_14 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_12, 1.0, value_13, True)
        value_15 = local_t2p_l59_1390630493_4
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = 0.0
        if math.isnan(value_17):
            value_17 = 0
        elif math.isinf(value_17):
            value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
        else:
            value_17 = int(value_17)
        value_18 = int(value_17) & ((1 << 64) - 1)
        if value_18 < 0 or value_18 >= len(value_16.cells):
            raise PortableFault(1, None)
        value_19 = value_16.cells[value_18]
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = value_19.tag
        value_21 = value_20 != 7
        value_22 = value_21
        if value_21:
            value_23 = local_t2p_l59_1390630493_4
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = 0.0
            if math.isnan(value_25):
                value_25 = 0
            elif math.isinf(value_25):
                value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
            else:
                value_25 = int(value_25)
            value_26 = int(value_25) & ((1 << 64) - 1)
            if value_26 < 0 or value_26 >= len(value_24.cells):
                raise PortableFault(1, None)
            value_27 = value_24.cells[value_26]
            value_27 = value_27._value if not value_27._state else value_27.get()
            value_28 = value_27.tag
            value_29 = value_28 != 1
            value_22 = value_29
        value_30 = value_22
        if value_22:
            value_31 = local_t2p_l59_1390630493_4
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = 0.0
            if math.isnan(value_33):
                value_33 = 0
            elif math.isinf(value_33):
                value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
            else:
                value_33 = int(value_33)
            value_34 = int(value_33) & ((1 << 64) - 1)
            if value_34 < 0 or value_34 >= len(value_32.cells):
                raise PortableFault(1, None)
            value_35 = value_32.cells[value_34]
            value_35 = value_35._value if not value_35._state else value_35.get()
            value_36 = value_35.tag
            value_37 = value_36 != 0
            value_30 = value_37
        if value_30:
            value_38 = local_t2p_l60_9f8a8b22eb_10
            value_39 = value_38 + "parameter 1 is not of type 'Object'."
            value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_39, True)
            return value_40
        else:
            pass
        value_41 = local_t2p_l55_88de113ff7_0
        value_42 = local_t2p_l58_6c79e4146d_3
        value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "change", True)
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l59_1390630493_4
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = 0.0
        if math.isnan(value_47):
            value_47 = 0
        elif math.isinf(value_47):
            value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
        else:
            value_47 = int(value_47)
        value_48 = int(value_47) & ((1 << 64) - 1)
        if value_48 < 0 or value_48 >= len(value_46.cells):
            raise PortableFault(1, None)
        value_49 = value_46.cells[value_48]
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_44, value_50], 2)
        local_t2p_l61_2f58a2b6a6_51 = _Cell(value_51)
        value_53 = local_t2p_l61_2f58a2b6a6_51
        value_54 = value_53
        value_55 = local_t2p_l57_b6d032597d_2
        value_56 = value_55 == "addListener"
        if value_56:
            value_57 = "addEventListener"
        else:
            value_57 = "removeEventListener"
        value_58 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac(state, value_41, value_42, value_54, value_57, True)
        return value_58
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_36_f06b5e51e6"
    if not _by_value:
        local_t2p_l62_b3013a9588_0 = local_t2p_l62_b3013a9588_0._value if not local_t2p_l62_b3013a9588_0._state else local_t2p_l62_b3013a9588_0.get()
        local_t2p_l63_db453540ac_1 = local_t2p_l63_db453540ac_1._value if not local_t2p_l63_db453540ac_1._state else local_t2p_l63_db453540ac_1.get()
    try:
        value_4 = local_t2p_l62_b3013a9588_0
        value_5 = local_t2p_l63_db453540ac_1
        value_6 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4, local_t2p_l70_df915044d4_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
        local_t2p_l70_df915044d4_5 = local_t2p_l70_df915044d4_5._value if not local_t2p_l70_df915044d4_5._state else local_t2p_l70_df915044d4_5.get()
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b, unit_6ae9d39a37b1, unit_b33da46ed721, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b = True
    try:
        value_7 = local_t2p_l66_5e235f308e_1
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
        value_10 = local_t2p_l66_5e235f308e_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = local_t2p_l70_df915044d4_5
        value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_9, value_12, value_13, True)
        local_t2p_l71_410ee583b3_14 = value_14
        value_16 = local_t2p_l71_410ee583b3_14
        value_17 = value_16.tag
        value_18 = value_17 == 2
        value_19 = value_18
        if value_18:
            value_20 = local_t2p_l71_410ee583b3_14
            if value_20.tag != 2:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = not (value_21)
            value_19 = value_22
        if value_19:
            value_23 = local_t2p_l65_f9c133897b_0
            value_24 = local_t2p_l70_df915044d4_5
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
            if value_27 < 0 or value_27 >= len(value_25.cells):
                raise PortableFault(1, None)
            value_28 = value_25.cells[value_27]
            value_28 = value_28._value if not value_28._state else value_28.get()
            value_29 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_23, value_28, True)
            value_30 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_29, True)
        else:
            pass
        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56"
    if not _by_value:
        local_t2p_l72_8a8b358134_0 = local_t2p_l72_8a8b358134_0._value if not local_t2p_l72_8a8b358134_0._state else local_t2p_l72_8a8b358134_0.get()
        local_t2p_l73_0c46b7f83c_1 = local_t2p_l73_0c46b7f83c_1._value if not local_t2p_l73_0c46b7f83c_1._state else local_t2p_l73_0c46b7f83c_1.get()
        local_t2p_l74_dfd2936577_2 = local_t2p_l74_dfd2936577_2._value if not local_t2p_l74_dfd2936577_2._state else local_t2p_l74_dfd2936577_2.get()
        local_t2p_l75_8904cfc5f1_3 = local_t2p_l75_8904cfc5f1_3._value if not local_t2p_l75_8904cfc5f1_3._state else local_t2p_l75_8904cfc5f1_3.get()
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_b33da46ed721, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_37_80b5405c56 = True
    try:
        value_5 = local_t2p_l73_0c46b7f83c_1
        value_6 = local_t2p_l74_dfd2936577_2
        value_7 = fn_t2p_rt_browser_media_ts_state_1187____a41e6d0204(state, value_5, value_6, True)
        local_t2p_l76_7abea40ec6_7 = value_7
        value_9 = local_t2p_l75_8904cfc5f1_3
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 0.0, True)
        local_t2p_l77_93acd82ba8_10 = value_10
        value_12 = local_t2p_l77_93acd82ba8_10
        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_12, True)
        value_14 = not (value_13)
        if value_14:
            value_15 = None
            try:
                value_17 = local_t2p_l76_7abea40ec6_7
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_16 = value_18
            except PortableFault as value_19:
                value_15 = value_19
                value_16 = None
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            if value_15 is not None:
                raise value_15
            value_16._cell(4).value = value_20
            value_21 = local_t2p_l76_7abea40ec6_7
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[5].get() if value_22._addressed & (1 << 5) else value_22._fields[5])
            value_24 = value_23.tag
            value_25 = value_24 != 0
            if value_25:
                value_26 = local_t2p_l76_7abea40ec6_7
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                value_29 = local_t2p_l76_7abea40ec6_7
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[5].get() if value_30._addressed & (1 << 5) else value_30._fields[5])
                value_32 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_28, "change", value_31, False, True)
            else:
                pass
            value_33 = None
            try:
                value_35 = local_t2p_l76_7abea40ec6_7
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_34 = value_36
            except PortableFault as value_37:
                value_33 = value_37
                value_34 = None
            value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            if value_33 is not None:
                raise value_33
            value_34._cell(5).value = value_38
            value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_39
        else:
            pass
        value_40 = None
        try:
            value_42 = local_t2p_l76_7abea40ec6_7
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_41 = value_43
        except PortableFault as value_44:
            value_40 = value_44
            value_41 = None
        value_45 = local_t2p_l77_93acd82ba8_10
        if value_40 is not None:
            raise value_40
        value_41._cell(4).value = value_45
        value_46 = local_t2p_l76_7abea40ec6_7
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[5].get() if value_47._addressed & (1 << 5) else value_47._fields[5])
        value_49 = value_48.tag
        value_50 = value_49 == 0
        if value_50:
            value_51 = None
            try:
                value_53 = local_t2p_l76_7abea40ec6_7
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_52 = value_54
            except PortableFault as value_55:
                value_51 = value_55
                value_52 = None
            value_56 = local_t2p_l72_8a8b358134_0
            value_57 = _Cell(value_56)
            value_58 = local_t2p_l76_7abea40ec6_7
            value_59 = _Cell(value_58)
            def value_60(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_61 = capture0._value if not capture0._state else capture0.get()
                    value_62 = _Cell(value_61)
                    value_63 = capture1._value if not capture1._state else capture1.get()
                    value_64 = _Cell(value_63)
                    return value_60(value_62, value_64)
                return _Function(fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b, invoke, clone, state._function_code(fn_t2p_rt_browser_media_ts_t2p_static_fn_42_45281a008b), (state, capture0, capture1,))
            value_65 = value_60(value_57, value_59)
            value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "function () { [native code] }", False, True, value_65, True)
            if value_51 is not None:
                raise value_51
            value_52._cell(5).value = value_66
            value_67 = local_t2p_l76_7abea40ec6_7
            if value_67 is None:
                raise PortableFault(1, None)
            value_68 = value_67._value if not value_67._state else value_67.get()
            value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
            value_70 = local_t2p_l76_7abea40ec6_7
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = (value_71._fields[5].get() if value_71._addressed & (1 << 5) else value_71._fields[5])
            value_73 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_69, "change", value_72, False, False, False, True)
        else:
            pass
        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_74
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806"
    if not _by_value:
        local_t2p_l78_74f2c69a00_0 = local_t2p_l78_74f2c69a00_0._value if not local_t2p_l78_74f2c69a00_0._state else local_t2p_l78_74f2c69a00_0.get()
        local_t2p_l79_e582939d8a_1 = local_t2p_l79_e582939d8a_1._value if not local_t2p_l79_e582939d8a_1._state else local_t2p_l79_e582939d8a_1.get()
        local_t2p_l80_57d75c6e32_2 = local_t2p_l80_57d75c6e32_2._value if not local_t2p_l80_57d75c6e32_2._state else local_t2p_l80_57d75c6e32_2.get()
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806, unit_6ae9d39a37b1, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_47_6b0af37806 = True
    try:
        value_5 = local_t2p_l78_74f2c69a00_0
        value_6 = local_t2p_l80_57d75c6e32_2
        value_7 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_6, True)
        local_t2p_l82_620cd159b2_7 = value_7
        value_9 = local_t2p_l82_620cd159b2_7
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[19].get() if value_10._addressed & (1 << 19) else value_10._fields[19])
        value_12 = not (value_11)
        if value_12:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l79_e582939d8a_1
        value_15 = value_14 == "media"
        if value_15:
            value_17 = local_t2p_l82_620cd159b2_7
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[17].get() if value_18._addressed & (1 << 17) else value_18._fields[17])
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_19, True)
            value_16 = value_20
        else:
            value_21 = local_t2p_l82_620cd159b2_7
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[18].get() if value_22._addressed & (1 << 18) else value_22._fields[18])
            value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_23, True)
            value_16 = value_24
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16 = False
def fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
        local_t2p_l84_b80febd6a6_1 = local_t2p_l84_b80febd6a6_1._value if not local_t2p_l84_b80febd6a6_1._state else local_t2p_l84_b80febd6a6_1.get()
    global _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16, unit_b33da46ed721, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_media_ts_t2p_static_fn_58_c2a1a15a16 = True
    try:
        value_3 = local_t2p_l83_8862fa430a_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        value_6 = local_t2p_l84_b80febd6a6_1
        value_7 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_5, value_6, True)
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value
