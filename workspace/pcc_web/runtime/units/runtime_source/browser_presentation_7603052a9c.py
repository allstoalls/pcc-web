# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_presentation_ts_RuleText__212dffaf8d(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726573656e746174696f6e5f7473_s52756c65546578745f34343138"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_weight_0844df8fee(self):
        return self._cell(0)

    @property
    def _slot_json_02bd175f32(self):
        return self._cell(1)

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(2)

    @property
    def _slot_conditionsKnown_4d06e87c8f(self):
        return self._cell(3)

    @property
    def _slot_enabled_fb9cf75606(self):
        return self._cell(4)

    @property
    def _slot_specificities_bfa22cc7a8(self):
        return self._cell(5)

class Type_t2p_rt_browser_presentation_ts_SheetFram_4f8dd889e4(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726573656e746174696f6e5f7473_s53686565744672616d655f34353438"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_program_1310ca2c89(self):
        return self._cell(0)

    @property
    def _slot_dark_e6bb5689be(self):
        return self._cell(1)

    @property
    def _slot_reduced_c454a45591(self):
        return self._cell(2)

    @property
    def _slot_rules_6c621d1a05(self):
        return self._cell(3)

class Type_t2p_rt_browser_presentation_ts_NodeFrame_1ab8ecfa68(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f70726573656e746174696f6e5f7473_s4e6f64654672616d655f34373932"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_revision_2b214ddf33(self):
        return self._cell(0)

    @property
    def _slot_reads_3566cf23ec(self):
        return self._cell(1)

    @property
    def _slot_json_02bd175f32(self):
        return self._cell(2)

    @property
    def _slot_parent_e47125968b(self):
        return self._cell(3)

    @property
    def _slot_children_10910087de(self):
        return self._cell(4)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(5)

_linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_04550b03dc = False
def fn_t2p_rt_browser_presentation_ts_jsBrowser_04550b03dc(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_04550b03dc"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_04550b03dc, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_04550b03dc:
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_04550b03dc = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
        local_t2p_l1_135d58562b_4 = value_4
        value_6 = local_t2p_l1_135d58562b_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
        value_9 = not (value_8)
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l1_135d58562b_4
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
            value_14 = not (value_13)
            value_10 = value_14
        value_15 = value_10
        if not value_10:
            value_16 = local_t2p_l1_135d58562b_4
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
            value_19 = value_18 < 0.0
            value_15 = value_19
        if value_15:
            return ""
        else:
            pass
        value_20 = local_t2p_l0_f2d30b3280_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
        value_23 = local_t2p_l1_135d58562b_4
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
        value_26 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8(state, value_22, value_25, True)
        local_t2p_l2_2f5406a576_26 = value_26
        value_28 = local_t2p_l2_2f5406a576_26
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = len(value_29.cells)
        value_31 = int(value_30) & ((1 << 64) - 1)
        value_32 = float(value_31)
        value_33 = value_32 != 2.0
        if value_33:
            return ""
        else:
            pass
        value_34 = local_t2p_l1_135d58562b_4
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
        local_t2p_l3_4724bf89c3_36 = value_36
        value_38 = local_t2p_l3_4724bf89c3_36
        value_39 = value_38 == 0.0
        if value_39:
            value_40 = "0"
        else:
            value_41 = local_t2p_l3_4724bf89c3_36
            value_42 = _t2p_float_text(value_41, 64, "Decimal")
            value_40 = value_42
        value_43 = value_40
        value_44 = ",\"caret\":{\"host\":" + value_43
        value_45 = value_44 + ",\"node\":"
        value_46 = local_t2p_l2_2f5406a576_26
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = 0.0
        if math.isnan(value_48):
            value_48 = 0
        elif math.isinf(value_48):
            value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
        else:
            value_48 = int(value_48)
        value_49 = int(value_48) & ((1 << 64) - 1)
        if value_49 < 0 or value_49 >= len(value_47.cells):
            raise PortableFault(1, None)
        value_50 = value_47.cells[value_49]
        value_50 = value_50._value if not value_50._state else value_50.get()
        local_t2p_l4_683efe3e44_50 = value_50
        value_52 = local_t2p_l4_683efe3e44_50
        value_53 = value_52 == 0.0
        if value_53:
            value_54 = "0"
        else:
            value_55 = local_t2p_l4_683efe3e44_50
            value_56 = _t2p_float_text(value_55, 64, "Decimal")
            value_54 = value_56
        value_57 = value_54
        value_58 = value_45 + value_57
        value_59 = value_58 + ",\"offset\":"
        value_60 = local_t2p_l2_2f5406a576_26
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = 1.0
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
        local_t2p_l5_b0cb50bf84_64 = value_64
        value_66 = local_t2p_l5_b0cb50bf84_64
        value_67 = value_66 == 0.0
        if value_67:
            value_68 = "0"
        else:
            value_69 = local_t2p_l5_b0cb50bf84_64
            value_70 = _t2p_float_text(value_69, 64, "Decimal")
            value_68 = value_70
        value_71 = value_68
        value_72 = value_59 + value_71
        value_73 = value_72 + ",\"active\":"
        value_74 = local_t2p_l1_135d58562b_4
        if value_74 is None:
            raise PortableFault(1, None)
        value_75 = value_74._value if not value_74._state else value_74.get()
        value_76 = (value_75._fields[2].get() if value_75._addressed & (1 << 2) else value_75._fields[2])
        if value_76:
            value_77 = "true"
        else:
            value_77 = "false"
        value_78 = value_73 + value_77
        value_79 = value_78 + "}"
        return value_79
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_active_16_cd099500f8 = False
def fn_t2p_rt_browser_presentation_ts_active_16_cd099500f8(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_active_16_cd099500f8"
    global _linked_fn_t2p_rt_browser_presentation_ts_active_16_cd099500f8, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_presentation_ts_active_16_cd099500f8:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_presentation_ts_active_16_cd099500f8 = True
    try:
        value_1 = state.global_t2p_rt_browser_presentation_ts_checked_1_50ac28836d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = not (value_1)
        if value_2:
            state.global_t2p_rt_browser_presentation_ts_checked_1_50ac28836d.value = True
            value_3 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, "TAGC_PRESENTATION", True)
            local_t2p_l6_67104717c4_3 = value_3
            value_5 = local_t2p_l6_67104717c4_3
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
            value_8 = value_7
            if value_7:
                value_9 = local_t2p_l6_67104717c4_3
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9._value if not value_9._state else value_9.get()
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                value_12 = value_11 == "1"
                value_8 = value_12
            state.global_t2p_rt_browser_presentation_ts_enabled_1_2c4dd621d8.value = value_8
        else:
            pass
        value_13 = state.global_t2p_rt_browser_presentation_ts_enabled_1_2c4dd621d8
        value_13 = value_13._value if not value_13._state else value_13.get()
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_a2feca32d4 = False
def fn_t2p_rt_browser_presentation_ts_jsBrowser_a2feca32d4(state, local_t2p_l7_cf2c831fd4_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_a2feca32d4"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
    global _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_a2feca32d4, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_a2feca32d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_a2feca32d4 = True
    try:
        value_2 = fn_t2p_rt_browser_presentation_ts_active_16_cd099500f8(state)
        value_3 = not (value_2)
        if value_3:
            return None
        else:
            pass
        value_4 = local_t2p_l7_cf2c831fd4_0
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "width", True)
        local_t2p_l8_73d7c64049_5 = value_5
        value_7 = local_t2p_l7_cf2c831fd4_0
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "height", True)
        local_t2p_l9_48b1474cb7_8 = value_8
        value_10 = local_t2p_l7_cf2c831fd4_0
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "title", True)
        local_t2p_l10_bfb1783f2d_11 = value_11
        value_13 = local_t2p_l8_73d7c64049_5
        value_14 = value_13.tag
        value_15 = value_14 == 3
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l9_48b1474cb7_8
            value_18 = value_17.tag
            value_19 = value_18 == 3
            value_16 = value_19
        value_20 = value_16
        if value_16:
            value_21 = local_t2p_l8_73d7c64049_5
            if value_21.tag != 3:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            value_23 = value_22 > 0.0
            value_20 = value_23
        value_24 = value_20
        if value_20:
            value_25 = local_t2p_l9_48b1474cb7_8
            if value_25.tag != 3:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            value_27 = value_26 > 0.0
            value_24 = value_27
        if value_24:
            value_28 = local_t2p_l8_73d7c64049_5
            if value_28.tag != 3:
                raise PortableFault(1, None)
            value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
            state.global_t2p_rt_browser_presentation_ts_windowWid_822c88feae.value = value_29
            value_30 = local_t2p_l9_48b1474cb7_8
            if value_30.tag != 3:
                raise PortableFault(1, None)
            value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
            state.global_t2p_rt_browser_presentation_ts_windowHei_d6cff5197f.value = value_31
        else:
            pass
        value_32 = local_t2p_l10_bfb1783f2d_11
        value_33 = value_32.tag
        value_34 = value_33 == 4
        if value_34:
            value_35 = local_t2p_l10_bfb1783f2d_11
            if value_35.tag != 4:
                raise PortableFault(1, None)
            value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
            state.global_t2p_rt_browser_presentation_ts_title_161_e9cefcc0eb.value = value_36
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_text_2107_bafe521455 = False
def fn_t2p_rt_browser_presentation_ts_text_2107_bafe521455(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_text_2107_bafe521455"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
    global _linked_fn_t2p_rt_browser_presentation_ts_text_2107_bafe521455, unit_0e067794d24b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_presentation_ts_text_2107_bafe521455:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_presentation_ts_text_2107_bafe521455 = True
    try:
        value_3 = local_t2p_l11_3de17e38ad_0
        value_4 = local_t2p_l12_ce5cecb714_1
        value_5 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_3, value_4, "type", True)
        local_t2p_l13_7c5e0b83ce_5 = value_5
        value_7 = local_t2p_l13_7c5e0b83ce_5
        value_8 = value_7 == "Raw"
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l13_7c5e0b83ce_5
            value_11 = value_10 == "Number"
            value_9 = value_11
        if value_9:
            value_12 = local_t2p_l11_3de17e38ad_0
            value_13 = local_t2p_l12_ce5cecb714_1
            value_14 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_12, value_13, "value", True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l13_7c5e0b83ce_5
        value_16 = value_15 == "Identifier"
        if value_16:
            value_17 = local_t2p_l11_3de17e38ad_0
            value_18 = local_t2p_l12_ce5cecb714_1
            value_19 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_17, value_18, "name", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l13_7c5e0b83ce_5
        value_21 = value_20 == "Dimension"
        if value_21:
            value_22 = local_t2p_l11_3de17e38ad_0
            value_23 = local_t2p_l12_ce5cecb714_1
            value_24 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_22, value_23, "value", True)
            value_25 = local_t2p_l11_3de17e38ad_0
            value_26 = local_t2p_l12_ce5cecb714_1
            value_27 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_25, value_26, "unit", True)
            value_28 = value_24 + value_27
            return value_28
        else:
            pass
        value_29 = local_t2p_l13_7c5e0b83ce_5
        value_30 = value_29 == "Percentage"
        if value_30:
            value_31 = local_t2p_l11_3de17e38ad_0
            value_32 = local_t2p_l12_ce5cecb714_1
            value_33 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_31, value_32, "value", True)
            value_34 = value_33 + "%"
            return value_34
        else:
            pass
        value_35 = local_t2p_l13_7c5e0b83ce_5
        value_36 = value_35 == "Hash"
        if value_36:
            value_37 = local_t2p_l11_3de17e38ad_0
            value_38 = local_t2p_l12_ce5cecb714_1
            value_39 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_37, value_38, "value", True)
            value_40 = "#" + value_39
            return value_40
        else:
            pass
        value_41 = local_t2p_l13_7c5e0b83ce_5
        value_42 = value_41 == "Operator"
        if value_42:
            value_43 = local_t2p_l11_3de17e38ad_0
            value_44 = local_t2p_l12_ce5cecb714_1
            value_45 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_43, value_44, "value", True)
            return value_45
        else:
            pass
        value_46 = local_t2p_l13_7c5e0b83ce_5
        value_47 = value_46 == "String"
        if value_47:
            value_48 = local_t2p_l11_3de17e38ad_0
            value_49 = local_t2p_l12_ce5cecb714_1
            value_50 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_48, value_49, "value", True)
            value_51 = "\"" + value_50
            value_52 = value_51 + "\""
            return value_52
        else:
            pass
        value_53 = local_t2p_l13_7c5e0b83ce_5
        value_54 = value_53 == "Url"
        if value_54:
            value_55 = local_t2p_l11_3de17e38ad_0
            value_56 = local_t2p_l12_ce5cecb714_1
            value_57 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_55, value_56, "value", True)
            value_58 = "url(\"" + value_57
            value_59 = value_58 + "\")"
            return value_59
        else:
            pass
        value_60 = local_t2p_l13_7c5e0b83ce_5
        value_61 = value_60 == "Value"
        value_62 = value_61
        if not value_61:
            value_63 = local_t2p_l13_7c5e0b83ce_5
            value_64 = value_63 == "Function"
            value_62 = value_64
        value_65 = value_62
        if not value_62:
            value_66 = local_t2p_l13_7c5e0b83ce_5
            value_67 = value_66 == "Parentheses"
            value_65 = value_67
        if value_65:
            value_68 = local_t2p_l11_3de17e38ad_0
            value_69 = local_t2p_l11_3de17e38ad_0
            value_70 = local_t2p_l12_ce5cecb714_1
            value_71 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_69, value_70, "children", True)
            value_72 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_68, value_71, True)
            local_t2p_l14_1e0578a88a_72 = value_72
            local_t2p_l15_c11a0aeb31_73 = ""
            local_t2p_l16_0ee134e0ea_74 = 0.0
            while True:
                value_76 = local_t2p_l16_0ee134e0ea_74
                value_77 = local_t2p_l14_1e0578a88a_72
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = len(value_78.cells)
                value_80 = int(value_79) & ((1 << 64) - 1)
                value_81 = float(value_80)
                value_82 = value_76 < value_81
                value_83 = value_82
                if not value_83:
                    break
                try:
                    value_84 = local_t2p_l16_0ee134e0ea_74
                    value_85 = value_84 != 0.0
                    if value_85:
                        value_86 = local_t2p_l15_c11a0aeb31_73
                        value_87 = value_86 + " "
                        local_t2p_l15_c11a0aeb31_73 = value_87
                    else:
                        pass
                    value_88 = local_t2p_l15_c11a0aeb31_73
                    value_89 = local_t2p_l11_3de17e38ad_0
                    value_90 = local_t2p_l14_1e0578a88a_72
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90._value if not value_90._state else value_90.get()
                    value_92 = local_t2p_l16_0ee134e0ea_74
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
                    value_96 = fn_t2p_rt_browser_presentation_ts_text_2107_bafe521455(state, value_89, value_95, True)
                    value_97 = value_88 + value_96
                    local_t2p_l15_c11a0aeb31_73 = value_97
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_98 = local_t2p_l16_0ee134e0ea_74
                    value_99 = value_98 + 1.0
                    local_t2p_l16_0ee134e0ea_74 = value_99
                except _Continue:
                    continue
                except _Break:
                    break
            value_100 = local_t2p_l13_7c5e0b83ce_5
            value_101 = value_100 == "Value"
            if value_101:
                value_103 = local_t2p_l15_c11a0aeb31_73
                value_102 = value_103
            else:
                value_104 = local_t2p_l13_7c5e0b83ce_5
                value_105 = value_104 == "Function"
                if value_105:
                    value_107 = local_t2p_l11_3de17e38ad_0
                    value_108 = local_t2p_l12_ce5cecb714_1
                    value_109 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_107, value_108, "name", True)
                    value_110 = value_109 + "("
                    value_111 = local_t2p_l15_c11a0aeb31_73
                    value_112 = value_110 + value_111
                    value_113 = value_112 + ")"
                    value_106 = value_113
                else:
                    value_114 = local_t2p_l15_c11a0aeb31_73
                    value_115 = "(" + value_114
                    value_116 = value_115 + ")"
                    value_106 = value_116
                value_102 = value_106
            return value_102
        else:
            pass
        value_117 = local_t2p_l13_7c5e0b83ce_5
        value_118 = "t2p: presentation CSS token requires admission: " + value_117
        value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_118, True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, local_t2p_l17_abcbcd630c_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
    try:
        value_2 = local_t2p_l17_abcbcd630c_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l18_8601e4b9fd_5 = _Cell(value_5)
        value_7 = local_t2p_l18_8601e4b9fd_5
        value_8 = value_7
        local_t2p_l19_4c1a73dcb3_8 = value_8
        local_t2p_l20_414de710bd_9 = 0.0
        local_t2p_l21_5df930dc86_10 = "\""
        local_t2p_l22_ac72df1520_11 = 0.0
        while True:
            value_13 = local_t2p_l22_ac72df1520_11
            value_14 = local_t2p_l19_4c1a73dcb3_8
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l19_4c1a73dcb3_8
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l22_ac72df1520_11
                value_24 = value_23
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_25 < 0 or value_25 >= len(value_22.cells):
                    raise PortableFault(1, None)
                value_26 = value_22.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                local_t2p_l23_70c7383ef8_26 = value_26
                value_28 = local_t2p_l23_70c7383ef8_26
                value_29 = value_28 >= 32.0
                value_30 = value_29
                if value_29:
                    value_31 = local_t2p_l23_70c7383ef8_26
                    value_32 = value_31 != 34.0
                    value_30 = value_32
                value_33 = value_30
                if value_30:
                    value_34 = local_t2p_l23_70c7383ef8_26
                    value_35 = value_34 != 92.0
                    value_33 = value_35
                if value_33:
                    raise _Continue()
                else:
                    pass
                value_36 = local_t2p_l21_5df930dc86_10
                value_37 = local_t2p_l19_4c1a73dcb3_8
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = local_t2p_l20_414de710bd_9
                value_40 = value_39
                if math.isnan(value_40):
                    value_40 = 0
                elif math.isinf(value_40):
                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                else:
                    value_40 = int(value_40)
                value_41 = int(value_40) & ((1 << 64) - 1)
                value_42 = local_t2p_l22_ac72df1520_11
                value_43 = value_42
                if math.isnan(value_43):
                    value_43 = 0
                elif math.isinf(value_43):
                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                else:
                    value_43 = int(value_43)
                value_44 = int(value_43) & ((1 << 64) - 1)
                if value_41 < 0 or value_44 < value_41 or value_44 > len(value_38.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_45 = bytearray()
                for value_46 in range(value_41, value_44):
                    value_47 = value_38.cells[value_46]
                    value_47 = value_47._value if not value_47._state else value_47.get()
                    if not (0 <= value_47 <= 65535) or int(value_47) != value_47:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_48 = int(value_47)
                    value_45.append(value_48 & 255)
                    value_45.append(value_48 >> 8)
                try:
                    value_49 = value_45.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_50 = value_36 + value_49
                local_t2p_l21_5df930dc86_10 = value_50
                value_51 = local_t2p_l23_70c7383ef8_26
                value_52 = value_51 == 34.0
                if value_52:
                    value_53 = local_t2p_l21_5df930dc86_10
                    value_54 = value_53 + "\\\""
                    local_t2p_l21_5df930dc86_10 = value_54
                else:
                    value_55 = local_t2p_l23_70c7383ef8_26
                    value_56 = value_55 == 92.0
                    if value_56:
                        value_57 = local_t2p_l21_5df930dc86_10
                        value_58 = value_57 + "\\\\"
                        local_t2p_l21_5df930dc86_10 = value_58
                    else:
                        value_59 = "0123456789abcdef".encode('utf-16-le')
                        def value_60(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_61 = value_60(value_59)
                        local_t2p_l24_80c640f929_61 = _Cell(value_61)
                        value_63 = local_t2p_l24_80c640f929_61
                        value_64 = value_63
                        local_t2p_l25_e68f9c066f_64 = value_64
                        value_66 = local_t2p_l23_70c7383ef8_26
                        value_67 = local_t2p_l23_70c7383ef8_26
                        if 16.0 == 0.0:
                            value_68 = float('nan')
                        else:
                            try:
                                value_68 = math.fmod(value_67, 16.0)
                            except ValueError:
                                value_68 = float('nan')
                        value_69 = value_66 - value_68
                        if 16.0 == 0.0:
                            value_70 = float('nan') if value_69 == 0.0 or math.isnan(value_69) else math.copysign(float('inf'), value_69 * math.copysign(1.0, 16.0))
                        else:
                            value_70 = value_69 / 16.0
                        local_t2p_l26_3953cfda15_70 = value_70
                        value_72 = local_t2p_l23_70c7383ef8_26
                        if 16.0 == 0.0:
                            value_73 = float('nan')
                        else:
                            try:
                                value_73 = math.fmod(value_72, 16.0)
                            except ValueError:
                                value_73 = float('nan')
                        local_t2p_l27_bbe1d21ecf_73 = value_73
                        value_75 = local_t2p_l21_5df930dc86_10
                        value_76 = local_t2p_l25_e68f9c066f_64
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76._value if not value_76._state else value_76.get()
                        value_78 = local_t2p_l26_3953cfda15_70
                        value_79 = value_78
                        if math.isnan(value_79):
                            value_79 = 0
                        elif math.isinf(value_79):
                            value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                        else:
                            value_79 = int(value_79)
                        value_80 = int(value_79) & ((1 << 64) - 1)
                        value_81 = local_t2p_l26_3953cfda15_70
                        value_82 = value_81 + 1.0
                        value_83 = value_82
                        if math.isnan(value_83):
                            value_83 = 0
                        elif math.isinf(value_83):
                            value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                        else:
                            value_83 = int(value_83)
                        value_84 = int(value_83) & ((1 << 64) - 1)
                        if value_80 < 0 or value_84 < value_80 or value_84 > len(value_77.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_85 = bytearray()
                        for value_86 in range(value_80, value_84):
                            value_87 = value_77.cells[value_86]
                            value_87 = value_87._value if not value_87._state else value_87.get()
                            if not (0 <= value_87 <= 65535) or int(value_87) != value_87:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_88 = int(value_87)
                            value_85.append(value_88 & 255)
                            value_85.append(value_88 >> 8)
                        try:
                            value_89 = value_85.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_90 = "\\u00" + value_89
                        value_91 = local_t2p_l25_e68f9c066f_64
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91._value if not value_91._state else value_91.get()
                        value_93 = local_t2p_l27_bbe1d21ecf_73
                        value_94 = value_93
                        if math.isnan(value_94):
                            value_94 = 0
                        elif math.isinf(value_94):
                            value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                        else:
                            value_94 = int(value_94)
                        value_95 = int(value_94) & ((1 << 64) - 1)
                        value_96 = local_t2p_l27_bbe1d21ecf_73
                        value_97 = value_96 + 1.0
                        value_98 = value_97
                        if math.isnan(value_98):
                            value_98 = 0
                        elif math.isinf(value_98):
                            value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                        else:
                            value_98 = int(value_98)
                        value_99 = int(value_98) & ((1 << 64) - 1)
                        if value_95 < 0 or value_99 < value_95 or value_99 > len(value_92.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_100 = bytearray()
                        for value_101 in range(value_95, value_99):
                            value_102 = value_92.cells[value_101]
                            value_102 = value_102._value if not value_102._state else value_102.get()
                            if not (0 <= value_102 <= 65535) or int(value_102) != value_102:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_103 = int(value_102)
                            value_100.append(value_103 & 255)
                            value_100.append(value_103 >> 8)
                        try:
                            value_104 = value_100.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_105 = value_90 + value_104
                        value_106 = value_75 + value_105
                        local_t2p_l21_5df930dc86_10 = value_106
                value_107 = local_t2p_l22_ac72df1520_11
                value_108 = value_107 + 1.0
                local_t2p_l20_414de710bd_9 = value_108
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_109 = local_t2p_l22_ac72df1520_11
                value_110 = value_109 + 1.0
                local_t2p_l22_ac72df1520_11 = value_110
            except _Continue:
                continue
            except _Break:
                break
        value_111 = local_t2p_l20_414de710bd_9
        value_112 = value_111 == 0.0
        if value_112:
            value_113 = local_t2p_l17_abcbcd630c_0
            value_114 = "\"" + value_113
            value_115 = value_114 + "\""
            return value_115
        else:
            pass
        value_116 = local_t2p_l21_5df930dc86_10
        value_117 = local_t2p_l19_4c1a73dcb3_8
        if value_117 is None:
            raise PortableFault(1, None)
        value_118 = value_117._value if not value_117._state else value_117.get()
        value_119 = local_t2p_l20_414de710bd_9
        value_120 = value_119
        if math.isnan(value_120):
            value_120 = 0
        elif math.isinf(value_120):
            value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
        else:
            value_120 = int(value_120)
        value_121 = int(value_120) & ((1 << 64) - 1)
        value_122 = local_t2p_l19_4c1a73dcb3_8
        if value_122 is None:
            raise PortableFault(1, None)
        value_123 = value_122._value if not value_122._state else value_122.get()
        value_124 = len(value_123.cells)
        value_125 = int(value_124) & ((1 << 64) - 1)
        value_126 = float(value_125)
        value_127 = value_126
        if math.isnan(value_127):
            value_127 = 0
        elif math.isinf(value_127):
            value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
        else:
            value_127 = int(value_127)
        value_128 = int(value_127) & ((1 << 64) - 1)
        if value_121 < 0 or value_128 < value_121 or value_128 > len(value_118.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_129 = bytearray()
        for value_130 in range(value_121, value_128):
            value_131 = value_118.cells[value_130]
            value_131 = value_131._value if not value_131._state else value_131.get()
            if not (0 <= value_131 <= 65535) or int(value_131) != value_131:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_132 = int(value_131)
            value_129.append(value_132 & 255)
            value_129.append(value_132 >> 8)
        try:
            value_133 = value_129.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_134 = value_116 + value_133
        value_135 = value_134 + "\""
        return value_135
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_imageRefe_0dc05c92a3 = False
def fn_t2p_rt_browser_presentation_ts_imageRefe_0dc05c92a3(state, local_t2p_l28_fa5f01525c_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_imageRefe_0dc05c92a3"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
    global _linked_fn_t2p_rt_browser_presentation_ts_imageRefe_0dc05c92a3, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_presentation_ts_imageRefe_0dc05c92a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_presentation_ts_imageRefe_0dc05c92a3 = True
    try:
        local_t2p_l29_4c5d1997b2_1 = "["
        local_t2p_l30_f4b3324412_2 = 0.0
        while True:
            value_4 = local_t2p_l30_f4b3324412_2
            value_5 = local_t2p_l28_fa5f01525c_0
            value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5, True)
            value_7 = value_4 < value_6
            value_8 = value_7
            if not value_8:
                break
            try:
                value_9 = local_t2p_l28_fa5f01525c_0
                value_10 = local_t2p_l30_f4b3324412_2
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_9, value_10, True)
                local_t2p_l31_c45a39a612_11 = value_11
                value_13 = local_t2p_l31_c45a39a612_11
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "sha256", True)
                local_t2p_l32_adacdc6612_14 = value_14
                value_16 = local_t2p_l31_c45a39a612_11
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "pixels_sha256", True)
                local_t2p_l33_2273933e52_17 = value_17
                value_19 = local_t2p_l32_adacdc6612_14
                value_20 = value_19.tag
                value_21 = value_20 != 4
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l33_2273933e52_17
                    value_24 = value_23.tag
                    value_25 = value_24 != 4
                    value_22 = value_25
                if value_22:
                    value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native image catalog requires verified image digests", True)
                    return ""
                else:
                    pass
                value_27 = local_t2p_l30_f4b3324412_2
                value_28 = value_27 != 0.0
                if value_28:
                    value_29 = local_t2p_l29_4c5d1997b2_1
                    value_30 = value_29 + ","
                    local_t2p_l29_4c5d1997b2_1 = value_30
                else:
                    pass
                value_31 = local_t2p_l29_4c5d1997b2_1
                value_32 = local_t2p_l32_adacdc6612_14
                if value_32.tag != 4:
                    raise PortableFault(1, None)
                value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
                value_34 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_33, True)
                value_35 = "[" + value_34
                value_36 = value_35 + ","
                value_37 = local_t2p_l33_2273933e52_17
                if value_37.tag != 4:
                    raise PortableFault(1, None)
                value_38 = (value_37._payload[0] if type(value_37._payload) is tuple else value_37._payload[0].get())
                value_39 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_38, True)
                value_40 = value_36 + value_39
                value_41 = value_40 + "]"
                value_42 = value_31 + value_41
                local_t2p_l29_4c5d1997b2_1 = value_42
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_43 = local_t2p_l30_f4b3324412_2
                value_44 = value_43 + 1.0
                local_t2p_l30_f4b3324412_2 = value_44
            except _Continue:
                continue
            except _Break:
                break
        value_45 = local_t2p_l29_4c5d1997b2_1
        value_46 = value_45 + "]"
        return value_46
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_presentation_ts_sameShape_c49fa74aa4(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_sameShape_c49fa74aa4"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
    try:
        value_3 = local_t2p_l34_ff37ecc8ca_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
        value_6 = local_t2p_l35_b2aa569bbd_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
        value_9 = value_5 != value_8
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l34_ff37ecc8ca_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
            value_14 = local_t2p_l35_b2aa569bbd_1
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
            value_17 = value_13 != value_16
            value_10 = value_17
        value_18 = value_10
        if not value_10:
            value_19 = local_t2p_l34_ff37ecc8ca_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = len(value_22.cells)
            value_24 = int(value_23) & ((1 << 64) - 1)
            value_25 = float(value_24)
            value_26 = local_t2p_l35_b2aa569bbd_1
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = len(value_29.cells)
            value_31 = int(value_30) & ((1 << 64) - 1)
            value_32 = float(value_31)
            value_33 = value_25 != value_32
            value_18 = value_33
        if value_18:
            return False
        else:
            pass
        local_t2p_l36_817f2a98e4_33 = 0.0
        while True:
            value_35 = local_t2p_l36_817f2a98e4_33
            value_36 = local_t2p_l34_ff37ecc8ca_0
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_40 = len(value_39.cells)
            value_41 = int(value_40) & ((1 << 64) - 1)
            value_42 = float(value_41)
            value_43 = value_35 < value_42
            value_44 = value_43
            if not value_44:
                break
            try:
                value_45 = local_t2p_l34_ff37ecc8ca_0
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[4].get() if value_46._addressed & (1 << 4) else value_46._fields[4])
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = local_t2p_l36_817f2a98e4_33
                value_50 = value_49
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 64) - 1)
                if value_51 < 0 or value_51 >= len(value_48.cells):
                    raise PortableFault(1, None)
                value_52 = value_48.cells[value_51]
                value_52 = value_52._value if not value_52._state else value_52.get()
                value_53 = local_t2p_l35_b2aa569bbd_1
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_55 = (value_54._fields[6].get() if value_54._addressed & (1 << 6) else value_54._fields[6])
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = local_t2p_l36_817f2a98e4_33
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
                value_61 = value_52 != value_60
                if value_61:
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_62 = local_t2p_l36_817f2a98e4_33
                value_63 = value_62 + 1.0
                local_t2p_l36_817f2a98e4_33 = value_63
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_presentation_ts_sameRules_ca75e43bc8(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_sameRules_ca75e43bc8"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
        local_t2p_l38_1ba6fabe56_1 = local_t2p_l38_1ba6fabe56_1._value if not local_t2p_l38_1ba6fabe56_1._state else local_t2p_l38_1ba6fabe56_1.get()
    try:
        value_3 = local_t2p_l37_91a9f6584d_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = local_t2p_l38_1ba6fabe56_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = value_7 != value_12
        if value_13:
            return False
        else:
            pass
        local_t2p_l39_f5e4bdac94_13 = 0.0
        while True:
            value_15 = local_t2p_l39_f5e4bdac94_13
            value_16 = local_t2p_l37_91a9f6584d_0
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_15 < value_20
            value_22 = value_21
            if not value_22:
                break
            try:
                value_23 = local_t2p_l37_91a9f6584d_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l39_f5e4bdac94_13
                value_26 = value_25
                if math.isnan(value_26):
                    value_26 = 0
                elif math.isinf(value_26):
                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                else:
                    value_26 = int(value_26)
                value_27 = int(value_26) & ((1 << 64) - 1)
                if value_27 < 0 or value_27 >= len(value_24.cells):
                    raise PortableFault(1, None)
                value_28 = value_24.cells[value_27]
                value_28 = value_28._value if not value_28._state else value_28.get()
                local_t2p_l40_8779ef86a9_28 = value_28
                value_30 = local_t2p_l38_1ba6fabe56_1
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = local_t2p_l39_f5e4bdac94_13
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
                local_t2p_l41_2e65edf862_35 = value_35
                value_37 = local_t2p_l40_8779ef86a9_28
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                value_40 = local_t2p_l41_2e65edf862_35
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                value_43 = value_39 != value_42
                value_44 = value_43
                if not value_43:
                    value_45 = local_t2p_l40_8779ef86a9_28
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                    value_48 = local_t2p_l41_2e65edf862_35
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                    value_51 = value_47 != value_50
                    value_44 = value_51
                value_52 = value_44
                if not value_44:
                    value_53 = local_t2p_l40_8779ef86a9_28
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = len(value_56.cells)
                    value_58 = int(value_57) & ((1 << 64) - 1)
                    value_59 = float(value_58)
                    value_60 = local_t2p_l41_2e65edf862_35
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62._value if not value_62._state else value_62.get()
                    value_64 = len(value_63.cells)
                    value_65 = int(value_64) & ((1 << 64) - 1)
                    value_66 = float(value_65)
                    value_67 = value_59 != value_66
                    value_52 = value_67
                if value_52:
                    return False
                else:
                    pass
                local_t2p_l42_cf6373f4d7_67 = 0.0
                while True:
                    value_69 = local_t2p_l42_cf6373f4d7_67
                    value_70 = local_t2p_l40_8779ef86a9_28
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70._value if not value_70._state else value_70.get()
                    value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72._value if not value_72._state else value_72.get()
                    value_74 = len(value_73.cells)
                    value_75 = int(value_74) & ((1 << 64) - 1)
                    value_76 = float(value_75)
                    value_77 = value_69 < value_76
                    value_78 = value_77
                    if not value_78:
                        break
                    try:
                        value_79 = local_t2p_l40_8779ef86a9_28
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79._value if not value_79._state else value_79.get()
                        value_81 = (value_80._fields[2].get() if value_80._addressed & (1 << 2) else value_80._fields[2])
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81._value if not value_81._state else value_81.get()
                        value_83 = local_t2p_l42_cf6373f4d7_67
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
                        local_t2p_l43_afdf41e8b9_86 = value_86
                        value_88 = local_t2p_l41_2e65edf862_35
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88._value if not value_88._state else value_88.get()
                        value_90 = (value_89._fields[2].get() if value_89._addressed & (1 << 2) else value_89._fields[2])
                        if value_90 is None:
                            raise PortableFault(1, None)
                        value_91 = value_90._value if not value_90._state else value_90.get()
                        value_92 = local_t2p_l42_cf6373f4d7_67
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
                        local_t2p_l44_98e87f3811_95 = value_95
                        value_97 = local_t2p_l43_afdf41e8b9_86
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_98 = value_97._value if not value_97._state else value_97.get()
                        value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                        value_100 = local_t2p_l44_98e87f3811_95
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100._value if not value_100._state else value_100.get()
                        value_102 = (value_101._fields[0].get() if value_101._addressed & (1 << 0) else value_101._fields[0])
                        value_103 = value_99 != value_102
                        value_104 = value_103
                        if not value_103:
                            value_105 = local_t2p_l43_afdf41e8b9_86
                            if value_105 is None:
                                raise PortableFault(1, None)
                            value_106 = value_105._value if not value_105._state else value_105.get()
                            value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                            value_108 = local_t2p_l44_98e87f3811_95
                            if value_108 is None:
                                raise PortableFault(1, None)
                            value_109 = value_108._value if not value_108._state else value_108.get()
                            value_110 = (value_109._fields[1].get() if value_109._addressed & (1 << 1) else value_109._fields[1])
                            value_111 = value_107 != value_110
                            value_104 = value_111
                        value_112 = value_104
                        if not value_104:
                            value_113 = local_t2p_l43_afdf41e8b9_86
                            if value_113 is None:
                                raise PortableFault(1, None)
                            value_114 = value_113._value if not value_113._state else value_113.get()
                            value_115 = (value_114._fields[2].get() if value_114._addressed & (1 << 2) else value_114._fields[2])
                            value_116 = local_t2p_l44_98e87f3811_95
                            if value_116 is None:
                                raise PortableFault(1, None)
                            value_117 = value_116._value if not value_116._state else value_116.get()
                            value_118 = (value_117._fields[2].get() if value_117._addressed & (1 << 2) else value_117._fields[2])
                            value_119 = value_115 != value_118
                            value_112 = value_119
                        if value_112:
                            return False
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_120 = local_t2p_l42_cf6373f4d7_67
                        value_121 = value_120 + 1.0
                        local_t2p_l42_cf6373f4d7_67 = value_121
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_122 = local_t2p_l39_f5e4bdac94_13
                value_123 = value_122 + 1.0
                local_t2p_l39_f5e4bdac94_13 = value_123
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_renderNod_58fd7b3263 = False
def fn_t2p_rt_browser_presentation_ts_renderNod_58fd7b3263(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, local_t2p_l51_495981ac44_6, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_renderNod_58fd7b3263"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
        local_t2p_l46_1d7e83e9bb_1 = local_t2p_l46_1d7e83e9bb_1._value if not local_t2p_l46_1d7e83e9bb_1._state else local_t2p_l46_1d7e83e9bb_1.get()
        local_t2p_l47_e24738c294_2 = local_t2p_l47_e24738c294_2._value if not local_t2p_l47_e24738c294_2._state else local_t2p_l47_e24738c294_2.get()
        local_t2p_l48_6e13c3f6c3_3 = local_t2p_l48_6e13c3f6c3_3._value if not local_t2p_l48_6e13c3f6c3_3._state else local_t2p_l48_6e13c3f6c3_3.get()
        local_t2p_l49_dfa465f779_4 = local_t2p_l49_dfa465f779_4._value if not local_t2p_l49_dfa465f779_4._state else local_t2p_l49_dfa465f779_4.get()
        local_t2p_l50_a93244f920_5 = local_t2p_l50_a93244f920_5._value if not local_t2p_l50_a93244f920_5._state else local_t2p_l50_a93244f920_5.get()
        local_t2p_l51_495981ac44_6 = local_t2p_l51_495981ac44_6._value if not local_t2p_l51_495981ac44_6._state else local_t2p_l51_495981ac44_6.get()
    global _linked_fn_t2p_rt_browser_presentation_ts_renderNod_58fd7b3263, unit_0e067794d24b, unit_3aedb8bf3be5, unit_79b938eedb28
    if not _linked_fn_t2p_rt_browser_presentation_ts_renderNod_58fd7b3263:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        _linked_fn_t2p_rt_browser_presentation_ts_renderNod_58fd7b3263 = True
    try:
        value_8 = local_t2p_l45_43479e4ff3_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        local_t2p_l52_4223434bf1_12 = value_12
        value_14 = local_t2p_l52_4223434bf1_12
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = local_t2p_l46_1d7e83e9bb_1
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
        local_t2p_l53_5fc9cb59f5_21 = value_21
        local_t2p_l54_0591951947_22 = ""
        value_24 = local_t2p_l54_0591951947_22
        value_25 = local_t2p_l46_1d7e83e9bb_1
        local_t2p_l55_88de113ff7_25 = value_25
        value_27 = local_t2p_l55_88de113ff7_25
        value_28 = value_27 == 0.0
        if value_28:
            value_29 = "0"
        else:
            value_30 = local_t2p_l55_88de113ff7_25
            value_31 = _t2p_float_text(value_30, 64, "Decimal")
            value_29 = value_31
        value_32 = value_29
        value_33 = "{\"index\":" + value_32
        value_34 = value_33 + ",\"parent\":"
        value_35 = local_t2p_l53_5fc9cb59f5_21
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
        local_t2p_l56_3eec12e389_37 = value_37
        value_39 = local_t2p_l56_3eec12e389_37
        value_40 = value_39 == 0.0
        if value_40:
            value_41 = "0"
        else:
            value_42 = local_t2p_l56_3eec12e389_37
            value_43 = _t2p_float_text(value_42, 64, "Decimal")
            value_41 = value_43
        value_44 = value_41
        value_45 = value_34 + value_44
        value_46 = value_45 + ",\"tag\":"
        value_47 = local_t2p_l53_5fc9cb59f5_21
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = (value_48._fields[2].get() if value_48._addressed & (1 << 2) else value_48._fields[2])
        value_50 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_49, True)
        value_51 = value_46 + value_50
        value_52 = value_51 + ",\"name\":"
        value_53 = local_t2p_l53_5fc9cb59f5_21
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
        value_56 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_55, True)
        value_57 = value_52 + value_56
        value_58 = value_57 + ",\"text\":"
        value_59 = local_t2p_l53_5fc9cb59f5_21
        if value_59 is None:
            raise PortableFault(1, None)
        value_60 = value_59._value if not value_59._state else value_59.get()
        value_61 = (value_60._fields[4].get() if value_60._addressed & (1 << 4) else value_60._fields[4])
        value_62 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_61, True)
        value_63 = value_58 + value_62
        value_64 = value_63 + ",\"attributes\":{"
        value_65 = value_24 + value_64
        local_t2p_l54_0591951947_22 = value_65
        local_t2p_l57_b6d032597d_65 = False
        local_t2p_l58_6c79e4146d_66 = 0.0
        while True:
            value_68 = local_t2p_l58_6c79e4146d_66
            value_69 = local_t2p_l53_5fc9cb59f5_21
            if value_69 is None:
                raise PortableFault(1, None)
            value_70 = value_69._value if not value_69._state else value_69.get()
            value_71 = (value_70._fields[8].get() if value_70._addressed & (1 << 8) else value_70._fields[8])
            if value_71 is None:
                raise PortableFault(1, None)
            value_72 = value_71._value if not value_71._state else value_71.get()
            value_73 = len(value_72.cells)
            value_74 = int(value_73) & ((1 << 64) - 1)
            value_75 = float(value_74)
            value_76 = value_68 < value_75
            value_77 = value_76
            if not value_77:
                break
            try:
                value_78 = local_t2p_l53_5fc9cb59f5_21
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = (value_79._fields[2].get() if value_79._addressed & (1 << 2) else value_79._fields[2])
                value_81 = value_80 == "input"
                value_82 = value_81
                if value_81:
                    value_83 = local_t2p_l53_5fc9cb59f5_21
                    if value_83 is None:
                        raise PortableFault(1, None)
                    value_84 = value_83._value if not value_83._state else value_83.get()
                    value_85 = (value_84._fields[8].get() if value_84._addressed & (1 << 8) else value_84._fields[8])
                    if value_85 is None:
                        raise PortableFault(1, None)
                    value_86 = value_85._value if not value_85._state else value_85.get()
                    value_87 = local_t2p_l58_6c79e4146d_66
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
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90._value if not value_90._state else value_90.get()
                    value_92 = (value_91._fields[0].get() if value_91._addressed & (1 << 0) else value_91._fields[0])
                    value_93 = value_92 == "type"
                    value_82 = value_93
                value_94 = value_82
                if value_82:
                    value_95 = local_t2p_l53_5fc9cb59f5_21
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95._value if not value_95._state else value_95.get()
                    value_97 = (value_96._fields[8].get() if value_96._addressed & (1 << 8) else value_96._fields[8])
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97._value if not value_97._state else value_97.get()
                    value_99 = local_t2p_l58_6c79e4146d_66
                    value_100 = value_99
                    if math.isnan(value_100):
                        value_100 = 0
                    elif math.isinf(value_100):
                        value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                    else:
                        value_100 = int(value_100)
                    value_101 = int(value_100) & ((1 << 64) - 1)
                    if value_101 < 0 or value_101 >= len(value_98.cells):
                        raise PortableFault(1, None)
                    value_102 = value_98.cells[value_101]
                    value_102 = value_102._value if not value_102._state else value_102.get()
                    if value_102 is None:
                        raise PortableFault(1, None)
                    value_103 = value_102._value if not value_102._state else value_102.get()
                    value_104 = (value_103._fields[1].get() if value_103._addressed & (1 << 1) else value_103._fields[1])
                    value_105 = value_104 == "password"
                    value_94 = value_105
                if value_94:
                    local_t2p_l57_b6d032597d_65 = True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_106 = local_t2p_l58_6c79e4146d_66
                value_107 = value_106 + 1.0
                local_t2p_l58_6c79e4146d_66 = value_107
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l59_1390630493_107 = 0.0
        while True:
            value_109 = local_t2p_l59_1390630493_107
            value_110 = local_t2p_l53_5fc9cb59f5_21
            if value_110 is None:
                raise PortableFault(1, None)
            value_111 = value_110._value if not value_110._state else value_110.get()
            value_112 = (value_111._fields[8].get() if value_111._addressed & (1 << 8) else value_111._fields[8])
            if value_112 is None:
                raise PortableFault(1, None)
            value_113 = value_112._value if not value_112._state else value_112.get()
            value_114 = len(value_113.cells)
            value_115 = int(value_114) & ((1 << 64) - 1)
            value_116 = float(value_115)
            value_117 = value_109 < value_116
            value_118 = value_117
            if not value_118:
                break
            try:
                value_119 = local_t2p_l53_5fc9cb59f5_21
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119._value if not value_119._state else value_119.get()
                value_121 = (value_120._fields[8].get() if value_120._addressed & (1 << 8) else value_120._fields[8])
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121._value if not value_121._state else value_121.get()
                value_123 = local_t2p_l59_1390630493_107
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
                local_t2p_l60_9f8a8b22eb_126 = value_126
                value_128 = local_t2p_l59_1390630493_107
                value_129 = value_128 != 0.0
                if value_129:
                    value_130 = local_t2p_l54_0591951947_22
                    value_131 = value_130 + ","
                    local_t2p_l54_0591951947_22 = value_131
                else:
                    pass
                value_132 = local_t2p_l54_0591951947_22
                value_133 = local_t2p_l60_9f8a8b22eb_126
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133._value if not value_133._state else value_133.get()
                value_135 = (value_134._fields[0].get() if value_134._addressed & (1 << 0) else value_134._fields[0])
                value_136 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_135, True)
                value_137 = value_136 + ":"
                value_138 = local_t2p_l57_b6d032597d_65
                value_139 = value_138
                if value_138:
                    value_140 = local_t2p_l60_9f8a8b22eb_126
                    if value_140 is None:
                        raise PortableFault(1, None)
                    value_141 = value_140._value if not value_140._state else value_140.get()
                    value_142 = (value_141._fields[0].get() if value_141._addressed & (1 << 0) else value_141._fields[0])
                    value_143 = value_142 == "value"
                    value_139 = value_143
                if value_139:
                    value_144 = ""
                else:
                    value_145 = local_t2p_l60_9f8a8b22eb_126
                    if value_145 is None:
                        raise PortableFault(1, None)
                    value_146 = value_145._value if not value_145._state else value_145.get()
                    value_147 = (value_146._fields[1].get() if value_146._addressed & (1 << 1) else value_146._fields[1])
                    value_144 = value_147
                value_148 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_144, True)
                value_149 = value_137 + value_148
                value_150 = value_132 + value_149
                local_t2p_l54_0591951947_22 = value_150
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_151 = local_t2p_l59_1390630493_107
                value_152 = value_151 + 1.0
                local_t2p_l59_1390630493_107 = value_152
            except _Continue:
                continue
            except _Break:
                break
        value_153 = local_t2p_l54_0591951947_22
        value_154 = value_153 + "},\"children\":["
        local_t2p_l54_0591951947_22 = value_154
        local_t2p_l61_2f58a2b6a6_154 = 0.0
        while True:
            value_156 = local_t2p_l61_2f58a2b6a6_154
            value_157 = local_t2p_l53_5fc9cb59f5_21
            if value_157 is None:
                raise PortableFault(1, None)
            value_158 = value_157._value if not value_157._state else value_157.get()
            value_159 = (value_158._fields[6].get() if value_158._addressed & (1 << 6) else value_158._fields[6])
            if value_159 is None:
                raise PortableFault(1, None)
            value_160 = value_159._value if not value_159._state else value_159.get()
            value_161 = len(value_160.cells)
            value_162 = int(value_161) & ((1 << 64) - 1)
            value_163 = float(value_162)
            value_164 = value_156 < value_163
            value_165 = value_164
            if not value_165:
                break
            try:
                value_166 = local_t2p_l61_2f58a2b6a6_154
                value_167 = value_166 != 0.0
                if value_167:
                    value_168 = local_t2p_l54_0591951947_22
                    value_169 = value_168 + ","
                    local_t2p_l54_0591951947_22 = value_169
                else:
                    pass
                value_170 = local_t2p_l54_0591951947_22
                value_171 = local_t2p_l53_5fc9cb59f5_21
                if value_171 is None:
                    raise PortableFault(1, None)
                value_172 = value_171._value if not value_171._state else value_171.get()
                value_173 = (value_172._fields[6].get() if value_172._addressed & (1 << 6) else value_172._fields[6])
                if value_173 is None:
                    raise PortableFault(1, None)
                value_174 = value_173._value if not value_173._state else value_173.get()
                value_175 = local_t2p_l61_2f58a2b6a6_154
                value_176 = value_175
                if math.isnan(value_176):
                    value_176 = 0
                elif math.isinf(value_176):
                    value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
                else:
                    value_176 = int(value_176)
                value_177 = int(value_176) & ((1 << 64) - 1)
                if value_177 < 0 or value_177 >= len(value_174.cells):
                    raise PortableFault(1, None)
                value_178 = value_174.cells[value_177]
                value_178 = value_178._value if not value_178._state else value_178.get()
                local_t2p_l62_b3013a9588_178 = value_178
                value_180 = local_t2p_l62_b3013a9588_178
                value_181 = value_180 == 0.0
                if value_181:
                    value_182 = "0"
                else:
                    value_183 = local_t2p_l62_b3013a9588_178
                    value_184 = _t2p_float_text(value_183, 64, "Decimal")
                    value_182 = value_184
                value_185 = value_182
                value_186 = value_170 + value_185
                local_t2p_l54_0591951947_22 = value_186
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_187 = local_t2p_l61_2f58a2b6a6_154
                value_188 = value_187 + 1.0
                local_t2p_l61_2f58a2b6a6_154 = value_188
            except _Continue:
                continue
            except _Break:
                break
        value_189 = local_t2p_l54_0591951947_22
        value_190 = value_189 + "],\"styles\":["
        local_t2p_l54_0591951947_22 = value_190
        local_t2p_l63_db453540ac_190 = True
        value_192 = local_t2p_l53_5fc9cb59f5_21
        if value_192 is None:
            raise PortableFault(1, None)
        value_193 = value_192._value if not value_192._state else value_192.get()
        value_194 = (value_193._fields[2].get() if value_193._addressed & (1 << 2) else value_193._fields[2])
        value_195 = value_194 != ""
        if value_195:
            local_t2p_l64_adcd6ff785_195 = 0.0
            while True:
                value_197 = local_t2p_l64_adcd6ff785_195
                value_198 = local_t2p_l45_43479e4ff3_0
                if value_198 is None:
                    raise PortableFault(1, None)
                value_199 = value_198._value if not value_198._state else value_198.get()
                value_200 = (value_199._fields[12].get() if value_199._addressed & (1 << 12) else value_199._fields[12])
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
                    value_207 = local_t2p_l45_43479e4ff3_0
                    if value_207 is None:
                        raise PortableFault(1, None)
                    value_208 = value_207._value if not value_207._state else value_207.get()
                    value_209 = (value_208._fields[12].get() if value_208._addressed & (1 << 12) else value_208._fields[12])
                    if value_209 is None:
                        raise PortableFault(1, None)
                    value_210 = value_209._value if not value_209._state else value_209.get()
                    value_211 = local_t2p_l64_adcd6ff785_195
                    value_212 = value_211
                    if math.isnan(value_212):
                        value_212 = 0
                    elif math.isinf(value_212):
                        value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                    else:
                        value_212 = int(value_212)
                    value_213 = int(value_212) & ((1 << 64) - 1)
                    if value_213 < 0 or value_213 >= len(value_210.cells):
                        raise PortableFault(1, None)
                    value_214 = value_210.cells[value_213]
                    value_214 = value_214._value if not value_214._state else value_214.get()
                    local_t2p_l65_f9c133897b_214 = value_214
                    value_216 = local_t2p_l65_f9c133897b_214
                    if value_216 is None:
                        raise PortableFault(1, None)
                    value_217 = value_216._value if not value_216._state else value_216.get()
                    value_218 = (value_217._fields[2].get() if value_217._addressed & (1 << 2) else value_217._fields[2])
                    if value_218 is None:
                        raise PortableFault(1, None)
                    value_219 = value_218._value if not value_218._state else value_218.get()
                    value_220 = (value_219._fields[0].get() if value_219._addressed & (1 << 0) else value_219._fields[0])
                    value_221 = local_t2p_l65_f9c133897b_214
                    if value_221 is None:
                        raise PortableFault(1, None)
                    value_222 = value_221._value if not value_221._state else value_221.get()
                    value_223 = (value_222._fields[2].get() if value_222._addressed & (1 << 2) else value_222._fields[2])
                    if value_223 is None:
                        raise PortableFault(1, None)
                    value_224 = value_223._value if not value_223._state else value_223.get()
                    value_225 = (value_224._fields[1].get() if value_224._addressed & (1 << 1) else value_224._fields[1])
                    value_226 = local_t2p_l49_dfa465f779_4
                    value_227 = local_t2p_l50_a93244f920_5
                    value_228 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_717_159bc6ba4f(value_220, value_225, value_226, value_227)
                    local_t2p_l66_5e235f308e_228 = _Cell(value_228)
                    value_230 = local_t2p_l66_5e235f308e_228
                    value_231 = value_230
                    local_t2p_l67_c324e1f797_231 = value_231
                    local_t2p_l68_7c1e8a52bd_232 = 0.0
                    while True:
                        value_234 = local_t2p_l68_7c1e8a52bd_232
                        value_235 = local_t2p_l65_f9c133897b_214
                        if value_235 is None:
                            raise PortableFault(1, None)
                        value_236 = value_235._value if not value_235._state else value_235.get()
                        value_237 = (value_236._fields[1].get() if value_236._addressed & (1 << 1) else value_236._fields[1])
                        if value_237 is None:
                            raise PortableFault(1, None)
                        value_238 = value_237._value if not value_237._state else value_237.get()
                        value_239 = (value_238._fields[1].get() if value_238._addressed & (1 << 1) else value_238._fields[1])
                        if value_239 is None:
                            raise PortableFault(1, None)
                        value_240 = value_239._value if not value_239._state else value_239.get()
                        value_241 = len(value_240.cells)
                        value_242 = int(value_241) & ((1 << 64) - 1)
                        value_243 = float(value_242)
                        value_244 = value_234 < value_243
                        value_245 = value_244
                        if not value_245:
                            break
                        try:
                            value_246 = local_t2p_l65_f9c133897b_214
                            if value_246 is None:
                                raise PortableFault(1, None)
                            value_247 = value_246._value if not value_246._state else value_246.get()
                            value_248 = (value_247._fields[1].get() if value_247._addressed & (1 << 1) else value_247._fields[1])
                            if value_248 is None:
                                raise PortableFault(1, None)
                            value_249 = value_248._value if not value_248._state else value_248.get()
                            value_250 = (value_249._fields[1].get() if value_249._addressed & (1 << 1) else value_249._fields[1])
                            if value_250 is None:
                                raise PortableFault(1, None)
                            value_251 = value_250._value if not value_250._state else value_250.get()
                            value_252 = local_t2p_l68_7c1e8a52bd_232
                            value_253 = value_252
                            if math.isnan(value_253):
                                value_253 = 0
                            elif math.isinf(value_253):
                                value_253 = ((1 << 64) - 1) if value_253 > 0 else 0
                            else:
                                value_253 = int(value_253)
                            value_254 = int(value_253) & ((1 << 64) - 1)
                            if value_254 < 0 or value_254 >= len(value_251.cells):
                                raise PortableFault(1, None)
                            value_255 = value_251.cells[value_254]
                            value_255 = value_255._value if not value_255._state else value_255.get()
                            local_t2p_l69_b7c6e616fa_255 = value_255
                            value_257 = local_t2p_l48_6e13c3f6c3_3
                            if value_257 is None:
                                raise PortableFault(1, None)
                            value_258 = value_257._value if not value_257._state else value_257.get()
                            value_259 = local_t2p_l64_adcd6ff785_195
                            value_260 = value_259
                            if math.isnan(value_260):
                                value_260 = 0
                            elif math.isinf(value_260):
                                value_260 = ((1 << 64) - 1) if value_260 > 0 else 0
                            else:
                                value_260 = int(value_260)
                            value_261 = int(value_260) & ((1 << 64) - 1)
                            if value_261 < 0 or value_261 >= len(value_258.cells):
                                raise PortableFault(1, None)
                            value_262 = value_258.cells[value_261]
                            value_262 = value_262._value if not value_262._state else value_262.get()
                            if value_262 is None:
                                raise PortableFault(1, None)
                            value_263 = value_262._value if not value_262._state else value_262.get()
                            value_264 = (value_263._fields[3].get() if value_263._addressed & (1 << 3) else value_263._fields[3])
                            if value_264 is None:
                                raise PortableFault(1, None)
                            value_265 = value_264._value if not value_264._state else value_264.get()
                            value_266 = local_t2p_l68_7c1e8a52bd_232
                            value_267 = value_266
                            if math.isnan(value_267):
                                value_267 = 0
                            elif math.isinf(value_267):
                                value_267 = ((1 << 64) - 1) if value_267 > 0 else 0
                            else:
                                value_267 = int(value_267)
                            value_268 = int(value_267) & ((1 << 64) - 1)
                            if value_268 < 0 or value_268 >= len(value_265.cells):
                                raise PortableFault(1, None)
                            value_269 = value_265.cells[value_268]
                            value_269 = value_269._value if not value_269._state else value_269.get()
                            local_t2p_l70_df915044d4_269 = value_269
                            value_271 = local_t2p_l70_df915044d4_269
                            if value_271 is None:
                                raise PortableFault(1, None)
                            value_272 = value_271._value if not value_271._state else value_271.get()
                            value_273 = (value_272._fields[3].get() if value_272._addressed & (1 << 3) else value_272._fields[3])
                            value_274 = not (value_273)
                            if value_274:
                                def value_275():
                                    nonlocal local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, local_t2p_l51_495981ac44_6, local_t2p_l54_0591951947_22, local_t2p_l57_b6d032597d_65, local_t2p_l63_db453540ac_190, local_t2p_l64_adcd6ff785_195, local_t2p_l68_7c1e8a52bd_232
                                    value_276 = None
                                    try:
                                        value_278 = local_t2p_l70_df915044d4_269
                                        if value_278 is None:
                                            raise PortableFault(1, None)
                                        value_279 = value_278._value if not value_278._state else value_278.get()
                                        value_277 = value_279
                                    except PortableFault as value_280:
                                        value_276 = value_280
                                        value_277 = None
                                    value_281 = local_t2p_l69_b7c6e616fa_255
                                    if value_281 is None:
                                        raise PortableFault(1, None)
                                    value_282 = value_281._value if not value_281._state else value_281.get()
                                    value_283 = (value_282._fields[3].get() if value_282._addressed & (1 << 3) else value_282._fields[3])
                                    value_284 = local_t2p_l67_c324e1f797_231
                                    value_285 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssConditions_4180_f1305076e7(state, value_283, value_284, True)
                                    if value_276 is not None:
                                        raise value_276
                                    value_277._cell(4).value = value_285
                                    value_286 = None
                                    try:
                                        value_288 = local_t2p_l70_df915044d4_269
                                        if value_288 is None:
                                            raise PortableFault(1, None)
                                        value_289 = value_288._value if not value_288._state else value_288.get()
                                        value_287 = value_289
                                    except PortableFault as value_290:
                                        value_286 = value_290
                                        value_287 = None
                                    if value_286 is not None:
                                        raise value_286
                                    value_287._cell(3).value = True
                                value_275()
                            else:
                                pass
                            value_291 = local_t2p_l70_df915044d4_269
                            if value_291 is None:
                                raise PortableFault(1, None)
                            value_292 = value_291._value if not value_291._state else value_291.get()
                            value_293 = (value_292._fields[4].get() if value_292._addressed & (1 << 4) else value_292._fields[4])
                            value_294 = not (value_293)
                            if value_294:
                                def value_295():
                                    nonlocal local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, local_t2p_l51_495981ac44_6, local_t2p_l54_0591951947_22, local_t2p_l57_b6d032597d_65, local_t2p_l63_db453540ac_190, local_t2p_l64_adcd6ff785_195, local_t2p_l68_7c1e8a52bd_232
                                    raise _Continue()
                                value_295()
                            else:
                                pass
                            local_t2p_l71_410ee583b3_295 = False
                            def value_297():
                                nonlocal local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, local_t2p_l51_495981ac44_6, local_t2p_l54_0591951947_22, local_t2p_l57_b6d032597d_65, local_t2p_l63_db453540ac_190, local_t2p_l64_adcd6ff785_195, local_t2p_l68_7c1e8a52bd_232, local_t2p_l71_410ee583b3_295
                                value_298 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(0.0, 0.0, 0.0)
                                local_t2p_l72_8a8b358134_298 = _Cell(value_298)
                                value_300 = local_t2p_l72_8a8b358134_298
                                value_301 = value_300
                                return value_301
                            value_302 = value_297()
                            local_t2p_l73_0c46b7f83c_302 = _Cell(value_302)
                            def value_304():
                                nonlocal local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, local_t2p_l51_495981ac44_6, local_t2p_l54_0591951947_22, local_t2p_l57_b6d032597d_65, local_t2p_l63_db453540ac_190, local_t2p_l64_adcd6ff785_195, local_t2p_l68_7c1e8a52bd_232, local_t2p_l71_410ee583b3_295
                                local_t2p_l74_dfd2936577_304 = 0.0
                                while True:
                                    value_306 = local_t2p_l74_dfd2936577_304
                                    value_307 = local_t2p_l69_b7c6e616fa_255
                                    if value_307 is None:
                                        raise PortableFault(1, None)
                                    value_308 = value_307._value if not value_307._state else value_307.get()
                                    value_309 = (value_308._fields[1].get() if value_308._addressed & (1 << 1) else value_308._fields[1])
                                    if value_309 is None:
                                        raise PortableFault(1, None)
                                    value_310 = value_309._value if not value_309._state else value_309.get()
                                    value_311 = len(value_310.cells)
                                    value_312 = int(value_311) & ((1 << 64) - 1)
                                    value_313 = float(value_312)
                                    value_314 = value_306 < value_313
                                    value_315 = value_314
                                    if not value_315:
                                        break
                                    try:
                                        value_316 = local_t2p_l69_b7c6e616fa_255
                                        if value_316 is None:
                                            raise PortableFault(1, None)
                                        value_317 = value_316._value if not value_316._state else value_316.get()
                                        value_318 = (value_317._fields[0].get() if value_317._addressed & (1 << 0) else value_317._fields[0])
                                        value_319 = local_t2p_l69_b7c6e616fa_255
                                        if value_319 is None:
                                            raise PortableFault(1, None)
                                        value_320 = value_319._value if not value_319._state else value_319.get()
                                        value_321 = (value_320._fields[1].get() if value_320._addressed & (1 << 1) else value_320._fields[1])
                                        if value_321 is None:
                                            raise PortableFault(1, None)
                                        value_322 = value_321._value if not value_321._state else value_321.get()
                                        value_323 = local_t2p_l74_dfd2936577_304
                                        value_324 = value_323
                                        if math.isnan(value_324):
                                            value_324 = 0
                                        elif math.isinf(value_324):
                                            value_324 = ((1 << 64) - 1) if value_324 > 0 else 0
                                        else:
                                            value_324 = int(value_324)
                                        value_325 = int(value_324) & ((1 << 64) - 1)
                                        if value_325 < 0 or value_325 >= len(value_322.cells):
                                            raise PortableFault(1, None)
                                        value_326 = value_322.cells[value_325]
                                        value_326 = value_326._value if not value_326._state else value_326.get()
                                        value_327 = local_t2p_l52_4223434bf1_12
                                        value_328 = local_t2p_l46_1d7e83e9bb_1
                                        value_329 = local_t2p_l47_e24738c294_2
                                        value_330 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssMatchesObserv_ad8a4dd80e(state, value_318, value_326, value_327, value_328, value_329, True)
                                        if value_330:
                                            while True:
                                                value_331 = local_t2p_l70_df915044d4_269
                                                if value_331 is None:
                                                    raise PortableFault(1, None)
                                                value_332 = value_331._value if not value_331._state else value_331.get()
                                                value_333 = (value_332._fields[5].get() if value_332._addressed & (1 << 5) else value_332._fields[5])
                                                if value_333 is None:
                                                    raise PortableFault(1, None)
                                                value_334 = value_333._value if not value_333._state else value_333.get()
                                                value_335 = len(value_334.cells)
                                                value_336 = int(value_335) & ((1 << 64) - 1)
                                                value_337 = float(value_336)
                                                value_338 = local_t2p_l74_dfd2936577_304
                                                value_339 = value_337 <= value_338
                                                value_340 = value_339
                                                if not value_340:
                                                    break
                                                try:
                                                    value_341 = local_t2p_l70_df915044d4_269
                                                    if value_341 is None:
                                                        raise PortableFault(1, None)
                                                    value_342 = value_341._value if not value_341._state else value_341.get()
                                                    value_343 = (value_342._fields[5].get() if value_342._addressed & (1 << 5) else value_342._fields[5])
                                                    if value_343 is None:
                                                        raise PortableFault(1, None)
                                                    value_344 = value_343._value if not value_343._state else value_343.get()
                                                    value_345 = -(1.0)
                                                    value_346 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(value_345, 0.0, 0.0)
                                                    local_t2p_l75_8904cfc5f1_346 = _Cell(value_346)
                                                    value_348 = local_t2p_l75_8904cfc5f1_346
                                                    value_349 = value_348
                                                    value_350 = value_344.capacity
                                                    try:
                                                        value_344.cells.append(_Cell(value_349))
                                                        value_351 = len(value_344.cells)
                                                        value_344.capacity = value_350 if value_351 <= value_350 else max(value_351, max(1, value_350 * 2))
                                                        if value_344.capacity != value_350:
                                                            value_344.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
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
                                            value_352 = local_t2p_l70_df915044d4_269
                                            if value_352 is None:
                                                raise PortableFault(1, None)
                                            value_353 = value_352._value if not value_352._state else value_352.get()
                                            value_354 = (value_353._fields[5].get() if value_353._addressed & (1 << 5) else value_353._fields[5])
                                            if value_354 is None:
                                                raise PortableFault(1, None)
                                            value_355 = value_354._value if not value_354._state else value_354.get()
                                            value_356 = local_t2p_l74_dfd2936577_304
                                            value_357 = value_356
                                            if math.isnan(value_357):
                                                value_357 = 0
                                            elif math.isinf(value_357):
                                                value_357 = ((1 << 64) - 1) if value_357 > 0 else 0
                                            else:
                                                value_357 = int(value_357)
                                            value_358 = int(value_357) & ((1 << 64) - 1)
                                            if value_358 < 0 or value_358 >= len(value_355.cells):
                                                raise PortableFault(1, None)
                                            value_359 = value_355.cells[value_358]
                                            value_359 = value_359._value if not value_359._state else value_359.get()
                                            if value_359 is None:
                                                raise PortableFault(1, None)
                                            value_360 = value_359._value if not value_359._state else value_359.get()
                                            value_361 = (value_360._fields[0].get() if value_360._addressed & (1 << 0) else value_360._fields[0])
                                            value_362 = value_361 < 0.0
                                            if value_362:
                                                value_363 = None
                                                try:
                                                    value_365 = local_t2p_l70_df915044d4_269
                                                    if value_365 is None:
                                                        raise PortableFault(1, None)
                                                    value_366 = value_365._value if not value_365._state else value_365.get()
                                                    value_367 = (value_366._fields[5].get() if value_366._addressed & (1 << 5) else value_366._fields[5])
                                                    if value_367 is None:
                                                        raise PortableFault(1, None)
                                                    value_368 = value_367._value if not value_367._state else value_367.get()
                                                    value_364 = value_368
                                                except PortableFault as value_369:
                                                    value_363 = value_369
                                                    value_364 = None
                                                value_370 = local_t2p_l74_dfd2936577_304
                                                value_371 = value_370
                                                if math.isnan(value_371):
                                                    value_371 = 0
                                                elif math.isinf(value_371):
                                                    value_371 = ((1 << 64) - 1) if value_371 > 0 else 0
                                                else:
                                                    value_371 = int(value_371)
                                                value_372 = int(value_371) & ((1 << 64) - 1)
                                                value_373 = local_t2p_l69_b7c6e616fa_255
                                                if value_373 is None:
                                                    raise PortableFault(1, None)
                                                value_374 = value_373._value if not value_373._state else value_373.get()
                                                value_375 = (value_374._fields[0].get() if value_374._addressed & (1 << 0) else value_374._fields[0])
                                                value_376 = local_t2p_l69_b7c6e616fa_255
                                                if value_376 is None:
                                                    raise PortableFault(1, None)
                                                value_377 = value_376._value if not value_376._state else value_376.get()
                                                value_378 = (value_377._fields[1].get() if value_377._addressed & (1 << 1) else value_377._fields[1])
                                                if value_378 is None:
                                                    raise PortableFault(1, None)
                                                value_379 = value_378._value if not value_378._state else value_378.get()
                                                value_380 = local_t2p_l74_dfd2936577_304
                                                value_381 = value_380
                                                if math.isnan(value_381):
                                                    value_381 = 0
                                                elif math.isinf(value_381):
                                                    value_381 = ((1 << 64) - 1) if value_381 > 0 else 0
                                                else:
                                                    value_381 = int(value_381)
                                                value_382 = int(value_381) & ((1 << 64) - 1)
                                                if value_382 < 0 or value_382 >= len(value_379.cells):
                                                    raise PortableFault(1, None)
                                                value_383 = value_379.cells[value_382]
                                                value_383 = value_383._value if not value_383._state else value_383.get()
                                                value_384 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssSpecificity_1_4812aeedf1(state, value_375, value_383, True)
                                                if value_363 is not None:
                                                    raise value_363
                                                if value_372 < 0 or value_372 >= len(value_364.cells):
                                                    raise PortableFault(1, None)
                                                value_364.cells[value_372].value = value_384
                                            else:
                                                pass
                                            value_385 = local_t2p_l70_df915044d4_269
                                            if value_385 is None:
                                                raise PortableFault(1, None)
                                            value_386 = value_385._value if not value_385._state else value_385.get()
                                            value_387 = (value_386._fields[5].get() if value_386._addressed & (1 << 5) else value_386._fields[5])
                                            if value_387 is None:
                                                raise PortableFault(1, None)
                                            value_388 = value_387._value if not value_387._state else value_387.get()
                                            value_389 = local_t2p_l74_dfd2936577_304
                                            value_390 = value_389
                                            if math.isnan(value_390):
                                                value_390 = 0
                                            elif math.isinf(value_390):
                                                value_390 = ((1 << 64) - 1) if value_390 > 0 else 0
                                            else:
                                                value_390 = int(value_390)
                                            value_391 = int(value_390) & ((1 << 64) - 1)
                                            if value_391 < 0 or value_391 >= len(value_388.cells):
                                                raise PortableFault(1, None)
                                            value_392 = value_388.cells[value_391]
                                            value_392 = value_392._value if not value_392._state else value_392.get()
                                            local_t2p_l76_7abea40ec6_392 = value_392
                                            value_394 = local_t2p_l71_410ee583b3_295
                                            value_395 = not (value_394)
                                            value_396 = value_395
                                            if not value_395:
                                                value_397 = local_t2p_l76_7abea40ec6_392
                                                value_398 = local_t2p_l73_0c46b7f83c_302._value if not local_t2p_l73_0c46b7f83c_302._state else local_t2p_l73_0c46b7f83c_302.get()
                                                value_399 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssWeightGreater_9ad37091aa(state, value_397, value_398, True)
                                                value_396 = value_399
                                            if value_396:
                                                value_400 = local_t2p_l76_7abea40ec6_392
                                                local_t2p_l73_0c46b7f83c_302._value = value_400
                                                local_t2p_l73_0c46b7f83c_302._state = 0
                                            else:
                                                pass
                                            local_t2p_l71_410ee583b3_295 = True
                                        else:
                                            pass
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        value_401 = local_t2p_l74_dfd2936577_304
                                        value_402 = value_401 + 1.0
                                        local_t2p_l74_dfd2936577_304 = value_402
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                            value_304()
                            value_403 = local_t2p_l71_410ee583b3_295
                            value_404 = not (value_403)
                            if value_404:
                                def value_405():
                                    nonlocal local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, local_t2p_l51_495981ac44_6, local_t2p_l54_0591951947_22, local_t2p_l57_b6d032597d_65, local_t2p_l63_db453540ac_190, local_t2p_l64_adcd6ff785_195, local_t2p_l68_7c1e8a52bd_232, local_t2p_l71_410ee583b3_295
                                    raise _Continue()
                                value_405()
                            else:
                                pass
                            value_406 = local_t2p_l69_b7c6e616fa_255
                            if value_406 is None:
                                raise PortableFault(1, None)
                            value_407 = value_406._value if not value_406._state else value_406.get()
                            value_408 = (value_407._fields[2].get() if value_407._addressed & (1 << 2) else value_407._fields[2])
                            if value_408 is None:
                                raise PortableFault(1, None)
                            value_409 = value_408._value if not value_408._state else value_408.get()
                            value_410 = len(value_409.cells)
                            value_411 = int(value_410) & ((1 << 64) - 1)
                            value_412 = float(value_411)
                            value_413 = value_412 == 0.0
                            if value_413:
                                def value_414():
                                    nonlocal local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, local_t2p_l51_495981ac44_6, local_t2p_l54_0591951947_22, local_t2p_l57_b6d032597d_65, local_t2p_l63_db453540ac_190, local_t2p_l64_adcd6ff785_195, local_t2p_l68_7c1e8a52bd_232, local_t2p_l71_410ee583b3_295
                                    raise _Continue()
                                value_414()
                            else:
                                pass
                            value_415 = local_t2p_l70_df915044d4_269
                            if value_415 is None:
                                raise PortableFault(1, None)
                            value_416 = value_415._value if not value_415._state else value_415.get()
                            value_417 = (value_416._fields[2].get() if value_416._addressed & (1 << 2) else value_416._fields[2])
                            value_418 = not (value_417)
                            value_419 = value_418
                            if not value_418:
                                value_420 = local_t2p_l70_df915044d4_269
                                if value_420 is None:
                                    raise PortableFault(1, None)
                                value_421 = value_420._value if not value_420._state else value_420.get()
                                value_422 = (value_421._fields[0].get() if value_421._addressed & (1 << 0) else value_421._fields[0])
                                if value_422 is None:
                                    raise PortableFault(1, None)
                                value_423 = value_422._value if not value_422._state else value_422.get()
                                value_424 = (value_423._fields[0].get() if value_423._addressed & (1 << 0) else value_423._fields[0])
                                value_425 = local_t2p_l73_0c46b7f83c_302._value if not local_t2p_l73_0c46b7f83c_302._state else local_t2p_l73_0c46b7f83c_302.get()
                                if value_425 is None:
                                    raise PortableFault(1, None)
                                value_426 = value_425._value if not value_425._state else value_425.get()
                                value_427 = (value_426._fields[0].get() if value_426._addressed & (1 << 0) else value_426._fields[0])
                                value_428 = value_424 != value_427
                                value_419 = value_428
                            value_429 = value_419
                            if not value_419:
                                value_430 = local_t2p_l70_df915044d4_269
                                if value_430 is None:
                                    raise PortableFault(1, None)
                                value_431 = value_430._value if not value_430._state else value_430.get()
                                value_432 = (value_431._fields[0].get() if value_431._addressed & (1 << 0) else value_431._fields[0])
                                if value_432 is None:
                                    raise PortableFault(1, None)
                                value_433 = value_432._value if not value_432._state else value_432.get()
                                value_434 = (value_433._fields[1].get() if value_433._addressed & (1 << 1) else value_433._fields[1])
                                value_435 = local_t2p_l73_0c46b7f83c_302._value if not local_t2p_l73_0c46b7f83c_302._state else local_t2p_l73_0c46b7f83c_302.get()
                                if value_435 is None:
                                    raise PortableFault(1, None)
                                value_436 = value_435._value if not value_435._state else value_435.get()
                                value_437 = (value_436._fields[1].get() if value_436._addressed & (1 << 1) else value_436._fields[1])
                                value_438 = value_434 != value_437
                                value_429 = value_438
                            value_439 = value_429
                            if not value_429:
                                value_440 = local_t2p_l70_df915044d4_269
                                if value_440 is None:
                                    raise PortableFault(1, None)
                                value_441 = value_440._value if not value_440._state else value_440.get()
                                value_442 = (value_441._fields[0].get() if value_441._addressed & (1 << 0) else value_441._fields[0])
                                if value_442 is None:
                                    raise PortableFault(1, None)
                                value_443 = value_442._value if not value_442._state else value_442.get()
                                value_444 = (value_443._fields[2].get() if value_443._addressed & (1 << 2) else value_443._fields[2])
                                value_445 = local_t2p_l73_0c46b7f83c_302._value if not local_t2p_l73_0c46b7f83c_302._state else local_t2p_l73_0c46b7f83c_302.get()
                                if value_445 is None:
                                    raise PortableFault(1, None)
                                value_446 = value_445._value if not value_445._state else value_445.get()
                                value_447 = (value_446._fields[2].get() if value_446._addressed & (1 << 2) else value_446._fields[2])
                                value_448 = value_444 != value_447
                                value_439 = value_448
                            if value_439:
                                def value_449():
                                    nonlocal local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, local_t2p_l51_495981ac44_6, local_t2p_l54_0591951947_22, local_t2p_l57_b6d032597d_65, local_t2p_l63_db453540ac_190, local_t2p_l64_adcd6ff785_195, local_t2p_l68_7c1e8a52bd_232, local_t2p_l71_410ee583b3_295
                                    local_t2p_l77_93acd82ba8_449 = ""
                                    local_t2p_l78_74f2c69a00_450 = 0.0
                                    while True:
                                        value_452 = local_t2p_l78_74f2c69a00_450
                                        value_453 = local_t2p_l69_b7c6e616fa_255
                                        if value_453 is None:
                                            raise PortableFault(1, None)
                                        value_454 = value_453._value if not value_453._state else value_453.get()
                                        value_455 = (value_454._fields[2].get() if value_454._addressed & (1 << 2) else value_454._fields[2])
                                        if value_455 is None:
                                            raise PortableFault(1, None)
                                        value_456 = value_455._value if not value_455._state else value_455.get()
                                        value_457 = len(value_456.cells)
                                        value_458 = int(value_457) & ((1 << 64) - 1)
                                        value_459 = float(value_458)
                                        value_460 = value_452 < value_459
                                        value_461 = value_460
                                        if not value_461:
                                            break
                                        try:
                                            value_462 = local_t2p_l69_b7c6e616fa_255
                                            if value_462 is None:
                                                raise PortableFault(1, None)
                                            value_463 = value_462._value if not value_462._state else value_462.get()
                                            value_464 = (value_463._fields[2].get() if value_463._addressed & (1 << 2) else value_463._fields[2])
                                            if value_464 is None:
                                                raise PortableFault(1, None)
                                            value_465 = value_464._value if not value_464._state else value_464.get()
                                            value_466 = local_t2p_l78_74f2c69a00_450
                                            value_467 = value_466
                                            if math.isnan(value_467):
                                                value_467 = 0
                                            elif math.isinf(value_467):
                                                value_467 = ((1 << 64) - 1) if value_467 > 0 else 0
                                            else:
                                                value_467 = int(value_467)
                                            value_468 = int(value_467) & ((1 << 64) - 1)
                                            if value_468 < 0 or value_468 >= len(value_465.cells):
                                                raise PortableFault(1, None)
                                            value_469 = value_465.cells[value_468]
                                            value_469 = value_469._value if not value_469._state else value_469.get()
                                            local_t2p_l79_e582939d8a_469 = value_469
                                            value_471 = local_t2p_l78_74f2c69a00_450
                                            value_472 = value_471 != 0.0
                                            if value_472:
                                                value_473 = local_t2p_l77_93acd82ba8_449
                                                value_474 = value_473 + ","
                                                local_t2p_l77_93acd82ba8_449 = value_474
                                            else:
                                                pass
                                            value_475 = local_t2p_l77_93acd82ba8_449
                                            value_476 = local_t2p_l69_b7c6e616fa_255
                                            if value_476 is None:
                                                raise PortableFault(1, None)
                                            value_477 = value_476._value if not value_476._state else value_476.get()
                                            value_478 = (value_477._fields[0].get() if value_477._addressed & (1 << 0) else value_477._fields[0])
                                            value_479 = local_t2p_l79_e582939d8a_469
                                            value_480 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssProperty_8550___58f050dbe6(state, value_478, value_479, True)
                                            value_481 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_480, True)
                                            value_482 = "{\"name\":" + value_481
                                            value_483 = value_482 + ",\"value\":"
                                            value_484 = local_t2p_l69_b7c6e616fa_255
                                            if value_484 is None:
                                                raise PortableFault(1, None)
                                            value_485 = value_484._value if not value_484._state else value_484.get()
                                            value_486 = (value_485._fields[0].get() if value_485._addressed & (1 << 0) else value_485._fields[0])
                                            value_487 = local_t2p_l69_b7c6e616fa_255
                                            if value_487 is None:
                                                raise PortableFault(1, None)
                                            value_488 = value_487._value if not value_487._state else value_487.get()
                                            value_489 = (value_488._fields[0].get() if value_488._addressed & (1 << 0) else value_488._fields[0])
                                            value_490 = local_t2p_l79_e582939d8a_469
                                            value_491 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_489, value_490, "value", True)
                                            value_492 = fn_t2p_rt_browser_presentation_ts_text_2107_bafe521455(state, value_486, value_491, True)
                                            value_493 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_492, True)
                                            value_494 = value_483 + value_493
                                            value_495 = value_494 + ",\"important\":"
                                            value_496 = local_t2p_l69_b7c6e616fa_255
                                            if value_496 is None:
                                                raise PortableFault(1, None)
                                            value_497 = value_496._value if not value_496._state else value_496.get()
                                            value_498 = (value_497._fields[0].get() if value_497._addressed & (1 << 0) else value_497._fields[0])
                                            value_499 = local_t2p_l69_b7c6e616fa_255
                                            if value_499 is None:
                                                raise PortableFault(1, None)
                                            value_500 = value_499._value if not value_499._state else value_499.get()
                                            value_501 = (value_500._fields[0].get() if value_500._addressed & (1 << 0) else value_500._fields[0])
                                            value_502 = local_t2p_l79_e582939d8a_469
                                            value_503 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_501, value_502, "important", True)
                                            value_504 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_498, value_503, True)
                                            if value_504 is None:
                                                raise PortableFault(1, None)
                                            value_505 = value_504._value if not value_504._state else value_504.get()
                                            value_506 = (value_505._fields[1].get() if value_505._addressed & (1 << 1) else value_505._fields[1])
                                            value_507 = value_506 == "true"
                                            if value_507:
                                                value_508 = "true"
                                            else:
                                                value_508 = "false"
                                            value_509 = value_495 + value_508
                                            value_510 = value_509 + ",\"ids\":"
                                            value_511 = local_t2p_l73_0c46b7f83c_302._value if not local_t2p_l73_0c46b7f83c_302._state else local_t2p_l73_0c46b7f83c_302.get()
                                            if value_511 is None:
                                                raise PortableFault(1, None)
                                            value_512 = value_511._value if not value_511._state else value_511.get()
                                            value_513 = (value_512._fields[0].get() if value_512._addressed & (1 << 0) else value_512._fields[0])
                                            local_t2p_l80_57d75c6e32_513 = value_513
                                            value_515 = local_t2p_l80_57d75c6e32_513
                                            value_516 = value_515 == 0.0
                                            if value_516:
                                                value_517 = "0"
                                            else:
                                                value_518 = local_t2p_l80_57d75c6e32_513
                                                value_519 = _t2p_float_text(value_518, 64, "Decimal")
                                                value_517 = value_519
                                            value_520 = value_517
                                            value_521 = value_510 + value_520
                                            value_522 = value_521 + ",\"classes\":"
                                            value_523 = local_t2p_l73_0c46b7f83c_302._value if not local_t2p_l73_0c46b7f83c_302._state else local_t2p_l73_0c46b7f83c_302.get()
                                            if value_523 is None:
                                                raise PortableFault(1, None)
                                            value_524 = value_523._value if not value_523._state else value_523.get()
                                            value_525 = (value_524._fields[1].get() if value_524._addressed & (1 << 1) else value_524._fields[1])
                                            local_t2p_l81_ac80d6242e_525 = value_525
                                            value_527 = local_t2p_l81_ac80d6242e_525
                                            value_528 = value_527 == 0.0
                                            if value_528:
                                                value_529 = "0"
                                            else:
                                                value_530 = local_t2p_l81_ac80d6242e_525
                                                value_531 = _t2p_float_text(value_530, 64, "Decimal")
                                                value_529 = value_531
                                            value_532 = value_529
                                            value_533 = value_522 + value_532
                                            value_534 = value_533 + ",\"types\":"
                                            value_535 = local_t2p_l73_0c46b7f83c_302._value if not local_t2p_l73_0c46b7f83c_302._state else local_t2p_l73_0c46b7f83c_302.get()
                                            if value_535 is None:
                                                raise PortableFault(1, None)
                                            value_536 = value_535._value if not value_535._state else value_535.get()
                                            value_537 = (value_536._fields[2].get() if value_536._addressed & (1 << 2) else value_536._fields[2])
                                            local_t2p_l82_620cd159b2_537 = value_537
                                            value_539 = local_t2p_l82_620cd159b2_537
                                            value_540 = value_539 == 0.0
                                            if value_540:
                                                value_541 = "0"
                                            else:
                                                value_542 = local_t2p_l82_620cd159b2_537
                                                value_543 = _t2p_float_text(value_542, 64, "Decimal")
                                                value_541 = value_543
                                            value_544 = value_541
                                            value_545 = value_534 + value_544
                                            value_546 = value_545 + "}"
                                            value_547 = value_475 + value_546
                                            local_t2p_l77_93acd82ba8_449 = value_547
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            value_548 = local_t2p_l78_74f2c69a00_450
                                            value_549 = value_548 + 1.0
                                            local_t2p_l78_74f2c69a00_450 = value_549
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                                    value_550 = None
                                    try:
                                        value_552 = local_t2p_l70_df915044d4_269
                                        if value_552 is None:
                                            raise PortableFault(1, None)
                                        value_553 = value_552._value if not value_552._state else value_552.get()
                                        value_551 = value_553
                                    except PortableFault as value_554:
                                        value_550 = value_554
                                        value_551 = None
                                    value_555 = local_t2p_l73_0c46b7f83c_302._value if not local_t2p_l73_0c46b7f83c_302._state else local_t2p_l73_0c46b7f83c_302.get()
                                    if value_550 is not None:
                                        raise value_550
                                    value_551._cell(0).value = value_555
                                    value_556 = None
                                    try:
                                        value_558 = local_t2p_l70_df915044d4_269
                                        if value_558 is None:
                                            raise PortableFault(1, None)
                                        value_559 = value_558._value if not value_558._state else value_558.get()
                                        value_557 = value_559
                                    except PortableFault as value_560:
                                        value_556 = value_560
                                        value_557 = None
                                    value_561 = local_t2p_l77_93acd82ba8_449
                                    if value_556 is not None:
                                        raise value_556
                                    value_557._cell(1).value = value_561
                                    value_562 = None
                                    try:
                                        value_564 = local_t2p_l70_df915044d4_269
                                        if value_564 is None:
                                            raise PortableFault(1, None)
                                        value_565 = value_564._value if not value_564._state else value_564.get()
                                        value_563 = value_565
                                    except PortableFault as value_566:
                                        value_562 = value_566
                                        value_563 = None
                                    if value_562 is not None:
                                        raise value_562
                                    value_563._cell(2).value = True
                                value_449()
                            else:
                                pass
                            value_567 = local_t2p_l63_db453540ac_190
                            value_568 = not (value_567)
                            if value_568:
                                def value_569():
                                    nonlocal local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, local_t2p_l51_495981ac44_6, local_t2p_l54_0591951947_22, local_t2p_l57_b6d032597d_65, local_t2p_l63_db453540ac_190, local_t2p_l64_adcd6ff785_195, local_t2p_l68_7c1e8a52bd_232, local_t2p_l71_410ee583b3_295
                                    value_570 = local_t2p_l54_0591951947_22
                                    value_571 = value_570 + ","
                                    local_t2p_l54_0591951947_22 = value_571
                                value_569()
                            else:
                                pass
                            local_t2p_l63_db453540ac_190 = False
                            value_572 = local_t2p_l54_0591951947_22
                            value_573 = local_t2p_l70_df915044d4_269
                            if value_573 is None:
                                raise PortableFault(1, None)
                            value_574 = value_573._value if not value_573._state else value_573.get()
                            value_575 = (value_574._fields[1].get() if value_574._addressed & (1 << 1) else value_574._fields[1])
                            value_576 = value_572 + value_575
                            local_t2p_l54_0591951947_22 = value_576
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_577 = local_t2p_l68_7c1e8a52bd_232
                            value_578 = value_577 + 1.0
                            local_t2p_l68_7c1e8a52bd_232 = value_578
                        except _Continue:
                            continue
                        except _Break:
                            break
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_579 = local_t2p_l64_adcd6ff785_195
                    value_580 = value_579 + 1.0
                    local_t2p_l64_adcd6ff785_195 = value_580
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        local_t2p_l83_8862fa430a_580 = 0.0
        while True:
            value_582 = local_t2p_l83_8862fa430a_580
            value_583 = local_t2p_l51_495981ac44_6
            if value_583 is None:
                raise PortableFault(1, None)
            value_584 = value_583._value if not value_583._state else value_583.get()
            value_585 = len(value_584.cells)
            value_586 = int(value_585) & ((1 << 64) - 1)
            value_587 = float(value_586)
            value_588 = value_582 < value_587
            value_589 = value_588
            if not value_589:
                break
            try:
                value_590 = local_t2p_l51_495981ac44_6
                if value_590 is None:
                    raise PortableFault(1, None)
                value_591 = value_590._value if not value_590._state else value_590.get()
                value_592 = local_t2p_l83_8862fa430a_580
                value_593 = value_592
                if math.isnan(value_593):
                    value_593 = 0
                elif math.isinf(value_593):
                    value_593 = ((1 << 64) - 1) if value_593 > 0 else 0
                else:
                    value_593 = int(value_593)
                value_594 = int(value_593) & ((1 << 64) - 1)
                if value_594 < 0 or value_594 >= len(value_591.cells):
                    raise PortableFault(1, None)
                value_595 = value_591.cells[value_594]
                value_595 = value_595._value if not value_595._state else value_595.get()
                local_t2p_l84_b80febd6a6_595 = value_595
                value_597 = local_t2p_l84_b80febd6a6_595
                if value_597 is None:
                    raise PortableFault(1, None)
                value_598 = value_597._value if not value_597._state else value_597.get()
                value_599 = (value_598._fields[1].get() if value_598._addressed & (1 << 1) else value_598._fields[1])
                local_t2p_l85_d19e62c43f_599 = value_599
                value_601 = local_t2p_l85_d19e62c43f_599
                if 1024.0 == 0.0:
                    value_602 = float('nan')
                else:
                    try:
                        value_602 = math.fmod(value_601, 1024.0)
                    except ValueError:
                        value_602 = float('nan')
                local_t2p_l86_e42fdd540d_602 = value_602
                value_604 = local_t2p_l85_d19e62c43f_599
                value_605 = local_t2p_l86_e42fdd540d_602
                value_606 = value_604 - value_605
                if 1024.0 == 0.0:
                    value_607 = float('nan') if value_606 == 0.0 or math.isnan(value_606) else math.copysign(float('inf'), value_606 * math.copysign(1.0, 1024.0))
                else:
                    value_607 = value_606 / 1024.0
                if 1024.0 == 0.0:
                    value_608 = float('nan')
                else:
                    try:
                        value_608 = math.fmod(value_607, 1024.0)
                    except ValueError:
                        value_608 = float('nan')
                local_t2p_l87_b8501ed3b0_608 = value_608
                value_610 = local_t2p_l85_d19e62c43f_599
                value_611 = local_t2p_l86_e42fdd540d_602
                value_612 = value_610 - value_611
                value_613 = local_t2p_l87_b8501ed3b0_608
                value_614 = value_613 * 1024.0
                value_615 = value_612 - value_614
                if 1048576.0 == 0.0:
                    value_616 = float('nan') if value_615 == 0.0 or math.isnan(value_615) else math.copysign(float('inf'), value_615 * math.copysign(1.0, 1048576.0))
                else:
                    value_616 = value_615 / 1048576.0
                local_t2p_l88_53a4f681e3_616 = value_616
                local_t2p_l89_8ab40717a2_617 = 0.0
                while True:
                    value_619 = local_t2p_l89_8ab40717a2_617
                    value_620 = local_t2p_l84_b80febd6a6_595
                    if value_620 is None:
                        raise PortableFault(1, None)
                    value_621 = value_620._value if not value_620._state else value_620.get()
                    value_622 = (value_621._fields[2].get() if value_621._addressed & (1 << 2) else value_621._fields[2])
                    if value_622 is None:
                        raise PortableFault(1, None)
                    value_623 = value_622._value if not value_622._state else value_622.get()
                    value_624 = len(value_623.cells)
                    value_625 = int(value_624) & ((1 << 64) - 1)
                    value_626 = float(value_625)
                    value_627 = value_619 < value_626
                    value_628 = value_627
                    if not value_628:
                        break
                    try:
                        value_629 = local_t2p_l84_b80febd6a6_595
                        if value_629 is None:
                            raise PortableFault(1, None)
                        value_630 = value_629._value if not value_629._state else value_629.get()
                        value_631 = (value_630._fields[2].get() if value_630._addressed & (1 << 2) else value_630._fields[2])
                        if value_631 is None:
                            raise PortableFault(1, None)
                        value_632 = value_631._value if not value_631._state else value_631.get()
                        value_633 = local_t2p_l89_8ab40717a2_617
                        value_634 = value_633
                        if math.isnan(value_634):
                            value_634 = 0
                        elif math.isinf(value_634):
                            value_634 = ((1 << 64) - 1) if value_634 > 0 else 0
                        else:
                            value_634 = int(value_634)
                        value_635 = int(value_634) & ((1 << 64) - 1)
                        if value_635 < 0 or value_635 >= len(value_632.cells):
                            raise PortableFault(1, None)
                        value_636 = value_632.cells[value_635]
                        value_636 = value_636._value if not value_636._state else value_636.get()
                        local_t2p_l90_7eadb0def4_636 = value_636
                        value_638 = local_t2p_l63_db453540ac_190
                        value_639 = not (value_638)
                        if value_639:
                            value_640 = local_t2p_l54_0591951947_22
                            value_641 = value_640 + ","
                            local_t2p_l54_0591951947_22 = value_641
                        else:
                            pass
                        local_t2p_l63_db453540ac_190 = False
                        value_642 = local_t2p_l54_0591951947_22
                        value_643 = value_642 + "{"
                        local_t2p_l54_0591951947_22 = value_643
                        value_644 = local_t2p_l84_b80febd6a6_595
                        if value_644 is None:
                            raise PortableFault(1, None)
                        value_645 = value_644._value if not value_644._state else value_644.get()
                        value_646 = (value_645._fields[0].get() if value_645._addressed & (1 << 0) else value_645._fields[0])
                        value_647 = value_646 != ""
                        if value_647:
                            value_648 = local_t2p_l54_0591951947_22
                            value_649 = local_t2p_l84_b80febd6a6_595
                            if value_649 is None:
                                raise PortableFault(1, None)
                            value_650 = value_649._value if not value_649._state else value_649.get()
                            value_651 = (value_650._fields[0].get() if value_650._addressed & (1 << 0) else value_650._fields[0])
                            value_652 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_651, True)
                            value_653 = "\"pseudo\":" + value_652
                            value_654 = value_653 + ","
                            value_655 = value_648 + value_654
                            local_t2p_l54_0591951947_22 = value_655
                        else:
                            pass
                        value_656 = local_t2p_l54_0591951947_22
                        value_657 = local_t2p_l90_7eadb0def4_636
                        if value_657 is None:
                            raise PortableFault(1, None)
                        value_658 = value_657._value if not value_657._state else value_657.get()
                        value_659 = (value_658._fields[0].get() if value_658._addressed & (1 << 0) else value_658._fields[0])
                        value_660 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_659, True)
                        value_661 = "\"name\":" + value_660
                        value_662 = value_661 + ",\"value\":"
                        value_663 = local_t2p_l90_7eadb0def4_636
                        if value_663 is None:
                            raise PortableFault(1, None)
                        value_664 = value_663._value if not value_663._state else value_663.get()
                        value_665 = (value_664._fields[1].get() if value_664._addressed & (1 << 1) else value_664._fields[1])
                        value_666 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_665, True)
                        value_667 = value_662 + value_666
                        value_668 = value_667 + ",\"important\":"
                        value_669 = local_t2p_l90_7eadb0def4_636
                        if value_669 is None:
                            raise PortableFault(1, None)
                        value_670 = value_669._value if not value_669._state else value_669.get()
                        value_671 = (value_670._fields[2].get() if value_670._addressed & (1 << 2) else value_670._fields[2])
                        if value_671:
                            value_672 = "true"
                        else:
                            value_672 = "false"
                        value_673 = value_668 + value_672
                        value_674 = value_673 + ",\"ids\":"
                        value_675 = local_t2p_l88_53a4f681e3_616
                        local_t2p_l91_73f9084c56_675 = value_675
                        value_677 = local_t2p_l91_73f9084c56_675
                        value_678 = value_677 == 0.0
                        if value_678:
                            value_679 = "0"
                        else:
                            value_680 = local_t2p_l91_73f9084c56_675
                            value_681 = _t2p_float_text(value_680, 64, "Decimal")
                            value_679 = value_681
                        value_682 = value_679
                        value_683 = value_674 + value_682
                        value_684 = value_683 + ",\"classes\":"
                        value_685 = local_t2p_l87_b8501ed3b0_608
                        local_t2p_l92_887e886a3b_685 = value_685
                        value_687 = local_t2p_l92_887e886a3b_685
                        value_688 = value_687 == 0.0
                        if value_688:
                            value_689 = "0"
                        else:
                            value_690 = local_t2p_l92_887e886a3b_685
                            value_691 = _t2p_float_text(value_690, 64, "Decimal")
                            value_689 = value_691
                        value_692 = value_689
                        value_693 = value_684 + value_692
                        value_694 = value_693 + ",\"types\":"
                        value_695 = local_t2p_l86_e42fdd540d_602
                        local_t2p_l93_bae8f70828_695 = value_695
                        value_697 = local_t2p_l93_bae8f70828_695
                        value_698 = value_697 == 0.0
                        if value_698:
                            value_699 = "0"
                        else:
                            value_700 = local_t2p_l93_bae8f70828_695
                            value_701 = _t2p_float_text(value_700, 64, "Decimal")
                            value_699 = value_701
                        value_702 = value_699
                        value_703 = value_694 + value_702
                        value_704 = value_703 + "}"
                        value_705 = value_656 + value_704
                        local_t2p_l54_0591951947_22 = value_705
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_706 = local_t2p_l89_8ab40717a2_617
                        value_707 = value_706 + 1.0
                        local_t2p_l89_8ab40717a2_617 = value_707
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_708 = local_t2p_l83_8862fa430a_580
                value_709 = value_708 + 1.0
                local_t2p_l83_8862fa430a_580 = value_709
            except _Continue:
                continue
            except _Break:
                break
        value_710 = local_t2p_l54_0591951947_22
        value_711 = value_710 + "]}"
        return value_711
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_4250630fc1 = False
def fn_t2p_rt_browser_presentation_ts_jsBrowser_4250630fc1(state, local_t2p_l94_457d2acd90_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_4250630fc1"
    if not _by_value:
        local_t2p_l94_457d2acd90_0 = local_t2p_l94_457d2acd90_0._value if not local_t2p_l94_457d2acd90_0._state else local_t2p_l94_457d2acd90_0.get()
    global _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_4250630fc1, unit_39a64f92dd72, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_4250630fc1:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_6 as unit_39a64f92dd72
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_presentation_ts_jsBrowser_4250630fc1 = True
    try:
        value_2 = fn_t2p_rt_browser_presentation_ts_active_16_cd099500f8(state)
        value_3 = not (value_2)
        if value_3:
            def value_4():
                def invoke():
                    return fn_t2p_rt_browser_presentation_ts_t2p_stati_73ed190e3a(state)
                def clone():
                    return value_4()
                return _Function(fn_t2p_rt_browser_presentation_ts_t2p_stati_73ed190e3a, invoke, clone, state._function_code(fn_t2p_rt_browser_presentation_ts_t2p_stati_73ed190e3a), (state, ))
            value_5 = value_4()
            return value_5
        else:
            pass
        value_6 = local_t2p_l94_457d2acd90_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        local_t2p_l95_83189293b8_10 = value_10
        value_12 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, "TAGC_FRAME_FULL", True)
        local_t2p_l96_15cb31a92e_12 = value_12
        value_14 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, "TAGC_FRAME_STATS", True)
        local_t2p_l97_710aa6b62f_14 = value_14
        value_16 = _Vector([], 0)
        local_t2p_l98_fb80d8a83a_16 = _Cell(value_16)
        value_18 = local_t2p_l98_fb80d8a83a_16
        value_19 = value_18
        local_t2p_l99_92f082e013_19 = _Cell(value_19)
        value_21 = _Vector([], 0)
        local_t2p_l100_b145b592de_21 = _Cell(value_21)
        value_23 = local_t2p_l100_b145b592de_21
        value_24 = value_23
        local_t2p_l101_11840e347f_24 = _Cell(value_24)
        value_26 = local_t2p_l95_83189293b8_10
        value_27 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f(state, value_26, True)
        local_t2p_l102_cfdbf1cea5_27 = value_27
        value_29 = -(1.0)
        local_t2p_l103_c6600a5705_29 = _Cell(value_29)
        value_31 = -(2.0)
        local_t2p_l104_7e36effbcb_31 = _Cell(value_31)
        value_33 = -(1.0)
        local_t2p_l105_94afa48e74_33 = _Cell(value_33)
        value_35 = -(1.0)
        local_t2p_l106_ce297db04e_35 = _Cell(value_35)
        value_37 = _Vector([], 0)
        local_t2p_l107_4e12ac27c8_37 = _Cell(value_37)
        value_39 = local_t2p_l107_4e12ac27c8_37
        value_40 = value_39
        local_t2p_l108_d9cd7b3475_40 = _Cell(value_40)
        value_42 = local_t2p_l94_457d2acd90_0
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l95_83189293b8_10
        value_45 = _Cell(value_44)
        value_46 = local_t2p_l96_15cb31a92e_12
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l97_710aa6b62f_14
        value_49 = _Cell(value_48)
        value_50 = local_t2p_l99_92f082e013_19
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l101_11840e347f_24
        value_53 = _Cell(value_52)
        value_54 = local_t2p_l102_cfdbf1cea5_27
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l103_c6600a5705_29
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l104_7e36effbcb_31
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l105_94afa48e74_33
        value_61 = _Cell(value_60)
        value_62 = local_t2p_l106_ce297db04e_35
        value_63 = _Cell(value_62)
        value_64 = local_t2p_l108_d9cd7b3475_40
        value_65 = _Cell(value_64)
        def value_66(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
            def invoke():
                return fn_t2p_rt_browser_presentation_ts_t2p_stati_469384f749(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11)
            def clone():
                value_67 = capture0._value if not capture0._state else capture0.get()
                value_68 = _Cell(value_67)
                value_69 = capture1._value if not capture1._state else capture1.get()
                value_70 = _Cell(value_69)
                value_71 = capture2._value if not capture2._state else capture2.get()
                value_72 = _Cell(value_71)
                value_73 = capture3._value if not capture3._state else capture3.get()
                value_74 = _Cell(value_73)
                value_75 = capture4._value if not capture4._state else capture4.get()
                value_76 = _Cell(value_75)
                value_77 = capture5._value if not capture5._state else capture5.get()
                value_78 = _Cell(value_77)
                value_79 = capture6._value if not capture6._state else capture6.get()
                value_80 = value_79.clone() if value_79 is not None else None
                value_81 = _Cell(value_80)
                value_82 = capture7._value if not capture7._state else capture7.get()
                value_83 = _Cell(value_82)
                value_84 = capture8._value if not capture8._state else capture8.get()
                value_85 = _Cell(value_84)
                value_86 = capture9._value if not capture9._state else capture9.get()
                value_87 = _Cell(value_86)
                value_88 = capture10._value if not capture10._state else capture10.get()
                value_89 = _Cell(value_88)
                value_90 = capture11._value if not capture11._state else capture11.get()
                value_91 = _Cell(value_90)
                return value_66(value_68, value_70, value_72, value_74, value_76, value_78, value_81, value_83, value_85, value_87, value_89, value_91)
            return _Function(fn_t2p_rt_browser_presentation_ts_t2p_stati_469384f749, invoke, clone, state._function_code(fn_t2p_rt_browser_presentation_ts_t2p_stati_469384f749), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
        value_92 = value_66(value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65)
        return value_92
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_presentation_ts_jsBrowser_b68740d057(state, local_t2p_l109_9cb708f1bd_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_jsBrowser_b68740d057"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
    try:
        value_2 = local_t2p_l109_9cb708f1bd_0
        value_3 = fn_t2p_rt_browser_presentation_ts_jsBrowser_4250630fc1(state, value_2, True)
        local_t2p_l110_ea352cdc7a_3 = value_3
        value_5 = local_t2p_l110_ea352cdc7a_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5.invoke()
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_presentation_ts_t2p_stati_73ed190e3a(state) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_stati_73ed190e3a"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_presentation_ts_t2p_stati_5c34eae187(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2, local_t2p_l114_c1b047f1d0_3, local_t2p_l115_7d3eede67d_4, local_t2p_l116_1b5eaeac14_5, local_t2p_l117_eddef7ff3e_6, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_stati_5c34eae187"
    if not _by_value:
        local_t2p_l111_90fcc95819_0 = local_t2p_l111_90fcc95819_0._value if not local_t2p_l111_90fcc95819_0._state else local_t2p_l111_90fcc95819_0.get()
        local_t2p_l112_d2555c70f0_1 = local_t2p_l112_d2555c70f0_1._value if not local_t2p_l112_d2555c70f0_1._state else local_t2p_l112_d2555c70f0_1.get()
        local_t2p_l113_2af19f2002_2 = local_t2p_l113_2af19f2002_2._value if not local_t2p_l113_2af19f2002_2._state else local_t2p_l113_2af19f2002_2.get()
        local_t2p_l114_c1b047f1d0_3 = local_t2p_l114_c1b047f1d0_3._value if not local_t2p_l114_c1b047f1d0_3._state else local_t2p_l114_c1b047f1d0_3.get()
        local_t2p_l115_7d3eede67d_4 = local_t2p_l115_7d3eede67d_4._value if not local_t2p_l115_7d3eede67d_4._state else local_t2p_l115_7d3eede67d_4.get()
        local_t2p_l116_1b5eaeac14_5 = local_t2p_l116_1b5eaeac14_5._value if not local_t2p_l116_1b5eaeac14_5._state else local_t2p_l116_1b5eaeac14_5.get()
        local_t2p_l117_eddef7ff3e_6 = local_t2p_l117_eddef7ff3e_6._value if not local_t2p_l117_eddef7ff3e_6._state else local_t2p_l117_eddef7ff3e_6.get()
    try:
        value_8 = local_t2p_l111_90fcc95819_0
        value_9 = local_t2p_l117_eddef7ff3e_6
        value_10 = local_t2p_l116_1b5eaeac14_5
        value_11 = local_t2p_l112_d2555c70f0_1
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = local_t2p_l114_c1b047f1d0_3
        value_14 = local_t2p_l115_7d3eede67d_4
        value_15 = local_t2p_l113_2af19f2002_2
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = local_t2p_l117_eddef7ff3e_6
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
        value_22 = fn_t2p_rt_browser_presentation_ts_renderNod_58fd7b3263(state, value_8, value_9, value_10, value_12, value_13, value_14, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_469384f749 = False
def fn_t2p_rt_browser_presentation_ts_t2p_stati_469384f749(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6, local_t2p_l125_dfc203f750_7, local_t2p_l126_a538c967b7_8, local_t2p_l127_ca7e0756c7_9, local_t2p_l128_3a025aedb1_10, local_t2p_l129_56603719a4_11, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_presentation_ts_t2p_stati_469384f749"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
        local_t2p_l119_ee62bc8e3f_1 = local_t2p_l119_ee62bc8e3f_1._value if not local_t2p_l119_ee62bc8e3f_1._state else local_t2p_l119_ee62bc8e3f_1.get()
        local_t2p_l120_83e9545801_2 = local_t2p_l120_83e9545801_2._value if not local_t2p_l120_83e9545801_2._state else local_t2p_l120_83e9545801_2.get()
        local_t2p_l121_e79894b9e9_3 = local_t2p_l121_e79894b9e9_3._value if not local_t2p_l121_e79894b9e9_3._state else local_t2p_l121_e79894b9e9_3.get()
        local_t2p_l122_6062ad4e09_4 = local_t2p_l122_6062ad4e09_4._value if not local_t2p_l122_6062ad4e09_4._state else local_t2p_l122_6062ad4e09_4.get()
        local_t2p_l123_b768544202_5 = local_t2p_l123_b768544202_5._value if not local_t2p_l123_b768544202_5._state else local_t2p_l123_b768544202_5.get()
        local_t2p_l124_90f030d837_6 = local_t2p_l124_90f030d837_6._value if not local_t2p_l124_90f030d837_6._state else local_t2p_l124_90f030d837_6.get()
        local_t2p_l125_dfc203f750_7 = local_t2p_l125_dfc203f750_7._value if not local_t2p_l125_dfc203f750_7._state else local_t2p_l125_dfc203f750_7.get()
        local_t2p_l126_a538c967b7_8 = local_t2p_l126_a538c967b7_8._value if not local_t2p_l126_a538c967b7_8._state else local_t2p_l126_a538c967b7_8.get()
        local_t2p_l127_ca7e0756c7_9 = local_t2p_l127_ca7e0756c7_9._value if not local_t2p_l127_ca7e0756c7_9._state else local_t2p_l127_ca7e0756c7_9.get()
        local_t2p_l128_3a025aedb1_10 = local_t2p_l128_3a025aedb1_10._value if not local_t2p_l128_3a025aedb1_10._state else local_t2p_l128_3a025aedb1_10.get()
        local_t2p_l129_56603719a4_11 = local_t2p_l129_56603719a4_11._value if not local_t2p_l129_56603719a4_11._state else local_t2p_l129_56603719a4_11.get()
    global _linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_469384f749, unit_39a64f92dd72, unit_3aedb8bf3be5, unit_978244ecfe9e, unit_a3f5c78ce292, unit_afafec92a2a5, unit_bc6bfd611a40, unit_be57b8cdc201, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_469384f749:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_6 as unit_39a64f92dd72
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_presentation_ts_t2p_stati_469384f749 = True
    try:
        value_13 = local_t2p_l118_0f6ac37989_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
        value_18 = value_17 > 0.0
        if value_18:
            value_20 = local_t2p_l118_0f6ac37989_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
            value_19 = value_24
        else:
            value_25 = state.global_t2p_rt_browser_presentation_ts_windowWid_822c88feae
            value_25 = value_25._value if not value_25._state else value_25.get()
            value_19 = value_25
        local_t2p_l130_57da4bd172_25 = value_19
        value_27 = local_t2p_l118_0f6ac37989_0
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
        value_32 = value_31 > 0.0
        if value_32:
            value_34 = local_t2p_l118_0f6ac37989_0
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = (value_37._fields[6].get() if value_37._addressed & (1 << 6) else value_37._fields[6])
            value_33 = value_38
        else:
            value_39 = state.global_t2p_rt_browser_presentation_ts_windowHei_d6cff5197f
            value_39 = value_39._value if not value_39._state else value_39.get()
            value_33 = value_39
        local_t2p_l131_8161343142_39 = value_33
        value_41 = local_t2p_l118_0f6ac37989_0
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[10].get() if value_42._addressed & (1 << 10) else value_42._fields[10])
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
        if value_45:
            value_47 = local_t2p_l118_0f6ac37989_0
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = (value_48._fields[10].get() if value_48._addressed & (1 << 10) else value_48._fields[10])
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
            value_46 = value_51
        else:
            value_52 = -(1.0)
            value_46 = value_52
        local_t2p_l132_5f21fb8a24_52 = value_46
        value_54 = -(1.0)
        value_55 = local_t2p_l132_5f21fb8a24_52
        value_56 = -(1.0)
        value_57 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssSelectorObser_57451bbd36(True, value_54, value_55, False, value_56)
        local_t2p_l133_93c8fd8dd5_57 = _Cell(value_57)
        value_59 = local_t2p_l133_93c8fd8dd5_57
        value_60 = value_59
        local_t2p_l134_a802cd0be7_60 = value_60
        value_62 = local_t2p_l120_83e9545801_2
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
        value_65 = value_64 == "1"
        value_66 = value_65
        if not value_65:
            value_67 = local_t2p_l122_6062ad4e09_4
            if value_67 is None:
                raise PortableFault(1, None)
            value_68 = value_67._value if not value_67._state else value_67.get()
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = len(value_69.cells)
            value_71 = int(value_70) & ((1 << 64) - 1)
            value_72 = float(value_71)
            value_73 = local_t2p_l119_ee62bc8e3f_1
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_77 = len(value_76.cells)
            value_78 = int(value_77) & ((1 << 64) - 1)
            value_79 = float(value_78)
            value_80 = value_72 > value_79
            value_66 = value_80
        local_t2p_l135_096085a258_80 = value_66
        value_82 = local_t2p_l123_b768544202_5
        if value_82 is None:
            raise PortableFault(1, None)
        value_83 = value_82._value if not value_82._state else value_82.get()
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83._value if not value_83._state else value_83.get()
        value_85 = len(value_84.cells)
        value_86 = int(value_85) & ((1 << 64) - 1)
        value_87 = float(value_86)
        value_88 = local_t2p_l118_0f6ac37989_0
        if value_88 is None:
            raise PortableFault(1, None)
        value_89 = value_88._value if not value_88._state else value_88.get()
        value_90 = (value_89._fields[12].get() if value_89._addressed & (1 << 12) else value_89._fields[12])
        if value_90 is None:
            raise PortableFault(1, None)
        value_91 = value_90._value if not value_90._state else value_90.get()
        value_92 = len(value_91.cells)
        value_93 = int(value_92) & ((1 << 64) - 1)
        value_94 = float(value_93)
        value_95 = value_87 != value_94
        value_96 = value_95
        if not value_95:
            value_97 = local_t2p_l127_ca7e0756c7_9
            if value_97 is None:
                raise PortableFault(1, None)
            value_98 = value_97._value if not value_97._state else value_97.get()
            value_99 = local_t2p_l130_57da4bd172_25
            value_100 = value_98 != value_99
            value_96 = value_100
        value_101 = value_96
        if not value_96:
            value_102 = local_t2p_l128_3a025aedb1_10
            if value_102 is None:
                raise PortableFault(1, None)
            value_103 = value_102._value if not value_102._state else value_102.get()
            value_104 = local_t2p_l131_8161343142_39
            value_105 = value_103 != value_104
            value_101 = value_105
        local_t2p_l136_ae846fa7aa_105 = value_101
        local_t2p_l137_81d478ef98_106 = 0.0
        while True:
            value_108 = local_t2p_l137_81d478ef98_106
            value_109 = local_t2p_l118_0f6ac37989_0
            if value_109 is None:
                raise PortableFault(1, None)
            value_110 = value_109._value if not value_109._state else value_109.get()
            value_111 = (value_110._fields[12].get() if value_110._addressed & (1 << 12) else value_110._fields[12])
            if value_111 is None:
                raise PortableFault(1, None)
            value_112 = value_111._value if not value_111._state else value_111.get()
            value_113 = len(value_112.cells)
            value_114 = int(value_113) & ((1 << 64) - 1)
            value_115 = float(value_114)
            value_116 = value_108 < value_115
            value_117 = value_116
            if not value_117:
                break
            try:
                value_118 = local_t2p_l118_0f6ac37989_0
                if value_118 is None:
                    raise PortableFault(1, None)
                value_119 = value_118._value if not value_118._state else value_118.get()
                value_120 = (value_119._fields[12].get() if value_119._addressed & (1 << 12) else value_119._fields[12])
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_122 = local_t2p_l137_81d478ef98_106
                value_123 = value_122
                if math.isnan(value_123):
                    value_123 = 0
                elif math.isinf(value_123):
                    value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                else:
                    value_123 = int(value_123)
                value_124 = int(value_123) & ((1 << 64) - 1)
                if value_124 < 0 or value_124 >= len(value_121.cells):
                    raise PortableFault(1, None)
                value_125 = value_121.cells[value_124]
                value_125 = value_125._value if not value_125._state else value_125.get()
                local_t2p_l138_ca7e7b6362_125 = value_125
                value_127 = local_t2p_l138_ca7e7b6362_125
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127._value if not value_127._state else value_127.get()
                value_129 = (value_128._fields[4].get() if value_128._addressed & (1 << 4) else value_128._fields[4])
                if value_129 is None:
                    raise PortableFault(1, None)
                value_130 = value_129.invoke()
                value_131 = local_t2p_l137_81d478ef98_106
                value_132 = local_t2p_l123_b768544202_5
                if value_132 is None:
                    raise PortableFault(1, None)
                value_133 = value_132._value if not value_132._state else value_132.get()
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133._value if not value_133._state else value_133.get()
                value_135 = len(value_134.cells)
                value_136 = int(value_135) & ((1 << 64) - 1)
                value_137 = float(value_136)
                value_138 = value_131 >= value_137
                value_139 = value_138
                if not value_138:
                    value_140 = local_t2p_l123_b768544202_5
                    if value_140 is None:
                        raise PortableFault(1, None)
                    value_141 = value_140._value if not value_140._state else value_140.get()
                    if value_141 is None:
                        raise PortableFault(1, None)
                    value_142 = value_141._value if not value_141._state else value_141.get()
                    value_143 = local_t2p_l137_81d478ef98_106
                    value_144 = value_143
                    if math.isnan(value_144):
                        value_144 = 0
                    elif math.isinf(value_144):
                        value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                    else:
                        value_144 = int(value_144)
                    value_145 = int(value_144) & ((1 << 64) - 1)
                    if value_145 < 0 or value_145 >= len(value_142.cells):
                        raise PortableFault(1, None)
                    value_146 = value_142.cells[value_145]
                    value_146 = value_146._value if not value_146._state else value_146.get()
                    if value_146 is None:
                        raise PortableFault(1, None)
                    value_147 = value_146._value if not value_146._state else value_146.get()
                    value_148 = (value_147._fields[0].get() if value_147._addressed & (1 << 0) else value_147._fields[0])
                    value_149 = local_t2p_l138_ca7e7b6362_125
                    if value_149 is None:
                        raise PortableFault(1, None)
                    value_150 = value_149._value if not value_149._state else value_149.get()
                    value_151 = (value_150._fields[1].get() if value_150._addressed & (1 << 1) else value_150._fields[1])
                    value_152 = _reference_identity(value_148) != _reference_identity(value_151)
                    value_139 = value_152
                if value_139:
                    local_t2p_l136_ae846fa7aa_105 = True
                    raise _Continue()
                else:
                    pass
                value_153 = local_t2p_l123_b768544202_5
                if value_153 is None:
                    raise PortableFault(1, None)
                value_154 = value_153._value if not value_153._state else value_153.get()
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154._value if not value_154._state else value_154.get()
                value_156 = local_t2p_l137_81d478ef98_106
                value_157 = value_156
                if math.isnan(value_157):
                    value_157 = 0
                elif math.isinf(value_157):
                    value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
                else:
                    value_157 = int(value_157)
                value_158 = int(value_157) & ((1 << 64) - 1)
                if value_158 < 0 or value_158 >= len(value_155.cells):
                    raise PortableFault(1, None)
                value_159 = value_155.cells[value_158]
                value_159 = value_159._value if not value_159._state else value_159.get()
                local_t2p_l139_5521bc3a57_159 = value_159
                value_161 = local_t2p_l139_5521bc3a57_159
                if value_161 is None:
                    raise PortableFault(1, None)
                value_162 = value_161._value if not value_161._state else value_161.get()
                value_163 = (value_162._fields[1].get() if value_162._addressed & (1 << 1) else value_162._fields[1])
                value_164 = local_t2p_l138_ca7e7b6362_125
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164._value if not value_164._state else value_164.get()
                value_166 = (value_165._fields[2].get() if value_165._addressed & (1 << 2) else value_165._fields[2])
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166._value if not value_166._state else value_166.get()
                value_168 = (value_167._fields[0].get() if value_167._addressed & (1 << 0) else value_167._fields[0])
                value_169 = value_163 != value_168
                value_170 = value_169
                if not value_169:
                    value_171 = local_t2p_l139_5521bc3a57_159
                    if value_171 is None:
                        raise PortableFault(1, None)
                    value_172 = value_171._value if not value_171._state else value_171.get()
                    value_173 = (value_172._fields[2].get() if value_172._addressed & (1 << 2) else value_172._fields[2])
                    value_174 = local_t2p_l138_ca7e7b6362_125
                    if value_174 is None:
                        raise PortableFault(1, None)
                    value_175 = value_174._value if not value_174._state else value_174.get()
                    value_176 = (value_175._fields[2].get() if value_175._addressed & (1 << 2) else value_175._fields[2])
                    if value_176 is None:
                        raise PortableFault(1, None)
                    value_177 = value_176._value if not value_176._state else value_176.get()
                    value_178 = (value_177._fields[1].get() if value_177._addressed & (1 << 1) else value_177._fields[1])
                    value_179 = value_173 != value_178
                    value_170 = value_179
                if value_170:
                    local_t2p_l136_ae846fa7aa_105 = True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_180 = local_t2p_l137_81d478ef98_106
                value_181 = value_180 + 1.0
                local_t2p_l137_81d478ef98_106 = value_181
            except _Continue:
                continue
            except _Break:
                break
        value_182 = local_t2p_l136_ae846fa7aa_105
        if value_182:
            value_183 = local_t2p_l123_b768544202_5
            value_184 = _Vector([], 0)
            local_t2p_l140_e536a2cffc_184 = _Cell(value_184)
            value_186 = local_t2p_l140_e536a2cffc_184
            value_187 = value_186
            if value_183 is None:
                raise PortableFault(1, None)
            value_183._value = value_187
            value_183._state = 0
            local_t2p_l135_096085a258_80 = True
            local_t2p_l141_870182163f_187 = 0.0
            while True:
                value_189 = local_t2p_l141_870182163f_187
                value_190 = local_t2p_l118_0f6ac37989_0
                if value_190 is None:
                    raise PortableFault(1, None)
                value_191 = value_190._value if not value_190._state else value_190.get()
                value_192 = (value_191._fields[12].get() if value_191._addressed & (1 << 12) else value_191._fields[12])
                if value_192 is None:
                    raise PortableFault(1, None)
                value_193 = value_192._value if not value_192._state else value_192.get()
                value_194 = len(value_193.cells)
                value_195 = int(value_194) & ((1 << 64) - 1)
                value_196 = float(value_195)
                value_197 = value_189 < value_196
                value_198 = value_197
                if not value_198:
                    break
                try:
                    value_199 = local_t2p_l118_0f6ac37989_0
                    if value_199 is None:
                        raise PortableFault(1, None)
                    value_200 = value_199._value if not value_199._state else value_199.get()
                    value_201 = (value_200._fields[12].get() if value_200._addressed & (1 << 12) else value_200._fields[12])
                    if value_201 is None:
                        raise PortableFault(1, None)
                    value_202 = value_201._value if not value_201._state else value_201.get()
                    value_203 = local_t2p_l141_870182163f_187
                    value_204 = value_203
                    if math.isnan(value_204):
                        value_204 = 0
                    elif math.isinf(value_204):
                        value_204 = ((1 << 64) - 1) if value_204 > 0 else 0
                    else:
                        value_204 = int(value_204)
                    value_205 = int(value_204) & ((1 << 64) - 1)
                    if value_205 < 0 or value_205 >= len(value_202.cells):
                        raise PortableFault(1, None)
                    value_206 = value_202.cells[value_205]
                    value_206 = value_206._value if not value_206._state else value_206.get()
                    local_t2p_l142_7614050236_206 = value_206
                    value_208 = _Vector([], 0)
                    local_t2p_l143_6d81c35155_208 = _Cell(value_208)
                    value_210 = local_t2p_l143_6d81c35155_208
                    value_211 = value_210
                    local_t2p_l144_afba9a0f90_211 = value_211
                    local_t2p_l145_0cd52f4c23_212 = 0.0
                    while True:
                        value_214 = local_t2p_l145_0cd52f4c23_212
                        value_215 = local_t2p_l142_7614050236_206
                        if value_215 is None:
                            raise PortableFault(1, None)
                        value_216 = value_215._value if not value_215._state else value_215.get()
                        value_217 = (value_216._fields[1].get() if value_216._addressed & (1 << 1) else value_216._fields[1])
                        if value_217 is None:
                            raise PortableFault(1, None)
                        value_218 = value_217._value if not value_217._state else value_217.get()
                        value_219 = (value_218._fields[1].get() if value_218._addressed & (1 << 1) else value_218._fields[1])
                        if value_219 is None:
                            raise PortableFault(1, None)
                        value_220 = value_219._value if not value_219._state else value_219.get()
                        value_221 = len(value_220.cells)
                        value_222 = int(value_221) & ((1 << 64) - 1)
                        value_223 = float(value_222)
                        value_224 = value_214 < value_223
                        value_225 = value_224
                        if not value_225:
                            break
                        try:
                            value_226 = local_t2p_l144_afba9a0f90_211
                            if value_226 is None:
                                raise PortableFault(1, None)
                            value_227 = value_226._value if not value_226._state else value_226.get()
                            def value_228():
                                nonlocal local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6, local_t2p_l125_dfc203f750_7, local_t2p_l126_a538c967b7_8, local_t2p_l127_ca7e0756c7_9, local_t2p_l128_3a025aedb1_10, local_t2p_l129_56603719a4_11, local_t2p_l130_57da4bd172_25, local_t2p_l131_8161343142_39, local_t2p_l132_5f21fb8a24_52, local_t2p_l135_096085a258_80, local_t2p_l136_ae846fa7aa_105, local_t2p_l141_870182163f_187, local_t2p_l145_0cd52f4c23_212
                                value_229 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssWeight_582____7f9d53cbec(0.0, 0.0, 0.0)
                                local_t2p_l146_e0c98ecf34_229 = _Cell(value_229)
                                value_231 = local_t2p_l146_e0c98ecf34_229
                                value_232 = value_231
                                return value_232
                            value_233 = value_228()
                            def value_234():
                                nonlocal local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6, local_t2p_l125_dfc203f750_7, local_t2p_l126_a538c967b7_8, local_t2p_l127_ca7e0756c7_9, local_t2p_l128_3a025aedb1_10, local_t2p_l129_56603719a4_11, local_t2p_l130_57da4bd172_25, local_t2p_l131_8161343142_39, local_t2p_l132_5f21fb8a24_52, local_t2p_l135_096085a258_80, local_t2p_l136_ae846fa7aa_105, local_t2p_l141_870182163f_187, local_t2p_l145_0cd52f4c23_212
                                value_235 = _Vector([], 0)
                                local_t2p_l147_f90dc91665_235 = _Cell(value_235)
                                value_237 = local_t2p_l147_f90dc91665_235
                                value_238 = value_237
                                return value_238
                            value_239 = value_234()
                            value_240 = Type_t2p_rt_browser_presentation_ts_RuleText__212dffaf8d(value_233, "", False, False, False, value_239)
                            local_t2p_l148_6d4368a803_240 = _Cell(value_240)
                            value_242 = local_t2p_l148_6d4368a803_240
                            value_243 = value_242
                            value_244 = value_227.capacity
                            try:
                                value_227.cells.append(_Cell(value_243))
                                value_245 = len(value_227.cells)
                                value_227.capacity = value_244 if value_245 <= value_244 else max(value_245, max(1, value_244 * 2))
                                if value_227.capacity != value_244:
                                    value_227.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_246 = local_t2p_l145_0cd52f4c23_212
                            value_247 = value_246 + 1.0
                            local_t2p_l145_0cd52f4c23_212 = value_247
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_248 = local_t2p_l123_b768544202_5
                    if value_248 is None:
                        raise PortableFault(1, None)
                    value_249 = value_248._value if not value_248._state else value_248.get()
                    if value_249 is None:
                        raise PortableFault(1, None)
                    value_250 = value_249._value if not value_249._state else value_249.get()
                    value_251 = local_t2p_l142_7614050236_206
                    if value_251 is None:
                        raise PortableFault(1, None)
                    value_252 = value_251._value if not value_251._state else value_251.get()
                    value_253 = (value_252._fields[1].get() if value_252._addressed & (1 << 1) else value_252._fields[1])
                    value_254 = local_t2p_l142_7614050236_206
                    if value_254 is None:
                        raise PortableFault(1, None)
                    value_255 = value_254._value if not value_254._state else value_254.get()
                    value_256 = (value_255._fields[2].get() if value_255._addressed & (1 << 2) else value_255._fields[2])
                    if value_256 is None:
                        raise PortableFault(1, None)
                    value_257 = value_256._value if not value_256._state else value_256.get()
                    value_258 = (value_257._fields[0].get() if value_257._addressed & (1 << 0) else value_257._fields[0])
                    value_259 = local_t2p_l142_7614050236_206
                    if value_259 is None:
                        raise PortableFault(1, None)
                    value_260 = value_259._value if not value_259._state else value_259.get()
                    value_261 = (value_260._fields[2].get() if value_260._addressed & (1 << 2) else value_260._fields[2])
                    if value_261 is None:
                        raise PortableFault(1, None)
                    value_262 = value_261._value if not value_261._state else value_261.get()
                    value_263 = (value_262._fields[1].get() if value_262._addressed & (1 << 1) else value_262._fields[1])
                    value_264 = local_t2p_l144_afba9a0f90_211
                    value_265 = Type_t2p_rt_browser_presentation_ts_SheetFram_4f8dd889e4(value_253, value_258, value_263, value_264)
                    local_t2p_l149_a3697c3e83_265 = _Cell(value_265)
                    value_267 = local_t2p_l149_a3697c3e83_265
                    value_268 = value_267
                    value_269 = value_250.capacity
                    try:
                        value_250.cells.append(_Cell(value_268))
                        value_270 = len(value_250.cells)
                        value_250.capacity = value_269 if value_270 <= value_269 else max(value_270, max(1, value_269 * 2))
                        if value_250.capacity != value_269:
                            value_250.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_271 = local_t2p_l141_870182163f_187
                    value_272 = value_271 + 1.0
                    local_t2p_l141_870182163f_187 = value_272
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        local_t2p_l150_e87f8ce08f_272 = 0.0
        while True:
            value_274 = local_t2p_l150_e87f8ce08f_272
            value_275 = local_t2p_l123_b768544202_5
            if value_275 is None:
                raise PortableFault(1, None)
            value_276 = value_275._value if not value_275._state else value_275.get()
            if value_276 is None:
                raise PortableFault(1, None)
            value_277 = value_276._value if not value_276._state else value_276.get()
            value_278 = len(value_277.cells)
            value_279 = int(value_278) & ((1 << 64) - 1)
            value_280 = float(value_279)
            value_281 = value_274 < value_280
            value_282 = value_281
            if not value_282:
                break
            try:
                value_283 = None
                try:
                    value_285 = local_t2p_l123_b768544202_5
                    if value_285 is None:
                        raise PortableFault(1, None)
                    value_286 = value_285._value if not value_285._state else value_285.get()
                    if value_286 is None:
                        raise PortableFault(1, None)
                    value_287 = value_286._value if not value_286._state else value_286.get()
                    value_288 = local_t2p_l150_e87f8ce08f_272
                    value_289 = value_288
                    if math.isnan(value_289):
                        value_289 = 0
                    elif math.isinf(value_289):
                        value_289 = ((1 << 64) - 1) if value_289 > 0 else 0
                    else:
                        value_289 = int(value_289)
                    value_290 = int(value_289) & ((1 << 64) - 1)
                    if value_290 < 0 or value_290 >= len(value_287.cells):
                        raise PortableFault(1, None)
                    value_291 = value_287.cells[value_290]
                    value_291 = value_291._value if not value_291._state else value_291.get()
                    if value_291 is None:
                        raise PortableFault(1, None)
                    value_292 = value_291._value if not value_291._state else value_291.get()
                    value_284 = value_292
                except PortableFault as value_293:
                    value_283 = value_293
                    value_284 = None
                value_294 = local_t2p_l118_0f6ac37989_0
                if value_294 is None:
                    raise PortableFault(1, None)
                value_295 = value_294._value if not value_294._state else value_294.get()
                value_296 = (value_295._fields[12].get() if value_295._addressed & (1 << 12) else value_295._fields[12])
                if value_296 is None:
                    raise PortableFault(1, None)
                value_297 = value_296._value if not value_296._state else value_296.get()
                value_298 = local_t2p_l150_e87f8ce08f_272
                value_299 = value_298
                if math.isnan(value_299):
                    value_299 = 0
                elif math.isinf(value_299):
                    value_299 = ((1 << 64) - 1) if value_299 > 0 else 0
                else:
                    value_299 = int(value_299)
                value_300 = int(value_299) & ((1 << 64) - 1)
                if value_300 < 0 or value_300 >= len(value_297.cells):
                    raise PortableFault(1, None)
                value_301 = value_297.cells[value_300]
                value_301 = value_301._value if not value_301._state else value_301.get()
                if value_301 is None:
                    raise PortableFault(1, None)
                value_302 = value_301._value if not value_301._state else value_301.get()
                value_303 = (value_302._fields[2].get() if value_302._addressed & (1 << 2) else value_302._fields[2])
                if value_303 is None:
                    raise PortableFault(1, None)
                value_304 = value_303._value if not value_303._state else value_303.get()
                value_305 = (value_304._fields[0].get() if value_304._addressed & (1 << 0) else value_304._fields[0])
                if value_283 is not None:
                    raise value_283
                value_284._cell(1).value = value_305
                value_306 = None
                try:
                    value_308 = local_t2p_l123_b768544202_5
                    if value_308 is None:
                        raise PortableFault(1, None)
                    value_309 = value_308._value if not value_308._state else value_308.get()
                    if value_309 is None:
                        raise PortableFault(1, None)
                    value_310 = value_309._value if not value_309._state else value_309.get()
                    value_311 = local_t2p_l150_e87f8ce08f_272
                    value_312 = value_311
                    if math.isnan(value_312):
                        value_312 = 0
                    elif math.isinf(value_312):
                        value_312 = ((1 << 64) - 1) if value_312 > 0 else 0
                    else:
                        value_312 = int(value_312)
                    value_313 = int(value_312) & ((1 << 64) - 1)
                    if value_313 < 0 or value_313 >= len(value_310.cells):
                        raise PortableFault(1, None)
                    value_314 = value_310.cells[value_313]
                    value_314 = value_314._value if not value_314._state else value_314.get()
                    if value_314 is None:
                        raise PortableFault(1, None)
                    value_315 = value_314._value if not value_314._state else value_314.get()
                    value_307 = value_315
                except PortableFault as value_316:
                    value_306 = value_316
                    value_307 = None
                value_317 = local_t2p_l118_0f6ac37989_0
                if value_317 is None:
                    raise PortableFault(1, None)
                value_318 = value_317._value if not value_317._state else value_317.get()
                value_319 = (value_318._fields[12].get() if value_318._addressed & (1 << 12) else value_318._fields[12])
                if value_319 is None:
                    raise PortableFault(1, None)
                value_320 = value_319._value if not value_319._state else value_319.get()
                value_321 = local_t2p_l150_e87f8ce08f_272
                value_322 = value_321
                if math.isnan(value_322):
                    value_322 = 0
                elif math.isinf(value_322):
                    value_322 = ((1 << 64) - 1) if value_322 > 0 else 0
                else:
                    value_322 = int(value_322)
                value_323 = int(value_322) & ((1 << 64) - 1)
                if value_323 < 0 or value_323 >= len(value_320.cells):
                    raise PortableFault(1, None)
                value_324 = value_320.cells[value_323]
                value_324 = value_324._value if not value_324._state else value_324.get()
                if value_324 is None:
                    raise PortableFault(1, None)
                value_325 = value_324._value if not value_324._state else value_324.get()
                value_326 = (value_325._fields[2].get() if value_325._addressed & (1 << 2) else value_325._fields[2])
                if value_326 is None:
                    raise PortableFault(1, None)
                value_327 = value_326._value if not value_326._state else value_326.get()
                value_328 = (value_327._fields[1].get() if value_327._addressed & (1 << 1) else value_327._fields[1])
                if value_306 is not None:
                    raise value_306
                value_307._cell(2).value = value_328
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_329 = local_t2p_l150_e87f8ce08f_272
                value_330 = value_329 + 1.0
                local_t2p_l150_e87f8ce08f_272 = value_330
            except _Continue:
                continue
            except _Break:
                break
        value_331 = local_t2p_l118_0f6ac37989_0
        if value_331 is None:
            raise PortableFault(1, None)
        value_332 = value_331._value if not value_331._state else value_331.get()
        value_333 = (value_332._fields[12].get() if value_332._addressed & (1 << 12) else value_332._fields[12])
        if value_333 is None:
            raise PortableFault(1, None)
        value_334 = value_333._value if not value_333._state else value_333.get()
        value_335 = len(value_334.cells)
        value_336 = int(value_335) & ((1 << 64) - 1)
        value_337 = float(value_336)
        value_338 = value_337 > 0.0
        value_339 = value_338
        if value_338:
            value_340 = local_t2p_l118_0f6ac37989_0
            if value_340 is None:
                raise PortableFault(1, None)
            value_341 = value_340._value if not value_340._state else value_340.get()
            value_342 = (value_341._fields[12].get() if value_341._addressed & (1 << 12) else value_341._fields[12])
            if value_342 is None:
                raise PortableFault(1, None)
            value_343 = value_342._value if not value_342._state else value_342.get()
            value_344 = 0.0
            if math.isnan(value_344):
                value_344 = 0
            elif math.isinf(value_344):
                value_344 = ((1 << 64) - 1) if value_344 > 0 else 0
            else:
                value_344 = int(value_344)
            value_345 = int(value_344) & ((1 << 64) - 1)
            if value_345 < 0 or value_345 >= len(value_343.cells):
                raise PortableFault(1, None)
            value_346 = value_343.cells[value_345]
            value_346 = value_346._value if not value_346._state else value_346.get()
            if value_346 is None:
                raise PortableFault(1, None)
            value_347 = value_346._value if not value_346._state else value_346.get()
            value_348 = (value_347._fields[2].get() if value_347._addressed & (1 << 2) else value_347._fields[2])
            if value_348 is None:
                raise PortableFault(1, None)
            value_349 = value_348._value if not value_348._state else value_348.get()
            value_350 = (value_349._fields[0].get() if value_349._addressed & (1 << 0) else value_349._fields[0])
            value_339 = value_350
        local_t2p_l151_9fc4f6207a_350 = value_339
        value_352 = local_t2p_l129_56603719a4_11
        if value_352 is None:
            raise PortableFault(1, None)
        value_353 = value_352._value if not value_352._state else value_352.get()
        local_t2p_l152_3241db987f_353 = value_353
        value_355 = local_t2p_l125_dfc203f750_7
        if value_355 is None:
            raise PortableFault(1, None)
        value_356 = value_355._value if not value_355._state else value_355.get()
        value_357 = local_t2p_l119_ee62bc8e3f_1
        if value_357 is None:
            raise PortableFault(1, None)
        value_358 = value_357._value if not value_357._state else value_357.get()
        value_359 = (value_358._fields[5].get() if value_358._addressed & (1 << 5) else value_358._fields[5])
        value_360 = value_356 != value_359
        local_t2p_l153_32630c5be0_360 = value_360
        value_362 = local_t2p_l129_56603719a4_11
        value_363 = local_t2p_l120_83e9545801_2
        if value_363 is None:
            raise PortableFault(1, None)
        value_364 = value_363._value if not value_363._state else value_363.get()
        value_365 = (value_364._fields[1].get() if value_364._addressed & (1 << 1) else value_364._fields[1])
        value_366 = value_365 == "1"
        if value_366:
            value_368 = local_t2p_l119_ee62bc8e3f_1
            value_369 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f(state, value_368, True)
            value_370 = local_t2p_l151_9fc4f6207a_350
            if value_369 is None:
                raise PortableFault(1, None)
            value_371 = value_369.invoke(value_370)
            value_367 = value_371
        else:
            value_372 = local_t2p_l124_90f030d837_6
            value_373 = local_t2p_l151_9fc4f6207a_350
            if value_372 is None:
                raise PortableFault(1, None)
            value_374 = value_372.invoke(value_373)
            value_367 = value_374
        if value_362 is None:
            raise PortableFault(1, None)
        value_362._value = value_367
        value_362._state = 0
        value_375 = local_t2p_l135_096085a258_80
        if value_375:
            value_376 = local_t2p_l122_6062ad4e09_4
            value_377 = _Vector([], 0)
            local_t2p_l154_d6377fcd0c_377 = _Cell(value_377)
            value_379 = local_t2p_l154_d6377fcd0c_377
            value_380 = value_379
            if value_376 is None:
                raise PortableFault(1, None)
            value_376._value = value_380
            value_376._state = 0
        else:
            pass
        value_381 = _Vector([], 0)
        local_t2p_l155_a896252f35_381 = _Cell(value_381)
        value_383 = local_t2p_l155_a896252f35_381
        value_384 = value_383
        local_t2p_l156_cfe87aebb9_384 = value_384
        value_386 = local_t2p_l153_32630c5be0_360
        if value_386:
            local_t2p_l157_50fb04dc1b_386 = 0.0
            while True:
                value_388 = local_t2p_l157_50fb04dc1b_386
                value_389 = local_t2p_l119_ee62bc8e3f_1
                if value_389 is None:
                    raise PortableFault(1, None)
                value_390 = value_389._value if not value_389._state else value_389.get()
                value_391 = (value_390._fields[1].get() if value_390._addressed & (1 << 1) else value_390._fields[1])
                if value_391 is None:
                    raise PortableFault(1, None)
                value_392 = value_391._value if not value_391._state else value_391.get()
                value_393 = len(value_392.cells)
                value_394 = int(value_393) & ((1 << 64) - 1)
                value_395 = float(value_394)
                value_396 = value_388 < value_395
                value_397 = value_396
                if not value_397:
                    break
                try:
                    value_398 = local_t2p_l156_cfe87aebb9_384
                    if value_398 is None:
                        raise PortableFault(1, None)
                    value_399 = value_398._value if not value_398._state else value_398.get()
                    value_400 = local_t2p_l157_50fb04dc1b_386
                    value_401 = local_t2p_l122_6062ad4e09_4
                    if value_401 is None:
                        raise PortableFault(1, None)
                    value_402 = value_401._value if not value_401._state else value_401.get()
                    if value_402 is None:
                        raise PortableFault(1, None)
                    value_403 = value_402._value if not value_402._state else value_402.get()
                    value_404 = len(value_403.cells)
                    value_405 = int(value_404) & ((1 << 64) - 1)
                    value_406 = float(value_405)
                    value_407 = value_400 >= value_406
                    value_408 = value_407
                    if not value_407:
                        value_409 = local_t2p_l122_6062ad4e09_4
                        if value_409 is None:
                            raise PortableFault(1, None)
                        value_410 = value_409._value if not value_409._state else value_409.get()
                        if value_410 is None:
                            raise PortableFault(1, None)
                        value_411 = value_410._value if not value_410._state else value_410.get()
                        value_412 = local_t2p_l157_50fb04dc1b_386
                        value_413 = value_412
                        if math.isnan(value_413):
                            value_413 = 0
                        elif math.isinf(value_413):
                            value_413 = ((1 << 64) - 1) if value_413 > 0 else 0
                        else:
                            value_413 = int(value_413)
                        value_414 = int(value_413) & ((1 << 64) - 1)
                        if value_414 < 0 or value_414 >= len(value_411.cells):
                            raise PortableFault(1, None)
                        value_415 = value_411.cells[value_414]
                        value_415 = value_415._value if not value_415._state else value_415.get()
                        value_416 = local_t2p_l119_ee62bc8e3f_1
                        if value_416 is None:
                            raise PortableFault(1, None)
                        value_417 = value_416._value if not value_416._state else value_416.get()
                        value_418 = (value_417._fields[1].get() if value_417._addressed & (1 << 1) else value_417._fields[1])
                        if value_418 is None:
                            raise PortableFault(1, None)
                        value_419 = value_418._value if not value_418._state else value_418.get()
                        value_420 = local_t2p_l157_50fb04dc1b_386
                        value_421 = value_420
                        if math.isnan(value_421):
                            value_421 = 0
                        elif math.isinf(value_421):
                            value_421 = ((1 << 64) - 1) if value_421 > 0 else 0
                        else:
                            value_421 = int(value_421)
                        value_422 = int(value_421) & ((1 << 64) - 1)
                        if value_422 < 0 or value_422 >= len(value_419.cells):
                            raise PortableFault(1, None)
                        value_423 = value_419.cells[value_422]
                        value_423 = value_423._value if not value_423._state else value_423.get()
                        value_424 = fn_t2p_rt_browser_presentation_ts_sameShape_c49fa74aa4(state, value_415, value_423, True)
                        value_425 = not (value_424)
                        value_408 = value_425
                    value_426 = value_399.capacity
                    try:
                        value_399.cells.append(_Cell(value_408))
                        value_427 = len(value_399.cells)
                        value_399.capacity = value_426 if value_427 <= value_426 else max(value_427, max(1, value_426 * 2))
                        if value_399.capacity != value_426:
                            value_399.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_428 = local_t2p_l157_50fb04dc1b_386
                    value_429 = value_428 + 1.0
                    local_t2p_l157_50fb04dc1b_386 = value_429
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        local_t2p_l158_d72a5b5a82_429 = 0.0
        value_431 = state.global_t2p_rt_browser_presentation_ts_title_161_e9cefcc0eb
        value_431 = value_431._value if not value_431._state else value_431.get()
        value_432 = fn_t2p_rt_browser_presentation_ts_quoted_34_aaaf635e83(state, value_431, True)
        value_433 = "{\"schema\":\"t2-browser-presentation-v1\",\"title\":" + value_432
        value_434 = value_433 + ",\"width\":"
        value_435 = local_t2p_l130_57da4bd172_25
        local_t2p_l159_6525af1b89_435 = value_435
        value_437 = local_t2p_l159_6525af1b89_435
        value_438 = value_437 == 0.0
        if value_438:
            value_439 = "0"
        else:
            value_440 = local_t2p_l159_6525af1b89_435
            value_441 = _t2p_float_text(value_440, 64, "Decimal")
            value_439 = value_441
        value_442 = value_439
        value_443 = value_434 + value_442
        value_444 = value_443 + ",\"height\":"
        value_445 = local_t2p_l131_8161343142_39
        local_t2p_l160_dba3228c45_445 = value_445
        value_447 = local_t2p_l160_dba3228c45_445
        value_448 = value_447 == 0.0
        if value_448:
            value_449 = "0"
        else:
            value_450 = local_t2p_l160_dba3228c45_445
            value_451 = _t2p_float_text(value_450, 64, "Decimal")
            value_449 = value_451
        value_452 = value_449
        value_453 = value_444 + value_452
        value_454 = value_453 + ",\"nodes\":["
        local_t2p_l161_56399994a4_454 = value_454
        local_t2p_l162_8080691cd2_455 = 0.0
        while True:
            value_457 = local_t2p_l162_8080691cd2_455
            value_458 = local_t2p_l119_ee62bc8e3f_1
            if value_458 is None:
                raise PortableFault(1, None)
            value_459 = value_458._value if not value_458._state else value_458.get()
            value_460 = (value_459._fields[1].get() if value_459._addressed & (1 << 1) else value_459._fields[1])
            if value_460 is None:
                raise PortableFault(1, None)
            value_461 = value_460._value if not value_460._state else value_460.get()
            value_462 = len(value_461.cells)
            value_463 = int(value_462) & ((1 << 64) - 1)
            value_464 = float(value_463)
            value_465 = value_457 < value_464
            value_466 = value_465
            if not value_466:
                break
            try:
                value_467 = local_t2p_l162_8080691cd2_455
                value_468 = local_t2p_l122_6062ad4e09_4
                if value_468 is None:
                    raise PortableFault(1, None)
                value_469 = value_468._value if not value_468._state else value_468.get()
                if value_469 is None:
                    raise PortableFault(1, None)
                value_470 = value_469._value if not value_469._state else value_469.get()
                value_471 = len(value_470.cells)
                value_472 = int(value_471) & ((1 << 64) - 1)
                value_473 = float(value_472)
                value_474 = value_467 >= value_473
                local_t2p_l163_2b47db7f96_474 = value_474
                value_476 = local_t2p_l163_2b47db7f96_474
                value_477 = not (value_476)
                if value_477:
                    value_478 = local_t2p_l122_6062ad4e09_4
                    if value_478 is None:
                        raise PortableFault(1, None)
                    value_479 = value_478._value if not value_478._state else value_478.get()
                    if value_479 is None:
                        raise PortableFault(1, None)
                    value_480 = value_479._value if not value_479._state else value_479.get()
                    value_481 = local_t2p_l162_8080691cd2_455
                    value_482 = value_481
                    if math.isnan(value_482):
                        value_482 = 0
                    elif math.isinf(value_482):
                        value_482 = ((1 << 64) - 1) if value_482 > 0 else 0
                    else:
                        value_482 = int(value_482)
                    value_483 = int(value_482) & ((1 << 64) - 1)
                    if value_483 < 0 or value_483 >= len(value_480.cells):
                        raise PortableFault(1, None)
                    value_484 = value_480.cells[value_483]
                    value_484 = value_484._value if not value_484._state else value_484.get()
                    local_t2p_l164_eedf7b2887_484 = value_484
                    value_486 = local_t2p_l119_ee62bc8e3f_1
                    if value_486 is None:
                        raise PortableFault(1, None)
                    value_487 = value_486._value if not value_486._state else value_486.get()
                    value_488 = (value_487._fields[1].get() if value_487._addressed & (1 << 1) else value_487._fields[1])
                    if value_488 is None:
                        raise PortableFault(1, None)
                    value_489 = value_488._value if not value_488._state else value_488.get()
                    value_490 = local_t2p_l162_8080691cd2_455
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
                    if value_493 is None:
                        raise PortableFault(1, None)
                    value_494 = value_493._value if not value_493._state else value_493.get()
                    value_495 = (value_494._fields[7].get() if value_494._addressed & (1 << 7) else value_494._fields[7])
                    value_496 = local_t2p_l164_eedf7b2887_484
                    if value_496 is None:
                        raise PortableFault(1, None)
                    value_497 = value_496._value if not value_496._state else value_496.get()
                    value_498 = (value_497._fields[0].get() if value_497._addressed & (1 << 0) else value_497._fields[0])
                    value_499 = value_495 > value_498
                    value_500 = value_499
                    if not value_499:
                        value_501 = local_t2p_l153_32630c5be0_360
                        value_502 = value_501
                        if value_501:
                            value_503 = local_t2p_l156_cfe87aebb9_384
                            if value_503 is None:
                                raise PortableFault(1, None)
                            value_504 = value_503._value if not value_503._state else value_503.get()
                            value_505 = local_t2p_l162_8080691cd2_455
                            value_506 = value_505
                            if math.isnan(value_506):
                                value_506 = 0
                            elif math.isinf(value_506):
                                value_506 = ((1 << 64) - 1) if value_506 > 0 else 0
                            else:
                                value_506 = int(value_506)
                            value_507 = int(value_506) & ((1 << 64) - 1)
                            if value_507 < 0 or value_507 >= len(value_504.cells):
                                raise PortableFault(1, None)
                            value_508 = value_504.cells[value_507]
                            value_508 = value_508._value if not value_508._state else value_508.get()
                            value_502 = value_508
                        value_500 = value_502
                    value_509 = value_500
                    if not value_500:
                        value_510 = local_t2p_l152_3241db987f_353
                        if value_510 is None:
                            raise PortableFault(1, None)
                        value_511 = value_510._value if not value_510._state else value_510.get()
                        value_512 = local_t2p_l162_8080691cd2_455
                        value_513 = value_512
                        if math.isnan(value_513):
                            value_513 = 0
                        elif math.isinf(value_513):
                            value_513 = ((1 << 64) - 1) if value_513 > 0 else 0
                        else:
                            value_513 = int(value_513)
                        value_514 = int(value_513) & ((1 << 64) - 1)
                        if value_514 < 0 or value_514 >= len(value_511.cells):
                            raise PortableFault(1, None)
                        value_515 = value_511.cells[value_514]
                        value_515 = value_515._value if not value_515._state else value_515.get()
                        value_516 = local_t2p_l129_56603719a4_11
                        if value_516 is None:
                            raise PortableFault(1, None)
                        value_517 = value_516._value if not value_516._state else value_516.get()
                        if value_517 is None:
                            raise PortableFault(1, None)
                        value_518 = value_517._value if not value_517._state else value_517.get()
                        value_519 = local_t2p_l162_8080691cd2_455
                        value_520 = value_519
                        if math.isnan(value_520):
                            value_520 = 0
                        elif math.isinf(value_520):
                            value_520 = ((1 << 64) - 1) if value_520 > 0 else 0
                        else:
                            value_520 = int(value_520)
                        value_521 = int(value_520) & ((1 << 64) - 1)
                        if value_521 < 0 or value_521 >= len(value_518.cells):
                            raise PortableFault(1, None)
                        value_522 = value_518.cells[value_521]
                        value_522 = value_522._value if not value_522._state else value_522.get()
                        value_523 = fn_t2p_rt_browser_presentation_ts_sameRules_ca75e43bc8(state, value_515, value_522, True)
                        value_524 = not (value_523)
                        value_509 = value_524
                    local_t2p_l163_2b47db7f96_474 = value_509
                    value_525 = local_t2p_l153_32630c5be0_360
                    if value_525:
                        local_t2p_l165_e9f40e69ab_525 = 0.0
                        while True:
                            value_527 = local_t2p_l163_2b47db7f96_474
                            value_528 = not (value_527)
                            value_529 = value_528
                            if value_528:
                                value_530 = local_t2p_l165_e9f40e69ab_525
                                value_531 = local_t2p_l164_eedf7b2887_484
                                if value_531 is None:
                                    raise PortableFault(1, None)
                                value_532 = value_531._value if not value_531._state else value_531.get()
                                value_533 = (value_532._fields[1].get() if value_532._addressed & (1 << 1) else value_532._fields[1])
                                if value_533 is None:
                                    raise PortableFault(1, None)
                                value_534 = value_533._value if not value_533._state else value_533.get()
                                value_535 = (value_534._fields[2].get() if value_534._addressed & (1 << 2) else value_534._fields[2])
                                if value_535 is None:
                                    raise PortableFault(1, None)
                                value_536 = value_535._value if not value_535._state else value_535.get()
                                value_537 = len(value_536.cells)
                                value_538 = int(value_537) & ((1 << 64) - 1)
                                value_539 = float(value_538)
                                value_540 = value_530 < value_539
                                value_529 = value_540
                            value_541 = value_529
                            if not value_541:
                                break
                            try:
                                def value_542():
                                    nonlocal local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6, local_t2p_l125_dfc203f750_7, local_t2p_l126_a538c967b7_8, local_t2p_l127_ca7e0756c7_9, local_t2p_l128_3a025aedb1_10, local_t2p_l129_56603719a4_11, local_t2p_l130_57da4bd172_25, local_t2p_l131_8161343142_39, local_t2p_l132_5f21fb8a24_52, local_t2p_l135_096085a258_80, local_t2p_l136_ae846fa7aa_105, local_t2p_l151_9fc4f6207a_350, local_t2p_l153_32630c5be0_360, local_t2p_l158_d72a5b5a82_429, local_t2p_l161_56399994a4_454, local_t2p_l162_8080691cd2_455, local_t2p_l163_2b47db7f96_474, local_t2p_l165_e9f40e69ab_525
                                    value_543 = local_t2p_l156_cfe87aebb9_384
                                    if value_543 is None:
                                        raise PortableFault(1, None)
                                    value_544 = value_543._value if not value_543._state else value_543.get()
                                    value_545 = local_t2p_l164_eedf7b2887_484
                                    if value_545 is None:
                                        raise PortableFault(1, None)
                                    value_546 = value_545._value if not value_545._state else value_545.get()
                                    value_547 = (value_546._fields[1].get() if value_546._addressed & (1 << 1) else value_546._fields[1])
                                    if value_547 is None:
                                        raise PortableFault(1, None)
                                    value_548 = value_547._value if not value_547._state else value_547.get()
                                    value_549 = (value_548._fields[2].get() if value_548._addressed & (1 << 2) else value_548._fields[2])
                                    if value_549 is None:
                                        raise PortableFault(1, None)
                                    value_550 = value_549._value if not value_549._state else value_549.get()
                                    value_551 = local_t2p_l165_e9f40e69ab_525
                                    value_552 = value_551
                                    if math.isnan(value_552):
                                        value_552 = 0
                                    elif math.isinf(value_552):
                                        value_552 = ((1 << 64) - 1) if value_552 > 0 else 0
                                    else:
                                        value_552 = int(value_552)
                                    value_553 = int(value_552) & ((1 << 64) - 1)
                                    if value_553 < 0 or value_553 >= len(value_550.cells):
                                        raise PortableFault(1, None)
                                    value_554 = value_550.cells[value_553]
                                    value_554 = value_554._value if not value_554._state else value_554.get()
                                    value_555 = value_554
                                    if math.isnan(value_555):
                                        value_555 = 0
                                    elif math.isinf(value_555):
                                        value_555 = ((1 << 64) - 1) if value_555 > 0 else 0
                                    else:
                                        value_555 = int(value_555)
                                    value_556 = int(value_555) & ((1 << 64) - 1)
                                    if value_556 < 0 or value_556 >= len(value_544.cells):
                                        raise PortableFault(1, None)
                                    value_557 = value_544.cells[value_556]
                                    value_557 = value_557._value if not value_557._state else value_557.get()
                                    if value_557:
                                        local_t2p_l163_2b47db7f96_474 = True
                                    else:
                                        pass
                                value_542()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_558():
                                    nonlocal local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6, local_t2p_l125_dfc203f750_7, local_t2p_l126_a538c967b7_8, local_t2p_l127_ca7e0756c7_9, local_t2p_l128_3a025aedb1_10, local_t2p_l129_56603719a4_11, local_t2p_l130_57da4bd172_25, local_t2p_l131_8161343142_39, local_t2p_l132_5f21fb8a24_52, local_t2p_l135_096085a258_80, local_t2p_l136_ae846fa7aa_105, local_t2p_l151_9fc4f6207a_350, local_t2p_l153_32630c5be0_360, local_t2p_l158_d72a5b5a82_429, local_t2p_l161_56399994a4_454, local_t2p_l162_8080691cd2_455, local_t2p_l163_2b47db7f96_474, local_t2p_l165_e9f40e69ab_525
                                    value_559 = local_t2p_l165_e9f40e69ab_525
                                    value_560 = value_559 + 1.0
                                    local_t2p_l165_e9f40e69ab_525 = value_560
                                value_558()
                            except _Continue:
                                continue
                            except _Break:
                                break
                    else:
                        pass
                    value_561 = local_t2p_l126_a538c967b7_8
                    if value_561 is None:
                        raise PortableFault(1, None)
                    value_562 = value_561._value if not value_561._state else value_561.get()
                    value_563 = local_t2p_l132_5f21fb8a24_52
                    value_564 = value_562 != value_563
                    if value_564:
                        local_t2p_l166_17780fbaaa_564 = 0.0
                        while True:
                            value_566 = local_t2p_l163_2b47db7f96_474
                            value_567 = not (value_566)
                            value_568 = value_567
                            if value_567:
                                value_569 = local_t2p_l166_17780fbaaa_564
                                value_570 = local_t2p_l164_eedf7b2887_484
                                if value_570 is None:
                                    raise PortableFault(1, None)
                                value_571 = value_570._value if not value_570._state else value_570.get()
                                value_572 = (value_571._fields[1].get() if value_571._addressed & (1 << 1) else value_571._fields[1])
                                if value_572 is None:
                                    raise PortableFault(1, None)
                                value_573 = value_572._value if not value_572._state else value_572.get()
                                value_574 = (value_573._fields[3].get() if value_573._addressed & (1 << 3) else value_573._fields[3])
                                if value_574 is None:
                                    raise PortableFault(1, None)
                                value_575 = value_574._value if not value_574._state else value_574.get()
                                value_576 = len(value_575.cells)
                                value_577 = int(value_576) & ((1 << 64) - 1)
                                value_578 = float(value_577)
                                value_579 = value_569 < value_578
                                value_568 = value_579
                            value_580 = value_568
                            if not value_580:
                                break
                            try:
                                def value_581():
                                    nonlocal local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6, local_t2p_l125_dfc203f750_7, local_t2p_l126_a538c967b7_8, local_t2p_l127_ca7e0756c7_9, local_t2p_l128_3a025aedb1_10, local_t2p_l129_56603719a4_11, local_t2p_l130_57da4bd172_25, local_t2p_l131_8161343142_39, local_t2p_l132_5f21fb8a24_52, local_t2p_l135_096085a258_80, local_t2p_l136_ae846fa7aa_105, local_t2p_l151_9fc4f6207a_350, local_t2p_l153_32630c5be0_360, local_t2p_l158_d72a5b5a82_429, local_t2p_l161_56399994a4_454, local_t2p_l162_8080691cd2_455, local_t2p_l163_2b47db7f96_474, local_t2p_l166_17780fbaaa_564
                                    value_582 = local_t2p_l164_eedf7b2887_484
                                    if value_582 is None:
                                        raise PortableFault(1, None)
                                    value_583 = value_582._value if not value_582._state else value_582.get()
                                    value_584 = (value_583._fields[1].get() if value_583._addressed & (1 << 1) else value_583._fields[1])
                                    if value_584 is None:
                                        raise PortableFault(1, None)
                                    value_585 = value_584._value if not value_584._state else value_584.get()
                                    value_586 = (value_585._fields[3].get() if value_585._addressed & (1 << 3) else value_585._fields[3])
                                    if value_586 is None:
                                        raise PortableFault(1, None)
                                    value_587 = value_586._value if not value_586._state else value_586.get()
                                    value_588 = local_t2p_l166_17780fbaaa_564
                                    value_589 = value_588
                                    if math.isnan(value_589):
                                        value_589 = 0
                                    elif math.isinf(value_589):
                                        value_589 = ((1 << 64) - 1) if value_589 > 0 else 0
                                    else:
                                        value_589 = int(value_589)
                                    value_590 = int(value_589) & ((1 << 64) - 1)
                                    if value_590 < 0 or value_590 >= len(value_587.cells):
                                        raise PortableFault(1, None)
                                    value_591 = value_587.cells[value_590]
                                    value_591 = value_591._value if not value_591._state else value_591.get()
                                    local_t2p_l167_539316a31d_591 = value_591
                                    value_593 = local_t2p_l167_539316a31d_591
                                    value_594 = local_t2p_l132_5f21fb8a24_52
                                    value_595 = value_593 == value_594
                                    value_596 = value_595
                                    if not value_595:
                                        value_597 = local_t2p_l167_539316a31d_591
                                        value_598 = local_t2p_l126_a538c967b7_8
                                        if value_598 is None:
                                            raise PortableFault(1, None)
                                        value_599 = value_598._value if not value_598._state else value_598.get()
                                        value_600 = value_597 == value_599
                                        value_596 = value_600
                                    if value_596:
                                        local_t2p_l163_2b47db7f96_474 = True
                                    else:
                                        pass
                                value_581()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_601():
                                    nonlocal local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6, local_t2p_l125_dfc203f750_7, local_t2p_l126_a538c967b7_8, local_t2p_l127_ca7e0756c7_9, local_t2p_l128_3a025aedb1_10, local_t2p_l129_56603719a4_11, local_t2p_l130_57da4bd172_25, local_t2p_l131_8161343142_39, local_t2p_l132_5f21fb8a24_52, local_t2p_l135_096085a258_80, local_t2p_l136_ae846fa7aa_105, local_t2p_l151_9fc4f6207a_350, local_t2p_l153_32630c5be0_360, local_t2p_l158_d72a5b5a82_429, local_t2p_l161_56399994a4_454, local_t2p_l162_8080691cd2_455, local_t2p_l163_2b47db7f96_474, local_t2p_l166_17780fbaaa_564
                                    value_602 = local_t2p_l166_17780fbaaa_564
                                    value_603 = value_602 + 1.0
                                    local_t2p_l166_17780fbaaa_564 = value_603
                                value_601()
                            except _Continue:
                                continue
                            except _Break:
                                break
                    else:
                        pass
                    local_t2p_l168_b0cb593167_603 = 0.0
                    while True:
                        value_605 = local_t2p_l163_2b47db7f96_474
                        value_606 = not (value_605)
                        value_607 = value_606
                        if value_606:
                            value_608 = local_t2p_l168_b0cb593167_603
                            value_609 = local_t2p_l164_eedf7b2887_484
                            if value_609 is None:
                                raise PortableFault(1, None)
                            value_610 = value_609._value if not value_609._state else value_609.get()
                            value_611 = (value_610._fields[1].get() if value_610._addressed & (1 << 1) else value_610._fields[1])
                            if value_611 is None:
                                raise PortableFault(1, None)
                            value_612 = value_611._value if not value_611._state else value_611.get()
                            value_613 = (value_612._fields[1].get() if value_612._addressed & (1 << 1) else value_612._fields[1])
                            if value_613 is None:
                                raise PortableFault(1, None)
                            value_614 = value_613._value if not value_613._state else value_613.get()
                            value_615 = len(value_614.cells)
                            value_616 = int(value_615) & ((1 << 64) - 1)
                            value_617 = float(value_616)
                            value_618 = value_608 < value_617
                            value_607 = value_618
                        value_619 = value_607
                        if not value_619:
                            break
                        try:
                            value_620 = local_t2p_l164_eedf7b2887_484
                            if value_620 is None:
                                raise PortableFault(1, None)
                            value_621 = value_620._value if not value_620._state else value_620.get()
                            value_622 = (value_621._fields[1].get() if value_621._addressed & (1 << 1) else value_621._fields[1])
                            if value_622 is None:
                                raise PortableFault(1, None)
                            value_623 = value_622._value if not value_622._state else value_622.get()
                            value_624 = (value_623._fields[1].get() if value_623._addressed & (1 << 1) else value_623._fields[1])
                            if value_624 is None:
                                raise PortableFault(1, None)
                            value_625 = value_624._value if not value_624._state else value_624.get()
                            value_626 = local_t2p_l168_b0cb593167_603
                            value_627 = value_626
                            if math.isnan(value_627):
                                value_627 = 0
                            elif math.isinf(value_627):
                                value_627 = ((1 << 64) - 1) if value_627 > 0 else 0
                            else:
                                value_627 = int(value_627)
                            value_628 = int(value_627) & ((1 << 64) - 1)
                            if value_628 < 0 or value_628 >= len(value_625.cells):
                                raise PortableFault(1, None)
                            value_629 = value_625.cells[value_628]
                            value_629 = value_629._value if not value_629._state else value_629.get()
                            local_t2p_l169_cfb1510321_629 = value_629
                            value_631 = local_t2p_l119_ee62bc8e3f_1
                            if value_631 is None:
                                raise PortableFault(1, None)
                            value_632 = value_631._value if not value_631._state else value_631.get()
                            value_633 = (value_632._fields[1].get() if value_632._addressed & (1 << 1) else value_632._fields[1])
                            if value_633 is None:
                                raise PortableFault(1, None)
                            value_634 = value_633._value if not value_633._state else value_633.get()
                            value_635 = local_t2p_l169_cfb1510321_629
                            if value_635 is None:
                                raise PortableFault(1, None)
                            value_636 = value_635._value if not value_635._state else value_635.get()
                            value_637 = (value_636._fields[0].get() if value_636._addressed & (1 << 0) else value_636._fields[0])
                            value_638 = value_637
                            if math.isnan(value_638):
                                value_638 = 0
                            elif math.isinf(value_638):
                                value_638 = ((1 << 64) - 1) if value_638 > 0 else 0
                            else:
                                value_638 = int(value_638)
                            value_639 = int(value_638) & ((1 << 64) - 1)
                            if value_639 < 0 or value_639 >= len(value_634.cells):
                                raise PortableFault(1, None)
                            value_640 = value_634.cells[value_639]
                            value_640 = value_640._value if not value_640._state else value_640.get()
                            if value_640 is None:
                                raise PortableFault(1, None)
                            value_641 = value_640._value if not value_640._state else value_640.get()
                            value_642 = (value_641._fields[7].get() if value_641._addressed & (1 << 7) else value_641._fields[7])
                            value_643 = local_t2p_l164_eedf7b2887_484
                            if value_643 is None:
                                raise PortableFault(1, None)
                            value_644 = value_643._value if not value_643._state else value_643.get()
                            value_645 = (value_644._fields[0].get() if value_644._addressed & (1 << 0) else value_644._fields[0])
                            value_646 = value_642 > value_645
                            value_647 = value_646
                            if value_646:
                                value_648 = local_t2p_l119_ee62bc8e3f_1
                                value_649 = local_t2p_l169_cfb1510321_629
                                if value_649 is None:
                                    raise PortableFault(1, None)
                                value_650 = value_649._value if not value_649._state else value_649.get()
                                value_651 = (value_650._fields[0].get() if value_650._addressed & (1 << 0) else value_650._fields[0])
                                value_652 = local_t2p_l169_cfb1510321_629
                                if value_652 is None:
                                    raise PortableFault(1, None)
                                value_653 = value_652._value if not value_652._state else value_652.get()
                                value_654 = (value_653._fields[1].get() if value_653._addressed & (1 << 1) else value_653._fields[1])
                                value_655 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomAttributeRev_3abf667d6b(state, value_648, value_651, value_654, True)
                                value_656 = local_t2p_l169_cfb1510321_629
                                if value_656 is None:
                                    raise PortableFault(1, None)
                                value_657 = value_656._value if not value_656._state else value_656.get()
                                value_658 = (value_657._fields[2].get() if value_657._addressed & (1 << 2) else value_657._fields[2])
                                value_659 = value_655 != value_658
                                value_647 = value_659
                            if value_647:
                                def value_660():
                                    nonlocal local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6, local_t2p_l125_dfc203f750_7, local_t2p_l126_a538c967b7_8, local_t2p_l127_ca7e0756c7_9, local_t2p_l128_3a025aedb1_10, local_t2p_l129_56603719a4_11, local_t2p_l130_57da4bd172_25, local_t2p_l131_8161343142_39, local_t2p_l132_5f21fb8a24_52, local_t2p_l135_096085a258_80, local_t2p_l136_ae846fa7aa_105, local_t2p_l151_9fc4f6207a_350, local_t2p_l153_32630c5be0_360, local_t2p_l158_d72a5b5a82_429, local_t2p_l161_56399994a4_454, local_t2p_l162_8080691cd2_455, local_t2p_l163_2b47db7f96_474, local_t2p_l168_b0cb593167_603
                                    local_t2p_l163_2b47db7f96_474 = True
                                value_660()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_661 = local_t2p_l168_b0cb593167_603
                            value_662 = value_661 + 1.0
                            local_t2p_l168_b0cb593167_603 = value_662
                        except _Continue:
                            continue
                        except _Break:
                            break
                else:
                    pass
                value_663 = local_t2p_l163_2b47db7f96_474
                if value_663:
                    value_664 = local_t2p_l162_8080691cd2_455
                    local_t2p_l170_ee05324780_664 = value_664
                    value_666 = local_t2p_l170_ee05324780_664
                    value_667 = _Vector([], 0)
                    local_t2p_l171_a234491217_667 = _Cell(value_667)
                    value_669 = local_t2p_l171_a234491217_667
                    value_670 = value_669
                    value_671 = _Vector([], 0)
                    local_t2p_l172_329f1406cf_671 = _Cell(value_671)
                    value_673 = local_t2p_l172_329f1406cf_671
                    value_674 = value_673
                    value_675 = _Vector([], 0)
                    local_t2p_l173_06567c6827_675 = _Cell(value_675)
                    value_677 = local_t2p_l173_06567c6827_675
                    value_678 = value_677
                    value_679 = unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssSelectorReads_df7c510418(value_666, value_670, value_674, value_678)
                    local_t2p_l174_40543aba3e_679 = _Cell(value_679)
                    value_681 = local_t2p_l174_40543aba3e_679
                    value_682 = value_681
                    local_t2p_l175_9a4619eb6b_682 = value_682
                    value_684 = local_t2p_l175_9a4619eb6b_682
                    value_685 = local_t2p_l118_0f6ac37989_0
                    value_686 = _Cell(value_685)
                    value_687 = local_t2p_l123_b768544202_5
                    value_688 = _Cell(value_687)
                    value_689 = local_t2p_l129_56603719a4_11
                    value_690 = _Cell(value_689)
                    value_691 = local_t2p_l130_57da4bd172_25
                    value_692 = _Cell(value_691)
                    value_693 = local_t2p_l131_8161343142_39
                    value_694 = _Cell(value_693)
                    value_695 = local_t2p_l134_a802cd0be7_60
                    value_696 = _Cell(value_695)
                    value_697 = local_t2p_l170_ee05324780_664
                    value_698 = _Cell(value_697)
                    def value_699(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                        def invoke():
                            return fn_t2p_rt_browser_presentation_ts_t2p_stati_5c34eae187(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6)
                        def clone():
                            value_700 = capture0._value if not capture0._state else capture0.get()
                            value_701 = _Cell(value_700)
                            value_702 = capture1._value if not capture1._state else capture1.get()
                            value_703 = _Cell(value_702)
                            value_704 = capture2._value if not capture2._state else capture2.get()
                            value_705 = _Cell(value_704)
                            value_706 = capture3._value if not capture3._state else capture3.get()
                            value_707 = _Cell(value_706)
                            value_708 = capture4._value if not capture4._state else capture4.get()
                            value_709 = _Cell(value_708)
                            value_710 = capture5._value if not capture5._state else capture5.get()
                            value_711 = _Cell(value_710)
                            value_712 = capture6._value if not capture6._state else capture6.get()
                            value_713 = _Cell(value_712)
                            return value_699(value_701, value_703, value_705, value_707, value_709, value_711, value_713)
                        return _Function(fn_t2p_rt_browser_presentation_ts_t2p_stati_5c34eae187, invoke, clone, state._function_code(fn_t2p_rt_browser_presentation_ts_t2p_stati_5c34eae187), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                    value_714 = value_699(value_686, value_688, value_690, value_692, value_694, value_696, value_698)
                    value_715 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssWithSelectorR_0fa0072e0e(state, value_684, value_714, True)
                    local_t2p_l176_e12fe5541c_715 = value_715
                    value_717 = local_t2p_l119_ee62bc8e3f_1
                    if value_717 is None:
                        raise PortableFault(1, None)
                    value_718 = value_717._value if not value_717._state else value_717.get()
                    value_719 = (value_718._fields[1].get() if value_718._addressed & (1 << 1) else value_718._fields[1])
                    if value_719 is None:
                        raise PortableFault(1, None)
                    value_720 = value_719._value if not value_719._state else value_719.get()
                    value_721 = local_t2p_l162_8080691cd2_455
                    value_722 = value_721
                    if math.isnan(value_722):
                        value_722 = 0
                    elif math.isinf(value_722):
                        value_722 = ((1 << 64) - 1) if value_722 > 0 else 0
                    else:
                        value_722 = int(value_722)
                    value_723 = int(value_722) & ((1 << 64) - 1)
                    if value_723 < 0 or value_723 >= len(value_720.cells):
                        raise PortableFault(1, None)
                    value_724 = value_720.cells[value_723]
                    value_724 = value_724._value if not value_724._state else value_724.get()
                    local_t2p_l177_6943ff4e80_724 = value_724
                    value_726 = _Vector([], 0)
                    local_t2p_l178_3fae759af4_726 = _Cell(value_726)
                    value_728 = local_t2p_l178_3fae759af4_726
                    value_729 = value_728
                    local_t2p_l179_3f91bb9e57_729 = value_729
                    local_t2p_l180_1b5db7117d_730 = 0.0
                    while True:
                        value_732 = local_t2p_l180_1b5db7117d_730
                        value_733 = local_t2p_l177_6943ff4e80_724
                        if value_733 is None:
                            raise PortableFault(1, None)
                        value_734 = value_733._value if not value_733._state else value_733.get()
                        value_735 = (value_734._fields[6].get() if value_734._addressed & (1 << 6) else value_734._fields[6])
                        if value_735 is None:
                            raise PortableFault(1, None)
                        value_736 = value_735._value if not value_735._state else value_735.get()
                        value_737 = len(value_736.cells)
                        value_738 = int(value_737) & ((1 << 64) - 1)
                        value_739 = float(value_738)
                        value_740 = value_732 < value_739
                        value_741 = value_740
                        if not value_741:
                            break
                        try:
                            value_742 = local_t2p_l179_3f91bb9e57_729
                            if value_742 is None:
                                raise PortableFault(1, None)
                            value_743 = value_742._value if not value_742._state else value_742.get()
                            value_744 = local_t2p_l177_6943ff4e80_724
                            if value_744 is None:
                                raise PortableFault(1, None)
                            value_745 = value_744._value if not value_744._state else value_744.get()
                            value_746 = (value_745._fields[6].get() if value_745._addressed & (1 << 6) else value_745._fields[6])
                            if value_746 is None:
                                raise PortableFault(1, None)
                            value_747 = value_746._value if not value_746._state else value_746.get()
                            value_748 = local_t2p_l180_1b5db7117d_730
                            value_749 = value_748
                            if math.isnan(value_749):
                                value_749 = 0
                            elif math.isinf(value_749):
                                value_749 = ((1 << 64) - 1) if value_749 > 0 else 0
                            else:
                                value_749 = int(value_749)
                            value_750 = int(value_749) & ((1 << 64) - 1)
                            if value_750 < 0 or value_750 >= len(value_747.cells):
                                raise PortableFault(1, None)
                            value_751 = value_747.cells[value_750]
                            value_751 = value_751._value if not value_751._state else value_751.get()
                            value_752 = value_743.capacity
                            try:
                                value_743.cells.append(_Cell(value_751))
                                value_753 = len(value_743.cells)
                                value_743.capacity = value_752 if value_753 <= value_752 else max(value_753, max(1, value_752 * 2))
                                if value_743.capacity != value_752:
                                    value_743.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_754 = local_t2p_l180_1b5db7117d_730
                            value_755 = value_754 + 1.0
                            local_t2p_l180_1b5db7117d_730 = value_755
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_756 = local_t2p_l119_ee62bc8e3f_1
                    if value_756 is None:
                        raise PortableFault(1, None)
                    value_757 = value_756._value if not value_756._state else value_756.get()
                    value_758 = (value_757._fields[4].get() if value_757._addressed & (1 << 4) else value_757._fields[4])
                    value_759 = local_t2p_l175_9a4619eb6b_682
                    value_760 = local_t2p_l176_e12fe5541c_715
                    value_761 = local_t2p_l177_6943ff4e80_724
                    if value_761 is None:
                        raise PortableFault(1, None)
                    value_762 = value_761._value if not value_761._state else value_761.get()
                    value_763 = (value_762._fields[5].get() if value_762._addressed & (1 << 5) else value_762._fields[5])
                    value_764 = local_t2p_l177_6943ff4e80_724
                    if value_764 is None:
                        raise PortableFault(1, None)
                    value_765 = value_764._value if not value_764._state else value_764.get()
                    value_766 = (value_765._fields[4].get() if value_765._addressed & (1 << 4) else value_765._fields[4])
                    value_767 = local_t2p_l179_3f91bb9e57_729
                    value_768 = Type_t2p_rt_browser_presentation_ts_NodeFrame_1ab8ecfa68(value_758, value_759, value_760, value_763, value_767, value_766)
                    local_t2p_l181_d33c509333_768 = _Cell(value_768)
                    value_770 = local_t2p_l181_d33c509333_768
                    value_771 = value_770
                    local_t2p_l182_cadb927072_771 = value_771
                    value_773 = local_t2p_l162_8080691cd2_455
                    value_774 = local_t2p_l122_6062ad4e09_4
                    if value_774 is None:
                        raise PortableFault(1, None)
                    value_775 = value_774._value if not value_774._state else value_774.get()
                    if value_775 is None:
                        raise PortableFault(1, None)
                    value_776 = value_775._value if not value_775._state else value_775.get()
                    value_777 = len(value_776.cells)
                    value_778 = int(value_777) & ((1 << 64) - 1)
                    value_779 = float(value_778)
                    value_780 = value_773 == value_779
                    if value_780:
                        value_781 = local_t2p_l122_6062ad4e09_4
                        if value_781 is None:
                            raise PortableFault(1, None)
                        value_782 = value_781._value if not value_781._state else value_781.get()
                        if value_782 is None:
                            raise PortableFault(1, None)
                        value_783 = value_782._value if not value_782._state else value_782.get()
                        value_784 = local_t2p_l182_cadb927072_771
                        value_785 = value_783.capacity
                        try:
                            value_783.cells.append(_Cell(value_784))
                            value_786 = len(value_783.cells)
                            value_783.capacity = value_785 if value_786 <= value_785 else max(value_786, max(1, value_785 * 2))
                            if value_783.capacity != value_785:
                                value_783.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        value_787 = None
                        try:
                            value_789 = local_t2p_l122_6062ad4e09_4
                            if value_789 is None:
                                raise PortableFault(1, None)
                            value_790 = value_789._value if not value_789._state else value_789.get()
                            if value_790 is None:
                                raise PortableFault(1, None)
                            value_791 = value_790._value if not value_790._state else value_790.get()
                            value_788 = value_791
                        except PortableFault as value_792:
                            value_787 = value_792
                            value_788 = None
                        value_793 = local_t2p_l162_8080691cd2_455
                        value_794 = value_793
                        if math.isnan(value_794):
                            value_794 = 0
                        elif math.isinf(value_794):
                            value_794 = ((1 << 64) - 1) if value_794 > 0 else 0
                        else:
                            value_794 = int(value_794)
                        value_795 = int(value_794) & ((1 << 64) - 1)
                        value_796 = local_t2p_l182_cadb927072_771
                        if value_787 is not None:
                            raise value_787
                        if value_795 < 0 or value_795 >= len(value_788.cells):
                            raise PortableFault(1, None)
                        value_788.cells[value_795].value = value_796
                    value_797 = local_t2p_l158_d72a5b5a82_429
                    value_798 = value_797 + 1.0
                    local_t2p_l158_d72a5b5a82_429 = value_798
                else:
                    pass
                value_799 = local_t2p_l162_8080691cd2_455
                value_800 = value_799 != 0.0
                if value_800:
                    value_801 = local_t2p_l161_56399994a4_454
                    value_802 = value_801 + ","
                    local_t2p_l161_56399994a4_454 = value_802
                else:
                    pass
                value_803 = local_t2p_l161_56399994a4_454
                value_804 = local_t2p_l122_6062ad4e09_4
                if value_804 is None:
                    raise PortableFault(1, None)
                value_805 = value_804._value if not value_804._state else value_804.get()
                if value_805 is None:
                    raise PortableFault(1, None)
                value_806 = value_805._value if not value_805._state else value_805.get()
                value_807 = local_t2p_l162_8080691cd2_455
                value_808 = value_807
                if math.isnan(value_808):
                    value_808 = 0
                elif math.isinf(value_808):
                    value_808 = ((1 << 64) - 1) if value_808 > 0 else 0
                else:
                    value_808 = int(value_808)
                value_809 = int(value_808) & ((1 << 64) - 1)
                if value_809 < 0 or value_809 >= len(value_806.cells):
                    raise PortableFault(1, None)
                value_810 = value_806.cells[value_809]
                value_810 = value_810._value if not value_810._state else value_810.get()
                if value_810 is None:
                    raise PortableFault(1, None)
                value_811 = value_810._value if not value_810._state else value_810.get()
                value_812 = (value_811._fields[2].get() if value_811._addressed & (1 << 2) else value_811._fields[2])
                value_813 = value_803 + value_812
                local_t2p_l161_56399994a4_454 = value_813
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_814 = local_t2p_l162_8080691cd2_455
                value_815 = value_814 + 1.0
                local_t2p_l162_8080691cd2_455 = value_815
            except _Continue:
                continue
            except _Break:
                break
        value_816 = local_t2p_l125_dfc203f750_7
        value_817 = local_t2p_l119_ee62bc8e3f_1
        if value_817 is None:
            raise PortableFault(1, None)
        value_818 = value_817._value if not value_817._state else value_817.get()
        value_819 = (value_818._fields[5].get() if value_818._addressed & (1 << 5) else value_818._fields[5])
        if value_816 is None:
            raise PortableFault(1, None)
        value_816._value = value_819
        value_816._state = 0
        value_820 = local_t2p_l126_a538c967b7_8
        value_821 = local_t2p_l132_5f21fb8a24_52
        if value_820 is None:
            raise PortableFault(1, None)
        value_820._value = value_821
        value_820._state = 0
        value_822 = local_t2p_l127_ca7e0756c7_9
        value_823 = local_t2p_l130_57da4bd172_25
        if value_822 is None:
            raise PortableFault(1, None)
        value_822._value = value_823
        value_822._state = 0
        value_824 = local_t2p_l128_3a025aedb1_10
        value_825 = local_t2p_l131_8161343142_39
        if value_824 is None:
            raise PortableFault(1, None)
        value_824._value = value_825
        value_824._state = 0
        value_826 = local_t2p_l121_e79894b9e9_3
        if value_826 is None:
            raise PortableFault(1, None)
        value_827 = value_826._value if not value_826._state else value_826.get()
        value_828 = (value_827._fields[1].get() if value_827._addressed & (1 << 1) else value_827._fields[1])
        value_829 = value_828 == "1"
        if value_829:
            value_830 = local_t2p_l158_d72a5b5a82_429
            local_t2p_l183_c8ce4b4dfb_830 = value_830
            value_832 = local_t2p_l183_c8ce4b4dfb_830
            value_833 = value_832 == 0.0
            if value_833:
                value_834 = "0"
            else:
                value_835 = local_t2p_l183_c8ce4b4dfb_830
                value_836 = _t2p_float_text(value_835, 64, "Decimal")
                value_834 = value_836
            value_837 = value_834
            value_838 = "T2_BROWSER_RECOMPUTED " + value_837
            value_839 = value_838 + "/"
            value_840 = local_t2p_l119_ee62bc8e3f_1
            if value_840 is None:
                raise PortableFault(1, None)
            value_841 = value_840._value if not value_840._state else value_840.get()
            value_842 = (value_841._fields[1].get() if value_841._addressed & (1 << 1) else value_841._fields[1])
            if value_842 is None:
                raise PortableFault(1, None)
            value_843 = value_842._value if not value_842._state else value_842.get()
            value_844 = len(value_843.cells)
            value_845 = int(value_844) & ((1 << 64) - 1)
            value_846 = float(value_845)
            local_t2p_l184_b59a86a168_846 = value_846
            value_848 = local_t2p_l184_b59a86a168_846
            value_849 = value_848 == 0.0
            if value_849:
                value_850 = "0"
            else:
                value_851 = local_t2p_l184_b59a86a168_846
                value_852 = _t2p_float_text(value_851, 64, "Decimal")
                value_850 = value_852
            value_853 = value_850
            value_854 = value_839 + value_853
            value_855 = value_854
            sys.stdout.write(" ".join([value_855]) + "\n")
        else:
            pass
        value_856 = local_t2p_l119_ee62bc8e3f_1
        if value_856 is None:
            raise PortableFault(1, None)
        value_857 = value_856._value if not value_856._state else value_856.get()
        value_858 = (value_857._fields[3].get() if value_857._addressed & (1 << 3) else value_857._fields[3])
        value_859 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_858, "images", True)
        local_t2p_l185_cf50a3ed13_859 = value_859
        value_861 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, "TAGC_FRAME_IMAGE_REFS", True)
        local_t2p_l186_9ff616a9ae_861 = value_861
        value_863 = local_t2p_l185_cf50a3ed13_859
        value_864 = value_863.tag
        value_865 = value_864 == 0
        if value_865:
            value_866 = local_t2p_l161_56399994a4_454
            value_867 = value_866 + "],\"images\":[]"
            local_t2p_l161_56399994a4_454 = value_867
        else:
            value_868 = local_t2p_l186_9ff616a9ae_861
            if value_868 is None:
                raise PortableFault(1, None)
            value_869 = value_868._value if not value_868._state else value_868.get()
            value_870 = (value_869._fields[0].get() if value_869._addressed & (1 << 0) else value_869._fields[0])
            value_871 = value_870
            if value_870:
                value_872 = local_t2p_l186_9ff616a9ae_861
                if value_872 is None:
                    raise PortableFault(1, None)
                value_873 = value_872._value if not value_872._state else value_872.get()
                value_874 = (value_873._fields[1].get() if value_873._addressed & (1 << 1) else value_873._fields[1])
                value_875 = value_874 == "1"
                value_871 = value_875
            if value_871:
                value_876 = local_t2p_l161_56399994a4_454
                value_877 = local_t2p_l185_cf50a3ed13_859
                value_878 = fn_t2p_rt_browser_presentation_ts_imageRefe_0dc05c92a3(state, value_877, True)
                value_879 = "],\"image_refs\":" + value_878
                value_880 = value_876 + value_879
                local_t2p_l161_56399994a4_454 = value_880
            else:
                value_881 = local_t2p_l185_cf50a3ed13_859
                value_882 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_883 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_884 = unit_be57b8cdc201.fn_t2p_rt_json_ts_jsJsonStringify_16734____7b16e71fbf(state, value_881, value_882, value_883, True)
                local_t2p_l187_a8ac76b31e_884 = value_884
                value_886 = local_t2p_l187_a8ac76b31e_884
                value_887 = value_886.tag
                value_888 = value_887 != 4
                if value_888:
                    value_889 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document image catalog did not serialize", True)
                    return None
                else:
                    pass
                value_890 = local_t2p_l161_56399994a4_454
                value_891 = local_t2p_l187_a8ac76b31e_884
                if value_891.tag != 4:
                    raise PortableFault(1, None)
                value_892 = (value_891._payload[0] if type(value_891._payload) is tuple else value_891._payload[0].get())
                value_893 = "],\"images\":" + value_892
                value_894 = value_890 + value_893
                local_t2p_l161_56399994a4_454 = value_894
        value_895 = local_t2p_l161_56399994a4_454
        value_896 = "T2_BROWSER_FRAME " + value_895
        value_897 = local_t2p_l118_0f6ac37989_0
        value_898 = fn_t2p_rt_browser_presentation_ts_jsBrowser_04550b03dc(state, value_897, True)
        value_899 = value_896 + value_898
        value_900 = value_899 + ",\"interactive\":false,\"application_ready\":false}"
        value_901 = value_900
        sys.stdout.write(" ".join([value_901]) + "\n")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_presentation_ts_checked_1_00d52931e3(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_checked_1_00d52931e3"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result

def fn_t2p_rt_browser_presentation_ts_enabled_1_72fcaa95b7(state) -> bool:
    "Generated function: fn_t2p_rt_browser_presentation_ts_enabled_1_72fcaa95b7"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result

def fn_t2p_rt_browser_presentation_ts_windowWid_c428a052a5(state) -> float:
    "Generated function: fn_t2p_rt_browser_presentation_ts_windowWid_c428a052a5"
    _leaf_result = None
    _leaf_result = 600.0
    return _leaf_result

def fn_t2p_rt_browser_presentation_ts_windowHei_6f105d3eec(state) -> float:
    "Generated function: fn_t2p_rt_browser_presentation_ts_windowHei_6f105d3eec"
    _leaf_result = None
    _leaf_result = 700.0
    return _leaf_result

def fn_t2p_rt_browser_presentation_ts_title_161_61606b4f6a(state) -> str:
    "Generated function: fn_t2p_rt_browser_presentation_ts_title_161_61606b4f6a"
    _leaf_result = None
    _leaf_result = ""
    return _leaf_result
