# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_event_dispatch_ts_JsBrows_93a1b417d4(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6576656e745f64697370617463685f7473_s4a7342726f777365724576656e7453746174655f323733"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16, field17, field18, field19, field20):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16, field17, field18, field19, field20]
        self._addressed = 0

    @property
    def _slot_submit_75490bd7b9(self):
        return self._cell(0)

    @property
    def _slot_submitter_cb3735e978(self):
        return self._cell(1)

    @property
    def _slot_timeStamp_89c696acea(self):
        return self._cell(2)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(3)

    @property
    def _slot_type_1303c06b0b(self):
        return self._cell(4)

    @property
    def _slot_bubbles_2ea0d25e51(self):
        return self._cell(5)

    @property
    def _slot_cancelable_0352037596(self):
        return self._cell(6)

    @property
    def _slot_composed_5823ce42f8(self):
        return self._cell(7)

    @property
    def _slot_trusted_a9a089195c(self):
        return self._cell(8)

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(9)

    @property
    def _slot_current_97b0560280(self):
        return self._cell(10)

    @property
    def _slot_phase_02195b8e98(self):
        return self._cell(11)

    @property
    def _slot_dispatching_601cd8defc(self):
        return self._cell(12)

    @property
    def _slot_passive_a7f1d7bc21(self):
        return self._cell(13)

    @property
    def _slot_cancelled_8b47045eb7(self):
        return self._cell(14)

    @property
    def _slot_immediate_251ce3daf8(self):
        return self._cell(15)

    @property
    def _slot_stopped_8322e87d24(self):
        return self._cell(16)

    @property
    def _slot_media_721c9525ad(self):
        return self._cell(17)

    @property
    def _slot_matches_a54084383e(self):
        return self._cell(18)

    @property
    def _slot_mediaEvent_e41e2a5d86(self):
        return self._cell(19)

    @property
    def _slot_path_a0af9f865b(self):
        return self._cell(20)

class Type_t2p_rt_browser_event_dispatch_ts_JsBrows_b9f62feffe(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6576656e745f64697370617463685f7473_s4a7342726f777365724c697374656e65725f363932"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_type_1303c06b0b(self):
        return self._cell(0)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(1)

    @property
    def _slot_capture_460ee6aa3a(self):
        return self._cell(2)

    @property
    def _slot_once_200651a8b2(self):
        return self._cell(3)

    @property
    def _slot_passive_a7f1d7bc21(self):
        return self._cell(4)

    @property
    def _slot_removed_e1f79758cc(self):
        return self._cell(5)

class Type_t2p_rt_browser_event_dispatch_ts_JsBrows_5f9a380c56(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6576656e745f64697370617463685f7473_s4a7342726f777365725461726765745f383634"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_swapEvent_db698a9b9c(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_listeners_0353e1fbeb(self):
        return self._cell(2)

    @property
    def _slot_report_845e918313(self):
        return self._cell(3)

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        value_4 = _Vector([], 0)
        local_t2p_l2_2f5406a576_4 = _Cell(value_4)
        value_6 = local_t2p_l2_2f5406a576_4
        value_7 = value_6
        value_8 = local_t2p_l1_135d58562b_1
        def value_9():
            def invoke(argument0):
                return fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea(state, _Cell(argument0))
            def clone():
                return value_9()
            return _Function(fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea), (state, ))
        value_10 = value_9()
        value_11 = Type_t2p_rt_browser_event_dispatch_ts_JsBrows_5f9a380c56(value_10, value_3, value_7, value_8)
        local_t2p_l3_4724bf89c3_11 = _Cell(value_11)
        value_13 = local_t2p_l3_4724bf89c3_11
        value_14 = value_13
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db = False
def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
        local_t2p_l6_67104717c4_2 = local_t2p_l6_67104717c4_2._value if not local_t2p_l6_67104717c4_2._state else local_t2p_l6_67104717c4_2.get()
        local_t2p_l7_cf2c831fd4_3 = local_t2p_l7_cf2c831fd4_3._value if not local_t2p_l7_cf2c831fd4_3._state else local_t2p_l7_cf2c831fd4_3.get()
        local_t2p_l8_73d7c64049_4 = local_t2p_l8_73d7c64049_4._value if not local_t2p_l8_73d7c64049_4._state else local_t2p_l8_73d7c64049_4.get()
        local_t2p_l9_48b1474cb7_5 = local_t2p_l9_48b1474cb7_5._value if not local_t2p_l9_48b1474cb7_5._state else local_t2p_l9_48b1474cb7_5.get()
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db, unit_302496467c1c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db = True
    try:
        value_7 = local_t2p_l4_683efe3e44_0
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_9 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
        value_10 = local_t2p_l5_b0cb50bf84_1
        value_11 = local_t2p_l6_67104717c4_2
        value_12 = local_t2p_l7_cf2c831fd4_3
        value_13 = local_t2p_l8_73d7c64049_4
        value_14 = local_t2p_l9_48b1474cb7_5
        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_17 = _Vector([], 0)
        local_t2p_l10_bfb1783f2d_17 = _Cell(value_17)
        value_19 = local_t2p_l10_bfb1783f2d_17
        value_20 = value_19
        value_21 = Type_t2p_rt_browser_event_dispatch_ts_JsBrows_93a1b417d4(False, value_8, value_9, value_7, value_10, value_11, value_12, value_13, value_14, value_15, value_16, 0.0, False, False, False, False, False, "", False, False, value_20)
        local_t2p_l11_3de17e38ad_21 = _Cell(value_21)
        value_23 = local_t2p_l11_3de17e38ad_21
        value_24 = value_23
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, local_t2p_l16_0ee134e0ea_4, local_t2p_l17_abcbcd630c_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
        local_t2p_l14_1e0578a88a_2 = local_t2p_l14_1e0578a88a_2._value if not local_t2p_l14_1e0578a88a_2._state else local_t2p_l14_1e0578a88a_2.get()
        local_t2p_l15_c11a0aeb31_3 = local_t2p_l15_c11a0aeb31_3._value if not local_t2p_l15_c11a0aeb31_3._state else local_t2p_l15_c11a0aeb31_3.get()
        local_t2p_l16_0ee134e0ea_4 = local_t2p_l16_0ee134e0ea_4._value if not local_t2p_l16_0ee134e0ea_4._state else local_t2p_l16_0ee134e0ea_4.get()
        local_t2p_l17_abcbcd630c_5 = local_t2p_l17_abcbcd630c_5._value if not local_t2p_l17_abcbcd630c_5._state else local_t2p_l17_abcbcd630c_5.get()
    try:
        value_7 = local_t2p_l12_ce5cecb714_0
        value_8 = local_t2p_l13_7c5e0b83ce_1
        value_9 = local_t2p_l14_1e0578a88a_2
        value_10 = local_t2p_l15_c11a0aeb31_3
        value_11 = local_t2p_l16_0ee134e0ea_4
        value_12 = local_t2p_l17_abcbcd630c_5
        value_13 = fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2(state, value_7, value_8, value_9, value_10, value_11, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2 = False
def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
        local_t2p_l19_4c1a73dcb3_1 = local_t2p_l19_4c1a73dcb3_1._value if not local_t2p_l19_4c1a73dcb3_1._state else local_t2p_l19_4c1a73dcb3_1.get()
        local_t2p_l20_414de710bd_2 = local_t2p_l20_414de710bd_2._value if not local_t2p_l20_414de710bd_2._state else local_t2p_l20_414de710bd_2.get()
        local_t2p_l21_5df930dc86_3 = local_t2p_l21_5df930dc86_3._value if not local_t2p_l21_5df930dc86_3._state else local_t2p_l21_5df930dc86_3.get()
        local_t2p_l22_ac72df1520_4 = local_t2p_l22_ac72df1520_4._value if not local_t2p_l22_ac72df1520_4._state else local_t2p_l22_ac72df1520_4.get()
        local_t2p_l23_70c7383ef8_5 = local_t2p_l23_70c7383ef8_5._value if not local_t2p_l23_70c7383ef8_5._state else local_t2p_l23_70c7383ef8_5.get()
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2 = True
    try:
        local_t2p_l24_80c640f929_6 = 0.0
        while True:
            value_8 = local_t2p_l24_80c640f929_6
            value_9 = local_t2p_l18_8601e4b9fd_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = len(value_12.cells)
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = value_8 < value_15
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l18_8601e4b9fd_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l24_80c640f929_6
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
                local_t2p_l25_e68f9c066f_25 = value_25
                value_27 = local_t2p_l25_e68f9c066f_25
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                value_30 = not (value_29)
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l25_e68f9c066f_25
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                    value_35 = local_t2p_l19_4c1a73dcb3_1
                    value_36 = value_34 == value_35
                    value_31 = value_36
                value_37 = value_31
                if value_31:
                    value_38 = local_t2p_l25_e68f9c066f_25
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                    value_41 = local_t2p_l21_5df930dc86_3
                    value_42 = value_40 == value_41
                    value_37 = value_42
                value_43 = value_37
                if value_37:
                    value_44 = local_t2p_l25_e68f9c066f_25
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                    value_47 = local_t2p_l20_414de710bd_2
                    value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_46, value_47, True)
                    value_43 = value_48
                if value_43:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_49 = local_t2p_l24_80c640f929_6
                value_50 = value_49 + 1.0
                local_t2p_l24_80c640f929_6 = value_50
            except _Continue:
                continue
            except _Break:
                break
        value_51 = local_t2p_l18_8601e4b9fd_0
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = local_t2p_l19_4c1a73dcb3_1
        value_56 = local_t2p_l20_414de710bd_2
        value_57 = local_t2p_l21_5df930dc86_3
        value_58 = local_t2p_l22_ac72df1520_4
        value_59 = local_t2p_l23_70c7383ef8_5
        value_60 = Type_t2p_rt_browser_event_dispatch_ts_JsBrows_b9f62feffe(value_55, value_56, value_57, value_58, value_59, False)
        local_t2p_l26_3953cfda15_60 = _Cell(value_60)
        value_62 = local_t2p_l26_3953cfda15_60
        value_63 = value_62
        value_64 = value_54.capacity
        try:
            value_54.cells.append(_Cell(value_63))
            value_65 = len(value_54.cells)
            value_54.capacity = value_64 if value_65 <= value_64 else max(value_65, max(1, value_64 * 2))
            if value_54.capacity != value_64:
                value_54.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3 = False
def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
        local_t2p_l28_fa5f01525c_1 = local_t2p_l28_fa5f01525c_1._value if not local_t2p_l28_fa5f01525c_1._state else local_t2p_l28_fa5f01525c_1.get()
        local_t2p_l29_4c5d1997b2_2 = local_t2p_l29_4c5d1997b2_2._value if not local_t2p_l29_4c5d1997b2_2._state else local_t2p_l29_4c5d1997b2_2.get()
        local_t2p_l30_f4b3324412_3 = local_t2p_l30_f4b3324412_3._value if not local_t2p_l30_f4b3324412_3._state else local_t2p_l30_f4b3324412_3.get()
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3 = True
    try:
        local_t2p_l31_c45a39a612_4 = 0.0
        while True:
            value_6 = local_t2p_l31_c45a39a612_4
            value_7 = local_t2p_l27_bbe1d21ecf_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_6 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l27_bbe1d21ecf_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l31_c45a39a612_4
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
                local_t2p_l32_adacdc6612_23 = value_23
                value_25 = local_t2p_l32_adacdc6612_23
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                value_28 = local_t2p_l28_fa5f01525c_1
                value_29 = value_27 == value_28
                value_30 = value_29
                if value_29:
                    value_31 = local_t2p_l32_adacdc6612_23
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                    value_34 = local_t2p_l30_f4b3324412_3
                    value_35 = value_33 == value_34
                    value_30 = value_35
                value_36 = value_30
                if value_30:
                    value_37 = local_t2p_l32_adacdc6612_23
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                    value_40 = local_t2p_l29_4c5d1997b2_2
                    value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_39, value_40, True)
                    value_36 = value_41
                if value_36:
                    value_42 = None
                    try:
                        value_44 = local_t2p_l32_adacdc6612_23
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44._value if not value_44._state else value_44.get()
                        value_43 = value_45
                    except PortableFault as value_46:
                        value_42 = value_46
                        value_43 = None
                    if value_42 is not None:
                        raise value_42
                    value_43._cell(5).value = True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_47 = local_t2p_l31_c45a39a612_4
                value_48 = value_47 + 1.0
                local_t2p_l31_c45a39a612_4 = value_48
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, local_t2p_l33_2273933e52_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
    try:
        value_2 = local_t2p_l33_2273933e52_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l33_2273933e52_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[13].get() if value_7._addressed & (1 << 13) else value_7._fields[13])
            value_9 = not (value_8)
            value_5 = value_9
        if value_5:
            value_10 = None
            try:
                value_12 = local_t2p_l33_2273933e52_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_11 = value_13
            except PortableFault as value_14:
                value_10 = value_14
                value_11 = None
            if value_10 is not None:
                raise value_10
            value_11._cell(14).value = True
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l34_ff37ecc8ca_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        if value_3 is not None:
            raise value_3
        value_4._cell(16).value = True
        value_8 = local_t2p_l35_b2aa569bbd_1
        if value_8:
            value_9 = None
            try:
                value_11 = local_t2p_l34_ff37ecc8ca_0
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_10 = value_12
            except PortableFault as value_13:
                value_9 = value_13
                value_10 = None
            if value_9 is not None:
                raise value_9
            value_10._cell(15).value = True
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f(state) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055 = False
def fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
        local_t2p_l38_1ba6fabe56_2 = local_t2p_l38_1ba6fabe56_2._value if not local_t2p_l38_1ba6fabe56_2._state else local_t2p_l38_1ba6fabe56_2.get()
        local_t2p_l39_f5e4bdac94_3 = local_t2p_l39_f5e4bdac94_3._value if not local_t2p_l39_f5e4bdac94_3._state else local_t2p_l39_f5e4bdac94_3.get()
        local_t2p_l40_8779ef86a9_4 = local_t2p_l40_8779ef86a9_4._value if not local_t2p_l40_8779ef86a9_4._state else local_t2p_l40_8779ef86a9_4.get()
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055 = True
    try:
        value_6 = _Vector([], 0)
        local_t2p_l41_2e65edf862_6 = _Cell(value_6)
        value_8 = local_t2p_l41_2e65edf862_6
        value_9 = value_8
        local_t2p_l42_cf6373f4d7_9 = value_9
        local_t2p_l43_afdf41e8b9_10 = 0.0
        while True:
            value_12 = local_t2p_l43_afdf41e8b9_10
            value_13 = local_t2p_l36_817f2a98e4_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = len(value_16.cells)
            value_18 = int(value_17) & ((1 << 64) - 1)
            value_19 = float(value_18)
            value_20 = value_12 < value_19
            value_21 = value_20
            if not value_21:
                break
            try:
                value_22 = local_t2p_l36_817f2a98e4_0
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l43_afdf41e8b9_10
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
                local_t2p_l44_98e87f3811_29 = value_29
                value_31 = local_t2p_l44_98e87f3811_29
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                value_34 = local_t2p_l37_91a9f6584d_1
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                value_37 = value_33 == value_36
                value_38 = value_37
                if value_37:
                    value_39 = local_t2p_l39_f5e4bdac94_3
                    value_40 = value_39 == 0.0
                    value_41 = value_40
                    if not value_40:
                        value_42 = local_t2p_l39_f5e4bdac94_3
                        value_43 = value_42 == 1.0
                        value_44 = value_43
                        if value_43:
                            value_45 = local_t2p_l44_98e87f3811_29
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45._value if not value_45._state else value_45.get()
                            value_47 = (value_46._fields[2].get() if value_46._addressed & (1 << 2) else value_46._fields[2])
                            value_44 = value_47
                        value_41 = value_44
                    value_48 = value_41
                    if not value_41:
                        value_49 = local_t2p_l39_f5e4bdac94_3
                        value_50 = value_49 == 2.0
                        value_51 = value_50
                        if value_50:
                            value_52 = local_t2p_l44_98e87f3811_29
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52._value if not value_52._state else value_52.get()
                            value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                            value_55 = not (value_54)
                            value_51 = value_55
                        value_48 = value_51
                    value_38 = value_48
                if value_38:
                    def value_56():
                        nonlocal local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, local_t2p_l43_afdf41e8b9_10
                        value_57 = local_t2p_l42_cf6373f4d7_9
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57._value if not value_57._state else value_57.get()
                        value_59 = local_t2p_l44_98e87f3811_29
                        value_60 = value_58.capacity
                        try:
                            value_58.cells.append(_Cell(value_59))
                            value_61 = len(value_58.cells)
                            value_58.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                            if value_58.capacity != value_60:
                                value_58.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    value_56()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_62 = local_t2p_l43_afdf41e8b9_10
                value_63 = value_62 + 1.0
                local_t2p_l43_afdf41e8b9_10 = value_63
            except _Continue:
                continue
            except _Break:
                break
        value_64 = None
        try:
            value_66 = local_t2p_l37_91a9f6584d_1
            if value_66 is None:
                raise PortableFault(1, None)
            value_67 = value_66._value if not value_66._state else value_66.get()
            value_65 = value_67
        except PortableFault as value_68:
            value_64 = value_68
            value_65 = None
        value_69 = local_t2p_l36_817f2a98e4_0
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
        if value_64 is not None:
            raise value_64
        value_65._cell(10).value = value_71
        value_72 = None
        try:
            value_74 = local_t2p_l37_91a9f6584d_1
            if value_74 is None:
                raise PortableFault(1, None)
            value_75 = value_74._value if not value_74._state else value_74.get()
            value_73 = value_75
        except PortableFault as value_76:
            value_72 = value_76
            value_73 = None
        value_77 = local_t2p_l38_1ba6fabe56_2
        if value_72 is not None:
            raise value_72
        value_73._cell(11).value = value_77
        value_78 = None
        try:
            try:
                local_t2p_l45_43479e4ff3_79 = 0.0
                while True:
                    value_81 = local_t2p_l45_43479e4ff3_79
                    value_82 = local_t2p_l42_cf6373f4d7_9
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82._value if not value_82._state else value_82.get()
                    value_84 = len(value_83.cells)
                    value_85 = int(value_84) & ((1 << 64) - 1)
                    value_86 = float(value_85)
                    value_87 = value_81 < value_86
                    value_88 = value_87
                    if not value_88:
                        break
                    try:
                        def value_89():
                            nonlocal local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, local_t2p_l45_43479e4ff3_79
                            value_90 = local_t2p_l42_cf6373f4d7_9
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90._value if not value_90._state else value_90.get()
                            value_92 = local_t2p_l45_43479e4ff3_79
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
                            local_t2p_l46_1d7e83e9bb_95 = value_95
                            value_97 = local_t2p_l37_91a9f6584d_1
                            if value_97 is None:
                                raise PortableFault(1, None)
                            value_98 = value_97._value if not value_97._state else value_97.get()
                            value_99 = (value_98._fields[15].get() if value_98._addressed & (1 << 15) else value_98._fields[15])
                            if value_99:
                                raise _Break()
                            else:
                                pass
                            value_100 = local_t2p_l46_1d7e83e9bb_95
                            if value_100 is None:
                                raise PortableFault(1, None)
                            value_101 = value_100._value if not value_100._state else value_100.get()
                            value_102 = (value_101._fields[5].get() if value_101._addressed & (1 << 5) else value_101._fields[5])
                            if value_102:
                                raise _Continue()
                            else:
                                pass
                            value_103 = local_t2p_l46_1d7e83e9bb_95
                            if value_103 is None:
                                raise PortableFault(1, None)
                            value_104 = value_103._value if not value_103._state else value_103.get()
                            value_105 = (value_104._fields[3].get() if value_104._addressed & (1 << 3) else value_104._fields[3])
                            if value_105:
                                value_106 = None
                                try:
                                    value_108 = local_t2p_l46_1d7e83e9bb_95
                                    if value_108 is None:
                                        raise PortableFault(1, None)
                                    value_109 = value_108._value if not value_108._state else value_108.get()
                                    value_107 = value_109
                                except PortableFault as value_110:
                                    value_106 = value_110
                                    value_107 = None
                                if value_106 is not None:
                                    raise value_106
                                value_107._cell(5).value = True
                            else:
                                pass
                            value_111 = None
                            try:
                                value_113 = local_t2p_l37_91a9f6584d_1
                                if value_113 is None:
                                    raise PortableFault(1, None)
                                value_114 = value_113._value if not value_113._state else value_113.get()
                                value_112 = value_114
                            except PortableFault as value_115:
                                value_111 = value_115
                                value_112 = None
                            value_116 = local_t2p_l46_1d7e83e9bb_95
                            if value_116 is None:
                                raise PortableFault(1, None)
                            value_117 = value_116._value if not value_116._state else value_116.get()
                            value_118 = (value_117._fields[4].get() if value_117._addressed & (1 << 4) else value_117._fields[4])
                            if value_111 is not None:
                                raise value_111
                            value_112._cell(13).value = value_118
                            value_119 = local_t2p_l36_817f2a98e4_0
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119._value if not value_119._state else value_119.get()
                            value_121 = (value_120._fields[0].get() if value_120._addressed & (1 << 0) else value_120._fields[0])
                            value_122 = local_t2p_l37_91a9f6584d_1
                            if value_122 is None:
                                raise PortableFault(1, None)
                            value_123 = value_122._value if not value_122._state else value_122.get()
                            value_124 = (value_123._fields[3].get() if value_123._addressed & (1 << 3) else value_123._fields[3])
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_125 = value_121.invoke(value_124)
                            local_t2p_l47_e24738c294_125 = value_125
                            value_127 = None
                            try:
                                try:
                                    value_129 = local_t2p_l46_1d7e83e9bb_95
                                    if value_129 is None:
                                        raise PortableFault(1, None)
                                    value_130 = value_129._value if not value_129._state else value_129.get()
                                    value_131 = (value_130._fields[1].get() if value_130._addressed & (1 << 1) else value_130._fields[1])
                                    value_132 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_131, True)
                                    if value_132:
                                        value_133 = local_t2p_l46_1d7e83e9bb_95
                                        if value_133 is None:
                                            raise PortableFault(1, None)
                                        value_134 = value_133._value if not value_133._state else value_133.get()
                                        value_135 = (value_134._fields[1].get() if value_134._addressed & (1 << 1) else value_134._fields[1])
                                        value_136 = local_t2p_l36_817f2a98e4_0
                                        if value_136 is None:
                                            raise PortableFault(1, None)
                                        value_137 = value_136._value if not value_136._state else value_136.get()
                                        value_138 = (value_137._fields[1].get() if value_137._addressed & (1 << 1) else value_137._fields[1])
                                        value_139 = local_t2p_l37_91a9f6584d_1
                                        if value_139 is None:
                                            raise PortableFault(1, None)
                                        value_140 = value_139._value if not value_139._state else value_139.get()
                                        value_141 = (value_140._fields[3].get() if value_140._addressed & (1 << 3) else value_140._fields[3])
                                        value_142 = _Cell(value_141)
                                        value_143 = _Vector([value_142], 1)
                                        local_t2p_l48_6e13c3f6c3_143 = _Cell(value_143)
                                        value_145 = local_t2p_l48_6e13c3f6c3_143
                                        value_146 = value_145
                                        value_147 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_135, value_138, value_146, True)
                                    else:
                                        value_148 = local_t2p_l46_1d7e83e9bb_95
                                        if value_148 is None:
                                            raise PortableFault(1, None)
                                        value_149 = value_148._value if not value_148._state else value_148.get()
                                        value_150 = (value_149._fields[1].get() if value_149._addressed & (1 << 1) else value_149._fields[1])
                                        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_150, "handleEvent", True)
                                        local_t2p_l49_dfa465f779_151 = value_151
                                        value_153 = local_t2p_l49_dfa465f779_151
                                        value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_153, True)
                                        value_155 = not (value_154)
                                        if value_155:
                                            value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: noncallable EventListener.handleEvent needs its original callback diagnostic", True)
                                        else:
                                            pass
                                        value_157 = local_t2p_l49_dfa465f779_151
                                        value_158 = local_t2p_l46_1d7e83e9bb_95
                                        if value_158 is None:
                                            raise PortableFault(1, None)
                                        value_159 = value_158._value if not value_158._state else value_158.get()
                                        value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                                        value_161 = local_t2p_l37_91a9f6584d_1
                                        if value_161 is None:
                                            raise PortableFault(1, None)
                                        value_162 = value_161._value if not value_161._state else value_161.get()
                                        value_163 = (value_162._fields[3].get() if value_162._addressed & (1 << 3) else value_162._fields[3])
                                        value_164 = _Cell(value_163)
                                        value_165 = _Vector([value_164], 1)
                                        local_t2p_l50_a93244f920_165 = _Cell(value_165)
                                        value_167 = local_t2p_l50_a93244f920_165
                                        value_168 = value_167
                                        value_169 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_157, value_160, value_168, True)
                                except _Thrown as value_128:
                                    if value_128.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l51_495981ac44_169 = _Cell(value_128.value)
                                        value_171 = local_t2p_l36_817f2a98e4_0
                                        if value_171 is None:
                                            raise PortableFault(1, None)
                                        value_172 = value_171._value if not value_171._state else value_171.get()
                                        value_173 = (value_172._fields[3].get() if value_172._addressed & (1 << 3) else value_172._fields[3])
                                        value_174 = local_t2p_l51_495981ac44_169._value if not local_t2p_l51_495981ac44_169._state else local_t2p_l51_495981ac44_169.get()
                                        if value_173 is None:
                                            raise PortableFault(1, None)
                                        value_175 = value_173.invoke(value_174)
                                    else:
                                        raise
                            except BaseException as value_128:
                                value_127 = value_128
                            if not isinstance(value_127, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_127):
                                        value_176 = local_t2p_l36_817f2a98e4_0
                                        if value_176 is None:
                                            raise PortableFault(1, None)
                                        value_177 = value_176._value if not value_176._state else value_176.get()
                                        value_178 = (value_177._fields[0].get() if value_177._addressed & (1 << 0) else value_177._fields[0])
                                        value_179 = local_t2p_l47_e24738c294_125
                                        if value_178 is None:
                                            raise PortableFault(1, None)
                                        value_180 = value_178.invoke(value_179)
                                        value_181 = None
                                        try:
                                            value_183 = local_t2p_l37_91a9f6584d_1
                                            if value_183 is None:
                                                raise PortableFault(1, None)
                                            value_184 = value_183._value if not value_183._state else value_183.get()
                                            value_182 = value_184
                                        except PortableFault as value_185:
                                            value_181 = value_185
                                            value_182 = None
                                        if value_181 is not None:
                                            raise value_181
                                        value_182._cell(13).value = False
                                        value_186 = local_t2p_l40_8779ef86a9_4
                                        if value_186 is None:
                                            raise PortableFault(1, None)
                                        value_187 = value_186.invoke()
                                except BaseException as value_128:
                                    value_127 = value_128
                            if value_127 is not None:
                                raise value_127
                        value_89()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_188():
                            nonlocal local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, local_t2p_l45_43479e4ff3_79
                            value_189 = local_t2p_l45_43479e4ff3_79
                            value_190 = value_189 + 1.0
                            local_t2p_l45_43479e4ff3_79 = value_190
                        value_188()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_79:
                raise
        except BaseException as value_79:
            value_78 = value_79
        if not isinstance(value_78, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_78):
                    value_191 = _Vector([], 0)
                    local_t2p_l52_4223434bf1_191 = _Cell(value_191)
                    value_193 = local_t2p_l52_4223434bf1_191
                    value_194 = value_193
                    local_t2p_l53_5fc9cb59f5_194 = value_194
                    local_t2p_l54_0591951947_195 = 0.0
                    while True:
                        value_197 = local_t2p_l54_0591951947_195
                        value_198 = local_t2p_l36_817f2a98e4_0
                        if value_198 is None:
                            raise PortableFault(1, None)
                        value_199 = value_198._value if not value_198._state else value_198.get()
                        value_200 = (value_199._fields[2].get() if value_199._addressed & (1 << 2) else value_199._fields[2])
                        if value_200 is None:
                            raise PortableFault(1, None)
                        value_201 = value_200._value if not value_200._state else value_200.get()
                        value_202 = len(value_201.cells)
                        value_203 = int(value_202) & ((1 << 64) - 1)
                        value_204 = float(value_203)
                        value_205 = value_197 < value_204
                        value_206 = value_205
                        if not value_206:
                            break
                        try:
                            def value_207():
                                nonlocal local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, local_t2p_l54_0591951947_195
                                value_208 = local_t2p_l36_817f2a98e4_0
                                if value_208 is None:
                                    raise PortableFault(1, None)
                                value_209 = value_208._value if not value_208._state else value_208.get()
                                value_210 = (value_209._fields[2].get() if value_209._addressed & (1 << 2) else value_209._fields[2])
                                if value_210 is None:
                                    raise PortableFault(1, None)
                                value_211 = value_210._value if not value_210._state else value_210.get()
                                value_212 = local_t2p_l54_0591951947_195
                                value_213 = value_212
                                if math.isnan(value_213):
                                    value_213 = 0
                                elif math.isinf(value_213):
                                    value_213 = ((1 << 64) - 1) if value_213 > 0 else 0
                                else:
                                    value_213 = int(value_213)
                                value_214 = int(value_213) & ((1 << 64) - 1)
                                if value_214 < 0 or value_214 >= len(value_211.cells):
                                    raise PortableFault(1, None)
                                value_215 = value_211.cells[value_214]
                                value_215 = value_215._value if not value_215._state else value_215.get()
                                if value_215 is None:
                                    raise PortableFault(1, None)
                                value_216 = value_215._value if not value_215._state else value_215.get()
                                value_217 = (value_216._fields[5].get() if value_216._addressed & (1 << 5) else value_216._fields[5])
                                value_218 = not (value_217)
                                if value_218:
                                    value_219 = local_t2p_l53_5fc9cb59f5_194
                                    if value_219 is None:
                                        raise PortableFault(1, None)
                                    value_220 = value_219._value if not value_219._state else value_219.get()
                                    value_221 = local_t2p_l36_817f2a98e4_0
                                    if value_221 is None:
                                        raise PortableFault(1, None)
                                    value_222 = value_221._value if not value_221._state else value_221.get()
                                    value_223 = (value_222._fields[2].get() if value_222._addressed & (1 << 2) else value_222._fields[2])
                                    if value_223 is None:
                                        raise PortableFault(1, None)
                                    value_224 = value_223._value if not value_223._state else value_223.get()
                                    value_225 = local_t2p_l54_0591951947_195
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
                                    value_229 = value_220.capacity
                                    try:
                                        value_220.cells.append(_Cell(value_228))
                                        value_230 = len(value_220.cells)
                                        value_220.capacity = value_229 if value_230 <= value_229 else max(value_230, max(1, value_229 * 2))
                                        if value_220.capacity != value_229:
                                            value_220.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                else:
                                    pass
                            value_207()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            def value_231():
                                nonlocal local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, local_t2p_l54_0591951947_195
                                value_232 = local_t2p_l54_0591951947_195
                                value_233 = value_232 + 1.0
                                local_t2p_l54_0591951947_195 = value_233
                            value_231()
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_234 = None
                    try:
                        value_236 = local_t2p_l36_817f2a98e4_0
                        if value_236 is None:
                            raise PortableFault(1, None)
                        value_237 = value_236._value if not value_236._state else value_236.get()
                        value_235 = value_237
                    except PortableFault as value_238:
                        value_234 = value_238
                        value_235 = None
                    value_239 = local_t2p_l53_5fc9cb59f5_194
                    if value_234 is not None:
                        raise value_234
                    value_235._cell(2).value = value_239
            except BaseException as value_79:
                value_78 = value_79
        if value_78 is not None:
            raise value_78
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_event_dispatch_ts_begin_4_1b574ec8a8(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_begin_4_1b574ec8a8"
    if not _by_value:
        local_t2p_l55_88de113ff7_0 = local_t2p_l55_88de113ff7_0._value if not local_t2p_l55_88de113ff7_0._state else local_t2p_l55_88de113ff7_0.get()
        local_t2p_l56_3eec12e389_1 = local_t2p_l56_3eec12e389_1._value if not local_t2p_l56_3eec12e389_1._state else local_t2p_l56_3eec12e389_1.get()
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l55_88de113ff7_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        value_8 = local_t2p_l56_3eec12e389_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = 0.0
        if math.isnan(value_10):
            value_10 = 0
        elif math.isinf(value_10):
            value_10 = ((1 << 64) - 1) if value_10 > 0 else 0
        else:
            value_10 = int(value_10)
        value_11 = int(value_10) & ((1 << 64) - 1)
        if value_11 < 0 or value_11 >= len(value_9.cells):
            raise PortableFault(1, None)
        value_12 = value_9.cells[value_11]
        value_12 = value_12._value if not value_12._state else value_12.get()
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
        if value_3 is not None:
            raise value_3
        value_4._cell(9).value = value_14
        value_15 = None
        try:
            value_17 = local_t2p_l55_88de113ff7_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_16 = value_18
        except PortableFault as value_19:
            value_15 = value_19
            value_16 = None
        if value_15 is not None:
            raise value_15
        value_16._cell(12).value = True
        value_20 = None
        try:
            value_22 = local_t2p_l55_88de113ff7_0
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_21 = value_23
        except PortableFault as value_24:
            value_20 = value_24
            value_21 = None
        value_25 = _Vector([], 0)
        local_t2p_l57_b6d032597d_25 = _Cell(value_25)
        value_27 = local_t2p_l57_b6d032597d_25
        value_28 = value_27
        if value_20 is not None:
            raise value_20
        value_21._cell(20).value = value_28
        local_t2p_l58_6c79e4146d_28 = 0.0
        while True:
            value_30 = local_t2p_l58_6c79e4146d_28
            value_31 = local_t2p_l56_3eec12e389_1
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = len(value_32.cells)
            value_34 = int(value_33) & ((1 << 64) - 1)
            value_35 = float(value_34)
            value_36 = value_30 < value_35
            value_37 = value_36
            if not value_37:
                break
            try:
                value_38 = local_t2p_l55_88de113ff7_0
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[20].get() if value_39._addressed & (1 << 20) else value_39._fields[20])
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = local_t2p_l56_3eec12e389_1
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = local_t2p_l58_6c79e4146d_28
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
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                value_50 = value_41.capacity
                try:
                    value_41.cells.append(_Cell(value_49))
                    value_51 = len(value_41.cells)
                    value_41.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                    if value_41.capacity != value_50:
                        value_41.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_52 = local_t2p_l58_6c79e4146d_28
                value_53 = value_52 + 1.0
                local_t2p_l58_6c79e4146d_28 = value_53
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12 = False
def fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12(state, local_t2p_l59_1390630493_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12 = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l59_1390630493_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        if value_2 is not None:
            raise value_2
        value_3._cell(12).value = False
        value_7 = None
        try:
            value_9 = local_t2p_l59_1390630493_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        if value_7 is not None:
            raise value_7
        value_8._cell(10).value = value_12
        value_13 = None
        try:
            value_15 = local_t2p_l59_1390630493_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        if value_13 is not None:
            raise value_13
        value_14._cell(11).value = 0.0
        value_18 = None
        try:
            value_20 = local_t2p_l59_1390630493_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_19 = value_21
        except PortableFault as value_22:
            value_18 = value_22
            value_19 = None
        if value_18 is not None:
            raise value_18
        value_19._cell(15).value = False
        value_23 = None
        try:
            value_25 = local_t2p_l59_1390630493_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_24 = value_26
        except PortableFault as value_27:
            value_23 = value_27
            value_24 = None
        if value_23 is not None:
            raise value_23
        value_24._cell(16).value = False
        value_28 = None
        try:
            value_30 = local_t2p_l59_1390630493_0
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_29 = value_31
        except PortableFault as value_32:
            value_28 = value_32
            value_29 = None
        if value_28 is not None:
            raise value_28
        value_29._cell(13).value = False
        value_33 = None
        try:
            value_35 = local_t2p_l59_1390630493_0
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_34 = value_36
        except PortableFault as value_37:
            value_33 = value_37
            value_34 = None
        value_38 = _Vector([], 0)
        local_t2p_l60_9f8a8b22eb_38 = _Cell(value_38)
        value_40 = local_t2p_l60_9f8a8b22eb_38
        value_41 = value_40
        if value_33 is not None:
            raise value_33
        value_34._cell(20).value = value_41
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
        local_t2p_l62_b3013a9588_1 = local_t2p_l62_b3013a9588_1._value if not local_t2p_l62_b3013a9588_1._state else local_t2p_l62_b3013a9588_1.get()
    try:
        value_3 = local_t2p_l62_b3013a9588_1
        value_4 = local_t2p_l61_2f58a2b6a6_0
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l63_db453540ac_6 = _Cell(value_6)
        value_8 = local_t2p_l63_db453540ac_6
        value_9 = value_8
        value_10 = fn_t2p_rt_browser_event_dispatch_ts_begin_4_1b574ec8a8(state, value_3, value_9, True)
        value_11 = None
        try:
            try:
                value_13 = local_t2p_l62_b3013a9588_1
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = (value_14._fields[16].get() if value_14._addressed & (1 << 16) else value_14._fields[16])
                value_16 = not (value_15)
                if value_16:
                    value_17 = local_t2p_l61_2f58a2b6a6_0
                    value_18 = local_t2p_l62_b3013a9588_1
                    def value_19():
                        def invoke():
                            return fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f(state)
                        def clone():
                            return value_19()
                        return _Function(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f), (state, ))
                    value_20 = value_19()
                    value_21 = fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, value_17, value_18, 2.0, 0.0, value_20, True)
                else:
                    pass
            except _Thrown as value_12:
                raise
        except BaseException as value_12:
            value_11 = value_12
        if not isinstance(value_11, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_11):
                    value_22 = local_t2p_l62_b3013a9588_1
                    value_23 = fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12(state, value_22, True)
            except BaseException as value_12:
                value_11 = value_12
        if value_11 is not None:
            raise value_11
        value_24 = local_t2p_l62_b3013a9588_1
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[14].get() if value_25._addressed & (1 << 14) else value_25._fields[14])
        value_27 = not (value_26)
        raise _Return(value_27)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_df473f9670(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_df473f9670"
    if not _by_value:
        local_t2p_l64_adcd6ff785_0 = local_t2p_l64_adcd6ff785_0._value if not local_t2p_l64_adcd6ff785_0._state else local_t2p_l64_adcd6ff785_0.get()
        local_t2p_l65_f9c133897b_1 = local_t2p_l65_f9c133897b_1._value if not local_t2p_l65_f9c133897b_1._state else local_t2p_l65_f9c133897b_1.get()
        local_t2p_l66_5e235f308e_2 = local_t2p_l66_5e235f308e_2._value if not local_t2p_l66_5e235f308e_2._state else local_t2p_l66_5e235f308e_2.get()
    try:
        value_4 = local_t2p_l65_f9c133897b_1
        value_5 = local_t2p_l64_adcd6ff785_0
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_6], 1)
        local_t2p_l67_c324e1f797_7 = _Cell(value_7)
        value_9 = local_t2p_l67_c324e1f797_7
        value_10 = value_9
        value_11 = fn_t2p_rt_browser_event_dispatch_ts_begin_4_1b574ec8a8(state, value_4, value_10, True)
        value_12 = None
        try:
            try:
                value_14 = local_t2p_l65_f9c133897b_1
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[16].get() if value_15._addressed & (1 << 16) else value_15._fields[16])
                value_17 = not (value_16)
                if value_17:
                    value_18 = local_t2p_l64_adcd6ff785_0
                    value_19 = local_t2p_l65_f9c133897b_1
                    value_20 = local_t2p_l66_5e235f308e_2
                    value_21 = fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, value_18, value_19, 2.0, 0.0, value_20, True)
                else:
                    pass
            except _Thrown as value_13:
                raise
        except BaseException as value_13:
            value_12 = value_13
        if not isinstance(value_12, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_12):
                    value_22 = local_t2p_l65_f9c133897b_1
                    value_23 = fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12(state, value_22, True)
            except BaseException as value_13:
                value_12 = value_13
        if value_12 is not None:
            raise value_12
        value_24 = local_t2p_l65_f9c133897b_1
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[14].get() if value_25._addressed & (1 << 14) else value_25._fields[14])
        value_27 = not (value_26)
        raise _Return(value_27)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b = False
def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
        local_t2p_l69_b7c6e616fa_1 = local_t2p_l69_b7c6e616fa_1._value if not local_t2p_l69_b7c6e616fa_1._state else local_t2p_l69_b7c6e616fa_1.get()
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b = True
    try:
        value_3 = local_t2p_l68_7c1e8a52bd_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 == 0.0
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: DOM dispatch requires its original target", True)
            raise _Return(False)
        else:
            pass
        value_10 = local_t2p_l69_b7c6e616fa_1
        value_11 = local_t2p_l68_7c1e8a52bd_0
        value_12 = fn_t2p_rt_browser_event_dispatch_ts_begin_4_1b574ec8a8(state, value_10, value_11, True)
        value_13 = None
        try:
            try:
                value_15 = local_t2p_l68_7c1e8a52bd_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = len(value_16.cells)
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                value_20 = value_19 - 1.0
                local_t2p_l70_df915044d4_20 = value_20
                while True:
                    value_22 = local_t2p_l70_df915044d4_20
                    value_23 = value_22 >= 1.0
                    value_24 = value_23
                    if not value_24:
                        break
                    try:
                        def value_25():
                            nonlocal local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_20
                            value_26 = local_t2p_l69_b7c6e616fa_1
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26._value if not value_26._state else value_26.get()
                            value_28 = (value_27._fields[16].get() if value_27._addressed & (1 << 16) else value_27._fields[16])
                            value_29 = not (value_28)
                            if value_29:
                                value_30 = local_t2p_l68_7c1e8a52bd_0
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30._value if not value_30._state else value_30.get()
                                value_32 = local_t2p_l70_df915044d4_20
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
                                value_36 = local_t2p_l69_b7c6e616fa_1
                                def value_37():
                                    def invoke():
                                        return fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f(state)
                                    def clone():
                                        return value_37()
                                    return _Function(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f), (state, ))
                                value_38 = value_37()
                                value_39 = fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, value_35, value_36, 1.0, 1.0, value_38, True)
                            else:
                                pass
                        value_25()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_40():
                            nonlocal local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_20
                            value_41 = local_t2p_l70_df915044d4_20
                            value_42 = value_41 - 1.0
                            local_t2p_l70_df915044d4_20 = value_42
                        value_40()
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_43 = local_t2p_l69_b7c6e616fa_1
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = (value_44._fields[16].get() if value_44._addressed & (1 << 16) else value_44._fields[16])
                value_46 = not (value_45)
                if value_46:
                    value_47 = local_t2p_l68_7c1e8a52bd_0
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = 0.0
                    if math.isnan(value_49):
                        value_49 = 0
                    elif math.isinf(value_49):
                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                    else:
                        value_49 = int(value_49)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    if value_50 < 0 or value_50 >= len(value_48.cells):
                        raise PortableFault(1, None)
                    value_51 = value_48.cells[value_50]
                    value_51 = value_51._value if not value_51._state else value_51.get()
                    value_52 = local_t2p_l69_b7c6e616fa_1
                    def value_53():
                        def invoke():
                            return fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f(state)
                        def clone():
                            return value_53()
                        return _Function(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f), (state, ))
                    value_54 = value_53()
                    value_55 = fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, value_51, value_52, 2.0, 1.0, value_54, True)
                else:
                    pass
                value_56 = local_t2p_l69_b7c6e616fa_1
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56._value if not value_56._state else value_56.get()
                value_58 = (value_57._fields[16].get() if value_57._addressed & (1 << 16) else value_57._fields[16])
                value_59 = not (value_58)
                if value_59:
                    value_60 = local_t2p_l68_7c1e8a52bd_0
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = 0.0
                    if math.isnan(value_62):
                        value_62 = 0
                    elif math.isinf(value_62):
                        value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                    else:
                        value_62 = int(value_62)
                    value_63 = int(value_62) & ((1 << 64) - 1)
                    if value_63 < 0 or value_63 >= len(value_61.cells):
                        raise PortableFault(1, None)
                    value_64 = value_61.cells[value_63]
                    value_64 = value_64._value if not value_64._state else value_64.get()
                    value_65 = local_t2p_l69_b7c6e616fa_1
                    def value_66():
                        def invoke():
                            return fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f(state)
                        def clone():
                            return value_66()
                        return _Function(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f), (state, ))
                    value_67 = value_66()
                    value_68 = fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, value_64, value_65, 2.0, 2.0, value_67, True)
                else:
                    pass
                value_69 = local_t2p_l69_b7c6e616fa_1
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_71 = (value_70._fields[5].get() if value_70._addressed & (1 << 5) else value_70._fields[5])
                if value_71:
                    local_t2p_l71_410ee583b3_71 = 1.0
                    while True:
                        value_73 = local_t2p_l71_410ee583b3_71
                        value_74 = local_t2p_l68_7c1e8a52bd_0
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74._value if not value_74._state else value_74.get()
                        value_76 = len(value_75.cells)
                        value_77 = int(value_76) & ((1 << 64) - 1)
                        value_78 = float(value_77)
                        value_79 = value_73 < value_78
                        value_80 = value_79
                        if not value_80:
                            break
                        try:
                            def value_81():
                                nonlocal local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l71_410ee583b3_71
                                value_82 = local_t2p_l69_b7c6e616fa_1
                                if value_82 is None:
                                    raise PortableFault(1, None)
                                value_83 = value_82._value if not value_82._state else value_82.get()
                                value_84 = (value_83._fields[16].get() if value_83._addressed & (1 << 16) else value_83._fields[16])
                                value_85 = not (value_84)
                                if value_85:
                                    value_86 = local_t2p_l68_7c1e8a52bd_0
                                    if value_86 is None:
                                        raise PortableFault(1, None)
                                    value_87 = value_86._value if not value_86._state else value_86.get()
                                    value_88 = local_t2p_l71_410ee583b3_71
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
                                    value_92 = local_t2p_l69_b7c6e616fa_1
                                    def value_93():
                                        def invoke():
                                            return fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f(state)
                                        def clone():
                                            return value_93()
                                        return _Function(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f), (state, ))
                                    value_94 = value_93()
                                    value_95 = fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, value_91, value_92, 3.0, 2.0, value_94, True)
                                else:
                                    pass
                            value_81()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            def value_96():
                                nonlocal local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l71_410ee583b3_71
                                value_97 = local_t2p_l71_410ee583b3_71
                                value_98 = value_97 + 1.0
                                local_t2p_l71_410ee583b3_71 = value_98
                            value_96()
                        except _Continue:
                            continue
                        except _Break:
                            break
                else:
                    pass
            except _Thrown as value_14:
                raise
        except BaseException as value_14:
            value_13 = value_14
        if not isinstance(value_13, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_13):
                    value_99 = local_t2p_l69_b7c6e616fa_1
                    value_100 = fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12(state, value_99, True)
            except BaseException as value_14:
                value_13 = value_14
        if value_13 is not None:
            raise value_13
        value_101 = local_t2p_l69_b7c6e616fa_1
        if value_101 is None:
            raise PortableFault(1, None)
        value_102 = value_101._value if not value_101._state else value_101.get()
        value_103 = (value_102._fields[14].get() if value_102._addressed & (1 << 14) else value_102._fields[14])
        value_104 = not (value_103)
        raise _Return(value_104)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_3e1b0d10f2(state, local_t2p_l72_8a8b358134_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_3e1b0d10f2"
    if not _by_value:
        local_t2p_l72_8a8b358134_0 = local_t2p_l72_8a8b358134_0._value if not local_t2p_l72_8a8b358134_0._state else local_t2p_l72_8a8b358134_0.get()
    try:
        local_t2p_l73_0c46b7f83c_1 = 0.0
        while True:
            value_3 = local_t2p_l73_0c46b7f83c_1
            value_4 = local_t2p_l72_8a8b358134_0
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
            value_11 = value_3 < value_10
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l72_8a8b358134_0
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15._value if not value_15._state else value_15.get()
                    value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17._value if not value_17._state else value_17.get()
                    value_19 = local_t2p_l73_0c46b7f83c_1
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
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_14 = value_23
                except PortableFault as value_24:
                    value_13 = value_24
                    value_14 = None
                if value_13 is not None:
                    raise value_13
                value_14._cell(5).value = True
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_25 = local_t2p_l73_0c46b7f83c_1
                value_26 = value_25 + 1.0
                local_t2p_l73_0c46b7f83c_1 = value_26
            except _Continue:
                continue
            except _Break:
                break
        value_27 = None
        try:
            value_29 = local_t2p_l72_8a8b358134_0
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_28 = value_30
        except PortableFault as value_31:
            value_27 = value_31
            value_28 = None
        value_32 = _Vector([], 0)
        local_t2p_l74_dfd2936577_32 = _Cell(value_32)
        value_34 = local_t2p_l74_dfd2936577_32
        value_35 = value_34
        if value_27 is not None:
            raise value_27
        value_28._cell(2).value = value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea = False
def fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea(state, local_t2p_l75_8904cfc5f1_0):
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea = True
    try:
        value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_2
        return None
    except _Return as returned:
        return returned.value
