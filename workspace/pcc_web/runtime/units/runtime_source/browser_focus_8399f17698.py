# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_focus_ts_FocusData_1183___a9d3ce8203(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f666f6375735f7473_s466f637573446174615f31313833"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_related_e0f86f8ffc(self):
        return self._cell(0)

    @property
    def _slot_view_2bcb43cbc8(self):
        return self._cell(1)

class Type_t2p_rt_browser_focus_ts_JsBrowserFocus_1_3ac06fa3f0(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f666f6375735f7473_s4a7342726f77736572466f6375735f31353330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_focused_b0185429c6(self):
        return self._cell(1)

    @property
    def _slot_documentFocused_d198396906(self):
        return self._cell(2)

    @property
    def _slot_hostKnown_e90acde604(self):
        return self._cell(3)

    @property
    def _slot_changing_da729f24e4(self):
        return self._cell(4)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(5)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(6)

    @property
    def _slot_editor_1553cc62ff(self):
        return self._cell(7)

    @property
    def _slot_actions_2b0dcdd400(self):
        return self._cell(8)

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(9)

class Type_t2p_rt_browser_focus_ts_EditorDetails_90_f02112c59e(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f666f6375735f7473_s456469746f7244657461696c735f39303238"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_ranges_47da8304ae(self):
        return self._cell(0)

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(1)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(2)

    @property
    def _slot_composing_e2d4e951bf(self):
        return self._cell(3)

    @property
    def _slot_inputType_7a58b32447(self):
        return self._cell(4)

    @property
    def _slot_view_2bcb43cbc8(self):
        return self._cell(5)

    @property
    def _slot_detail_9c0211c51d(self):
        return self._cell(6)

class Type_t2p_rt_browser_focus_ts_ActionDetails_18_632275de63(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f666f6375735f7473_s416374696f6e44657461696c735f3138313038"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_type_1303c06b0b(self):
        return self._cell(1)

    @property
    def _slot_detail_9c0211c51d(self):
        return self._cell(2)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(3)

    @property
    def _slot_which_77bc06c55d(self):
        return self._cell(4)

    @property
    def _slot_coordinates_29abdbc922(self):
        return self._cell(5)

    @property
    def _slot_modifiers_8527867bb5(self):
        return self._cell(6)

_linked_fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96 = False
def fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96 = True
    try:
        while True:
            value_3 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
            value_4 = value_3 >= 0.0
            value_5 = value_4
            if not value_5:
                break
            try:
                value_6 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
                value_7 = value_6 == 0.0
                if value_7:
                    return True
                else:
                    pass
                value_8 = local_t2p_l1_135d58562b_0
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8._value if not value_8._state else value_8.get()
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10._value if not value_10._state else value_10.get()
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                value_15 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_14, value_15, True)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                local_t2p_l2_2f5406a576_1._value = value_18
                local_t2p_l2_2f5406a576_1._state = 0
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
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d = False
def fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d(state, local_t2p_l3_4724bf89c3_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    global _linked_fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d = True
    try:
        value_2 = local_t2p_l3_4724bf89c3_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
        value_5 = not (value_4)
        if value_5:
            value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            return value_6
        else:
            pass
        value_7 = local_t2p_l3_4724bf89c3_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = value_9 >= 0.0
        value_11 = value_10
        if value_10:
            value_12 = local_t2p_l3_4724bf89c3_0
            value_13 = local_t2p_l3_4724bf89c3_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
            value_16 = _Cell(value_15)
            value_17 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_12, value_16, True)
            value_11 = value_17
        if value_11:
            value_18 = local_t2p_l3_4724bf89c3_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
            value_23 = local_t2p_l3_4724bf89c3_0
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
            value_26 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_22, value_25, True)
            return value_26
        else:
            pass
        value_27 = local_t2p_l3_4724bf89c3_0
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
        local_t2p_l4_683efe3e44_33 = value_33
        value_35 = local_t2p_l4_683efe3e44_33
        value_36 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_35, 0.0, "html", True)
        local_t2p_l5_b0cb50bf84_36 = value_36
        value_38 = local_t2p_l3_4724bf89c3_0
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
        value_43 = local_t2p_l5_b0cb50bf84_36
        value_44 = value_43 < 0.0
        if value_44:
            value_46 = -(1.0)
            value_45 = value_46
        else:
            value_47 = local_t2p_l4_683efe3e44_33
            value_48 = local_t2p_l5_b0cb50bf84_36
            value_49 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_47, value_48, "body", True)
            value_45 = value_49
        value_50 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_42, value_45, True)
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_data_2400____514f329896 = False
def fn_t2p_rt_browser_focus_ts_data_2400____514f329896(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_data_2400____514f329896"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l7_cf2c831fd4_1 = local_t2p_l7_cf2c831fd4_1._value if not local_t2p_l7_cf2c831fd4_1._state else local_t2p_l7_cf2c831fd4_1.get()
    global _linked_fn_t2p_rt_browser_focus_ts_data_2400____514f329896, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_focus_ts_data_2400____514f329896:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_focus_ts_data_2400____514f329896 = True
    try:
        value_3 = local_t2p_l7_cf2c831fd4_1
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_6 = local_t2p_l6_67104717c4_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
            value_9 = local_t2p_l7_cf2c831fd4_1
            if value_9.tag != 7:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            value_11 = state.global_t2p_rt_browser_focus_ts_missing_1490____1c087482c2
            value_11 = value_11._value if not value_11._state else value_11.get()
            if not isinstance(value_8, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_8.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
            value_12 = value_8.entries.get(id(value_10))
            if value_12 is None:
                value_13 = value_11
            else:
                value_13 = value_12[1]
            value_14 = value_13
            local_t2p_l8_73d7c64049_14 = value_14
            value_16 = local_t2p_l8_73d7c64049_14
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_20 != 0.0
            if value_21:
                value_22 = local_t2p_l8_73d7c64049_14
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = 0.0
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_25 < 0 or value_25 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_26 = value_23.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                return value_26
            else:
                pass
        else:
            pass
        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_30 = Type_t2p_rt_browser_focus_ts_FocusData_1183___a9d3ce8203(value_28, value_29)
        local_t2p_l9_48b1474cb7_30 = _Cell(value_30)
        value_32 = local_t2p_l9_48b1474cb7_30
        value_33 = value_32
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918 = False
def fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
        local_t2p_l12_ce5cecb714_2 = local_t2p_l12_ce5cecb714_2._value if not local_t2p_l12_ce5cecb714_2._state else local_t2p_l12_ce5cecb714_2.get()
        local_t2p_l13_7c5e0b83ce_3 = local_t2p_l13_7c5e0b83ce_3._value if not local_t2p_l13_7c5e0b83ce_3._state else local_t2p_l13_7c5e0b83ce_3.get()
    global _linked_fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918, unit_557cc4ea44b0, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918 = True
    try:
        value_5 = local_t2p_l10_bfb1783f2d_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = local_t2p_l12_ce5cecb714_2
        value_9 = local_t2p_l12_ce5cecb714_2
        value_10 = value_9 == "focusin"
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l12_ce5cecb714_2
            value_13 = value_12 == "focusout"
            value_11 = value_13
        value_14 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_7, "FocusEvent", value_8, value_11, False, True, True, True)
        local_t2p_l14_1e0578a88a_14 = value_14
        value_16 = local_t2p_l10_bfb1783f2d_0
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
        value_21 = local_t2p_l13_7c5e0b83ce_3
        value_22 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_20, value_21, True)
        value_23 = local_t2p_l10_bfb1783f2d_0
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
        value_28 = Type_t2p_rt_browser_focus_ts_FocusData_1183___a9d3ce8203(value_22, value_27)
        local_t2p_l15_c11a0aeb31_28 = _Cell(value_28)
        value_30 = local_t2p_l15_c11a0aeb31_28
        value_31 = value_30
        local_t2p_l16_0ee134e0ea_31 = value_31
        value_33 = local_t2p_l16_0ee134e0ea_31
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l17_abcbcd630c_35 = _Cell(value_35)
        value_37 = local_t2p_l17_abcbcd630c_35
        value_38 = value_37
        local_t2p_l18_8601e4b9fd_38 = value_38
        value_40 = local_t2p_l14_1e0578a88a_14
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
        value_43 = value_42.tag
        value_44 = value_43 == 7
        if value_44:
            value_45 = local_t2p_l10_bfb1783f2d_0
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = (value_46._fields[6].get() if value_46._addressed & (1 << 6) else value_46._fields[6])
            value_48 = local_t2p_l14_1e0578a88a_14
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[3].get() if value_49._addressed & (1 << 3) else value_49._fields[3])
            if value_50.tag != 7:
                raise PortableFault(1, None)
            value_51 = (value_50._payload[0] if type(value_50._payload) is tuple else value_50._payload[0].get())
            value_52 = local_t2p_l18_8601e4b9fd_38
            if not isinstance(value_47, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_47.check(state._heap, value_51, 1, "t2p: invalid weak-table handle")
            value_47.set_entry(value_51, value_52)
        else:
            pass
        value_53 = local_t2p_l10_bfb1783f2d_0
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
        value_56 = local_t2p_l10_bfb1783f2d_0
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
        if value_58 is None:
            raise PortableFault(1, None)
        value_59 = value_58._value if not value_58._state else value_58.get()
        value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
        value_61 = local_t2p_l11_3de17e38ad_1
        value_62 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_60, value_61, True)
        value_63 = local_t2p_l14_1e0578a88a_14
        value_64 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_55, value_62, value_63, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353"
    if not _by_value:
        local_t2p_l19_4c1a73dcb3_0 = local_t2p_l19_4c1a73dcb3_0._value if not local_t2p_l19_4c1a73dcb3_0._state else local_t2p_l19_4c1a73dcb3_0.get()
        local_t2p_l20_414de710bd_1 = local_t2p_l20_414de710bd_1._value if not local_t2p_l20_414de710bd_1._state else local_t2p_l20_414de710bd_1.get()
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353, unit_978244ecfe9e, unit_bc6bfd611a40, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353 = True
    try:
        value_3 = local_t2p_l19_4c1a73dcb3_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
        value_6 = not (value_5)
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document focus owner is retired", True)
            raise _Return(None)
        else:
            pass
        value_8 = local_t2p_l20_414de710bd_1
        value_9 = -(1.0)
        value_10 = value_8 < value_9
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l20_414de710bd_1
            if 1.0 == 0.0:
                value_13 = float('nan')
            else:
                try:
                    value_13 = math.fmod(value_12, 1.0)
                except ValueError:
                    value_13 = float('nan')
            value_14 = value_13 != 0.0
            value_11 = value_14
        if value_11:
            value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native focus selection requires an owned element index or no element", True)
            raise _Return(None)
        else:
            pass
        value_16 = local_t2p_l20_414de710bd_1
        value_17 = value_16 >= 0.0
        value_18 = value_17
        if value_17:
            value_19 = local_t2p_l19_4c1a73dcb3_0
            value_20 = local_t2p_l20_414de710bd_1
            value_21 = _Cell(value_20)
            value_22 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_19, value_21, True)
            value_23 = not (value_22)
            value_24 = value_23
            if not value_23:
                value_25 = local_t2p_l19_4c1a73dcb3_0
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                value_32 = local_t2p_l20_414de710bd_1
                value_33 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_31, value_32, True)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                value_36 = value_35 == ""
                value_24 = value_36
            value_18 = value_24
        if value_18:
            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native focus selection must name a connected element", True)
            raise _Return(None)
        else:
            pass
        value_38 = local_t2p_l20_414de710bd_1
        value_39 = local_t2p_l19_4c1a73dcb3_0
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
        value_42 = value_38 == value_41
        if value_42:
            raise _Return(None)
        else:
            pass
        value_43 = local_t2p_l19_4c1a73dcb3_0
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = (value_44._fields[4].get() if value_44._addressed & (1 << 4) else value_44._fields[4])
        if value_45:
            value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: reentrant focus selection requires its native transition protocol", True)
            raise _Return(None)
        else:
            pass
        value_47 = None
        try:
            value_49 = local_t2p_l19_4c1a73dcb3_0
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_48 = value_50
        except PortableFault as value_51:
            value_47 = value_51
            value_48 = None
        if value_47 is not None:
            raise value_47
        value_48._cell(4).value = True
        value_52 = None
        try:
            try:
                value_54 = local_t2p_l19_4c1a73dcb3_0
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                local_t2p_l21_5df930dc86_56 = value_56
                value_58 = None
                try:
                    value_60 = local_t2p_l19_4c1a73dcb3_0
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_59 = value_61
                except PortableFault as value_62:
                    value_58 = value_62
                    value_59 = None
                value_63 = -(1.0)
                if value_58 is not None:
                    raise value_58
                value_59._cell(1).value = value_63
                value_64 = local_t2p_l19_4c1a73dcb3_0
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                value_67 = value_66
                if value_66:
                    value_68 = local_t2p_l21_5df930dc86_56
                    value_69 = value_68 >= 0.0
                    value_67 = value_69
                if value_67:
                    value_70 = local_t2p_l19_4c1a73dcb3_0
                    value_71 = local_t2p_l21_5df930dc86_56
                    value_72 = local_t2p_l20_414de710bd_1
                    value_73 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_70, value_71, "blur", value_72, True)
                    value_74 = local_t2p_l19_4c1a73dcb3_0
                    value_75 = local_t2p_l21_5df930dc86_56
                    value_76 = local_t2p_l20_414de710bd_1
                    value_77 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_74, value_75, "focusout", value_76, True)
                else:
                    pass
                value_78 = local_t2p_l20_414de710bd_1
                value_79 = value_78 >= 0.0
                value_80 = value_79
                if value_79:
                    value_81 = local_t2p_l19_4c1a73dcb3_0
                    value_82 = local_t2p_l20_414de710bd_1
                    value_83 = _Cell(value_82)
                    value_84 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_81, value_83, True)
                    value_85 = not (value_84)
                    value_80 = value_85
                if value_80:
                    raise _Return(None)
                else:
                    pass
                value_86 = None
                try:
                    value_88 = local_t2p_l19_4c1a73dcb3_0
                    if value_88 is None:
                        raise PortableFault(1, None)
                    value_89 = value_88._value if not value_88._state else value_88.get()
                    value_87 = value_89
                except PortableFault as value_90:
                    value_86 = value_90
                    value_87 = None
                value_91 = local_t2p_l20_414de710bd_1
                if value_86 is not None:
                    raise value_86
                value_87._cell(1).value = value_91
                value_92 = local_t2p_l20_414de710bd_1
                value_93 = value_92 >= 0.0
                if value_93:
                    value_94 = local_t2p_l19_4c1a73dcb3_0
                    if value_94 is None:
                        raise PortableFault(1, None)
                    value_95 = value_94._value if not value_94._state else value_94.get()
                    value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
                    if value_96 is None:
                        raise PortableFault(1, None)
                    value_97 = value_96._value if not value_96._state else value_96.get()
                    value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
                    value_99 = local_t2p_l20_414de710bd_1
                    value_100 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEnsu_cc9314c58d(state, value_98, value_99, True)
                else:
                    pass
                value_101 = local_t2p_l19_4c1a73dcb3_0
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101._value if not value_101._state else value_101.get()
                value_103 = (value_102._fields[2].get() if value_102._addressed & (1 << 2) else value_102._fields[2])
                value_104 = value_103
                if value_103:
                    value_105 = local_t2p_l20_414de710bd_1
                    value_106 = value_105 >= 0.0
                    value_104 = value_106
                if value_104:
                    value_107 = local_t2p_l19_4c1a73dcb3_0
                    value_108 = local_t2p_l20_414de710bd_1
                    value_109 = local_t2p_l21_5df930dc86_56
                    value_110 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_107, value_108, "focus", value_109, True)
                    value_111 = local_t2p_l19_4c1a73dcb3_0
                    value_112 = local_t2p_l20_414de710bd_1
                    value_113 = local_t2p_l21_5df930dc86_56
                    value_114 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_111, value_112, "focusin", value_113, True)
                else:
                    pass
            except _Thrown as value_53:
                raise
        except BaseException as value_53:
            value_52 = value_53
        if not isinstance(value_52, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_52):
                    value_115 = None
                    try:
                        value_117 = local_t2p_l19_4c1a73dcb3_0
                        if value_117 is None:
                            raise PortableFault(1, None)
                        value_118 = value_117._value if not value_117._state else value_117.get()
                        value_116 = value_118
                    except PortableFault as value_119:
                        value_115 = value_119
                        value_116 = None
                    if value_115 is not None:
                        raise value_115
                    value_116._cell(4).value = False
            except BaseException as value_53:
                value_52 = value_53
        if value_52 is not None:
            raise value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
        local_t2p_l24_80c640f929_2 = local_t2p_l24_80c640f929_2._value if not local_t2p_l24_80c640f929_2._state else local_t2p_l24_80c640f929_2.get()
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6 = True
    try:
        value_4 = local_t2p_l22_ac72df1520_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l22_ac72df1520_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
            value_11 = value_10 >= 0.0
            value_7 = value_11
        if value_7:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document focus host is already bound", True)
            return None
        else:
            pass
        value_13 = None
        try:
            value_15 = local_t2p_l22_ac72df1520_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        if value_13 is not None:
            raise value_13
        value_14._cell(3).value = True
        value_18 = None
        try:
            value_20 = local_t2p_l22_ac72df1520_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_19 = value_21
        except PortableFault as value_22:
            value_18 = value_22
            value_19 = None
        value_23 = local_t2p_l23_70c7383ef8_1
        if value_18 is not None:
            raise value_18
        value_19._cell(2).value = value_23
        value_24 = None
        try:
            value_26 = local_t2p_l22_ac72df1520_0
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_25 = value_27
        except PortableFault as value_28:
            value_24 = value_28
            value_25 = None
        value_29 = local_t2p_l24_80c640f929_2
        if value_24 is not None:
            raise value_24
        value_25._cell(9).value = value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515(state, local_t2p_l25_e68f9c066f_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_b32b837515 = True
    try:
        value_2 = local_t2p_l25_e68f9c066f_0
        value_3 = -(1.0)
        value_4 = _WeakMap(state._heap)
        value_5 = _WeakMap(state._heap)
        value_6 = _WeakMap(state._heap)
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e), (state, ))
        value_8 = value_7()
        value_9 = Type_t2p_rt_browser_focus_ts_JsBrowserFocus_1_3ac06fa3f0(value_2, value_3, False, False, False, True, value_6, value_5, value_4, value_8)
        local_t2p_l26_3953cfda15_9 = _Cell(value_9)
        value_11 = local_t2p_l26_3953cfda15_9
        value_12 = value_11
        local_t2p_l27_bbe1d21ecf_12 = value_12
        value_14 = local_t2p_l25_e68f9c066f_0
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
        local_t2p_l28_fa5f01525c_16 = value_16
        value_18 = local_t2p_l28_fa5f01525c_16
        value_19 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_18, "Document", True, True)
        value_20 = local_t2p_l27_bbe1d21ecf_12
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l28_fa5f01525c_16
        value_23 = _Cell(value_22)
        def value_24(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _Cell(value_27)
                return value_24(value_26, value_28)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7), (state, capture0, capture1,))
        value_29 = value_24(value_21, value_23)
        value_30 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_19, "Document.prototype", "activeElement", "get", value_29, True)
        value_31 = local_t2p_l28_fa5f01525c_16
        value_32 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_31, "Document", True, True)
        value_33 = local_t2p_l27_bbe1d21ecf_12
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l28_fa5f01525c_16
        value_36 = _Cell(value_35)
        def value_37(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _Cell(value_38)
                value_40 = capture1._value if not capture1._state else capture1.get()
                value_41 = _Cell(value_40)
                return value_37(value_39, value_41)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f), (state, capture0, capture1,))
        value_42 = value_37(value_34, value_36)
        value_43 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_32, "Document.prototype", "hasFocus", "value", value_42, True)
        value_44 = _Cell("HTMLElement")
        value_45 = _Cell("SVGElement")
        value_46 = _Vector([value_44, value_45], 2)
        local_t2p_l29_4c5d1997b2_46 = _Cell(value_46)
        value_48 = local_t2p_l29_4c5d1997b2_46
        value_49 = value_48
        local_t2p_l30_f4b3324412_49 = value_49
        local_t2p_l31_c45a39a612_50 = 0.0
        while True:
            value_52 = local_t2p_l31_c45a39a612_50
            value_53 = local_t2p_l30_f4b3324412_49
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = len(value_54.cells)
            value_56 = int(value_55) & ((1 << 64) - 1)
            value_57 = float(value_56)
            value_58 = value_52 < value_57
            value_59 = value_58
            if not value_59:
                break
            try:
                value_60 = local_t2p_l30_f4b3324412_49
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_62 = local_t2p_l31_c45a39a612_50
                value_63 = value_62
                if math.isnan(value_63):
                    value_63 = 0
                elif math.isinf(value_63):
                    value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                else:
                    value_63 = int(value_63)
                value_64 = int(value_63) & ((1 << 64) - 1)
                if value_64 < 0 or value_64 >= len(value_61.cells):
                    raise PortableFault(1, None)
                value_65 = value_61.cells[value_64]
                value_65 = value_65._value if not value_65._state else value_65.get()
                local_t2p_l32_adacdc6612_65 = value_65
                value_67 = local_t2p_l28_fa5f01525c_16
                value_68 = local_t2p_l32_adacdc6612_65
                value_69 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_67, value_68, True, True)
                local_t2p_l33_2273933e52_69 = value_69
                local_t2p_l34_ff37ecc8ca_70 = 0.0
                while True:
                    value_72 = local_t2p_l34_ff37ecc8ca_70
                    value_73 = value_72 < 2.0
                    value_74 = value_73
                    if not value_74:
                        break
                    try:
                        value_75 = local_t2p_l34_ff37ecc8ca_70
                        value_76 = value_75 == 0.0
                        if value_76:
                            value_77 = "focus"
                        else:
                            value_77 = "blur"
                        local_t2p_l35_b2aa569bbd_77 = value_77
                        value_79 = local_t2p_l33_2273933e52_69
                        value_80 = local_t2p_l32_adacdc6612_65
                        value_81 = value_80 + ".prototype"
                        value_82 = local_t2p_l35_b2aa569bbd_77
                        value_83 = local_t2p_l27_bbe1d21ecf_12
                        value_84 = _Cell(value_83)
                        value_85 = local_t2p_l28_fa5f01525c_16
                        value_86 = _Cell(value_85)
                        value_87 = local_t2p_l32_adacdc6612_65
                        value_88 = _Cell(value_87)
                        value_89 = local_t2p_l35_b2aa569bbd_77
                        value_90 = _Cell(value_89)
                        def value_91(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_92 = capture0._value if not capture0._state else capture0.get()
                                value_93 = _Cell(value_92)
                                value_94 = capture1._value if not capture1._state else capture1.get()
                                value_95 = _Cell(value_94)
                                value_96 = capture2._value if not capture2._state else capture2.get()
                                value_97 = _Cell(value_96)
                                value_98 = capture3._value if not capture3._state else capture3.get()
                                value_99 = _Cell(value_98)
                                return value_91(value_93, value_95, value_97, value_99)
                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9), (state, capture0, capture1, capture2, capture3,))
                        value_100 = value_91(value_84, value_86, value_88, value_90)
                        value_101 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_79, value_81, value_82, "value", value_100, True)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_102 = local_t2p_l34_ff37ecc8ca_70
                        value_103 = value_102 + 1.0
                        local_t2p_l34_ff37ecc8ca_70 = value_103
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_104 = local_t2p_l31_c45a39a612_50
                value_105 = value_104 + 1.0
                local_t2p_l31_c45a39a612_50 = value_105
            except _Continue:
                continue
            except _Break:
                break
        value_106 = local_t2p_l28_fa5f01525c_16
        value_107 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_106, "FocusEvent", True, True)
        value_108 = local_t2p_l27_bbe1d21ecf_12
        value_109 = _Cell(value_108)
        def value_110(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_73_e92ae8a77f(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_111 = capture0._value if not capture0._state else capture0.get()
                value_112 = _Cell(value_111)
                return value_110(value_112)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_73_e92ae8a77f, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_73_e92ae8a77f), (state, capture0,))
        value_113 = value_110(value_109)
        value_114 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_107, "FocusEvent.prototype", "relatedTarget", "get", value_113, True)
        value_115 = None
        try:
            value_117 = local_t2p_l28_fa5f01525c_16
            if value_117 is None:
                raise PortableFault(1, None)
            value_118 = value_117._value if not value_117._state else value_117.get()
            value_116 = value_118
        except PortableFault as value_119:
            value_115 = value_119
            value_116 = None
        value_120 = local_t2p_l27_bbe1d21ecf_12
        value_121 = _Cell(value_120)
        def value_122(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_3a46a1ec64(state, capture0, _Cell(argument1))
            def clone():
                value_123 = capture0._value if not capture0._state else capture0.get()
                value_124 = _Cell(value_123)
                return value_122(value_124)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_3a46a1ec64, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_3a46a1ec64), (state, capture0,))
        value_125 = value_122(value_121)
        if value_115 is not None:
            raise value_115
        value_116._cell(7).value = value_125
        value_126 = local_t2p_l25_e68f9c066f_0
        value_127 = local_t2p_l27_bbe1d21ecf_12
        if value_127 is None:
            raise PortableFault(1, None)
        value_128 = value_127._value if not value_127._state else value_127.get()
        value_129 = (value_128._fields[7].get() if value_128._addressed & (1 << 7) else value_128._fields[7])
        value_130 = fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc(state, value_126, value_129, True)
        local_t2p_l36_817f2a98e4_130 = value_130
        value_132 = local_t2p_l27_bbe1d21ecf_12
        value_133 = fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020(state, value_132, True)
        value_134 = local_t2p_l28_fa5f01525c_16
        value_135 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_134, "UIEvent", True, True)
        value_136 = local_t2p_l27_bbe1d21ecf_12
        value_137 = _Cell(value_136)
        value_138 = local_t2p_l36_817f2a98e4_130
        value_139 = _Cell(value_138)
        def value_140(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_56aaaeafc1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_141 = capture0._value if not capture0._state else capture0.get()
                value_142 = _Cell(value_141)
                value_143 = capture1._value if not capture1._state else capture1.get()
                value_144 = value_143.clone() if value_143 is not None else None
                value_145 = _Cell(value_144)
                return value_140(value_142, value_145)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_56aaaeafc1, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_56aaaeafc1), (state, capture0, capture1,))
        value_146 = value_140(value_137, value_139)
        value_147 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_135, "UIEvent.prototype", "view", "get", value_146, True)
        value_148 = local_t2p_l28_fa5f01525c_16
        value_149 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_148, "UIEvent", True, True)
        value_150 = local_t2p_l27_bbe1d21ecf_12
        value_151 = _Cell(value_150)
        value_152 = local_t2p_l36_817f2a98e4_130
        value_153 = _Cell(value_152)
        def value_154(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_155 = capture0._value if not capture0._state else capture0.get()
                value_156 = _Cell(value_155)
                value_157 = capture1._value if not capture1._state else capture1.get()
                value_158 = value_157.clone() if value_157 is not None else None
                value_159 = _Cell(value_158)
                return value_154(value_156, value_159)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d), (state, capture0, capture1,))
        value_160 = value_154(value_151, value_153)
        value_161 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_149, "UIEvent.prototype", "detail", "get", value_160, True)
        value_162 = local_t2p_l28_fa5f01525c_16
        if value_162 is None:
            raise PortableFault(1, None)
        value_163 = value_162._value if not value_162._state else value_162.get()
        value_164 = (value_163._fields[0].get() if value_163._addressed & (1 << 0) else value_163._fields[0])
        if value_164 is None:
            raise PortableFault(1, None)
        value_165 = value_164._value if not value_164._state else value_164.get()
        value_166 = (value_165._fields[7].get() if value_165._addressed & (1 << 7) else value_165._fields[7])
        local_t2p_l37_91a9f6584d_166 = value_166
        value_168 = None
        try:
            value_170 = local_t2p_l28_fa5f01525c_16
            if value_170 is None:
                raise PortableFault(1, None)
            value_171 = value_170._value if not value_170._state else value_170.get()
            value_172 = (value_171._fields[0].get() if value_171._addressed & (1 << 0) else value_171._fields[0])
            if value_172 is None:
                raise PortableFault(1, None)
            value_173 = value_172._value if not value_172._state else value_172.get()
            value_169 = value_173
        except PortableFault as value_174:
            value_168 = value_174
            value_169 = None
        value_175 = local_t2p_l27_bbe1d21ecf_12
        value_176 = _Cell(value_175)
        value_177 = local_t2p_l28_fa5f01525c_16
        value_178 = _Cell(value_177)
        value_179 = local_t2p_l37_91a9f6584d_166
        value_180 = _Cell(value_179)
        def value_181(capture0, capture1, capture2):
            def invoke(argument3):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_182 = capture0._value if not capture0._state else capture0.get()
                value_183 = _Cell(value_182)
                value_184 = capture1._value if not capture1._state else capture1.get()
                value_185 = _Cell(value_184)
                value_186 = capture2._value if not capture2._state else capture2.get()
                value_187 = value_186.clone() if value_186 is not None else None
                value_188 = _Cell(value_187)
                return value_181(value_183, value_185, value_188)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d), (state, capture0, capture1, capture2,))
        value_189 = value_181(value_176, value_178, value_180)
        if value_168 is not None:
            raise value_168
        value_169._cell(7).value = value_189
        value_190 = local_t2p_l28_fa5f01525c_16
        if value_190 is None:
            raise PortableFault(1, None)
        value_191 = value_190._value if not value_190._state else value_190.get()
        value_192 = (value_191._fields[0].get() if value_191._addressed & (1 << 0) else value_191._fields[0])
        if value_192 is None:
            raise PortableFault(1, None)
        value_193 = value_192._value if not value_192._state else value_192.get()
        value_194 = (value_193._fields[6].get() if value_193._addressed & (1 << 6) else value_193._fields[6])
        local_t2p_l38_1ba6fabe56_194 = value_194
        value_196 = None
        try:
            value_198 = local_t2p_l28_fa5f01525c_16
            if value_198 is None:
                raise PortableFault(1, None)
            value_199 = value_198._value if not value_198._state else value_198.get()
            value_200 = (value_199._fields[0].get() if value_199._addressed & (1 << 0) else value_199._fields[0])
            if value_200 is None:
                raise PortableFault(1, None)
            value_201 = value_200._value if not value_200._state else value_200.get()
            value_197 = value_201
        except PortableFault as value_202:
            value_196 = value_202
            value_197 = None
        value_203 = local_t2p_l27_bbe1d21ecf_12
        value_204 = _Cell(value_203)
        value_205 = local_t2p_l28_fa5f01525c_16
        value_206 = _Cell(value_205)
        value_207 = local_t2p_l38_1ba6fabe56_194
        value_208 = _Cell(value_207)
        def value_209(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_210 = capture0._value if not capture0._state else capture0.get()
                value_211 = _Cell(value_210)
                value_212 = capture1._value if not capture1._state else capture1.get()
                value_213 = _Cell(value_212)
                value_214 = capture2._value if not capture2._state else capture2.get()
                value_215 = value_214.clone() if value_214 is not None else None
                value_216 = _Cell(value_215)
                return value_209(value_211, value_213, value_216)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b), (state, capture0, capture1, capture2,))
        value_217 = value_209(value_204, value_206, value_208)
        if value_196 is not None:
            raise value_196
        value_197._cell(6).value = value_217
        value_218 = local_t2p_l27_bbe1d21ecf_12
        return value_218
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_focus_ts_jsBrowserFocusRe_cf01e48816(state, local_t2p_l39_f5e4bdac94_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocusRe_cf01e48816"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l39_f5e4bdac94_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        if value_2 is not None:
            raise value_2
        value_3._cell(5).value = False
        value_7 = None
        try:
            value_9 = local_t2p_l39_f5e4bdac94_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = -(1.0)
        if value_7 is not None:
            raise value_7
        value_8._cell(1).value = value_12
        value_13 = None
        try:
            value_15 = local_t2p_l39_f5e4bdac94_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        value_18 = _WeakMap(state._heap)
        if value_13 is not None:
            raise value_13
        value_14._cell(6).value = value_18
        value_19 = None
        try:
            value_21 = local_t2p_l39_f5e4bdac94_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        value_24 = _WeakMap(state._heap)
        if value_19 is not None:
            raise value_19
        value_20._cell(7).value = value_24
        value_25 = None
        try:
            value_27 = local_t2p_l39_f5e4bdac94_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_26 = value_28
        except PortableFault as value_29:
            value_25 = value_29
            value_26 = None
        value_30 = _WeakMap(state._heap)
        if value_25 is not None:
            raise value_25
        value_26._cell(8).value = value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a = False
def fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a"
    if not _by_value:
        local_t2p_l40_8779ef86a9_0 = local_t2p_l40_8779ef86a9_0._value if not local_t2p_l40_8779ef86a9_0._state else local_t2p_l40_8779ef86a9_0.get()
        local_t2p_l41_2e65edf862_1 = local_t2p_l41_2e65edf862_1._value if not local_t2p_l41_2e65edf862_1._state else local_t2p_l41_2e65edf862_1.get()
    global _linked_fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a = True
    try:
        value_3 = local_t2p_l40_8779ef86a9_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_7 = local_t2p_l40_8779ef86a9_0
            value_8 = local_t2p_l41_2e65edf862_1
            value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, value_8, True)
            value_6 = value_9
        else:
            value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_6 = value_10
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_focus_ts_inputOperation_9_a4e804bdc7(state, local_t2p_l42_cf6373f4d7_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_focus_ts_inputOperation_9_a4e804bdc7"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
    try:
        value_2 = [_Cell(item) for item in ("insertText", "insertLineBreak", "insertParagraph", "insertOrderedList", "insertUnorderedList", "insertHorizontalRule", "insertFromPaste", "insertFromDrop", "insertFromYank", "insertReplacementText", "insertCompositionText", "insertLink", "deleteWordBackward", "deleteWordForward", "deleteSoftLineBackward", "deleteSoftLineForward", "deleteHardLineBackward", "deleteHardLineForward", "deleteContentBackward", "deleteContentForward", "deleteByCut", "deleteByDrag", "historyUndo", "historyRedo", "formatBold", "formatItalic", "formatUnderline", "formatStrikeThrough", "formatSuperscript", "formatSubscript", "formatJustifyCenter", "formatJustifyFull", "formatJustifyRight", "formatJustifyLeft", "formatIndent", "formatOutdent", "formatRemove", "formatSetBlockTextDirection",)]
        value_3 = _Vector(value_2, 38)
        local_t2p_l43_afdf41e8b9_3 = _Cell(value_3)
        value_5 = local_t2p_l43_afdf41e8b9_3
        value_6 = value_5
        local_t2p_l44_98e87f3811_6 = value_6
        local_t2p_l45_43479e4ff3_7 = 0.0
        while True:
            value_9 = local_t2p_l45_43479e4ff3_7
            value_10 = local_t2p_l44_98e87f3811_6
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
                value_17 = local_t2p_l42_cf6373f4d7_0
                value_18 = local_t2p_l44_98e87f3811_6
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l45_43479e4ff3_7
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
                value_24 = value_17 == value_23
                if value_24:
                    value_25 = local_t2p_l42_cf6373f4d7_0
                    return value_25
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_26 = local_t2p_l45_43479e4ff3_7
                value_27 = value_26 + 1.0
                local_t2p_l45_43479e4ff3_7 = value_27
            except _Continue:
                continue
            except _Break:
                break
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc = False
def fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
    global _linked_fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_focus_ts_editorEvents_101_4bf44759fc = True
    try:
        value_3 = local_t2p_l46_1d7e83e9bb_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        local_t2p_l48_6e13c3f6c3_5 = value_5
        value_7 = local_t2p_l47_e24738c294_1
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_46dc547183(state, capture0, _Cell(argument1))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                return value_9(value_11)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_46dc547183, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_46dc547183), (state, capture0,))
        value_12 = value_9(value_8)
        local_t2p_l49_dfa465f779_12 = value_12
        value_14 = _Cell("InputEvent")
        value_15 = _Cell("CompositionEvent")
        value_16 = _Vector([value_14, value_15], 2)
        local_t2p_l50_a93244f920_16 = _Cell(value_16)
        value_18 = local_t2p_l50_a93244f920_16
        value_19 = value_18
        local_t2p_l51_495981ac44_19 = value_19
        local_t2p_l52_4223434bf1_20 = 0.0
        while True:
            value_22 = local_t2p_l52_4223434bf1_20
            value_23 = local_t2p_l51_495981ac44_19
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = value_22 < value_27
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l51_495981ac44_19
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = local_t2p_l52_4223434bf1_20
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
                local_t2p_l53_5fc9cb59f5_35 = value_35
                value_37 = local_t2p_l53_5fc9cb59f5_35
                value_38 = value_37 == "InputEvent"
                local_t2p_l54_0591951947_38 = value_38
                value_40 = local_t2p_l48_6e13c3f6c3_5
                value_41 = local_t2p_l53_5fc9cb59f5_35
                value_42 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_40, value_41, False, True)
                local_t2p_l55_88de113ff7_42 = value_42
                value_44 = local_t2p_l48_6e13c3f6c3_5
                value_45 = local_t2p_l53_5fc9cb59f5_35
                value_46 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_44, value_45, True, True)
                local_t2p_l56_3eec12e389_46 = value_46
                value_48 = local_t2p_l53_5fc9cb59f5_35
                value_49 = "Failed to construct '" + value_48
                value_50 = value_49 + "': "
                local_t2p_l57_b6d032597d_50 = value_50
                value_52 = local_t2p_l55_88de113ff7_42
                value_53 = value_52.tag
                value_54 = value_53 == 7
                if value_54:
                    value_55 = None
                    try:
                        value_57 = local_t2p_l55_88de113ff7_42
                        if value_57.tag != 7:
                            raise PortableFault(1, None)
                        value_58 = (value_57._payload[0] if type(value_57._payload) is tuple else value_57._payload[0].get())
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58._value if not value_58._state else value_58.get()
                        value_56 = value_59
                    except PortableFault as value_60:
                        value_55 = value_60
                        value_56 = None
                    value_61 = local_t2p_l53_5fc9cb59f5_35
                    value_62 = value_61
                    value_63 = local_t2p_l57_b6d032597d_50
                    value_64 = _Cell(value_63)
                    def value_65(capture0):
                        def invoke(argument1, argument2):
                            return fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6(state, capture0, _Cell(argument1), _Cell(argument2))
                        def clone():
                            value_66 = capture0._value if not capture0._state else capture0.get()
                            value_67 = _Cell(value_66)
                            return value_65(value_67)
                        return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6), (state, capture0,))
                    value_68 = value_65(value_64)
                    value_69 = value_68
                    value_70 = local_t2p_l46_1d7e83e9bb_0
                    value_71 = _Cell(value_70)
                    value_72 = local_t2p_l47_e24738c294_1
                    value_73 = _Cell(value_72)
                    value_74 = local_t2p_l48_6e13c3f6c3_5
                    value_75 = _Cell(value_74)
                    value_76 = local_t2p_l53_5fc9cb59f5_35
                    value_77 = _Cell(value_76)
                    value_78 = local_t2p_l54_0591951947_38
                    value_79 = _Cell(value_78)
                    value_80 = local_t2p_l57_b6d032597d_50
                    value_81 = _Cell(value_80)
                    def value_82(capture0, capture1, capture2, capture3, capture4, capture5):
                        def invoke(argument6, argument7):
                            return fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                        def clone():
                            value_83 = capture0._value if not capture0._state else capture0.get()
                            value_84 = _Cell(value_83)
                            value_85 = capture1._value if not capture1._state else capture1.get()
                            value_86 = _Cell(value_85)
                            value_87 = capture2._value if not capture2._state else capture2.get()
                            value_88 = _Cell(value_87)
                            value_89 = capture3._value if not capture3._state else capture3.get()
                            value_90 = _Cell(value_89)
                            value_91 = capture4._value if not capture4._state else capture4.get()
                            value_92 = _Cell(value_91)
                            value_93 = capture5._value if not capture5._state else capture5.get()
                            value_94 = _Cell(value_93)
                            return value_82(value_84, value_86, value_88, value_90, value_92, value_94)
                        return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                    value_95 = value_82(value_71, value_73, value_75, value_77, value_79, value_81)
                    value_96 = value_95
                    value_97 = local_t2p_l53_5fc9cb59f5_35
                    value_98 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_97, True)
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98._value if not value_98._state else value_98.get()
                    value_100 = (value_99._fields[2].get() if value_99._addressed & (1 << 2) else value_99._fields[2])
                    value_101 = value_100
                    value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_62, value_69, value_96, value_101,))
                    if value_55 is not None:
                        raise value_55
                    value_56._cell(6).value = _storage._store_f170232bf178d6(value_56._cell(6).value, value_102)
                else:
                    pass
                value_103 = local_t2p_l54_0591951947_38
                if value_103:
                    value_105 = [_Cell(item) for item in ("data", "isComposing", "inputType", "dataTransfer", "getTargetRanges",)]
                    value_106 = _Vector(value_105, 5)
                    local_t2p_l58_6c79e4146d_106 = _Cell(value_106)
                    value_108 = local_t2p_l58_6c79e4146d_106
                    value_109 = value_108
                    value_104 = value_109
                else:
                    value_110 = _Cell("data")
                    value_111 = _Vector([value_110], 1)
                    local_t2p_l59_1390630493_111 = _Cell(value_111)
                    value_113 = local_t2p_l59_1390630493_111
                    value_114 = value_113
                    value_104 = value_114
                local_t2p_l60_9f8a8b22eb_114 = value_104
                local_t2p_l61_2f58a2b6a6_115 = 0.0
                while True:
                    value_117 = local_t2p_l61_2f58a2b6a6_115
                    value_118 = local_t2p_l60_9f8a8b22eb_114
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118._value if not value_118._state else value_118.get()
                    value_120 = len(value_119.cells)
                    value_121 = int(value_120) & ((1 << 64) - 1)
                    value_122 = float(value_121)
                    value_123 = value_117 < value_122
                    value_124 = value_123
                    if not value_124:
                        break
                    try:
                        value_125 = local_t2p_l60_9f8a8b22eb_114
                        if value_125 is None:
                            raise PortableFault(1, None)
                        value_126 = value_125._value if not value_125._state else value_125.get()
                        value_127 = local_t2p_l61_2f58a2b6a6_115
                        value_128 = value_127
                        if math.isnan(value_128):
                            value_128 = 0
                        elif math.isinf(value_128):
                            value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                        else:
                            value_128 = int(value_128)
                        value_129 = int(value_128) & ((1 << 64) - 1)
                        if value_129 < 0 or value_129 >= len(value_126.cells):
                            raise PortableFault(1, None)
                        value_130 = value_126.cells[value_129]
                        value_130 = value_130._value if not value_130._state else value_130.get()
                        local_t2p_l62_b3013a9588_130 = value_130
                        value_132 = local_t2p_l56_3eec12e389_46
                        value_133 = local_t2p_l53_5fc9cb59f5_35
                        value_134 = value_133 + ".prototype"
                        value_135 = local_t2p_l62_b3013a9588_130
                        value_136 = local_t2p_l62_b3013a9588_130
                        value_137 = value_136 == "getTargetRanges"
                        if value_137:
                            value_138 = "value"
                        else:
                            value_138 = "get"
                        value_139 = local_t2p_l48_6e13c3f6c3_5
                        value_140 = _Cell(value_139)
                        value_141 = local_t2p_l49_dfa465f779_12
                        value_142 = _Cell(value_141)
                        value_143 = local_t2p_l53_5fc9cb59f5_35
                        value_144 = _Cell(value_143)
                        value_145 = local_t2p_l62_b3013a9588_130
                        value_146 = _Cell(value_145)
                        def value_147(capture0, capture1, capture2, capture3):
                            def invoke(argument4, argument5):
                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_148 = capture0._value if not capture0._state else capture0.get()
                                value_149 = _Cell(value_148)
                                value_150 = capture1._value if not capture1._state else capture1.get()
                                value_151 = value_150.clone() if value_150 is not None else None
                                value_152 = _Cell(value_151)
                                value_153 = capture2._value if not capture2._state else capture2.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture3._value if not capture3._state else capture3.get()
                                value_156 = _Cell(value_155)
                                return value_147(value_149, value_152, value_154, value_156)
                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf), (state, capture0, capture1, capture2, capture3,))
                        value_157 = value_147(value_140, value_142, value_144, value_146)
                        value_158 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_132, value_134, value_135, value_138, value_157, True)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_159 = local_t2p_l61_2f58a2b6a6_115
                        value_160 = value_159 + 1.0
                        local_t2p_l61_2f58a2b6a6_115 = value_160
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_161 = local_t2p_l52_4223434bf1_20
                value_162 = value_161 + 1.0
                local_t2p_l52_4223434bf1_20 = value_162
            except _Continue:
                continue
            except _Break:
                break
        value_163 = local_t2p_l49_dfa465f779_12
        return value_163
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764(state, local_t2p_l63_db453540ac_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3b57bf5764 = True
    try:
        value_2 = local_t2p_l63_db453540ac_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        local_t2p_l64_adcd6ff785_6 = value_6
        value_8 = local_t2p_l64_adcd6ff785_6
        value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_8, "Document", True, True)
        local_t2p_l65_f9c133897b_9 = value_9
        value_11 = local_t2p_l63_db453540ac_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
        value_14 = not (value_13)
        if value_14:
            value_15 = local_t2p_l63_db453540ac_0
            def value_16():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_812cac8f5d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_16()
                return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_812cac8f5d, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_812cac8f5d), (state, ))
            value_17 = value_16()
            value_18 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6(state, value_15, False, value_17, True)
        else:
            pass
        value_19 = local_t2p_l65_f9c133897b_9
        value_20 = local_t2p_l63_db453540ac_0
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l64_adcd6ff785_6
        value_23 = _Cell(value_22)
        def value_24(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _Cell(value_25)
                value_27 = capture1._value if not capture1._state else capture1.get()
                value_28 = _Cell(value_27)
                return value_24(value_26, value_28)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978), (state, capture0, capture1,))
        value_29 = value_24(value_21, value_23)
        value_30 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_19, "Document.prototype", "visibilityState", "get", value_29, True)
        value_31 = local_t2p_l65_f9c133897b_9
        value_32 = local_t2p_l63_db453540ac_0
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l64_adcd6ff785_6
        value_35 = _Cell(value_34)
        def value_36(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _Cell(value_37)
                value_39 = capture1._value if not capture1._state else capture1.get()
                value_40 = _Cell(value_39)
                return value_36(value_38, value_40)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3), (state, capture0, capture1,))
        value_41 = value_36(value_33, value_35)
        value_42 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_31, "Document.prototype", "hidden", "get", value_41, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_focus_ts_jsBrowserEnableI_c82045e00a(state, local_t2p_l66_5e235f308e_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserEnableI_c82045e00a"
    if not _by_value:
        local_t2p_l66_5e235f308e_0 = local_t2p_l66_5e235f308e_0._value if not local_t2p_l66_5e235f308e_0._state else local_t2p_l66_5e235f308e_0.get()
    try:
        value_2 = local_t2p_l66_5e235f308e_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        local_t2p_l67_c324e1f797_6 = value_6
        value_8 = local_t2p_l66_5e235f308e_0
        value_9 = local_t2p_l66_5e235f308e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l67_c324e1f797_6
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6(state, value_8, False, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
        local_t2p_l69_b7c6e616fa_1 = local_t2p_l69_b7c6e616fa_1._value if not local_t2p_l69_b7c6e616fa_1._state else local_t2p_l69_b7c6e616fa_1.get()
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13 = True
    try:
        value_3 = local_t2p_l68_7c1e8a52bd_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
        value_6 = not (value_5)
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l68_7c1e8a52bd_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
            value_11 = not (value_10)
            value_7 = value_11
        if value_7:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: window event without document focus owner", True)
            return None
        else:
            pass
        value_13 = local_t2p_l68_7c1e8a52bd_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
        value_16 = local_t2p_l69_b7c6e616fa_1
        value_17 = value_15 == value_16
        if value_17:
            return None
        else:
            pass
        value_18 = None
        try:
            value_20 = local_t2p_l68_7c1e8a52bd_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_19 = value_21
        except PortableFault as value_22:
            value_18 = value_22
            value_19 = None
        value_23 = local_t2p_l69_b7c6e616fa_1
        if value_18 is not None:
            raise value_18
        value_19._cell(2).value = value_23
        value_24 = local_t2p_l68_7c1e8a52bd_0
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
        value_27 = local_t2p_l69_b7c6e616fa_1
        if value_27:
            value_28 = "focus"
        else:
            value_28 = "blur"
        value_29 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_26, "FocusEvent", value_28, False, False, True, True, True)
        local_t2p_l70_df915044d4_29 = value_29
        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_32 = local_t2p_l68_7c1e8a52bd_0
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
        value_37 = Type_t2p_rt_browser_focus_ts_FocusData_1183___a9d3ce8203(value_31, value_36)
        local_t2p_l71_410ee583b3_37 = _Cell(value_37)
        value_39 = local_t2p_l71_410ee583b3_37
        value_40 = value_39
        local_t2p_l72_8a8b358134_40 = value_40
        value_42 = local_t2p_l72_8a8b358134_40
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_43], 1)
        local_t2p_l73_0c46b7f83c_44 = _Cell(value_44)
        value_46 = local_t2p_l73_0c46b7f83c_44
        value_47 = value_46
        local_t2p_l74_dfd2936577_47 = value_47
        value_49 = local_t2p_l70_df915044d4_29
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = (value_50._fields[3].get() if value_50._addressed & (1 << 3) else value_50._fields[3])
        value_52 = value_51.tag
        value_53 = value_52 == 7
        if value_53:
            value_54 = local_t2p_l68_7c1e8a52bd_0
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = (value_55._fields[6].get() if value_55._addressed & (1 << 6) else value_55._fields[6])
            value_57 = local_t2p_l70_df915044d4_29
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = (value_58._fields[3].get() if value_58._addressed & (1 << 3) else value_58._fields[3])
            if value_59.tag != 7:
                raise PortableFault(1, None)
            value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
            value_61 = local_t2p_l74_dfd2936577_47
            if not isinstance(value_56, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_56.check(state._heap, value_60, 1, "t2p: invalid weak-table handle")
            value_56.set_entry(value_60, value_61)
        else:
            pass
        value_62 = local_t2p_l69_b7c6e616fa_1
        value_63 = not (value_62)
        value_64 = value_63
        if value_63:
            value_65 = local_t2p_l68_7c1e8a52bd_0
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
            value_68 = value_67 >= 0.0
            value_64 = value_68
        if value_64:
            value_69 = local_t2p_l68_7c1e8a52bd_0
            value_70 = local_t2p_l68_7c1e8a52bd_0
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = (value_71._fields[1].get() if value_71._addressed & (1 << 1) else value_71._fields[1])
            value_73 = -(1.0)
            value_74 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_69, value_72, "blur", value_73, True)
            value_75 = local_t2p_l68_7c1e8a52bd_0
            value_76 = local_t2p_l68_7c1e8a52bd_0
            if value_76 is None:
                raise PortableFault(1, None)
            value_77 = value_76._value if not value_76._state else value_76.get()
            value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
            value_79 = -(1.0)
            value_80 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_75, value_78, "focusout", value_79, True)
        else:
            pass
        value_81 = local_t2p_l68_7c1e8a52bd_0
        if value_81 is None:
            raise PortableFault(1, None)
        value_82 = value_81._value if not value_81._state else value_81.get()
        value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
        if value_83 is None:
            raise PortableFault(1, None)
        value_84 = value_83._value if not value_83._state else value_83.get()
        value_85 = (value_84._fields[6].get() if value_84._addressed & (1 << 6) else value_84._fields[6])
        value_86 = local_t2p_l68_7c1e8a52bd_0
        value_87 = _Cell(value_86)
        value_88 = local_t2p_l70_df915044d4_29
        value_89 = _Cell(value_88)
        def value_90(capture0, capture1):
            def invoke():
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e(state, capture0, capture1)
            def clone():
                value_91 = capture0._value if not capture0._state else capture0.get()
                value_92 = _Cell(value_91)
                value_93 = capture1._value if not capture1._state else capture1.get()
                value_94 = _Cell(value_93)
                return value_90(value_92, value_94)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e), (state, capture0, capture1,))
        value_95 = value_90(value_87, value_89)
        if value_85 is None:
            raise PortableFault(1, None)
        value_96 = value_85.invoke(value_95)
        value_97 = local_t2p_l69_b7c6e616fa_1
        value_98 = value_97
        if value_97:
            value_99 = local_t2p_l68_7c1e8a52bd_0
            if value_99 is None:
                raise PortableFault(1, None)
            value_100 = value_99._value if not value_99._state else value_99.get()
            value_101 = (value_100._fields[1].get() if value_100._addressed & (1 << 1) else value_100._fields[1])
            value_102 = value_101 >= 0.0
            value_98 = value_102
        if value_98:
            value_103 = local_t2p_l68_7c1e8a52bd_0
            value_104 = local_t2p_l68_7c1e8a52bd_0
            if value_104 is None:
                raise PortableFault(1, None)
            value_105 = value_104._value if not value_104._state else value_104.get()
            value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
            value_107 = -(1.0)
            value_108 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_103, value_106, "focus", value_107, True)
            value_109 = local_t2p_l68_7c1e8a52bd_0
            value_110 = local_t2p_l68_7c1e8a52bd_0
            if value_110 is None:
                raise PortableFault(1, None)
            value_111 = value_110._value if not value_110._state else value_110.get()
            value_112 = (value_111._fields[1].get() if value_111._addressed & (1 << 1) else value_111._fields[1])
            value_113 = -(1.0)
            value_114 = fn_t2p_rt_browser_focus_ts_event_2669____fb9bdad918(state, value_109, value_112, "focusin", value_113, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af = False
def fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af(state, local_t2p_l75_8904cfc5f1_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af"
    if not _by_value:
        local_t2p_l75_8904cfc5f1_0 = local_t2p_l75_8904cfc5f1_0._value if not local_t2p_l75_8904cfc5f1_0._state else local_t2p_l75_8904cfc5f1_0.get()
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af = True
    try:
        value_2 = local_t2p_l75_8904cfc5f1_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        local_t2p_l76_7abea40ec6_6 = value_6
        value_8 = local_t2p_l75_8904cfc5f1_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
        value_11 = not (value_10)
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l76_7abea40ec6_6
            value_14 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserTake_d682e2d5a5(state, value_13, True)
            value_15 = not (value_14)
            value_12 = value_15
        if value_12:
            return False
        else:
            pass
        value_16 = local_t2p_l75_8904cfc5f1_0
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
        value_19 = local_t2p_l76_7abea40ec6_6
        value_20 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_19, 0.0, True)
        value_21 = local_t2p_l75_8904cfc5f1_0
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
        value_24 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_23, "Event", "selectionchange", False, False, False, True, True)
        value_25 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_18, value_20, value_24, True)
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db = False
def fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l81_ac80d6242e_4, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
        local_t2p_l78_74f2c69a00_1 = local_t2p_l78_74f2c69a00_1._value if not local_t2p_l78_74f2c69a00_1._state else local_t2p_l78_74f2c69a00_1.get()
        local_t2p_l79_e582939d8a_2 = local_t2p_l79_e582939d8a_2._value if not local_t2p_l79_e582939d8a_2._state else local_t2p_l79_e582939d8a_2.get()
        local_t2p_l80_57d75c6e32_3 = local_t2p_l80_57d75c6e32_3._value if not local_t2p_l80_57d75c6e32_3._state else local_t2p_l80_57d75c6e32_3.get()
        local_t2p_l81_ac80d6242e_4 = local_t2p_l81_ac80d6242e_4._value if not local_t2p_l81_ac80d6242e_4._state else local_t2p_l81_ac80d6242e_4.get()
    global _linked_fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_c5fed1039dd5, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db = True
    try:
        value_6 = local_t2p_l77_93acd82ba8_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
        local_t2p_l82_620cd159b2_10 = value_10
        value_12 = local_t2p_l77_93acd82ba8_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
        value_15 = local_t2p_l81_ac80d6242e_4
        if value_15:
            value_16 = "beforeinput"
        else:
            value_16 = "input"
        value_17 = local_t2p_l81_ac80d6242e_4
        value_18 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_14, "InputEvent", value_16, True, value_17, True, True, True)
        local_t2p_l83_8862fa430a_18 = value_18
        value_20 = local_t2p_l81_ac80d6242e_4
        if value_20:
            value_22 = local_t2p_l82_620cd159b2_10
            value_23 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserStat_b382cbd6eb(state, value_22, True)
            value_21 = value_23
        else:
            value_24 = _Vector([], 0)
            local_t2p_l84_b80febd6a6_24 = _Cell(value_24)
            value_26 = local_t2p_l84_b80febd6a6_24
            value_27 = value_26
            value_21 = value_27
        local_t2p_l85_d19e62c43f_27 = value_21
        value_29 = local_t2p_l85_d19e62c43f_27
        value_30 = local_t2p_l79_e582939d8a_2
        value_31 = value_30 == "insertText"
        if value_31:
            value_33 = local_t2p_l80_57d75c6e32_3
            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_33, True)
            value_32 = value_34
        else:
            value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            value_32 = value_35
        value_36 = local_t2p_l79_e582939d8a_2
        value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_38 = Type_t2p_rt_browser_focus_ts_EditorDetails_90_f02112c59e(value_29, "InputEvent", value_32, False, value_36, value_37, 0.0)
        local_t2p_l86_e42fdd540d_38 = _Cell(value_38)
        value_40 = local_t2p_l86_e42fdd540d_38
        value_41 = value_40
        local_t2p_l87_b8501ed3b0_41 = value_41
        value_43 = local_t2p_l83_8862fa430a_18
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = (value_44._fields[3].get() if value_44._addressed & (1 << 3) else value_44._fields[3])
        value_46 = value_45.tag
        value_47 = value_46 == 7
        if value_47:
            value_48 = local_t2p_l77_93acd82ba8_0
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[7].get() if value_49._addressed & (1 << 7) else value_49._fields[7])
            value_51 = local_t2p_l83_8862fa430a_18
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_53 = (value_52._fields[3].get() if value_52._addressed & (1 << 3) else value_52._fields[3])
            if value_53.tag != 7:
                raise PortableFault(1, None)
            value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
            value_55 = local_t2p_l87_b8501ed3b0_41
            value_56 = _Cell(value_55)
            value_57 = _Vector([value_56], 1)
            local_t2p_l88_53a4f681e3_57 = _Cell(value_57)
            value_59 = local_t2p_l88_53a4f681e3_57
            value_60 = value_59
            if not isinstance(value_50, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_50.check(state._heap, value_54, 1, "t2p: invalid weak-table handle")
            value_50.set_entry(value_54, value_60)
        else:
            pass
        value_61 = local_t2p_l77_93acd82ba8_0
        if value_61 is None:
            raise PortableFault(1, None)
        value_62 = value_61._value if not value_61._state else value_61.get()
        value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
        value_64 = local_t2p_l82_620cd159b2_10
        value_65 = local_t2p_l78_74f2c69a00_1
        value_66 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_64, value_65, True)
        value_67 = local_t2p_l83_8862fa430a_18
        value_68 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_63, value_66, value_67, True)
        value_69 = local_t2p_l83_8862fa430a_18
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = (value_70._fields[14].get() if value_70._addressed & (1 << 14) else value_70._fields[14])
        value_72 = not (value_71)
        return value_72
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e = False
def fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, local_t2p_l91_73f9084c56_2, local_t2p_l92_887e886a3b_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e"
    if not _by_value:
        local_t2p_l89_8ab40717a2_0 = local_t2p_l89_8ab40717a2_0._value if not local_t2p_l89_8ab40717a2_0._state else local_t2p_l89_8ab40717a2_0.get()
        local_t2p_l90_7eadb0def4_1 = local_t2p_l90_7eadb0def4_1._value if not local_t2p_l90_7eadb0def4_1._state else local_t2p_l90_7eadb0def4_1.get()
        local_t2p_l91_73f9084c56_2 = local_t2p_l91_73f9084c56_2._value if not local_t2p_l91_73f9084c56_2._state else local_t2p_l91_73f9084c56_2.get()
        local_t2p_l92_887e886a3b_3 = local_t2p_l92_887e886a3b_3._value if not local_t2p_l92_887e886a3b_3._state else local_t2p_l92_887e886a3b_3.get()
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e:
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e = True
    try:
        value_5 = local_t2p_l89_8ab40717a2_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        local_t2p_l93_bae8f70828_9 = value_9
        value_11 = local_t2p_l89_8ab40717a2_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
        value_14 = not (value_13)
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l89_8ab40717a2_0
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
            value_19 = not (value_18)
            value_15 = value_19
        value_20 = value_15
        if not value_15:
            value_21 = local_t2p_l89_8ab40717a2_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
            value_24 = local_t2p_l90_7eadb0def4_1
            value_25 = value_23 != value_24
            value_20 = value_25
        value_26 = value_20
        if not value_20:
            value_27 = local_t2p_l89_8ab40717a2_0
            value_28 = local_t2p_l90_7eadb0def4_1
            value_29 = _Cell(value_28)
            value_30 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_27, value_29, True)
            value_31 = not (value_30)
            value_26 = value_31
        value_32 = value_26
        if not value_26:
            value_33 = local_t2p_l93_bae8f70828_9
            value_34 = local_t2p_l90_7eadb0def4_1
            value_35 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, value_33, value_34, True)
            value_36 = not (value_35)
            value_32 = value_36
        if value_32:
            return False
        else:
            pass
        value_37 = local_t2p_l93_bae8f70828_9
        value_38 = local_t2p_l90_7eadb0def4_1
        value_39 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEnsu_cc9314c58d(state, value_37, value_38, True)
        value_40 = local_t2p_l89_8ab40717a2_0
        value_41 = local_t2p_l90_7eadb0def4_1
        value_42 = local_t2p_l91_73f9084c56_2
        value_43 = local_t2p_l92_887e886a3b_3
        value_44 = fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db(state, value_40, value_41, value_42, value_43, True, True)
        value_45 = not (value_44)
        if value_45:
            return True
        else:
            pass
        value_46 = local_t2p_l89_8ab40717a2_0
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
        value_49 = local_t2p_l90_7eadb0def4_1
        value_50 = value_48 != value_49
        value_51 = value_50
        if not value_50:
            value_52 = local_t2p_l89_8ab40717a2_0
            value_53 = local_t2p_l90_7eadb0def4_1
            value_54 = _Cell(value_53)
            value_55 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_52, value_54, True)
            value_56 = not (value_55)
            value_51 = value_56
        if value_51:
            return False
        else:
            pass
        value_57 = local_t2p_l93_bae8f70828_9
        value_58 = local_t2p_l90_7eadb0def4_1
        value_59 = local_t2p_l91_73f9084c56_2
        value_60 = local_t2p_l92_887e886a3b_3
        value_61 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c(state, value_57, value_58, value_59, value_60, True)
        if value_61:
            value_62 = local_t2p_l89_8ab40717a2_0
            value_63 = local_t2p_l90_7eadb0def4_1
            value_64 = local_t2p_l91_73f9084c56_2
            value_65 = local_t2p_l92_887e886a3b_3
            value_66 = fn_t2p_rt_browser_focus_ts_deliverEdit_1691_581dbb61db(state, value_62, value_63, value_64, value_65, False, True)
        else:
            pass
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_focus_ts_actionDetails_18_ac82f2157b(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_actionDetails_18_ac82f2157b"
    if not _by_value:
        local_t2p_l94_457d2acd90_0 = local_t2p_l94_457d2acd90_0._value if not local_t2p_l94_457d2acd90_0._state else local_t2p_l94_457d2acd90_0.get()
        local_t2p_l95_83189293b8_1 = local_t2p_l95_83189293b8_1._value if not local_t2p_l95_83189293b8_1._state else local_t2p_l95_83189293b8_1.get()
    try:
        value_3 = _Vector([], 0)
        local_t2p_l96_15cb31a92e_3 = _Cell(value_3)
        value_5 = local_t2p_l96_15cb31a92e_3
        value_6 = value_5
        local_t2p_l97_710aa6b62f_6 = value_6
        value_8 = local_t2p_l95_83189293b8_1
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_12 = local_t2p_l94_457d2acd90_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
            value_15 = local_t2p_l95_83189293b8_1
            if value_15.tag != 7:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
            value_17 = local_t2p_l97_710aa6b62f_6
            if not isinstance(value_14, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_14.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
            value_18 = value_14.entries.get(id(value_16))
            if value_18 is None:
                value_19 = value_17
            else:
                value_19 = value_18[1]
            value_20 = value_19
            value_11 = value_20
        else:
            value_21 = local_t2p_l97_710aa6b62f_6
            value_11 = value_21
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_focus_ts_modifier_18430___a42ecf150b(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_modifier_18430___a42ecf150b"
    if not _by_value:
        local_t2p_l98_fb80d8a83a_0 = local_t2p_l98_fb80d8a83a_0._value if not local_t2p_l98_fb80d8a83a_0._state else local_t2p_l98_fb80d8a83a_0.get()
        local_t2p_l99_92f082e013_1 = local_t2p_l99_92f082e013_1._value if not local_t2p_l99_92f082e013_1._state else local_t2p_l99_92f082e013_1.get()
    try:
        value_3 = local_t2p_l99_92f082e013_1
        value_4 = value_3 == "shiftKey"
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l99_92f082e013_1
            value_7 = value_6 == "Shift"
            value_5 = value_7
        if value_5:
            value_8 = 1.0
        else:
            value_9 = local_t2p_l99_92f082e013_1
            value_10 = value_9 == "ctrlKey"
            value_11 = value_10
            if not value_10:
                value_12 = local_t2p_l99_92f082e013_1
                value_13 = value_12 == "Control"
                value_11 = value_13
            if value_11:
                value_14 = 2.0
            else:
                value_15 = local_t2p_l99_92f082e013_1
                value_16 = value_15 == "altKey"
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l99_92f082e013_1
                    value_19 = value_18 == "Alt"
                    value_17 = value_19
                if value_17:
                    value_20 = 4.0
                else:
                    value_21 = local_t2p_l99_92f082e013_1
                    value_22 = value_21 == "metaKey"
                    value_23 = value_22
                    if not value_22:
                        value_24 = local_t2p_l99_92f082e013_1
                        value_25 = value_24 == "Meta"
                        value_23 = value_25
                    if value_23:
                        value_26 = 8.0
                    else:
                        value_26 = 0.0
                    value_20 = value_26
                value_14 = value_20
            value_8 = value_14
        local_t2p_l100_b145b592de_26 = value_8
        value_28 = local_t2p_l100_b145b592de_26
        value_29 = value_28 != 0.0
        value_30 = value_29
        if value_29:
            value_31 = local_t2p_l98_fb80d8a83a_0
            value_32 = local_t2p_l100_b145b592de_26
            value_33 = 2.0 * value_32
            if value_33 == 0.0:
                value_34 = float('nan')
            else:
                try:
                    value_34 = math.fmod(value_31, value_33)
                except ValueError:
                    value_34 = float('nan')
            value_35 = local_t2p_l100_b145b592de_26
            value_36 = value_34 >= value_35
            value_30 = value_36
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020 = False
def fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020(state, local_t2p_l101_11840e347f_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
    global _linked_fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_actionEvents_186_c512f16020 = True
    try:
        value_2 = local_t2p_l101_11840e347f_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        local_t2p_l102_cfdbf1cea5_6 = value_6
        value_8 = local_t2p_l102_cfdbf1cea5_6
        value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_8, "UIEvent", True, True)
        value_10 = local_t2p_l101_11840e347f_0
        value_11 = _Cell(value_10)
        def value_12(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                return value_12(value_14)
            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4), (state, capture0,))
        value_15 = value_12(value_11)
        value_16 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_9, "UIEvent.prototype", "which", "get", value_15, True)
        value_17 = _Cell("MouseEvent")
        value_18 = _Cell("PointerEvent")
        value_19 = _Cell("KeyboardEvent")
        value_20 = _Vector([value_17, value_18, value_19], 3)
        local_t2p_l103_c6600a5705_20 = _Cell(value_20)
        value_22 = local_t2p_l103_c6600a5705_20
        value_23 = value_22
        local_t2p_l104_7e36effbcb_23 = value_23
        local_t2p_l105_94afa48e74_24 = 0.0
        while True:
            value_26 = local_t2p_l105_94afa48e74_24
            value_27 = local_t2p_l104_7e36effbcb_23
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = len(value_28.cells)
            value_30 = int(value_29) & ((1 << 64) - 1)
            value_31 = float(value_30)
            value_32 = value_26 < value_31
            value_33 = value_32
            if not value_33:
                break
            try:
                value_34 = local_t2p_l104_7e36effbcb_23
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = local_t2p_l105_94afa48e74_24
                value_37 = value_36
                if math.isnan(value_37):
                    value_37 = 0
                elif math.isinf(value_37):
                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                else:
                    value_37 = int(value_37)
                value_38 = int(value_37) & ((1 << 64) - 1)
                if value_38 < 0 or value_38 >= len(value_35.cells):
                    raise PortableFault(1, None)
                value_39 = value_35.cells[value_38]
                value_39 = value_39._value if not value_39._state else value_39.get()
                local_t2p_l106_ce297db04e_39 = value_39
                value_41 = local_t2p_l102_cfdbf1cea5_6
                value_42 = local_t2p_l106_ce297db04e_39
                value_43 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_41, value_42, True, True)
                local_t2p_l107_4e12ac27c8_43 = value_43
                value_45 = local_t2p_l106_ce297db04e_39
                value_46 = value_45 == "MouseEvent"
                if value_46:
                    value_48 = [_Cell(item) for item in ("screenX", "screenY", "clientX", "clientY", "pageX", "pageY", "x", "y", "offsetX", "offsetY", "movementX", "movementY", "ctrlKey", "altKey", "shiftKey", "metaKey", "button", "buttons", "relatedTarget", "getModifierState",)]
                    value_49 = _Vector(value_48, 20)
                    local_t2p_l108_d9cd7b3475_49 = _Cell(value_49)
                    value_51 = local_t2p_l108_d9cd7b3475_49
                    value_52 = value_51
                    value_47 = value_52
                else:
                    value_53 = local_t2p_l106_ce297db04e_39
                    value_54 = value_53 == "PointerEvent"
                    if value_54:
                        value_56 = [_Cell(item) for item in ("pointerId", "width", "height", "pressure", "tiltX", "tiltY", "twist", "tangentialPressure", "pointerType", "isPrimary",)]
                        value_57 = _Vector(value_56, 10)
                        local_t2p_l109_9cb708f1bd_57 = _Cell(value_57)
                        value_59 = local_t2p_l109_9cb708f1bd_57
                        value_60 = value_59
                        value_55 = value_60
                    else:
                        value_61 = [_Cell(item) for item in ("key", "code", "location", "ctrlKey", "altKey", "shiftKey", "metaKey", "repeat", "isComposing", "charCode", "keyCode", "getModifierState",)]
                        value_62 = _Vector(value_61, 12)
                        local_t2p_l110_ea352cdc7a_62 = _Cell(value_62)
                        value_64 = local_t2p_l110_ea352cdc7a_62
                        value_65 = value_64
                        value_55 = value_65
                    value_47 = value_55
                local_t2p_l111_90fcc95819_65 = value_47
                local_t2p_l112_d2555c70f0_66 = 0.0
                while True:
                    value_68 = local_t2p_l112_d2555c70f0_66
                    value_69 = local_t2p_l111_90fcc95819_65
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
                        value_76 = local_t2p_l111_90fcc95819_65
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76._value if not value_76._state else value_76.get()
                        value_78 = local_t2p_l112_d2555c70f0_66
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
                        local_t2p_l113_2af19f2002_81 = value_81
                        value_83 = local_t2p_l107_4e12ac27c8_43
                        value_84 = local_t2p_l106_ce297db04e_39
                        value_85 = value_84 + ".prototype"
                        value_86 = local_t2p_l113_2af19f2002_81
                        value_87 = local_t2p_l113_2af19f2002_81
                        value_88 = value_87 == "getModifierState"
                        if value_88:
                            value_89 = "value"
                        else:
                            value_89 = "get"
                        value_90 = local_t2p_l101_11840e347f_0
                        value_91 = _Cell(value_90)
                        value_92 = local_t2p_l106_ce297db04e_39
                        value_93 = _Cell(value_92)
                        value_94 = local_t2p_l113_2af19f2002_81
                        value_95 = _Cell(value_94)
                        def value_96(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_97 = capture0._value if not capture0._state else capture0.get()
                                value_98 = _Cell(value_97)
                                value_99 = capture1._value if not capture1._state else capture1.get()
                                value_100 = _Cell(value_99)
                                value_101 = capture2._value if not capture2._state else capture2.get()
                                value_102 = _Cell(value_101)
                                return value_96(value_98, value_100, value_102)
                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d), (state, capture0, capture1, capture2,))
                        value_103 = value_96(value_91, value_93, value_95)
                        value_104 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_83, value_85, value_86, value_89, value_103, True)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_105 = local_t2p_l112_d2555c70f0_66
                        value_106 = value_105 + 1.0
                        local_t2p_l112_d2555c70f0_66 = value_106
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_107 = local_t2p_l105_94afa48e74_24
                value_108 = value_107 + 1.0
                local_t2p_l105_94afa48e74_24 = value_108
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58 = False
def fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58"
    if not _by_value:
        local_t2p_l114_c1b047f1d0_0 = local_t2p_l114_c1b047f1d0_0._value if not local_t2p_l114_c1b047f1d0_0._state else local_t2p_l114_c1b047f1d0_0.get()
        local_t2p_l115_7d3eede67d_1 = local_t2p_l115_7d3eede67d_1._value if not local_t2p_l115_7d3eede67d_1._state else local_t2p_l115_7d3eede67d_1.get()
        local_t2p_l116_1b5eaeac14_2 = local_t2p_l116_1b5eaeac14_2._value if not local_t2p_l116_1b5eaeac14_2._state else local_t2p_l116_1b5eaeac14_2.get()
    global _linked_fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58 = True
    try:
        value_4 = local_t2p_l114_c1b047f1d0_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        value_7 = local_t2p_l116_1b5eaeac14_2
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l116_1b5eaeac14_2
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
        value_13 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_6, value_9, value_12, True, True, True, True, True)
        local_t2p_l117_eddef7ff3e_13 = value_13
        value_15 = local_t2p_l117_eddef7ff3e_13
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
        value_18 = value_17.tag
        value_19 = value_18 == 7
        if value_19:
            value_20 = local_t2p_l114_c1b047f1d0_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[8].get() if value_21._addressed & (1 << 8) else value_21._fields[8])
            value_23 = local_t2p_l117_eddef7ff3e_13
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
            if value_25.tag != 7:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            value_27 = local_t2p_l116_1b5eaeac14_2
            value_28 = _Cell(value_27)
            value_29 = _Vector([value_28], 1)
            local_t2p_l118_0f6ac37989_29 = _Cell(value_29)
            value_31 = local_t2p_l118_0f6ac37989_29
            value_32 = value_31
            if not isinstance(value_22, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_22.check(state._heap, value_26, 1, "t2p: invalid weak-table handle")
            value_22.set_entry(value_26, value_32)
        else:
            pass
        value_33 = local_t2p_l114_c1b047f1d0_0
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
        value_36 = local_t2p_l114_c1b047f1d0_0
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
        value_41 = local_t2p_l115_7d3eede67d_1
        value_42 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_40, value_41, True)
        value_43 = local_t2p_l117_eddef7ff3e_13
        value_44 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_35, value_42, value_43, True)
        value_45 = local_t2p_l116_1b5eaeac14_2
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
        value_48 = value_47 == "click"
        value_49 = value_48
        if value_48:
            value_50 = local_t2p_l114_c1b047f1d0_0
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
            value_57 = local_t2p_l115_7d3eede67d_1
            value_58 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_56, value_57, True)
            if value_58 is None:
                raise PortableFault(1, None)
            value_59 = value_58._value if not value_58._state else value_58.get()
            value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
            value_61 = value_60 == "button"
            value_49 = value_61
        if value_49:
            value_62 = local_t2p_l114_c1b047f1d0_0
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
            value_65 = local_t2p_l115_7d3eede67d_1
            value_66 = local_t2p_l117_eddef7ff3e_13
            value_67 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38(state, value_64, value_65, value_66, True)
        else:
            pass
        value_68 = local_t2p_l117_eddef7ff3e_13
        if value_68 is None:
            raise PortableFault(1, None)
        value_69 = value_68._value if not value_68._state else value_68.get()
        value_70 = (value_69._fields[14].get() if value_69._addressed & (1 << 14) else value_69._fields[14])
        value_71 = not (value_70)
        return value_71
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022 = False
def fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022"
    if not _by_value:
        local_t2p_l119_ee62bc8e3f_0 = local_t2p_l119_ee62bc8e3f_0._value if not local_t2p_l119_ee62bc8e3f_0._state else local_t2p_l119_ee62bc8e3f_0.get()
        local_t2p_l120_83e9545801_1 = local_t2p_l120_83e9545801_1._value if not local_t2p_l120_83e9545801_1._state else local_t2p_l120_83e9545801_1.get()
        local_t2p_l121_e79894b9e9_2 = local_t2p_l121_e79894b9e9_2._value if not local_t2p_l121_e79894b9e9_2._state else local_t2p_l121_e79894b9e9_2.get()
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022 = True
    try:
        value_4 = local_t2p_l119_ee62bc8e3f_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        local_t2p_l122_6062ad4e09_8 = value_8
        value_10 = local_t2p_l119_ee62bc8e3f_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
        value_13 = not (value_12)
        value_14 = value_13
        if not value_13:
            value_15 = local_t2p_l119_ee62bc8e3f_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
            value_18 = not (value_17)
            value_14 = value_18
        value_19 = value_14
        if not value_14:
            value_20 = local_t2p_l119_ee62bc8e3f_0
            value_21 = local_t2p_l120_83e9545801_1
            value_22 = _Cell(value_21)
            value_23 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_20, value_22, True)
            value_24 = not (value_23)
            value_19 = value_24
        value_25 = value_19
        if not value_19:
            value_26 = local_t2p_l121_e79894b9e9_2
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = len(value_27.cells)
            value_29 = int(value_28) & ((1 << 64) - 1)
            value_30 = float(value_29)
            value_31 = value_30 != 7.0
            value_25 = value_31
        if value_25:
            return False
        else:
            pass
        value_32 = local_t2p_l122_6062ad4e09_8
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
        value_35 = local_t2p_l120_83e9545801_1
        value_36 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomControlState_121dcbaa98(state, value_34, value_35, True)
        value_37 = value_36 == 1.0
        if value_37:
            return False
        else:
            pass
        value_38 = [_Cell(item) for item in ("pointerdown", "mousedown", "pointerup", "mouseup", "click",)]
        value_39 = _Vector(value_38, 5)
        local_t2p_l123_b768544202_39 = _Cell(value_39)
        value_41 = local_t2p_l123_b768544202_39
        value_42 = value_41
        local_t2p_l124_90f030d837_42 = value_42
        local_t2p_l125_dfc203f750_43 = True
        local_t2p_l126_a538c967b7_44 = 0.0
        while True:
            value_46 = local_t2p_l126_a538c967b7_44
            value_47 = local_t2p_l124_90f030d837_42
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
                value_54 = local_t2p_l124_90f030d837_42
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = local_t2p_l126_a538c967b7_44
                value_57 = value_56
                if math.isnan(value_57):
                    value_57 = 0
                elif math.isinf(value_57):
                    value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                else:
                    value_57 = int(value_57)
                value_58 = int(value_57) & ((1 << 64) - 1)
                if value_58 < 0 or value_58 >= len(value_55.cells):
                    raise PortableFault(1, None)
                value_59 = value_55.cells[value_58]
                value_59 = value_59._value if not value_59._state else value_59.get()
                local_t2p_l127_ca7e0756c7_59 = value_59
                value_61 = local_t2p_l126_a538c967b7_44
                value_62 = value_61 == 0.0
                value_63 = value_62
                if not value_62:
                    value_64 = local_t2p_l126_a538c967b7_44
                    value_65 = value_64 == 2.0
                    value_63 = value_65
                value_66 = value_63
                if not value_63:
                    value_67 = local_t2p_l126_a538c967b7_44
                    value_68 = value_67 == 4.0
                    value_66 = value_68
                local_t2p_l128_3a025aedb1_68 = value_66
                value_70 = local_t2p_l125_dfc203f750_43
                value_71 = not (value_70)
                value_72 = value_71
                if value_71:
                    value_73 = local_t2p_l128_3a025aedb1_68
                    value_74 = not (value_73)
                    value_72 = value_74
                if value_72:
                    raise _Continue()
                else:
                    pass
                value_75 = local_t2p_l119_ee62bc8e3f_0
                value_76 = local_t2p_l120_83e9545801_1
                value_77 = _Cell(value_76)
                value_78 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_75, value_77, True)
                value_79 = not (value_78)
                if value_79:
                    raise _Break()
                else:
                    pass
                value_80 = local_t2p_l127_ca7e0756c7_59
                value_81 = local_t2p_l128_3a025aedb1_68
                if value_81:
                    value_82 = "PointerEvent"
                else:
                    value_82 = "MouseEvent"
                value_83 = local_t2p_l121_e79894b9e9_2
                value_84 = local_t2p_l121_e79894b9e9_2
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84._value if not value_84._state else value_84.get()
                value_86 = 6.0
                if math.isnan(value_86):
                    value_86 = 0
                elif math.isinf(value_86):
                    value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                else:
                    value_86 = int(value_86)
                value_87 = int(value_86) & ((1 << 64) - 1)
                if value_87 < 0 or value_87 >= len(value_85.cells):
                    raise PortableFault(1, None)
                value_88 = value_85.cells[value_87]
                value_88 = value_88._value if not value_88._state else value_88.get()
                value_89 = local_t2p_l126_a538c967b7_44
                value_90 = value_89 == 0.0
                value_91 = value_90
                if not value_90:
                    value_92 = local_t2p_l126_a538c967b7_44
                    value_93 = value_92 == 2.0
                    value_91 = value_93
                if value_91:
                    value_94 = 0.0
                else:
                    value_94 = 1.0
                value_95 = Type_t2p_rt_browser_focus_ts_ActionDetails_18_632275de63(value_82, value_80, value_94, "", 1.0, value_83, value_88)
                local_t2p_l129_56603719a4_95 = _Cell(value_95)
                value_97 = local_t2p_l129_56603719a4_95
                value_98 = value_97
                local_t2p_l130_57da4bd172_98 = value_98
                value_100 = local_t2p_l119_ee62bc8e3f_0
                value_101 = local_t2p_l120_83e9545801_1
                value_102 = local_t2p_l130_57da4bd172_98
                value_103 = fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58(state, value_100, value_101, value_102, True)
                local_t2p_l131_8161343142_103 = value_103
                value_105 = local_t2p_l127_ca7e0756c7_59
                value_106 = value_105 == "pointerdown"
                if value_106:
                    value_107 = local_t2p_l131_8161343142_103
                    local_t2p_l125_dfc203f750_43 = value_107
                else:
                    pass
                value_108 = local_t2p_l127_ca7e0756c7_59
                value_109 = value_108 == "mousedown"
                value_110 = value_109
                if value_109:
                    value_111 = local_t2p_l131_8161343142_103
                    value_110 = value_111
                value_112 = value_110
                if value_110:
                    value_113 = local_t2p_l119_ee62bc8e3f_0
                    value_114 = local_t2p_l120_83e9545801_1
                    value_115 = _Cell(value_114)
                    value_116 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_113, value_115, True)
                    value_112 = value_116
                value_117 = value_112
                if value_112:
                    value_118 = local_t2p_l119_ee62bc8e3f_0
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118._value if not value_118._state else value_118.get()
                    value_120 = (value_119._fields[9].get() if value_119._addressed & (1 << 9) else value_119._fields[9])
                    value_121 = local_t2p_l120_83e9545801_1
                    value_122 = -(1.0)
                    if value_120 is None:
                        raise PortableFault(1, None)
                    value_123 = value_120.invoke(value_121, False, False, value_122)
                    value_117 = value_123
                if value_117:
                    value_124 = local_t2p_l119_ee62bc8e3f_0
                    value_125 = local_t2p_l120_83e9545801_1
                    value_126 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_124, value_125, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_127 = local_t2p_l126_a538c967b7_44
                value_128 = value_127 + 1.0
                local_t2p_l126_a538c967b7_44 = value_128
            except _Continue:
                continue
            except _Break:
                break
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff = False
def fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l133_93c8fd8dd5_1 = local_t2p_l133_93c8fd8dd5_1._value if not local_t2p_l133_93c8fd8dd5_1._state else local_t2p_l133_93c8fd8dd5_1.get()
        local_t2p_l134_a802cd0be7_2 = local_t2p_l134_a802cd0be7_2._value if not local_t2p_l134_a802cd0be7_2._state else local_t2p_l134_a802cd0be7_2.get()
        local_t2p_l135_096085a258_3 = local_t2p_l135_096085a258_3._value if not local_t2p_l135_096085a258_3._state else local_t2p_l135_096085a258_3.get()
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff:
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff = True
    try:
        value_5 = local_t2p_l132_5f21fb8a24_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        local_t2p_l136_ae846fa7aa_9 = value_9
        value_11 = local_t2p_l132_5f21fb8a24_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
        value_14 = not (value_13)
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l132_5f21fb8a24_0
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
            value_19 = not (value_18)
            value_15 = value_19
        value_20 = value_15
        if not value_15:
            value_21 = local_t2p_l132_5f21fb8a24_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
            value_24 = local_t2p_l133_93c8fd8dd5_1
            value_25 = value_23 != value_24
            value_20 = value_25
        value_26 = value_20
        if not value_20:
            value_27 = local_t2p_l132_5f21fb8a24_0
            value_28 = local_t2p_l133_93c8fd8dd5_1
            value_29 = _Cell(value_28)
            value_30 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_27, value_29, True)
            value_31 = not (value_30)
            value_26 = value_31
        if value_26:
            return False
        else:
            pass
        value_32 = local_t2p_l134_a802cd0be7_2
        if value_32:
            value_33 = "Backspace"
        else:
            value_33 = "Enter"
        local_t2p_l137_81d478ef98_33 = value_33
        value_35 = local_t2p_l134_a802cd0be7_2
        if value_35:
            value_36 = 8.0
        else:
            value_36 = 13.0
        local_t2p_l138_ca7e7b6362_36 = value_36
        value_38 = local_t2p_l135_096085a258_3
        if value_38:
            value_39 = 1.0
        else:
            value_39 = 0.0
        local_t2p_l139_5521bc3a57_39 = value_39
        value_41 = local_t2p_l137_81d478ef98_33
        value_42 = local_t2p_l138_ca7e7b6362_36
        value_43 = local_t2p_l139_5521bc3a57_39
        value_44 = _Vector([], 0)
        local_t2p_l140_e536a2cffc_44 = _Cell(value_44)
        value_46 = local_t2p_l140_e536a2cffc_44
        value_47 = value_46
        value_48 = Type_t2p_rt_browser_focus_ts_ActionDetails_18_632275de63("KeyboardEvent", "keydown", 0.0, value_41, value_42, value_47, value_43)
        local_t2p_l141_870182163f_48 = _Cell(value_48)
        value_50 = local_t2p_l141_870182163f_48
        value_51 = value_50
        local_t2p_l142_7614050236_51 = value_51
        value_53 = local_t2p_l132_5f21fb8a24_0
        value_54 = local_t2p_l133_93c8fd8dd5_1
        value_55 = local_t2p_l142_7614050236_51
        value_56 = fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58(state, value_53, value_54, value_55, True)
        value_57 = value_56
        if value_56:
            value_58 = local_t2p_l136_ae846fa7aa_9
            value_59 = local_t2p_l133_93c8fd8dd5_1
            value_60 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, value_58, value_59, True)
            value_57 = value_60
        if value_57:
            value_61 = local_t2p_l134_a802cd0be7_2
            if value_61:
                value_62 = "deleteContentBackward"
            else:
                value_63 = local_t2p_l135_096085a258_3
                if value_63:
                    value_64 = "insertLineBreak"
                else:
                    value_64 = "insertParagraph"
                value_62 = value_64
            local_t2p_l143_6d81c35155_64 = value_62
            value_66 = local_t2p_l132_5f21fb8a24_0
            value_67 = local_t2p_l133_93c8fd8dd5_1
            value_68 = local_t2p_l143_6d81c35155_64
            value_69 = fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e(state, value_66, value_67, value_68, "", True)
        else:
            pass
        value_70 = local_t2p_l132_5f21fb8a24_0
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = (value_71._fields[1].get() if value_71._addressed & (1 << 1) else value_71._fields[1])
        value_73 = local_t2p_l133_93c8fd8dd5_1
        value_74 = value_72 == value_73
        value_75 = value_74
        if value_74:
            value_76 = local_t2p_l132_5f21fb8a24_0
            value_77 = local_t2p_l133_93c8fd8dd5_1
            value_78 = _Cell(value_77)
            value_79 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_76, value_78, True)
            value_75 = value_79
        if value_75:
            value_80 = local_t2p_l137_81d478ef98_33
            value_81 = local_t2p_l138_ca7e7b6362_36
            value_82 = local_t2p_l139_5521bc3a57_39
            value_83 = _Vector([], 0)
            local_t2p_l144_afba9a0f90_83 = _Cell(value_83)
            value_85 = local_t2p_l144_afba9a0f90_83
            value_86 = value_85
            value_87 = Type_t2p_rt_browser_focus_ts_ActionDetails_18_632275de63("KeyboardEvent", "keyup", 0.0, value_80, value_81, value_86, value_82)
            local_t2p_l145_0cd52f4c23_87 = _Cell(value_87)
            value_89 = local_t2p_l145_0cd52f4c23_87
            value_90 = value_89
            local_t2p_l146_e0c98ecf34_90 = value_90
            value_92 = local_t2p_l132_5f21fb8a24_0
            value_93 = local_t2p_l133_93c8fd8dd5_1
            value_94 = local_t2p_l146_e0c98ecf34_90
            value_95 = fn_t2p_rt_browser_focus_ts_dispatchAction_2_8c97729a58(state, value_92, value_93, value_94, True)
        else:
            pass
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e(state, local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_52_dd8a063f0e = True
    try:
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: element focus requires native focusability and window ownership", True)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7(state, local_t2p_l151_9fc4f6207a_0, local_t2p_l152_3241db987f_1, local_t2p_l153_32630c5be0_2, local_t2p_l154_d6377fcd0c_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7"
    if not _by_value:
        local_t2p_l151_9fc4f6207a_0 = local_t2p_l151_9fc4f6207a_0._value if not local_t2p_l151_9fc4f6207a_0._state else local_t2p_l151_9fc4f6207a_0.get()
        local_t2p_l152_3241db987f_1 = local_t2p_l152_3241db987f_1._value if not local_t2p_l152_3241db987f_1._state else local_t2p_l152_3241db987f_1.get()
        local_t2p_l153_32630c5be0_2 = local_t2p_l153_32630c5be0_2._value if not local_t2p_l153_32630c5be0_2._state else local_t2p_l153_32630c5be0_2.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_55_83630e5be7 = True
    try:
        value_5 = local_t2p_l152_3241db987f_1
        value_6 = local_t2p_l153_32630c5be0_2
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_5, value_6, "Document", True)
        value_8 = local_t2p_l151_9fc4f6207a_0
        value_9 = fn_t2p_rt_browser_focus_ts_active_2046____40601aa90d(state, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
        local_t2p_l156_cfe87aebb9_1 = local_t2p_l156_cfe87aebb9_1._value if not local_t2p_l156_cfe87aebb9_1._state else local_t2p_l156_cfe87aebb9_1.get()
        local_t2p_l157_50fb04dc1b_2 = local_t2p_l157_50fb04dc1b_2._value if not local_t2p_l157_50fb04dc1b_2._state else local_t2p_l157_50fb04dc1b_2.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f, unit_557cc4ea44b0, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_57_d9a1cb966f = True
    try:
        value_5 = local_t2p_l156_cfe87aebb9_1
        value_6 = local_t2p_l157_50fb04dc1b_2
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_5, value_6, "Document", True)
        value_8 = local_t2p_l155_a896252f35_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
        value_11 = not (value_10)
        if value_11:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document.hasFocus requires native window activation", True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l155_a896252f35_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l155_a896252f35_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
            value_16 = value_19
        value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_16, True)
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3, local_t2p_l163_2b47db7f96_4, local_t2p_l164_eedf7b2887_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9"
    if not _by_value:
        local_t2p_l159_6525af1b89_0 = local_t2p_l159_6525af1b89_0._value if not local_t2p_l159_6525af1b89_0._state else local_t2p_l159_6525af1b89_0.get()
        local_t2p_l160_dba3228c45_1 = local_t2p_l160_dba3228c45_1._value if not local_t2p_l160_dba3228c45_1._state else local_t2p_l160_dba3228c45_1.get()
        local_t2p_l161_56399994a4_2 = local_t2p_l161_56399994a4_2._value if not local_t2p_l161_56399994a4_2._state else local_t2p_l161_56399994a4_2.get()
        local_t2p_l162_8080691cd2_3 = local_t2p_l162_8080691cd2_3._value if not local_t2p_l162_8080691cd2_3._state else local_t2p_l162_8080691cd2_3.get()
        local_t2p_l163_2b47db7f96_4 = local_t2p_l163_2b47db7f96_4._value if not local_t2p_l163_2b47db7f96_4._state else local_t2p_l163_2b47db7f96_4.get()
        local_t2p_l164_eedf7b2887_5 = local_t2p_l164_eedf7b2887_5._value if not local_t2p_l164_eedf7b2887_5._state else local_t2p_l164_eedf7b2887_5.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3f5c78ce292, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_62_f2c7ae9cf9 = True
    try:
        value_7 = local_t2p_l160_dba3228c45_1
        value_8 = local_t2p_l163_2b47db7f96_4
        value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_7, value_8, "Element", True)
        local_t2p_l165_e9f40e69ab_9 = value_9
        value_11 = local_t2p_l160_dba3228c45_1
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        value_14 = local_t2p_l165_e9f40e69ab_9
        value_15 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_13, value_14, True)
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
        local_t2p_l166_17780fbaaa_17 = value_17
        value_19 = local_t2p_l166_17780fbaaa_17
        value_20 = local_t2p_l161_56399994a4_2
        value_21 = value_20 == "HTMLElement"
        if value_21:
            value_22 = "http://www.w3.org/1999/xhtml"
        else:
            value_22 = "http://www.w3.org/2000/svg"
        value_23 = value_19 != value_22
        if value_23:
            value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_24
        else:
            pass
        value_25 = local_t2p_l162_8080691cd2_3
        value_26 = value_25 == "blur"
        if value_26:
            value_27 = local_t2p_l165_e9f40e69ab_9
            value_28 = local_t2p_l159_6525af1b89_0
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
            value_31 = value_27 == value_30
            value_32 = value_31
            if value_31:
                value_33 = local_t2p_l159_6525af1b89_0
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[9].get() if value_34._addressed & (1 << 9) else value_34._fields[9])
                value_36 = local_t2p_l165_e9f40e69ab_9
                value_37 = -(1.0)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_38 = value_35.invoke(value_36, True, False, value_37)
                value_32 = value_38
            if value_32:
                value_39 = local_t2p_l159_6525af1b89_0
                value_40 = -(1.0)
                value_41 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_39, value_40, True)
            else:
                pass
            value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_42
        else:
            pass
        local_t2p_l167_539316a31d_42 = False
        value_44 = -(1.0)
        local_t2p_l168_b0cb593167_44 = value_44
        value_46 = local_t2p_l164_eedf7b2887_5
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = len(value_47.cells)
        value_49 = int(value_48) & ((1 << 64) - 1)
        value_50 = float(value_49)
        value_51 = value_50 != 0.0
        value_52 = value_51
        if value_51:
            value_53 = local_t2p_l164_eedf7b2887_5
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = 0.0
            if math.isnan(value_55):
                value_55 = 0
            elif math.isinf(value_55):
                value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
            else:
                value_55 = int(value_55)
            value_56 = int(value_55) & ((1 << 64) - 1)
            if value_56 < 0 or value_56 >= len(value_54.cells):
                raise PortableFault(1, None)
            value_57 = value_54.cells[value_56]
            value_57 = value_57._value if not value_57._state else value_57.get()
            value_58 = value_57.tag
            value_59 = value_58 != 1
            value_52 = value_59
        value_60 = value_52
        if value_52:
            value_61 = local_t2p_l164_eedf7b2887_5
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = 0.0
            if math.isnan(value_63):
                value_63 = 0
            elif math.isinf(value_63):
                value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
            else:
                value_63 = int(value_63)
            value_64 = int(value_63) & ((1 << 64) - 1)
            if value_64 < 0 or value_64 >= len(value_62.cells):
                raise PortableFault(1, None)
            value_65 = value_62.cells[value_64]
            value_65 = value_65._value if not value_65._state else value_65.get()
            value_66 = value_65.tag
            value_67 = value_66 != 0
            value_60 = value_67
        if value_60:
            value_68 = local_t2p_l164_eedf7b2887_5
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = 0.0
            if math.isnan(value_70):
                value_70 = 0
            elif math.isinf(value_70):
                value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
            else:
                value_70 = int(value_70)
            value_71 = int(value_70) & ((1 << 64) - 1)
            if value_71 < 0 or value_71 >= len(value_69.cells):
                raise PortableFault(1, None)
            value_72 = value_69.cells[value_71]
            value_72 = value_72._value if not value_72._state else value_72.get()
            local_t2p_l169_cfb1510321_72 = value_72
            value_74 = local_t2p_l169_cfb1510321_72
            value_75 = value_74.tag
            value_76 = value_75 != 7
            if value_76:
                value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: primitive FocusOptions requires its original dictionary diagnostic", True)
                return value_77
            else:
                pass
            value_78 = local_t2p_l169_cfb1510321_72
            value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, "focusVisible", True)
            local_t2p_l170_ee05324780_79 = value_79
            value_81 = local_t2p_l170_ee05324780_79
            value_82 = value_81.tag
            value_83 = value_82 != 0
            if value_83:
                value_84 = local_t2p_l170_ee05324780_79
                value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
                if value_85:
                    value_86 = 1.0
                else:
                    value_86 = 0.0
                local_t2p_l168_b0cb593167_44 = value_86
            else:
                pass
            value_87 = local_t2p_l169_cfb1510321_72
            value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "preventScroll", True)
            value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_88, True)
            local_t2p_l167_539316a31d_42 = value_89
        else:
            pass
        value_90 = local_t2p_l159_6525af1b89_0
        if value_90 is None:
            raise PortableFault(1, None)
        value_91 = value_90._value if not value_90._state else value_90.get()
        value_92 = (value_91._fields[9].get() if value_91._addressed & (1 << 9) else value_91._fields[9])
        value_93 = local_t2p_l165_e9f40e69ab_9
        value_94 = local_t2p_l167_539316a31d_42
        value_95 = local_t2p_l168_b0cb593167_44
        if value_92 is None:
            raise PortableFault(1, None)
        value_96 = value_92.invoke(value_93, False, value_94, value_95)
        if value_96:
            value_97 = local_t2p_l159_6525af1b89_0
            value_98 = local_t2p_l165_e9f40e69ab_9
            value_99 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_97, value_98, True)
        else:
            pass
        value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_100
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_73_e92ae8a77f(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_73_e92ae8a77f"
    if not _by_value:
        local_t2p_l171_a234491217_0 = local_t2p_l171_a234491217_0._value if not local_t2p_l171_a234491217_0._state else local_t2p_l171_a234491217_0.get()
        local_t2p_l172_329f1406cf_1 = local_t2p_l172_329f1406cf_1._value if not local_t2p_l172_329f1406cf_1._state else local_t2p_l172_329f1406cf_1.get()
    try:
        value_4 = local_t2p_l171_a234491217_0
        value_5 = local_t2p_l172_329f1406cf_1
        value_6 = fn_t2p_rt_browser_focus_ts_data_2400____514f329896(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_3a46a1ec64(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_3a46a1ec64"
    if not _by_value:
        local_t2p_l174_40543aba3e_0 = local_t2p_l174_40543aba3e_0._value if not local_t2p_l174_40543aba3e_0._state else local_t2p_l174_40543aba3e_0.get()
        local_t2p_l175_9a4619eb6b_1 = local_t2p_l175_9a4619eb6b_1._value if not local_t2p_l175_9a4619eb6b_1._state else local_t2p_l175_9a4619eb6b_1.get()
    _leaf_result = None
    value_3 = local_t2p_l174_40543aba3e_0
    if value_3 is None:
        raise PortableFault(1, None)
    value_4 = value_3._value if not value_3._state else value_3.get()
    value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
    value_6 = value_5
    if value_5:
        value_7 = local_t2p_l174_40543aba3e_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
        value_6 = value_9
    value_10 = value_6
    if value_6:
        value_11 = local_t2p_l174_40543aba3e_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        value_14 = local_t2p_l175_9a4619eb6b_1
        value_15 = value_13 == value_14
        value_10 = value_15
    _leaf_result = value_10
    return _leaf_result

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_56aaaeafc1(state, local_t2p_l176_e12fe5541c_0, local_t2p_l177_6943ff4e80_1, local_t2p_l178_3fae759af4_2, local_t2p_l179_3f91bb9e57_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_56aaaeafc1"
    if not _by_value:
        local_t2p_l176_e12fe5541c_0 = local_t2p_l176_e12fe5541c_0._value if not local_t2p_l176_e12fe5541c_0._state else local_t2p_l176_e12fe5541c_0.get()
        local_t2p_l177_6943ff4e80_1 = local_t2p_l177_6943ff4e80_1._value if not local_t2p_l177_6943ff4e80_1._state else local_t2p_l177_6943ff4e80_1.get()
        local_t2p_l178_3fae759af4_2 = local_t2p_l178_3fae759af4_2._value if not local_t2p_l178_3fae759af4_2._state else local_t2p_l178_3fae759af4_2.get()
    try:
        value_5 = local_t2p_l177_6943ff4e80_1
        value_6 = local_t2p_l178_3fae759af4_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6)
        local_t2p_l180_1b5db7117d_7 = value_7
        value_9 = local_t2p_l180_1b5db7117d_7
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_13 != 0.0
        if value_14:
            value_15 = local_t2p_l180_1b5db7117d_7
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
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
            return value_21
        else:
            pass
        value_22 = local_t2p_l176_e12fe5541c_0
        value_23 = local_t2p_l178_3fae759af4_2
        value_24 = fn_t2p_rt_browser_focus_ts_actionDetails_18_ac82f2157b(state, value_22, value_23, True)
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = len(value_25.cells)
        value_27 = int(value_26) & ((1 << 64) - 1)
        value_28 = float(value_27)
        value_29 = value_28 != 0.0
        if value_29:
            value_30 = local_t2p_l176_e12fe5541c_0
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
            return value_34
        else:
            pass
        value_35 = local_t2p_l176_e12fe5541c_0
        value_36 = local_t2p_l178_3fae759af4_2
        value_37 = fn_t2p_rt_browser_focus_ts_data_2400____514f329896(state, value_35, value_36, True)
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d(state, local_t2p_l181_d33c509333_0, local_t2p_l182_cadb927072_1, local_t2p_l183_c8ce4b4dfb_2, local_t2p_l184_b59a86a168_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d"
    if not _by_value:
        local_t2p_l181_d33c509333_0 = local_t2p_l181_d33c509333_0._value if not local_t2p_l181_d33c509333_0._state else local_t2p_l181_d33c509333_0.get()
        local_t2p_l182_cadb927072_1 = local_t2p_l182_cadb927072_1._value if not local_t2p_l182_cadb927072_1._state else local_t2p_l182_cadb927072_1.get()
        local_t2p_l183_c8ce4b4dfb_2 = local_t2p_l183_c8ce4b4dfb_2._value if not local_t2p_l183_c8ce4b4dfb_2._state else local_t2p_l183_c8ce4b4dfb_2.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_79_cfb839514d = True
    try:
        value_5 = local_t2p_l182_cadb927072_1
        value_6 = local_t2p_l183_c8ce4b4dfb_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6)
        local_t2p_l185_cf50a3ed13_7 = value_7
        value_9 = local_t2p_l185_cf50a3ed13_7
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_13 != 0.0
        if value_14:
            value_15 = local_t2p_l185_cf50a3ed13_7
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
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[6].get() if value_20._addressed & (1 << 6) else value_20._fields[6])
            value_22 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_21, True)
            return value_22
        else:
            pass
        value_23 = local_t2p_l181_d33c509333_0
        value_24 = local_t2p_l183_c8ce4b4dfb_2
        value_25 = fn_t2p_rt_browser_focus_ts_actionDetails_18_ac82f2157b(state, value_23, value_24, True)
        local_t2p_l186_9ff616a9ae_25 = value_25
        value_27 = local_t2p_l186_9ff616a9ae_25
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = len(value_28.cells)
        value_30 = int(value_29) & ((1 << 64) - 1)
        value_31 = float(value_30)
        value_32 = value_31 != 0.0
        if value_32:
            value_33 = local_t2p_l186_9ff616a9ae_25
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
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
            value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_39, True)
            return value_40
        else:
            pass
        value_41 = local_t2p_l181_d33c509333_0
        value_42 = local_t2p_l183_c8ce4b4dfb_2
        value_43 = fn_t2p_rt_browser_focus_ts_data_2400____514f329896(state, value_41, value_42, True)
        value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d(state, local_t2p_l187_a8ac76b31e_0, local_t2p_l188_42f5e9db0d_1, local_t2p_l189_8a5c294126_2, local_t2p_l190_f685e4f0ec_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d"
    if not _by_value:
        local_t2p_l187_a8ac76b31e_0 = local_t2p_l187_a8ac76b31e_0._value if not local_t2p_l187_a8ac76b31e_0._state else local_t2p_l187_a8ac76b31e_0.get()
        local_t2p_l188_42f5e9db0d_1 = local_t2p_l188_42f5e9db0d_1._value if not local_t2p_l188_42f5e9db0d_1._state else local_t2p_l188_42f5e9db0d_1.get()
        local_t2p_l189_8a5c294126_2 = local_t2p_l189_8a5c294126_2._value if not local_t2p_l189_8a5c294126_2._state else local_t2p_l189_8a5c294126_2.get()
        local_t2p_l190_f685e4f0ec_3 = local_t2p_l190_f685e4f0ec_3._value if not local_t2p_l190_f685e4f0ec_3._state else local_t2p_l190_f685e4f0ec_3.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_83_7c62c1f58d = True
    try:
        value_5 = local_t2p_l189_8a5c294126_2
        value_6 = local_t2p_l190_f685e4f0ec_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6)
        value_8 = local_t2p_l187_a8ac76b31e_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
        local_t2p_l191_cb775d94fb_10 = value_10
        while True:
            value_12 = local_t2p_l191_cb775d94fb_10
            value_13 = value_12 >= 0.0
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l191_cb775d94fb_10
                value_16 = local_t2p_l190_f685e4f0ec_3
                value_17 = value_15 == value_16
                if value_17:
                    value_18 = local_t2p_l187_a8ac76b31e_0
                    value_19 = -(1.0)
                    value_20 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_18, value_19, True)
                    return None
                else:
                    pass
                value_21 = local_t2p_l188_42f5e9db0d_1
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l191_cb775d94fb_10
                value_25 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_23, value_24, True)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
                local_t2p_l191_cb775d94fb_10 = value_27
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
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b(state, local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1, local_t2p_l194_cfeac37c04_2, local_t2p_l195_c327a541d6_3, local_t2p_l196_c7afb23433_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b"
    if not _by_value:
        local_t2p_l192_b4c235048b_0 = local_t2p_l192_b4c235048b_0._value if not local_t2p_l192_b4c235048b_0._state else local_t2p_l192_b4c235048b_0.get()
        local_t2p_l193_447a231ebb_1 = local_t2p_l193_447a231ebb_1._value if not local_t2p_l193_447a231ebb_1._state else local_t2p_l193_447a231ebb_1.get()
        local_t2p_l194_cfeac37c04_2 = local_t2p_l194_cfeac37c04_2._value if not local_t2p_l194_cfeac37c04_2._state else local_t2p_l194_cfeac37c04_2.get()
        local_t2p_l195_c327a541d6_3 = local_t2p_l195_c327a541d6_3._value if not local_t2p_l195_c327a541d6_3._state else local_t2p_l195_c327a541d6_3.get()
        local_t2p_l196_c7afb23433_4 = local_t2p_l196_c7afb23433_4._value if not local_t2p_l196_c7afb23433_4._state else local_t2p_l196_c7afb23433_4.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_85_9e027c850b = True
    try:
        value_6 = local_t2p_l194_cfeac37c04_2
        value_7 = local_t2p_l195_c327a541d6_3
        value_8 = local_t2p_l196_c7afb23433_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_9 = value_6.invoke(value_7, value_8)
        value_10 = local_t2p_l192_b4c235048b_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
        value_13 = value_12 > 0.0
        value_14 = value_13
        if value_13:
            value_15 = local_t2p_l196_c7afb23433_4
            value_16 = value_15 == "disabled"
            value_14 = value_16
        value_17 = value_14
        if value_14:
            value_18 = local_t2p_l193_447a231ebb_1
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
            value_21 = local_t2p_l192_b4c235048b_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
            value_24 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomControlState_121dcbaa98(state, value_20, value_23, True)
            value_25 = value_24 == 1.0
            value_17 = value_25
        if value_17:
            value_26 = local_t2p_l192_b4c235048b_0
            value_27 = -(1.0)
            value_28 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_26, value_27, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_46dc547183(state, local_t2p_l197_205f8a75d2_0, local_t2p_l198_da5bf2b888_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_46dc547183"
    if not _by_value:
        local_t2p_l197_205f8a75d2_0 = local_t2p_l197_205f8a75d2_0._value if not local_t2p_l197_205f8a75d2_0._state else local_t2p_l197_205f8a75d2_0.get()
        local_t2p_l198_da5bf2b888_1 = local_t2p_l198_da5bf2b888_1._value if not local_t2p_l198_da5bf2b888_1._state else local_t2p_l198_da5bf2b888_1.get()
    try:
        value_3 = _Vector([], 0)
        local_t2p_l199_7c77063e68_3 = _Cell(value_3)
        value_5 = local_t2p_l199_7c77063e68_3
        value_6 = value_5
        local_t2p_l200_41909c15b8_6 = value_6
        value_8 = local_t2p_l198_da5bf2b888_1
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_12 = local_t2p_l197_205f8a75d2_0
            value_13 = local_t2p_l198_da5bf2b888_1
            if value_13.tag != 7:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            value_15 = local_t2p_l200_41909c15b8_6
            if not isinstance(value_12, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
            value_16 = value_12.entries.get(id(value_14))
            if value_16 is None:
                value_17 = value_15
            else:
                value_17 = value_16[1]
            value_18 = value_17
            value_11 = value_18
        else:
            value_19 = local_t2p_l200_41909c15b8_6
            value_11 = value_19
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6(state, local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, local_t2p_l203_4e0e49947a_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6"
    if not _by_value:
        local_t2p_l201_6cec617665_0 = local_t2p_l201_6cec617665_0._value if not local_t2p_l201_6cec617665_0._state else local_t2p_l201_6cec617665_0.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_4c83133bc6 = True
    try:
        value_4 = local_t2p_l201_6cec617665_0
        value_5 = value_4 + "Please use the 'new' operator, this DOM object constructor cannot be called as a function."
        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3, local_t2p_l208_22c452a454_4, local_t2p_l209_724b6680cc_5, local_t2p_l210_0f00f135c2_6, local_t2p_l211_804722c2e7_7, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591"
    if not _by_value:
        local_t2p_l204_5d2babe075_0 = local_t2p_l204_5d2babe075_0._value if not local_t2p_l204_5d2babe075_0._state else local_t2p_l204_5d2babe075_0.get()
        local_t2p_l205_1523613f66_1 = local_t2p_l205_1523613f66_1._value if not local_t2p_l205_1523613f66_1._state else local_t2p_l205_1523613f66_1.get()
        local_t2p_l206_5d7f623191_2 = local_t2p_l206_5d7f623191_2._value if not local_t2p_l206_5d7f623191_2._state else local_t2p_l206_5d7f623191_2.get()
        local_t2p_l207_f203ca8f52_3 = local_t2p_l207_f203ca8f52_3._value if not local_t2p_l207_f203ca8f52_3._state else local_t2p_l207_f203ca8f52_3.get()
        local_t2p_l208_22c452a454_4 = local_t2p_l208_22c452a454_4._value if not local_t2p_l208_22c452a454_4._state else local_t2p_l208_22c452a454_4.get()
        local_t2p_l209_724b6680cc_5 = local_t2p_l209_724b6680cc_5._value if not local_t2p_l209_724b6680cc_5._state else local_t2p_l209_724b6680cc_5.get()
        local_t2p_l210_0f00f135c2_6 = local_t2p_l210_0f00f135c2_6._value if not local_t2p_l210_0f00f135c2_6._state else local_t2p_l210_0f00f135c2_6.get()
        local_t2p_l211_804722c2e7_7 = local_t2p_l211_804722c2e7_7._value if not local_t2p_l211_804722c2e7_7._state else local_t2p_l211_804722c2e7_7.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591, unit_51fda80c043a, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d4a918f8e741, unit_e40210403328, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_10_f460ebd591 = True
    try:
        value_9 = local_t2p_l211_804722c2e7_7
        value_10 = local_t2p_l209_724b6680cc_5
        value_11 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_9, 1.0, value_10, True)
        value_12 = local_t2p_l211_804722c2e7_7
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = 0.0
        if math.isnan(value_14):
            value_14 = 0
        elif math.isinf(value_14):
            value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
        else:
            value_14 = int(value_14)
        value_15 = int(value_14) & ((1 << 64) - 1)
        if value_15 < 0 or value_15 >= len(value_13.cells):
            raise PortableFault(1, None)
        value_16 = value_13.cells[value_15]
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = local_t2p_l209_724b6680cc_5
        value_18 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_16, value_17, True)
        local_t2p_l212_c44a312e45_18 = value_18
        value_20 = local_t2p_l211_804722c2e7_7
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        local_t2p_l213_82c75efeee_21 = value_21
        value_23 = local_t2p_l213_82c75efeee_21
        value_24 = value_23.tag
        value_25 = value_24 != 7
        value_26 = value_25
        if value_25:
            value_27 = local_t2p_l213_82c75efeee_21
            value_28 = value_27.tag
            value_29 = value_28 != 0
            value_26 = value_29
        value_30 = value_26
        if value_26:
            value_31 = local_t2p_l213_82c75efeee_21
            value_32 = value_31.tag
            value_33 = value_32 != 1
            value_30 = value_33
        if value_30:
            value_34 = local_t2p_l209_724b6680cc_5
            value_35 = value_34 + "Expected a dictionary"
            value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_35, True)
            return value_36
        else:
            pass
        value_37 = local_t2p_l213_82c75efeee_21
        value_38 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_37, "bubbles", True)
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
        local_t2p_l214_0cab2ba1c0_39 = value_39
        value_41 = local_t2p_l213_82c75efeee_21
        value_42 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_41, "cancelable", True)
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
        local_t2p_l215_d22d0faa12_43 = value_43
        value_45 = local_t2p_l213_82c75efeee_21
        value_46 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_45, "composed", True)
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
        local_t2p_l216_8c17a7d239_47 = value_47
        value_49 = local_t2p_l213_82c75efeee_21
        value_50 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_49, "detail", True)
        value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToInt32_377934____c93e17ce48(state, value_50, True)
        local_t2p_l217_b4ca42f6f8_51 = value_51
        value_53 = local_t2p_l213_82c75efeee_21
        value_54 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_53, "view", True)
        local_t2p_l218_d0778f7314_54 = value_54
        value_56 = local_t2p_l218_d0778f7314_54
        value_57 = value_56.tag
        value_58 = value_57 != 0
        value_59 = value_58
        if value_58:
            value_60 = local_t2p_l218_d0778f7314_54
            value_61 = value_60.tag
            value_62 = value_61 != 1
            value_59 = value_62
        value_63 = value_59
        if value_59:
            value_64 = local_t2p_l218_d0778f7314_54
            value_65 = local_t2p_l204_5d2babe075_0
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
            value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_64, value_67, True)
            value_69 = not (value_68)
            value_63 = value_69
        if value_63:
            value_70 = local_t2p_l209_724b6680cc_5
            value_71 = value_70 + "Expected a Window"
            value_72 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_71, True)
            return value_72
        else:
            pass
        value_73 = local_t2p_l213_82c75efeee_21
        value_74 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_73, "data", True)
        local_t2p_l219_02df5149c4_74 = value_74
        value_76 = local_t2p_l208_22c452a454_4
        value_77 = value_76
        if value_76:
            value_78 = local_t2p_l219_02df5149c4_74
            value_79 = value_78.tag
            value_80 = value_79 == 0
            value_81 = value_80
            if not value_80:
                value_82 = local_t2p_l219_02df5149c4_74
                value_83 = value_82.tag
                value_84 = value_83 == 1
                value_81 = value_84
            value_77 = value_81
        if value_77:
            value_86 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            value_85 = value_86
        else:
            value_87 = local_t2p_l219_02df5149c4_74
            value_88 = value_87.tag
            value_89 = value_88 == 0
            if value_89:
                value_90 = ""
            else:
                value_91 = local_t2p_l219_02df5149c4_74
                value_92 = local_t2p_l209_724b6680cc_5
                value_93 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_91, value_92, True)
                value_90 = value_93
            value_94 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_90, True)
            value_85 = value_94
        local_t2p_l220_e44eb8cb0e_94 = value_85
        value_96 = local_t2p_l208_22c452a454_4
        if value_96:
            value_98 = local_t2p_l213_82c75efeee_21
            value_99 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_98, "dataTransfer", True)
            value_97 = value_99
        else:
            value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_97 = value_100
        local_t2p_l221_d6c300ab65_100 = value_97
        value_102 = local_t2p_l221_d6c300ab65_100
        value_103 = value_102.tag
        value_104 = value_103 != 1
        value_105 = value_104
        if value_104:
            value_106 = local_t2p_l221_d6c300ab65_100
            value_107 = value_106.tag
            value_108 = value_107 != 0
            value_105 = value_108
        if value_105:
            value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: synthetic input data transfer requires a DataTransfer owner", True)
            return value_109
        else:
            pass
        value_110 = local_t2p_l208_22c452a454_4
        if value_110:
            value_112 = local_t2p_l213_82c75efeee_21
            value_113 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_112, "inputType", True)
            value_111 = value_113
        else:
            value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_111 = value_114
        local_t2p_l222_6f0d581dde_114 = value_111
        value_116 = local_t2p_l222_6f0d581dde_114
        value_117 = value_116.tag
        value_118 = value_117 == 0
        if value_118:
            value_119 = ""
        else:
            value_120 = local_t2p_l222_6f0d581dde_114
            value_121 = local_t2p_l209_724b6680cc_5
            value_122 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_120, value_121, True)
            value_123 = fn_t2p_rt_browser_focus_ts_inputOperation_9_a4e804bdc7(state, value_122, True)
            value_119 = value_123
        local_t2p_l223_5ab93ccfa9_123 = value_119
        value_125 = local_t2p_l208_22c452a454_4
        value_126 = value_125
        if value_125:
            value_127 = local_t2p_l213_82c75efeee_21
            value_128 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_127, "isComposing", True)
            value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_128, True)
            value_126 = value_129
        local_t2p_l224_cf6aece5de_129 = value_126
        value_131 = local_t2p_l208_22c452a454_4
        if value_131:
            value_133 = local_t2p_l213_82c75efeee_21
            value_134 = fn_t2p_rt_browser_focus_ts_initField_9157___52bb19a66a(state, value_133, "targetRanges", True)
            value_132 = value_134
        else:
            value_135 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_132 = value_135
        local_t2p_l225_a8efe57cb0_135 = value_132
        value_137 = _Vector([], 0)
        local_t2p_l226_6c9e9c148d_137 = _Cell(value_137)
        value_139 = local_t2p_l226_6c9e9c148d_137
        value_140 = value_139
        local_t2p_l227_2d4d13c241_140 = value_140
        value_142 = local_t2p_l225_a8efe57cb0_135
        value_143 = value_142.tag
        value_144 = value_143 != 0
        if value_144:
            value_145 = local_t2p_l225_a8efe57cb0_135
            value_146 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_145, True)
            value_147 = not (value_146)
            if value_147:
                value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: input event requires a StaticRange sequence", True)
                return value_148
            else:
                pass
            local_t2p_l228_6a7fb1bc94_148 = 0.0
            while True:
                value_150 = local_t2p_l228_6a7fb1bc94_148
                value_151 = local_t2p_l225_a8efe57cb0_135
                value_152 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_151, True)
                value_153 = value_150 < value_152
                value_154 = value_153
                if not value_154:
                    break
                try:
                    value_155 = local_t2p_l227_2d4d13c241_140
                    if value_155 is None:
                        raise PortableFault(1, None)
                    value_156 = value_155._value if not value_155._state else value_155.get()
                    value_157 = local_t2p_l206_5d7f623191_2
                    value_158 = local_t2p_l225_a8efe57cb0_135
                    value_159 = local_t2p_l228_6a7fb1bc94_148
                    value_160 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_158, value_159, True)
                    value_161 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314(state, value_157, value_160, True)
                    value_162 = value_156.capacity
                    try:
                        value_156.cells.append(_Cell(value_161))
                        value_163 = len(value_156.cells)
                        value_156.capacity = value_162 if value_163 <= value_162 else max(value_163, max(1, value_162 * 2))
                        if value_156.capacity != value_162:
                            value_156.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_164 = local_t2p_l228_6a7fb1bc94_148
                    value_165 = value_164 + 1.0
                    local_t2p_l228_6a7fb1bc94_148 = value_165
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_166 = local_t2p_l204_5d2babe075_0
        value_167 = local_t2p_l207_f203ca8f52_3
        value_168 = local_t2p_l212_c44a312e45_18
        value_169 = local_t2p_l214_0cab2ba1c0_39
        value_170 = local_t2p_l215_d22d0faa12_43
        value_171 = local_t2p_l216_8c17a7d239_47
        value_172 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_166, value_167, value_168, value_169, value_170, value_171, False, True)
        local_t2p_l229_5aaa784563_172 = value_172
        value_174 = local_t2p_l207_f203ca8f52_3
        value_175 = local_t2p_l227_2d4d13c241_140
        value_176 = local_t2p_l220_e44eb8cb0e_94
        value_177 = local_t2p_l224_cf6aece5de_129
        value_178 = local_t2p_l223_5ab93ccfa9_123
        value_179 = local_t2p_l218_d0778f7314_54
        value_180 = value_179.tag
        value_181 = value_180 == 0
        if value_181:
            value_183 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            value_182 = value_183
        else:
            value_184 = local_t2p_l218_d0778f7314_54
            value_182 = value_184
        value_185 = local_t2p_l217_b4ca42f6f8_51
        value_186 = Type_t2p_rt_browser_focus_ts_EditorDetails_90_f02112c59e(value_175, value_174, value_176, value_177, value_178, value_182, value_185)
        local_t2p_l230_8e22a7c75d_186 = _Cell(value_186)
        value_188 = local_t2p_l230_8e22a7c75d_186
        value_189 = value_188
        value_190 = _Cell(value_189)
        value_191 = _Vector([value_190], 1)
        local_t2p_l231_a364d5672e_191 = _Cell(value_191)
        value_193 = local_t2p_l231_a364d5672e_191
        value_194 = value_193
        local_t2p_l232_30d45adcf1_194 = value_194
        value_196 = local_t2p_l229_5aaa784563_172
        if value_196 is None:
            raise PortableFault(1, None)
        value_197 = value_196._value if not value_196._state else value_196.get()
        value_198 = (value_197._fields[3].get() if value_197._addressed & (1 << 3) else value_197._fields[3])
        value_199 = value_198.tag
        value_200 = value_199 == 7
        value_201 = value_200
        if value_200:
            value_202 = local_t2p_l210_0f00f135c2_6
            value_203 = value_202.tag
            value_204 = value_203 == 7
            value_201 = value_204
        if value_201:
            value_205 = None
            try:
                value_207 = local_t2p_l229_5aaa784563_172
                if value_207 is None:
                    raise PortableFault(1, None)
                value_208 = value_207._value if not value_207._state else value_207.get()
                value_209 = (value_208._fields[3].get() if value_208._addressed & (1 << 3) else value_208._fields[3])
                if value_209.tag != 7:
                    raise PortableFault(1, None)
                value_210 = (value_209._payload[0] if type(value_209._payload) is tuple else value_209._payload[0].get())
                if value_210 is None:
                    raise PortableFault(1, None)
                value_211 = value_210._value if not value_210._state else value_210.get()
                value_206 = value_211
            except PortableFault as value_212:
                value_205 = value_212
                value_206 = None
            value_213 = local_t2p_l210_0f00f135c2_6
            if value_213.tag != 7:
                raise PortableFault(1, None)
            value_214 = (value_213._payload[0] if type(value_213._payload) is tuple else value_213._payload[0].get())
            if value_214 is None:
                raise PortableFault(1, None)
            value_215 = value_214._value if not value_214._state else value_214.get()
            value_216 = (value_215._fields[0].get() if value_215._addressed & (1 << 0) else value_215._fields[0])
            if value_205 is not None:
                raise value_205
            value_206._cell(0).value = value_216
            value_217 = local_t2p_l205_1523613f66_1
            value_218 = local_t2p_l229_5aaa784563_172
            if value_218 is None:
                raise PortableFault(1, None)
            value_219 = value_218._value if not value_218._state else value_218.get()
            value_220 = (value_219._fields[3].get() if value_219._addressed & (1 << 3) else value_219._fields[3])
            if value_220.tag != 7:
                raise PortableFault(1, None)
            value_221 = (value_220._payload[0] if type(value_220._payload) is tuple else value_220._payload[0].get())
            value_222 = local_t2p_l232_30d45adcf1_194
            if not isinstance(value_217, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_217.check(state._heap, value_221, 1, "t2p: invalid weak-table handle")
            value_217.set_entry(value_221, value_222)
        else:
            pass
        value_223 = local_t2p_l229_5aaa784563_172
        if value_223 is None:
            raise PortableFault(1, None)
        value_224 = value_223._value if not value_223._state else value_223.get()
        value_225 = (value_224._fields[3].get() if value_224._addressed & (1 << 3) else value_224._fields[3])
        return value_225
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf(state, local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_1, local_t2p_l235_26c22d455c_2, local_t2p_l236_fe30b3e5b5_3, local_t2p_l237_c486ecb3d7_4, local_t2p_l238_82cc8a8f4f_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf"
    if not _by_value:
        local_t2p_l233_e0ea624ee3_0 = local_t2p_l233_e0ea624ee3_0._value if not local_t2p_l233_e0ea624ee3_0._state else local_t2p_l233_e0ea624ee3_0.get()
        local_t2p_l234_99f8724dff_1 = local_t2p_l234_99f8724dff_1._value if not local_t2p_l234_99f8724dff_1._state else local_t2p_l234_99f8724dff_1.get()
        local_t2p_l235_26c22d455c_2 = local_t2p_l235_26c22d455c_2._value if not local_t2p_l235_26c22d455c_2._state else local_t2p_l235_26c22d455c_2.get()
        local_t2p_l236_fe30b3e5b5_3 = local_t2p_l236_fe30b3e5b5_3._value if not local_t2p_l236_fe30b3e5b5_3._state else local_t2p_l236_fe30b3e5b5_3.get()
        local_t2p_l237_c486ecb3d7_4 = local_t2p_l237_c486ecb3d7_4._value if not local_t2p_l237_c486ecb3d7_4._state else local_t2p_l237_c486ecb3d7_4.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf, unit_51fda80c043a, unit_c5fed1039dd5, unit_de618a50001c, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_58adf65ebf = True
    try:
        value_7 = local_t2p_l234_99f8724dff_1
        value_8 = local_t2p_l237_c486ecb3d7_4
        if value_7 is None:
            raise PortableFault(1, None)
        value_9 = value_7.invoke(value_8)
        local_t2p_l239_4a1fc9c484_9 = value_9
        value_11 = local_t2p_l239_4a1fc9c484_9
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_15 == 0.0
        value_17 = value_16
        if not value_16:
            value_18 = local_t2p_l239_4a1fc9c484_9
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = 0.0
            if math.isnan(value_20):
                value_20 = 0
            elif math.isinf(value_20):
                value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
            else:
                value_20 = int(value_20)
            value_21 = int(value_20) & ((1 << 64) - 1)
            if value_21 < 0 or value_21 >= len(value_19.cells):
                raise PortableFault(1, None)
            value_22 = value_19.cells[value_21]
            value_22 = value_22._value if not value_22._state else value_22.get()
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
            value_25 = local_t2p_l235_26c22d455c_2
            value_26 = value_24 != value_25
            value_17 = value_26
        if value_17:
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_27
        else:
            pass
        value_28 = local_t2p_l236_fe30b3e5b5_3
        value_29 = value_28 == "data"
        if value_29:
            value_30 = local_t2p_l239_4a1fc9c484_9
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = 0.0
            if math.isnan(value_32):
                value_32 = 0
            elif math.isinf(value_32):
                value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
            else:
                value_32 = int(value_32)
            value_33 = int(value_32) & ((1 << 64) - 1)
            if value_33 < 0 or value_33 >= len(value_31.cells):
                raise PortableFault(1, None)
            value_34 = value_31.cells[value_33]
            value_34 = value_34._value if not value_34._state else value_34.get()
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
            return value_36
        else:
            pass
        value_37 = local_t2p_l236_fe30b3e5b5_3
        value_38 = value_37 == "inputType"
        if value_38:
            value_39 = local_t2p_l239_4a1fc9c484_9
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
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[4].get() if value_44._addressed & (1 << 4) else value_44._fields[4])
            value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_45, True)
            return value_46
        else:
            pass
        value_47 = local_t2p_l236_fe30b3e5b5_3
        value_48 = value_47 == "isComposing"
        if value_48:
            value_49 = local_t2p_l239_4a1fc9c484_9
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = 0.0
            if math.isnan(value_51):
                value_51 = 0
            elif math.isinf(value_51):
                value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
            else:
                value_51 = int(value_51)
            value_52 = int(value_51) & ((1 << 64) - 1)
            if value_52 < 0 or value_52 >= len(value_50.cells):
                raise PortableFault(1, None)
            value_53 = value_50.cells[value_52]
            value_53 = value_53._value if not value_53._state else value_53.get()
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
            value_56 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_55, True)
            return value_56
        else:
            pass
        value_57 = local_t2p_l236_fe30b3e5b5_3
        value_58 = value_57 == "getTargetRanges"
        if value_58:
            value_59 = _Vector([], 0)
            local_t2p_l240_b2de68daa3_59 = _Cell(value_59)
            value_61 = local_t2p_l240_b2de68daa3_59
            value_62 = value_61
            local_t2p_l241_ea025e53d8_62 = value_62
            local_t2p_l242_b6edf2537f_63 = 0.0
            while True:
                value_65 = local_t2p_l242_b6edf2537f_63
                value_66 = local_t2p_l239_4a1fc9c484_9
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = 0.0
                if math.isnan(value_68):
                    value_68 = 0
                elif math.isinf(value_68):
                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                else:
                    value_68 = int(value_68)
                value_69 = int(value_68) & ((1 << 64) - 1)
                if value_69 < 0 or value_69 >= len(value_67.cells):
                    raise PortableFault(1, None)
                value_70 = value_67.cells[value_69]
                value_70 = value_70._value if not value_70._state else value_70.get()
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70._value if not value_70._state else value_70.get()
                value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = len(value_73.cells)
                value_75 = int(value_74) & ((1 << 64) - 1)
                value_76 = float(value_75)
                value_77 = value_65 < value_76
                value_78 = value_77
                if not value_78:
                    break
                try:
                    value_79 = local_t2p_l241_ea025e53d8_62
                    if value_79 is None:
                        raise PortableFault(1, None)
                    value_80 = value_79._value if not value_79._state else value_79.get()
                    value_81 = local_t2p_l233_e0ea624ee3_0
                    value_82 = local_t2p_l239_4a1fc9c484_9
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82._value if not value_82._state else value_82.get()
                    value_84 = 0.0
                    if math.isnan(value_84):
                        value_84 = 0
                    elif math.isinf(value_84):
                        value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                    else:
                        value_84 = int(value_84)
                    value_85 = int(value_84) & ((1 << 64) - 1)
                    if value_85 < 0 or value_85 >= len(value_83.cells):
                        raise PortableFault(1, None)
                    value_86 = value_83.cells[value_85]
                    value_86 = value_86._value if not value_86._state else value_86.get()
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86._value if not value_86._state else value_86.get()
                    value_88 = (value_87._fields[0].get() if value_87._addressed & (1 << 0) else value_87._fields[0])
                    if value_88 is None:
                        raise PortableFault(1, None)
                    value_89 = value_88._value if not value_88._state else value_88.get()
                    value_90 = local_t2p_l242_b6edf2537f_63
                    value_91 = value_90
                    if math.isnan(value_91):
                        value_91 = 0
                    elif math.isinf(value_91):
                        value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                    else:
                        value_91 = int(value_91)
                    value_92 = int(value_91) & ((1 << 64) - 1)
                    if value_92 < 0 or value_92 >= len(value_89.cells):
                        raise PortableFault(1, None)
                    value_93 = value_89.cells[value_92]
                    value_93 = value_93._value if not value_93._state else value_93.get()
                    value_94 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314(state, value_81, value_93, True)
                    value_95 = value_80.capacity
                    try:
                        value_80.cells.append(_Cell(value_94))
                        value_96 = len(value_80.cells)
                        value_80.capacity = value_95 if value_96 <= value_95 else max(value_96, max(1, value_95 * 2))
                        if value_80.capacity != value_95:
                            value_80.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_97 = local_t2p_l242_b6edf2537f_63
                    value_98 = value_97 + 1.0
                    local_t2p_l242_b6edf2537f_63 = value_98
                except _Continue:
                    continue
                except _Break:
                    break
            value_99 = local_t2p_l241_ea025e53d8_62
            value_100 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_99, True)
            return value_100
        else:
            pass
        value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        return value_101
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_812cac8f5d(state, local_t2p_l243_ca8ea9adc4_0, local_t2p_l244_a1c0e986e2_1, local_t2p_l245_2dbae27358_2, local_t2p_l246_0cb76d6b74_3) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_812cac8f5d"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978(state, local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978"
    if not _by_value:
        local_t2p_l247_8ba40fafca_0 = local_t2p_l247_8ba40fafca_0._value if not local_t2p_l247_8ba40fafca_0._state else local_t2p_l247_8ba40fafca_0.get()
        local_t2p_l248_babe08786a_1 = local_t2p_l248_babe08786a_1._value if not local_t2p_l248_babe08786a_1._state else local_t2p_l248_babe08786a_1.get()
        local_t2p_l249_fdaedc4341_2 = local_t2p_l249_fdaedc4341_2._value if not local_t2p_l249_fdaedc4341_2._state else local_t2p_l249_fdaedc4341_2.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978, unit_557cc4ea44b0, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_942d08b978 = True
    try:
        value_5 = local_t2p_l248_babe08786a_1
        value_6 = local_t2p_l249_fdaedc4341_2
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_5, value_6, "Document", True)
        value_8 = local_t2p_l247_8ba40fafca_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
        if value_10:
            value_11 = "visible"
        else:
            value_11 = "hidden"
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_11, True)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3(state, local_t2p_l251_ee109d0e5e_0, local_t2p_l252_8ef0626be3_1, local_t2p_l253_976a7ba71d_2, local_t2p_l254_9eb1c5a67d_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3"
    if not _by_value:
        local_t2p_l251_ee109d0e5e_0 = local_t2p_l251_ee109d0e5e_0._value if not local_t2p_l251_ee109d0e5e_0._state else local_t2p_l251_ee109d0e5e_0.get()
        local_t2p_l252_8ef0626be3_1 = local_t2p_l252_8ef0626be3_1._value if not local_t2p_l252_8ef0626be3_1._state else local_t2p_l252_8ef0626be3_1.get()
        local_t2p_l253_976a7ba71d_2 = local_t2p_l253_976a7ba71d_2._value if not local_t2p_l253_976a7ba71d_2._state else local_t2p_l253_976a7ba71d_2.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3, unit_557cc4ea44b0, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_2640d28cf3 = True
    try:
        value_5 = local_t2p_l252_8ef0626be3_1
        value_6 = local_t2p_l253_976a7ba71d_2
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_5, value_6, "Document", True)
        value_8 = local_t2p_l251_ee109d0e5e_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
        value_11 = not (value_10)
        value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_11, True)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2, local_t2p_l258_e93f55970c_3, local_t2p_l259_a965fa378c_4, local_t2p_l260_14554628c3_5, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b"
    if not _by_value:
        local_t2p_l255_f3b5395029_0 = local_t2p_l255_f3b5395029_0._value if not local_t2p_l255_f3b5395029_0._state else local_t2p_l255_f3b5395029_0.get()
        local_t2p_l256_f6bd75e590_1 = local_t2p_l256_f6bd75e590_1._value if not local_t2p_l256_f6bd75e590_1._state else local_t2p_l256_f6bd75e590_1.get()
        local_t2p_l257_5f50f1db47_2 = local_t2p_l257_5f50f1db47_2._value if not local_t2p_l257_5f50f1db47_2._state else local_t2p_l257_5f50f1db47_2.get()
        local_t2p_l258_e93f55970c_3 = local_t2p_l258_e93f55970c_3._value if not local_t2p_l258_e93f55970c_3._state else local_t2p_l258_e93f55970c_3.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b, unit_bc6bfd611a40, unit_e40210403328
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_14_a79e08544b = True
    try:
        value_7 = local_t2p_l258_e93f55970c_3
        if value_7:
            return True
        else:
            pass
        value_8 = local_t2p_l255_f3b5395029_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
        value_11 = not (value_10)
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l255_f3b5395029_0
            value_14 = local_t2p_l257_5f50f1db47_2
            value_15 = _Cell(value_14)
            value_16 = fn_t2p_rt_browser_focus_ts_connected_1870___af6b5f3c96(state, value_13, value_15, True)
            value_17 = not (value_16)
            value_12 = value_17
        value_18 = value_12
        if not value_12:
            value_19 = local_t2p_l256_f6bd75e590_1
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
            value_22 = local_t2p_l257_5f50f1db47_2
            value_23 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomControlState_121dcbaa98(state, value_21, value_22, True)
            value_24 = value_23 == 1.0
            value_18 = value_24
        if value_18:
            return False
        else:
            pass
        value_25 = local_t2p_l257_5f50f1db47_2
        local_t2p_l261_2cf8e99793_25 = value_25
        while True:
            value_27 = local_t2p_l261_2cf8e99793_25
            value_28 = value_27 > 0.0
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = local_t2p_l256_f6bd75e590_1
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                value_33 = local_t2p_l261_2cf8e99793_25
                value_34 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_32, value_33, "hidden", True)
                value_35 = value_34.tag
                value_36 = value_35 != 1
                value_37 = value_36
                if not value_36:
                    value_38 = local_t2p_l256_f6bd75e590_1
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                    value_41 = local_t2p_l261_2cf8e99793_25
                    value_42 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_40, value_41, "inert", True)
                    value_43 = value_42.tag
                    value_44 = value_43 != 1
                    value_37 = value_44
                if value_37:
                    return False
                else:
                    pass
                value_45 = local_t2p_l256_f6bd75e590_1
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                value_48 = local_t2p_l261_2cf8e99793_25
                value_49 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_47, value_48, True)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = (value_50._fields[5].get() if value_50._addressed & (1 << 5) else value_50._fields[5])
                local_t2p_l261_2cf8e99793_25 = value_51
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
        value_52 = local_t2p_l256_f6bd75e590_1
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
        value_55 = local_t2p_l257_5f50f1db47_2
        value_56 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_54, value_55, True)
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
        local_t2p_l262_1a84a42345_58 = value_58
        value_60 = local_t2p_l262_1a84a42345_58
        value_61 = value_60 == "button"
        value_62 = value_61
        if not value_61:
            value_63 = local_t2p_l262_1a84a42345_58
            value_64 = value_63 == "input"
            value_62 = value_64
        value_65 = value_62
        if not value_62:
            value_66 = local_t2p_l262_1a84a42345_58
            value_67 = value_66 == "textarea"
            value_65 = value_67
        value_68 = value_65
        if not value_65:
            value_69 = local_t2p_l262_1a84a42345_58
            value_70 = value_69 == "select"
            value_68 = value_70
        value_71 = value_68
        if not value_68:
            value_72 = local_t2p_l256_f6bd75e590_1
            value_73 = local_t2p_l257_5f50f1db47_2
            value_74 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, value_72, value_73, True)
            value_71 = value_74
        value_75 = value_71
        if not value_71:
            value_76 = local_t2p_l256_f6bd75e590_1
            if value_76 is None:
                raise PortableFault(1, None)
            value_77 = value_76._value if not value_76._state else value_76.get()
            value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
            value_79 = local_t2p_l257_5f50f1db47_2
            value_80 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_78, value_79, "tabindex", True)
            value_81 = value_80.tag
            value_82 = value_81 == 4
            value_75 = value_82
        value_83 = value_75
        if not value_75:
            value_84 = local_t2p_l262_1a84a42345_58
            value_85 = value_84 == "a"
            value_86 = value_85
            if value_85:
                value_87 = local_t2p_l256_f6bd75e590_1
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87._value if not value_87._state else value_87.get()
                value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
                value_90 = local_t2p_l257_5f50f1db47_2
                value_91 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_89, value_90, "href", True)
                value_92 = value_91.tag
                value_93 = value_92 == 4
                value_86 = value_93
            value_83 = value_86
        return value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e"
    if not _by_value:
        local_t2p_l263_8a9df07565_0 = local_t2p_l263_8a9df07565_0._value if not local_t2p_l263_8a9df07565_0._state else local_t2p_l263_8a9df07565_0.get()
        local_t2p_l264_f5e4a8caf5_1 = local_t2p_l264_f5e4a8caf5_1._value if not local_t2p_l264_f5e4a8caf5_1._state else local_t2p_l264_f5e4a8caf5_1.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e, unit_6ae9d39a37b1, unit_b33da46ed721, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_16_39f962b08e = True
    try:
        value_3 = local_t2p_l263_8a9df07565_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l263_8a9df07565_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
        value_11 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_5, value_10, True)
        value_12 = local_t2p_l264_f5e4a8caf5_1
        value_13 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_11, value_12, True)
        value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4(state, local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l267_652bd99482_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4"
    if not _by_value:
        local_t2p_l265_b22032509d_0 = local_t2p_l265_b22032509d_0._value if not local_t2p_l265_b22032509d_0._state else local_t2p_l265_b22032509d_0.get()
        local_t2p_l266_fee92970db_1 = local_t2p_l266_fee92970db_1._value if not local_t2p_l266_fee92970db_1._state else local_t2p_l266_fee92970db_1.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_18_1e8c86f8a4 = True
    try:
        value_4 = local_t2p_l265_b22032509d_0
        value_5 = local_t2p_l266_fee92970db_1
        value_6 = fn_t2p_rt_browser_focus_ts_actionDetails_18_ac82f2157b(state, value_4, value_5, True)
        local_t2p_l268_7121389634_6 = value_6
        value_8 = local_t2p_l268_7121389634_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = value_12 != 0.0
        if value_13:
            value_14 = local_t2p_l268_7121389634_6
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = 0.0
            if math.isnan(value_16):
                value_16 = 0
            elif math.isinf(value_16):
                value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
            else:
                value_16 = int(value_16)
            value_17 = int(value_16) & ((1 << 64) - 1)
            if value_17 < 0 or value_17 >= len(value_15.cells):
                raise PortableFault(1, None)
            value_18 = value_15.cells[value_17]
            value_18 = value_18._value if not value_18._state else value_18.get()
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
            value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_20, True)
            return value_21
        else:
            pass
        value_22 = local_t2p_l266_fee92970db_1
        value_23 = value_22.tag
        value_24 = value_23 == 7
        if value_24:
            value_25 = _Vector([], 0)
            local_t2p_l269_2fffba3d24_25 = _Cell(value_25)
            value_27 = local_t2p_l269_2fffba3d24_25
            value_28 = value_27
            local_t2p_l270_e75ef8568a_28 = value_28
            value_30 = local_t2p_l265_b22032509d_0
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[7].get() if value_31._addressed & (1 << 7) else value_31._fields[7])
            value_33 = local_t2p_l266_fee92970db_1
            if value_33.tag != 7:
                raise PortableFault(1, None)
            value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
            value_35 = local_t2p_l270_e75ef8568a_28
            if not isinstance(value_32, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_32.check(state._heap, value_34, 1, "t2p: invalid weak-table handle")
            value_36 = value_32.entries.get(id(value_34))
            if value_36 is None:
                value_37 = value_35
            else:
                value_37 = value_36[1]
            value_38 = value_37
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_40 = len(value_39.cells)
            value_41 = int(value_40) & ((1 << 64) - 1)
            value_42 = float(value_41)
            value_43 = value_42 != 0.0
            value_44 = value_43
            if not value_43:
                value_45 = local_t2p_l265_b22032509d_0
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[6].get() if value_46._addressed & (1 << 6) else value_46._fields[6])
                value_48 = local_t2p_l266_fee92970db_1
                if value_48.tag != 7:
                    raise PortableFault(1, None)
                value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
                value_50 = state.global_t2p_rt_browser_focus_ts_missing_1490____1c087482c2
                value_50 = value_50._value if not value_50._state else value_50.get()
                if not isinstance(value_47, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_47.check(state._heap, value_49, 1, "t2p: invalid weak-table handle")
                value_51 = value_47.entries.get(id(value_49))
                if value_51 is None:
                    value_52 = value_50
                else:
                    value_52 = value_51[1]
                value_53 = value_52
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_55 = len(value_54.cells)
                value_56 = int(value_55) & ((1 << 64) - 1)
                value_57 = float(value_56)
                value_58 = value_57 != 0.0
                value_44 = value_58
            if value_44:
                value_59 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
                return value_59
            else:
                pass
        else:
            pass
        value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        return value_60
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d(state, local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, local_t2p_l274_814c01004e_3, local_t2p_l275_13f950b6f8_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d"
    if not _by_value:
        local_t2p_l271_bf8de92c10_0 = local_t2p_l271_bf8de92c10_0._value if not local_t2p_l271_bf8de92c10_0._state else local_t2p_l271_bf8de92c10_0.get()
        local_t2p_l272_de3e04135b_1 = local_t2p_l272_de3e04135b_1._value if not local_t2p_l272_de3e04135b_1._state else local_t2p_l272_de3e04135b_1.get()
        local_t2p_l273_599ca134c8_2 = local_t2p_l273_599ca134c8_2._value if not local_t2p_l273_599ca134c8_2._state else local_t2p_l273_599ca134c8_2.get()
        local_t2p_l274_814c01004e_3 = local_t2p_l274_814c01004e_3._value if not local_t2p_l274_814c01004e_3._state else local_t2p_l274_814c01004e_3.get()
        local_t2p_l275_13f950b6f8_4 = local_t2p_l275_13f950b6f8_4._value if not local_t2p_l275_13f950b6f8_4._state else local_t2p_l275_13f950b6f8_4.get()
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d, unit_c5fed1039dd5, unit_d4a918f8e741, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_20_ae2fbddb4d = True
    try:
        value_6 = local_t2p_l271_bf8de92c10_0
        value_7 = local_t2p_l274_814c01004e_3
        value_8 = fn_t2p_rt_browser_focus_ts_actionDetails_18_ac82f2157b(state, value_6, value_7, True)
        local_t2p_l276_55f02fefb6_8 = value_8
        value_10 = local_t2p_l276_55f02fefb6_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 == 0.0
        if value_15:
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l276_55f02fefb6_8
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
        local_t2p_l277_0aa4415d08_21 = value_21
        value_23 = local_t2p_l277_0aa4415d08_21
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
        value_26 = local_t2p_l272_de3e04135b_1
        value_27 = value_25 != value_26
        value_28 = value_27
        if value_27:
            value_29 = local_t2p_l272_de3e04135b_1
            value_30 = value_29 == "MouseEvent"
            value_31 = value_30
            if value_30:
                value_32 = local_t2p_l277_0aa4415d08_21
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                value_35 = value_34 == "PointerEvent"
                value_31 = value_35
            value_36 = not (value_31)
            value_28 = value_36
        if value_28:
            value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_37
        else:
            pass
        value_38 = local_t2p_l273_599ca134c8_2
        value_39 = value_38 == "getModifierState"
        if value_39:
            value_40 = local_t2p_l272_de3e04135b_1
            value_41 = "Failed to execute 'getModifierState' on '" + value_40
            value_42 = value_41 + "': "
            local_t2p_l278_ed361bf816_42 = value_42
            value_44 = local_t2p_l275_13f950b6f8_4
            value_45 = local_t2p_l278_ed361bf816_42
            value_46 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_44, 1.0, value_45, True)
            value_47 = local_t2p_l277_0aa4415d08_21
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = (value_48._fields[6].get() if value_48._addressed & (1 << 6) else value_48._fields[6])
            value_50 = local_t2p_l275_13f950b6f8_4
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = 0.0
            if math.isnan(value_52):
                value_52 = 0
            elif math.isinf(value_52):
                value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
            else:
                value_52 = int(value_52)
            value_53 = int(value_52) & ((1 << 64) - 1)
            if value_53 < 0 or value_53 >= len(value_51.cells):
                raise PortableFault(1, None)
            value_54 = value_51.cells[value_53]
            value_54 = value_54._value if not value_54._state else value_54.get()
            value_55 = local_t2p_l278_ed361bf816_42
            value_56 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_54, value_55, True)
            value_57 = fn_t2p_rt_browser_focus_ts_modifier_18430___a42ecf150b(state, value_49, value_56, True)
            value_58 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_57, True)
            return value_58
        else:
            pass
        value_59 = local_t2p_l273_599ca134c8_2
        value_60 = value_59 == "shiftKey"
        value_61 = value_60
        if not value_60:
            value_62 = local_t2p_l273_599ca134c8_2
            value_63 = value_62 == "metaKey"
            value_61 = value_63
        value_64 = value_61
        if not value_61:
            value_65 = local_t2p_l273_599ca134c8_2
            value_66 = value_65 == "altKey"
            value_64 = value_66
        value_67 = value_64
        if not value_64:
            value_68 = local_t2p_l273_599ca134c8_2
            value_69 = value_68 == "ctrlKey"
            value_67 = value_69
        if value_67:
            value_70 = local_t2p_l277_0aa4415d08_21
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = (value_71._fields[6].get() if value_71._addressed & (1 << 6) else value_71._fields[6])
            value_73 = local_t2p_l273_599ca134c8_2
            value_74 = fn_t2p_rt_browser_focus_ts_modifier_18430___a42ecf150b(state, value_72, value_73, True)
            value_75 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_74, True)
            return value_75
        else:
            pass
        value_76 = local_t2p_l273_599ca134c8_2
        value_77 = value_76 == "key"
        value_78 = value_77
        if not value_77:
            value_79 = local_t2p_l273_599ca134c8_2
            value_80 = value_79 == "code"
            value_78 = value_80
        if value_78:
            value_81 = local_t2p_l277_0aa4415d08_21
            if value_81 is None:
                raise PortableFault(1, None)
            value_82 = value_81._value if not value_81._state else value_81.get()
            value_83 = (value_82._fields[3].get() if value_82._addressed & (1 << 3) else value_82._fields[3])
            value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_83, True)
            return value_84
        else:
            pass
        value_85 = local_t2p_l273_599ca134c8_2
        value_86 = value_85 == "keyCode"
        if value_86:
            value_87 = local_t2p_l277_0aa4415d08_21
            if value_87 is None:
                raise PortableFault(1, None)
            value_88 = value_87._value if not value_87._state else value_87.get()
            value_89 = (value_88._fields[4].get() if value_88._addressed & (1 << 4) else value_88._fields[4])
            value_90 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_89, True)
            return value_90
        else:
            pass
        value_91 = local_t2p_l273_599ca134c8_2
        value_92 = value_91 == "repeat"
        value_93 = value_92
        if not value_92:
            value_94 = local_t2p_l273_599ca134c8_2
            value_95 = value_94 == "isComposing"
            value_93 = value_95
        if value_93:
            value_96 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
            return value_96
        else:
            pass
        value_97 = local_t2p_l273_599ca134c8_2
        value_98 = value_97 == "clientX"
        value_99 = value_98
        if not value_98:
            value_100 = local_t2p_l273_599ca134c8_2
            value_101 = value_100 == "x"
            value_99 = value_101
        value_102 = value_99
        if not value_99:
            value_103 = local_t2p_l273_599ca134c8_2
            value_104 = value_103 == "pageX"
            value_102 = value_104
        if value_102:
            value_105 = local_t2p_l277_0aa4415d08_21
            if value_105 is None:
                raise PortableFault(1, None)
            value_106 = value_105._value if not value_105._state else value_105.get()
            value_107 = (value_106._fields[5].get() if value_106._addressed & (1 << 5) else value_106._fields[5])
            if value_107 is None:
                raise PortableFault(1, None)
            value_108 = value_107._value if not value_107._state else value_107.get()
            value_109 = 0.0
            if math.isnan(value_109):
                value_109 = 0
            elif math.isinf(value_109):
                value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
            else:
                value_109 = int(value_109)
            value_110 = int(value_109) & ((1 << 64) - 1)
            if value_110 < 0 or value_110 >= len(value_108.cells):
                raise PortableFault(1, None)
            value_111 = value_108.cells[value_110]
            value_111 = value_111._value if not value_111._state else value_111.get()
            value_112 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_111, True)
            return value_112
        else:
            pass
        value_113 = local_t2p_l273_599ca134c8_2
        value_114 = value_113 == "clientY"
        value_115 = value_114
        if not value_114:
            value_116 = local_t2p_l273_599ca134c8_2
            value_117 = value_116 == "y"
            value_115 = value_117
        value_118 = value_115
        if not value_115:
            value_119 = local_t2p_l273_599ca134c8_2
            value_120 = value_119 == "pageY"
            value_118 = value_120
        if value_118:
            value_121 = local_t2p_l277_0aa4415d08_21
            if value_121 is None:
                raise PortableFault(1, None)
            value_122 = value_121._value if not value_121._state else value_121.get()
            value_123 = (value_122._fields[5].get() if value_122._addressed & (1 << 5) else value_122._fields[5])
            if value_123 is None:
                raise PortableFault(1, None)
            value_124 = value_123._value if not value_123._state else value_123.get()
            value_125 = 1.0
            if math.isnan(value_125):
                value_125 = 0
            elif math.isinf(value_125):
                value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
            else:
                value_125 = int(value_125)
            value_126 = int(value_125) & ((1 << 64) - 1)
            if value_126 < 0 or value_126 >= len(value_124.cells):
                raise PortableFault(1, None)
            value_127 = value_124.cells[value_126]
            value_127 = value_127._value if not value_127._state else value_127.get()
            value_128 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_127, True)
            return value_128
        else:
            pass
        value_129 = local_t2p_l273_599ca134c8_2
        value_130 = value_129 == "screenX"
        value_131 = value_130
        if not value_130:
            value_132 = local_t2p_l273_599ca134c8_2
            value_133 = value_132 == "screenY"
            value_131 = value_133
        if value_131:
            value_134 = local_t2p_l277_0aa4415d08_21
            if value_134 is None:
                raise PortableFault(1, None)
            value_135 = value_134._value if not value_134._state else value_134.get()
            value_136 = (value_135._fields[5].get() if value_135._addressed & (1 << 5) else value_135._fields[5])
            if value_136 is None:
                raise PortableFault(1, None)
            value_137 = value_136._value if not value_136._state else value_136.get()
            value_138 = local_t2p_l273_599ca134c8_2
            value_139 = value_138 == "screenX"
            if value_139:
                value_140 = 2.0
            else:
                value_140 = 3.0
            value_141 = value_140
            if math.isnan(value_141):
                value_141 = 0
            elif math.isinf(value_141):
                value_141 = ((1 << 64) - 1) if value_141 > 0 else 0
            else:
                value_141 = int(value_141)
            value_142 = int(value_141) & ((1 << 64) - 1)
            if value_142 < 0 or value_142 >= len(value_137.cells):
                raise PortableFault(1, None)
            value_143 = value_137.cells[value_142]
            value_143 = value_143._value if not value_143._state else value_143.get()
            value_144 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_143, True)
            return value_144
        else:
            pass
        value_145 = local_t2p_l273_599ca134c8_2
        value_146 = value_145 == "offsetX"
        value_147 = value_146
        if not value_146:
            value_148 = local_t2p_l273_599ca134c8_2
            value_149 = value_148 == "offsetY"
            value_147 = value_149
        if value_147:
            value_150 = local_t2p_l277_0aa4415d08_21
            if value_150 is None:
                raise PortableFault(1, None)
            value_151 = value_150._value if not value_150._state else value_150.get()
            value_152 = (value_151._fields[5].get() if value_151._addressed & (1 << 5) else value_151._fields[5])
            if value_152 is None:
                raise PortableFault(1, None)
            value_153 = value_152._value if not value_152._state else value_152.get()
            value_154 = local_t2p_l273_599ca134c8_2
            value_155 = value_154 == "offsetX"
            if value_155:
                value_156 = 4.0
            else:
                value_156 = 5.0
            value_157 = value_156
            if math.isnan(value_157):
                value_157 = 0
            elif math.isinf(value_157):
                value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
            else:
                value_157 = int(value_157)
            value_158 = int(value_157) & ((1 << 64) - 1)
            if value_158 < 0 or value_158 >= len(value_153.cells):
                raise PortableFault(1, None)
            value_159 = value_153.cells[value_158]
            value_159 = value_159._value if not value_159._state else value_159.get()
            value_160 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_159, True)
            return value_160
        else:
            pass
        value_161 = local_t2p_l273_599ca134c8_2
        value_162 = value_161 == "relatedTarget"
        if value_162:
            value_163 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            return value_163
        else:
            pass
        value_164 = local_t2p_l277_0aa4415d08_21
        if value_164 is None:
            raise PortableFault(1, None)
        value_165 = value_164._value if not value_164._state else value_164.get()
        value_166 = (value_165._fields[1].get() if value_165._addressed & (1 << 1) else value_165._fields[1])
        value_167 = value_166 == "mousedown"
        value_168 = value_167
        if not value_167:
            value_169 = local_t2p_l277_0aa4415d08_21
            if value_169 is None:
                raise PortableFault(1, None)
            value_170 = value_169._value if not value_169._state else value_169.get()
            value_171 = (value_170._fields[1].get() if value_170._addressed & (1 << 1) else value_170._fields[1])
            value_172 = value_171 == "pointerdown"
            value_168 = value_172
        local_t2p_l279_6d31a1df08_172 = value_168
        value_174 = local_t2p_l273_599ca134c8_2
        value_175 = value_174 == "buttons"
        if value_175:
            value_176 = local_t2p_l279_6d31a1df08_172
            if value_176:
                value_177 = 1.0
            else:
                value_177 = 0.0
            value_178 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_177, True)
            return value_178
        else:
            pass
        value_179 = local_t2p_l273_599ca134c8_2
        value_180 = value_179 == "pressure"
        if value_180:
            value_181 = local_t2p_l279_6d31a1df08_172
            if value_181:
                value_182 = 0.5
            else:
                value_182 = 0.0
            value_183 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_182, True)
            return value_183
        else:
            pass
        value_184 = local_t2p_l273_599ca134c8_2
        value_185 = value_184 == "isPrimary"
        if value_185:
            value_186 = local_t2p_l277_0aa4415d08_21
            if value_186 is None:
                raise PortableFault(1, None)
            value_187 = value_186._value if not value_186._state else value_186.get()
            value_188 = (value_187._fields[1].get() if value_187._addressed & (1 << 1) else value_187._fields[1])
            value_189 = value_188 != "click"
            value_190 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_189, True)
            return value_190
        else:
            pass
        value_191 = local_t2p_l273_599ca134c8_2
        value_192 = value_191 == "pointerId"
        value_193 = value_192
        if not value_192:
            value_194 = local_t2p_l273_599ca134c8_2
            value_195 = value_194 == "width"
            value_193 = value_195
        value_196 = value_193
        if not value_193:
            value_197 = local_t2p_l273_599ca134c8_2
            value_198 = value_197 == "height"
            value_196 = value_198
        if value_196:
            value_199 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 1.0, True)
            return value_199
        else:
            pass
        value_200 = local_t2p_l273_599ca134c8_2
        value_201 = value_200 == "pointerType"
        if value_201:
            value_202 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "mouse", True)
            return value_202
        else:
            pass
        value_203 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
        return value_203
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_focus_ts_missing_1490___i_0d8ff25b68(state):
    "Generated function: fn_t2p_rt_browser_focus_ts_missing_1490___i_0d8ff25b68"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
